# Schematics

All files are `.schematic` for Minecraft 1.12. Do not rotate or mirror them, because redstone dust depends on its coordinates.

## Current machine: 13 x 13 x 13

Pick the file with [the position script](../docs/use-the-script.md). A version pasted at the wrong place is usually too weak.

| File | Dust | Cyan terracotta | Stone slabs (top half) |
|---|---|---|---|
| [any_position/type0.schematic](any_position/type0.schematic) | 522 | 340 | 233 |
| [any_position/type1.schematic](any_position/type1.schematic) | 434 | 280 | 196 |
| [any_position/type2.schematic](any_position/type2.schematic) | 506 | 345 | 202 |
| [any_position/type3.schematic](any_position/type3.schematic) | 480 | 306 | 222 |
| [any_position/type4.schematic](any_position/type4.schematic) | 481 | 326 | 207 |
| [any_position/type5.schematic](any_position/type5.schematic) | 501 | 295 | 249 |
| [any_position/type6.schematic](any_position/type6.schematic) | 547 | 351 | 242 |
| [any_position/type7.schematic](any_position/type7.schematic) | 468 | 310 | 192 |

Each one also has a jukebox, the lever that stays ON and the first switch block. You add block 1, the comparator and the second lever yourself, see [make a CCE shulker](../docs/make-a-cce-shulker.md).

[self_reset_suppressor_13.schematic](self_reset_suppressor_13.schematic) is the original. It is the same machine as type 5, for the corner `1995 53 1994`.

The terracotta can be any full solid block, and the slabs any slab in the top half. Do not swap one for the other: a full block cuts the dust connection next to it, and a slab does not.

Some blocks have no dust on them. They are needed, because they cut connections. Blocks that did nothing were already removed.

To remove a pasted machine with `/fill ... air`, repeat the command until it reports filled blocks. Breaking the net overflows the stack, which can stop the command with an "unknown error".

## Smaller machine: 9 x 9 x 9

[small/small_9_type5.schematic](small/small_9_type5.schematic) has 242 dust, 154 terracotta and 114 slabs, about half of the 13 x 13 x 13 original.

![The 9 x 9 x 9 machine](../images/small_9.png)

It is new and exists only for one place so far: lowest corner `1997 55 1996`, comparator `2000 60 2000`. The other parts are in the same positions as in [make a CCE shulker](../docs/make-a-cce-shulker.md). The position script does not know it yet.

## Older machines

The files in [older](older) need re-arming by hand. See [older designs](../docs/older-designs.md).
