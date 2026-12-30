# Use the position script

`tools/find_spot.py` tells you **which schematic** to paste and **where**, for the coordinates you want. It only calculates. It does not touch your game or your world.

Using Litematica? [The mod](../mod/README.md) for LiteLoader, Forge and Ornithe does the same with one command in the game.

## 1. Get the files

You need [Python 3](https://www.python.org/downloads/). Most Linux systems already have it.

On the GitHub page, press **Code > Download ZIP** and unpack it. Or, with the GitHub CLI:

```bash
gh repo clone froyln/dust-suppressor
```

Then open a terminal inside that folder.

## 2. Choose your coordinates

Stand where you want the machine and press F3. Use the three numbers after **Block:**. They are whole numbers, and negative ones are fine.

- They are the place for the **comparator**, near the middle of the machine.
- In the Nether, use the numbers you see there. Do not divide by 8.
- Keep Y between 8 and 249.

## 3. Run it

Write X, Y and Z separated by spaces:

```bash
python3 tools/find_spot.py -1200 64 -350
```

On Windows, use `py` instead of `python3`.

It answers:

```
schematic:         schematics/size_9/type2.schematic
lowest corner:     -1195 57 -351
comparator:        -1192 62 -347
block 1:           -1192 61 -347
lever on block 1:  -1191 61 -347
switch block:      -1191 62 -346
jukebox:           -1192 62 -349
lever, stays ON:   -1192 63 -348
```

The comparator is not exactly where you asked, because the script moves to the closest spot that works. That is up to about 12 blocks. If you do not like the spot, try other numbers nearby.

**Use these exact numbers.** One block to the side can be enough to make the machine fail.

### More reserve

The 9 x 9 x 9 machine has less reserve than the older 13 x 13 x 13 one. If it misses often, add `13` to get the bigger machine:

```bash
python3 tools/find_spot.py -1200 64 -350 13
```

Then clear 13 blocks in each direction instead of 9.

### Normal server, no Java settings

Add `pair` for the two-comparator machine:

```bash
python3 tools/find_spot.py 5000 70 5000 pair
```

The answer has the parts of both sides, south and north. Clear 11 blocks in X and Y and 21 in Z. See [the guide](normal-parameters.md).

Add `chest` for the chest machine, 9 x 9 x 10. Clear 9 blocks in X and Y and 10 in Z. See [its guide](chest-machine.md), which also has the smaller versions `chest7`, `flat` and `mini`.

```bash
python3 tools/find_spot.py 5000 70 5000 chest
```

## 4. Paste it with Litematica

1. Copy the schematic it named into the `schematics` folder of your game.
2. Clear the area: 9 blocks in each direction, starting at the **lowest corner**. Keep water and lava out.
3. In the game, press `M`, then **Load Schematics**, choose the file and press **Load Schematic**.
4. Open its placement and set the origin to the **lowest corner**. For the example: X `-1195`, Y `57`, Z `-351`. No rotation, no mirror.
5. In creative, use the **Paste Schematic in World** mode to place it.

## 5. Check before you use it

Look at these blocks with F3 and compare them with the answer:

- the **jukebox**
- the **switch block**, wooden planks
- the **lever that stays ON**

If all three match, the machine is in the right place. Restart the game, make sure the [Java settings](setup.md) are active, and continue with [make a CCE shulker](make-a-cce-shulker.md). Use the positions from your answer instead of the ones in that guide.

## Problems

| Message or problem | What to do |
|---|---|
| `No spot found` | Y is too low or too high. Use 8 to 249 |
| `invalid literal for int()` | Use whole numbers, without commas or decimals |
| It prints the help text | Write exactly three numbers, or three numbers and `chest`, `pair`, `pair9`, `9`, `13` or `19` |
| `can't open file` | Open the terminal in the `dust-suppressor` folder |
| The comparator drops when you break block 1 | Check the paste corner and the Java settings, then load and fire again |

For the reason behind all this, see [positions](positions.md).
