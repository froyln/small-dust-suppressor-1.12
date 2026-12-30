# Test results

"Simulated" means the decompiled 1.12 block code running in a test program with a 320 KB stack. "Real game" means Minecraft 1.12.2.

## Summary

The current schematics. Each run is a new start of the server or of the game. "Server" is a private copy of a Carpet 1.12.2 server where a script joins as a player.

| Machine | Server, all types | Whole guide on the server | Singleplayer, real game client |
|---|---|---|---|
| `java` | 48 of 48, one shot missed and was repeated | the same runs | 2 of 2, in one game start |
| `11x11x21` | 86 of 86 | from loaded comparators | 31 of 31 with mods, one type |
| `9x9x17` | 63 of 63 | from loaded comparators | 23 of 24 with mods, one type |
| `chest` | 27 of 27 | the same runs | not tested |
| `chest7` | 96 of 96, both shots | 8 of 8 | not tested |
| `flat` | 121 of 121, both shots | 8 of 8 | not tested |
| `mini` | 111 of 111, both shots | 8 of 8 | not tested |

No server crashed in these runs. Not tested for any of them: a server that is busy with other redstone, Windows and macOS.

**What these numbers do not say.** A machine that misses 1 time in 40 would still pass 111 tests in a row about 6 times in 100.

## 9 x 9 x 9 versions

| Test | Full recipes that worked |
|---|---|
| Real game, type 5 at 2000 60 2000, vanilla | 1 of 1 |
| Real game, type 4 at 2012 60 2463, vanilla | 1 of 1 |
| Real Carpet 1.12.2 server, type 5 at 2000 60 2000, with the settings | 2 of 2 |
| Same server without the settings | 0 of 1, the second shot missed |
| Simulated, 32 random positions, all eight types | 95 of 96 |

Type 4 is the weakest of the eight. The first two real game tests were in the End, singleplayer, creative, with the Java settings from [setup](setup.md), in one game start.

The failure was type 3 at `1208 155 10062`, in the first recipe after a fresh start: the disc shot did not overflow. Java needs more depth on some starts, and this size has less reserve. In that case, take the disc out and try again.

**All eight schematics on a dedicated server.** A private copy of a Carpet 1.12.2 server, started with the two settings. Each schematic was built from its file at two random far positions, between 3,000 and 20,000 blocks from the centre, with three fresh server starts per position. A script plays the whole recipe in one session at empty-hand speed, see `tools/server_test_9.py`.

| Type | CCE shulker | Shots that missed |
|---|---|---|
| 0, 1, 2, 4, 5, 6, 7 | 42 of 42, 6 each | 0 |
| 3 | 6 of 6 | 1, fixed by loading again |

The switch block in these files was stone. The current files have planks, and made the CCE shulker in 16 of 16 starts, one at each position, without a miss.

**The order of loading matters.** These 48 used the lever before the comparator. With the old order, comparator first, 34 of 35 worked and the server crashed once, with type 3, while the parts were placed again after the disc shot. That run stopped there, so it covers types 4 to 7 at one position only. The two orders in the simulator, with 25 rounds of loading, shooting and the disc for each type:

| Order | Most nested updates in the server tick | Crashes |
|---|---|---|
| Comparator, then lever | 483 | 4 of 200 rounds, types 3, 4, 5 and 6 |
| Lever on, then comparator | 2 | 0 of 200 rounds |

On the server, 63 more rounds with each order had no crash and no miss, so the crash is rare.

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

## Chest machine, normal server

A private copy of a Carpet 1.12.2 server with its own rules and no Java settings except the memory. Each schematic was built from its file at two random far positions, in two different strips. Type 5 used 2000 60 2000 and one far position. A script joins as a player and does every step of [the guide](chest-machine.md) at empty-hand speed, with both restarts, see `tools/server_test_half.py`.

| Type | Comparator floated | Button suppressor | CCE shulker | Server crashes |
|---|---|---|---|---|
| 0, 1, 2, 3, 4, 5, 7 | all | 21 of 21, 3 each | 21 of 21, 3 each | 0 |
| 6 | all | 2 of 2 | 2 of 2 | 0 |
| 8 | all | 4 of 4 | 4 of 4 | 0 |

The comparator floated in 30 of 30 tries. Three of those tries went no further, see the last point.

- After one more restart the button still threw, and both shulkers kept their data, in 19 of 19 checks, at all 18 positions.
- Pressing the button by hand: the server stayed up in 2 of 2, and the lever still made the button throw.
- Without the second restart, an earlier test worked in only 1 of 10.
- A few server starts took minutes because of a slow name lookup on the test PC, and the script gave up. Those runs are not counted. They were repeated, except one of type 6.

Not tested: singleplayer, and a person building it by hand.

### Smaller version, `chest7`

The same server and method, with its own eight schematics. "Two shots" stops after placing the shulker box and checks that it has the data of the chest. The button is not tested there.

| Test | Worked | Server crashes |
|---|---|---|
| Two shots, 28 positions, 3 or 4 tries each | 96 of 96 | 0 |
| Every step of the guide, once with each of the eight types | 8 of 8 | 0 |
| Two shots at `-10455 88 -15735`, type 1, a spot with less depth | **0 of 3** | 0 |

The script no longer gives that last kind of spot. In some runs that worked the log showed no stack overflow although the shot was suppressed. The reason is not known.

### 7 blocks high, `flat`

The same server and method, with the final eight schematics.

| Test | Worked | Server crashes |
|---|---|---|
| Two shots, 29 positions, 3 or 5 tries each | 121 of 121 | 0 |
| Every step of the guide, once with each of the eight types | 8 of 8 | 0 |

Per type, two shots: type 0 6, type 1 20, type 2 6, type 3 26, type 4 26, type 5 6, type 6 20, type 7 11. Earlier nets for types 1 and 6 missed and were replaced, see section 28 of the [research log](research-log.md#28-a-chest-machine-7-blocks-high).

### The net around the chest, `mini`

The same server and method, with the final eight schematics.

| Test | Worked | Server crashes |
|---|---|---|
| Two shots, 32 positions, one in every strip, 3 tries each | 96 of 96 | 0 |
| Two shots with one server at a time, types 0, 3 and 5, 5 tries each | 15 of 15 | 0 |
| Every step of the guide, once with each of the eight types | 8 of 8 | 0 |

Earlier nets missed or did not work with the button, and were replaced. See sections 29 and 30 of the [research log](research-log.md#30-three-links-instead-of-one).

The test program clicks blocks without checking that a player can see them. A separate calculation says that every block of the guide can be clicked from the north, but no person or real game client has done it.

Not tested for `chest7`, `flat` and `mini`: singleplayer, a person building it by hand, and a server that is busy with other redstone.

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

- Size 13 types 0, 2, 3, 4, 6 and 7, in the real game
- The Overworld and the Nether in the real game
- The current versions in a modded game
- The chest machines in singleplayer, or built by a person
- Any machine on other servers, with other mods, with more than one player online, or next to running redstone
- Windows and macOS

## The Litematica mod

Versions 1.1.0 to 1.5.0 in real 1.12.2 games, one for each loader, with only Litematica and what it needs. Singleplayer, in the End.

| Test | LiteLoader | Forge | Ornithe |
|---|---|---|---|
| No coordinates: the place for the player's block, both sizes | same as the script | same | same |
| Coordinates, both sizes, and `~ ~2 ~-13.5` | same as the script | same | same |
| 1.2.0: `java`, the 9 x 9 x 9 one, with and without coordinates | same as the script | same | same |
| 1.2.0: colors stay on wrapped lines, and the `java` message fits in the closed chat | yes | yes | yes |
| 1.2.1: the same commands, with the new loading order in the `java` message | same as the script | same | same |
| 1.3.0: `chest`, with and without coordinates, and the message fits in the closed chat | same as the script | same | not tested |
| 1.3.0: `chest` over a machine already built at `-7559 54 13545` | lines up | lines up | not tested |
| 1.4.0: `chest7` and `flat`, with and without coordinates, and the messages fit in the closed chat | same as the script | same | not tested |
| 1.4.0: over machines already built, `flat` types 1 and 3 and `chest7` type 1 | lines up | lines up | not tested |
| 1.5.0: `mini`, with and without coordinates, `chest`, `chest7`, `flat` and `java` again, and the messages fit in the closed chat | same as the script | same | not tested |
| 1.5.0: over a machine already built, `mini` type 6 (LiteLoader) and type 7 (Forge) | lines up | lines up | not tested |
| Over a machine already built at `2000 60 2000` | lines up | lines up | lines up |
| Missing number, wrong number, wrong size, impossible height | error and how to use it | same | same |
| Same command two times | one placement | one | one |
| Leave the world and join again | still there | still there | still there |

`mod/check_spots.py` compares the shared code with `tools/find_spot.py` at 2,002 positions for the seven sizes: all the same.

Litematica for Forge cannot place `.schematic` files, so the mod lets it convert them. The converted files of these tests were compared with the originals: every block is equal.

Versions 1.3.0 to 1.5.0 were built for Ornithe but not started there. The Ornithe code of 1.4.0 and 1.5.0 differs from 1.2.1 in one line, which gets the corner of the schematic from the shared code. The LiteLoader files were compiled with MaLiLib 0.52.0 instead of 0.53.0, and tested with 0.54.0.

These tests check the command and the placement. The suppressors themselves have their own tests above.

Not tested: a multiplayer server, the mod together with many other mods, and other versions of Litematica or MaLiLib.
