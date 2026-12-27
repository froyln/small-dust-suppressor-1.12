"""Make the video.

usage: make_video.py WORK_DIR part SCENE...   render scenes to WORK_DIR/part_SCENE.mp4
       make_video.py WORK_DIR frame SCENE SECONDS OUT.png
       make_video.py WORK_DIR turn K N        render share K of N of the turning machines
       make_video.py WORK_DIR join OUT.mp4

WORK_DIR has voice.wav and times.json from voice.py, and the game recordings. MC_JAR is the 1.12.2 client jar.
"""
import itertools, json, os, subprocess, sys
sys.dont_write_bytecode = True
from PIL import Image, ImageDraw, ImageFilter
import scenes as S
from scenes import W, H, font
import numpy as np

work, mode, *args = sys.argv[1:]; FPS = 30
# recording, and pairs of (seconds in the scene, seconds in the recording). Speed changes between the pairs.
GAME = json.load(open(S.HERE + '/game.json'))
D = json.load(open(work + '/times.json')) if os.path.exists(work + '/times.json') else {'lines': [], 'length': 0}
groups = [(k, list(g)) for k, g in itertools.groupby(D['lines'], lambda l: l[0])]
names = [k for k, _ in groups]; starts = [0] + [round(g[0][1]*FPS - .3*FPS) for _, g in groups[1:]] + [int(D['length']*FPS)]


def caption(im, now, lines):
    for _, a, b, s in lines:
        if a - .1 <= now < b + .3:
            f = font(38, 'text'); d = ImageDraw.Draw(im, 'RGBA'); rows, row = [], ''
            for w in s.split():
                if d.textlength(row + ' ' + w, font=f) > 1500: rows.append(row); row = w
                else: row = (row + ' ' + w).strip()
            rows.append(row); w = max(d.textlength(r, font=f) for r in rows); h = 52*len(rows); y = 1055 - h
            d.rounded_rectangle([W/2 - w/2 - 26, y - 14, W/2 + w/2 + 26, y + h + 8], 14, fill=(8, 6, 12, 215))
            for k, r in enumerate(rows): d.text((W/2, y + 24 + 52*k), r, font=f, fill=S.INK, anchor='mm')
            return


class Clip:
    def __init__(s, file, pairs): s.f, s.p, s.n, s.im, s.pr = file, pairs, -1, None, None
    def at(s, t):
        p = s.p; x = np.interp(t, [a for a, _ in p], [b for _, b in p]); want = int((x - p[0][1])*FPS)
        if not s.pr: s.pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(p[0][1]), '-i', f'{work}/{s.f}.mkv', '-vf', f'fps={FPS},eq=gamma=1.25:saturation=1.1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        while s.n < want:
            b = s.pr.stdout.read(W*H*3)
            if len(b) < W*H*3: break
            s.im = b; s.n += 1
        return Image.frombytes('RGB', (W, H), s.im)


def frames(name, only=None):
    k = names.index(name); lines = groups[k][1]; t0 = starts[k]/FPS; L = [l[1] - t0 for l in lines]; n = starts[k+1] - starts[k]; g = GAME.get(name); clip = g and Clip(g['file'], g['pairs'])
    for i in range(n):
        t = i/FPS
        if only is not None and i < int(only*FPS): continue
        if clip:
            im = clip.at(t)
            if 'blur' in g: im.paste(im.crop(g['blur']).filter(ImageFilter.GaussianBlur(14)), g['blur'][:2])  # F3 shows the PC's hardware
            for a, b, x, y, s in g.get('labels', []):
                e = S.ease(t, a, .25)*(1 - S.ease(t, b, .25))
                if e > .02:
                    d = ImageDraw.Draw(im, 'RGBA'); q = d.textbbox((x, y), s, font=font(46), anchor='mm'); d.rounded_rectangle([q[0] - 24, q[1] - 14, q[2] + 24, q[3] + 14], 12, fill=(20, 16, 28, int(225*e)), outline=S.GOLD + (int(255*e),), width=3); d.text((x, y), s, font=font(46), fill=S.INK + (int(255*e),), anchor='mm')
        else: im = getattr(S, name)(t, L, work + '/turn')
        fade = min(1, (i + 1)/6, (n - i)/6)
        if fade < 1 and only is None: im = Image.blend(S.base(), im, fade)
        caption(im, t0 + t, lines); yield im
        if only is not None: return


if mode == 'turn':
    os.makedirs(work + '/turn', exist_ok=True)
    for i in range(int(args[0]), S.TURN, int(args[1])):
        for size in ('size_pair', 'size_pair9'): S.turntable(size, i).save(f'{work}/turn/{size}_{i:03d}.png')
elif mode == 'frame': next(frames(args[0], float(args[1]))).save(args[2])
elif mode == 'part':
    for name in args or names:
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '2', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', f'{work}/part_{name}.mp4'], stdin=subprocess.PIPE)
        for im in frames(name): p.stdin.write(im.tobytes())
        p.stdin.close(); assert p.wait() == 0; print(name, flush=True)
elif mode == 'join':
    open(work + '/list.txt', 'w').writelines(f"file 'part_{n}.mp4'\n" for n in names)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', work + '/list.txt', '-i', work + '/voice.wav', '-c:v', 'copy', '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', args[0]], check=True)
