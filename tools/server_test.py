#!/usr/bin/env python3
"""Run the two-comparator recipe on a throwaway copy of a 1.12.2 server, with a real server restart before every shot.

usage: server_test.py SERVER_DIR WORK_DIR RUNS NAME=WORLD_DIR[@DX,DY,DZ]...
SERVER_DIR: a server with Kisde-Carpet.jar (only read). WORLD_DIR: a world with both sides loaded at 2000 60 2000,
or moved from there by DX,DY,DZ.
A small client joins as a player and sends the same packets as a hand: the jukebox takes 3 seconds to break.
"""
import gzip, hashlib, os, re, shutil, socket, struct, subprocess, sys, threading, time, uuid, zlib

PORT, NAME, J = int(os.environ.get('PORT', 25599)), 'CCETest', (2000, 60, 1998)
O = [0, 0, 0]  # how far the machine is from 2000 60 2000
JAVA = '/usr/lib/jvm/java-8-openjdk/bin/java'
ARGS = []  # more Java arguments
STAND = (2002.5, 60, 1998.5)


def vi(n):
    o = b''
    n &= 0xffffffff
    while True:
        b, n = n & 127, n >> 7
        o += bytes([b | (128 if n else 0)])
        if not n: return o


def rvi(b, i=0):
    n = s = 0
    while True:
        c = b[i]; i += 1; n |= (c & 127) << s; s += 7
        if c < 128: return n, i


st = lambda s: vi(len(s.encode())) + s.encode()
pos = lambda x, y, z: struct.pack('>Q', (x & 0x3FFFFFF) << 38 | (y & 0xFFF) << 26 | z & 0x3FFFFFF)

at = lambda b: tuple(a + o for a, o in zip(b, O))


class Bot:
    def __init__(s):
        s.s = socket.create_connection(('127.0.0.1', PORT)); s.comp = -1; s.p = None; s.dead = False; s.lock = threading.Lock()
        s.f = s.s.makefile('rb')
        s.send(0, vi(340) + st('127.0.0.1') + struct.pack('>H', PORT) + vi(2)); s.send(0, st(NAME))
        while True:
            i, d = s.recv()
            if i == 3: s.comp = rvi(d)[0]
            elif i == 2: break
            else: raise RuntimeError((i, d[:200]))
        threading.Thread(target=s.loop, daemon=True).start()
        for _ in range(200):
            if s.p: break
            time.sleep(.05)
        threading.Thread(target=s.tick, daemon=True).start()

    def send(s, i, d=b''):
        b = vi(i) + d
        if s.comp >= 0: b = vi(len(b)) + zlib.compress(b) if len(b) >= s.comp else b'\0' + b
        with s.lock: s.s.sendall(vi(len(b)) + b)

    def recv(s):
        n = sh = 0
        while True:
            c = s.f.read(1)[0]; n |= (c & 127) << sh; sh += 7
            if c < 128: break
        b = s.f.read(n)
        if s.comp >= 0:
            u, i = rvi(b); b = zlib.decompress(b[i:]) if u else b[i:]
        k, i = rvi(b)
        return k, b[i:]

    def loop(s):
        try:
            while True:
                i, d = s.recv()
                if i == 0x1F: s.send(0x0B, d)
                elif i == 0x2F:
                    v = struct.unpack('>3d2fb', d[:33]); assert v[5] == 0, v
                    s.send(0, d[33:]); s.p = v[:3]; s.send(0x0E, d[:32] + b'\1')
                elif i == 0x1A: break  # kicked
        except (OSError, IndexError): pass
        s.dead = True

    def tick(s):  # a client tells the server where it stands every tick
        while not s.dead:
            try: s.send(0x0D, struct.pack('>3d', *s.p) + b'\1')
            except OSError: return
            time.sleep(.05)

    slot = lambda s, n: s.send(0x1A, struct.pack('>h', n))
    use = lambda s, b, face: s.send(0x1F, pos(*at(b)) + vi(face) + vi(0) + struct.pack('>3f', .5, .5, .5))

    def dig(s, b, face=5, swings=16):  # empty hand, hardness 2: 60 ticks
        s.send(0x14, vi(0) + pos(*at(b)) + bytes([face]))
        for _ in range(swings): s.send(0x1D, vi(0)); time.sleep(.2)
        s.send(0x14, vi(2) + pos(*at(b)) + bytes([face]))


class Server:
    def __init__(s, d):
        s.log = open(d + '/out.log', 'w+', errors='replace')
        s.pr = subprocess.Popen([JAVA, *ARGS, '-Xmx1500m', '-cp', 'Kisde-Carpet.jar:lib/worldedit/*', 'net.minecraft.server.MinecraftServer', 'nogui'],
                                cwd=d, stdin=subprocess.PIPE, stdout=s.log, stderr=subprocess.STDOUT, text=True)
        s.path = d + '/out.log'; s.wait(r'Done \(', 400)

    text = lambda s: open(s.path, errors='replace').read()
    count = lambda s, w: s.text().count(w)
    so = lambda s: s.count('Caused by: java.lang.StackOverflowError')

    def wait(s, r, t=8, a=0):
        for _ in range(int(t * 20)):
            m = re.search(r, s.text()[a:])
            if m: return m
            if s.pr.poll() is not None: break
            time.sleep(.05)

    def cmd(s, c, r='.', t=8):
        a = len(s.text()); s.pr.stdin.write(c + '\n'); s.pr.stdin.flush(); return s.wait(r, t, a)

    def block(s, b, n):
        x, y, z = at(b)
        m = s.cmd(f'execute {NAME} ~ ~ ~ testforblock {x} {y} {z} minecraft:{n}', r'Successfully found the block|The block at .*|Failed to execute.*')
        return bool(m and 'Success' in m[0])

    def stop(s):
        if s.pr.poll() is None: s.cmd('stop', 'x^', .1)
        try: s.pr.wait(30)
        except subprocess.TimeoutExpired: s.pr.kill()


def player():
    t = lambda k, n, v: bytes([k]) + struct.pack('>H', len(n)) + n.encode() + v
    d = t(10, '', t(9, 'Pos', b'\6' + struct.pack('>i3d', 3, *at(STAND))) + t(3, 'Dimension', struct.pack('>i', 1))
          + t(3, 'playerGameType', struct.pack('>i', 0)) + t(1, 'OnGround', b'\1') + t(5, 'Health', struct.pack('>f', 20)) + b'\0')
    return gzip.compress(d)


def world(d, src):
    shutil.rmtree(d + '/world', ignore_errors=True); shutil.copytree(src, d + '/world')
    os.makedirs(d + '/world/playerdata', exist_ok=True); shutil.copy(d + '/carpet.conf', d + '/world/')
    u = uuid.UUID(bytes=hashlib.md5(('OfflinePlayer:' + NAME).encode()).digest(), version=3)
    open(f'{d}/world/playerdata/{u}.dat', 'wb').write(player())


def session(d):
    v = Server(d); b = Bot(); v.wait('logged in with', 10); time.sleep(4)
    v.cmd('gamerule doMobSpawning false'); return v, b


def side(v, b, z, sw):
    c = [v.block((2000, 60, z), n) for n in ('unpowered_comparator -1', 'powered_comparator -1')]
    if not any(c): return 'comparator missing before the shot'
    h = v.so(); b.slot(8); time.sleep(.2); b.dig((2000, 59, z)); time.sleep(1); o = v.so() - h
    b.dig((2001, 60, sw)); time.sleep(.6)
    f = v.block((2000, 60, z), 'unpowered_comparator -1'); g = v.block((2000, 59, z), 'air')
    return f'overflow {o}, block gone {g}, comparator {"floats" if f else "popped"}'


def recipe(v, b):
    for i, n in enumerate(('record_13', 'purple_shulker_box')): v.cmd(f'replaceitem entity {NAME} slot.hotbar.{i+1} minecraft:{n}')
    if not (v.block((2000, 60, 2000), 'unpowered_comparator -1') and v.block((2000, 60, 1996), 'unpowered_comparator -1')): return 'NOT FLOATING'
    h = v.so(); b.slot(1); time.sleep(.3); b.use(J, 5); time.sleep(.6); disc = v.so() - h; b.slot(0); time.sleep(.2); h = v.so(); b.dig(J); time.sleep(1); juke = v.so() - h
    if v.pr.poll() is not None: return f'disc {disc} jukebox {juke} SERVER CRASHED'
    gone = v.block(J, 'air'); b.slot(2); time.sleep(.2); b.use((2000, 59, 1998), 1); time.sleep(.6)
    if not v.block(J, 'purple_shulker_box -1'): print('clicked again', end=' '); b.use((2000, 59, 1998), 1); time.sleep(.6)
    m = v.cmd(f'execute {NAME} ~ ~ ~ blockdata {" ".join(map(str, at(J)))} {{}}', r'data tag did not change.*|not a data.*|Failed.*|updated.*'); box = v.block(J, 'purple_shulker_box -1')
    return f'disc {disc} jukebox {juke} gone {gone} box {box} ' + ('CCE' if m and 'minecraft:jukebox' in m[0] and box else 'normal ' + (m[0][:90] if m else '?'))


def setup(src, d):
    os.makedirs(d, exist_ok=True)
    for f in ('Kisde-Carpet.jar', 'eula.txt'): shutil.copy(f'{src}/{f}', d)
    shutil.copytree(src + '/lib', d + '/lib', dirs_exist_ok=True); shutil.copy(src + '/world/carpet.conf', d)
    open(d + '/server.properties', 'w').write(f'server-ip=127.0.0.1\nserver-port={PORT}\nonline-mode=false\nview-distance=6\nspawn-protection=0\ngamemode=0\nallow-flight=true\n')


def main():
    src, d, runs = sys.argv[1], os.path.abspath(sys.argv[2]), int(sys.argv[3]); names = dict(a.split('=', 1) for a in sys.argv[4:])
    move = lambda w: O.__setitem__(slice(3), map(int, w.split('@')[1].split(',')) if '@' in w else (0, 0, 0))
    setup(src, d)
    for n, w in names.items():
        shutil.rmtree(f'{d}/float_{n}', ignore_errors=True)  # never test an older machine by accident
        move(w); world(d, w.split('@')[0])
        for z, sw in ((2000, 2001), (1996, 1995)):
            v, b = session(d); print(n, 'south' if z == 2000 else 'north', side(v, b, z, sw), flush=True); v.stop()
        shutil.copytree(d + '/world', f'{d}/float_{n}')
    for i in range(runs):
        for n in names:
            move(names[n]); world(d, f'{d}/float_{n}'); v, b = session(d); r = recipe(v, b); v.stop()
            print(f'{n} {i+1}: {r} load {os.getloadavg()[0]:.1f}', flush=True)
    print('ALLDONE', flush=True)


if __name__ == '__main__': main()
