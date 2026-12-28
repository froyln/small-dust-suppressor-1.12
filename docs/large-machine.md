# The large machine that works at any coordinates

One schematic for every position: [large/any_position.schematic](../schematics/large/any_position.schematic). **No script, no Java settings, no game rules and no restarts.** The price is size, and more work to load it.

![The large machine](../images/large_overview.png)

| | Large | [Two-comparator machine](normal-parameters.md) |
|---|---|---|
| Position | any | the closest spot from the script, up to 15 blocks away |
| Size | 43 x 3 x 81 | 11 x 11 x 21 |
| Server restarts | 0 | 3 |
| Shots | 4 | 4 |
| Before every shot | close trapdoors, put back snow and torches, open 102 trapdoors | nothing by hand, it recharges itself |

Take the large one if you want exact coordinates or cannot restart the server. For everything else the small one is less work. You need either of them only once, then [copy the shulker](copy-a-cce-shulker.md).

## Materials

| Block | Amount |
|---|---|
| Any solid block, cyan terracotta in the file | 911 |
| Redstone dust | 600 |
| Powered rails | 200 |
| Wooden trapdoors, in the top half | 102 |
| Snow layers, 8 on each trapdoor | 816 |
| Redstone torches | 100, plus spares |
| Wooden planks, comparator, jukebox, music disc, shulker box | 1 of each |

Bring spare snow and torches. A shot usually pops the first 20 to 40 stages, and up to 86 in the tests.

## Place it

Paste it anywhere, with all trapdoors **closed** as they are in the file. Do not rotate or mirror it, because only this direction was tested. Clear the area first and keep water away.

![The corner with the jukebox](../images/large_trigger.png)

Counted from the lowest corner:

| Part | Position |
|---|---|
| Jukebox | +4 +2 +2 |
| Comparator | +3 +2 +2 |
| Block 1, a wooden plank | +3 +1 +2 |
| Floor to stand on | +1 to +5, +0, +0 to +1 |

## Load it

Do this before every shot, in this order:

1. **Close every trapdoor.**
2. Put back everything that popped: the snow first, 8 layers on each trapdoor, then the torch on it. The two trapdoors next to block 1 have snow but no torch.
3. Check that all dust and rails are lit.
4. **Open every trapdoor.** The snow and the torches must stay floating. One closed trapdoor stops the chain there, so check them all.

Do not place or break anything near it after opening the trapdoors. It would fire.

## Steps

**From step 3 to step 6, stay at the machine, and do not leave the dimension or restart.** If the chunk of the jukebox unloads, the game forgets the disc and you get a normal shulker. The far corner is 87 blocks away, so the server needs a view distance of 6 or more. It was tested with 10.

**Stand on the floor and break by hand.** In the air or in water breaking is 5 times slower, and the server can crash, see [why](copy-a-cce-shulker.md#always-break-by-hand).

1. Load it. Break block 1. The comparator must stay floating.
2. Load it again, but leave block 1 empty.
3. Put the disc in the jukebox. F3 must show `has_record: false`, and the comparator pops.
4. Close the trapdoors, put back block 1 and the comparator, with its back towards the jukebox. Load it. Break block 1. The comparator must stay floating.
5. Load it again, but leave block 1 empty.
6. Break the jukebox by hand.
7. Place the shulker box exactly where the jukebox was.

That is the CCE shulker.

## If a shot misses

The comparator pops, or `has_record` is `true`. Look for the place where the chain stopped: the last popped snow. The next trapdoor was probably closed. Load it again and repeat that shot. If the jukebox drops normally, place it again and start from step 1.

**To remove the machine,** close the trapdoors first. Clearing it while it is loaded fires it.

## Why it works anywhere

Opening a trapdoor by hand sends no block updates, so the snow and the torch on it stay floating. When the first snow gets an update it pops, its torch drops, 6 dust turn off, two powered rails turn off, and that updates the next snow. All of it happens inside the same update, about 50 levels deep per stage.

The small machines are one big dust net, and its depth depends on the [update order](positions.md#why-position-matters), so on the coordinates. Here each stage has only a short line of dust. The order still changes a little, but there are 100 stages and a shot needs far fewer, so every position has enough.

## Tests

See the [test results](test-results.md#large-machine-any-position).
