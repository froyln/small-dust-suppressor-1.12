# Test results

"Simulated" means the decompiled 1.12 block code running in a test program with a 320 KB stack. "Real game" means Minecraft 1.12.2.

## 9 x 9 x 9 versions

| Test | Full recipes that worked |
|---|---|
| Real game, type 5 at 2000 60 2000, vanilla | 1 of 1 |
| Real game, type 4 at 2012 60 2463, vanilla | 1 of 1 |
| Real Carpet 1.12.2 server, type 5 at 2000 60 2000, with the settings | 2 of 2 |
| Same server without the settings | 0 of 1, the second shot missed |
| Simulated, 32 random positions, all eight types | 95 of 96 |

Type 4 is the weakest of the eight. The real game tests were in the End, singleplayer, creative, with the Java settings from [setup](setup.md), in one game start.

The failure was type 3 at `1208 155 10062`, in the first recipe after a fresh start: the disc shot did not overflow. Java needs more depth on some starts, and this size has less reserve. In that case, take the disc out and try again.

An earlier type 5 net also worked 1 of 1 in the real game and 72 of 72 simulated.

## 19 x 19 x 19 version, normal Java settings

All with the default 1 MB stack.

| Test | Full recipes that worked |
|---|---|
| Real Carpet 1.12.2 server, 2000 60 2000, two server starts | 3 of 3 |
| Simulated on Carpet code, 2000 60 2000, 16 Java starts | 64 of 64 |
| Simulated on Carpet code, 6 random positions | 11 of 12 |

Half of the 64 ran after a warm-up with other redstone. The failure was in one Java start at `-21448 113 9645`.

## 13 x 13 x 13 versions

Cyan terracotta and stone slabs, without unneeded blocks.

| Test | Full recipes that worked |
|---|---|
| Real game, original position 2000 60 2000, vanilla | 1 of 1 |
| Real game, type 1 at 5000 70 5000, vanilla | 1 of 1 |
| Simulated, 12 positions, all eight types | 36 of 36 |

The real game tests were in the End, singleplayer, creative, with the Java settings from [setup](setup.md), and both ran in one game start. The machines were built with commands. The shots were real clicks.

![Type 1 at 5000 70 5000](../images/type1_at_5000_70_5000.png)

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

- Size 9 types 0, 1, 2, 3, 6 and 7, and size 13 types 0, 2, 3, 4, 6 and 7, in the real game
- The Overworld and the Nether in the real game
- The current versions in a modded game
- Survival mode and multiplayer servers
- Windows and macOS
- Removing the Java settings after the shulker is made
