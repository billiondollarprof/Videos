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
    enc.stdin.write(cv2.flip(clean(cur), 1).tobytes())
enc.stdin.close(); enc.wait(); print('frames', len(src), '->', OUT)
