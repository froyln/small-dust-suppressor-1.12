# Test results

"Simulated" means the decompiled 1.12 block code running in a test program with a 320 KB stack, unless a table says otherwise. "Real game" means Minecraft 1.12.2.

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

## Two-comparator machine, normal server

Survival mode, by hand, on a copy of a real Carpet 1.12.2 server, with the default 1 MB stack and no crash-fix rules, at `2000 60 2000`.

| Test | Worked |
|---|---|
| First shot after a restart, this machine and the 9 x 9 x 9 one | 18 of 18 |
| Disc shot, jukebox shot and shulker in one session, broken by hand | 9 of 9 |
| Same, with a fast tool while the PC was busy | the shots worked, but the server crashed |
| Floating both comparators in one session | 2 of 4, so the guide uses one restart per side |
| Loading both sides by hand from the corridor | yes |
| CCE shulker still there after a restart | yes |
| Copying it with one comparator, nothing used up | 1 of 1 |

**The results of the two-comparator machine on this page are for its first 11 x 11 x 21 version.** The current one has the same size and stronger sides. In modded singleplayer it made the CCE shulker in 31 of 31 starts by hand, see the [research log](research-log.md#17-why-the-jukebox-missed-and-the-fix). 

**Dedicated server, current versions.** A private copy of a Carpet 1.12.2 server with its own rules and no Java settings except the memory. One fresh server start per run, the two sizes alternating. A script joins as a player and breaks the jukebox at empty-hand speed, see `tools/server_test.py`.

| Size | Disc shot | CCE shulker | Server crashes |
|---|---|---|---|
| 11 x 11 x 21 | 15 of 15 | 15 of 15 | 0 |
| 9 x 9 x 17 | 15 of 15 | 15 of 15 | 0 |
| 11 x 11 x 21, built from the schematic without any extra block | 15 of 15 | 15 of 15 | 0 |
| Both sizes, at 5009 68 5255 and -7801 90 6359 (within 2 blocks) | 16 of 16 | 16 of 16 | 0 |

**All schematics of the 11 x 11 x 21 size.** Each new one was built from its file at two random far positions, one in each of its two strips, between 3,000 and 20,000 blocks from the centre. Same method as above.

| Type | Comparators floated | CCE shulker |
|---|---|---|
| 0, 2, 3, 6, 7, 8 | 24 of 24 | 36 of 36, 6 each |
| 1 and 4 | 8 of 8 | 20 of 20, 10 each |

**All schematics of the 9 x 9 x 17 size**, tested the same way:

| Type | Comparators floated | CCE shulker |
|---|---|---|
| 0, 1, 2, 3, 4, 6, 7, 8 | 32 of 32 | 48 of 48, 6 each |

The first versions of type 0 in the big size and type 4 in the small one failed: one comparator fell in 2 of 2 tries. The tables are for the final files.

The world was quiet. Redstone dust that runs elsewhere between the restart and the shot, like a clock or a farm, also counts towards Java's limit. That was not tested.

In singleplayer with mods, a machine that was already loaded made the CCE shulker on the first try, once with the default Java settings and once with `-Xss320k`.

| Simulated | Worked |
|---|---|
| Both sides, or disc and jukebox, each in a new Java start | 29 of 29. 11 more ran out of time on a busy PC, and 4 of those were repeated and worked |
| Full recipe at 6 random positions | 6 of 6 |
| Full recipe on vanilla code | 1 of 1 |
| Copying three times in a row, vanilla and Carpet code | 6 of 6 |

## Large machine, any position

The folded 100-stage machine, with the default 1 MB stack and no game rules. Each recipe is 4 shots.

| Test | CCE shulker |
|---|---|
| Simulated, 60 random positions, a new Java start each, Y 5 to 240 | 60 of 60 |
| Simulated, 12 recipes in one Java session, 3 positions | 36 of 36 |
| Carpet 1.12.2 server, 3 far positions in the End, first recipe after a start | 6 of 6 |
| Same server, more recipes in the same session, without a restart | 5 of 5 |

On the server a script joins as a player in survival. It opens all 102 trapdoors and breaks the blocks at empty-hand speed, with the same packets as a real client. Commands put back the snow and torches. See `tools/cascade_test.py`.

A first version of this test cleared the machine with `fill` while it was loaded. That overflowed inside the command and left dead dust behind, so 3 of 4 second recipes missed. Those are not in the table.

The straight version in `schematics/older` missed 1 of 120 simulated recipes. On the server all 4 shots worked at three positions, but the shulker was a normal one, because walking to the far end unloaded the jukebox.

Not tested: hand-placed snow and torches, other rotations, the Overworld and the Nether, and a real client.

## 19 x 19 x 19 version, normal Java settings

**Not reliable.** Later tests on the server copy missed 3 of 3 disc shots in one start, and 3 of 3 first shots in another. The table shows the earlier tests, which used too few starts.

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
- The two-comparator machine on other servers, with other mods, or with more than one player online
- Windows and macOS
