#!/usr/bin/env python3
"""Check that the mod finds the same spots as tools/find_spot.py. usage: check_spots.py [COUNT]   (needs javac)"""
import pathlib, random, subprocess, sys, tempfile
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'tools'))
import find_spot

n = int(sys.argv[1]) if len(sys.argv) > 1 else 500
far = lambda: random.randint(-10**random.randint(1, 7), 10**random.randint(1, 7))
spots = [(2000, 60, 2000), (5000, 70, 5000)] + [(far(), random.randint(0, 256), far()) for _ in range(n)]
with tempfile.TemporaryDirectory() as out:
    subprocess.run(['javac', '-d', out, here / 'common/dev/froyln/smallsuppressor/SpotFinder.java'], check=True)
    java = subprocess.run(['java', '-cp', out, 'dev.froyln.smallsuppressor.SpotFinder'], check=True, text=True,
                          input='\n'.join('%d %d %d' % s for s in spots), stdout=subprocess.PIPE).stdout.split('\n')
SIZES = 'pair', 'pair9', 'chest', 'chest7', 'flat', 'mini', 9  # the order in SpotFinder
wanted = [find_spot.find(*s, size) for s in spots for size in SIZES]
for i, hit in enumerate(wanted):
    text = 'none' if hit is None else ' '.join(map(str, (hit[0], *hit[1], *find_spot.corner(SIZES[i % len(SIZES)], hit[0]))))
    assert java[i] == text, (spots[i // len(SIZES)], java[i], text)
print(len(spots), 'positions, seven sizes: the same as the script.', wanted.count(None), 'without a spot')
