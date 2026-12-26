# Test results

"Simulated" means the decompiled 1.12 block code running in a test program with a 320 KB stack. "Real game" means Minecraft 1.12.2.

## Current versions

Cyan terracotta and stone slabs, without unneeded blocks.

| Test | Full recipes that worked |
|---|---|
| Real game, original position 2000 60 2000, vanilla | 1 of 1 |
| Real game, type 1 at 5000 70 5000, vanilla | 1 of 1 |
| Simulated, 12 positions, all eight types | 36 of 36 |

The real game tests were in the End, singleplayer, creative, with the Java settings from [setup](setup.md), and both ran in one game start. The machines were built with commands. The shots were real clicks.

![Type 1 at 5000 70 5000](../images/type1_at_5000_70_5000.png)

## Smaller 9 x 9 x 9 version

| Test | Full recipes that worked |
|---|---|
| Real game, 2000 60 2000, vanilla, in the End | 1 of 1 |
| Simulated, 320 KB stack, 6 starts | 24 of 24 |
| Before the last blocks were removed: simulated, 320 KB and 256 KB, 6 starts each | 48 of 48 |

It is weaker than the 13 x 13 x 13 machine, 1,695 nested updates instead of 2,168, so it has less reserve. The deepest overflow seen in these tests needed about 1,400.

## Earlier versions

End stone and cobblestone slabs, with about 60% more blocks and dust in total. They had the same strength.

| Test | Full recipes that worked |
|---|---|
| Real game, 2000 60 2000, vanilla | 2 of 2 game starts |
| Real game, 2000 60 2000, modded copy | 2 of 2 game starts |
| Real game, every part placed by hand, modded copy | 1 of 1 |
| Real game, type 1 at 5000 70 5000, vanilla | 1 of 1 |
| Simulated, 2000 60 2000, as Overworld | 6 of 6 |
| Simulated, 2000 60 2000, as Nether | 6 of 6 |
| Simulated, 18 random positions, all eight types | 35 of 36 |
| Simulated, two type 3 positions, repeated | 23 of 24 |

Both failures were type 3 at `-29017 224 4628`. In the one that was logged, it was the first recipe after the start: the recharge after breaking the switch block overflowed too early, so the last shot was too weak. If a shot misses, load and fire again.

## Not tested

- Types 0, 2, 3, 4, 6 and 7 in the real game
- The Overworld and the Nether in the real game
- The current versions in a modded game
- Survival mode and multiplayer servers
- Windows and macOS
- Removing the Java settings after the shulker is made
