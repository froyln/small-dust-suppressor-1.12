# Research log

Everything here is about Minecraft 1.12 / 1.12.2, except section 32. "Simulated" means the decompiled 1.12 block code running in a test program, not the full game.

This log is in the order in which things happened, and it keeps the failed ideas. For how the finished machines work, read [the paper](paper.md).

## Where it stands

**The goal is reached.** A CCE shulker box can be made on a normal server with a machine of 7 x 9 x 6 to 7 x 9 x 8 blocks and 2 restarts, and one is enough for a whole world.

| Step | Machine | Volume in blocks | Sections |
|---|---|---|---|
| Rails | about 800 rails in a line | long | 2 |
| Dust with snow and torches | 208 x 6 x 11, then 36 x 20 x 22 | 13,728, then 15,840 | 4 to 7 |
| The net resets itself, Java settings needed | 13 x 13 x 13, then 9 x 9 x 9 (`java`) | 2,197, then 729 | 8 to 12 |
| No Java settings, shots right after a restart | 11 x 11 x 21, then 9 x 9 x 17 | 2,541, then 1,377 | 13 to 19 |
| A chest instead of the jukebox, half the shots | 9 x 9 x 10 (`chest`) | 810 | 26 |
| Narrower or lower | `chest7` and `flat` | 560 to 720 | 27, 28 |
| The net around the chest, three links | `mini` | 378 to 504 | 29, 30 |

**Ideas that are closed.** Small rail loops (21 to 25), trapdoors (3), portals and columns (4, 27), a net for any moment without settings (13, 14), a comparator that floats without the first shot (17, 26, 30), and the button in newer versions (32).

**Still open**

- Nobody has reported building a chest machine by hand, and none was tested in singleplayer.
- 7 x 8 x 6 can work, but without reserve. A better search might find a strong one.
- Redstone that runs between the restart and the shot was never tested.

## Goal

Make a CCE shulker box in the End, where instant tile ticks (ITT) cannot be turned on, without building a huge rail suppressor.

## Sources

- YouTube videos: `Ss8FUZxwYNE` and `v8oN9Hi1Jyg` (CCE shulkers), `urXcdtFY2fM` and `1TsjOKUKEqo` (ITT), `0mY6V73ULWo` and `0Fwuve4njcY` (resetting suppressors), `vZhkyMnjrTA` (budlines)
- Threadstone-Wiki
- Decompiled Minecraft 1.12 source code

## 1. Can it be done without any suppressor?

No practical way was found. This comes from reading the code and is not a proof.

| Idea | Why it was discarded |
|---|---|
| Swap a comparator for a shulker during its own updates | A dispenser would have to fire instantly, which needs ITT |
| Turn on ITT in the End | Needs liquid pockets, nether lava or a fortress lava well, and the End generates none |
| Instant falling | Gravity blocks still wait for a tile tick |
| "Already decorating" exception | Needs an unpopulated End spike chunk |
| Overflow the End city map | Needs more than 1,500 known cities |
| Async word tearing at an End gateway | One try per gateway, and harder than any suppressor |
| Tile entity stored at a wrong position | The unsafe code exists, but nothing useful triggers it |
| Tile entity left behind by a piston | It removes itself after about 2 ticks |

So a `StackOverflowError` is needed once, and the question becomes how small that suppressor can be.

## 2. Smaller rail suppressors

| Java state | Rails needed at the default stack |
|---|---|
| Fresh start | about 800 to 900 |
| After 1 to 20 s of other redstone | 600 to 1,200 |
| Same chain fired dozens of times | about 3,100 |

Java optimises code that runs often, and optimised code uses less stack per update. A rail line that works once can therefore stop working. 400 rails only overflowed with a stack of about 512 KB.

## 3. The tiny trapdoor suppressor from newer versions

The small suppressor in `v8oN9Hi1Jyg` appears to use trapdoors that change how dust connects. In 1.12, dust ignores whether a trapdoor is open, and a trapdoor sends no block updates. About 150,000 random small builds, up to 5 x 5 x 3, were simulated: none looped forever, and the deepest reached about 250 nested updates.

## 4. Columns and other blocks

| Idea | Result |
|---|---|
| Cactus, sugar cane, carpet or snow columns | One level per block, limited to about 240 by height |
| Breaking a full nether portal | Depth 244 |
| Simple dust field, 480 dust | Depth 520 |
| Snow cascade over open trapdoors | Works, but needs 102 trapdoors per shot |

## 5. Dust shapes

A searched flat shape reached a depth of 587 with 73 dust, much better than rails. Twelve in a row worked in the real game, but the machine was 208 blocks long and needed snow and torches after every shot.

Dust update order depends on coordinates, see [positions](positions.md).

## 6. Budding

| Piston tests | Moves | Left budded |
|---|---|---|
| Powered rails | 44,213 | 9 |
| Dust | about 42,000 | 0 |

Pistons update everything close enough to be powered by the moved block, so dust notices. Rails can be powered from farther away and can miss it.

Rebuilding the End exit portal does bud dust, which gave the crystal tower. It was dropped because it only works in the End and needs the dragon fight.

A rail loop that suppresses and resets itself was also searched, with about 900,000 random builds plus directed searches. None was found.

## 7. Compact 3D net

A 36 x 20 x 22 dust net replaced the long line and needed only 2 snow and 2 torches. It worked in the real game, with occasional misses. One cause was the order of the instructions: the trapdoors must be opened last.

## 8. Self-resetting net

The lever and the floating comparator charge the same net, so nothing has to be re-armed. See [how it works](how-it-works.md).

At the default stack size this first failed 6 of 6 shots in the real game, with a 15 x 15 x 15 net, although the simulator had passed. The simulator had no pauses, so Java had not finished optimising the code. After adding pauses, it failed the same way.

A smaller stack, `-Xss320k`, fixed vanilla. The modded game still failed, because Linux gave the server thread a recycled 1016 KB stack. Turning off that stack cache fixed it. See [setup](setup.md).

Sizes 11, 13, 15, 17 and 19 were tried, and 13 x 13 x 13 was chosen.

## 9. Any position

The original only worked at a few places: 14 of 3,000 random positions were strong enough.

A first finder looked for places where every dust had exactly the same update order. It was too strict and slow, because some places with a different order are just as strong. Measuring every layout in all 1,024 position classes showed that strips behave alike every 8 strips. Seven more layouts were searched, one for each missing strip type. Two of them needed extra attempts to become strong enough.

Result: a spot for 300 of 300 random positions, at most 12 blocks away. See [positions](positions.md) and [test results](test-results.md).

## 10. Removing unneeded blocks

The searches left many blocks and dust that did nothing. Each one was removed in random order and put back if either shot became weaker than the weakest shot before, or if charging the net became deeper. This was repeated until nothing more could go, five times per version, and the smallest result was kept.

The eight versions together went from 13433 to 8235 blocks and dust, 39% fewer, with the same strength. The material was changed to cyan terracotta and stone slabs, which behave the same for redstone.

## 11. Smaller machines

Smaller sizes were searched at `2000 60 2000`. The number is the weaker of the two shots.

| Size | Best result | Simulated recipes that worked |
|---|---|---|
| 13 x 13 x 13, the current machine | 2,168 | see [test results](test-results.md) |
| 13 x 11 x 13 | 2,183 | 6 of 6 |
| 13 x 9 x 13 | 1,896 | 6 of 6 |
| 11 x 11 x 11 | 2,184 | an earlier 1,931 version: 9 of 9 |
| 9 x 9 x 9 | 1,695 | 72 of 72 |
| 7 x 7 x 7 | 932 | not tested, too weak |

The 9 x 9 x 9 version also made a CCE shulker in the real game. Longer searches might make these sizes stronger.

## 12. 9 x 9 x 9 for every position

Eight 9 x 9 x 9 nets were searched, one per strip type. Types 0, 4, 6 and 7 needed extra attempts, and type 6 improved most after it was searched at a better column in its strip. The weakest is type 4 with 1,622 nested updates.

In the simulator, a shot usually needed less than 1,400, but it varies with how far Java has optimised the code. One of 96 recipes failed for this reason, so the 13 x 13 x 13 versions were kept as a backup with more reserve.

## 13. Normal Java settings

The goal was a self-resetting machine for a server whose Java settings cannot be changed.

- Every power step of the dust ends up nested, so the depth is limited by the total power in the net. The nets reach about 85% of it.
- Starting from the dense 9 x 9 x 9 net at a low temperature was much better than the old way: 2,827 at 13 x 13 x 13 in 45 seconds, against 2,168 before.
- The search was made faster by precomputing the update order, skipping dust that would not change, and rejecting bad changes after half the work.
- Two and three entrances for the comparator shot raised the total power, but the nets grown that way were weaker at the same size.
- Tests over many Java starts showed that only the first overflow needs a lot of depth, so the search then favoured the block shot.

| Size | Block shot | Comparator shot |
|---|---|---|
| 15 x 15 x 15 | 5,617 | 4,112 |
| 17 x 17 x 17 | 6,604 | 4,240 |
| 19 x 19 x 19 | 7,580 | 4,513 |

The final net only works at one position type, which repeats every 32 blocks in X and in 2 of every 32 strips in Z.

## 14. Smaller, without any settings

The 19 x 19 x 19 machine was tested again on a copy of a real server, with normal settings. In one server start the disc shot missed 3 of 3 times, and in another the first shot missed 3 of 3. The earlier tests had simply used too few server starts.

**One shulker makes the next.** A comparator that reads a CCE shulker throws an error on every update, so it suppresses without filling the stack. In the simulator and in the game, a comparator and a jukebox next to one CCE shulker made another one. A machine is needed only once.

**Fewer shots.** Putting the disc in before the shots, without a comparator there, does not work. The disc then really goes in, which makes the jukebox forget its block type, so breaking it no longer updates the comparator. All three kinds of shot are needed, and the disc and jukebox shots must be in the same session.

**Firing right after a restart.** Java first runs code in a slow form with much larger stack frames. Machines were loaded, saved, and fired in a new Java process with the default 1 MB stack:

| Shot after the start | Nested updates needed |
|---|---|
| First | 800 to 1,200 |
| Second, 0.5 to 8 s later | mostly 800 to 1,700, at most 2,311 in 64 tries with the 9 and 19 block nets. But the 13 block net, which gives 2,300, missed 5 of 11 |
| After loading again in the same session | the 9 and 13 block nets missed 10 of 10 |

So the 9 x 9 x 9 net is enough for a first shot. For two shots in one session there must be two loaded comparators, which gave the two-comparator machine.

**What makes the second shot harder.** All misses came after a first shot that had run more than about 21,000 updates in total. The north net was therefore searched for reaching its depth with few updates. That went from about 24,000 to 16,000, and the simulated misses went from 3 of 29 to none in 29.

| Net | Size | Block shot | Comparator shot | Dust |
|---|---|---|---|---|
| South, fires second | 11 x 11 x 9 | 2,588 | 2,255 | 389 |
| North, fires first | 11 x 9 x 9 | 1,570 | 1,366 | 251 |

The real server is less forgiving than the simulator for second shots, so the recipe floats only one comparator per restart.

**A crash in survival.** One jukebox shot crashed the test server. The block had been broken with a fast tool while the PC was busy. The click ended too early for the server, so `PlayerInteractionManager.updateBlockRemoving` finished the block later in the server tick, where an error is fatal. Breaking by hand leaves about a second of slack.

## 15. The disc shot missed on a calm PC

In modded singleplayer both comparators floated after the side shots, but the disc made both of them fall, twice out of two. The log showed no overflow. The same machine had worked in tests, because those ran while the PC was busy with other programs (load 20 to 45 on 12 threads). Java optimises code in background threads, and on a busy PC they are late, so the code stays slow and overflows sooner.

**A test that does not depend on luck.** `-XX:-BackgroundCompilation` makes Java wait for each optimisation. This is the worst case for the machine, and it gives the same result every time:

| Machine | Side shots | Disc needs / has | Jukebox needs / has |
|---|---|---|---|
| 11 x 11 x 21 | worked 5 of 5 | missed 5 of 5, has 1,366 | not reached |
| 15 x 13 x 25 | worked | 1,578 / 2,309 | 1,873 / 2,843 |

The real client with that flag behaved the same: the old machine missed the disc, and the new one made the CCE shulker.

With normal settings and the user's mods, the new machine made the CCE shulker in 3 of 3 fresh game starts, two of them on a calm PC (load 7 to 9). After `cce:reset` and a restart, the south side floated again.

A `NoClassDefFoundError` can appear in the log after the disc shot. The overflow happened while Java loaded the crash report class. The shot still counts, and a restart clears it.

## 16. Back to 11 x 11 x 21

The old 11 x 11 x 21 machine had a weak disc side that did not use its whole box. A longer search raised that side from 1,366 to 1,946 and the jukebox side from 2,255 to 2,365, in the same outer size.

Results in modded singleplayer, one fresh game start per run, starting with both comparators floating:

| Machine | Jukebox broken | Disc shot | CCE shulker |
|---|---|---|---|
| 15 x 13 x 25 | by hand | 12 of 12 | 10 of 12 |
| 11 x 11 x 21 | by hand | 9 of 9 | 6 of 9 |
| 11 x 11 x 21 | stone axe | 9 of 9 | 7 of 9 |
| 11 x 11 x 21 | Efficiency V and Haste II | 6 of 6 | 4 of 6 |
| 11 x 11 x 21 | creative, at once | 8 of 8 | 8 of 8 |

Every miss was the jukebox shot, the second one of the session. Most misses came while the PC was calm (load 7 to 15 on 12 threads).

**The disc side is solved, the jukebox side is not.** The difference between the two sizes is too small to count with this few runs. Breaking the jukebox faster did not clearly help in survival either, so breaking it by hand stays the recipe. The simulator is too kind here: it missed only 1 of 40 with the small machine and 0 of 40 with the big one, and its worst case (`-XX:-BackgroundCompilation`) needs only 1,883 for the jukebox.

What would really fix it is a recipe with only one shot per session.

## 17. Why the jukebox missed, and the fix

**Is there a recipe with one shot per session?** Probably not in survival. The break code asks the jukebox which block it is after the block is already gone, so only the disc insert can make it remember. That insert updates every comparator next to the jukebox, or behind a full block next to it. A normal insert would need something between them that turns into a full block without sending updates, or a comparator that loses its support without an update. In the 1.12.2 code:

| Idea | Result |
|---|---|
| Piston under the comparator | the base stops being solid when it extends, but it also updates the comparator |
| Huge mushroom or normal tree as the block between | they send updates when they grow |
| 2 x 2 spruce tree | grows silently, but needs 5 x 5 free space and always covers the jukebox or the comparator |
| Replacing the jukebox with another block | only the End platform, a stronghold portal, a nether portal or the dragon do that |

**What Java does.** A compiler log (`-XX:+PrintCompilation`) of one good and one missed start showed the difference. The recursion runs through three dust methods. Java gives a method its final, small form after about 5,000 calls.

- Good start: the three methods were still in the slow form after the disc shot, and were optimised during the jukebox shot.
- Missed start: they were optimised during the disc shot, so the jukebox shot used far less stack.

The disc shot overflows at a depth of about 1,000. The old disc side reached that depth after 5,788 calls, right around the limit. That explains why it was random and why a busy PC helped: Java's compiler was late.

**The fix.** `search_half_net.cpp` now counts how often dust is asked to update. The new disc side needs 3,915 calls for a depth of 1,000, in the same 11 x 11 box.

Modded singleplayer, one fresh game start per run, jukebox broken by hand, on a calm PC (load 2 to 6 on 12 threads):

| Disc side | Calls at depth 1,000 | CCE shulker |
|---|---|---|
| Old, alternating with the new one | 5,788 | 5 of 8 |
| New, alternating with the old one | 3,915 | 11 of 11 |
| New, earlier batch | 3,915 | 12 of 12 |
| New, with LiteOptimizer 1.2.13 instead of 1.2.12 | 3,915 | 8 of 8 |

Three of the new runs had the compiler log on. The dust methods stayed slow until the jukebox shot in all three.

**Being fast is not a fix.** With the old disc side, a disc in the off hand and an Efficiency V axe with Haste II worked in 12 of 12 starts with a gap of 0.05 seconds between the clicks, but only in 7 of 10 with a human gap of 0.25 seconds. Without Haste II the server crashed in at least 1 of 8 starts, as described in [always break by hand](copy-a-cce-shulker.md#always-break-by-hand).

**Not solved:** with `-XX:-BackgroundCompilation`, where Java optimises without any delay, the simulated jukebox shot missed 3 of 3 with this disc side. No real game start behaved like that. It was tested on a dedicated server later, see the [test results](test-results.md#two-comparator-machine-normal-server).

## 18. Smaller: 9 x 9 x 17

With the dust code still slow, the jukebox shot needs much less depth. In 30 simulated recipes of the 11 x 11 x 21 machine it needed about 830 in 27 of them, and 1,406 at most, while its net gives 2,365. So both sides could shrink.

| | 11 x 11 x 21 | 9 x 9 x 17 |
|---|---|---|
| Disc side, depth | 1,415 | 1,262 |
| Disc side, calls at depth 1,000 | 3,915 | 3,884 |
| Jukebox side, depth | 2,365 | 1,569 |
| Simulated recipes | 46 of 46 | 52 of 52 |
| Modded singleplayer, by hand, one fresh start per run | 31 of 31 | 23 of 24 |
| Dedicated server, empty-hand speed, one fresh start per run | 15 of 15 | 15 of 15 |

The one miss was the jukebox shot. The difference between 31 of 31 and 23 of 24 is too small to prove that the small one is worse, but it has less reserve on both sides, so the bigger one stays the default.

**Smaller shapes** for each half, after two search rounds. The disc shot needed up to 1,123 in the simulator, so none of these has any reserve:

| Half | Best jukebox side | Best disc side |
|---|---|---|
| 9 x 9 x 5 | 1,199 | 1,079 |
| 9 x 7 x 7 | 1,286 | 1,088 |
| 7 x 9 x 7 | 1,212 | 1,129 |

This does not prove that 9 x 9 x 17 is the smallest possible, only that this search found nothing smaller with a margin.

## 19. One schematic per kind of position

The two-comparator machine had one schematic, for one strip in 16, so the closest spot could be 550 blocks away. Now there are nine and the closest one is at most about 15 blocks away.

**Two strips for the price of one.** Bucket numbers are `number XOR strip`. Moving 8 strips further and adding 8 to the number gives the same order in a set of 16 buckets, and a slightly different one in a set of 32. Moving 16 further and adding 16 gives the same order in both. So the search now measures a net in its strip and in the one 8 further (`TWIN=1`), and eight nets cover all 32 strips.

**Search.** Random nets of half the 9 x 9 x 17 size at 8 values of the lowest bits per type, then longer rounds with the best ones, then grown into the 11 x 11 x 21 size. About an hour on 12 threads.

**What the server test taught.** The first type 0 had a north side with a depth of 1,323 for the block shot, and its comparator fell without an overflow in both strips. A north side with 1,371 worked. Dust calls also matter for that shot: type 0 needed 8,127 to reach a depth of 1,000. The search had only counted them for the disc shot. With `BOTHT=1` it counts both, and the new north sides reach 1,550 to 1,820.

The small type 4 failed in the same way with a south side of 1,253. Four more search rounds at the same value of the lowest bits did not improve it. A fresh search at 11 other values did in one round, and the final one has 1,662. So when a type gets stuck, change the column first.

## 20. A crash while loading the 9 x 9 x 9 machine

A server test of all eight 9 x 9 x 9 schematics crashed once in 35 starts. The disc shot stops in the middle of the dust, so some of it stays charged. Putting the switch block back then often overflows again, which is harmless in a click but leaves the rest unsettled. When the comparator is placed next, it lights up two ticks later in the server's own tick, and its update can set off what is left. An overflow there reaches `MinecraftServer.run`.

With the lever first, the dust settles during the clicks on block 1 and the lever. The comparator's tick then found only 2 nested updates in 200 of 200 simulated rounds, against up to 483 with the old order. `tools/harness/LO.java` measures it.

Two other crashes came from the test itself: the player floated in the corridor, where digging is five times slower, so the server finished the jukebox late. This is the known crash of a break that ends in the server tick.

The two-comparator machine still uses the comparator first. It is loaded from settled dust the first time. Loading it again after a miss was not checked for this.

## 21. The small rail suppressor from 1.13

[This video](https://www.youtube.com/watch?v=IpIwZrlxls0) shows a small rail suppressor for 1.13 and newer. Two 1.13.2 schematics of the same idea, with 11 and 12 rails, were tested to see if it could work in 1.12. **It cannot.**

**Why it loops in 1.13.** When a block state changes, `Chunk.setBlockState` in 1.13 always calls `onReplaced` on the old state. For detector, powered and activator rails that updates everything around the rail and around the block below it, even if the rail only turned. Such an update reaches a normal rail diagonally below, which turns, and turns the detector rail back. This never ends, so the stack overflows.

In 1.12 the same code is in `breakBlock`, which is only called when the block becomes a different block. A rail that turns only updates its 6 direct neighbours, and the chain stops. The other rail code that was compared does the same in both versions. The 1.13.2 code came from unofficial copies.

**Simulated**, with a 1 MB stack and the rotation of the file:

| Schematic | 1.12.2 | 1.12.2 with only that 1.13 change |
|---|---|---|
| 11 rails | 2 nested updates, no overflow | overflows on the first click only |
| 12 rails, resets itself | 2 nested updates, no overflow | overflows on 3 of 3 clicks |

With the change, the other three rotations never overflowed. In 1.12, random clicks, replaced rails and redstone blocks on both layouts never passed 44 nested updates. Nothing was tested in the real game, in either version.

**Another rail loop in 1.12?** See the next section.

## 22. Searching for a small rail loop in 1.12

None was found, and there is now good evidence that no small one exists. It is not a proof.

**A fast simulator.** The rail turning code was copied to C++. It gave the same result as the real 1.12.2 classes in 40,000 of 40,000 random builds, and it loops with both 1.13 schematics when the 1.13 rule is on. It only knows rails and redstone blocks. Section 23 checks the other blocks.

**What 1.12 allows**

- A normal rail only turns after an update from a power source block, and only if it has exactly 3 rails around it.
- The only rail that sends such an update when it turns is the detector rail, and in 1.12 it only reaches rails directly beside it at the same height.
- Two normal rails, one powered and one not, can undo each other forever, with as few as 6 rails. But each turn needs a new update from outside.
- In 7,660 single layer builds that never settled, no detector rail kept turning. With rails stacked in the same column some do, and they can make another normal rail turn, but the updates run out.

**Exact search.** For each build, the program follows every possible order of the updates that the detector rails send, up to a limit of a few thousand states, and looks for a cycle. It also tries the real order.

| Rule | Builds checked | Builds with a cycle | Longest chain without a cycle |
|---|---|---|---|
| 1.12 | 44.7 million | 0 | about 11 turns |
| 1.12 with the 1.13 update | 2.5 million | 539 | more than 40 turns |

Both rules used the same method, partly from the same starting builds, with up to 26 rails. The builds are small changes of each other, so they are not independent.

Earlier attempts in this search proved little, because they did not find the 1.13 loops either.

## 23. How close 1.12 gets to a rail loop

The closest builds found lack two updates. No build was found that lacks only one, and no 1.12 block was found that could supply them.

**Counting the missing updates.** The search uses the 1.13 rule to find builds with a cycle. For each one it then forbids the updates that only 1.13 sends, one by one, and keeps those the cycle cannot do without. An update here means one detector rail reaching one normal rail.

| Updates missing in 1.12 | Times found |
|---|---|
| 0 (a 1.12 loop) | 0 |
| 1 | 0 |
| 2 | 977,204 |
| 3 | 67,735 |
| 4 or more | 40,040 |

Most of these are repeats or small changes of a few builds. The updates are removed in a random order, so a count can be too high, but not too low within the states checked. The cycles are in any update order. None of the ones that lack two was tested in the order the game uses.

**The smallest one** has 10 rails (`nets/rails/near_loop_10_needs_2.txt`). Its normal rail at 3,4,3 must be updated by the detector rails at 4,5,3 and 3,6,3. Both are higher than the rail, so in 1.12 they never reach it. Another build lacks two updates from one detector rail to two different normal rails.

Three more rounds started from these builds, with up to 24 rails. One of them also rewarded a turning detector rail at the same height as the rail that is not reached. All of them stopped at two.

**Can another block pass the update on?** The code of every 1.12 block that reacts to updates was read. To help, a block must react to a rail that only turns, do it in the same tick, and count as a power source.

- Redstone dust updates others only if its power changes. The shape of a detector rail does not change its power.
- Comparators are told when a detector rail turns, but they wait for a later tick. So do repeaters, torches and observers.
- Doors, trapdoors, fence gates, dispensers and hoppers change without updating their neighbours.
- Powered and activator rails can switch on or off when their line turns, and they send updates, but they are not power sources, so normal rails ignore them.
- Blocks that break or explode send an update only once.

This was read, not tested in the game. It is still not a proof that no loop exists.

## 24. Every rail build up to 9 rails

No connected build of normal, detector and activator rails with up to 9 rails was found that loops in 1.12. With the 1.13 rule, 9 rails are enough. This search does not sample builds. It goes through all of them, with every choice of rail kind and power that matters.

| Rails | Shapes | Builds tested | Builds where a detector rail can keep turning | Builds with a cycle |
|---|---|---|---|---|
| 2 to 5 | 8,128 | 36,392 | 0 | 0 |
| 6 | 92,241 | 1,372,640 | 0 | 0 |
| 7 | 1,188,414 | 47,948,544 | 0 | 0 |
| 8 | 15,743,089 | 9,320,832 | 0 | 0 |
| 9 | 213,074,015 | 117,211,664 | 1,150 | 0 |

**Builds that were skipped.** For 8 and 9 rails, builds that cannot loop were left out first. In a fixed build a detector rail has only two shapes, one for each axis. So to keep turning it needs a normal rail that keeps turning on each axis. That normal rail needs exactly 3 rails around it and a turning detector rail directly beside it. Rails too far from these to matter were left out too. The 7 rail builds were checked with and without this step, and both found nothing.

**How each build is tested.** From 20 random starting shapes, the program follows every order of updates and looks for a way back to an earlier state where a detector rail turned. Then it checks if the updates of the detector rails alone can keep that going.

**Controls**

- An independent program counted the same number of shapes for 2 to 5 rails.
- With the 1.13 rule, the program finds the cycle in two 9 rail builds when it gets only their positions (one is `nets/rails/cycle_9_1.13.txt`). With the 1.12 rule the same positions give none.
- Four known 1.13 builds were tested 1,000 times each. The cycle was seen in 96% to 100% of the tries.

A first version of the test missed three of those four builds, because it updated the rails at random and they came to rest. It was replaced before these results.

**What this does not cover.** The 20 starting shapes are random, so one build could be missed by bad luck. Bigger builds are only covered by the searches in sections 22 and 23. The test uses the rail simulator, not the game.

## 25. The "Rail Update Skipper"

A second small rail build, by _Mikarific_, saved in a recent game version. It does not work in 1.12 either.

It ran in the real 1.12.2 block code, in all four rotations. The glass was replaced with top slabs, because rails do not stay on glass in 1.12.

| Rule | Updating each of the 21 rails once | About 65,000 random action runs |
|---|---|---|
| 1.12 | stops at depth 10 | stops at depth 19 or less |
| 1.12 with the 1.13 update | one rail passes depth 3,000 without an end, in one rotation | not needed |

## 26. A chest instead of the jukebox, and a button as the suppressor

One suppressed shot less, no disc, and only one comparator. On a normal server, half of the two-comparator machine is enough.

**Bug 1: containers update comparators too early.** Chests, droppers, dispensers, furnaces and hoppers call `updateComparatorOutputLevel` in `breakBlock`, before their tile entity is removed. If that update is suppressed, the block is gone and the tile entity stays. The jukebox does the same only if its block type is remembered, which is why it needs the suppressed disc.

**Bug 2: a shulker box has two unsafe casts.** A chest is an `IInventory`, so a comparator reads the wrong data without an error. But `BlockShulkerBox.getBlockFaceShape` casts to `TileEntityShulkerBox`, and that throws a `ClassCastException`. Buttons and levers call it when they check if they can stay.

**The button.** A button checks its sides in a fixed order: above, below, south, north, east, west. It stops at the first side that can hold it. So it can hang on a normal block and still throw, if the shulker comes earlier in that order. Below is a good place for the shulker: put the button in the spot above it, on the side of a block next to that spot. Every update of the button then throws.

**The recipe**

1. Load the machine with a chest where the jukebox was, and float the comparator.
2. Break the chest with an empty hand. The comparator pops and the chest data stays.
3. Place a shulker box there.
4. Place the button above it, on the side of another block.

**Simulated, real block code.** With a dropper 32 of 32 worked. A dispenser, chest, furnace and hopper worked once each. A jukebox without the disc shot failed, as expected. The button then made a normal CCE shulker, the kind that comparators throw on, in every one of those runs.

**In the game.** A private copy of a Carpet 1.12.2 server, with a new start for each run. A script joins as a player and breaks blocks at empty-hand speed. The blocks around the button were placed by command.

| Machine | Java settings | Restarts before the chest | Worked |
|---|---|---|---|
| 9 x 9 x 9, types 3, 5 and 6 | the two settings | none | 5 of 5 |
| Half of the 11 x 11 x 21, 11 x 11 x 12, type 5 | none | 2 | 1 of 1 |
| Half of the 9 x 9 x 17, 9 x 9 x 10, types 1, 3, 5 and 6 | none | 2 | 17 of 17 |
| The same half, type 5 | none | 1 | **1 of 10** |

So on a normal server both restarts are needed: one after loading, one after floating the comparator. The half has 193 to 218 dust.

"Worked" means that a lever next to the button threw both times it was used, a comparator stayed floating after its block next to the button was broken, and the server kept running. After one more restart, tested once, the lever still threw. In one of the runs that worked, the log showed no stack overflow for the first shot, although the comparator floated. The reason is not known.

**After that** the nine halves became schematics, and the whole [guide](chest-machine.md) worked with all of them, including the normal CCE shulker made with the button. See the [test results](test-results.md#chest-machine-normal-server). Singleplayer is not tested.

**Other ideas that failed.** Reading the code found no way to get a wrong tile entity without a first suppression:

- A comparator removes its own tile entity before it updates anything.
- No block was found that silently stops holding a comparator. Trapdoors never hold one.

## 27. A smaller chest machine

The chest machine needs only two shots, and each one is the first shot after a restart. So the net does not need the reserve of the two-comparator machine. `search_half_net` ran on smaller boxes, starting from the 9 x 9 x 7 net. The table shows one position, 2000 60 2000. The machine is 3 blocks longer than the net.

| Net | Dust | Depth, block 1 / chest | Two shots on the server |
|---|---|---|---|
| 9 x 9 x 7, `chest` | 207 | 1,723 / 1,571 | see section 26 |
| 7 x 9 x 7 | 156 | 1,463 / 1,269 | 5 of 5 |
| 8 x 7 x 7 | 135 | 1,251 / 1,137 | 3 of 3 |
| 7 x 7 x 7, two nets | 121 and 131 | 1,142 / 1,002 and 1,200 / 1,052 | 0 of 5, the chest shot misses |
| 9 x 9 x 5 | 148 | 1,442 / 1,208 | not tested |
| 7 x 9 x 5 | 111 | 1,101 / 906 | not tested |

The 8 x 7 x 7 net is promising, but it was only tried at this one position, which is the easiest one.

**Position types.** At first the other types reached only 1,040 to 1,270 for the chest shot. Trying all 32 alignments of the low bits helped some, and types 0, 1 and 4 also needed a net 8 wide. The final eight nets reach 1,187 to 1,305.

**Depth alone is not enough.** A type 1 spot with a depth of 1,205 failed 3 of 3 chest shots, while type 7 with 1,187 never failed. The type 1 spot needs 8,300 dust updates to reach a depth of 1,200. The likely reason is that Java compiles the code during the shot, and compiled code uses less stack. That spot was removed. The best type 1 spot reaches 1,243 and worked in all its tests. See the [test results](test-results.md#smaller-version-chest7).

**Trimming.** `PRUNE` must run at a position the net was made for, and with `TWIN` only if the net also works in the twin strip. Otherwise it removes blocks that are needed.

**Nether portals, read in the code only.** A portal block that finds its frame broken removes itself and updates its neighbours at once, so a portal collapses in one nested chain without dust. One full portal reaches only 244 (section 4). Two crossing portals would share a column, but the game lights a portal only if there are no portal blocks inside its frame yet, so the second one cannot be lit. No other way to join them was found, and it was not simulated.

## 28. A chest machine 7 blocks high

The 8 x 7 x 7 net of section 27 worked at 2000 60 2000, so the same size was searched for all eight position types, with all 32 alignments of the low bits. Only types 3 and 5 reached enough depth at 8 wide. Types 0, 2, 4 and 7 needed 9, and types 1 and 6 needed 10.

"Updates" is the number of dust updates needed to reach a depth of 1,000 in the worse of the two shots. The last column is the two shots on the server.

| Type | Net width | Depth, chest shot | Updates | Worked |
|---|---|---|---|---|
| 1, first net | 9 | 1,126 | 6,006 | **0 of 6** |
| 6, first net | 8 | 1,188 | 5,508 | 5 of 6 |
| 6, second net | 9 | 1,138 | 4,877 | 15 of 20 |
| 1, final | 10 | 1,172 | 3,820 | 20 of 20 |
| 6, final | 10 | 1,344 | 4,471 | 20 of 20 |
| 4, final | 9 | 1,137 | 3,919 | 26 of 26 |
| 3, final | 8 | 1,131 | 3,970 | 26 of 26 |
| 7, final | 9 | 1,223 | 5,097 | 11 of 11 |

So depth and updates count together. Types 4 and 6 (second net) have the same depth, but the one with 1,000 more updates missed a quarter of its shots. A net with a depth of about 1,130 needs fewer than 4,000 updates. For the search, `PT` with `BOTHT=1` is the price of an update, and 60 was too low: 100 to 150 gave the final nets of types 1 and 6.

The result is 8, 9 or 10 x 7 x 10 with 135 to 171 dust. That is lower than `chest7`, but not much smaller in volume, so both stay. See the [test results](test-results.md#7-blocks-high-flat).

## 29. A net that wraps around the chest

**Looking for another bug first.** Two ideas were read in the code, not simulated:

- *Instant tile ticks left on.* `World.immediateBlockTick` turns `scheduledUpdatesAreImmediate` on, runs one tick, and turns it off without a `finally`. A suppression inside it would leave the setting on until a restart. Only springs call it, and the End generates none. The setting is separate for each dimension, so it does not help there.
- *Blocks that throw without any depth.* The update methods of all blocks were scanned for state reads and tile entity casts without a check, and the suspicious ones were read. All of them look at the block first, except the shulker box that this machine already uses.

**The empty space.** The chest machine is 3 blocks longer than its net, because the chest stands in front of it. Those 3 layers are almost empty. With `FRONT=2` the search box starts at the chest, so the net fills the space around it. An opening 1 wide and 4 high stays free, and the player does everything through it from the north.

One position, 2000 60 2000. The sizes are for the whole machine until the shulker is placed:

| Machine | Dust | Depth, block 1 / chest | Server |
|---|---|---|---|
| 8 x 7 x 7 | 129 | 1,258 / 1,081 | chest shot missed, 0 of 4 |
| 7 x 7 x 7 | 116 | 1,124 / 987 | not tested |
| 8 x 8 x 7 | 146 | 1,253 / 1,134 | chest shot missed, 0 of 1 |
| **8 x 7 x 8** | 144 | 1,395 / 1,198 | **31 of 31**, before trimming |

The nets of this section were replaced by the smaller ones of section 30.

Of those 31 starts, 8 ran with one server at a time, on a calmer PC (load 3 to 6). The 8 x 7 x 8 machine also did the whole guide once, 1 of 1: the shulker, the button, the normal CCE shulker, and both still threw after a restart. It is 448 blocks in volume. `flat` has 560 at this position. The button and the jukebox of the last steps go in front of it, as in the other sizes.

**All position types.** All 32 alignments of the low bits were tried for the eight types, then the best ones were refined. Types 2, 4, 5 and 6 fit in 8 wide, type 3 needs 9, and types 0, 1 and 7 need 10. "Updates" is the number of dust updates to reach a depth of 1,000 in the worse shot.

| Type | Depth, chest shot | Updates | Worked |
|---|---|---|---|
| 1, first net | 1,171 | 4,497 | **11 of 12** |
| 6, second choice | 1,155 | 4,357 | **3 of 4** |
| 6, first net | 1,245 | 4,767 | **21 of 22** |
| 1, final | 1,217 | 3,949 | 20 of 20 |
| 6, final | 1,187 | 3,743 | 20 of 20 |
| 7, final | 1,332 | 4,536 | 28 of 28 |
| 0, 2, 3, 4 and 5, final | 1,155 to 1,198 | 3,582 to 4,021 | 65 of 65 |

This is the same rule as in section 28: about 4,000 updates or fewer, or much more depth. Starting the search from the best nets of *other* types, instead of refining the first net of the same type, is what fixed types 1 and 6. Type 7 has the most updates of the final nets, so it is the first one to suspect if a shot misses.

**Size.** 448 to 560 blocks of volume, without the plank in front, against 560 to 700 for `flat` and 630 to 720 for `chest7`. The dust is about the same as in `flat`, because the depth needs it: the gain comes from using the empty space. A machine 7 long (8 x 7 x 7) reached only 1,081 and missed every shot, so with this kind of net 8 is probably close to the limit.

## 30. Three links instead of one

**The depth is the sum of the signal strengths.** In every net of section 29, the depth of the chest shot is 95 to 98% of the sum of the strengths of all its dust. So a smaller net needs stronger dust.

**The switch block.** The comparator powers one dust, and the switch block keeps that dust apart from the net until the first shot is done. It stood beside the dust, over a diagonal link, so breaking it opened one link. Now it stands on top of the dust. Three dusts, one block higher, get connected at once when it is broken, so every dust of the net is closer to the comparator (`UPS=1` in the search).

**Updates matter more than expected.** Nets for 2000 60 2000, two shots on the server:

| Machine | Switch | Dust | Depth, block 1 / chest | Updates | Worked |
|---|---|---|---|---|---|
| 8 x 7 x 7 | beside | 130 | 1,285 / 1,089 | 4,039 | 1 of 3 |
| 9 x 7 x 7 | beside | 130 | 1,285 / 1,071 | 3,617 | 3 of 3 |
| 7 x 9 x 7 | on top | 131 | 1,262 / 1,205 | 3,486 | 3 of 3 |
| 7 x 8 x 7 | on top | 118 | 1,134 / 1,100 | 3,713 | 3 of 3 |
| 7 x 8 x 6 | on top | 108 | 1,086 / 1,038 | 3,591 | 4 of 4 |
| 7 x 8 x 6, another net | on top | 107 | 1,062 / 1,037 | 3,559 | 1 of 4 |
| 6 x 9 x 7 | on top | 121 | 1,122 / 1,105 | 3,851 | 3 of 4 |
| 6 x 8 x 7 | on top | 111 | 1,061 / 1,019 | 4,287 | 1 of 3 |

So a depth of about 1,070 is enough with 3,600 updates, and 1,089 is not enough with 4,000. **7 x 8 x 6, 336 blocks, can work** but has no reserve: two nets with nearly the same numbers gave 4 of 4 and 1 of 4. The better one also has a full block above the button, so its button would not work (see below). The chosen size is one block higher.

**All position types.** 7 x 9 x 6 is enough for types 3 and 5. The others needed 7 or 8 long.

These are the numbers at the best position of each type. The worst ones are in [positions](positions.md#the-chest-machines).

| Type | Size | Dust | Depth, block 1 / chest | Updates |
|---|---|---|---|---|
| 0 | 7 x 9 x 8 | 144 | 1,338 / 1,195 | 4,713 |
| 1 | 7 x 9 x 8 | 139 | 1,352 / 1,264 | 3,678 |
| 2 | 7 x 9 x 7 | 136 | 1,375 / 1,256 | 3,944 |
| 3 | 7 x 9 x 6 | 116 | 1,164 / 1,090 | 3,103 |
| 4 | 7 x 9 x 7 | 142 | 1,327 / 1,224 | 3,352 |
| 5 | 7 x 9 x 6 | 120 | 1,213 / 1,130 | 3,312 |
| 6 | 7 x 9 x 7 | 136 | 1,357 / 1,287 | 3,976 |
| 7 | 7 x 9 x 8 | 149 | 1,273 / 1,248 | 4,105 |

An earlier type 1, 7 x 9 x 7 with a depth of 1,150 and 3,837 updates, missed one chest shot. Type 0 was hard to improve: more width, height or other alignments did not help. It has the most updates, so it is the first one to suspect.

**The button needs an empty space above it.** The first nets of types 2, 3 and 7 fired both shots, but the button did not throw. A button that gets an update looks for any side that could hold it, and it starts with the block above. A full block there ends the search, so it never asks the shulker box, which is what throws. A top slab there is fine. The builder now refuses such a net. Only the test of the whole guide found this.

**Looking for a way without the first shot.** The comparator could float without a suppression if the block under it stopped being solid without an update. All block changes without updates were read:

- A piston can be set to extended silently, but only if it was replaced by another piston between two steps of the same tick. That is not possible by hand.
- Building an iron golem or a wither removes its blocks silently, but the game updates the neighbors of all of them right after.
- The dragon's exit portal is rebuilt silently, see [older designs](older-designs.md). It fixes the place of the machine, so it was not used.

## 31. All nets measured again

For the [paper](paper.md), all 60 nets of the machines without Java settings were measured again, at every position the script gives. The numbers in this log and in [positions](positions.md) were confirmed.

**Depth and signal strength.** Section 30 found that the depth of the chest shot is 95 to 98% of the total signal strength. With both shots of all 60 nets it is 79 to 98%, and 94% in the middle. The big nets are at the low end and the small ones at the high end. There is a simple reason for the limit: every change of a dust removes at least one step of strength, so there cannot be more changes than steps. In a traced shot of `mini` type 5, a total strength of 1,266 gave 1,251 changes and a depth of 1,213.

**Depth and updates again.** `chest` type 6 needs 7,417 updates and still worked in every test, with a depth of 1,401. `chest7` type 1 has 6,182 and 1,243. So more updates are fine when there is enough depth. The limit of about 4,000 is only for nets with a depth near 1,130.

**A trap in the measuring.** `TWIN=1` also measures the net 8 strips further. With `CLS=1` that made two good positions of `mini` type 5 look far too weak, 387 instead of 1,213. Use `CLS=1` without `TWIN`.

## 32. Does the button work in newer versions?

**No.** The question was whether the button of section 26 survived the fix that ended the comparator way in 1.20.2. It was fixed much earlier.

| | 1.12.2 | 1.15.2, 1.17.1, 1.18.1 | 1.21, 1.21.4 |
|---|---|---|---|
| Button and a shulker box with chest data | throws | fixed | fixed |
| Comparator and a shulker box with jukebox data | throws | throws | fixed |

These versions were read as decompiled code. 1.13 and 1.14 were not checked, so the exact version of the button fix is not known.

**Why the button is safe there**

- The shulker box checks `instanceof ShulkerBoxBlockEntity` before it uses the data. With other data it counts as a normal full block.
- The button only asks the block it hangs on, not all six sides.

**Why the machine does not work either**

- Since 22w11a (1.19), block updates wait in a queue, so dust cannot fill the stack.
- 1.21 still keeps the old tile entity when another block is placed there. From 1.21.1 on, wrong data is rejected or removed.

**Test.** The real classes of 1.21 and 1.21.4 ran in a test program, with every kind of tile entity in every block state that can have one, about 900,000 cases per version. The checks for shape, support and redstone power never threw. The comparator code was only read, and nothing was built on a server.

**What is left in newer versions**, from the [Discontinued Features Wiki](https://mcdf.wiki.gg/wiki/Java_Edition:Update_Suppression), not tested here:

- Sound suppression, up to 1.21: the tile entity of a calibrated sculk sensor inside another block. This is the closest relative of the button. The code without a check is still in 1.21.
- A bug of the experimental redstone, from 1.21.2 on. It needs Redstone Experiments.
- Filling the memory of the game. This is hard to set up.

The same page lists a lever or button above a shulker box for 17w18a, a snapshot of 1.12, with a `NullPointerException`. So a part of the idea was known before this project. The way with chest data and a `ClassCastException` is not on that page.
