"""voice.py OUT_DIR KOKORO_DIR : speak every line, write OUT_DIR/voice.wav and OUT_DIR/times.json. Needs kokoro_onnx."""
import json, os, sys, zlib
from multiprocessing import Pool
import numpy as np, soundfile as sf
from lines import LINES
out, models = sys.argv[1:]
take = lambda text: f'{out}/take_{zlib.crc32(text.encode()):08x}.wav'  # takes are kept, so an edit speaks only the new lines


def speak(texts):
    import onnxruntime as rt
    from kokoro_onnx import Kokoro
    o = rt.SessionOptions(); o.intra_op_num_threads = 3
    tts = Kokoro.from_session(rt.InferenceSession(models + '/kokoro-v1.0.onnx', o), models + '/voices-v1.0.bin')
    for text in texts: sf.write(take(text), np.ravel(tts.create(text, 'am_michael', 1.12, 'en-us')[0]), 24000)


todo = [l[1] for l in LINES if not os.path.exists(take(l[1]))]
if todo:
    with Pool(3) as p: p.map(speak, [todo[i::3] for i in range(3) if todo[i::3]], 1)
GAP, SCENE = .32, .8  # silence after a line, and after the last line of a scene
MIN = {'g_load': 7, 'g_south': 6.5, 'g_switch': 5, 'g_north': 6.5, 'g_nswitch': 5, 'g_disc': 6, 'g_juke': 6, 'g_box': 4.5}  # footage needs this long
parts, times, t, scene0 = [np.zeros(int(.6*24000), 'f4')], [], .6, .6
for i, (scene, text, cap) in enumerate(LINES):
    a, sr = sf.read(take(text), dtype='f4'); last = i + 1 == len(LINES) or LINES[i+1][0] != scene
    times.append((scene, t, t + len(a)/sr, cap or text))
    end = t + len(a)/sr + (SCENE if last else GAP)
    if last: end = max(end, scene0 + MIN.get(scene, 0))
    n = round((end - t)*sr); parts += [a, np.zeros(n - len(a), 'f4')]; t = t + n/sr
    if last: scene0 = t
w = np.concatenate(parts + [np.zeros(int(1.5*sr), 'f4')]); sf.write(out + '/voice.wav', w/abs(w).max()*.9, sr)
json.dump({'length': len(w)/sr, 'lines': times}, open(out + '/times.json', 'w'), indent=0)
print(round(len(w)/sr, 1), 's')
