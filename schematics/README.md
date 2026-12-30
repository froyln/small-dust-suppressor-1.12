# Schematics

All files are `.schematic` for Minecraft 1.12. Do not rotate or mirror them, because redstone dust depends on its coordinates.

Pick the file with [the position script](../docs/use-the-script.md) or [the mod](../mod/README.md). A version pasted at the wrong place is usually too weak.

The terracotta can be any full solid block, and the slabs any slab in the top half. Do not swap one for the other: a full block cuts the dust connection next to it, and a slab does not.

Some blocks have no dust on them. They are needed, because they cut connections. Blocks that did nothing were already removed.

To remove a pasted machine with `/fill ... air`, repeat the command until it reports filled blocks. Breaking the net overflows the stack, which can stop the command with an "unknown error".

## Chest machines

They need no Java settings. The script picks them when you add `chest`, `chest7`, `flat` or `mini`. See [the guide](../docs/chest-machine.md). Each one also has the chest, the lever that stays ON, the switch block and two planks for the last part.

### `chest`, 9 x 9 x 10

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

### `chest7`, narrower

| File | Size | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|---|
| [size_chest7/type0.schematic](size_chest7/type0.schematic) | 8 x 9 x 10 | 167 | 134 | 65 |
| [size_chest7/type1.schematic](size_chest7/type1.schematic) | 8 x 9 x 10 | 174 | 130 | 82 |
| [size_chest7/type2.schematic](size_chest7/type2.schematic) | 7 x 9 x 10 | 159 | 88 | 101 |
| [size_chest7/type3.schematic](size_chest7/type3.schematic) | 7 x 9 x 10 | 157 | 102 | 88 |
| [size_chest7/type4.schematic](size_chest7/type4.schematic) | 8 x 9 x 10 | 165 | 127 | 71 |
| [size_chest7/type5.schematic](size_chest7/type5.schematic) | 7 x 9 x 10 | 160 | 107 | 80 |
| [size_chest7/type6.schematic](size_chest7/type6.schematic) | 7 x 9 x 10 | 162 | 101 | 86 |
| [size_chest7/type7.schematic](size_chest7/type7.schematic) | 7 x 9 x 10 | 155 | 111 | 82 |

### `flat`, 7 blocks high

| File | Size | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|---|
| [size_flat/type0.schematic](size_flat/type0.schematic) | 9 x 7 x 10 | 155 | 123 | 68 |
| [size_flat/type1.schematic](size_flat/type1.schematic) | 10 x 7 x 10 | 153 | 118 | 69 |
| [size_flat/type2.schematic](size_flat/type2.schematic) | 9 x 7 x 10 | 151 | 126 | 56 |
| [size_flat/type3.schematic](size_flat/type3.schematic) | 8 x 7 x 10 | 135 | 87 | 78 |
| [size_flat/type4.schematic](size_flat/type4.schematic) | 9 x 7 x 10 | 142 | 106 | 75 |
| [size_flat/type5.schematic](size_flat/type5.schematic) | 8 x 7 x 10 | 142 | 105 | 67 |
| [size_flat/type6.schematic](size_flat/type6.schematic) | 10 x 7 x 10 | 171 | 116 | 86 |
| [size_flat/type7.schematic](size_flat/type7.schematic) | 9 x 7 x 10 | 154 | 101 | 80 |

### `mini`, the smallest

The size includes the plank in front.

| File | Size | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|---|
| [size_mini/type0.schematic](size_mini/type0.schematic) | 7 x 9 x 9 | 144 | 99 | 71 |
| [size_mini/type1.schematic](size_mini/type1.schematic) | 7 x 9 x 9 | 139 | 83 | 73 |
| [size_mini/type2.schematic](size_mini/type2.schematic) | 7 x 9 x 8 | 136 | 82 | 75 |
| [size_mini/type3.schematic](size_mini/type3.schematic) | 7 x 9 x 7 | 116 | 62 | 68 |
| [size_mini/type4.schematic](size_mini/type4.schematic) | 7 x 9 x 8 | 142 | 98 | 67 |
| [size_mini/type5.schematic](size_mini/type5.schematic) | 7 x 9 x 7 | 120 | 83 | 53 |
| [size_mini/type6.schematic](size_mini/type6.schematic) | 7 x 9 x 8 | 136 | 94 | 60 |
| [size_mini/type7.schematic](size_mini/type7.schematic) | 7 x 9 x 9 | 149 | 94 | 72 |

## Two comparators: `11x11x21` and `9x9x17`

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

## `java`: 9 x 9 x 9, with Java settings

The script picks it when you add no name.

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

## `java` with more reserve: 13 x 13 x 13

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

## Replaced: 19 x 19 x 19

Made for normal Java settings, but it misses every shot in some server starts. Use a machine from the lists above.

| File | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|
| [size_19/type5.schematic](size_19/type5.schematic) | 1812 | 1148 | 836 |

## Older machines

The files in [older](older) need re-arming by hand. See [older designs](../docs/older-designs.md).
