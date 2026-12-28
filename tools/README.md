# Tools

| Tool | What it does |
|---|---|
| `find_spot.py` | Gives the closest working position and which schematic to paste |
| `make_schematic.py` | Turns a net of any size from `nets/` into a schematic |
| `make_pair_schematic.py` | Joins a south and a north net into the two-comparator machine |
| `make_cascade_schematic.py` | Makes the large machine that works at any position |
| `search/search_net.cpp` | Searches for a strong dust net with random changes |
| `search/search_big_net.cpp` | Faster search for big nets. Also prunes and lists positions |
| `search/search_half_net.cpp` | Searches the two halves of the two-comparator machine |
| `search/measure_classes.cpp` | Measures a net in all 1,024 position classes |
| `search/prune_net.cpp` | Removes blocks and dust that a net does not need |
| `server_test.py` | Repeats the two-comparator recipe on a copy of a real server, with real restarts |
| `cascade_test.py` | Repeats the recipe of the large machine on a copy of a real server, without restarts |
| `video/` | Makes [the video](../video/how-it-works.mp4) |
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

## Nets for the two-comparator machine

`search_half_net.cpp` is the same program for a net whose comparator sits on its edge. `S=1` makes the south net and `S=-1` the north one, and `Z` is the position of that comparator. `WB` and `WC` weigh the block and the comparator shot. `PT` rewards reaching a depth of `TD` in the comparator shot with few calls to the dust code, which keeps Java's code slow for the second shot. `BOTHT=1` counts the calls of the block shot too. `TWIN=1` also measures the net 8 strips further, so one net works in both. `SHOW=1` prints those calls for a net instead of searching. `TRACE=1` prints every dust change of the block shot, in order, instead of searching. `CB` is the depth above which more gives no reward.

```bash
g++ -O3 -march=native -o half tools/search/search_half_net.cpp
UP=4000 BOTH=1 CB=3500 T0=5 WB=.25 S=1 ./half -4 6 -6 4 4 2000 2000 1 85 nets/size_pair/type5_south.txt
UP=4000 BOTH=1 PT=300 TD=1000 CB=1650 T0=8 WB=.05 S=-1 ./half -4 6 -6 4 4 2000 1996 1 85 nets/size_pair/type5_north.txt
# the 9 x 9 x 17 version
UP=4000 BOTH=1 PT=30 TD=1000 CB=1900 T0=12 WB=.1 S=1 ./half -3 5 -5 3 3 2000 2000 1 95 nets/size_pair9/type5_south.txt
UP=4000 BOTH=1 PT=300 TD=1000 CB=1500 T0=15 WB=.05 S=-1 ./half -3 5 -5 3 3 2000 1996 1 95 nets/size_pair9/type5_north.txt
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

`D2` runs the two-comparator recipe. Each stage is its own Java start, as in the game: load, float both comparators, then disc and jukebox. `CP3` shows that one CCE shulker makes the next one.

```bash
java -cp "out:$CP" D2 0 state 1024 nets/size_pair/type5_south.txt nets/size_pair/type5_north.txt
java -cp "out:$CP" D2 1 state 1024
java -cp "out:$CP" D2 2 state 1024
java -cp "out:$CP" CP3
```

`SC` runs the recipe of the large machine from its schematic file, at any lowest corner. The last number repeats it in the same Java session.

```bash
java -cp "out:$CP" SC schematics/large/any_position.schematic 5000 100 5000 12
```

## Large machine

```bash
python3 tools/make_cascade_schematic.py 100 24 schematics/large/any_position.schematic
```

The numbers are the stages and the stages per lane. `cascade_test.py` needs a work folder that `server_test.py` made. It opens every trapdoor and breaks every block with the same packets as a hand, and only uses commands to put back what popped.

## Video

The animations use the real nets, and `south_trace.txt` is the real order of the dust changes. It comes from the search program:

```bash
UP=4000 BOTH=1 S=1 TRACE=1 ./half -4 6 -6 4 4 2000 2000 1 1 nets/size_pair/type5_south.txt > tools/video/south_trace.txt
```

`voice.py` needs `kokoro_onnx` and its two model files. `make_video.py` needs Pillow, numpy, ffmpeg and the 1.12.2 client jar for the textures. The game recordings are not included, `game.json` says which part of each one is used.

```bash
export MC_JAR=path/to/minecraft-1.12.2-client.jar
python3 tools/video/voice.py WORK KOKORO_DIR
python3 tools/video/make_video.py WORK turn 0 1
python3 tools/video/make_video.py WORK part
python3 tools/video/make_video.py WORK join video/how-it-works.mp4
```
