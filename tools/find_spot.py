#!/usr/bin/env python3
"""Find where to paste the 13x13x13 self-resetting suppressor near a position.

usage: find_spot.py X Y Z     (where you want the comparator; any dimension)

Redstone dust strength depends on the order in which each dust updates its
neighbours, and that order comes from the hash of the block coordinates. A spot
is accepted only if every dust has the same order as at the tested position.
"""
import gzip, os, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
# schematic -> comparator position it was tuned and tested at
TESTED = {}  # FILLED
CORNER = (-5, -7, -6)  # lowest corner of the schematic, relative to the comparator
SIDES = [(0,0,0),(0,-1,0),(0,1,0),(0,0,-1),(0,0,1),(-1,0,0),(1,0,0)]
REACH = 24


def dust_cells(name):
    d = gzip.open(os.path.join(HERE, name)).read()
    short = lambda k: struct.unpack('>h', d[d.index(k) + len(k):][:2])[0]
    w, l = short(b'\x02\x00\x05Width'), short(b'\x02\x00\x06Length')
    i = d.index(b'\x07\x00\x06Blocks') + 9
    n = struct.unpack('>i', d[i:i+4])[0]
    return [(j % w + CORNER[0], j // (w*l) + CORNER[1], j // w % l + CORNER[2])
            for j, b in enumerate(d[i+4:i+4+n]) if b == 55]


def order(x, y, z):
    """The order Java's HashSet gives a dust and its six neighbours."""
    def bucket(o):
        h = ((y+o[1] + (z+o[2])*31)*31 + x+o[0]) & 0xffffffff
        return (h ^ h >> 16) & 15
    return sorted(range(7), key=lambda i: bucket(SIDES[i]))


def find(X, Y, Z):
    designs = [(n, p, [(c, order(*(a+b for a, b in zip(p, c)))) for c in dust_cells(n)]) for n, p in TESTED.items()]
    r = range(-REACH, REACH+1)
    moves = sorted(((a, b, c) for a in r for b in range(-3, 4) for c in r), key=lambda m: m[0]**2 + 4*m[1]**2 + m[2]**2)
    for m in moves:
        o = (X+m[0], Y+m[1], Z+m[2])
        if o[1] + CORNER[1] < 1 or o[1] + CORNER[1] + 12 > 254:
            continue
        for name, _, cells in designs:
            if all(order(o[0]+c[0], o[1]+c[1], o[2]+c[2]) == want for c, want in cells):
                return name, o
    return None


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    hit = find(*map(int, sys.argv[1:]))
    if not hit:
        sys.exit('No spot found: keep Y between 8 and 249.')
    name, (x, y, z) = hit
    print('schematic:      ', name)
    print('lowest corner:  ', x+CORNER[0], y+CORNER[1], z+CORNER[2])
    print('comparator:     ', x, y, z)
    print('block under it: ', x, y-1, z)
    print('lever on side:  ', x+1, y-1, z)
    print('switch block:   ', x+1, y, z+1)
    print('jukebox:        ', x, y, z-2)
