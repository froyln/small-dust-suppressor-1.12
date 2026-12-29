#!/usr/bin/env python3
"""Half of the two-comparator machine on a normal server: a chest instead of the jukebox, no disc, one comparator.

usage: server_test_half.py SERVER_DIR WORK_DIR WORLD_DIR RUNS pair|pair9 X,Y,Z...   (X,Y,Z: the south comparator, from find_spot.py)
Load, restart, float the comparator, restart, break the chest. SAME=1 leaves out the second restart.
"""
import os, shutil, sys, time
import find_spot, make_pair_schematic as mp, server_test as t, server_test_9 as n, server_test_chest as c

t.ARGS = []; os.environ.pop('GLIBC_TUNABLES', None)
t.STAND = (2002.5, 60, 1998.5); n.FLOOR = (1, -1, -2); n.IDS[54] = 'chest'


def half(size, kind):
    d = {p: ('chest' and 54, 2) if v[0] == 84 else v for p, v in mp.pair(*(f'{os.path.dirname(os.path.abspath(__file__))}/../nets/size_{size}/type{kind}_{s}.txt' for s in ('south', 'north'))).items()}
    return {p: v for p, v in d.items() if p[2] >= -2 or p[1] == -1 and p[2] == -3 and 1 <= p[0] <= 4}


def load(v, b):
    for i, x in enumerate(n.ITEMS): v.cmd(f'replaceitem entity {t.NAME} slot.hotbar.{i} minecraft:{x}')
    for slot, block, face in (0, (2000, 60, 1999), 0), (2, n.B, 5), (8, n.LEVER, 5), (1, n.B, 1):
        b.slot(slot); time.sleep(.2); b.use(block, face); time.sleep(.6)
        if slot == 0 and not v.block(n.B, 'planks -1'): v.cmd(f'execute {t.NAME} ~ ~ ~ setblock {" ".join(map(str, t.at(n.B)))} minecraft:planks')
    time.sleep(1); return v.block(n.C, 'unpowered_comparator 10')


def float_(v, b):
    h = v.so(); b.slot(8); time.sleep(.2); b.dig(n.B); time.sleep(.8); o = v.so() - h; b.dig(n.SWITCH); time.sleep(.8)
    return f'{o}', v.block(n.C, 'unpowered_comparator -1') and v.block(n.B, 'air') and v.block(n.SWITCH, 'air')


def main():
    src, d, base, runs, size = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5]; t.setup(src, d); good = total = 0
    n.shoot = lambda v, b: (*float_(v, b), 1) if os.environ.get('SAME') else ('done before', True, 1)
    n.shoot = (lambda f: lambda v, b: (lambda r: (r[0], 1, r[1]))(f(v, b)))(n.shoot)
    for a in sys.argv[6:]:
        spot = tuple(map(int, a.split(','))); kind = find_spot.works(*spot, size); assert kind is not None, spot
        t.O[:] = [p - q for p, q in zip(spot, n.C)]; blocks = half(size, kind); n.schematic = lambda k: blocks
        ext = [max(p[i] for p in blocks) - min(p[i] for p in blocks) + 1 for i in range(3)]; print(size, 'type', kind, 'half: size', ext, 'dust', sum(v[0] == 55 for v in blocks.values()), flush=True)
        n.build(d, base, spot, kind); t.world(d, d + '/built'); v, b = t.session(d); print('lit', load(v, b), flush=True); v.stop(); shutil.rmtree(d + '/ready', ignore_errors=True); shutil.copytree(d + '/world', d + '/ready')
        for i in range(runs):
            t.world(d, d + '/ready')
            if not os.environ.get('SAME'):
                v, b = t.session(d); r = float_(v, b); v.stop(); print(' float: overflow', r[0], 'floats', r[1], flush=True)
                shutil.rmtree(d + '/fl', ignore_errors=True); shutil.copytree(d + '/world', d + '/fl'); t.world(d, d + '/fl')
            v, b = t.session(d); s, m, ok = c.recipe(v, b); crash = v.pr.poll() is not None; v.stop(); good += ok; total += 1
            print(f'{size} type {kind} {a} run {i+1}: {"OK" if ok else "FAILED"}{" CRASHED" if crash else ""} | {s} | load {os.getloadavg()[0]:.1f}', flush=True)
    print(f'DONE {good} of {total}', flush=True)


if __name__ == '__main__': main()
