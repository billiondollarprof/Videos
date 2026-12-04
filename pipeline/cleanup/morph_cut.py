# ============================================================
# MORPH CUT: hide a jump cut in a talking clip by making the frames around it flow from one picture to the other.
# What : takes the last good frame before the jump and the first good frame after it, estimates how every pixel moves between them (DIS optical flow,
#        OpenCV's open-source method), and replaces the few frames in between with in-between pictures (each pixel moved part of the way, the two
#        pictures cross-faded). The length of the video does not change.
# Why  : Anthony's note (2026-12-04): a cut he made before "Thank you, Jesus" shows; make it flow as if there was no cut.
# Use  : python3 morph_cut.py in.mp4 out.mp4 <frame of A> <frame of B>    (A and B on each side of the jump; the frames between them are replaced)
# Never: never touch frames outside A..B. Never change the sound or the length.
# ============================================================
import subprocess, sys
import cv2, numpy as np
SRC, OUT, A, B = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
W, H, FPS = 1080, 1920, 30
dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
def frames():
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: return
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
buf = {}
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def inbetween(a, b, n):
    # n pictures between a and b
    sa = cv2.cvtColor(cv2.resize(a, (W // 2, H // 2)), cv2.COLOR_BGR2GRAY); sb = cv2.cvtColor(cv2.resize(b, (W // 2, H // 2)), cv2.COLOR_BGR2GRAY)
    fab = cv2.resize(dis.calc(sa, sb, None), (W, H)) * 2.0          # where each pixel of a goes in b
    fba = cv2.resize(dis.calc(sb, sa, None), (W, H)) * 2.0          # where each pixel of b goes in a
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
    out = []
    for k in range(1, n + 1):
        t = k / (n + 1)
        # a picture at time t: pixel p comes from a at p - t*F and from b at p + (1-t)*F (F approximated by the flow at p)
        ma = cv2.remap(a, gx - t * fab[..., 0], gy - t * fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        mb = cv2.remap(b, gx - (1 - t) * fba[..., 0], gy - (1 - t) * fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        w = 0.5 - 0.5 * np.cos(np.pi * t)                           # a slow start and end of the cross-fade
        out.append((ma.astype(np.float32) * (1 - w) + mb.astype(np.float32) * w).astype(np.uint8))
    return out
mid = None
for i, f in enumerate(frames()):
    if i == A: buf["a"] = f
    if A < i < B:
        buf[i] = f; continue                                         # held back: replaced below
    if i == B:
        mid = inbetween(buf["a"], f, B - A - 1)
        for g in mid: enc.stdin.write(g.tobytes())
    enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait(); print("done", A, B, "replaced", B - A - 1, "frames")
