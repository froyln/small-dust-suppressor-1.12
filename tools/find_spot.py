#!/usr/bin/env python3
"""Find where to paste the self-resetting suppressor near a position.

usage: find_spot.py X Y Z [mini|flat|chest7|chest|13|19|pair|pair9]     (where you want the comparator, in any dimension)

It uses the 9x9x9 machine, which needs special Java settings. Add 13 for the 13x13x13 one,
which has more reserve. Add chest for a machine that needs no special settings, 9x9x10. chest7
is a smaller version of it, 7x9x10 or 8x9x10, with less reserve. flat is 7 high, 8 to 10x7x10.
mini is the smallest, 7x9x6 to 7x9x8 plus one plank: its net also fills the space around the chest.
Add pair for the older two-comparator machine, which needs no special Java settings.
pair9 is a smaller version of it, 9x9x17, with less reserve.
19 is the older 19x19x19 machine, which pair replaces.

Redstone dust updates its neighbours in an order that comes from a hash of the
coordinates, x + 31*y + 961*z. Two parts of that number matter: the lowest 5
bits, and the 5 bits above bit 16. The tables list the values where the simulator
measured enough nested updates for both shots: 1600 for size 9, 2100 for size 13,
7400 (block shot) and 4000 (comparator shot) for size 19. See docs/positions.md
for the two-comparator machine.
"""
import sys

# schematic type -> {high bits: [low bits]}
GOOD_9 = {
    0: {0: [30], 8: [6, 22], 16: [14], 24: [6, 22]},
    1: {1: [2], 9: [10], 17: [18], 25: [26]},
    2: {2: [23], 10: [15], 18: [7], 26: [31]},
    3: {3: [27], 11: [19], 19: [11], 27: [3]},
    4: {4: [31], 12: [7, 23], 20: [15], 28: [7, 23]},
    5: {5: [28], 13: [20], 21: [12], 29: [4]},
    6: {6: [23], 14: [15], 22: [7], 30: [31]},
    7: {7: [27, 28], 15: [4, 19, 20], 23: [11, 12], 31: [3, 4, 20]},
}
GOOD_13 = {
    0: {0: [30], 8: [6, 22], 16: [14], 24: [6, 22]},
    1: {1: [2, 18], 9: [10], 17: [2, 18], 25: [26]},
    2: {2: [23], 10: [15], 18: [7], 26: [31]},
    3: {3: [27], 11: [19], 19: [11], 27: [3]},
    4: {4: [31], 12: [7], 20: [15], 28: [23]},
    5: {5: [28], 13: [20], 21: [12], 29: [4]},
    6: {6: [23], 14: [15], 22: [7], 30: [31]},
    7: {7: [28], 15: [4, 20], 23: [12], 31: [4, 20]},
}
GOOD_19 = {5: {13: [20], 29: [4]}}
GOOD_PAIR = {  # type 5 is the first one, for 2000 60 2000. Type 8 covers the rest of its strips
    0: {0: [3], 8: [11], 16: [19], 24: [27]},
    1: {1: [4], 9: [12], 17: [20], 25: [28]},
    2: {2: [3], 10: [11], 18: [19], 26: [27]},
    3: {3: [4], 11: [12], 19: [20], 27: [28]},
    4: {4: [12], 12: [20], 20: [28], 28: [4]},
    5: {13: [20], 29: [4]},
    6: {6: [12], 14: [20], 22: [28], 30: [4]},
    7: {7: [14, 30], 15: [22], 23: [14, 30], 31: [6]},
    8: {5: [4], 13: [12], 21: [20], 29: [28]},
}
GOOD_PAIR9 = GOOD_PAIR | {4: {4: [15, 31], 12: [23], 20: [15, 31], 28: [7]}}
GOOD_CHEST7 = {  # both shots 1180 or more
    0: {0: [4, 20], 8: [12], 16: [4, 20], 24: [28]},
    1: {1: [0], 9: [8], 17: [16], 25: [24]},  # the other spots of 1200 need too many dust updates: 0 of 3
    2: {2: [24], 10: [0, 16], 18: [8], 26: [0, 16]},
    3: {3: [20], 11: [12], 19: [4], 27: [28]},
    4: {4: [31], 12: [7], 20: [15], 28: [23]},
    5: {5: [28], 13: [4, 20], 21: [12], 29: [4, 20]},
    6: {6: [4, 12, 20, 26, 28], 14: [2, 4, 12, 18, 20, 28], 22: [4, 10, 12, 20, 28], 30: [2, 4, 12, 18, 20, 28]},
    7: {7: [30], 15: [6], 23: [14], 31: [22]},
}
GOOD_FLAT = {  # only the best spots of each net
    0: {0: [27], 8: [3], 16: [11], 24: [19]},
    1: {1: [27], 9: [3], 17: [11], 25: [19]},
    2: {2: [5, 21], 10: [13], 18: [5, 21], 26: [29]},
    3: {3: [2, 18], 11: [10], 19: [2, 18], 27: [26]},
    4: {4: [31], 12: [7], 20: [15], 28: [23]},
    5: {5: [28], 13: [4, 20], 21: [12], 29: [4, 20]},
    6: {6: [1], 14: [9], 22: [17], 30: [25]},
    7: {7: [28], 15: [4], 23: [12], 31: [20]},
}
GOOD_MINI = {  # only the best spots of each net
    0: {0: [27], 8: [3, 19], 16: [11], 24: [3, 19]},
    1: {1: [28], 9: [4, 20], 17: [12], 25: [4, 20]},
    2: {2: [27], 10: [3, 19], 18: [11], 26: [3, 19]},
    3: {3: [2], 11: [10], 19: [18], 27: [26]},
    4: {4: [1], 12: [9], 20: [17], 28: [25]},
    5: {5: [28], 13: [4, 20], 21: [12], 29: [4, 20]},
    6: {6: [7, 23], 14: [15], 22: [7, 23], 30: [31]},
    7: {7: [4, 20], 15: [12], 23: [4, 20], 31: [28]},
}
# size -> (table, lowest corner of the schematic relative to the comparator, how far to look in Z, size in blocks)
SIZES = {9: (GOOD_9, (-3, -5, -4), 24, (9,)*3),
         13: (GOOD_13, (-5, -7, -6), 24, (13,)*3),
         19: (GOOD_19, (-8, -10, -9), 600, (19,)*3),
         'pair': (GOOD_PAIR, (-4, -6, -12), 24, (11, 11, 21)),
         'pair9': (GOOD_PAIR9, (-3, -5, -10), 24, (9, 9, 17)),
         'chest': (GOOD_PAIR9, (-3, -5, -3), 24, (9, 9, 10)),  # the south half of pair9
         'chest7': (GOOD_CHEST7, (-2, -5, -3), 24, (8, 9, 10)),  # types 0, 1 and 4 are 8 wide, the others 7
         'flat': (GOOD_FLAT, (-4, -4, -3), 24, (11, 7, 10)),
         'mini': (GOOD_MINI, (-2, -5, -3), 24, (7, 9, 9))}  # 6 to 8 long, plus one plank in front
REACH = 24


def corner(size, kind):
    """Return the lowest corner of this schematic relative to the comparator."""
    x, y, z = SIZES[size][1]
    if size == 'flat':  # these nets differ in width
        x = {1: -4, 3: -2}.get(kind, -3)
    return x, y, z


def number(x, y, z):
    return x + 31*y + 961*z


def works(x, y, z, size=9):
    """Return the schematic type that works with the comparator here, or None."""
    good, low, _, box = SIZES[size]
    lo = [c + d - 1 for c, d in zip((x, y, z), low)]
    first, last = number(*lo) >> 16, number(*(c + d + 1 for c, d in zip(lo, box))) >> 16
    if first != last:  # the high bits change inside the machine
        return None
    for kind, table in good.items():
        if number(x, y, z) & 31 in table.get(first & 31, ()):
            return kind
    return None


def find(x, y, z, size=9):
    """Return (type, comparator position) for the closest spot that works."""
    side, up, far = range(-REACH, REACH + 1), range(-3, 4), SIZES[size][2]
    for a, b, c in sorted(((a, b, c) for a in side for b in up for c in range(-far, far + 1)),
                          key=lambda m: m[0]**2 + 4*m[1]**2 + m[2]**2):
        spot = x + a, y + b, z + c
        if 1 <= spot[1] + SIZES[size][1][1] <= 255 - SIZES[size][3][1]:
            kind = works(*spot, size)
            if kind is not None:
                return kind, spot
    return None


def check():
    for size in SIZES:  # all tested in the real game
        assert works(2000, 60, 2000, size) == 5
        assert works(2001, 60, 2000, size) is None


if __name__ == '__main__':
    check()
    if len(sys.argv) not in (4, 5) or sys.argv[4:] not in ([], ['9'], ['13'], ['19'], ['pair'], ['pair9'], ['chest'], ['chest7'], ['flat'], ['mini']):
        sys.exit(__doc__)
    size = (sys.argv[4:] or ['9'])[0]
    size = int(size) if size.isdigit() else size
    hit = find(*map(int, sys.argv[1:4]), size)
    if not hit:
        sys.exit('No spot found. Keep Y between 13 and 240.')
    kind, (x, y, z) = hit
    print(f'schematic:               schematics/size_{size}/type{kind}.schematic')
    parts = [('lowest corner', *corner(size, kind)), ('comparator', 0, 0, 0), ('block 1', 0, -1, 0),
             ('lever on block 1', 1, -1, 0), ('switch block', *((0, 1, 1) if size == 'mini' else (1, 0, 1))), ('jukebox', 0, 0, -2), ('lever, stays ON', 0, 1, -1)]
    if size in ('pair', 'pair9'):
        parts[1:] = [(f'{side} {name}', a, b, -4 - c if side == 'north' else c)
                     for side in ('south', 'north') for name, a, b, c in parts[1:] if name != 'jukebox'] + [('jukebox', 0, 0, -2)]
    if size in ('chest', 'chest7', 'flat', 'mini'):
        parts[5] = ('chest', 0, 0, -2)
        parts += [('button', 0, 1, -2), ('second plank', 1, 1, -2), ('second comparator', 1, 2, -2), ('jukebox', 1, 2, -3)]
    for name, a, b, c in parts:
        print(f'{name + ":":25}{x+a} {y+b} {z+c}')
