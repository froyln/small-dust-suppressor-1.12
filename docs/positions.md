# Positions

**You can build it almost anywhere, in any dimension.** Pick a position, and the finder gives the closest spot that works and which schematic to paste there:

```bash
python3 tools/find_spot.py 5000 70 5000 chest
```

It prints the schematic, the paste corner and the position of every part. In 5,000 random positions at Y 60 every size always found a spot. The distance is a straight line from the position you ask for:

| | `mini` | `chest7` | `flat` | `java` | `chest` | `9x9x17` | `11x11x21` |
|---|---|---|---|---|---|---|---|
| Middle case, blocks | 3.7 | 3.7 | 4.4 | 4.4 | 5.1 | 5.7 | 6.5 |
| Farthest | 11.5 | 14.3 | 12.2 | 11.5 | 12.9 | 14.4 | 15.8 |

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

## Strength per type: `java` and 13 x 13 x 13

The weaker of the two shots, measured by the simulator in the weakest strip of each type:

| Type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 9 x 9 x 9 | 1629 | 1735 | 1770 | 1679 | 1622 | 1763 | 1738 | 1700 |
| 13 x 13 x 13 | 2270 | 2177 | 2407 | 2155 | 2247 | 2168 | 2694 | 2237 |

These numbers are for the best spot in the strip. The finder accepts 1,600 or more for size 9, and 2,100 or more for size 13.

## The two-comparator machine

It has its own set of nine schematics. Each half of the machine needs its own order, so a schematic works at one value of the lowest 5 bits per strip (type 7 at two in some strips).

| Type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Strips, repeating every 16 | 0, 8 | 1, 9 | 2, 10 | 3, 11 | 4, 12 | 13 | 6, 14 | 7, 15 | 5, 13 |
| Disc shot | 1392 | 1458 | 1643 | 1589 | 1650 | 1415 | 1610 | 1469 | 1645 |
| Dust calls at depth 1,000, disc shot | 3657 | 3988 | 4201 | 3927 | 3509 | 3915 | 4330 | 4389 | 3514 |
| Jukebox shot | 1815 | 2242 | 2139 | 1946 | 1670 | 2365 | 2048 | 2024 | 1888 |

The 9 x 9 x 17 size has the same nine types:

| Type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Disc shot | 1239 | 1275 | 1290 | 1249 | 1281 | 1262 | 1222 | 1222 | 1206 |
| Dust calls at depth 1,000, disc shot | 3899 | 4128 | 4524 | 4324 | 4282 | 3884 | 4585 | 4610 | 4178 |
| Jukebox shot | 1352 | 1603 | 1502 | 1402 | 1464 | 1569 | 1401 | 1440 | 1417 |

Type 5 is the first one, made for `2000 60 2000`. Type 8 covers the rest of its strips.

## The chest machines

Measured by the simulator at every position the script gives. Each number is the worst of those positions. "Updates" is the number of dust updates to reach a depth of 1,000, in the worse of the two shots: fewer is better, and more than about 4,000 needs more depth.

**`chest`**, the south half of `9x9x17`. It uses the same nine types at the same comparator positions.

| Type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Block 1 shot | 1,488 | 1,793 | 1,574 | 1,547 | 1,662 | 1,739 | 1,585 | 1,588 | 1,627 |
| Chest shot | 1,352 | 1,603 | 1,502 | 1,402 | 1,464 | 1,569 | 1,401 | 1,440 | 1,417 |
| Updates | 6,077 | 6,581 | 6,016 | 5,624 | 4,718 | 4,646 | 7,417 | 6,275 | 5,633 |

**`chest7`**

| Type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Block 1 shot | 1,330 | 1,436 | 1,354 | 1,422 | 1,383 | 1,481 | 1,337 | 1,349 |
| Chest shot | 1,197 | 1,243 | 1,205 | 1,265 | 1,255 | 1,305 | 1,208 | 1,187 |
| Updates | 4,895 | 6,182 | 4,594 | 4,254 | 4,298 | 3,962 | 5,720 | 4,992 |

**`flat`**

| Type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Block 1 shot | 1,348 | 1,265 | 1,358 | 1,284 | 1,260 | 1,319 | 1,475 | 1,367 |
| Chest shot | 1,237 | 1,168 | 1,226 | 1,131 | 1,137 | 1,180 | 1,344 | 1,219 |
| Updates | 4,460 | 3,820 | 3,953 | 4,040 | 3,919 | 4,469 | 4,471 | 5,097 |

**`mini`**

| Type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Block 1 shot | 1,332 | 1,352 | 1,375 | 1,164 | 1,327 | 1,213 | 1,357 | 1,211 |
| Chest shot | 1,191 | 1,264 | 1,250 | 1,090 | 1,224 | 1,126 | 1,287 | 1,234 |
| Updates | 4,768 | 3,706 | 3,944 | 3,103 | 3,352 | 3,312 | 3,976 | 4,187 |

## Dimensions

The dimension does not change the number, so the same coordinates work in the Overworld, the Nether and the End. In the Nether, do not divide the coordinates by 8. Clear the area first, and keep water and lava away.
