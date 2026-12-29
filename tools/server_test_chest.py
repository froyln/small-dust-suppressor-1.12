#!/usr/bin/env python3
"""The recipe with a chest instead of a jukebox: one shot less, and no disc. Then use a button as the suppressor.

usage: server_test_chest.py SERVER_DIR WORK_DIR WORLD_DIR RUNS X,Y,Z...   (same arguments as server_test_9.py)
"""
import os, sys, time
import server_test as t, server_test_9 as n

BUTTON, HOLD, SUPPORT, TOP, KON = (2000, 61, 1998), (1999, 61, 1998), (2001, 61, 1998), (2001, 62, 1998), (2000, 61, 1999)
cce = lambda v: v.count('Caused by: java.lang.ClassCastException')
put = lambda v, b, what: v.cmd(f'execute {t.NAME} ~ ~ ~ setblock {" ".join(map(str, t.at(b)))} minecraft:{what}', r'Block placed|.*rror.*|Failed.*|The block.*')


def lever(v, b):
    h = cce(v); b.slot(8); time.sleep(.2); b.use(KON, 1); time.sleep(.6); return cce(v) - h


def recipe(v, b):
    for i, x in enumerate(('planks 16', 'comparator 16', 'lever 16', 'stone_button 4', 'purple_shulker_box 1')): v.cmd(f'replaceitem entity {t.NAME} slot.hotbar.{i} minecraft:{x}')
    if not v.block(n.J, 'chest -1'): put(v, n.J, 'chest')
    s, k, ok = n.shoot(v, b); log = f'load {s}, '; misses = k - 1 + (not ok)
    if not ok: return log, misses, False
    h = v.so(); b.slot(8); time.sleep(.2); b.dig(n.J, swings=20); time.sleep(1); log += f'chest {v.so() - h}, '
    if v.pr.poll() is not None or not v.block(n.J, 'air'): return log + 'chest not broken', misses + 1, False
    put(v, HOLD, 'planks'); put(v, SUPPORT, 'planks'); put(v, TOP, 'unpowered_comparator'); put(v, BUTTON, 'air')
    b.slot(4); time.sleep(.2); b.use((2000, 60, 1999), 2); time.sleep(.6)
    m = v.cmd(f'execute {t.NAME} ~ ~ ~ blockdata {" ".join(map(str, t.at(n.J)))} {{}}', r'data tag did not change.*|not a data.*|Failed.*|updated.*')
    bad = bool(m and 'minecraft:chest' in m[0] and v.block(n.J, 'purple_shulker_box -1')); log += f'shulker with chest data {bad}, '
    b.slot(3); time.sleep(.2); b.use(HOLD, 5); time.sleep(.6); log += f'button {v.block(BUTTON, "stone_button -1")}, lever throws {lever(v, b)} {lever(v, b)}, '
    h = cce(v); b.dig(SUPPORT); time.sleep(.8); up = v.block(TOP, 'unpowered_comparator -1') and v.block(SUPPORT, 'air'); log += f'support broken throws {cce(v) - h} comparator {"FLOATS" if up else "popped"}'
    time.sleep(3); return log, misses, bad and up and v.pr.poll() is None


if __name__ == '__main__':
    n.recipe = recipe; real = t.session; n.main()
    if os.environ.get('RELOAD'):  # start again with the world of the last run: does it survive a restart?
        v, b = real(os.path.abspath(sys.argv[2])); r = lever(v, b); time.sleep(2); print('after a restart: lever throws', r, 'server up', v.pr.poll() is None); v.stop()
