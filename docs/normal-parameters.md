# Version for normal Java settings

This machine is **19 x 19 x 19** and works with the default 1 MB stack. Nothing has to be changed on the server.

![The 19 x 19 x 19 machine](../images/size_19_overview.png)

| | |
|---|---|
| Redstone dust | 1,812 |
| Cyan terracotta | 1,148 |
| Stone slabs, top half | 836 |
| Reset | by itself, the same as the small machine |

## Use it

```bash
python3 tools/find_spot.py 2000 60 2000 19
```

Paste `schematics/size_19/type5.schematic` at the **lowest corner** it prints, with no rotation or mirror. Then follow [make a CCE shulker](make-a-cce-shulker.md) with the positions from the script. The steps are identical.

It works in fewer places than the small machine. In 60 random tries the closest spot was about 255 blocks away in Z in the middle of the results, and 520 at most. X moved 20 at most.

## Why this size

The stack needed is very regular: about 8 nested updates per KB in the worst case.

| Stack | Worst first shot measured |
|---|---|
| 640 KB | 4,323 |
| 800 KB | 5,603 |
| 950 KB | 6,803 |
| 1,024 KB | 7,395 |

Only the first overflow after a start needs that much. Later shots usually needed less than 4,300. This machine gives 7,580 on the block shot and 4,513 on the comparator shot.

A machine that is only a little too weak is not a little unreliable. In some starts it fails every time: a 15 x 15 x 15 net with 5,617 failed 12 of 12 in two starts and worked every time in others.

A disc or jukebox shot can still miss sometimes. Load it again and retry.
