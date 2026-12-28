# Small Suppressor mod

A LiteLoader mod for Minecraft 1.12.2. One command finds the closest place that works, picks the right schematic and puts it in **Litematica**. It does the same as [the script](../docs/use-the-script.md), without leaving the game.

![The placement in Litematica](../images/mod_in_litematica.png)

## Install

Put [small-suppressor-liteloader-1.12.2-1.0.0.litemod](small-suppressor-liteloader-1.12.2-1.0.0.litemod) in `mods/1.12.2`, next to these, and restart the game:

- [LiteLoader](https://www.liteloader.com/) for 1.12.2
- [Litematica and MaLiLib](https://masa.dy.fi/mcmods/client_mods/) for LiteLoader 1.12.2. Tested with Litematica 0.31.4 and MaLiLib 0.54.0.

Only your game needs it. The server needs nothing and never sees the command.

## Use

```
/small-suppressor 5000 70 5000
```

- The coordinates are where you want the comparator. `~ ~ ~` is your own position.
- It uses the 11 x 11 x 21 size. Add `9x9x17` at the end for the smaller one, which has less reserve.
- The machine appears up to 15 blocks away, because only some places work. The chat shows the exact positions.
- **Do not move, rotate or mirror the placement.**
- Typing the same command again puts it back in place, without a second copy.

The placement stays in Litematica after you leave the world. The schematics are saved in `schematics/small-suppressor`.

Then build it and follow [the guide](../docs/normal-parameters.md).

## Build it yourself

Needs JDK 8 (8u302 works, some newer ones fail in ForgeGradle 2.3). Put Litematica's `litematica-liteloader-1.12.2-0.31.4.litemod` in `mod/libs`, then:

```bash
cd mod
./gradlew build
```

The result is in `mod/build/libs`. `python3 check_spots.py` checks that the mod and the script give the same places.
