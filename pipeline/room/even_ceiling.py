# ============================================================
# EVEN CEILING (his idea, 2026-12-14): the ceiling is one clean brown, the whiter peeled patches brought DOWN to it.
# What : the ceiling in his room is dusty brown in most places, with whiter peeled patches. Whitening it made the
#        brown part behind his head flicker, so instead every ceiling pixel is brought to ONE clean brown (measured
#        once for the whole video), keeping the plank lines and the light. The brown behind his head already is
#        that colour, so it is barely touched: nothing near him can flicker.
# Why  : the whole room repaint looked fake (4 tests). This changes only the ceiling's colour patches, gently.
# Use  : python3 even_ceiling.py in.mp4 out.mp4      (video only; sound is muxed later)
# Never: never touch him, the wall or the curtain (only warm, low-colour, bright pixels count as ceiling);
#        never a per-frame target colour (one brown for the whole video, or it would flicker).
# ============================================================
import sys, subprocess, numpy as np, cv2

SRC, OUT = sys.argv[1], sys.argv[2]
W, H = 1080, 1920

def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def frames(extra=[]):
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', SRC] + extra + ['-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                         stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)

# --- 1. The one clean brown: the median colour of the brown ceiling over the whole video (1 frame a second) ---
px = []
for f in frames(['-vf', 'fps=1']):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); Hh, S, V = hsv[..., 0] * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
    m = (Hh > 20) & (Hh < 34) & (S > 0.22) & (S < 0.36) & (V > 0.5) & (V < 0.75)
    px.append(f[m][::7])
B = np.median(np.concatenate(px), 0).astype(np.float32) / 255
print('the brown (BGR 0-255):', (B * 255).round())

# --- 2. Every frame: bring the ceiling's local colour to that brown, keep its fine detail ---
K9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
K41 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))
enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30',
                        '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
n = 0
for f in frames():
    x = f.astype(np.float32) / 255
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32)
    Hh, S, V = hsv[..., 0] * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
    # ceiling pixels: warm hue, less colourful than the yellow wall (hue about 42), not dark (not him, not the curtain)
    c = (smooth(Hh, 10, 16) * (1 - smooth(Hh, 35, 39)) * (1 - smooth(S, 0.38, 0.46)) * smooth(V, 0.40, 0.52)).astype(np.float32)
    c = cv2.morphologyEx(c, cv2.MORPH_CLOSE, K9)                            # the plank grooves count as ceiling
    # only BIG stretches of ceiling: the shine on his forehead or nose is warm and bright too, but small, so an
    # opening with a wide brush removes it (his face is never changed); the weight fades out towards him
    big = cv2.morphologyEx((c > 0.5).astype(np.uint8), cv2.MORPH_OPEN, K41)
    big = cv2.erode(big, K9)
    c = c * cv2.GaussianBlur(big.astype(np.float32), (0, 0), 6)
    cb = cv2.GaussianBlur(c, (0, 0), 25) + 1e-4
    L = np.stack([cv2.GaussianBlur(x[..., k] * c, (0, 0), 25) / cb for k in range(3)], -1)   # the ceiling's local colour
    gain = np.clip(B / np.maximum(L, 1e-3), 0.6, 1.4)                       # what brings it to the one brown
    w = cv2.GaussianBlur(c, (0, 0), 2)[..., None]
    out = x * (1 - w) + x * gain * w
    enc.stdin.write((np.clip(out, 0, 1) * 255).astype(np.uint8).tobytes())
    n += 1
    if n % 300 == 0: print(n, flush=True)
enc.stdin.close(); enc.wait(); print('wrote', OUT, n, 'frames')
