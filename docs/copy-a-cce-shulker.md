# Copy a CCE shulker

**You need the big machine only once.** A comparator that reads a CCE shulker throws an error on every update. That error suppresses updates just like the overflow does, so one CCE shulker can make the next one.

```
[CCE shulker] [comparator] [jukebox]      side view, all on solid blocks
```

| | |
|---|---|
| Needs | 1 comparator, 1 jukebox, 1 shulker box, 1 music disc |
| Uses up | nothing |
| Java settings | none |
| Game rules | none. It must be a game where the CCE shulker itself works, so no crash fix such as `updateSuppressionCrashFix` |

## Steps

1. Put a comparator on a solid block next to the CCE shulker, with its **back** towards the shulker. To place it that way, stand beside the spot and look away from the shulker.
2. Put a jukebox next to the comparator, in front of it or at one of its sides.
3. Put the disc in the jukebox. F3 must show `has_record: false`.
4. Break the jukebox **with an empty hand**. [Why](#always-break-by-hand).
5. Place a shulker box exactly where the jukebox was.

That is a new CCE shulker. Leave the comparator there: it can serve three jukebox spots.

Every placement in steps 1 to 5 throws the error before the game takes the item, so you keep the comparator, the jukebox, the disc and the shulker box. Your client may show them missing for a moment.

A CCE shulker cannot be picked up. Breaking it destroys it. To get one somewhere else, make a chain of copies towards that place.

## Always break by hand

Normally the server breaks a block when your click arrives, and an error there is harmless. But if your click ends too early for the server, because of lag or a very fast tool, the server finishes the block later in its own tick. **An error there crashes the server.**

The slower you break the block, the more slack you have. With an empty hand a jukebox takes 3 seconds and has about 1 second of slack. With a fast tool it has almost none. A block that breaks instantly is also safe, so creative mode is fine.

For the same reason, keep pistons, hoppers, water, sand and running redstone away from the comparator. Their updates happen in the server's tick.
