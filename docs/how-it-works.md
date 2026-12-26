# How it works

For the exact game code behind each step, see [minecraft-code.md](minecraft-code.md).

## Update suppression

When a block changes, the game immediately tells its neighbours. If a neighbour changes too, it tells its own neighbours *inside* the first call. Every nested update uses some of the Java thread stack. When the stack is full, Java throws a `StackOverflowError`, and the updates that were still waiting never happen. That is the suppression.

The error must happen while the game handles a **player action**, such as breaking a block, because the game catches errors there. In most other parts of a tick it crashes the server.

A rail suppressor gains about one level per rail, so it has to be long. Here, a compact net of redstone dust does the job. In 1.12, dust that loses power steps down through many values, and each step updates more dust, so about 250 dust can nest more than 1,600 updates.

## The self reset

Older designs had to be re-armed with snow and torches after each shot. This one uses two power sources for the same net:

1. **Lever on block 1.** With the switch block in place, the lever charges the net.
2. **Breaking block 1.** The lever pops *before* the comparator is told that its support is gone, because neighbours are updated in the order west, east, down, up, north, south. The net loses power and overflows the stack. The comparator never gets its update, so it **floats**.
3. **Breaking the switch block.** The dust in front of the comparator connects down to the start of the net. The floating comparator now charges the net again.
4. **The comparator pops.** Inserting the disc or breaking the jukebox updates the comparator. It pops, the net loses power, and the stack overflows a second time.

The dust is never consumed. Only block 1, the comparator, the lever and the switch block are put back.

## Why this makes a CCE shulker

A comparator reads containers with `(IInventory) world.getTileEntity(pos)`. If a shulker box sits on tile entity data that is not an inventory, that cast throws a `ClassCastException`.

1. **Disc, suppressed.** Inserting a disc normally clears the cached block type and sets `has_record` to true. With the update suppressed, the disc is inside but the block still says `has_record=false`.
2. **Break the jukebox, suppressed.** The jukebox sends a comparator update before its tile entity is removed. The overflow happens there, so the block becomes air but the jukebox tile entity stays.
3. **Place a shulker box.** It uses the jukebox tile entity that was left behind.

If the first step is not suppressed, the result is a normal shulker box.

The CCE shulker is then a tiny suppressor by itself: a comparator reading it throws on every update. It does not depend on the stack.
