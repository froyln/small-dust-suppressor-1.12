#!/usr/bin/env python3
"""Turn a net file from the search tool into a schematic.

usage: make_schematic.py NET TEMPLATE.schematic OUT.schematic

The template supplies the size, jukebox, lever and switch block, which are the
same in every 13x13x13 version. Only blocks and top slabs and dust change.
"""
import gzip, struct, sys

IDS = {'0': (0, 0), '1': (159, 9), '2': (55, 0), '3': (44, 8)}  # air, cyan terracotta, dust, top stone slab
KEEP = {84, 1, 69}  # jukebox, switch block, lever


def convert(net, template):
    d = bytearray(gzip.open(template).read())

    def at(k):
        i = d.index(b'\x07\x00' + bytes([len(k)]) + k) + 3 + len(k)
        return i + 4, struct.unpack('>i', d[i:i+4])[0]
    (b, n), (m, _) = at(b'Blocks'), at(b'Data')
    cells = open(net).read().split()[5]
    assert len(cells) == n, 'net and template sizes differ'
    for i, c in enumerate(cells):
        if d[b+i] in KEEP:
            assert c == '0', 'net overlaps a fixed part'
        else:
            d[b+i], d[m+i] = IDS[c]
    return bytes(d)


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    data = convert(sys.argv[1], sys.argv[2])
    with open(sys.argv[3], 'wb') as f:
        f.write(gzip.compress(data, mtime=0))
