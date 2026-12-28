#!/usr/bin/env python3
"""Run the whole recipe of the 9x9x9 machine on a throwaway copy of a 1.12.2 server that starts with the two Java settings.

usage: server_test_9.py SERVER_DIR WORK_DIR WORLD_DIR RUNS X,Y,Z...
SERVER_DIR and WORLD_DIR are only read. X,Y,Z is the place of the comparator, from find_spot.py, in the End.
Every run is a new server start. The bot builds nothing by command except the schematic: it places block 1, the
comparator and the lever by hand, and breaks with an empty hand. A shot that misses is loaded again, like in the guide.
NOJAVA=1 leaves the two settings out.
"""
import gzip, os, re, shutil, struct, sys, time
import find_spot, server_test as t

if not os.environ.get('NOJAVA'):
    t.ARGS = ['-Xss320k']; os.environ['GLIBC_TUNABLES'] = 'glibc.pthread.stack_cache_size=0'
FLOOR = (-4, -1, 0)  # beside the machine. Without a floor digging is 5 times slower, and the late jukebox break crashes the server
t.STAND = (1996.5, 60, 2000.5)
C, B, LEVER, SWITCH, J = (2000, 60, 2000), (2000, 59, 2000), (2001, 59, 2000), (2001, 60, 2001), (2000, 60, 1998)
ITEMS = 'planks 16', 'comparator 16', 'lever 16', 'record_13 1', 'purple_shulker_box 1'
IDS = {1: 'stone', 159: 'stained_hardened_clay', 44: 'stone_slab', 55: 'redstone_wire', 5: 'planks', 69: 'lever', 84: 'jukebox'}


def schematic(kind):
    """{offset from the comparator: (id, data)}"""
    b = gzip.open(f'{os.path.dirname(os.path.abspath(__file__))}/../schematics/size_9/type{kind}.schematic').read()
    ids, data = (b[i:i + 729] for i in (b.index(n) + len(n) + 4 for n in (b'\7\0\6Blocks', b'\7\0\4Data')))
    return {(i % 9 - 3, i // 81 - 5, i // 9 % 9 - 4): (a, m) for i, (a, m) in enumerate(zip(ids, data)) if a}


def build(d, base, spot, kind):
    t.world(d, base); f = d + '/world/data/functions/cce9'; os.makedirs(f, exist_ok=True)
    blocks = sorted(schematic(kind).items(), key=lambda i: (i[1][0] == 69, i[1][0] == 55, i[0][1]))
    line = lambda k, v, c: f'{c} {" ".join(str(a + b) for a, b in zip(spot, k))} minecraft:{IDS[v[0]]} {v[1]}\n'
    open(f + '/build.mcfunction', 'w').writelines([line(FLOOR, (1, 0), 'setblock')] + [line(*b, 'setblock') for b in blocks])
    v = t.Server(d); t.Bot(); v.cmd(f'gamemode 1 {t.NAME}'); time.sleep(3); x, y, z = spot; run = f'execute {t.NAME} ~ ~ ~ '
    for k in range(y - 14, y + 16, 8): v.cmd(run + f'fill {x-14} {k} {z-20} {x+14} {k+7} {z+20} air', r'blocks filled|No blocks|Failed.*')
    v.cmd('carpet fillUpdates true'); m = v.cmd(run + 'function cce9:build', r'Executed \d+|Failed.*|rror.*', 20); time.sleep(1.5)
    bad = [k for k, b in blocks if b[0] != 55 and not v.block(tuple(a + c for a, c in zip(C, k)), IDS[b[0]])] if os.environ.get('CHECK') else 'not checked'
    v.cmd('carpet fillUpdates false'); print(kind, spot, m and m[0], 'of', len(blocks) + 1, 'overflows', v.so(), 'missing', bad[:5] or 'none', flush=True)
    v.cmd('save-all'); time.sleep(1); v.stop(); shutil.rmtree(d + '/built', ignore_errors=True); shutil.copytree(d + '/world', d + '/built')


def fire(v, b):
    """Load and fire like the guide. Returns the overflows of both blocks, and whether the comparator floats."""
    def put(name, slot, block, face):
        h = v.so(); b.slot(slot); time.sleep(.2); b.use(block, face); time.sleep(.6); h = v.so() - h
        if h: late.append(name)
    late = []; parts = [('block 1', 0, (2000, 59, 2001), 2), ('lever', 2, B, 5), ('lever on', 8, LEVER, 5)]
    parts.insert(1 if os.environ.get('OLD') else 3, ('comparator', 1, B, 1))  # OLD=1: the comparator first, which can crash
    if v.block(SWITCH, 'air'): put('switch block', 0, (2001, 59, 2001), 1)
    for a in parts: put(*a)
    if late: print('  overflow while placing:', ', '.join(late), flush=True)
    if v.pr.poll() is not None: return 'CRASHED while placing', False
    if not v.block(C, 'unpowered_comparator 10'): return 'NOT LIT', False  # 2 + 8: lit
    h = v.so(); b.slot(8); b.dig(B); time.sleep(.8); one = v.so() - h
    if not v.block(C, 'unpowered_comparator -1'): return f'{one}/-', False  # popped
    b.dig(SWITCH, swings=38 if v.block(SWITCH, 'stone') else 16); time.sleep(.8)
    return f'{one}/{v.so() - h - one}', v.block(C, 'unpowered_comparator -1') and v.block(B, 'air') and v.block(SWITCH, 'air')


def shoot(v, b):
    """Fire until the comparator floats, at most 3 times. Returns (text, tries, ok)"""
    out = []
    for n in range(1, 4):
        r, ok = fire(v, b); out.append(r)
        if ok or v.pr.poll() is not None: break
    return ' '.join(out), n, ok


def recipe(v, b):
    for i, n in enumerate(ITEMS): v.cmd(f'replaceitem entity {t.NAME} slot.hotbar.{i} minecraft:{n}')
    log = ''; misses = 0
    for n in range(1, 4):  # disc
        s, k, ok = shoot(v, b); log += f'load {s}, '; misses += k - 1 + (not ok)
        if not ok: return log, misses, False
        h = v.so(); b.slot(3); time.sleep(.3); b.use(J, 5); time.sleep(.8); o = v.so() - h
        ok = v.block(J, 'jukebox 0') and not v.block(C, 'unpowered_comparator -1'); log += f'disc {o} {"ok" if ok else "MISS"}, '
        if ok: break
        misses += 1; b.slot(8); b.use(J, 5); time.sleep(1); v.cmd(f'replaceitem entity {t.NAME} slot.hotbar.3 minecraft:record_13')
    else: return log, misses, False
    s, k, ok = shoot(v, b); log += f'load {s}, '; misses += k - 1 + (not ok)
    if not ok: return log, misses, False
    h = v.so(); b.slot(8); time.sleep(.2); b.dig(J); time.sleep(1); log += f'jukebox {v.so() - h}, '
    if v.pr.poll() is not None or not v.block(J, 'air'): return log + 'jukebox not broken', misses + 1, False
    b.slot(4); time.sleep(.2); b.use((2000, 60, 1999), 2); time.sleep(.6)
    m = v.cmd(f'execute {t.NAME} ~ ~ ~ blockdata {" ".join(map(str, t.at(J)))} {{}}', r'data tag did not change.*|not a data.*|Failed.*|updated.*')
    ok = bool(m and 'minecraft:jukebox' in m[0] and v.block(J, 'purple_shulker_box -1'))
    return log + ('CCE' if ok else 'normal ' + (m[0][:80] if m else '?')), misses + (not ok), ok


def main():
    src, d, base, runs = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3], int(sys.argv[4]); t.setup(src, d); good = clean = total = 0
    for a in sys.argv[5:]:
        spot = tuple(map(int, a.split(','))); kind = find_spot.works(*spot, 9); assert kind is not None, spot
        t.O[:] = [p - q for p, q in zip(spot, C)]; build(d, base, spot, kind)
        for i in range(runs):
            t.world(d, d + '/built'); v, b = t.session(d)
            try: s, misses, ok = recipe(v, b)
            except OSError: s, misses, ok = 'connection lost', 1, False
            time.sleep(1); crash = v.pr.poll() is not None; gone = b.dead; v.stop()
            good += ok; clean += ok and not misses; total += 1
            print(f'type {kind} {a} run {i+1}: {"OK" if ok else "FAILED"} misses {misses}{" CRASHED" if crash else " PLAYER KICKED" if gone else ""} | {s} | load {os.getloadavg()[0]:.1f}', flush=True)
    print(f'DONE {good} of {total}, {clean} without a miss', flush=True)


if __name__ == '__main__': main()
