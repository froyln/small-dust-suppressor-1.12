#!/usr/bin/env python3
"""Run the snow cascade recipe on a throwaway server, all in one session and without restarts.

usage: cascade_test.py SERVER_DIR WORLD_DIR SCHEMATIC PORT X Y Z [RUNS]
SERVER_DIR: a work folder made by server_test.py. Its "world" folder is replaced by a copy of WORLD_DIR.
X Y Z is the lowest corner. A small client opens every trapdoor and breaks the blocks with the same packets as a hand.
Commands only put back what popped, which a player does by hand.
"""
import atexit, gzip, os, re, struct, sys, time
import server_test as t

NAMES = {55: 'redstone_wire', 121: 'end_stone', 27: 'golden_rail', 78: 'snow_layer', 76: 'redstone_torch', 96: 'trapdoor', 159: 'stained_hardened_clay', 5: 'planks',
         149: 'unpowered_comparator', 84: 'jukebox'}
FIRST = [121, 159, 5, 96, 84, 78, 76, 149, 55, 27]  # supports first, then what stands on them


def load(path):
    d = gzip.open(path).read()
    num = lambda n: struct.unpack('>h', d[(i := d.index(b'\x02' + struct.pack('>H', len(n)) + n) + 3 + len(n)):i + 2])[0]
    arr = lambda n: d[(i := d.index(b'\x07' + struct.pack('>H', len(n)) + n) + 7 + len(n)):i + struct.unpack('>i', d[i - 4:i])[0]]
    w, l, ids, data = num(b'Width'), num(b'Length'), arr(b'Blocks'), arr(b'Data')
    return {(i % w, i // (w * l), i // w % l): (b, data[i]) for i, b in enumerate(ids) if b}


def main():
    d, src, path, port, *c = sys.argv[1:]
    t.PORT = int(port); X, Y, Z = map(int, c[:3]); d = os.path.abspath(d)
    t.O[:] = X + 2 - 2000, Y + 4 - 60, Z - 1998  # the client joins next to the jukebox
    m = load(path); at = lambda p: (X + p[0], Y + p[1], Z + p[2])
    J, C = ([p for p in m if m[p][0] == b][0] for b in (84, 149)); B = (C[0], C[1] - 1, C[2])
    wide, length = (max(p[k] for p in m) + 1 for k in (0, 2)); parts = range(0, length, 60)
    t.world(d, src); f = d + '/world/data/functions/sc'; os.makedirs(f, exist_ok=True)
    order = sorted(m, key=lambda p: (FIRST.index(m[p][0]), p[2]))
    line = lambda p: 'setblock %d %d %d ' % at(p) + ('planks' if p == B else f'{NAMES[m[p][0]]} {0 if m[p][0] == 55 else m[p][1] & 7 if m[p][0] == 27 else m[p][1]}')
    trap, rails = ([p for p in m if m[p][0] == b] for b in (96, 27))
    for i in parts:
        here = [p for p in order if i <= p[2] < i + 60]
        rest = [p for p in here if p not in (B, C, J)]
        torch = [p for p in here if m[p][0] == 76]
        for n, l in (('clear', [f'fill {X} {Y} {Z+i} {X+wide-1} {Y+3} {Z+min(i+59, length)} air']), ('build', [line(p) for p in here]),
                     ('refill', [line(p) for p in rest if m[p][0] not in (55, 27)]),
                     ('torches', [x for p in torch for x in ('setblock %d %d %d air' % at(p), line(p))])):
            open(f'{f}/{n}{i}.mcfunction', 'w').write('\n'.join(l) + '\n')
    s = open(d + '/server.properties').read()
    s = re.sub('server-port=.*', f'server-port={port}', re.sub('allow-flight=.*', 'allow-flight=true', s))
    open(d + '/server.properties', 'w').write(s if 'allow-flight' in s else s + 'allow-flight=true\n')
    v = t.Server(d); atexit.register(v.stop); b = t.Bot(); v.wait('logged in with', 10); time.sleep(3); v.cmd('gamerule doMobSpawning false')
    v.cmd('carpet fillUpdates true')  # commands must update their neighbours like a hand does
    ex = lambda c, r='.': v.cmd(f'execute {t.NAME} ~ ~ ~ {c}', r)

    def go(z, x=3):
        v.cmd(f'tp {t.NAME} {X+x} {Y+4} {Z+z} 0 0', 'Teleported'); time.sleep(.15)

    def stand():  # on the floor, not in the air: there breaking is 5 times slower, the server ends it in its own tick and crashes
        v.cmd(f'tp {t.NAME} {X+J[0]-1} {Y+1} {Z+J[2]-2} 0 0', 'Teleported'); time.sleep(.5)

    def every(n):
        for i in parts: go(i + 30); time.sleep(.8); ex(f'function sc:{n}{i}', 'Executed|Failed|Unknown')
        time.sleep(.5)

    def refill():  # like a player: put back what popped, look for rails that stayed off, place those torches again
        every('refill'); off = 0
        for x, i in ((x, i) for x in range(0, wide, 24) for i in range(0, length, 40)):
            go(i + 20, x + 12); off += sum(not block(p, 'golden_rail 9') for p in rails if x <= p[0] < x + 24 and i <= p[2] < i + 40)
        if off: print(f'{off} rails stayed off', flush=True); every('torches')

    def arm():  # by hand, every trapdoor. One that stays closed stops the chain, so look and click again
        b.slot(8)
        for x, i in ((x, i) for x in range(0, wide, 12) for i in range(0, length, 12)):
            now = [p for p in trap if x <= p[0] < x + 12 and i <= p[2] < i + 12]
            if now: go(i + 6, x + 3)
            for _ in range(5):
                now = [p for p in now if not block(p, f'trapdoor {m[p][1] | 4}')]
                for p in now: b.send(0x1F, t.pos(*at(p)) + t.vi(5) + t.vi(0) + struct.pack('>3f', .5, .9, .5))
                if not now: break
                time.sleep(.12)
            assert not now, now
        stand()

    block = lambda p, n: bool((r := ex('testforblock %d %d %d %s' % (*at(p), n), r'Successfully found the block|The block at .*|Failed.*')) and 'Succ' in r[0])
    use = lambda p, face: b.send(0x1F, t.pos(*at(p)) + t.vi(face) + t.vi(0) + struct.pack('>3f', .5, .5, .5))
    t.at = lambda p: p  # dig() gets real positions here

    def shot(action):
        h = v.so(); action(); time.sleep(1.2); n = v.so() - h
        if not n:  # did the chain stop early, or was it too short?
            left = []
            for x, i in ((x, i) for x in range(0, wide, 12) for i in range(0, length, 24)):
                go(i + 12, x + 3); left += [p for p in trap if x <= p[0] < x + 12 and i <= p[2] < i + 24 and block((p[0], 1, p[2]), 'snow_layer -1')]
            stand(); print(f'miss: {len(trap) - len(left)} of {len(trap)} snow blocks popped', flush=True)
        return n

    for run in range(int(c[3]) if len(c) > 3 else 1):
        r = []; v.cmd('carpet fillUpdates false'); every('clear')  # clearing a loaded machine with updates overflows
        v.cmd('carpet fillUpdates true'); every('build')
        for k in 0, 1:
            if k:
                refill(); stand()
                for p in (B, C): ex(line(p))
            arm(); n = shot(lambda: b.dig(at(B)))
            r.append(f'break overflow {n} floats {block(C, "unpowered_comparator -1") or block(C, "powered_comparator -1")}')
            refill(); arm()
            if not k:
                v.cmd(f'replaceitem entity {t.NAME} slot.hotbar.1 minecraft:record_13'); b.slot(1); time.sleep(.2)
                r.append(f'disc overflow {shot(lambda: use(J, 5))}'); b.slot(8)
            else: r.append(f'jukebox overflow {shot(lambda: b.dig(at(J)))} air {block(J, "air")}')
        v.cmd(f'replaceitem entity {t.NAME} slot.hotbar.2 minecraft:purple_shulker_box'); b.slot(2); time.sleep(.2)
        use((J[0], J[1] - 1, J[2]), 1); time.sleep(.6); b.slot(8)
        q = ex('blockdata %d %d %d {}' % at(J), r'data tag did not change.*|not a data.*|Failed.*|updated.*'); box = block(J, 'purple_shulker_box -1')
        print(X, Y, Z, '; '.join(r), '=>', 'CCE' if q and 'minecraft:jukebox' in q[0] and box else 'normal', flush=True)
        ex('setblock %d %d %d air' % at(J))


if __name__ == '__main__': main()
