# Make a CCE shulker with a chest machine

The smallest machines for a **normal server**: no Java settings and no game rules. You break a chest instead of a jukebox, so the big shot needs no music disc. You use the machine **once**. It also leaves you a small suppressor that you can use again: a button.

This page describes `chest`, the one with the most reserve. The [smaller versions](#the-smaller-versions) use the same steps.

| | |
|---|---|
| Size | 9 x 9 x 10 |
| Redstone dust | 193 to 218, depends on the schematic |
| Cyan terracotta | 131 to 157 |
| Stone slabs, top half | 87 to 101 |
| Also | 1 chest, 2 comparators, 2 levers, 6 wooden planks, 1 button, 1 jukebox, 1 music disc, 2 shulker boxes |
| Server restarts | 2 |

## Place

```bash
python3 tools/find_spot.py 2000 60 2000 chest
```

Or use `/small-suppressor chest` with [the mod](../mod/README.md), version 1.3.0 or newer.

There are nine schematics, one for each kind of position. **Use the one the script names**, and paste it at the **lowest corner** it prints, with no rotation or mirror. In 2,000 random positions the closest spot was 13 blocks away at most.

The positions below are for `2000 60 2000`. The free side is north, and you stand east of the chest (north of the machine with `mini`).

| Part | Position | In the schematic |
|---|---|---|
| Chest | 2000 60 1998 | yes |
| Lever that stays ON | 2000 61 1999 | yes |
| Switch block, a wooden plank | 2001 60 2001 | yes |
| Block 1, a wooden plank | 2000 59 2000 | no |
| Lever, on the east side of block 1 | 2001 59 2000 | no |
| Comparator, on block 1, back towards the chest | 2000 60 2000 | no |
| Plank that holds the button | 1999 61 1998 | yes |
| Button, on the east side of that plank | 2000 61 1998 | no |
| Plank that holds the jukebox | 2001 61 1997 | yes |
| Second plank | 2001 61 1998 | no |
| Second comparator, on the second plank, back towards the jukebox | 2001 62 1998 | no |
| Jukebox | 2001 62 1997 | no |

## The smaller versions

Write the name instead of `chest`, in the script or in the mod. The three smaller ones have eight schematics each.

| Name | Size | Dust | Terracotta | Slabs | Mod version |
|---|---|---|---|---|---|
| `chest` | 9 x 9 x 10 | 193 to 218 | 131 to 157 | 87 to 101 | 1.3.0 |
| `chest7` | 7 x 9 x 10, or 8 x 9 x 10 for types 0, 1 and 4 | 155 to 174 | 88 to 134 | 65 to 101 | 1.4.0 |
| `flat` | 8 x 7 x 10 for types 3 and 5, 10 x 7 x 10 for types 1 and 6, 9 x 7 x 10 for the others | 135 to 171 | 87 to 126 | 56 to 86 | 1.4.0 |
| `mini` | 7 x 9 x 6 for types 3 and 5, 7 x 9 x 7 for types 2, 4 and 6, 7 x 9 x 8 for types 0, 1 and 7, plus one plank in front | 116 to 149 | 62 to 99 | 53 to 75 | 1.5.0 |

All worked in every test at the positions the script gives, see the [test results](test-results.md#summary). They have less reserve, so use `chest` if you have the space.

**`mini` has two differences:**

- **The switch block is at 2000 61 2001**, on top of the first dust, not at 2001 60 2001.
- **You do everything from the north side**, through an opening 1 block wide next to the chest. From there you see about 40% of the top of block 1: the corner far from you, on the side of the lever. Click there to place the comparator.

## Part 1: the big shot

**Break everything with an empty hand.** A fast tool can crash the server, see [why](copy-a-cce-shulker.md#always-break-by-hand).

1. **Load it.** Place block 1, the lever on its east side, and turn the lever on. Then place the comparator on block 1. This order matters, see the [test results](test-results.md). The comparator must be lit.
2. **Restart the server.** Do not touch other redstone after joining, and keep redstone dust that runs by itself unloaded.
3. Break block 1. The comparator must stay floating. Then break the switch block.
4. **Restart the server.** Do not skip this one: without it, only 1 of 10 tries worked. Have a shulker box ready in your hotbar.
5. Break the chest. The comparator pops.
6. Place a shulker box exactly where the chest was. It looks normal, but it has the data of the chest.

## Part 2: the button

7. Place the button on the east side of its plank, right above the shulker box.

**This is the suppressor.** Every update of the button now throws an error, and the error suppresses the rest of the update. It does not use the stack, so it needs no restart and it does not miss. To see it, use the lever that stays ON: nothing should crash, and the server log shows a `ClassCastException`.

## Part 3: the CCE shulker

The shulker box from step 6 does not throw for a comparator. The button makes one that does:

8. Place the jukebox on its plank.
9. Place the second plank next to the button, and the second comparator on it. Look south, away from the jukebox, to place the comparator.
10. Break the second plank. The comparator must stay floating.
11. Put the disc in the jukebox. F3 must show `has_record: false`, and the comparator pops.
12. Do steps 9 and 10 again.
13. Break the jukebox by hand. The comparator pops.
14. Place a shulker box exactly where the jukebox was.

That is the normal CCE shulker. Now [make more with one comparator](copy-a-cce-shulker.md).

If a step in part 3 goes wrong, repeat it. The button does not wear out.

## Keep the button safe

An error is harmless only when a player causes it. **If the game itself updates the button, the server crashes.** Pressing the button by hand did not crash the server in the tests, but it stays pressed. Keep pistons, clocks, hoppers, water and sand away from it, and do not leave redstone running next to it. Breaking the shulker box or the button ends the suppressor.

## How it works

See [the paper](paper.md), sections 4 to 6, or [the code behind the chest and the button](minecraft-code.md#the-chest-machine).
