# ============================================================
# GROOVE CLEAN-UP: whiter teeth, a cleaner ceiling and wall, the wall fitting tidied, frame by frame. Nothing is added to the picture.
# Why  : Anthony's request (2026-12-04): trace the teeth picture by picture and whiten them (especially the lower teeth), make the white ceiling and
#        the wall cleaner, fix the broken side of the wall at the socket by the fan regulator. No captions, nothing added.
# Needs: work/alpha.npy (the person matte, matte.py), models/yunet.onnx.
# Use  : python3 process.py still 6 20 33        stills of those seconds (before | after) -> work/ba_<t>.jpg
#        python3 process.py chunk 0 150          frames 0..149 -> work/chunk_0000.mp4
# Never: never change his face except the teeth; never touch his skin, hands or shirt with the background clean-up (the matte protects them).
# ============================================================
import subprocess, sys
import cv2
import numpy as np

sys.path.insert(0, "scripts")
import teeth_lib as T

W, H, FPS = 1080, 1920, 30
import os
SRC = os.environ.get("GROOVE_SRC", "raw/groove.mp4")
ALPHA = np.load("work/alpha.npy", mmap_mode="r")           # (frames, 960, 540) uint8

def smooth01(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

# ---------------- 1. Teeth (v2) ----------------
# v1 turned the whole mouth box and back (two resamplings: a soft "blob" around the mouth) and the mask came and went between frames (a shake).
# v2: the mask is found in a turned copy, then only the MASK is turned back; the colour change is applied on the original pixels; the mask is
# smoothed over time; a lost mouth fades out instead of snapping.
import teeth_mp as TM
# The whitening fades IN when a mouth is first found and fades OUT when it is lost (about 6 frames): it never pops on or off. A pop was the
# "shake" he saw in the first seconds (2026-12-04): the mouth is lost for a few frames when his head turns, and the effect snapped back on.
_state = {"mask": None, "miss": 99, "gain": 0.0}
def teeth_weight(frame, i):
    cur = None
    poly = TM.mouth_polygon(frame, t_ms=i * 1000.0 / FPS)             # the inner-lip outline from MediaPipe's Face Landmarker (video mode: it tracks)
    if poly is not None:
        m = TM.teeth_mask_from_polygon(frame, poly)
        if m is not None and m.sum() >= 40: cur = m
    prev = _state["mask"]
    if cur is None:
        _state["gain"] = max(0.0, _state["gain"] - 0.2)
        if prev is None or _state["miss"] >= 8 or _state["gain"] <= 0.0: _state["mask"] = None; _state["miss"] = 99; return None
        _state["miss"] += 1; _state["mask"] = prev * 0.85; return _state["mask"] * _state["gain"]       # a short miss: fade, do not snap
    _state["miss"] = 0
    _state["gain"] = min(1.0, _state["gain"] + 0.17)                  # fade in over about 6 frames
    _state["mask"] = cur if prev is None else 0.55 * cur + 0.45 * prev                              # steady over time
    return _state["mask"] * _state["gain"]

def whiten_teeth(frame, i=0):
    mk = teeth_weight(frame, i)
    if mk is None or mk.max() < 0.05: return frame, 0.0
    ys, xs = np.nonzero(mk > 0.5)
    if len(ys) < 40: return frame, 0.0
    y0, y1, x0, x1 = max(ys.min() - 8, 0), min(ys.max() + 9, H), max(xs.min() - 8, 0), min(xs.max() + 9, W)
    roi = frame[y0:y1, x0:x1]; m = mk[y0:y1, x0:x1]
    lab = cv2.cvtColor(roi, cv2.COLOR_BGR2LAB).astype(np.float32)
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    yellow = smooth01(b, 124, 131)
    wgt = cv2.GaussianBlur(m, (0, 0), 0.8) * (0.08 + 0.92 * yellow)
    t = (np.arange(y1 - y0, dtype=np.float32)[:, None] - (ys.min() - y0)) / max(ys.max() - ys.min(), 1)       # 0 at the top of the teeth, 1 at the bottom
    lift = 0.26 + 0.34 * smooth01(t, 0.25, 0.90) * np.ones((1, x1 - x0), np.float32)                         # the lower teeth are lifted more (his note)
    b2 = 128 + (b - 128) * (0.45 - 0.12 * smooth01(t, 0.3, 0.9)); a2 = 128 + (a - 128) * 0.85
    L2 = L + (255 - L) * lift * 0.8
    out = lab.copy()
    out[..., 0] = L * (1 - wgt) + L2 * wgt; out[..., 1] = a * (1 - wgt) + a2 * wgt; out[..., 2] = b * (1 - wgt) + b2 * wgt
    res = frame.copy(); res[y0:y1, x0:x1] = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    return res, float(m.mean())

# ---------------- 2. Background: ceiling and wall ----------------
def nblur(x, w, sigma):
    # a blur that ignores the pixels with weight 0 (dark objects), so a dark block cannot drag its surroundings toward grey
    return cv2.GaussianBlur(x * w, (0, 0), sigma) / np.maximum(cv2.GaussianBlur(w, (0, 0), sigma), 1e-3)

def person_weight(i):
    a = np.asarray(ALPHA[min(i, len(ALPHA) - 1)]).astype(np.float32) / 255.0
    a = cv2.resize(a, (W, H), interpolation=cv2.INTER_LINEAR)
    a = cv2.dilate(a, np.ones((19, 19), np.uint8))               # a margin so the clean-up never reaches him
    return cv2.GaussianBlur(a, (0, 0), 6)

def clean_background(frame, person):
    bgw = (1.0 - person)[..., None]
    small = cv2.resize(frame, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    # (a) gentle edge-keeping smoothing: dirt and noise go, the plank lines and the fan edges stay
    sm = cv2.bilateralFilter(small, 0, 20, 8)
    sm = cv2.bilateralFilter(sm, 0, 14, 5)
    sm = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32)      # linear: cubic rings (a light halo) beside a dark object
    f = frame.astype(np.float32)
    g = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY).astype(np.float32)
    grad = np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3))
    edge = np.clip(grad / 90.0, 0, 1)
    edge = cv2.GaussianBlur(cv2.dilate(edge, np.ones((5, 5), np.uint8)), (0, 0), 1.5)
    edge = cv2.resize(edge, (W, H))[..., None]
    base = sm * (1 - 0.95 * edge) + f * (0.95 * edge)             # at an edge the picture is its own; away from edges it is the smoothed one
    # (b) colour: tidy the stains, lighten the ceiling, even out the wall
    lab = cv2.cvtColor(np.clip(base, 0, 255).astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)
    L, a, b = lab[..., 0], lab[..., 1] - 128, lab[..., 2] - 128
    chroma = np.sqrt(a * a + b * b)
    dark = 1 - smooth01(cv2.GaussianBlur(L, (0, 0), 1.5), 55, 95)           # 1 on dark things (fan blades, door, lamp, the fitting): keep them
    dark = cv2.GaussianBlur(cv2.dilate(dark, np.ones((7, 7), np.uint8)), (0, 0), 2.0)
    okw = (1 - dark)
    wall = smooth01(nblur(chroma, okw, 6), 14, 28)                          # 1 on the yellow and green wall, 0 on the grey ceiling (dark things do not vote)
    Lloc = nblur(L, okw, 22)
    flat = Lloc + (L - Lloc) * (0.55 + 0.25 * (1 - wall))                   # stains and blotches (the low frequencies) are calmed; lines (the high) stay
    flat = flat * (1 - 0.0) + 0
    lift_c = (255 - flat) * 0.34 * (1 - wall) * (1 - dark)                  # the ceiling: lighter and cleaner
    lift_w = (255 - flat) * 0.07 * wall * (1 - dark)                        # the wall: a little lighter
    L2 = flat + lift_c + lift_w
    keep = 1 - 0.85 * dark
    L2 = L * (1 - keep) + L2 * keep
    ca = nblur(a, okw, 10); cb = nblur(b, okw, 10)                                    # colour patches smoothed (dark things do not take part)
    a2 = a * (1 - 0.7 * keep) + ca * (0.7 * keep); b2 = b * (1 - 0.7 * keep) + cb * (0.7 * keep)
    c_scale = 1 - 0.62 * (1 - wall) * (1 - dark)                              # the ceiling's grey-green cast is calmed toward a clean white
    a2 *= c_scale; b2 *= c_scale
    out = cv2.cvtColor(np.clip(np.stack([L2, a2 + 128, b2 + 128], -1), 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
    return (f * (1 - bgw) + out * bgw).astype(np.uint8)

def remove_specks(frame, person):
    # small dark specks and marks on the wall (insects, dirt): painted over from the wall around them
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
    L = lab[..., 0]; chroma = np.hypot(lab[..., 1].astype(np.float32) - 128, lab[..., 2].astype(np.float32) - 128)
    wall = (cv2.GaussianBlur(chroma, (0, 0), 15) > 13) & (person < 0.05)
    bh = cv2.morphologyEx(L, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23)))
    m = ((bh > 10) & wall).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(m)
    mask = np.zeros_like(m)
    for i in range(1, n):
        if 6 <= st[i, cv2.CC_STAT_AREA] <= 900 and st[i, cv2.CC_STAT_WIDTH] < 60 and st[i, cv2.CC_STAT_HEIGHT] < 60: mask[lb == i] = 255
    if mask.any():
        mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))          # a wide margin: the speck's soft dark edge goes too
        fixed = cv2.inpaint(frame, mask, 6, cv2.INPAINT_TELEA)
        soft = cv2.GaussianBlur(mask.astype(np.float32) / 255.0, (0, 0), 3.0)[..., None]         # fade the patch into the wall so no outline shows
        return (frame * (1 - soft) + fixed * soft).astype(np.uint8)
    return frame

# ---------------- 3. The fitting on the wall: the fan regulator (dark block) and the socket plate under it ----------------
def find_fitting(orig, person):
    # returns (block rect, plate rect) in full-picture pixels, or None
    lab = cv2.cvtColor(orig, cv2.COLOR_BGR2LAB)
    L = lab[..., 0]; chroma = np.hypot(lab[..., 1].astype(np.float32) - 128, lab[..., 2].astype(np.float32) - 128)
    dark = ((L < 72) & (person < 0.05)).astype(np.uint8)
    dark = cv2.morphologyEx(dark, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lb, st, cen = cv2.connectedComponentsWithStats(dark)
    for i in range(1, n):
        x, y, w, h, area = st[i]
        if not (2000 <= area <= 11000 and 40 <= w <= 95 and 55 <= h <= 110 and 0.55 <= w / h <= 0.95 and area / float(w * h) >= 0.72): continue
        if x < 6 or x + w > W - 6 or y < 6 or y + h > H - 6: continue        # not cut off by the edge of the picture (that is hair or a shirt, not the fitting)
        # it must sit on the wall: a ring of yellow or green wall pixels around it
        x0, y0, x1, y1 = max(x - 25, 0), max(y - 25, 0), min(x + w + 25, W), min(y + h + 25, H)
        ring = np.ones((y1 - y0, x1 - x0), bool); ring[y - y0:y - y0 + h, x - x0:x - x0 + w] = False
        if float((chroma[y0:y1, x0:x1][ring] > 9).mean()) < 0.5: continue
        wallL = float(np.median(L[y0:y1, x0:x1][ring & (chroma[y0:y1, x0:x1] > 9)])) if (ring & (chroma[y0:y1, x0:x1] > 9)).any() else 110.0
        # the plate: a light patch just under the block
        py0, py1 = y + h - 4, min(y + h + int(h * 0.9), H)
        px0, px1 = max(x - int(w * 0.3), 0), min(x + w + int(w * 0.3), W)
        sub = lab[py0:py1, px0:px1]
        lt = ((sub[..., 0] > wallL + 14) & (np.hypot(sub[..., 1].astype(np.float32) - 128, sub[..., 2].astype(np.float32) - 128) < 22)).astype(np.uint8)
        lt = cv2.morphologyEx(lt, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        n2, lb2, st2, _ = cv2.connectedComponentsWithStats(lt)
        fallback = (int(x - 0.12 * w), int(y + 0.97 * h), int(0.71 * w), int(0.61 * h))      # where the plate sits under the block (measured on clear frames)
        if n2 < 2: return (int(x), int(y), int(w), int(h)), fallback
        j = 1 + int(np.argmax(st2[1:, cv2.CC_STAT_AREA]))
        qx, qy, qw, qh, qa = st2[j]
        if qa < 600 or qw < 20 or qh < 20 or qw > 0.95 * w or qh > 0.9 * h: return (int(x), int(y), int(w), int(h)), fallback
        return (int(x), int(y), int(w), int(h)), (int(px0 + qx), int(py0 + qy), int(qw), int(qh))
    return None

def draw_plate(frame, plate, orig, person):
    plate = (max(plate[0], 3), max(plate[1], 3), min(plate[2], W - 8 - max(plate[0], 3)), min(plate[3], H - 8 - max(plate[1], 3)))
    # a clean plate over the old one: a little bigger than the plate (so a ragged or broken edge is covered), its own colour but tidier, a soft gradient.
    # The dark block above it is left exactly as it is.
    out = frame
    x0_, y0_ = plate[0] - 2, plate[1] - 1; x1_, y1_ = plate[0] + plate[2] + 2, plate[1] + plate[3] + 2
    pm = np.zeros((H, W), np.float32); cv2.rectangle(pm, (x0_, y0_), (x1_, y1_), 1.0, -1)
    pm = cv2.GaussianBlur(pm, (0, 0), 0.9); pm[person > 0.05] = 0
    pl = orig[plate[1]:plate[1] + plate[3], plate[0]:plate[0] + plate[2]].astype(np.float32).reshape(-1, 3)
    g = pl.mean(1); top = pl[g >= np.percentile(g, 55)].mean(0)
    col = np.clip(top * 1.05 + 4, 0, 214)
    yy = np.clip((np.arange(H, dtype=np.float32)[:, None] - y0_) / max(y1_ - y0_, 1), 0, 1)
    newp = np.broadcast_to((col * (1.0 - 0.06 * yy)[..., None]), (H, W, 3)).copy()
    border = np.zeros((H, W), np.float32); cv2.rectangle(border, (x0_, y0_), (x1_, y1_), 1.0, 1)
    border = cv2.GaussianBlur(border, (0, 0), 0.8)[..., None]
    newp = newp * (1 - 0.30 * border) + col * 0.80 * (0.30 * border)
    pm = pm * 0.75                                                         # a quarter of the old plate shows through: it does not look pasted on
    return (out.astype(np.float32) * (1 - pm[..., None]) + newp * pm[..., None]).astype(np.uint8)

# ---------------- 4. One frame ----------------
def process(frame, i):
    # (his note, 2026-12-04: the background clean-up made the picture look worse: it is OFF. Only local fixes remain: the wall marks, the socket plate, the teeth.)
    person = person_weight(i)
    f = remove_specks(frame, person)
    fit = find_fitting(frame, person)
    if fit: f = draw_plate(f, fit[1], frame, person)
    f, _ = whiten_teeth(f, i)
    return f

def decode(t0, n):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", f"{t0:.4f}", "-i", SRC, "-frames:v", str(n), "-vf", f"fps={FPS},scale={W}:{H}",
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()

if __name__ == "__main__":
    cv2.setNumThreads(1)
    if sys.argv[1] == "still":
        for tt in map(float, sys.argv[2:]):
            i = int(round(tt * FPS)); fr = next(decode(tt, 1))
            out = process(fr, i)
            cv2.imwrite(f"work/ba_{tt:g}.jpg", np.hstack([cv2.resize(fr, (540, 960)), cv2.resize(out, (540, 960))]), [cv2.IMWRITE_JPEG_QUALITY, 92])
            cv2.imwrite(f"work/after_{tt:g}.png", out); print("still", tt)
    elif sys.argv[1] == "chunk":
        a, n = int(sys.argv[2]), int(sys.argv[3])
        enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-g", "30", "-pix_fmt", "yuv420p", f"work/chunk_{a:04d}.mp4"], stdin=subprocess.PIPE)
        # a one second warm-up before the chunk lets the teeth tracker settle; its frames are not written
        WARM = 8 if a > 0 else 0
        for k, fr in enumerate(decode((a - WARM) / FPS, n + WARM)):
            out = process(fr, a - WARM + k)
            if k >= WARM: enc.stdin.write(out.tobytes())
        enc.stdin.close(); enc.wait(); print("chunk", a, "done")
