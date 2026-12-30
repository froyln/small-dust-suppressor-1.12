# Tools

| Tool | What it does |
|---|---|
| `find_spot.py` | Gives the closest working position and which schematic to paste |
| `make_schematic.py` | Turns a net of any size from `nets/` into a schematic |
| `make_pair_schematic.py` | Joins a south and a north net into the two-comparator machine |
| `search/search_net.cpp` | Searches for a strong dust net with random changes |
| `search/search_big_net.cpp` | Faster search for big nets. Also prunes and lists positions |
| `search/search_half_net.cpp` | Searches the two halves of the two-comparator machine |
| `search/measure_classes.cpp` | Measures a net in all 1,024 position classes |
| `search/prune_net.cpp` | Removes blocks and dust that a net does not need |
| `search/sample_rail_builds.cpp` | Makes random stacked rail builds and counts how often a detector rail makes a normal rail turn |
| `search/search_rail_loop.cpp` | Changes a rail build step by step, and checks each one exactly for a loop that never stops |
| `search/check_every_rail_build.cpp` | Goes through every connected rail build of a given size and looks for a loop |
| `search/count_missing_updates.cpp` | Finds rail loops with the 1.13 rule and counts how many of their updates 1.12 does not send |
| `server_test.py` | Repeats the two-comparator recipe on a copy of a real server, with real restarts |
| `server_test_9.py` | Runs the whole 9 x 9 x 9 recipe on a copy of a real server that starts with the two Java settings |
| `server_test_chest.py` | The recipe with a chest and a button, on the 9 x 9 x 9 machine |
| `server_test_half.py` | Every step of the chest machine guide, without Java settings. `SIZE=chest7`, `SIZE=flat` or `SIZE=mini` for the smaller versions |
| `harness/LO.java` | Measures how deep the dust goes in the server tick while loading again, for both orders |
| `paper/figures.py`, `paper/make_pdf.py` | Draw the figures of [the paper](../docs/paper.md) and make its PDF |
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

`search_half_net.cpp` is the same program for a net whose comparator sits on its edge. `S=1` makes the south net and `S=-1` the north one, and `Z` is the position of that comparator. `WB` and `WC` weigh the block and the comparator shot. `PT` rewards reaching a depth of `TD` in the comparator shot with few calls to the dust code, which keeps Java's code slow for the second shot. `BOTHT=1` counts the calls of the block shot too. `TWIN=1` also measures the net 8 strips further, so one net works in both. Do not use it together with `CLS=1`, which lists the positions one by one. `SHOW=1` prints those calls for a net instead of searching. `TRACE=1` prints every dust change of the block shot, in order, instead of searching. `CB` is the depth above which more gives no reward.

```bash
g++ -O3 -march=native -o half tools/search/search_half_net.cpp
UP=4000 BOTH=1 CB=3500 T0=5 WB=.25 S=1 ./half -4 6 -6 4 4 2000 2000 1 85 nets/size_pair/type5_south.txt
UP=4000 BOTH=1 PT=300 TD=1000 CB=1650 T0=8 WB=.05 S=-1 ./half -4 6 -6 4 4 2000 1996 1 85 nets/size_pair/type5_north.txt
# the 9 x 9 x 17 version
UP=4000 BOTH=1 PT=30 TD=1000 CB=1900 T0=12 WB=.1 S=1 ./half -3 5 -5 3 3 2000 2000 1 95 nets/size_pair9/type5_south.txt
UP=4000 BOTH=1 PT=300 TD=1000 CB=1500 T0=15 WB=.05 S=-1 ./half -3 5 -5 3 3 2000 1996 1 95 nets/size_pair9/type5_north.txt
# a net that also fills the space around the chest: FRONT is how far it goes past the comparator, LEN the length of the machine, UPS puts the switch block on top of the first dust
UPS=1 FRONT=2 LEN=6 FF=1 BOTH=1 TWIN=1 PT=200 BOTHT=1 TD=1000 CB=1500 T0=9 WB=1 WC=1 UP=4000 S=1 ./half -2 4 -5 3 3 2000 2000 1 80 nets/size_mini/type5.txt
```

## Remove unneeded blocks

```bash
g++ -O3 -march=native -o prune_net tools/search/prune_net.cpp
./prune_net -5 7 -7 5 6 2000 2000 1 60 nets/size_13/type5.txt 5
```

The arguments are the same as above, followed by the type number. It writes `pTYPE_SEED`.

## Rail loops

These programs use a fast copy of the rail turning code. It covers only rails and redstone blocks. The first argument is the rule: `0` for 1.12, `1` for 1.12 with the update that 1.13 added.

```bash
g++ -O3 -march=native -w -o rails tools/search/search_rail_loop.cpp
# RULE SEED SECONDS MAX_RAILS STEPS START
./rails 1 1 0 14 1 nets/rails/loop_11_1.13.txt
./rails 1 9 45 14 4000 nets/rails/handover_11_1.12.txt
./rails 0 7 45 14 4000 nets/rails/handover_11_1.12.txt
g++ -O3 -march=native -w -o sample tools/search/sample_rail_builds.cpp
# RULE SEED SECONDS SIZE_X SIZE_Z LEVELS MIX
./sample 0 1 45 3 3 2 45
g++ -O3 -march=native -w -o missing tools/search/count_missing_updates.cpp
# RULE (always 1) SEED SECONDS MAX_RAILS STEPS START
./missing 1 1 20 14 6000 nets/rails/near_loop_10_needs_2.txt
g++ -O3 -march=native -w -o every tools/search/check_every_rail_build.cpp
# RULE RAILS PART PARTS STARTS, or RULE 0 0 1 STARTS FILE any for the positions of one file
./every 0 7 0 1 20
./every 1 0 0 1 20 nets/rails/cycle_9_1.13.txt any
```

The first command must print `REAL LOOP`, the second must find cycles, and the third finds none. A cycle means that the updates never run out in at least one order. A real loop also works in the order the game uses.

For 9 rails, run parts 0 to 7 of 8 at the same time. This takes about 15 minutes.

A build file starts with the number of rails and the rail to update. Each line is `x y z kind shape powered`, where kind is 0 for a normal rail, 1 for a detector rail and 2 for an activator rail, and shape is the 1.12 metadata.

## Harness

It needs Java 8 and Minecraft 1.12.2 classes with MCP names, which are not included. `CP` is their class path.

```bash
mkdir -p out && javac -cp "$CP" -d out tools/harness/*.java
java -cp "out:$CP" RP nets/size_9/type1.txt 320 2 5000 70 5000
```

The arguments are the net, the stack size in KB, the number of recipes, and the comparator position.

`D2` runs the two-comparator recipe. Each stage is its own Java start, as in the game: load, float both comparators, then disc and jukebox. `CP3` shows that one CCE shulker makes the next one. `DP` runs the recipe with a chest or dropper and a button, with the same arguments as `RP` and the name of the container.

```bash
java -cp "out:$CP" D2 0 state 1024 nets/size_pair/type5_south.txt nets/size_pair/type5_north.txt
java -cp "out:$CP" D2 1 state 1024
java -cp "out:$CP" D2 2 state 1024
java -cp "out:$CP" CP3
```

## Paper

`nets.csv` has the strength, depth and updates of all 60 nets, measured with `search_half_net.cpp` at the weakest position the script gives. `mini5_trace.txt` is the output of `TRACE=1` for one shot. `figures.py` needs matplotlib and Pillow, `make_pdf.py` needs the Python package `markdown` and Chrome or Chromium.

```bash
python3 tools/paper/figures.py
python3 tools/paper/make_pdf.py
```

## Video

The video is about the two-comparator machine.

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
