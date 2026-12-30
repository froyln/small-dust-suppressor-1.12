# How it works

This is the short version. [The paper](paper.md) explains every suppressor, with figures. For the exact game code behind each step, see [minecraft-code.md](minecraft-code.md).

## Update suppression

When a block changes, the game immediately tells its neighbours. If a neighbour changes too, it tells its own neighbours *inside* the first call. Every nested update uses some of the Java thread stack. When the stack is full, Java throws a `StackOverflowError`, and the updates that were still waiting never happen. That is the suppression.

The error must happen while the game handles a **player action**, such as breaking a block, because the game catches errors there. In most other parts of a tick it crashes the server.

A rail suppressor gains about one level per rail, so it has to be long. Here, a compact net of redstone dust does the job. In 1.12, dust that loses power steps down through many values, and each step updates more dust. The depth is almost the sum of the signal strengths of all dust: 116 dust can nest more than 1,000 updates, and 250 dust more than 1,600.

How deep it must be depends on Java. **Right after a restart**, 800 to 1,200 nested updates are usually enough. Later, Java has compiled the code, and it can take more than 7,600. So the machines for normal servers are fired right after a restart.

## The self reset

Older designs had to be re-armed with snow and torches after each shot. This one uses two power sources for the same net:

1. **Lever on block 1.** With the switch block in place, the lever charges the net.
2. **Breaking block 1.** The lever pops *before* the comparator is told that its support is gone, because neighbours are updated in the order west, east, down, up, north, south. The net loses power and overflows the stack. The comparator never gets its update, so it **floats**.
3. **Breaking the switch block.** The dust in front of the comparator connects to the net. The floating comparator now charges the net again.
4. **The comparator pops.** Breaking the chest, inserting the disc or breaking the jukebox updates the comparator. It pops, the net loses power, and the stack overflows a second time.

The dust is never consumed. Only block 1, the comparator, the lever and the switch block are put back.

## Why this makes a CCE shulker

A comparator reads containers with `(IInventory) world.getTileEntity(pos)`. If a shulker box sits on tile entity data that is not an inventory, that cast throws a `ClassCastException`.

**With a chest (`chest`, `chest7`, `flat` and `mini`), two shots**

1. **Break the chest, suppressed.** The chest sends a comparator update before its tile entity is removed. The overflow happens there, so the block becomes air but the chest data stays.
2. **Place a shulker box.** It uses the chest data. A comparator can read that without an error, so this is not the CCE shulker yet.
3. **Place a button above it.** A button asks the block below if it could hold it, and the shulker box throws, because it expects its own data. Now every update of the button is suppressed.
4. **Make the CCE shulker** next to the button, with a jukebox and a disc, as below. The button replaces the dust net.

**With a jukebox (`11x11x21`, `9x9x17` and `java`), four shots**

1. **Disc, suppressed.** Inserting a disc normally clears the cached block type and sets `has_record` to true. With the update suppressed, the disc is inside but the block still says `has_record=false`.
2. **Break the jukebox, suppressed.** The jukebox sends a comparator update before its tile entity is removed. The overflow happens there, so the block becomes air but the jukebox tile entity stays.
3. **Place a shulker box.** It uses the jukebox tile entity that was left behind.

If the first step is not suppressed, the result is a normal shulker box. Each of the two needs a floating comparator, which takes one more shot each.

The CCE shulker is then a tiny suppressor by itself: a comparator reading it throws on every update. It does not depend on the stack.
