# FACE CUT: his video cut to the edit list in ONE pass (frame-exact, lip sync kept), flipped so writing reads
# the right way, with two small clean-ups he asked for (2026-12-02): the white table top made whiter and
# smoother (spots gone), and the iPad stand's purple cover smoothed (dust gone). Only pixels of the table's
# white and the cover's purple are touched (found by colour, inside the bottom of the frame), so his hands,
# body and face are never changed.
# Use: python3 scripts/face_cut.py [start_s end_s]   -> work/face_cut.mp4 (or work/face_test.mp4 for a range)
import sys, json, subprocess, numpy as np, cv2
W, H, FPS = 1080, 1920, 30
E = json.load(open('work/edl.json'))
T0, T1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (0.0, E['length'])
OUT = 'work/face_test.mp4' if len(sys.argv) > 2 else 'work/face_cut.mp4'
# out frame n -> source time
src = []
for n in range(int(round(T0 * FPS)), int(round(T1 * FPS))):
    t = n / FPS
    for it in E['items']:
        if it['t0'] <= t < it['t1']:
            src.append(it['s'] + (t - it['t0']) * it['speed']); break
    else: src.append(E['items'][-1]['e'] - 0.05)
yy = np.mgrid[0:H, 0:W][0]
BOTTOM = (yy > 1560).astype(np.uint8)                     # the table lives in the bottom of the frame
LOWER = (yy > 1330).astype(np.uint8)                      # the iPad case and its stand
def flatten(f, mask, sigma):
    # replace the blotches with the surface's own smooth colour: a blur that only averages pixels of the
    # same surface (normalised convolution), so nothing from his hands or shirt bleeds in
    m = mask.astype(np.float32)
    num = cv2.GaussianBlur(f.astype(np.float32) * m[..., None], (0, 0), sigma)
    den = cv2.GaussianBlur(m, (0, 0), sigma)[..., None] + 1e-4
    return num / den
def clean(f):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    table = ((hsv[..., 1] < 45) & (hsv[..., 2] > 150)).astype(np.uint8) * BOTTOM
    cover = ((hsv[..., 0] > 135) & (hsv[..., 0] < 178) & (hsv[..., 1] > 40) & (hsv[..., 2] > 35)).astype(np.uint8) * LOWER   # purple only (his red shirt is not in this hue range)
    stand = ((hsv[..., 0] > 115) & (hsv[..., 0] < 178) & (hsv[..., 1] >= 12) & (hsv[..., 1] <= 40) & (hsv[..., 2] > 70) & (hsv[..., 2] < 215)).astype(np.uint8) * BOTTOM   # the grey-lilac folded stand
    cover = cover | cv2.morphologyEx(stand, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    table = cv2.morphologyEx(table, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); cover = cv2.morphologyEx(cover, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    out = f.astype(np.float32)
    # table: its own smooth colour, a little whiter and more neutral, plus 25 percent of the real texture back (so it is not plastic)
    t_s = flatten(f, table, 18); t_s = np.clip(t_s * 1.05 + 6, 0, 255); g = t_s.mean(axis=2, keepdims=True); t_s = g + (t_s - g) * 0.6
    t_s = t_s + 0.25 * (out - flatten(f, table, 4))
    m = cv2.GaussianBlur(cv2.erode(table, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 3)[..., None]
    out = out * (1 - m) + t_s * m
    # case and stand: blotches removed, the folds and edges kept (fine detail added back)
    c_s = flatten(f, cover, 22) + 0.45 * (out - flatten(f, cover, 3))
    m2 = cv2.GaussianBlur(cv2.erode(cover, np.ones((7, 7), np.uint8)).astype(np.float32), (0, 0), 3)[..., None]
    out = out * (1 - m2) + c_s * m2
    return np.clip(out, 0, 255).astype(np.uint8)
# --- spotlight (his note on v1): the light on him, the room dimmer, following his shape ---
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
SEG = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=mpt.BaseOptions(model_asset_path='/home/user/Videos/models/selfie_segmenter.tflite'), output_confidence_masks=True))
_prev = [None]
yyf, xxf = np.mgrid[0:H, 0:W].astype(np.float32)
POOL = np.exp(-(((xxf - W * 0.5) / (W * 0.75)) ** 2 + ((yyf - H * 0.42) / (H * 0.55)) ** 2))[..., None]   # a soft pool of light around him
def spotlight(f):
    small = cv2.cvtColor(cv2.resize(f, (256, 455)), cv2.COLOR_BGR2RGB)
    m = SEG.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(small))).confidence_masks[0].numpy_view()
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)
    m = cv2.GaussianBlur(cv2.erode(np.clip((m - 0.45) / 0.3, 0, 1), np.ones((9, 9), np.uint8)), (0, 0), 5)                     # a very soft edge: light, not a cut-out
    _prev[0] = m if _prev[0] is None else 0.6 * _prev[0] + 0.4 * m                    # smooth over time, no flicker
    k = np.maximum(_prev[0], (yyf > 1500).astype(np.float32) * 0.6)[..., None]         # the desk in front of him stays fairly lit
    dim = 0.42 + 0.20 * POOL                                                           # the room: about 25 to 40 percent darker
    out = f.astype(np.float32) * (k + (1 - k) * dim)
    return np.clip(out, 0, 255).astype(np.uint8)
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{max(min(src)-1,0):.3f}', '-i', 'raw/solving_business_problems.mov', '-vf', f'fps={FPS},scale={W}:{H}',
                        '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
base = max(min(src) - 1, 0)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
cur_i, cur = -1, None
for st in src:
    want = int(round((st - base) * FPS))
    while cur_i < want:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        cur = np.frombuffer(b, np.uint8).reshape(H, W, 3); cur_i += 1
    enc.stdin.write(cv2.flip(spotlight(clean(cur)), 1).tobytes())
enc.stdin.close(); enc.wait(); print('frames', len(src), '->', OUT)
