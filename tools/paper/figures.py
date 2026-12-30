#!/usr/bin/env python3
"""Draw the figures of docs/paper.md into images/paper. Needs matplotlib and Pillow.

nets.csv: every net measured by tools/search/search_half_net.cpp, the weakest position the script gives.
mini5_trace.txt: every dust change of one shot (TRACE=1), mini type 5 at 2000 60 2000.
"""
import csv, gzip, pathlib, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = ROOT / 'images/paper'
sys.path.insert(0, str(ROOT / 'tools'))
import find_spot

INK, SOFT, GRID = '#191919', '#666666', '#e4e4e4'
BLUE, ORANGE, AQUA = '#257de0', '#f47230', '#00b894'
GOOD, BAD = '#008a17', '#c62f30'
CLAY, SLAB, WOOD, DUST, OFF, STONE = '#6f8483', '#c4c4c4', '#c69a5b', '#d01818', '#6b1f1f', '#9a9a9a'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'text.color': INK, 'axes.labelcolor': SOFT,
                     'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': GRID, 'axes.spines.top': False,
                     'axes.spines.right': False, 'axes.grid': True, 'grid.color': GRID, 'axes.axisbelow': True,
                     'svg.hashsalt': 'paper', 'figure.facecolor': 'white'})


def save(fig, name):
    fig.savefig(OUT / f'{name}.svg', bbox_inches='tight', metadata={'Date': None})
    plt.close(fig)


# ---- the machines, drawn from their schematics

def blocks(path):
    """Return ({(x, y, z): id}, (w, h, l)) of a .schematic file."""
    raw = gzip.open(path).read()
    short = lambda key: int.from_bytes(raw[raw.index(key) + len(key):][:2], 'big')
    w, h, l = short(b'Width'), short(b'Height'), short(b'Length')
    start = raw.index(b'\x06Blocks') + 11
    return {(i % w, i // (w*l), i // w % l): b for i, b in enumerate(raw[start:start + w*h*l]) if b}, (w, h, l)


COLORS = {159: (111, 132, 131), 44: (205, 205, 205), 5: (198, 154, 91), 54: (170, 110, 35), 84: (120, 72, 45)}


def draw_machine(path, u):
    """Draw a machine as seen from the north west, above. u is the size of a block in pixels."""
    cells, (w, h, l) = blocks(path)
    cx, cy = u*.866, u*.5
    img = Image.new('RGBA', (int((w + l)*cx) + 8, int((w + l)*cy + h*u) + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # looking south east: north and west are near, z grows to the right and x to the left
    at = lambda x, y, z: (4 + (w - x + z)*cx, 4 + (h - y)*u + (w - x + l - z)*cy)
    shade = lambda c, k: tuple(int(v*k) for v in c) + (255,)
    # painter: far blocks first. Near means low z and low x
    for (x, y, z), b in sorted(cells.items(), key=lambda c: (c[0][1], -c[0][2], -c[0][0])):
        if b == 55:
            d.polygon([at(x + .12, y + .04, z + .12), at(x + .88, y + .04, z + .12), at(x + .88, y + .04, z + .88),
                       at(x + .12, y + .04, z + .88)], fill=(208, 24, 24, 255))
            continue
        if b == 69:
            d.line([at(x + .5, y, z + .5), at(x + .3, y + .6, z + .3)], fill=(70, 50, 30, 255), width=max(2, u // 6))
            continue
        c, y0 = COLORS[b], y + .5 if b == 44 else y
        y1, line = y + 1, shade(c, .5)
        d.polygon([at(x, y1, z), at(x + 1, y1, z), at(x + 1, y1, z + 1), at(x, y1, z + 1)], fill=shade(c, 1.12), outline=line)
        d.polygon([at(x, y1, z), at(x + 1, y1, z), at(x + 1, y0, z), at(x, y0, z)], fill=shade(c, .86), outline=line)
        d.polygon([at(x, y1, z), at(x, y1, z + 1), at(x, y0, z + 1), at(x, y0, z)], fill=shade(c, .66), outline=line)
    return img


def machines():
    show = [('size_pair', 5, '11x11x21', '11 x 11 x 21'), ('size_pair9', 5, '9x9x17', '9 x 9 x 17'), ('size_9', 5, 'java', '9 x 9 x 9'),
            ('size_chest', 5, 'chest', '9 x 9 x 10'), ('size_chest7', 5, 'chest7', '7 x 9 x 10'), ('size_flat', 5, 'flat', '8 x 7 x 10'),
            ('size_mini', 5, 'mini', '7 x 9 x 6')]
    u, gap = 22, 30
    font = lambda n, b='': ImageFont.truetype(str(pathlib.Path(matplotlib.get_data_path()) / f'fonts/ttf/DejaVuSans{b}.ttf'), n)
    pics = [draw_machine(ROOT / f'schematics/{f}/type{t}.schematic', u) for f, t, _, _ in show]
    rows = pics[:3], pics[3:]
    width = max(sum(p.width for p in r) + gap*(len(r) + 1) for r in rows)
    heights = [max(p.height for p in r) + 90 for r in rows]
    img = Image.new('RGB', (width, sum(heights) + 20), 'white')
    d, n, top = ImageDraw.Draw(img), 0, 10
    for r, hh in zip(rows, heights):
        x = (width - sum(p.width for p in r) - gap*(len(r) - 1)) // 2
        for p in r:
            img.paste(p, (x, top + hh - 90 - p.height), p)
            mid = x + p.width // 2
            d.text((mid, top + hh - 72), show[n][2], fill=INK, font=font(28, '-Bold'), anchor='mt')
            d.text((mid, top + hh - 38), show[n][3], fill=SOFT, font=font(22), anchor='mt')
            x, n = x + p.width + gap, n + 1
        top += hh
    img.save(OUT / 'machines.png', optimize=True)


# ---- side views of the part that every machine shares

def cell(ax, z, y, kind, label='', color=INK, size=6.5):
    box = {'clay': CLAY, 'wood': WOOD, 'chest': '#b5772b', 'juke': '#7d4b30', 'shulker': '#9a6fb0'}
    if kind in box:
        ax.add_patch(Rectangle((z, y), 1, 1, fc=box[kind], ec='white', lw=1))
        ax.text(z + .5, y + .5, label, ha='center', va='center', color='white', fontsize=size)
    elif kind in ('on', 'off'):
        ax.add_patch(Rectangle((z + .06, y), .88, .13, fc=DUST if kind == 'on' else OFF, ec='none'))
    elif kind in ('comp', 'comp_off'):
        ax.add_patch(Rectangle((z + .04, y), .92, .16, fc=STONE, ec=SOFT, lw=.6))
        for k in (.25, .7):
            ax.add_patch(Rectangle((z + k, y + .16), .1, .3, fc=DUST if kind == 'comp' else OFF, ec='none'))
    elif kind == 'lever':
        ax.plot([z + .5, z + .72], [y + .05, y + .6], color='#4a3520', lw=2.5, solid_capstyle='round')
        ax.add_patch(Rectangle((z + .3, y), .4, .12, fc=STONE, ec='none'))
    elif kind == 'gone':
        ax.add_patch(Rectangle((z + .05, y + .05), .9, .9, fc='none', ec=BAD, lw=1.2, ls=(0, (3, 2))))
        ax.text(z + .5, y + .5, label, ha='center', va='center', color=BAD, fontsize=size)


def net(ax, state):
    text = {'on': 'dust net\ncharged', 'off': 'dust net\nempty', 'shot': 'dust net\noverflows'}[state]
    color = {'on': '#fbe3e3', 'off': '#f1f1f1', 'shot': '#ffd9c2'}[state]
    ax.add_patch(FancyBboxPatch((3.15, -1.9), 1.75, 4.6, boxstyle='round,pad=0,rounding_size=.2', fc=color, ec=GRID, lw=1))
    ax.text(4.02, .5, text, ha='center', va='center', fontsize=7.5, color=INK, linespacing=1.4)


def blank(ax, x=(-2.2, 5.1), y=(-2.2, 3.0)):
    ax.set_xlim(*x), ax.set_ylim(*y), ax.set_aspect('equal'), ax.axis('off')


def steps():
    """The chest recipe on a mini machine, seen from the side. z goes to the right."""
    fig, axes = plt.subplots(2, 3, figsize=(9.4, 5.6))
    titles = ['1  Loaded, then restart', '2  Break block 1', '3  Break the switch block, restart',
              '4  Break the chest', '5  Place a shulker box', '6  Place the button']
    notes = ['The lever on block 1 charges the net.\nThe switch block keeps the first dust apart.',
             'The lever pops first and the net overflows.\nThe comparator is never told: it floats.',
             'The first dust now reaches the net.\nThe floating comparator charges it again.',
             'The chest updates the comparator, which pops.\nThe net overflows. The chest data stays behind.',
             'It takes the chest data that is still there.\nThe rest of the machine is not needed any more.',
             'Every update of the button asks the shulker box\nfor its data, and the game throws an error.']
    for i, ax in enumerate(axes.flat):
        blank(ax)
        ax.set_title(titles[i], fontsize=9, loc='left', color=INK, fontweight='bold', pad=4)
        ax.text(-2.1, -2.3, notes[i], fontsize=7.3, color=SOFT, va='top', linespacing=1.45)
        for z, y in ((-2, -1), (1, -1), (2, 0), (-1, 0)):
            cell(ax, z, y, 'clay')
        cell(ax, -1, 1, 'lever')
        net(ax, ('on', 'shot', 'on', 'shot', 'off', 'off')[i])
        cell(ax, -2, 0, *(('chest', 'chest') if i < 3 else ('gone', 'chest\ndata') if i == 3 else ('shulker', 'shulker')), size=5.8)
        if i == 0:
            cell(ax, 0, -1, 'wood', 'block 1', size=5.8)
            ax.plot([.55, .8], [-.9, -.68], color='#4a3520', lw=2.5)
        else:
            cell(ax, 0, -1, 'gone', 'block 1' if i == 1 else '', size=5.8)
        if i < 3:
            cell(ax, 0, 0, 'comp')
        else:
            cell(ax, 0, 0, 'gone', '')
        cell(ax, 1, 0, 'on' if i < 3 else 'off')
        cell(ax, 1, 1, *(('wood', 'switch') if i < 2 else ('gone', '')), size=5.8)
        cell(ax, 2, 1, 'on' if i in (0, 2) else 'off')
        if i == 2:
            ax.plot([1.5, 1.98, 1.98, 2.1], [.12, .12, 1.07, 1.07], color=DUST, lw=2)
        if i == 5:
            ax.add_patch(Rectangle((-1.68, 1.3), .36, .22, fc=STONE, ec=SOFT, lw=.6))
            ax.text(-1.5, 1.65, 'button', ha='center', fontsize=6.5, color=INK)
            ax.add_patch(FancyArrowPatch((-1.5, 1.28), (-1.5, .85), arrowstyle='-|>', mutation_scale=9, color=BAD, lw=1.3))
        if i == 0:
            ax.text(-.5, 1.75, 'lever,\nstays ON', ha='center', fontsize=6.3, color=SOFT)
            ax.text(.5, -1.45, 'comparator\non block 1', ha='center', va='center', fontsize=6.3, color=SOFT)
    fig.subplots_adjust(hspace=.34, wspace=.08)
    save(fig, 'chest_steps')


def pair_layout():
    """The two-comparator machine from the side."""
    fig, ax = plt.subplots(figsize=(9, 3.5))
    blank(ax, (-9.2, 6.2), (-3.2, 3.0))
    for s in (1, -1):
        z = lambda a: a if s > 0 else -4 - a
        for a, y in ((-1, 0), (1, -1)):
            cell(ax, z(a), y, 'clay')
        cell(ax, z(0), -1, 'wood', 'block 1'), cell(ax, z(0), 0, 'comp'), cell(ax, z(1), 0, 'on'), cell(ax, z(-1), 1, 'lever')
        left = 2.2 if s > 0 else -8.9
        ax.add_patch(FancyBboxPatch((left, -1.9), 3.7, 4.5, boxstyle='round,pad=0,rounding_size=.2', fc='#fbe3e3', ec=GRID))
        ax.text(left + 1.85, .35, ('south net\n\nfires second:\nthe jukebox shot\n\nneeds the most depth' if s > 0 else
                                   'north net\n\nfires first:\nthe disc shot\n\nneeds few dust updates'), ha='center', va='center', fontsize=8, linespacing=1.35)
    cell(ax, -2, -1, 'clay'), cell(ax, -2, 0, 'juke', 'jukebox')
    ax.text(-1.5, -2.35, 'corridor for the player, 3 wide', ha='center', va='top', fontsize=8, color=SOFT)
    ax.text(.5, -1.15, 'south\ncomparator', ha='center', va='top', fontsize=7, color=SOFT), ax.text(-3.5, -1.15, 'north\ncomparator', ha='center', va='top', fontsize=7, color=SOFT)
    save(fig, 'pair_layout')


def nested():
    """What breaking block 1 does, as nested calls."""
    fig, ax = plt.subplots(figsize=(8.6, 3.5))
    ax.set_xlim(0, 100), ax.set_ylim(0, 37), ax.axis('off')
    rows = [('west', 'nothing here', None), ('east', 'the lever pops, and the net loses its power', 'deep'), ('down', 'never called', 'no'),
            ('up', 'the comparator: never called, so it floats', 'no'), ('north', 'never called', 'no'), ('south', 'never called', 'no')]
    ax.text(0, 35, 'Block 1 is gone. The game updates its six neighbours in this order:', fontsize=9, fontweight='bold')
    y = 30
    for i, (side, text, kind) in enumerate(rows):
        ax.text(0, y, f'{i + 1}  {side}', fontsize=9, va='center', color=SOFT if kind == 'no' else INK)
        ax.text(11, y, text, fontsize=9, va='center', color=SOFT if kind == 'no' else INK, fontweight='bold' if side == 'up' else None)
        if kind == 'deep':
            for k in range(9):
                a, b = 11 + k*7.2, 88
                yy = y - 2.4 - k*1.15
                ax.add_patch(Rectangle((a, yy - .85), b - a, .85, fc=BLUE, alpha=.35 + .07*k, ec='none'))
            ax.text(89, y - 7.4, 'stack full:\nStackOverflowError', fontsize=8, color=BAD, va='center', fontweight='bold')
            ax.text(12, y - 11.4, 'each bar is one dust update, called inside the one above it', fontsize=7.6, color=SOFT, va='center')
            y -= 14
        else:
            y -= 3.3
    save(fig, 'nested_updates')


# ---- charts

def trace():
    """Depth and remaining strength during one shot."""
    power, depth, left = {}, [], []
    for line in open(HERE / 'mini5_trace.txt'):
        a = line.split()
        if a[0] == 'D':
            power[a[1]] = int(a[5])
        elif a[0] == 'T':
            power[a[2]] = int(a[3])
            depth.append(int(a[1])), left.append(sum(power.values()))
    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    ax.plot(depth, color=BLUE, lw=2), ax.plot(left, color=ORANGE, lw=2)
    n = len(depth)
    ax.text(n*.86, depth[int(n*.86)] + 60, 'nested updates', ha='right', color=INK), ax.text(n*.13, left[int(n*.13)] + 50, 'signal strength left in the net', color=INK)
    ax.set_xlabel('dust changes since the lever popped'), ax.set_ylabel('nested updates, or signal strength')
    ax.set_xlim(0, n*1.02), ax.set_ylim(0, 1400), ax.tick_params(length=0)
    save(fig, 'one_shot')
    return n, max(depth)


def strength():
    """Depth against total strength, both shots of all nets."""
    rows = list(csv.DictReader(open(HERE / 'nets.csv')))
    fig, ax = plt.subplots(figsize=(6.2, 4.4))
    ax.plot([0, 3200], [0, 3200], color=SOFT, lw=1, ls=(0, (4, 3)))
    ax.text(2620, 2770, 'depth = strength', rotation=39, color=SOFT, fontsize=8, ha='center', va='center')
    mini = [r['machine'] == 'mini' for r in rows]
    for want, color, label in (False, AQUA, 'the other machines'), (True, BLUE, 'mini'):
        pts = [(int(r[f'strength_{k}']), int(r[f'depth_{k}'])) for r, m in zip(rows, mini) if m == want for k in ('block', 'last')]
        ax.scatter(*zip(*pts), s=34, color=color, ec='white', lw=1, label=label)
    ax.set_xlim(1000, 3100), ax.set_ylim(1000, 3100), ax.tick_params(length=0)
    ax.set_xlabel('sum of the signal strength of all dust'), ax.set_ylabel('nested updates')
    ax.legend(frameon=False, loc='lower right')
    save(fig, 'depth_and_strength')
    return [int(r[f'depth_{k}'])/int(r[f'strength_{k}']) for r in rows for k in ('block', 'last')]


# depth of the chest shot, dust updates to a depth of 1,000, starts that worked, starts. From docs/research-log.md 28 to 30
SERVER = [(1126, 6006, 0, 6), (1188, 5508, 5, 6), (1138, 4877, 15, 20), (1172, 3820, 20, 20), (1344, 4471, 20, 20), (1137, 3919, 26, 26),
          (1131, 3970, 26, 26), (1223, 5097, 11, 11), (1171, 4497, 11, 12), (1155, 4357, 3, 4), (1245, 4767, 21, 22), (1217, 3949, 20, 20),
          (1187, 3743, 20, 20), (1332, 4536, 28, 28), (1089, 4039, 1, 3), (1071, 3617, 3, 3), (1205, 3486, 3, 3), (1100, 3713, 3, 3),
          (1038, 3591, 4, 4), (1037, 3559, 1, 4), (1105, 3851, 3, 4), (1019, 4287, 1, 3)]


def reserve():
    fig, ax = plt.subplots(figsize=(7, 4.4))
    for ok, color, mark, label in (True, GOOD, 'o', 'worked in every start'), (False, BAD, 'X', 'missed at least once'):
        pts = [(u, d) for d, u, a, b in SERVER if (a == b) == ok]
        ax.scatter(*zip(*pts), s=70, color=color, marker=mark, ec='white', lw=1, label=label)
    for d, u, a, b in SERVER:
        if a < b:
            ax.annotate(f'{a} of {b}', (u, d), textcoords='offset points', xytext=(8, -11 if d == 1037 else -3), fontsize=7.5, color=SOFT)
    ax.set_xlabel('dust updates until the shot reaches a depth of 1,000   (fewer is better)'), ax.set_ylabel('depth of the chest shot   (more is better)')
    ax.set_xlim(3300, 6500), ax.set_ylim(1000, 1380), ax.tick_params(length=0), ax.legend(frameon=False, loc='upper right')
    save(fig, 'depth_and_updates')


def positions():
    """Part of the world seen from above: the strips, and where mini works."""
    fig, ax = plt.subplots(figsize=(7.4, 5.4))
    y, x1, z1 = 60, 260, 200
    a = find_spot.number(0, y, 0)
    grid = [[(find_spot.number(x, y, z) >> 16) & 7 for x in range(x1)] for z in range(z1)]
    ax.imshow([[(.93, .95, .98) if v % 2 else (1, 1, 1) for v in row] for row in grid], extent=(0, x1, z1, 0), interpolation='nearest')
    pts = [(x + .5, z + .5) for x in range(x1) for z in range(z1) if find_spot.works(x, y, z, 'mini') is not None]
    ax.scatter(*zip(*pts), s=5, color=BLUE, lw=0)
    seen = {}
    for z in range(z1):
        seen.setdefault(grid[z][x1 // 2], []).append(z)
    for t, zs in seen.items():
        ax.text(x1 + 4, sum(zs)/len(zs), f'type {t}', va='center', fontsize=8.5)
    ax.set_xlabel('X, blocks'), ax.set_ylabel('Z, blocks'), ax.grid(False), ax.tick_params(length=0)
    save(fig, 'positions')
    return len(pts)


def small():
    """The two suppressors that need no stack: the button and the copier."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.1))
    blank(a, (-2.6, 4.2), (-.6, 3.1)), blank(b, (-1.2, 5.2), (-.9, 2.9))
    a.set_title('The button', fontsize=9.5, fontweight='bold', loc='left'), b.set_title('The copier', fontsize=9.5, fontweight='bold', loc='left')
    cell(a, 0, 0, 'shulker', 'shulker', size=6.5), cell(a, -1, 1, 'wood', 'plank')
    a.add_patch(Rectangle((0, 1.35), .2, .3, fc=STONE, ec=SOFT, lw=.6))
    a.add_patch(FancyArrowPatch((.5, 1.55), (.5, 2.35), arrowstyle='-|>', mutation_scale=10, color=SOFT))
    a.add_patch(FancyArrowPatch((.6, 1.45), (.6, .9), arrowstyle='-|>', mutation_scale=10, color=BAD))
    a.text(.75, 2.2, '1  above: must be empty', fontsize=7.8, va='center'), a.text(1.15, .5, '2  below: a shulker box with chest data, error', fontsize=7.8, va='center', color=BAD)
    a.text(1.15, 1.35, 'button', fontsize=7.8, va='center', color=SOFT), a.text(-2.5, 2.75, '3 to 6  the four sides: never asked', fontsize=7.8, color=SOFT)
    cell(b, 0, 0, 'shulker', 'CCE\nshulker'), cell(b, 1, -1 + .15, 'none'), cell(b, 1, 0, 'comp_off'), cell(b, 2, 0, 'juke', 'jukebox')
    b.add_patch(Rectangle((-.5, -.5), 4, .5, fc=CLAY, ec='white'))
    b.add_patch(FancyArrowPatch((2.3, 1.05), (1.5, .6), connectionstyle='arc3,rad=.4', arrowstyle='-|>', mutation_scale=10, color=SOFT))
    b.add_patch(FancyArrowPatch((1.3, .6), (.6, 1.05), connectionstyle='arc3,rad=.4', arrowstyle='-|>', mutation_scale=10, color=BAD))
    b.text(2.1, 1.5, 'the jukebox updates\nthe comparator', fontsize=7.8, va='center'), b.text(-1.1, 1.65, 'the comparator reads the\nCCE shulker: error', fontsize=7.8, va='center', color=BAD)
    save(fig, 'button_and_copier')


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    machines(), steps(), pair_layout(), nested(), reserve(), small()
    print('one shot: changes, depth', trace())
    r = strength()
    print('depth / strength: %.2f to %.2f over %d shots, middle %.2f' % (min(r), max(r), len(r), sorted(r)[len(r)//2]))
    print('spots for mini on the map:', positions())
