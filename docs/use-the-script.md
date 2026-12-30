# Use the position script

`tools/find_spot.py` tells you **which schematic** to paste and **where**, for the coordinates you want. It only calculates. It does not touch your game or your world.

Using Litematica? [The mod](../mod/README.md) for LiteLoader, Forge and Ornithe does the same with one command in the game.

## 1. Get the files

You need [Python 3](https://www.python.org/downloads/). Most Linux systems already have it.

On the GitHub page, press **Code > Download ZIP** and unpack it. Or, with the GitHub CLI:

```bash
gh repo clone froyln/small-dust-suppressor-1.12
```

Then open a terminal inside that folder.

## 2. Choose your coordinates

Stand where you want the machine and press F3. Use the three numbers after **Block:**. They are whole numbers, and negative ones are fine.

- They are the place for the **comparator**, near the middle of the machine.
- In the Nether, use the numbers you see there. Do not divide by 8.
- Keep Y between 8 and 249.

## 3. Run it

Write X, Y and Z separated by spaces, and then the machine:

```bash
python3 tools/find_spot.py -1200 64 -350 chest
```

| Write | Machine | Clear, in X, Y and Z |
|---|---|---|
| `chest` | [chest machine](chest-machine.md) | 9 x 9 x 10 |
| `chest7` | narrower | 8 x 9 x 10 |
| `flat` | 7 blocks high | 10 x 7 x 10 |
| `mini` | the smallest one | 7 x 9 x 9 |
| `pair` | [two comparators](normal-parameters.md), 11 x 11 x 21 | 11 x 11 x 21 |
| `pair9` | the same, smaller | 9 x 9 x 17 |
| nothing | [`java`](make-a-cce-shulker.md), needs [Java settings](setup.md) | 9 x 9 x 9 |
| `13` | `java` with more reserve | 13 x 13 x 13 |

Clear a few more blocks around it, so that you can reach it.

On Windows, use `py` instead of `python3`.

It answers:

```
schematic:               schematics/size_chest/type2.schematic
lowest corner:           -1197 57 -352
comparator:              -1194 62 -349
block 1:                 -1194 61 -349
lever on block 1:        -1193 61 -349
switch block:            -1193 62 -348
chest:                   -1194 62 -351
lever, stays ON:         -1194 63 -350
button:                  -1194 63 -351
second plank:            -1193 63 -351
second comparator:       -1193 64 -351
jukebox:                 -1193 64 -352
```

The comparator is not exactly where you asked, because the script moves to the closest spot that works. That is up to about 16 blocks. If you do not like the spot, try other numbers nearby.

**Use these exact numbers.** One block to the side can be enough to make the machine fail.

## 4. Paste it with Litematica

1. Copy the schematic it named into the `schematics` folder of your game.
2. Clear the area from the table, starting at the **lowest corner**. Keep water and lava out.
3. In the game, press `M`, then **Load Schematics**, choose the file and press **Load Schematic**.
4. Open its placement and set the origin to the **lowest corner**. For the example: X `-1197`, Y `57`, Z `-352`. No rotation, no mirror.
5. In creative, use the **Paste Schematic in World** mode to place it.

## 5. Check before you use it

Look at these blocks with F3 and compare them with the answer:

- the **chest** or the **jukebox**
- the **switch block**, wooden planks
- the **lever that stays ON**

If all three match, the machine is in the right place. Continue with the guide of your machine, linked in the table above, and use the positions from your answer instead of the ones in that guide. For `java`, make sure first that the [Java settings](setup.md) are active.

## Problems

| Message or problem | What to do |
|---|---|
| `No spot found` | Y is too low or too high. Use 8 to 249 |
| `invalid literal for int()` | Use whole numbers, without commas or decimals |
| It prints the help text | Write exactly three numbers, or three numbers and one word from the table in step 3 |
| `can't open file` | Open the terminal in the folder of the project, the one that contains `tools` |
| The comparator drops when you break block 1 | Check the paste corner. For `java`, check the Java settings. Then load it again, and restart if the guide says so |

For the reason behind all this, see [positions](positions.md).
