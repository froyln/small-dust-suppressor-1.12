#!/usr/bin/env python3
"""Join a south net and a north net into the two-comparator machine.

usage: make_pair_schematic.py SOUTH NORTH OUT.schematic
       make_pair_schematic.py SOUTH chest OUT.schematic     (only the south half, for the chest recipe)
       make_pair_schematic.py NET mini OUT.schematic        (a net that also fills the space around the chest)

The south comparator is at (0, 0, 0), the jukebox at (0, 0, -2) and the north
comparator at (0, 0, -4). A 3 wide corridor between the nets opens to the east.
"""
import gzip, struct, sys
from make_schematic import IDS, string, tag

CLAY, FLOOR_FROM = (159, 9), 1


def cells(net, side):
    """Yield (position, digit). side is 1 for the south net and -1 for the north net."""
    x0, x1, y0, y1, r, digits = open(net).read().split()
    x0, x1, y0, y1, r = map(int, (x0, x1, y0, y1, r))
    w, l = x1 - x0 + 1, 2*r + 1
    assert len(digits) == w*(y1 - y0 + 1)*l, 'net has the wrong size'
    first = 0 if side > 0 else -4 - 2*r  # each comparator sits on the corridor edge of its net
    for i, digit in enumerate(digits):
        yield (x0 + i % w, y0 + i//(w*l), first + i//w % l), digit


def pair(south, north):
    """Return {position: (block id, data)} relative to the south comparator."""
    blocks = {}
    for net, side in (south, 1), (north, -1):
        blocks.update((p, IDS[d]) for p, d in cells(net, side) if d != '0')
    east = max(x for x, _, _ in blocks)
    parts = {(x, -1, z): CLAY for x in range(FLOOR_FROM, east + 1) for z in (-3, -2, -1)}
    parts[0, -1, -2] = CLAY  # lets you place the shulker
    parts[0, 0, -2] = (84, 0)
    for z in (-1, -3):
        parts[0, 0, z], parts[0, 1, z] = CLAY, (69, 13)  # block with the lever that stays ON
    parts[1, 0, 1] = parts[1, 0, -5] = (5, 0)  # switch blocks, wood
    assert not parts.keys() & blocks.keys(), 'a net overlaps a fixed part'
    return blocks | parts


def chest(south):
    """Return the south half with a chest instead of the jukebox."""
    blocks = {p: IDS[d] for p, d in cells(south, 1) if d != '0'}
    east = max(x for x, _, _ in blocks)
    parts = {(x, -1, z): CLAY for x in range(FLOOR_FROM, east + 1) for z in (-2, -1)}
    parts |= {(0, -1, -2): CLAY, (0, 0, -2): (54, 5), (0, 0, -1): CLAY, (0, 1, -1): (69, 13), (1, 0, 1): (5, 0),
              (-1, 1, -2): (5, 0),  # holds the button above the shulker
              (1, 1, -3): (5, 0)}  # holds the jukebox of the last part
    assert not parts.keys() & blocks.keys(), 'the net overlaps a fixed part'
    return blocks | parts


def wrapped(net):
    """Return the chest machine whose net also fills the space around the chest. The net file starts at z = -2."""
    blocks = {(x, y, z - 2): IDS[d] for (x, y, z), d in cells(net, 1) if d != '0'}
    # the switch block is above the first dust in the newer nets, where it opens three links instead of one
    switch = (0, 1, 1) if (1, 0, 1) in blocks else (1, 0, 1)
    parts = {(0, 0, -2): (54, 5), (0, 1, -1): (69, 13), switch: (5, 0)}
    assert not parts.keys() & blocks.keys(), 'the net overlaps a fixed part'
    # you load, break and place everything through this opening, from the north
    assert not {(1, y, z) for y in (-1, 0, 1, 2) for z in (-2, -1)} & blocks.keys(), 'the opening is blocked'
    # the button looks for support above itself first, and then never asks the shulker, which is what throws
    assert blocks.get((0, 2, -2)) != CLAY, 'a full block above the button'
    # planks that hold the button above the shulker, and the jukebox and second plank
    return blocks | parts | {(-1, 1, -2): (5, 0), (1, 1, -3): (5, 0)}


def schematic(blocks):
    """Return (schematic bytes, lowest corner relative to the south comparator)."""
    low = [min(p[k] for p in blocks) for k in range(3)]
    w, h, l = (max(p[k] for p in blocks) - low[k] + 1 for k in range(3))
    ids, data = bytearray(w*h*l), bytearray(w*h*l)
    for (x, y, z), (block, meta) in blocks.items():
        i = ((y - low[1])*l + z - low[2])*w + x - low[0]
        ids[i], data[i] = block, meta
    size = lambda n: struct.pack('>h', n)
    whole = lambda n: struct.pack('>i', n)
    name = {84: 'jukebox', 54: 'chest'}[blocks[0, 0, -2][0]]
    box = (tag(3, 'x', whole(-low[0])) + tag(3, 'y', whole(-low[1])) + tag(3, 'z', whole(-2 - low[2]))
           + tag(8, 'id', string('minecraft:' + name)) + b'\0')
    return tag(10, 'Schematic', tag(2, 'Width', size(w)) + tag(2, 'Height', size(h)) + tag(2, 'Length', size(l))
               + tag(8, 'Materials', string('Alpha')) + tag(7, 'Blocks', whole(len(ids)) + ids)
               + tag(7, 'Data', whole(len(data)) + data) + tag(9, 'Entities', b'\x0a' + whole(0))
               + tag(9, 'TileEntities', b'\x0a' + whole(1) + box) + b'\0'), low, (w, h, l)


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    one = {'chest': chest, 'mini': wrapped}.get(sys.argv[2])
    blocks = one(sys.argv[1]) if one else pair(*sys.argv[1:3])
    data, low, size = schematic(blocks)
    with open(sys.argv[3], 'wb') as f:
        f.write(gzip.compress(data, mtime=0))
    count = lambda block: sum(b[0] == block for b in blocks.values())
    print('size', *size, '| dust', count(55), 'terracotta', count(159), 'slabs', count(44))
    print('lowest corner relative to the south comparator:', *low)
