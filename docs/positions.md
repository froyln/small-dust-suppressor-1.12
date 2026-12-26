# Positions

**You can build it almost anywhere, in any dimension.** Pick a position, and the finder gives the closest spot that works and which of the eight schematics to paste there:

```bash
python3 tools/find_spot.py 5000 70 5000
```

It prints the schematic, the paste corner and the position of every part. In 300 random positions it always found a spot. The comparator moved 4 blocks at the middle of the results and 11 at most, or 12 with the bigger machine.

Do not rotate or mirror the schematic.

## Why position matters

When redstone dust changes, 1.12 puts its position and its six neighbours in a Java `HashSet`, then updates them in the order of that set. The order comes from the block coordinates:

```
number = x + 31*y + 961*z
bucket = (number XOR (number >> 16)) & 15     (or & 31 after the set has grown)
```

The same dust layout therefore nests thousands of updates in one place and only a few hundred in another.

Two parts of the number matter:

- **The lowest 5 bits.** They change with every block. Moving a few blocks gives any value.
- **The 5 bits above bit 16.** They stay the same for a strip about 68 blocks wide in z, then change.

The original machine alone was strong enough at only 14 of 3,000 random positions. Strips behave alike every 8 strips, so eight layouts, one per strip type, cover everything. The original is type 5. The 9 x 9 x 9 and 13 x 13 x 13 machines each have their own eight.

The finder also skips places where the strip changes inside the machine.

## Strength per type

The weaker of the two shots, measured by the simulator in the weakest strip of each type:

| Type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 9 x 9 x 9 | 1629 | 1735 | 1770 | 1679 | 1622 | 1763 | 1738 | 1700 |
| 13 x 13 x 13 | 2270 | 2177 | 2407 | 2155 | 2247 | 2168 | 2694 | 2237 |

These numbers are for the best spot in the strip. The finder accepts 1,600 or more for size 9, and 2,100 or more for size 13.

## Dimensions

The dimension does not change the number, so the same coordinates work in the Overworld, the Nether and the End. In the Nether, do not divide the coordinates by 8. Clear the area first, and keep water and lava away.
