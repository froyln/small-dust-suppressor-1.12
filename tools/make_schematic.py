#!/usr/bin/env python3
"""Turn a net file from the search tool into a schematic.

usage: make_schematic.py NET OUT.schematic

Adds the jukebox, the lever that stays ON and the switch block.
"""
import gzip, struct, sys

IDS = {'0': (0, 0), '1': (159, 9), '2': (55, 0), '3': (44, 8)}  # air, cyan terracotta, dust, top stone slab
FIXED = {(0, 0, -2): (84, 0), (0, 1, -1): (69, 13), (1, 0, 1): (5, 0)}  # jukebox, lever, switch block


def tag(kind, name, data):
    return bytes([kind]) + string(name) + data


def string(s):
    return struct.pack('>H', len(s)) + s.encode()


def convert(net):
    """Return (schematic bytes, lowest corner relative to the comparator)."""
    x0, x1, y0, y1, r, cells = open(net).read().split()
    x0, x1, y0, y1, r = map(int, (x0, x1, y0, y1, r))
    w, h, l = x1 - x0 + 1, y1 - y0 + 1, 2*r + 1
    assert len(cells) == w*h*l, 'net has the wrong size'
    ids = [IDS[c] for c in cells]
    at = lambda x, y, z: ((y - y0)*l + z + r)*w + x - x0
    for pos, block in FIXED.items():
        assert ids[at(*pos)] == (0, 0), 'net overlaps a fixed part'
        ids[at(*pos)] = block
    array = lambda k: struct.pack('>i', len(ids)) + bytes(b[k] for b in ids)
    size = lambda n: struct.pack('>h', n)
    whole = lambda n: struct.pack('>i', n)
    jukebox = (tag(3, 'x', whole(-x0)) + tag(3, 'y', whole(-y0)) + tag(3, 'z', whole(r - 2))
               + tag(8, 'id', string('minecraft:jukebox')) + b'\0')
    return tag(10, 'Schematic', tag(2, 'Width', size(w)) + tag(2, 'Height', size(h)) + tag(2, 'Length', size(l))
               + tag(8, 'Materials', string('Alpha')) + tag(7, 'Blocks', array(0)) + tag(7, 'Data', array(1))
               + tag(9, 'Entities', b'\x0a' + whole(0)) + tag(9, 'TileEntities', b'\x0a' + whole(1) + jukebox)
               + b'\0'), (x0, y0, -r)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    data, corner = convert(sys.argv[1])
    with open(sys.argv[2], 'wb') as f:
        f.write(gzip.compress(data, mtime=0))
    print('lowest corner relative to the comparator:', *corner)
