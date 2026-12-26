# dust-suppressor

A small **Minecraft 1.12.2** update suppressor made of redstone dust that **resets its own redstone**. It was made to create a CCE (ClassCastException) shulker box, without a huge rail suppressor.

![The machine](images/self_reset_overview.png)

| | |
|---|---|
| Size | 13 x 13 x 13 |
| Redstone dust | 603 |
| Full blocks / top slabs | 586 / 493 |
| Snow, torches, pistons, rails | none |
| Put back after each shot | 1 block, 1 comparator, 1 lever, 1 "switch" block |
| Needs | two Java launch settings, see [setup](docs/setup.md) |

## Quick start

1. Set the two Java settings in [docs/setup.md](docs/setup.md). Without them this machine is too small to work.
2. Paste [`schematics/self_reset_suppressor_13.schematic`](schematics/self_reset_suppressor_13.schematic) with its lowest corner at `1995 53 1994`, no rotation or mirror. The position matters, see [docs/positions.md](docs/positions.md).
3. Restart the game.
4. Follow [docs/make-a-cce-shulker.md](docs/make-a-cce-shulker.md).

Try it in a copy of your world first.

## Documentation

- [Setup](docs/setup.md): the Java settings and why they are needed
- [Make a CCE shulker](docs/make-a-cce-shulker.md): step by step, with a picture
- [How it works](docs/how-it-works.md): update suppression, the dust net and the self reset
- [Positions](docs/positions.md): why coordinates matter
- [Test results](docs/test-results.md): what was tested, and what was not
- [Research log](docs/research-log.md): every idea tried, including the failed ones
- [Older designs](docs/older-designs.md): the previous machines
- [Tools](tools/README.md): the programs used to find and test the dust net
