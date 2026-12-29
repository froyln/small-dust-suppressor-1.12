# Schematics

All files are `.schematic` for Minecraft 1.12. Do not rotate or mirror them, because redstone dust depends on its coordinates.

## Current machine: 9 x 9 x 9

Pick the file with [the position script](../docs/use-the-script.md). A version pasted at the wrong place is usually too weak.

| File | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|
| [size_9/type0.schematic](size_9/type0.schematic) | 245 | 183 | 99 |
| [size_9/type1.schematic](size_9/type1.schematic) | 253 | 159 | 122 |
| [size_9/type2.schematic](size_9/type2.schematic) | 239 | 155 | 109 |
| [size_9/type3.schematic](size_9/type3.schematic) | 244 | 141 | 130 |
| [size_9/type4.schematic](size_9/type4.schematic) | 224 | 148 | 101 |
| [size_9/type5.schematic](size_9/type5.schematic) | 251 | 148 | 136 |
| [size_9/type6.schematic](size_9/type6.schematic) | 246 | 149 | 118 |
| [size_9/type7.schematic](size_9/type7.schematic) | 250 | 164 | 113 |

Each one also has a jukebox, the lever that stays ON and the first switch block. You add block 1, the comparator and the second lever yourself, see [make a CCE shulker](../docs/make-a-cce-shulker.md).

The terracotta can be any full solid block, and the slabs any slab in the top half. Do not swap one for the other: a full block cuts the dust connection next to it, and a slab does not.

Some blocks have no dust on them. They are needed, because they cut connections. Blocks that did nothing were already removed.

To remove a pasted machine with `/fill ... air`, repeat the command until it reports filled blocks. Breaking the net overflows the stack, which can stop the command with an "unknown error".

## Normal server: one comparator and a chest, 9 x 9 x 10

Needs no Java settings. The script picks it when you add `chest`. See [the guide](../docs/chest-machine.md). Each one also has the chest, the lever that stays ON, the switch block and two planks for the last part.

| File | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|
| [size_chest/type0.schematic](size_chest/type0.schematic) | 203 | 146 | 97 |
| [size_chest/type1.schematic](size_chest/type1.schematic) | 218 | 157 | 97 |
| [size_chest/type2.schematic](size_chest/type2.schematic) | 211 | 149 | 101 |
| [size_chest/type3.schematic](size_chest/type3.schematic) | 193 | 132 | 96 |
| [size_chest/type4.schematic](size_chest/type4.schematic) | 197 | 146 | 87 |
| [size_chest/type5.schematic](size_chest/type5.schematic) | 207 | 149 | 99 |
| [size_chest/type6.schematic](size_chest/type6.schematic) | 205 | 151 | 91 |
| [size_chest/type7.schematic](size_chest/type7.schematic) | 197 | 131 | 101 |
| [size_chest/type8.schematic](size_chest/type8.schematic) | 207 | 146 | 98 |

## Normal server: two comparators, 11 x 11 x 21

Needs no Java settings. The script picks it when you add `pair`. See [the guide](../docs/normal-parameters.md).

| File | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|
| [size_pair/type0.schematic](size_pair/type0.schematic) | 581 | 416 | 243 |
| [size_pair/type1.schematic](size_pair/type1.schematic) | 589 | 395 | 266 |
| [size_pair/type2.schematic](size_pair/type2.schematic) | 658 | 436 | 313 |
| [size_pair/type3.schematic](size_pair/type3.schematic) | 651 | 427 | 319 |
| [size_pair/type4.schematic](size_pair/type4.schematic) | 626 | 448 | 268 |
| [size_pair/type5.schematic](size_pair/type5.schematic) | 636 | 438 | 298 |
| [size_pair/type6.schematic](size_pair/type6.schematic) | 664 | 396 | 354 |
| [size_pair/type7.schematic](size_pair/type7.schematic) | 616 | 401 | 304 |
| [size_pair/type8.schematic](size_pair/type8.schematic) | 639 | 427 | 304 |

The same at 9 x 9 x 17, with less reserve. The script picks it when you add `pair9`.

| File | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|
| [size_pair9/type0.schematic](size_pair9/type0.schematic) | 369 | 255 | 182 |
| [size_pair9/type1.schematic](size_pair9/type1.schematic) | 390 | 273 | 180 |
| [size_pair9/type2.schematic](size_pair9/type2.schematic) | 388 | 259 | 196 |
| [size_pair9/type3.schematic](size_pair9/type3.schematic) | 368 | 253 | 179 |
| [size_pair9/type4.schematic](size_pair9/type4.schematic) | 376 | 271 | 166 |
| [size_pair9/type5.schematic](size_pair9/type5.schematic) | 373 | 255 | 181 |
| [size_pair9/type6.schematic](size_pair9/type6.schematic) | 389 | 255 | 199 |
| [size_pair9/type7.schematic](size_pair9/type7.schematic) | 366 | 242 | 186 |
| [size_pair9/type8.schematic](size_pair9/type8.schematic) | 394 | 258 | 205 |

## Replaced: 19 x 19 x 19

Made for normal Java settings, but it misses every shot in some server starts. Use the one above.

| File | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|
| [size_19/type5.schematic](size_19/type5.schematic) | 1812 | 1148 | 836 |

## Backup: 13 x 13 x 13

These have about 30% more reserve. The script picks them when you add `13`.

![The 13 x 13 x 13 machine](../images/size_13_overview.png)

| File | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|
| [size_13/type0.schematic](size_13/type0.schematic) | 522 | 340 | 233 |
| [size_13/type1.schematic](size_13/type1.schematic) | 434 | 280 | 196 |
| [size_13/type2.schematic](size_13/type2.schematic) | 506 | 345 | 202 |
| [size_13/type3.schematic](size_13/type3.schematic) | 480 | 306 | 222 |
| [size_13/type4.schematic](size_13/type4.schematic) | 481 | 326 | 207 |
| [size_13/type5.schematic](size_13/type5.schematic) | 501 | 295 | 249 |
| [size_13/type6.schematic](size_13/type6.schematic) | 547 | 351 | 242 |
| [size_13/type7.schematic](size_13/type7.schematic) | 468 | 310 | 192 |

## Older machines

The files in [older](older) need re-arming by hand. See [older designs](../docs/older-designs.md).
