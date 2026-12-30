# Small self-resetting dust suppressors for Minecraft 1.12.2

**How each one works, how they were found, and what was tested**

froyln, December 2026. Describes version 1.5.0 of the [project](https://github.com/froyln/small-dust-suppressor-1.12). There is also a [PDF of this paper](paper.pdf).

## Summary

An update suppressor stops the game in the middle of a chain of block updates. In Minecraft 1.12.2 that makes it possible to create a *CCE shulker box*, a block that throws an error each time a comparator reads it. The usual suppressor is a line of about 800 rails or more.

This paper explains seven machines that do the same job with a compact net of redstone dust, and two tiny suppressors that come out of them. The smallest machine is 7 x 9 x 6 blocks with 116 dust. None of them needs rails, snow or pistons, and all but one work with normal Java settings. Four ideas make them small:

1. **Dust nests very deep.** When a net loses power, almost every step of signal strength becomes one more nested update. In all 60 nets measured here, the depth was 79 to 98% of the total signal strength.
2. **The net charges itself again.** The first shot leaves a floating comparator, which powers the same net for the next shot.
3. **Right after a restart, Java needs far less depth.** Its code still runs in a slow form that uses much more stack.
4. **A chest can replace the jukebox.** That removes two of the four suppressed shots.

![The seven machines at the same scale](../images/paper/machines.png)

*Figure 1. The seven machines at the same scale, seen from the north west. Each one is the schematic for `2000 60 2000`. Grey-green is terracotta, light grey is slabs, red is dust.*

**Words used here.** *Depth* is the number of dust updates that are nested inside each other. A *shot* is one player action that makes the stack overflow. *Simulated* means that the 1.12 dust code runs in a test program. *On the server* means a private copy of a real Carpet 1.12.2 server, where a script joins as a player.

## 1. The goal

A comparator reads a shulker box with a cast that is not checked. If the data stored at that position belongs to another block, such as a jukebox, the cast fails with a `ClassCastException`, or CCE. A shulker box in that state suppresses updates for free and for ever.

To make one, a tile entity must stay behind after its block is gone. The game always removes it, unless something stops the game between those two steps. So one suppression is needed to build the thing that makes suppression easy.

The project started with the End in mind. Instant tile ticks, which other methods use, need liquid pockets that the End does not generate. No practical way without a stack overflow was found, so the question became: **how small can that first suppressor be?**

## 2. Update suppression

### 2.1 Updates are nested

When a block changes, the game calls its six neighbours one after the other: west, east, down, up, north, south. There is no queue. If the second neighbour changes too, it updates *its* neighbours before the third one is called. Every level stays on the Java stack until it returns.

When the stack is full, Java throws a `StackOverflowError`. Everything that was still waiting is never called.

![Nested updates when block 1 is broken](../images/paper/nested_updates.svg)

*Figure 2. The first shot of every machine. The comparator is fourth in the list, so it is never told that the block below it is gone.*

### 2.2 Only a player action is safe

The server runs each player action inside a task that stores errors and logs them. The action stops in the middle, and the game goes on. Scheduled ticks, entities and tile entities do not have this protection: an error there stops the server. That is why every shot is a click of a player, and why blocks must be broken with an empty hand. If a break ends too early for the server, it finishes the block later in its own tick.

### 2.3 How deep is deep enough?

It depends on Java, not only on the machine. Java first runs code in a slow form with large stack frames. It compiles code that runs often, and compiled code uses much less stack.

| Moment, with the default stack of 1 MB | Depth needed |
|---|---|
| First shot after a restart | 800 to 1,200, up to 1,800 when Java compiles very fast |
| Second shot, if the first one used fewer than about 5,000 dust updates | about the same |
| Second shot otherwise | more than 2,800 in some starts |
| Any time later | up to more than 7,600 |

A level costs about 1 KB of stack at first, and less than 150 bytes at the end. So there are two ways to stay small: **make the stack smaller**, or **shoot right after a restart**. The `java` machine does the first, all others do the second.

## 3. The dust net

### 3.1 Why dust

A rail line gains about one level per rail. Dust gains one level per step of signal strength, and one dust can have up to 15 steps.

Dust does not know that its source is gone. It only looks at the dust around it and takes the highest strength minus one. When the source disappears, dust at 15 sees a neighbour at 14 and becomes 13. That neighbour is updated, sees 13 and becomes 12, and so on. The net goes down in small steps, and each step happens *inside* the one before.

![One shot of the smallest machine](../images/paper/one_shot.svg)

*Figure 3. Simulated first shot of `mini` type 5, without a stack limit. The net starts with a total strength of 1,266. It takes 1,251 changes to lose it, and the deepest point is 1,213 levels. In the game the stack is full before the end.*

### 3.2 The depth is the total signal strength

Every change removes at least one step of strength. So the number of changes cannot be higher than the sum of the strengths of all dust, and the depth cannot be higher than the number of changes. The surprise is how close the nets get to that limit.

![Depth against total strength](../images/paper/depth_and_strength.svg)

*Figure 4. Both shots of all 60 nets of the six machines without Java settings, simulated at the weakest position the script gives. The middle value is 94%.*

This gives a simple rule for making a net smaller: **use stronger dust, not more dust.** Dust close to the power source counts up to 15 times as much as dust at the end of a line. Good nets are balls around the source, not lines.

### 3.3 The number of updates matters too

A good net is deep, but it also gets there quickly. Java compiles a method after about 5,000 calls. If a shot asks dust to update too many times before the stack is full, the code is compiled during the shot, the frames get smaller, and the same net is no longer deep enough.

![Which nets worked](../images/paper/depth_and_updates.svg)

*Figure 5. Chest shots of 22 nets on the server, 3 to 28 starts each. Nets high on the left work. "3 of 4" means that 3 of 4 starts worked.*

There is no sharp border, because the number of starts is small and Java is not the same every time. As a rule, a depth of about 1,130 was enough with fewer than 4,000 updates. With about 4,800 updates, 1,245 was not always enough.

### 3.4 Why the position matters

Dust collects its own position and its six neighbours in a Java `HashSet`, and updates them in the order of that set. The order comes from the coordinates:

```
number = x + 31*y + 961*z
bucket = (number XOR (number >> 16)) & 15      (or & 31 after the set has grown)
```

Another order sends the updates along another path. The same net can be 1,200 levels deep in one place and 400 in another. Only two parts of the number matter:

- **The lowest 5 bits** change with every block.
- **The 5 bits above bit 16** stay the same inside a strip about 68 blocks wide in Z.

Both come together with an XOR. So moving 8 strips further and adding 8 to the low bits gives nearly the same order. One net covers four of the 32 kinds of strip, and **eight nets cover the world**. The machines with two nets, and `chest`, have a ninth one.

![Where mini works](../images/paper/positions.svg)

*Figure 6. A part of the world from above, at Y 60. Each blue point is a place where the comparator of `mini` can go. No point is near a border, because the strip must not change inside the machine.*

[The script](use-the-script.md) and [the mod](../mod/README.md) do this calculation. That is also why a machine must never be moved, rotated or mirrored.

## 4. The part that all machines share

Every net has the same small mechanism at its edge. It has two power sources, and it uses one after the other.

| Part | Job |
|---|---|
| Block 1 | holds the comparator, and the lever on its east side |
| Lever on block 1 | charges the net for the first shot |
| Lever that stays ON | powers the comparator from behind, through a solid block |
| Comparator | charges the net for the second shot |
| Switch block | keeps the comparator's dust apart from the net until the first shot is done |

![The steps of a chest machine](../images/paper/chest_steps.svg)

*Figure 7. A `mini` machine from the side, west of it, north on the left. The dust net is drawn as a box. In the other machines the switch block is beside the first dust, not above it.*

**First shot, break block 1.** The lever is on the east side, so it is updated second. It pops, the net loses its power, and the stack overflows. The comparator above is fourth and is never told. It floats.

**Recharge, break the switch block.** The dust in front of the comparator connects to the net. The comparator is still on, so it charges the whole net again.

**Second shot, any update of the comparator.** It has no block below, so it pops. The net loses its power and overflows again. The game stops in the middle of whatever updated the comparator.

Nothing in the net is used up. To load it again, only block 1, the lever, the comparator and the switch block are placed again. That is what *self-resetting* means here.

## 5. From a suppression to a CCE shulker

### 5.1 The jukebox way: four shots

A jukebox updates the comparator when it is broken, before its tile entity is removed. But the block is already air at that moment, and the tile entity asks the world which block it is. The answer is *air*, and no update is sent.

The tile entity remembers the answer from an earlier question, unless the block changes. So the disc has to go in **with a suppressed update**: it is inside, the block still says `has_record=false`, and the memory stays. Then the jukebox can be broken with a second suppressed update.

Each of these two needs a floating comparator, which costs one shot each. That makes four. The memory is not saved with the world, so the disc and the jukebox must be done in the same session.

### 5.2 The chest way: two shots

A chest sends its comparator update with its own block type, so it needs no memory:

```java
dropInventoryItems(world, pos, tileEntity);
world.updateComparatorOutputLevel(pos, this);   // the comparator pops: overflow
super.breakBlock(world, pos, state);            // never reached
```

The third line would remove the tile entity. So there is one shot to float the comparator and one to break the chest. A shulker box placed there keeps the chest data.

**The catch:** a chest is an inventory, so a comparator can read it and does *not* throw. But the shulker box has a second cast without a check. When a button or lever asks if it can hang on the box, the box looks for its own lid animation, and that fails with chest data. Section 6.8 uses this.

## 6. The suppressors

| Name in the mod | Size | Volume | Dust | Shots | Restarts | Depth, first / last shot |
|---|---|---|---|---|---|---|
| `java` | 9 x 9 x 9 | 729 | 224 to 253 | 4 | 0, needs Java settings | 1,622 or more |
| `11x11x21` | 11 x 11 x 21 | 2,541 | 581 to 664 | 4 | 3 | disc 1,392, jukebox 1,670 |
| `9x9x17` | 9 x 9 x 17 | 1,377 | 366 to 394 | 4 | 3 | disc 1,206, jukebox 1,352 |
| `chest` | 9 x 9 x 10 | 810 | 193 to 218 | 2 | 2 | 1,488 / 1,352 |
| `chest7` | 7 or 8 x 9 x 10 | 630 to 720 | 155 to 174 | 2 | 2 | 1,330 / 1,187 |
| `flat` | 8 to 10 x 7 x 10 | 560 to 700 | 135 to 171 | 2 | 2 | 1,260 / 1,131 |
| `mini` | 7 x 9 x 6 to 8 | 378 to 504 | 116 to 149 | 2 | 2 | 1,164 / 1,090 |

The depth is the weakest of all types and positions. `mini` has one more plank in front, which is not counted. The names in Figure 1 are the same.

### 6.1 `java`: one small net and a small stack

**Idea.** Make the stack smaller instead of the net deeper. `-Xss320k` gives each new thread about a third of the default stack.

**How it works.** One net and one comparator do all four shots in one session, with a new load before the disc and before the jukebox. With the small stack, the simulated shots usually needed fewer than 1,400 levels even with compiled code, and the nets give at least 1,622.

**The detail that made it work.** On Linux the server thread sometimes got an old stack of 1,016 KB, although the setting was active. `GLIBC_TUNABLES=glibc.pthread.stack_cache_size=0` stops Linux from reusing old stacks.

**Loading order.** The lever goes on before the comparator is placed. After a shot, the dust stays half charged. With the lever first, it settles during the click. With the comparator first, it can settle in the server's own tick, and that crashed the server in 1 of 35 tests.

**Use it** when you can change how the server starts. It is the only one that shoots again and again without a restart.

### 6.2 `11x11x21`: two nets, no settings

**Idea.** Shoot right after a restart, when 800 to 1,200 levels are enough. But the disc shot and the jukebox shot must be in the same session, and loading again in between makes Java compile the code. In tests that missed 10 of 10. So there are **two comparators, each with its own net**, both ready before the last restart.

![The two-comparator machine](../images/paper/pair_layout.svg)

*Figure 8. The two-comparator machine from the side. Both comparators look at the same jukebox through a solid block.*

**How it works.** Load both sides and restart. Float the south comparator and restart. Float the north comparator and restart. Then put the disc in (the north side fires) and break the jukebox (the south side fires).

**The two nets have different jobs.** The first shot of the last session must not wake up Java's compiler, or the second one needs too much depth. So the north net reaches a depth of 1,000 with at most 4,389 dust updates, below the limit of about 5,000. An older north net needed 5,788, and the jukebox then missed in 3 of 8 starts. The south net fires second and has the most depth, 1,670 to 2,365.

**Use it** when you want the most reserve, or a machine you can walk into. It is also the one that was tested most in a real game client.

### 6.3 `9x9x17`: the same with less reserve

When the north net keeps the code slow, the jukebox shot needs much less: about 830 levels in 27 of 30 simulated recipes, and 1,406 at most. So both nets could shrink from 11 to 9 blocks. The steps are the same. In modded singleplayer it worked in 23 of 24 starts, against 31 of 31 for the big one.

### 6.4 `chest`: half the machine

**Idea.** With the chest way of section 5.2 there are only two shots, and there can be a restart between them. So each shot is the *first shot after a restart*, and one net is enough. This machine is the south half of `9x9x17`, with a chest where the jukebox was.

**How it works.** The six steps of Figure 7. Both restarts are needed: without the second one, only 1 of 10 tries worked.

**What it leaves behind.** Not the CCE shulker yet, but the button of section 6.8. The button makes the CCE shulker with a jukebox, a disc and a second comparator, without the net. So the whole recipe still ends with the normal CCE shulker.

**Use it** as the normal choice on a server whose settings you cannot change. It has the most reserve of the four chest machines.

### 6.5 `chest7`: narrower

`chest` still had a net made for harder shots. A new search made it 7 blocks wide, or 8 for types 0, 1 and 4, with 155 to 174 dust. It showed that depth alone is not enough: one position with a depth of 1,205 missed 3 of 3 shots, because it needed 8,300 dust updates to get there. After that, the search also counted updates.

### 6.6 `flat`: 7 blocks high

The same machine with a net 7 blocks high and 8 to 10 wide. The first nets for two position types missed. With a higher price for updates in the search, the new ones worked in 20 of 20 starts each. The volume is close to `chest7`, so the reason to use it is the height.

### 6.7 `mini`: the smallest

Two changes made this one.

**The net wraps around the chest.** The other chest machines have 3 almost empty layers in front of the net, where the chest is. Here the net fills that space too. Only an opening 1 block wide stays free, and the player does everything through it from the north.

**The switch block opens three links instead of one.** In the other machines it stands beside the first dust and blocks one diagonal link. Here it stands *on top* of that dust. When it breaks, three dusts one block higher connect at once. All dust is closer to the source, so it is stronger, and section 3.2 says that strength is depth.

The result is 7 x 9 x 6 for types 3 and 5, 7 x 9 x 7 for types 2, 4 and 6, and 7 x 9 x 8 for types 0, 1 and 7.

**One more rule.** The first nets for three types made both shots, but their button did not work. The reason is in the next section: there was a full block above it.

**Can it be smaller?** Maybe a little. Two nets of 7 x 8 x 6 blocks were tried. One worked in 4 of 4 starts and the other in 1 of 4, with nearly the same numbers. That is no reserve at all.

### 6.8 The button: a suppressor without a stack

![The button and the copier](../images/paper/button_and_copier.svg)

*Figure 9. Two suppressors that work with an error instead of a full stack.*

A button that gets an update looks for any side that could hold it, in a fixed order: above, below, south, north, east, west. It stops at the first one that can.

Put the shulker box with chest data below the button, and hang the button on a plank beside it. The space above is empty, so the next question goes to the shulker box, and that one throws. The plank would come later and is never asked. **Every update of the button throws.**

It needs no depth and no restart, and it does not miss. If a full block is above the button, the search ends there and nothing throws.

### 6.9 The copier: the last machine you need

A comparator that reads a CCE shulker throws on every update. Put a jukebox next to that comparator. Now the disc and the jukebox are both suppressed by the error, and a shulker box in that place is the next CCE shulker. It uses up nothing, so **a dust machine is needed only once in a world**. See [the guide](copy-a-cce-shulker.md).

## 7. How the nets were found

No net was designed by hand. A program changes a few random blocks, simulates both shots, and keeps the change if the net got better, or sometimes if it got a little worse (simulated annealing). It does more than a thousand tries per second on each processor thread, because it only copies the dust code.

1. **Search.** The score is the depth of the weaker cases, minus a price for dust updates. Both set sizes, 16 and 32 buckets, are measured, and so is the net 8 strips further.
2. **Try all low bits.** A type that gets stuck at one value of the lowest 5 bits often works at another one. Starting from the best net of *another* type also helped.
3. **Remove what does nothing.** Each block is taken out and put back if a shot gets weaker. For the first nets this removed 39% of the blocks.
4. **List the good positions**, for the script and the mod.
5. **Test on a server**, with a real restart before each shot.

The last step is the one that counts. The simulator does not know when Java compiles. Nets that looked fine missed on the server, and one series of tests looked good only because the PC was busy, which made Java's compiler late.

## 8. Results

Each run is a new start of the server or of the game, with an empty-hand break speed. The nets are the final ones.

| Machine | Test | Worked |
|---|---|---|
| `java` | whole recipe, 16 positions, three starts each | 48 of 48, one shot missed and was repeated |
| `11x11x21` | disc, jukebox and shulker, all nine types | 86 of 86 |
| `11x11x21` | modded singleplayer, one type | 31 of 31 |
| `9x9x17` | disc, jukebox and shulker, all nine types | 63 of 63 |
| `9x9x17` | modded singleplayer, one type | 23 of 24 |
| `chest` | whole guide, all nine types | 27 of 27 |
| `chest7` | both shots, 28 positions / whole guide, all types | 96 of 96 / 8 of 8 |
| `flat` | both shots, 29 positions / whole guide, all types | 121 of 121 / 8 of 8 |
| `mini` | both shots, all 32 kinds of strip / whole guide, all types | 111 of 111 / 8 of 8 |

The server never crashed in these runs. "111 of 111" does not mean "always": a machine that misses 1 time in 40 would still pass such a test about 6 times in 100. The full list, with the misses of older versions, is in the [test results](test-results.md).

## 9. What did not work

Short, because each of these has its own part in the [research log](research-log.md).

- **Small rail loops.** The small rail suppressors of 1.13 need an update that 1.12 does not send when a rail turns. A complete search of all builds up to 9 rails found no loop, and the closest bigger builds lack two updates.
- **Trapdoor suppressors of newer versions.** In 1.12 a trapdoor does not change how dust connects.
- **Nether portals, cactus and other columns.** They reach a depth of about 240.
- **Snow and torches that re-arm by hand.** They worked, but they were long or slow to reset. See [older designs](older-designs.md).
- **Skipping the first shot.** No practical way was found to remove the block under a comparator without an update.
- **A 19 x 19 x 19 net for any moment.** It worked in the first tests and missed every shot in some later starts.

## 10. Limits

- **A shot can miss.** Then the comparator falls or the block drops normally. Nothing breaks. Load it again and restart.
- **The chest machines were tested by a script on a server.** Nobody has reported building one by hand, and they were not tested in singleplayer.
- **Other redstone was off.** Dust that runs between the restart and the shot also counts towards Java's limit. That was not tested.
- **Only Linux was tested**, and only 1.12.2.
- **Mods that replace dust updates break it.** With Alternate Current or similar options there is no nesting, so nothing overflows.
- **Section 3 is measured, not proven.** The rules come from these nets and from this simulator.

**Be careful.** An error is only harmless inside a player action. If the game itself updates a button or comparator that throws, the server crashes. Keep running redstone, hoppers, pistons, water and sand away, break blocks with an empty hand, and try it in a copy of your world first.

## 11. More

- [Which one to use, and the guides](../README.md)
- [The game code behind each step](minecraft-code.md)
- [Every test](test-results.md) and [every idea that was tried](research-log.md)
- [The programs](../tools/README.md), including the one that draws these figures
- The CCE shulker, update suppression and instant tile ticks were found by the technical Minecraft community, not by this project. The videos that were used are in the [research log](research-log.md#sources).
