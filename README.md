# Small dust suppressor for Minecraft 1.12.2

A small update suppressor made of redstone dust that **resets its own redstone**. It was made to create a CCE (ClassCastException) shulker box without a huge rail suppressor. The smallest one is **7 x 9 x 6 blocks**.

![The seven machines at the same scale](images/paper/machines.png)

**You need a machine only once.** After that, [one comparator copies the CCE shulker](docs/copy-a-cce-shulker.md), for free.

## Which one?

| Name | Size | Dust | Server restarts | Choose it when |
|---|---|---|---|---|
| [`chest`](docs/chest-machine.md) | 9 x 9 x 10 | 193 to 218 | 2 | **you have a normal server. Start with this one** |
| [`mini`](docs/chest-machine.md#the-smaller-versions) | 7 x 9 x 6 to 8 | 116 to 149 | 2 | you want the smallest one |
| [`flat`](docs/chest-machine.md#the-smaller-versions) | 8 to 10 x 7 x 10 | 135 to 171 | 2 | it must be low |
| [`chest7`](docs/chest-machine.md#the-smaller-versions) | 7 or 8 x 9 x 10 | 155 to 174 | 2 | it must be narrow |
| [`11x11x21`](docs/normal-parameters.md) | 11 x 11 x 21 | 581 to 664 | 3 | you play in singleplayer, or want the most tested one |
| [`9x9x17`](docs/normal-parameters.md) | 9 x 9 x 17 | 366 to 394 | 3 | the same, smaller, with less reserve |
| [`java`](docs/make-a-cce-shulker.md) | 9 x 9 x 9 | 224 to 253 | none | you can change the [Java settings](docs/setup.md) of the server |

All of them work near any coordinates, in any dimension. The closest place is usually 4 to 7 blocks away and 16 at most. None needs snow, torches, pistons or rails.

The first four are chest machines. A script tested them on a dedicated server. **Nobody has reported building one by hand yet, and they are not tested in singleplayer.** Smaller ones have less reserve. Try it in a copy of your world first.

## With the mod

With Litematica on LiteLoader, Forge or Ornithe, [the mod](mod/README.md) finds the place and loads the schematic for you. **[Download](https://github.com/froyln/small-dust-suppressor-1.12/releases/latest)**

```
/small-suppressor chest
/small-suppressor mini 5000 70 5000
```

Without coordinates, the CCE shulker goes where you stand. Without a name, it uses `11x11x21`. `mini` needs version 1.5.0 of the mod.

## Without the mod

1. Ask for the closest place, for example near `5000 70 5000`:
   ```bash
   python3 tools/find_spot.py 5000 70 5000 chest
   ```
   Write the name from the table. Two are different here: `pair` is `11x11x21` and `pair9` is `9x9x17`. Without a name you get `java`.
2. Paste the schematic it names at the lowest corner it prints. **Do not move, rotate or mirror it.**
3. Follow the guide of that machine, linked in the table.

**Why so many schematics?** Redstone dust updates in an order that depends on its coordinates, so one file cannot work everywhere. The eight or nine files of each size cover the whole world, and the script picks the right one. See [positions](docs/positions.md).

## How it works

Read **[the paper](docs/paper.md)** ([PDF](docs/paper.pdf)): how each suppressor works, how they were found and what was tested. In short:

1. Breaking a block pops a lever. A net of dust loses its power in more than a thousand nested steps, and Java's stack overflows. The game stops there, so the comparator above is never updated and floats.
2. The floating comparator charges the same net again.
3. Breaking the chest updates the comparator, and the stack overflows a second time. The block is gone, but its data stays.
4. A shulker box placed there gets the wrong data. A button above it now throws an error on every update. That button is a small suppressor that never runs out, and it makes the CCE shulker.

**[Video](video/how-it-works.mp4)**, 4 and a half minutes with captions. It shows the older `11x11x21` machine, which uses a jukebox instead of a chest.

## Documentation

**Guides**

- [Chest machines](docs/chest-machine.md): `chest`, `chest7`, `flat` and `mini`
- [Two-comparator machines](docs/normal-parameters.md): `11x11x21` and `9x9x17`
- [The 9 x 9 x 9 machine](docs/make-a-cce-shulker.md) and its [Java settings](docs/setup.md)
- [Copy a CCE shulker](docs/copy-a-cce-shulker.md): one comparator, no machine
- [The Litematica mod](mod/README.md)
- [The position script](docs/use-the-script.md)

**How and why**

- [The paper](docs/paper.md): everything in one place, with figures
- [How it works](docs/how-it-works.md): the short version
- [Why it works, in Minecraft's code](docs/minecraft-code.md): step by step through the 1.12.2 code
- [Positions](docs/positions.md): why coordinates matter, and the strength of every schematic

**Research**

- [Test results](docs/test-results.md): what was tested, and what was not
- [Research log](docs/research-log.md): every idea tried, including the failed ones
- [Schematics](schematics/README.md): every file, with its blocks
- [Older designs](docs/older-designs.md): the previous machines
- [Tools](tools/README.md): the programs that find and test the nets
