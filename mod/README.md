# Small Suppressor mod

A client mod for Minecraft 1.12.2, for **LiteLoader, Forge and Ornithe**. One command finds the closest place that works, picks the right schematic and puts it in **Litematica**. It does the same as [the script](../docs/use-the-script.md), without leaving the game.

![The placement in Litematica](../images/mod_in_litematica.png)

## Install

**[Download it from the releases](https://github.com/froyln/small-dust-suppressor-1.12/releases/latest).** Take the one file for your loader, put it next to Litematica and MaLiLib, and restart the game.

| Loader | File | Folder | Tested with |
|---|---|---|---|
| LiteLoader | `small-suppressor-liteloader-1.12.2-1.1.0.litemod` | `mods/1.12.2` | Litematica 0.31.4, MaLiLib 0.54.0 |
| Forge | `small-suppressor-forge-1.12.2-1.1.0.jar` | `mods` | Forge 14.23.5.2859, Litematica 0.0.0-dev.20191217.195055, MaLiLib 0.10.0-dev.23 |
| Ornithe | `small-suppressor-ornithe-1.12.2-1.1.0.jar` | `mods` | Fabric Loader 0.19.3, Litematica 0.40.1, MaLiLib 0.60.2, the modules of OSL 0.16.3 |

[Litematica](https://masa.dy.fi/mcmods/litematica/) and [MaLiLib](https://masa.dy.fi/mcmods/malilib/) have one file for each loader. Use the ones with the name of your loader.

**Ornithe:** Litematica 0.40.1 is made for Ornithe **generation 1**, so the instance must be generation 1 too, not "Gen2". It also needs OSL, the Ornithe Standard Libraries.

Only your game needs the mod. The server needs nothing and never sees the command.

## Use

| Command | What it does |
|---|---|
| `/small-suppressor` | the CCE shulker goes where you stand |
| `/small-suppressor 5000 70 5000` | the CCE shulker goes near these coordinates |
| `/small-suppressor 9x9x17` | where you stand, with the smaller suppressor |
| `/small-suppressor 5000 70 5000 9x9x17` | near these coordinates, with the smaller one |

- The position is where the **CCE shulker** will be placed. That is the jukebox, in the middle of the machine. The script asks for the comparator instead, 2 blocks further south.
- `~` works too, like `/small-suppressor ~ ~5 ~`.
- Without a size it uses 11 x 11 x 21. The 9 x 9 x 17 one has less reserve.
- The machine can be up to 15 blocks away, because only some places work. The chat shows the exact positions.
- With a mistake in the command, the chat shows how to use it.
- **Do not move, rotate or mirror the placement.**
- The same command again puts it back in place, without a second copy.

The placement stays in Litematica after you leave the world. The schematics are saved in `schematics/small-suppressor`.

Then build it and follow [the guide](../docs/normal-parameters.md).

## Build it yourself

The code that all three share is in `common`. Each result is in `build/libs` of its folder.

| Folder | Java for Gradle | Before you build |
|---|---|---|
| `liteloader` | 8 | put `litematica-liteloader-1.12.2-0.31.4.litemod` in `liteloader/libs` |
| `forge` | 8 | nothing |
| `ornithe` | 25 | nothing |

```bash
cd mod/forge
./gradlew build
```

For Java 8, 8u302 works and some newer ones fail in ForgeGradle 2.3. `python3 mod/check_spots.py` checks that the mod and the script give the same places.
