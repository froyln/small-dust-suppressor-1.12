# Why it works, in Minecraft's code

This follows one full recipe with the jukebox through the 1.12.2 code. The [chest machines](#the-chest-machine) are at the end, and sections 1 to 5 are the same for them. Class and method names are the MCP names. The snippets are shortened and rewritten to show the logic, they are not the original source.

## 1. Block updates are nested calls

`World.notifyNeighborsOfStateChange` calls the six neighbours directly, always in the same order:

```java
neighborChanged(pos.west());
neighborChanged(pos.east());
neighborChanged(pos.down());
neighborChanged(pos.up());
neighborChanged(pos.north());
neighborChanged(pos.south());
```

There is no queue. If the west neighbour changes and updates its own neighbours, all of that finishes before east is even called. Every level stays on the Java stack until it returns. This gives the two facts the machine is built on:

- Enough nested updates fill the stack, and Java throws `StackOverflowError`.
- Whatever was still waiting further down that list is **never called**.

## 2. Why dust nests so deep

`BlockRedstoneWire.neighborChanged` calls `updateSurroundingRedstone`:

```java
calculateCurrentChanges(...);                       // may change this dust's power
List<BlockPos> list = new ArrayList(blocksNeedingUpdate);
blocksNeedingUpdate.clear();
for (BlockPos p : list)
    world.notifyNeighborsOfStateChange(p, ...);     // 7 positions x 6 neighbours
```

When dust changes, it adds itself and its six neighbours to `blocksNeedingUpdate`. Each of those seven positions then updates six neighbours, so one change sends 42 updates, all nested.

Dust does not know that its source is gone. It only looks at the dust next to it and takes the highest power minus one. After the source disappears, dust at 15 may see a neighbour at 14 and become 13. The neighbour then sees 13 and becomes 12, and so on. The net walks down to 0 in many small steps, and each step happens inside the previous one. That is how about 250 dust reach more than 1,600 nested updates.

## 3. Why coordinates matter

`blocksNeedingUpdate` is a `HashSet<BlockPos>`, so the seven positions come out in hash order, not in the order they were added. The hash is `Vec3i.hashCode`:

```java
(y + z * 31) * 31 + x        // = x + 31*y + 961*z
```

Java's `HashMap` then picks the bucket:

```java
(hash ^ (hash >>> 16)) & (buckets - 1)
```

A new set has 16 buckets, so only a few bits decide which neighbour goes first. Another order sends the updates along another path, and the chain can end after a few hundred levels instead of thousands.

The set can also grow to 32 buckets. Normally it holds at most 7 positions and is cleared. If the stack overflows after the positions were added but before the set was cleared, they stay in it. The next dust adds 7 more, and more than 12 makes a 16-bucket set grow. It never shrinks until the game restarts. For that reason, the versions here were measured with both 16 and 32 buckets.

See [positions](positions.md) for how this became eight versions.

## 4. Why the game survives

Breaking a block arrives as a packet. `PacketThreadUtil` puts it in a task queue, and the server runs each task through `Util.runTask`:

```java
try {
    task.run();
    return task.get();
} catch (ExecutionException e) {
    logger.fatal("Error executing task", e);        // log it and continue
}
```

A `FutureTask` stores whatever is thrown, including errors. The player's action stops in the middle, the error is logged, and the tick goes on.

Scheduled ticks, entities and tile entities do not have this protection. An exception there reaches `MinecraftServer.run`, which saves a crash report and stops the server. This is why the lever that stays ON must not be turned off without the switch block: a comparator that has its block again turns off in a scheduled tick, and the overflow would start there.

## 5. Shot one: breaking block 1

`World.setBlockState` puts air in place of block 1 and then updates its neighbours in the order from section 1:

| Order | Neighbour | What happens |
|---|---|---|
| 1 | west | nothing important |
| 2 | **east: the lever** | It has lost its support and pops. `BlockLever.breakBlock` updates the dust it was powering. The net loses its source and **overflows** |
| 3 | down | never called |
| 4 | **up: the comparator** | **never called** |

The comparator would only pop inside `BlockRedstoneDiode.neighborChanged`, which checks for a block below. It was never called, so the comparator floats. The lever has to be on the east or west side, because those two come before up.

Breaking the switch block then lets the dust in front of the comparator connect down to the net. The comparator is still on, so the net charges again.

## 6. Shot two: the disc

`BlockJukebox.insertRecord` does two things:

```java
tileEntity.setRecord(disc);                          // calls markDirty()
world.setBlockState(pos, hasRecord = true);          // never reached
```

`TileEntity.markDirty` tells comparators about the change:

```java
if (getBlockType() != Blocks.AIR)
    world.updateComparatorOutputLevel(pos, getBlockType());
```

That update reaches the floating comparator. It has no block below, so it pops, the net loses power, and the stack overflows inside `setRecord`. The disc is in the jukebox, but the second line never runs. F3 therefore shows `has_record: false`.

### Why this step is needed

`getBlockType` remembers its answer in the field `blockType`. During the disc shot it stored *jukebox*.

If the second line runs, `Chunk.setBlockState` calls `updateContainingBlockInfo`, which sets `blockType` back to `null`. When the jukebox is broken later, the block is already air at that moment, so `getBlockType` answers *air*, `markDirty` sends no comparator update, and nothing overflows. The result is a normal shulker box.

With the disc shot suppressed, `blockType` still says *jukebox*, so breaking it does send the update.

The field is not saved with the world. From the code, quitting the world between the disc and breaking the jukebox should lose it, so do both in one session. This was not tested.

## 7. Shot three: breaking the jukebox

After loading and firing again, breaking the jukebox runs in this order:

1. `Chunk.setBlockState` stores **air**.
2. It calls `BlockJukebox.breakBlock`, which calls `dropRecord`.
3. `dropRecord` calls `setRecord(EMPTY)`, then `markDirty`, then the comparator update.
4. The floating comparator pops, and the stack **overflows**.
5. `world.removeTileEntity(pos)` was next. It **never runs**.

The block is now air, but the jukebox tile entity is still stored at that position. The disc is lost, because it is dropped only after step 3.

## 8. Placing the shulker box

When a block with a tile entity is placed, `Chunk.setBlockState` first looks for an existing one:

```java
TileEntity te = getTileEntity(pos, CHECK);
if (te == null)
    te = block.createNewTileEntity(...);             // skipped
```

It finds the jukebox tile entity and keeps it. The result is a shulker box block with jukebox data.

## 9. The ClassCastException

A comparator reads a shulker box through `BlockShulkerBox.getComparatorInputOverride`:

```java
return Container.calcRedstoneFromInventory((IInventory) world.getTileEntity(pos));
```

`TileEntityJukebox` is not an `IInventory`, so the cast throws `ClassCastException`. It happens every time a comparator next to the shulker is updated, with no net and no full stack.

Furnaces, hoppers, dispensers and brewing stands call `Container.calcRedstone` instead, which checks `instanceof IInventory` first and returns 0. The shulker box casts directly, which is why it is the block used here.

## The chest machine

### Breaking the chest

`BlockChest.breakBlock` sends the comparator update before the tile entity is removed:

```java
if (tileEntity instanceof IInventory) {
    dropInventoryItems(world, pos, tileEntity);
    world.updateComparatorOutputLevel(pos, this);    // the floating comparator pops, overflow
}
super.breakBlock(world, pos, state);                 // removeTileEntity, never reached
```

It passes its own block, so nothing has to be remembered and there is no disc shot. `updateComparatorOutputLevel` also reaches a comparator behind one solid block, which is where it stands here. Droppers, dispensers, furnaces and hoppers do the same.

The shulker box that is placed there keeps the chest data, for the reason in section 8.

### The button

`TileEntityChest` is an `IInventory`, so the cast of section 9 works and a comparator does not throw. But the shulker box has another cast:

```java
// BlockShulkerBox.getBlockFaceShape
((TileEntityShulkerBox) world.getTileEntity(pos)).getAnimationStatus()   // ClassCastException
```

A button calls it on every update, because it first checks if *any* side could hold it:

```java
// BlockButton.canPlaceBlockAt, called by neighborChanged
for (EnumFacing facing : EnumFacing.values())        // down, up, north, south, west, east
    if (canPlaceBlock(world, pos, facing))           // looks at the block on the opposite side
        return true;
```

So it looks above, below, south, north, east and west, in this order, and stops at the first block that can hold it. With an empty space above and the shulker box below, it always asks the shulker box and throws. The plank that really holds the button is never asked. A full block above would end the loop before that.

Levers have the same kind of check.

## Where to look

| Class | Methods |
|---|---|
| `World` | `notifyNeighborsOfStateChange`, `neighborChanged`, `updateComparatorOutputLevel` |
| `BlockRedstoneWire` | `updateSurroundingRedstone`, `calculateCurrentChanges` |
| `Vec3i` | `hashCode` |
| `Util`, `PacketThreadUtil`, `MinecraftServer` | `runTask`, `checkThreadAndEnqueue`, `run` |
| `BlockLever`, `BlockRedstoneDiode`, `BlockRedstoneComparator` | `neighborChanged`, `breakBlock` |
| `BlockJukebox`, `TileEntity` | `insertRecord`, `dropRecord`, `markDirty`, `getBlockType` |
| `Chunk` | `setBlockState` |
| `BlockShulkerBox`, `Container` | `getComparatorInputOverride`, `getBlockFaceShape`, `calcRedstone` |
| `BlockChest` | `breakBlock` |
| `BlockButton` | `neighborChanged`, `canPlaceBlockAt` |
