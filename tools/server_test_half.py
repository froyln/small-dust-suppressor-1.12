#!/usr/bin/env python3
"""Run the whole guide of the chest machine (docs/chest-machine.md) on a throwaway copy of a normal 1.12.2 server.

usage: server_test_half.py SERVER_DIR WORK_DIR WORLD_DIR RUNS X,Y,Z...   (X,Y,Z: the comparator, from find_spot.py X Y Z chest)
Only the schematic is built by command. Load, restart, float the comparator, restart, break the chest, place the shulker and
the button, use them to make a normal CCE shulker, restart, and check that both still throw. SHOTS=1 repeats only the part after floating.
SIZE=chest7, SIZE=flat or SIZE=mini tests a smaller version. NET=file tests a south net that has no schematic yet. ONLY=1 stops after the shulker in the chest's place, to test the two shots faster.
"""
import gzip, os, shutil, sys, time
import find_spot, make_pair_schematic as mp, server_test as t, server_test_9 as n
from server_test_chest import cce, lever

t.ARGS = []; os.environ.pop('GLIBC_TUNABLES', None)
t.STAND = (2002.5, 60, 1998.5); n.FLOOR = (1, -1, -2); n.IDS[54] = 'chest'
BUTTON, HOLD, KEEP, PLANK, TOP, JUKE = (2000, 61, 1998), (1999, 61, 1998), (2001, 61, 1997), (2001, 61, 1998), (2001, 62, 1998), (2001, 62, 1997)
SIZE = os.environ.get('SIZE', 'chest')
if SIZE == 'mini': t.STAND = (2001.5, 60, 1996.5); n.FLOOR = (1, -1, -4)  # north of the machine, its net fills the old place
ITEMS = 'planks 16', 'comparator 16', 'lever 4', 'stone_button 4', 'purple_shulker_box 1', 'jukebox 1', 'record_13 1', 'white_shulker_box 1'


def schematic(kind):
    if os.environ.get('NET'): return mp.chest(os.environ['NET']) if SIZE != 'mini' else mp.wrapped(os.environ['NET'])
    b = gzip.open(f'{os.path.dirname(os.path.abspath(__file__))}/../schematics/size_{SIZE}/type{kind}.schematic').read()
    w, h, l = (int.from_bytes(b[i:i + 2], 'big') for i in (b.index(k) + len(k) for k in (b'\2\0\5Width', b'\2\0\6Height', b'\2\0\6Length')))
    ids, data = (b[i:i + w*h*l] for i in (b.index(k) + len(k) + 4 for k in (b'\7\0\6Blocks', b'\7\0\4Data'))); low = find_spot.corner(SIZE, kind)
    return {(i % w + low[0], i // (w*l) + low[1], i // w % l + low[2]): (a, m) for i, (a, m) in enumerate(zip(ids, data)) if a}


def items(v):
    for i, x in enumerate(ITEMS): v.cmd(f'replaceitem entity {t.NAME} slot.hotbar.{i} minecraft:{x}')


def put(b, slot, block, face):
    b.slot(slot); time.sleep(.2); b.use(block, face); time.sleep(.6)


def dig(v, b, block, swings=16):
    h = v.so(), cce(v); b.slot(8); time.sleep(.2); b.dig(block, swings=swings); time.sleep(.8); return v.so() - h[0], cce(v) - h[1]


def data(v, block):
    m = v.cmd(f'execute {t.NAME} ~ ~ ~ blockdata {" ".join(map(str, t.at(block)))} {{}}', r'data tag did not change.*|not a data.*|Failed.*|updated.*')
    return next((x for x in ('chest', 'jukebox', 'shulker_box') if m and f'id:"minecraft:{x}"' in m[0]), m and m[0][:80])


def load(v, b):
    items(v); put(b, 0, (2000, 59, 2001), 2); ok = v.block(n.B, 'planks -1')
    if not ok: v.cmd(f'execute {t.NAME} ~ ~ ~ setblock {" ".join(map(str, t.at(n.B)))} minecraft:planks')
    put(b, 2, n.B, 5); put(b, 8, n.LEVER, 5); put(b, 1, n.B, 1); time.sleep(1)
    return f'loaded, block 1 by {"hand" if ok else "COMMAND"}, lit {v.block(n.C, "unpowered_comparator 10")}'


def float_(v, b):
    o = dig(v, b, n.B)[0]; dig(v, b, n.SWITCH)
    ok = v.block(n.C, 'unpowered_comparator -1') and v.block(n.B, 'air') and v.block(n.SWITCH, 'air'); return f'overflow {o}, comparator {"floats" if ok else "FELL"}', ok


def recipe(v, b):
    items(v); time.sleep(.3); o = dig(v, b, n.J, 20)[0]; put(b, 4, (2000, 60, 1999), 2); d = data(v, n.J); log = f'chest: overflow {o}, shulker has {d} data'
    if d != 'chest' or os.environ.get('ONLY'): return log, d == 'chest', d == 'chest'
    put(b, 3, HOLD, 5); r = lever(v, b), lever(v, b); one = r == (1, 1) and v.block(BUTTON, 'stone_button -1'); log += f' | button throws {r}'
    put(b, 5, KEEP, 1); log += f', jukebox {v.block(JUKE, "jukebox -1")}'
    for k in range(3):
        for _ in range(2):
            if not v.block(PLANK, 'planks -1'): put(b, 0, KEEP, 3)
        put(b, 1, PLANK, 1); e = dig(v, b, PLANK)[1]; log += f' | {("disc", "break jukebox", "check")[k]}: plank throws {e} floats {v.block(TOP, "unpowered_comparator -1")}'
        if k == 0: put(b, 6, JUKE, 1); log += f' has_record false {v.block(JUKE, "jukebox 0")}'
        if k == 1:
            log += f' throws {dig(v, b, JUKE)[1]}'; put(b, 7, KEEP, 1); f = data(v, JUKE); log += f' shulker has {f} data'; break
    put(b, 0, KEEP, 3); h = cce(v); put(b, 1, PLANK, 1); w = cce(v) - h; ok = one and w > 0 and f == 'jukebox' and v.block(JUKE, 'white_shulker_box -1')
    time.sleep(2); return log + f' | comparator reading it throws {w}', one, ok


def main():
    src, d, base, runs = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3], int(sys.argv[4]); t.setup(src, d); n.schematic = schematic; tally = [0, 0, 0, 0]
    for a in sys.argv[5:]:
        spot = tuple(map(int, a.split(','))); kind = find_spot.works(*spot, SIZE); assert kind is not None, spot
        t.O[:] = [p - q for p, q in zip(spot, n.C)]; n.SWITCH = (2000, 61, 2001) if schematic(kind).get((0, 1, 1)) == (5, 0) else (2001, 60, 2001); n.build(d, base, spot, kind); t.world(d, d + '/built'); v, b = t.session(d); print(f'type {kind} {a}', load(v, b), flush=True); v.stop(); shutil.rmtree(d + '/ready', ignore_errors=True); shutil.copytree(d + '/world', d + '/ready')
        for i in range(runs):
            if not i or not os.environ.get('SHOTS'):
                t.world(d, d + '/ready'); v, b = t.session(d); r, ok = float_(v, b); v.stop(); print(f'type {kind} float {i+1}: {r}', flush=True); shutil.rmtree(d + '/fl', ignore_errors=True); shutil.copytree(d + '/world', d + '/fl')
            t.world(d, d + '/fl'); v, b = t.session(d); s, one, two = recipe(v, b); crash = v.pr.poll() is not None or b.dead; v.stop(); again = ''
            if two and not i and not os.environ.get('ONLY'):
                v, b = t.session(d); r = lever(v, b); time.sleep(1); again = f' | after a restart: button throws {r}, data {data(v, n.J)} {data(v, JUKE)}, up {v.pr.poll() is None}'; v.stop()
            for k, x in enumerate((1, one, two, crash)): tally[k] += bool(x)
            print(f'type {kind} run {i+1}: button {"OK" if one else "FAILED"} CCE {"OK" if two else "FAILED"}{" CRASHED" if crash else ""} | {s}{again} | load {os.getloadavg()[0]:.1f}', flush=True)
    print('DONE runs %d, button %d, CCE shulker %d, crashes %d' % tuple(tally), flush=True)


if __name__ == '__main__': main()
