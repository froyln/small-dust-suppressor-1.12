#!/usr/bin/env python3
"""Find where to paste the 13x13x13 self-resetting suppressor near a position.

usage: find_spot.py X Y Z     (where you want the comparator, in any dimension)

Redstone dust updates its neighbours in an order that comes from a hash of the
coordinates, x + 31*y + 961*z. Two parts of that number matter: the lowest 5
bits, and the 5 bits above bit 16. GOOD lists the values where the simulator
measured at least 2100 nested updates for both shots.
"""
import sys

# schematic type -> {high bits: [low bits]}
GOOD = {
    0: {0: [30], 8: [6, 22], 16: [14], 24: [6, 22]},
    1: {1: [2, 18], 9: [10], 17: [2, 18], 25: [26]},
    2: {2: [23], 10: [15], 18: [7], 26: [31]},
    3: {3: [27], 11: [19], 19: [11], 27: [3]},
    4: {4: [31], 12: [7], 20: [15], 28: [23]},
    5: {5: [28], 13: [20], 21: [12], 29: [4]},
    6: {6: [23], 14: [15], 22: [7], 30: [31]},
    7: {7: [28], 15: [4, 20], 23: [12], 31: [4, 20]},
}
CORNER = (-5, -7, -6)  # lowest corner of the schematic, relative to the comparator
SIZE = 13
REACH = 24


def number(x, y, z):
    return x + 31*y + 961*z


def works(x, y, z):
    """Return the schematic type that works with the comparator here, or None."""
    lo = [c + d - 1 for c, d in zip((x, y, z), CORNER)]
    first, last = number(*lo) >> 16, number(*(c + SIZE + 1 for c in lo)) >> 16
    if first != last:  # the high bits change inside the machine
        return None
    for kind, table in GOOD.items():
        if number(x, y, z) & 31 in table.get(first & 31, ()):
            return kind
    return None


def find(x, y, z):
    """Return (type, comparator position) for the closest spot that works."""
    side, up = range(-REACH, REACH + 1), range(-3, 4)
    for a, b, c in sorted(((a, b, c) for a in side for b in up for c in side),
                          key=lambda m: m[0]**2 + 4*m[1]**2 + m[2]**2):
        spot = x + a, y + b, z + c
        if 1 <= spot[1] + CORNER[1] <= 255 - SIZE:
            kind = works(*spot)
            if kind is not None:
                return kind, spot
    return None


def check():
    assert works(2000, 60, 2000) == 5  # tested in the real game
    assert works(2001, 60, 2000) is None


if __name__ == '__main__':
    check()
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    hit = find(*map(int, sys.argv[1:]))
    if not hit:
        sys.exit('No spot found. Keep Y between 8 and 249.')
    kind, (x, y, z) = hit
    print(f'schematic:         schematics/any_position/type{kind}.schematic')
    for name, a, b, c in (('lowest corner', *CORNER), ('comparator', 0, 0, 0), ('block 1', 0, -1, 0),
                          ('lever on block 1', 1, -1, 0), ('switch block', 1, 0, 1), ('jukebox', 0, 0, -2),
                          ('lever, stays ON', 0, 1, -1)):
        print(f'{name + ":":19}{x+a} {y+b} {z+c}')
