# Test results

"Simulated" means the decompiled 1.12 block code running in a test program with a 320 KB stack. "Real game" means Minecraft 1.12.2.

## Real game

All in the End, singleplayer, creative, with the Java settings from [setup](setup.md).

| Test | Result |
|---|---|
| Original at 2000 60 2000, vanilla | full recipe in 2 of 2 game starts |
| Original at 2000 60 2000, modded copy | full recipe in 2 of 2 game starts |
| Original, every part placed by hand, modded copy | full recipe worked |
| Type 1 at 5000 70 5000, vanilla | full recipe worked, 1 of 1 completed. A second run was stopped by a time limit after its first two steps, which had worked |

![Type 1 at 5000 70 5000](../images/type1_at_5000_70_5000.png)

## Simulated

| Test | Full recipes that worked |
|---|---|
| Original at 2000 60 2000, as Overworld | 6 of 6 |
| Original at 2000 60 2000, as Nether | 6 of 6 |
| 18 random positions, all eight types | 35 of 36 |
| Two type 3 positions, repeated | 23 of 24 |

Both failures were type 3 at `-29017 224 4628`. In the one that was logged, it was the first recipe after the start: the recharge after breaking the switch block overflowed too early, so the last shot was too weak. If a shot misses, load and fire again.

## Not tested

- Types 0, 2, 3, 4, 6 and 7 in the real game
- The Overworld and the Nether in the real game
- Survival mode and multiplayer servers
- Windows and macOS
- Removing the Java settings after the shulker is made
