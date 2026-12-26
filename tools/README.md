# Tools

| Tool | What it does |
|---|---|
| `find_spot.py` | Gives the closest working position and which schematic to paste |
| `make_schematic.py` | Turns a net of any size from `nets/` into a schematic |
| `search/search_net.cpp` | Searches for a strong dust net with random changes |
| `search/search_big_net.cpp` | Faster search for big nets. Also prunes and lists positions |
| `search/measure_classes.cpp` | Measures a net in all 1,024 position classes |
| `search/prune_net.cpp` | Removes blocks and dust that a net does not need |
| `harness/` | Runs the full CCE recipe on the real 1.12.2 block code |

The Python tools need only Python 3.

## Search and measure

```bash
g++ -O3 -march=native -o search_net tools/search/search_net.cpp
g++ -O3 -march=native -o measure_classes tools/search/measure_classes.cpp
```

The arguments are `X0 X1 Y0 Y1 R X Z SEED SECONDS NET`. The first five give the size around the comparator, `X Z` its position, and `NET` a starting net or `-` for a random one. The Y position is the environment variable `Y`, 60 by default. `search_net` also needs `T0`, how freely it accepts worse nets, and writes `w_SEED` in the current folder. `measure_classes` ignores the position, seed and time.

```bash
T0=9 ./search_net -5 7 -7 5 6 2000 2000 1 120 nets/size_13/type5.txt
./measure_classes -5 7 -7 5 6 2000 2000 1 0 nets/size_13/type5.txt
```

For the 9 x 9 x 9 nets, use `-3 5 -5 3 4` as the first five arguments.

The eight 13 x 13 x 13 nets were grown in three steps: 9 blocks wide for 40 s, 11 for 70 s and 13 for 120 s, with `T0` 25, 12 and 9.

`measure_classes` prints the high bits, the low bits and four depths: block shot and comparator shot, each with 16 and 32 hash buckets.

## Big nets

`search_big_net.cpp` takes the same arguments as `search_net`, and is controlled with environment variables: `T0` as above, `LA` rewards total dust power, `UP` limits the charging depth, `BOTH=1` measures both hash sizes, `PRUNE=1` removes unneeded blocks instead of searching (writes `pr_SEED`), and `CLS=1` lists the positions where the net is strong enough for a 1 MB stack.

```bash
g++ -O3 -march=native -o big tools/search/search_big_net.cpp
UP=3000 BOTH=1 LA=.1 T0=2 ./big -8 10 -10 8 9 2000 2000 1 140 nets/size_19/type5.txt
UP=3000 CLS=1 T0=1 ./big -8 10 -10 8 9 2000 2000 1 1 nets/size_19/type5.txt
```

## Remove unneeded blocks

```bash
g++ -O3 -march=native -o prune_net tools/search/prune_net.cpp
./prune_net -5 7 -7 5 6 2000 2000 1 60 nets/size_13/type5.txt 5
```

The arguments are the same as above, followed by the type number. It writes `pTYPE_SEED`.

## Harness

It needs Java 8 and Minecraft 1.12.2 classes with MCP names, which are not included. `CP` is their class path.

```bash
mkdir -p out && javac -cp "$CP" -d out tools/harness/*.java
java -cp "out:$CP" RP nets/size_9/type1.txt 320 2 5000 70 5000
```

The arguments are the net, the stack size in KB, the number of recipes, and the comparator position.
