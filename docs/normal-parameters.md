# Make a CCE shulker with the two-comparator machine

This machine needs **no Java settings and no game rules**. It has a corridor you can walk into, so it also works in survival. You use it **once**. After that, [one comparator copies the shulker](copy-a-cce-shulker.md).

The newer [chest machines](chest-machine.md) are less than half as big and need one restart less. This one has more reserve, and with `9x9x17` it is the only one for normal settings that was tested in singleplayer. [The paper](paper.md#62-11x11x21-two-nets-no-settings) explains why it needs two nets.

| | |
|---|---|
| Size | 11 x 11 x 21 |
| Redstone dust | 581 to 664, depends on the schematic |
| Cyan terracotta | 395 to 448 |
| Stone slabs, top half | 243 to 354 |
| Also | 2 comparators, 4 levers, 4 wooden planks, 1 jukebox, 1 music disc, 1 shulker box |
| Server restarts | 3 |

## Why it can be this small

Java starts by running code in a slow form that uses a lot of stack. After some use it optimises that code, and each nested update then uses far less. So **right after a restart, a much smaller machine is enough**:

| When | Nested updates needed at the default 1 MB |
|---|---|
| First shot after a restart | 800 to 1,200, up to 1,800 when Java optimises very fast |
| Second shot | about the same if the first shot asked the dust to update fewer than 5,000 times, otherwise more than 2,843 in some game starts |
| Any time later | up to more than 7,600 |

The nets give 1,415 for the disc and 2,365 for the jukebox.

**The disc side is made to stay under Java's limit.** Java fully optimises a method after about 5,000 calls. The disc shot overflows at a depth of about 1,000, and there this net has asked the dust to update about 3,900 times. The dust code stays slow, so the jukebox shot behaves like a first shot. An older disc side needed about 5,800 calls and the jukebox missed in 1 of 3 game starts. The current one worked in 31 of 31, see the [research log](research-log.md#17-why-the-jukebox-missed-and-the-fix).

Loading a machine already warms the code up. So this one is loaded **before** the restart and fired after it. The disc shot and the jukebox shot must happen in the same session, so there are two comparators, one for each.

## Place

```bash
python3 tools/find_spot.py 2000 60 2000 pair
```

**Smaller version, 9 x 9 x 17:** write `pair9` instead of `pair`. It has 366 to 394 dust, and the same steps and positions. It has less reserve: it worked in 23 of 24 singleplayer starts, and this one in 31 of 31, both with the first schematic. On a dedicated server all schematics of both sizes worked every time, see the [test results](test-results.md). A miss costs you the three restarts again.

![Both machines at the same scale](../images/both_machines.png)

There are nine schematics of each size, one for each kind of position. **Use the one the script names.** The closest spot was at most 15 blocks away in 5,000 random positions.

Paste it at the **lowest corner** the script prints, with no rotation or mirror.

The positions below are for `2000 60 2000`. The corridor opens to the east.

| Part | South side | North side |
|---|---|---|
| Block 1, a wooden plank | 2000 59 2000 | 2000 59 1996 |
| Comparator, on block 1, back towards the jukebox | 2000 60 2000 | 2000 60 1996 |
| Lever, on the east side of block 1 | 2001 59 2000 | 2001 59 1996 |
| Switch block, a wooden plank | 2001 60 2001 | 2001 60 1995 |
| Lever that stays ON | 2000 61 1999 | 2000 61 1997 |

Jukebox: 2000 60 1998.

![Inside the corridor, loaded](../images/size_pair_corridor.png)

## Steps

**Break everything with an empty hand.** A fast tool can crash the server, see [why](copy-a-cce-shulker.md#always-break-by-hand).

1. **Load both sides.** On each side: place block 1, the comparator on it, wait until it is lit, then place the lever on block 1 and turn it on. The switch blocks are already in the schematic.
2. **Restart the server.** Do not touch other redstone after joining, and keep redstone dust that runs by itself unloaded, because it warms up the same code.
3. Break the **south** block 1. The comparator must stay floating. Then break the south switch block.
4. **Restart the server.**
5. Break the **north** block 1. The comparator must stay floating. Then break the north switch block.
6. **Restart the server.** Have the disc and the shulker box ready in your hotbar.
7. Put the disc in the jukebox. F3 must show `has_record: false`, and the north comparator pops.
8. Right away, break the jukebox by hand. The south comparator pops.
9. Place the shulker box exactly where the jukebox was.

That is the CCE shulker. Now [make more with one comparator](copy-a-cce-shulker.md).

**The comparator always falls?** Look for a mod that speeds up redstone dust and turn that option off. See [setup](setup.md#turn-off-redstone-optimisers).

**Do not use `-Xss320k` with this machine.** With that setting of the older machines, loading it by hand right after a start overflowed in 4 of 4 simulated starts, so the net is not charged properly. With the default stack it was 0 of 4. The shots themselves work with both.

In singleplayer, "restart the server" means closing the whole game and starting it again.

## If a shot misses

- **A comparator pops in step 3 or 5:** load that side again and restart.
- **`has_record` is `true` in step 7:** take the disc out, load the side that popped, and continue from step 2 for that side.
- **The jukebox drops normally in step 8:** place it again, load both sides, and start from step 2.

Nothing is damaged by a miss. The net resets by itself.

## The older 19 x 19 x 19 machine

`schematics/size_19` was made to work at any time without a restart. **It is not reliable.** It worked in 3 of 3 recipes at first, but in two later server starts it missed every shot, 3 of 3 and 3 of 3. Use the machine above.
