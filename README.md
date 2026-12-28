# dust-suppressor

A small **Minecraft 1.12.2** update suppressor made of redstone dust that **resets its own redstone**. It was made to create a CCE (ClassCastException) shulker box, without a huge rail suppressor.

![The machine](images/self_reset_overview.png)

| | |
|---|---|
| Size | 9 x 9 x 9 |
| Position | any, within about 12 blocks, in any dimension |
| Redstone dust | 224 to 253, depending on the version |
| Blocks | 141 to 183 cyan terracotta, 99 to 136 stone slabs |
| Snow, torches, pistons, rails | none |
| Put back after each shot | 1 block, 1 comparator, 1 lever, 1 "switch" block |
| Needs | two Java launch settings, see [setup](docs/setup.md) |

**Survival, or a normal server?** Use the [two-comparator machine](docs/normal-parameters.md). It needs no Java settings and no game rules, and has a corridor to walk in.

**Exact coordinates, or no server restarts?** Use the [large machine](docs/large-machine.md). One schematic works at any position, without the script, but it is 43 x 3 x 81 and you load it by hand.

**Already have one CCE shulker?** You never need a machine again: [copy it](docs/copy-a-cce-shulker.md) with one comparator and one jukebox, for free.

## Quick start

1. Set the two Java settings in [docs/setup.md](docs/setup.md). Without them this machine is too small to work.
2. Choose where you want it and ask for the closest working spot, for example near `5000 70 5000`:
   ```bash
   python3 tools/find_spot.py 5000 70 5000
   ```
   Paste the schematic it names at the corner it gives, no rotation or mirror. See [docs/positions.md](docs/positions.md).
   If it misses often, add `13` to the command for a 13 x 13 x 13 machine with more reserve.
3. Restart the game.
4. Follow [docs/make-a-cce-shulker.md](docs/make-a-cce-shulker.md).

Try it in a copy of your world first.

## Documentation

**[Watch the video](video/how-it-works.mp4)**: how the two-comparator machine works and the full recipe in game, 4 and a half minutes with captions

- [Setup](docs/setup.md): the Java settings and why they are needed
- [Make one on a normal server](docs/normal-parameters.md): bigger, but nothing to change, and made for survival
- [The large machine](docs/large-machine.md): any coordinates, no script and no restarts, but more work
- [Copy a CCE shulker](docs/copy-a-cce-shulker.md): one comparator, no machine
- [Make a CCE shulker](docs/make-a-cce-shulker.md): step by step, with a picture
- [How it works](docs/how-it-works.md): update suppression, the dust net and the self reset
- [Why it works, in Minecraft's code](docs/minecraft-code.md): the same, step by step through the 1.12.2 code
- [Schematics](schematics/README.md): every file, with its blocks
- [Use the position script](docs/use-the-script.md): get the right schematic for your coordinates
- [Positions](docs/positions.md): how to build it anywhere, and why coordinates matter
- [Test results](docs/test-results.md): what was tested, and what was not
- [Research log](docs/research-log.md): every idea tried, including the failed ones
- [Older designs](docs/older-designs.md): the previous machines
- [Tools](tools/README.md): the programs used to find and test the dust net
