# dust-suppressor

A small **Minecraft 1.12.2** update suppressor made of redstone dust that **resets its own redstone**. It was made to create a CCE (ClassCastException) shulker box, without a huge rail suppressor.

![Both sizes](images/both_machines.png)

| | [11 x 11 x 21](schematics/size_pair) | [9 x 9 x 17](schematics/size_pair9) |
|---|---|---|
| Position | near any coordinates, in any dimension | same |
| Closest spot | 5 blocks away in the middle case, 15 at most | 4 in the middle case, 14 at most |
| Redstone dust | 581 to 664 | 366 to 394 |
| Reserve | more, **start with this one** | less |
| Snow, torches, pistons, rails | none | none |
| Java settings, game rules | none | none |

**The dust net recharges by itself.** For each side you put back a block, a comparator, a lever and a "switch" block.

## Quick start with the mod

With Litematica on LiteLoader, Forge or Ornithe, [the mod](mod/README.md) does the first two steps below for you. **[Download](https://github.com/froyln/small-dust-suppressor-1.12/releases/latest)**

```
/small-suppressor
/small-suppressor 5000 70 5000
```

Without coordinates, the CCE shulker goes where you stand.

## Quick start without the mod

1. Choose where you want it and ask for the closest spot, for example near `5000 70 5000`:
   ```bash
   python3 tools/find_spot.py 5000 70 5000 pair
   ```
   Write `pair9` instead of `pair` for the smaller size.
2. Paste the schematic it names at the lowest corner it prints. Do not rotate or mirror it.
3. Follow [the guide](docs/normal-parameters.md). It needs 3 server restarts.

## New: a chest instead of the jukebox

The [chest machine](docs/chest-machine.md) is about half as big: **9 x 9 x 10, with 193 to 218 dust**. It also needs no Java settings, only 2 restarts, and no disc for the big shot. It leaves you a button that works as a small suppressor you can use again.

```bash
python3 tools/find_spot.py 5000 70 5000 chest
```

Write `chest7` for a smaller size: **7 x 9 x 10 or 8 x 9 x 10, depending on the position, with 155 to 174 dust**. Write `flat` for one that is only 7 blocks high: **8, 9 or 10 x 7 x 10, with 135 to 171 dust**. Both have less reserve. Write `mini` for the smallest one: **7 x 9 x 6 to 7 x 9 x 8, with 116 to 149 dust**. You use it through a narrow opening from the north, and it is not in the mod yet.

With version 1.5.0 of the mod, use `/small-suppressor chest`, `chest7`, `flat` or `mini`. Version 1.4.0 does not have `mini`, and 1.3.0 only has `chest`. The machines are tested on a dedicated server, not in singleplayer yet.

**Why nine schematics?** Redstone dust updates in an order that depends on its coordinates, so one file cannot work everywhere. The nine together cover the whole world, and the script picks the right one. See [positions](docs/positions.md).

**Already have one CCE shulker?** You never need a machine again: [copy it](docs/copy-a-cce-shulker.md) with one comparator and one jukebox, for free.

Try it in a copy of your world first.

## Even smaller, with Java settings

![The 9 x 9 x 9 machine](images/self_reset_overview.png)

The 9 x 9 x 9 machine also recharges by itself and works near any coordinates, but only with two [Java launch settings](docs/setup.md). With the mod, use `/small-suppressor java`, and the chat shows the settings. With the script, run it without `pair`. Then follow [this guide](docs/make-a-cce-shulker.md). If it misses often, add `13` for the 13 x 13 x 13 one with more reserve.

## Documentation

**[Watch the video](video/how-it-works.mp4)**: how the two-comparator machine works and the full recipe in game, 4 and a half minutes with captions

- [Make a CCE shulker with the main machine](docs/normal-parameters.md): normal server, survival, nothing to change
- [Make a CCE shulker with the chest machine](docs/chest-machine.md): the smallest one for a normal server
- [Copy a CCE shulker](docs/copy-a-cce-shulker.md): one comparator, no machine
- [Make a CCE shulker with the 9 x 9 x 9 machine](docs/make-a-cce-shulker.md): step by step, with a picture
- [Setup](docs/setup.md): the Java settings for the 9 x 9 x 9 machine and why they are needed
- [How it works](docs/how-it-works.md): update suppression, the dust net and the self reset
- [Why it works, in Minecraft's code](docs/minecraft-code.md): the same, step by step through the 1.12.2 code
- [Schematics](schematics/README.md): every file, with its blocks
- [The Litematica mod](mod/README.md): the command `/small-suppressor`, for LiteLoader, Forge and Ornithe
- [Use the position script](docs/use-the-script.md): get the right schematic for your coordinates
- [Positions](docs/positions.md): how to build it anywhere, and why coordinates matter
- [Test results](docs/test-results.md): what was tested, and what was not
- [Research log](docs/research-log.md): every idea tried, including the failed ones
- [Older designs](docs/older-designs.md): the previous machines
- [Tools](tools/README.md): the programs used to find and test the dust net
