"""The animated scenes. Every scene is a function of the seconds since its start and the start time of each spoken line."""
import functools, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = HERE + '/../..'; sys.path[:0] = [HERE, HERE + '/..']
from blocks import render, SHULKER
from make_pair_schematic import pair
import find_spot

W, H = 1920, 1080
BG, PANEL, INK, SUB, RED, GOLD, TEAL, VIOLET = (20, 16, 28), (34, 28, 46), (240, 236, 226), (164, 156, 176), (255, 74, 56), (255, 200, 87), (108, 196, 188), (186, 130, 206)
CLAY, PLANK, DUST, JUKE, COMP, LEVER = (159, 9), (5, 0), 55, (84, 0), 150, 69
path = functools.lru_cache(None)(lambda f: subprocess.run(['fc-match', '-f', '%{file}', f], capture_output=True, text=True).stdout)
font = functools.lru_cache(None)(lambda size, kind='bold': ImageFont.truetype(path({'bold': 'Noto Sans:bold', 'text': 'Noto Sans', 'mono': 'JetBrains Mono:bold'}[kind]), size))
ease = lambda t, a, d=.6: (lambda u: u*u*(3 - 2*u))(min(1, max(0, (t - a)/d)))
mix = lambda a, b, u: tuple(round(p + (q - p)*u) for p, q in zip(a, b))
base = lambda: Image.new('RGB', (W, H), BG)


def text(im, xy, s, size=40, fill=INK, anchor='mm', kind='bold', a=1.):
    if a > .01: ImageDraw.Draw(im).text(xy, s, font=font(size, kind), fill=fill if a >= 1 else mix(BG, fill, a), anchor=anchor)


def put(im, layer, xy, a=1., center=True):
    x, y = xy
    if center: x, y = x - layer.width/2, y - layer.height/2
    if a < 1: layer = layer.copy(); layer.putalpha(layer.getchannel('A').point(lambda v: int(v*a)))
    im.paste(layer, (round(x), round(y)), layer)
    return round(x), round(y)


def tag(im, at, to, s, color=INK, a=1., size=34):
    """A label at `at` with a line to the point `to`."""
    if a <= .01: return
    d = ImageDraw.Draw(im); c = mix(BG, color, a); d.line([at, to], fill=c, width=4); d.ellipse([to[0]-7, to[1]-7, to[0]+7, to[1]+7], fill=c)
    b = d.textbbox(at, s, font=font(size), anchor='mm'); d.rounded_rectangle([b[0]-18, b[1]-12, b[2]+18, b[3]+12], 10, fill=mix(BG, PANEL, a), outline=c, width=3)
    d.text(at, s, font=font(size), fill=mix(PANEL, INK, a), anchor='mm')


shot = functools.lru_cache(None)(lambda blocks, s, yaw, pitch, box: render(dict(blocks), s, yaw, pitch, box_=box))
def small(B, s, yaw=-52, pitch=32, box=None): return shot(tuple(sorted(B.items())), s, yaw, pitch, tuple(box) if box else None)


net = functools.lru_cache(None)(lambda size: pair(*(f'{ROOT}/nets/{size}/type5_{s}.txt' for s in ('south', 'north'))))


# ---- the machine turning ----
TURN = 270
def turntable(size, i): return render(net(size), 32, -100 + 65*i/TURN, 28)[0]


def build(t, L, cache):
    im = base(); u = ease(t, L[1] - .5, .7)
    if u < 1:
        i = min(TURN - 1, int(t*30))
        for size, x, name, dust in (('size_pair', 540, '11 × 11 × 21', '581 to 664 dust'), ('size_pair9', 1410, '9 × 9 × 17', '366 to 394 dust')):
            put(im, Image.open(f'{cache}/{size}_{i:03d}.png'), (x, 400), 1 - u)
            text(im, (x, 815), name, 54, a=1 - u); text(im, (x, 875), dust, 34, SUB, kind='text', a=1 - u)
    if u > 0:
        B = {p: v for p, v in net('size_pair').items() if p[1] <= 1 and not (p[1] == 1 and v[0] != 69)}
        B |= {(0, 0, z): (COMP, 10 if z == 0 else 8) for z in (0, -4)} | {(0, -1, z): PLANK for z in (0, -4)}
        l, pt = small(B, 46, -62, 50); x, y = put(im, l, (960, 440), u); P = lambda *p: tuple(a + b for a, b in zip(pt(p), (x, y)))
        a = ease(t, L[1] + .6); tag(im, (420, 330), P(1.5, 0, 6.5), 'South net', RED, a); tag(im, (1560, 250), P(1.5, 0, -8.5), 'North net', RED, a); tag(im, (1500, 700), P(5, 0, -1.5), 'Corridor', TEAL, a)
        a = ease(t, L[2] + .4); tag(im, (560, 160), P(.5, .2, .5), 'Comparator', GOLD, a); tag(im, (1240, 110), P(.5, .2, -3.5), 'Comparator', GOLD, a); tag(im, (900, 70), P(.5, 1, -1.5), 'Jukebox', VIOLET, ease(t, L[2] + 1.6))
    return im


# ---- nested updates ----
SIDES = ('west', 'east', 'down', 'up', 'north', 'south')
OFF = dict(west=(-1, 0, 0), east=(1, 0, 0), down=(0, -1, 0), up=(0, 1, 0), north=(0, 0, -1), south=(0, 0, 1))


def stack_bar(im, x, y, w, h, u, frames, full=False, label='Java stack'):
    d = ImageDraw.Draw(im); d.rounded_rectangle([x - 10, y - 10, x + w + 10, y + h + 10], 12, outline=RED if full else SUB, width=5); f = h/frames
    for k in range(int(u*frames)):
        c = mix(TEAL, RED, k/frames); y1 = y + h - k*f; d.rectangle([x, y1 - f + max(1, f*.12), x + w, y1], fill=c)
    text(im, (x + w/2, y - 46), label, 36, INK)


def stack(t, L, cache):
    im = base(); d = ImageDraw.Draw(im); v = ease(t, L[1] - .3, .5); w = ease(t, L[4] - .1, .3)
    if v < 1:  # one block and its six neighbours
        B = {(0, 0, 0): PLANK} | {tuple(2*c for c in o): CLAY for o in OFF.values()}; l, pt = small(B, 128, -52, 28); x, y = put(im, l, (960, 450), 1 - v)
        for k, (n, o) in enumerate(OFF.items()):
            on = ease(t, L[0] + 1.6 + k*.45, .2); p = pt(tuple(2*c + .5 for c in o)); p = (p[0] + x, p[1] + y); out = (p[0] + (p[0] - 960)*.55 + (0 if abs(p[0] - 960) > 60 else 210), p[1] + (p[1] - 440)*.12)
            tag(im, out, p, f'{k+1}  {n}', GOLD, on*(1 - v))
    if v > 0 and w < 1:
        full = t > L[3] + 1.4; n = 1 + max(0, (t - L[1] - .6)/.95); show = min(7, int(n)); fast = max(0, t - L[2] - 2); fill = min(1, show/60 + fast*.13) if not full else 1
        for k in range(show):
            a = v*ease(t, L[1] - .3 + k*.95, .3); q = [130 + 60*k, 60 + 58*k, 1330 - 26*k, 830 - 52*k]
            d.rounded_rectangle(q, 12, fill=mix(BG, mix(PANEL, (62, 48, 78), k/8), a), outline=mix(BG, mix(TEAL, RED, k/8), a), width=4)
            text(im, (q[0] + 20, q[1] + 30), f'update {k+1}', 26, INK, 'lm', a=a)
            s = 'waiting: down, up, north, south'; dead = full and (t - L[3] - 1.4) > .12*(6 - k)
            text(im, (q[2] - 20, q[3] - 24), s, 24, RED if dead else SUB, 'rm', 'text', a)
            if dead: b = d.textbbox((q[2] - 20, q[3] - 24), s, font=font(24, 'text'), anchor='rm'); d.line([b[0], q[3] - 22, b[2], q[3] - 22], fill=RED, width=2)
        stack_bar(im, 1490, 130, 260, 640, fill, 60, full)
        if full: text(im, (1620, 830), 'StackOverflowError', 32, RED, kind='mono')
        if full and t - L[3] - 1.4 < .18: im = Image.blend(im, Image.new('RGB', (W, H), RED), .35)
    if w > 0:
        text(im, (960, 390), 'Update suppression', 110, INK, a=w); text(im, (960, 510), 'the waiting updates never happen', 46, SUB, kind='text', a=w)
    return im


# ---- dust ----
def order_at(p):
    """The seven positions a dust updates, in Java's HashSet order (16 buckets)."""
    o = [('itself', (0, 0, 0)), ('down', (0, -1, 0)), ('up', (0, 1, 0)), ('north', (0, 0, -1)), ('south', (0, 0, 1)), ('west', (-1, 0, 0)), ('east', (1, 0, 0))]
    h = lambda e: (lambda v: (v ^ v >> 16) & 15)((lambda q: (q[0] + 31*q[1] + 961*q[2]) & 0xffffffff)([a + b for a, b in zip(p, e[1])]))
    return [e[0] for e in sorted(o, key=h)], [e[1] for e in sorted(o, key=h)]


@functools.lru_cache(None)
def line_steps(n=8, at=(2000, 60, 2000)):
    """A straight line of dust that loses its source: every change, with how deep it is nested."""
    p = list(range(15, 15 - n, -1)); out = [(0, tuple(p))]
    def nc(i, dep):
        m = max(p[j] for j in (i - 1, i + 1) if 0 <= j < n); own = p[i]; new = m - 1 if m > own else max(0, own - 1)
        if m == own: new = max(0, own - 1)
        if new == own: return
        p[i] = new; out.append((dep, tuple(p)))
        for f in order_at((at[0] + i, *at[1:]))[1]:
            for s in OFF.values():
                q = [a + b for a, b in zip(f, s)]
                if q[1] == q[2] == 0 and 0 <= i + q[0] < n: nc(i + q[0], dep + 1)
    nc(0, 1); return out


LAST = [None, None]
def recolor(raw, tint):
    k = (id(raw), tint.tobytes())
    if LAST[0] != k:  # most frames change nothing
        img, al, ids, _ = raw; pal = np.vstack([tint, [[0, 0, 0]]]).astype('f4'); c = img.astype('f4')*pal[ids.astype(int)]; h, w = (n//2 for n in al.shape)
        q = np.dstack([c, al.astype('f4')])[:2*h, :2*w]; o = (q[::2, ::2] + q[1::2, ::2] + q[::2, 1::2] + q[1::2, 1::2])/4; o[..., :3] /= np.maximum(o[..., 3:], 1e-6)
        LAST[:] = k, Image.fromarray((o*255).clip(0, 255).astype('uint8'), 'RGBA')
    return LAST[1]


red = lambda p: (.35 + .65*p/15, .16*p/15, .1*p/15) if p else (.26, .09, .1)


@functools.lru_cache(None)
def line_raw(): B = {}; [B.update({(x, 0, 0): CLAY, (x, 1, 0): (DUST, 15)}) for x in range(8)]; return list(B), render(B, 150, -30, 38, raw=True)


@functools.lru_cache(None)
def net_raw():
    D, T = [], []
    for l in open(f'{HERE}/south_trace.txt'):
        k, *v = l.split(); v = list(map(int, v))
        if k == 'D': D.append(v)
        if k == 'T': T.append(v)
    B = {p: v for p, v in net('size_pair').items() if p[2] >= 0 and v[0] != 69}
    dust = {p: v for p, v in B.items() if v[0] == DUST}; cell = {(x, y, z + 4): i for i, x, y, z, _ in D}
    assert set(cell) == set(dust), (len(cell), len(dust))
    back, _ = render(B, 54, -48, 38, only=lambda p: B[p][0] != DUST); back = Image.composite(back, Image.new('RGBA', back.size, BG + (0,)), back.getchannel('A'))
    keys = list(B); raw = render(B, 54, -48, 38, only=lambda p: B[p][0] == DUST, raw=True); start = {i: s for i, _, _, _, s in D}
    return keys, [cell.get(k) for k in keys], raw, back, start, T


def dust(t, L, cache):
    im = base(); v = ease(t, L[3] - .3, .5)
    if v < 1:
        S = line_steps(); keys, raw = line_raw(); k = 0 if t < L[1] + .5 else min(len(S) - 1, 1 + int((t - L[1] - .5)*4.5)); dep, p = S[k]; deep = max(s[0] for s in S[:k+1])
        tint = np.array([(.8, .8, .8) if q[1] == 0 else red(p[q[0]]) for q in keys]); l = recolor(raw, tint); x, y = put(im, l, (960, 500), 1 - v); pt = raw[3]
        for i in range(8):
            q = pt((i + .5, 1, .5)); ch = k and S[k-1][1][i] != p[i]; text(im, (q[0] + x, q[1] + y - 70), str(p[i]), 60 if ch else 46, GOLD if ch else INK, a=1 - v)
        q = pt((0, 1, .5)); text(im, (q[0] + x - 100, q[1] + y - 20), 'power on' if k == 0 else 'power off', 36, GOLD if k == 0 else SUB, 'rm', a=1 - v)
        text(im, (960, 110), f'updates inside each other: {deep}', 46, INK, a=ease(t, L[2] - .2)*(1 - v))
    if v > 0:
        keys, cell, raw, back, start, T = net_raw(); a, b = L[3] + 2.6, L[3] + 8.2; u = min(1, max(0, (t - a)/(b - a))); n = int(u*len(T)); before = int(min(1, max(0, (t - .1 - a)/(b - a)))*len(T))
        p = dict(start); [p.__setitem__(i, w) for _, i, w in T[:n]]; hot = {i for _, i, _ in T[before:n]}; deep = max([0] + [q[0] for q in T[:n]])
        tint = np.array([(1, .8, .3) if c in hot else red(p[c]) if c is not None else (0, 0, 0) for c in cell]); f = recolor(raw, tint)
        x, y = put(im, back, (690, 450), .2*v); put(im, f, (x, y), v, center=False)
        stack_bar(im, 1500, 130, 200, 620, deep/2723, 90, label='Nested updates'); text(im, (1600, 820), f'{deep:,}', 76, GOLD, a=v)
        yy = 750 - 620*1000/2723; m = ease(t, L[3] + 3.6, .5)
        if m > .02: ImageDraw.Draw(im).line([1470, yy, 1730, yy], fill=mix(BG, INK, m), width=5)
        text(im, (1455, yy - 22), 'enough just', 28, INK, 'rm', a=m); text(im, (1455, yy + 14), 'after a restart', 28, INK, 'rm', a=m)
        if t > a: text(im, (90, 90), 'the power is cut', 38, SUB, 'lm', 'text', v)
    return im


# ---- block 1 ----
def spot(block1=True, lever=True, switch=True, comp=True, on=True):
    B = {(0, -1, 1): CLAY, (0, 0, 1): (DUST, 15 if comp else 0), (1, -2, 1): CLAY, (0, 0, -1): CLAY, (0, 1, -1): (LEVER, 13)}
    for k, p in enumerate([(1, -1, 1), (2, -1, 1), (2, -1, 2), (2, -1, 3), (1, -1, 3), (0, -1, 3)]): B[p] = (DUST, 15 - k if on else 0); B[p[0], p[1] - 1, p[2]] = CLAY
    if block1: B[0, -1, 0] = PLANK
    if lever: B[1, -1, 0] = (LEVER, 9)
    if switch: B[1, 0, 1] = PLANK
    if comp: B[0, 0, 0] = (COMP, 10)
    return B


BOX = [(x, y, z) for x in (0, 2) for y in (-2, 1) for z in (-1, 3)]
def order(t, L, cache):
    im = base(); hit = L[1] + 1.1; boom = L[2] + 2.6; sw = L[4] + 1.3
    l, pt = small(spot(t < hit, t < L[2] + 1.2, t < sw, True, t < boom or t > sw + .3), 142, -112, 30, BOX); x, y = put(im, l, (640, 470)); P = lambda *p: tuple(a + b for a, b in zip(pt(p), (x, y)))
    a = ease(t, L[0] + 1.2); tag(im, (980, 790), P(.98, -.5, .1), 'Block 1', TEAL, a*(1 - ease(t, hit, .2))); tag(im, (520, 810), P(1.15, -.7, .55), 'Lever', GOLD, ease(t, L[0] + 2.2)*(1 - ease(t, L[2] + 1.2, .2)))
    tag(im, (560, 90), P(.5, .3, .5), 'Comparator, floating' if t > L[3] + 1 else 'Comparator', GOLD, ease(t, L[0] + 2.8)); tag(im, (160, 170), P(1.6, 1, 1.5), 'Switch block', TEAL, ease(t, L[4] + .2)*(1 - ease(t, sw, .2)))
    a = ease(t, L[1] + 1.4)*(1 - ease(t, L[4] - .3)); text(im, (1480, 110), 'Update order', 44, a=a)
    for k, n in enumerate(SIDES):
        c, s = SUB, ''
        if k == 0 and t > L[2]: c, s = INK, 'nothing important'
        if k == 1 and t > L[2]: c, s = GOLD, 'the lever'
        if k == 1 and t > boom: c, s = RED, 'overflow'
        if k == 3 and t > L[3]: s = 'the comparator'
        dead = k > 1 and t > boom + .15*k; c = RED if dead else c; b = a*ease(t, L[1] + 3.0 + .5*k, .25); yy = 200 + 95*k; d = ImageDraw.Draw(im)
        if b > .01:
            d.rounded_rectangle([1180, yy - 38, 1800, yy + 38], 12, fill=mix(BG, PANEL, b), outline=mix(BG, c, b), width=4); text(im, (1210, yy), f'{k+1}  {n}', 38, mix(PANEL, c if k > 1 or t < L[2] else INK, b), 'lm'); text(im, (1775, yy), s or ('never called' if dead else ''), 30, mix(PANEL, c, b), 'rm', 'text')
            if dead: d.line([1200, yy, 1420, yy], fill=mix(BG, RED, b), width=4)
    if boom < t < boom + .18: im = Image.blend(im, Image.new('RGB', (W, H), RED), .35)
    text(im, (1480, 400), 'Loaded', 90, GOLD, a=ease(t, L[5])); text(im, (1480, 490), 'the next comparator update fires it', 34, SUB, kind='text', a=ease(t, L[5] + .8))
    return im


# ---- restart ----
def restart(t, L, cache):
    im = base(); text(im, (960, 60), 'Same stack, same size: 1 MB', 40, SUB, kind='text', a=ease(t, L[0] + 1))
    for x, at, n, name, num, cap in ((430, L[1] + .5, 12, 'Just after a restart', 'about 1,000', L[3] + .6), (1180, L[2] + 1.2, 88, 'After about 5,000 calls', 'can be 7,000+', L[3] + 4.6)):
        if t > L[0] + 1: stack_bar(im, x, 190, 310, 480, min(1, max(0, (t - at)/4.5)), n, label=name)
        text(im, (x + 155, 735), num, 60, GOLD, a=ease(t, cap)); text(im, (x + 155, 795), 'updates to fill it', 32, SUB, kind='text', a=ease(t, cap))
    text(im, (370, 420), 'slow code,', 34, INK, 'rm', a=ease(t, L[1] + 1)); text(im, (370, 465), 'big updates', 34, INK, 'rm', a=ease(t, L[1] + 1))
    text(im, (1550, 420), 'fast code,', 34, INK, 'lm', a=ease(t, L[2] + 2)); text(im, (1550, 465), 'small updates', 34, INK, 'lm', a=ease(t, L[2] + 2))
    if t > L[4]: ImageDraw.Draw(im).rounded_rectangle([395, 105, 775, 840], 20, outline=mix(BG, GOLD, ease(t, L[4])), width=6)
    return im


# ---- why the shulker is broken ----
def why(t, L, cache):
    im = base(); d = ImageDraw.Draw(im); disc = ease(t, L[5] - .3, .5); a = 1 - disc; cube = lambda v: small({(0, 0, 0): v}, 150)[0]
    if a > 0:
        for y, n in ((250, 'Block'), (610, 'Data')): text(im, (240, y), n, 50, INK, 'lm', a=a)
        gone, box = t > L[1] + 1.0, t > L[2] + .5
        if not gone or box: put(im, cube((SHULKER, 0) if box else JUKE), (640, 250), a)
        else: d.rounded_rectangle([540, 150, 740, 350], 14, outline=SUB, width=4); text(im, (640, 250), 'air', 44, SUB)
        c = GOLD if gone else SUB; d.rounded_rectangle([470, 510, 810, 710], 16, fill=mix(BG, PANEL, a), outline=mix(BG, c, a), width=5); text(im, (640, 575), 'Jukebox data', 42, a=a); text(im, (640, 640), 'left behind' if gone else 'disc inside', 32, c, kind='text', a=a)
        d.line([640, 385, 640, 500], fill=mix(BG, GOLD if box else SUB, a), width=6)
        b = ease(t, L[1] + 1.0, .3)*(1 - ease(t, L[2] - .2, .3))*a
        if b > .01:
            for k, (s, c) in enumerate((('1  remove the block', TEAL), ('2  update the comparator', RED), ('3  remove the data', SUB))):
                e = b*ease(t, L[1] + 1 + k*1.1, .3); y = 230 + 130*k; text(im, (1000, y), s, 46, c, 'lm', a=e)
                if k == 1: text(im, (1072, y + 48), 'the stack overflows here', 32, RED, 'lm', 'text', a=e)
                if k == 2: text(im, (1072, y + 48), 'never happens', 32, SUB, 'lm', 'text', a=e); d.line([1000, y, 1420, y], fill=mix(BG, RED, e), width=5)
        text(im, (1000, 250), 'a shulker box', 46, VIOLET, 'lm', a=ease(t, L[2] + .5)*(1 - ease(t, L[3] - .3, .3))*a); text(im, (1000, 610), 'with jukebox data inside', 46, GOLD, 'lm', a=ease(t, L[2] + 1.6)*(1 - ease(t, L[3] - .3, .3))*a)
        b = ease(t, L[3], .4)*a
        if b > 0:
            l = small({(0, 0, 0): CLAY, (0, 1, 0): (COMP, 9)}, 130)[0]; put(im, l, (1500, 430), b); text(im, (1500, 610), 'Comparator', 38, a=b)
            text(im, (1070, 330), 'your inventory?', 38, TEAL, a=b); d.line([1330, 380, 860, 380], fill=mix(BG, TEAL, b), width=6); d.polygon([(860, 380), (888, 364), (888, 396)], fill=mix(BG, TEAL, b))
            e = ease(t, L[3] + 2)*a; d.line([860, 560, 1330, 560], fill=mix(BG, GOLD, e), width=6); d.polygon([(1330, 560), (1302, 544), (1302, 576)], fill=mix(BG, GOLD, e)); text(im, (1070, 610), 'I am a jukebox', 38, GOLD, a=e)
        text(im, (960, 810), 'ClassCastException', 72, RED, kind='mono', a=ease(t, L[4] + .4, .2)*a)
    if disc > 0:
        for x, title, row, c, end, fig in ((520, 'Disc, suppressed', 'the data says: jukebox', GOLD, 'breaking it fires the second net', 'CCE shulker'), (1400, 'Disc, not suppressed', 'the data says: nothing', SUB, 'breaking it fires nothing', 'normal shulker')):
            e = disc*ease(t, L[5] + (0 if x < 900 else 3.4))
            if e < .02: continue
            d.rounded_rectangle([x - 390, 120, x + 390, 820], 20, fill=mix(BG, PANEL, e), outline=mix(BG, c, e), width=4)
            put(im, cube(JUKE), (x, 340), e); text(im, (x, 180), title, 46, mix(PANEL, INK, e)); text(im, (x, 540), row, 38, mix(PANEL, c, e), kind='text'); text(im, (x, 620), end, 38, mix(PANEL, INK, e), kind='text'); text(im, (x, 740), fig, 56, mix(PANEL, c, e))
    return im


# ---- coordinates ----
@functools.lru_cache(None)
def script_out():
    r = subprocess.run([sys.executable, ROOT + '/tools/find_spot.py', '5000', '70', '5000', 'pair9'], capture_output=True, text=True, check=True).stdout; return r.strip().splitlines()


def coords(t, L, cache):
    im = base(); d = ImageDraw.Draw(im); a = 1 - ease(t, L[2] - .3, .4)
    if a > 0:
        p, q = (2000, 60, 2000), (2008, 60, 2010); A, B = order_at(p)[0], order_at(q)[0]; e = ease(t, L[1])*a
        text(im, (960, 60), 'The same dust, two positions', 46, a=a)
        for x, w, O in ((600, p, A), (1320, q, B)):
            text(im, (x, 150), ' '.join(map(str, w)), 44, GOLD, kind='mono', a=a)
            for k, n in enumerate(O):
                b = a*ease(t, L[1] + .3 + .25*k, .25); y = 235 + 90*k
                if b < .02: continue
                d.rounded_rectangle([x - 170, y - 34, x + 170, y + 34], 12, fill=mix(BG, PANEL, b), outline=mix(BG, SUB, b), width=3); text(im, (x, y), f'{k+1}  {n}', 36, mix(PANEL, INK, b))
        for k, n in enumerate(A):
            b = a*ease(t, L[1] + 2.4, .4); j = B.index(n); d.line([780, 235 + 90*k, 1140, 235 + 90*j], fill=mix(BG, TEAL if j == k else RED, b), width=4)
    else:
        u = 1 - ease(t, L[3] - .2, .4)
        cmd = '$ python3 tools/find_spot.py 5000 70 5000 pair9'; n = int(max(0, t - L[2])*30)
        if u > 0:
            d.rounded_rectangle([260, 60, 1660, 830], 20, fill=mix(BG, (12, 10, 16), u), outline=mix(BG, SUB, u), width=3); text(im, (310, 115), cmd[:n], 34, GOLD, 'lm', 'mono', u)
            if n > len(cmd):
                for k, s in enumerate(script_out()): text(im, (310, 172 + 50*k), s, 32, INK if k < 2 else SUB, 'lm', 'mono', u*ease(t, L[2] + len(cmd)/30 + .05*k, .1))
        v = 1 - u; text(im, (960, 330), '15 blocks at most', 110, GOLD, a=v); text(im, (960, 460), 'usually 4 or 5, over 5,000 random positions', 46, SUB, kind='text', a=v)
    return im


def end(t, L, cache):
    im = base(); text(im, (960, 230), '104 of 104', 150, GOLD, a=ease(t, L[0] + 2.5)); text(im, (960, 360), 'new versions, on a private server copy, with real restarts', 42, INK, kind='text', a=ease(t, L[0] + 3)); 
    text(im, (960, 440), 'A miss can still happen. Then load the side that fell, and restart.', 36, SUB, kind='text', a=ease(t, L[0] + 4)); a = ease(t, L[1]); text(im, (960, 630), 'froyln/dust-suppressor', 60, TEAL, kind='mono', a=a); text(im, (960, 710), 'schematics, script and research', 38, SUB, kind='text', a=a)
    return im
