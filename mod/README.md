# Small Suppressor mod

A client mod for Minecraft 1.12.2, for **LiteLoader, Forge and Ornithe**. One command finds the closest place that works, picks the right schematic and puts it in **Litematica**. It does the same as [the script](../docs/use-the-script.md), without leaving the game.

![The placement in Litematica](../images/mod_in_litematica.png)

## Install

**[Download it from the releases](https://github.com/froyln/small-dust-suppressor-1.12/releases/latest).** Take the one file for your loader, put it next to Litematica and MaLiLib, and restart the game.

| Loader | File | Folder | Tested with |
|---|---|---|---|
| LiteLoader | `small-suppressor-liteloader-….litemod` | `mods/1.12.2` | Litematica 0.31.4, MaLiLib 0.54.0 |
| Forge | `small-suppressor-forge-….jar` | `mods` | Forge 14.23.5.2859, Litematica 0.0.0-dev.20191217.195055, MaLiLib 0.10.0-dev.23 |
| Ornithe | `small-suppressor-ornithe-….jar` | `mods` | Fabric Loader 0.19.3, Litematica 0.40.1, MaLiLib 0.60.2, the modules of OSL 0.16.3 |

[Litematica](https://masa.dy.fi/mcmods/litematica/) and [MaLiLib](https://masa.dy.fi/mcmods/malilib/) have one file for each loader. Use the ones with the name of your loader.

**Ornithe:** Litematica 0.40.1 is made for Ornithe **generation 1**, so the instance must be generation 1 too, not "Gen2". It also needs OSL, the Ornithe Standard Libraries.

Only your game needs the mod. The server needs nothing and never sees the command.

## Use

| Command | What it does |
|---|---|
| `/small-suppressor` | the CCE shulker goes where you stand |
| `/small-suppressor 5000 70 5000` | the CCE shulker goes near these coordinates |
| `/small-suppressor 9x9x17 5000 70 5000` | the smaller suppressor, with less reserve |
| `/small-suppressor chest 5000 70 5000` | the [chest machine](../docs/chest-machine.md), 9 x 9 x 10, about half as big and with 2 restarts |
| `/small-suppressor chest7 5000 70 5000` | a narrower chest machine, 7 or 8 x 9 x 10, with less reserve |
| `/small-suppressor flat 5000 70 5000` | a chest machine only 7 blocks high, 8 to 10 x 7 x 10, with less reserve |
| `/small-suppressor mini 5000 70 5000` | the smallest one, a chest machine of 7 x 9 x 6 to 7 x 9 x 8. You use it from the north |
| `/small-suppressor java 5000 70 5000` | 9 x 9 x 9, which needs Java arguments on the server |

The name also works without coordinates, like `/small-suppressor java`. `java` needs version 1.2.0 or newer, `chest` needs 1.3.0, `chest7` and `flat` need 1.4.0, and `mini` needs 1.5.0.

![The chat after the java command](../images/mod_chat.png)

- The position is where the **CCE shulker** will be placed. That is the jukebox, in the middle of the machine. The script asks for the comparator instead, 2 blocks further south. With `chest`, `chest7`, `flat` and `mini` the CCE shulker is made in the last part, beside the machine, and the chat shows that place and the chest.
- `~` works too, like `/small-suppressor ~ ~5 ~`.
- Without a name it uses 11 x 11 x 21.
- The machine can be up to 15 blocks away, because only some places work. The chat shows the exact positions.
- With a mistake in the command, the chat shows how to use it.
- **Do not move, rotate or mirror the placement.**
- The same command again puts it back in place, without a second copy.

The placement stays in Litematica after you leave the world. The schematics are saved in `schematics/small-suppressor`.

Then build it and follow the guide: [11 x 11 x 21 and 9 x 9 x 17](../docs/normal-parameters.md), [the four with the chest](../docs/chest-machine.md), or [9 x 9 x 9](../docs/make-a-cce-shulker.md).

## The Java arguments of `java`

The `java` suppressor only works when the **server** starts with these two, and the chat shows them each time:

| Where | Value |
|---|---|
| Java argument | `-Xss320k` |
| Environment variable (Linux) | `GLIBC_TUNABLES=glibc.pthread.stack_cache_size=0` |

**Place the lever and turn it ON before you place the comparator.** The other order can crash the server, see [the guide](../docs/make-a-cce-shulker.md#load).

In singleplayer they go in the settings of your instance. The mod only shows them, it cannot change them. They were only tested on Linux. [How to set them](../docs/setup.md).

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
