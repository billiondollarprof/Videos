# FACE CUT (Thanksgiving, 2026-12-08): his video cut to the edit list in ONE pass (frame-exact, lip sync kept),
# with the soft background of CLAUDE.md Look 6: a light blur and a tiny bit brighter, no coloured light.
# Only pixels the selfie model marks as background change. His face, body, vest and mic are never changed. No flip.
# Use: python3 scripts/face_cut.py [start_s end_s]   -> work/face_cut.mp4 (or work/face_test.mp4 for a range)
import sys, json, subprocess, numpy as np, cv2
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
W, H, FPS = 1080, 1920, 30
E = json.load(open('work/edl.json'))
T0, T1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (0.0, E['length'])
OUT = 'work/face_test.mp4' if len(sys.argv) > 2 else 'work/face_cut.mp4'
# --- 1. out frame n -> source time (the same items as the voice; a 'gap' holds the last frame of the hook) ---
src = []; last = 0.0
for n in range(int(round(T0 * FPS)), int(round(T1 * FPS))):
    t = n / FPS
    for it in E['items']:
        if it['t0'] <= t < it['t1']:
            last = it['s'] + (t - it['t0']) * it['speed'] if it['type'] != 'gap' else last; break
    src.append(last)
# --- 2. the soft background (09c's look, at full size) ---
SEG = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=mpt.BaseOptions(model_asset_path='/home/user/Videos/models/selfie_segmenter.tflite'), output_confidence_masks=True))
BLUR_SIGMA, BRIGHTEN, LIFT, SMOOTH = 3.0, 1.06, 5, 0.55
prev = [None]
def soft_bg(f):
    small = cv2.cvtColor(cv2.resize(f, (384, 683)), cv2.COLOR_BGR2RGB)
    m = SEG.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(small))).confidence_masks[0].numpy_view()
    m = cv2.resize(np.clip(m, 0, 1).astype(np.float32), (W, H))
    prev[0] = m if prev[0] is None else SMOOTH * prev[0] + (1 - SMOOTH) * m
    k = cv2.GaussianBlur(prev[0], (0, 0), 4)[..., None]
    x = f.astype(np.float32); bg = np.clip(cv2.GaussianBlur(x, (0, 0), BLUR_SIGMA) * BRIGHTEN + LIFT, 0, 255)
    return np.clip(k * x + (1 - k) * bg, 0, 255).astype(np.uint8)
# --- 3. decode once, pick frames, encode ---
base = max(min(src) - 1, 0)
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{base:.3f}', '-i', 'raw/thanks.mp4', '-vf', f'fps={FPS},scale={W}:{H}',
                        '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
# the hook comes from later in the video: frames are picked by seeking when the source jumps back
cache = {}
def frame_at(st):
    global dec, cur_i, cur, base
    want = int(round((st - base) * FPS))
    if want < cur_i:                                   # jumped back (after the hook): reopen the decoder
        dec.stdout.close(); dec.kill(); base = max(st - 0.5, 0)
        dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{base:.3f}', '-i', 'raw/thanks.mp4', '-vf', f'fps={FPS},scale={W}:{H}',
                                '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
        cur_i = -1; want = int(round((st - base) * FPS))
    while cur_i < want:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        cur = np.frombuffer(b, np.uint8).reshape(H, W, 3); cur_i += 1
    return cur
cur_i, cur = -1, None
base = src[0] - 0.5 if src[0] > 0.5 else 0
dec.kill(); dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{base:.3f}', '-i', 'raw/thanks.mp4', '-vf', f'fps={FPS},scale={W}:{H}',
                        '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
for st in src:
    enc.stdin.write(soft_bg(frame_at(st)).tobytes())
enc.stdin.close(); enc.wait(); print('frames', len(src), '->', OUT)
