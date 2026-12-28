#!/usr/bin/env python3
"""Make the snow cascade, folded into lanes.

usage: make_cascade_schematic.py STAGES PER_LANE OUT.schematic     (PER_LANE is even)

One stage: a trapdoor with 8 snow layers and a torch on it, 6 dust and 2 powered rails that lead to the next snow.
Every stage moves 6 blocks in X and 3 in Z. Lanes run along Z, 12 blocks apart.
"""
import gzip, sys
from make_pair_schematic import schematic

CLAY, TRAP, SNOW, TORCH, DUST, RAIL = (159, 9), (96, 8), (78, 7), (76, 5), 55, (27, 9)


def moves(per_lane):
    """Yield the direction of every stage in X and Z, for ever."""
    dx, dz, count = 1, 1, per_lane + 1
    while True:
        for _ in range(count):  # zigzag along the lane, ending on its east side
            yield dx, dz
            dx = -dx
        yield 1, dz  # two steps east into the next lane, which runs back
        dz = -dz
        yield 1, dz
        dx, count = -1, per_lane


def cascade(stages, per_lane):
    b = {}

    def put(p, block):
        assert p not in b, f'overlap at {p}'
        b[p] = block

    def loaded(x, z, torch=False):
        put((x, 0, z), TRAP); put((x, 1, z), SNOW)
        if torch: put((x, 2, z), TORCH)

    x = z = 0
    for _, (dx, dz) in zip(range(stages), moves(per_lane)):
        loaded(x, z, True)
        path = [(x, z + dz*i) for i in (1, 2, 3)] + [(x + dx*i, z + 3*dz) for i in (1, 2, 3, 4, 5)]
        for i, (a, c) in enumerate(path):
            y = 2 if i == 0 else 1  # the first dust is as high as the torch
            for h in range(y): put((a, h, c), CLAY)
            put((a, y, c), (DUST, 15 - i) if i < 6 else RAIL)
        x, z = x + 6*dx, z + 3*dz
    # the trigger: two more snow blocks, block 1 with the comparator on it, the jukebox, and a floor to stand on
    loaded(1, 0); loaded(2, 0)
    put((3, 1, 0), (5, 0)); put((3, 2, 0), (149, 3)); put((4, 1, 0), CLAY); put((4, 2, 0), (84, 0))
    for a in range(1, 6):
        for c in (-1, -2): put((a, 0, c), CLAY)
    return b


if __name__ == '__main__':
    if len(sys.argv) != 4: sys.exit(__doc__)
    # schematic() puts the jukebox data at (0, 0, -2)
    blocks = {(x - 4, y - 2, z - 2): b for (x, y, z), b in cascade(int(sys.argv[1]), int(sys.argv[2])).items()}
    data, low, size = schematic(blocks)
    with open(sys.argv[3], 'wb') as f:
        f.write(gzip.compress(data, mtime=0))
    count = lambda *ids: sum(b[0] in ids for b in blocks.values())
    print('size', *size, '| dust', count(55), 'rails', count(27), 'trapdoors', count(96), 'torches', count(76), 'terracotta', count(159))
    print('jukebox relative to the lowest corner:', -low[0], -low[1], -2 - low[2])
