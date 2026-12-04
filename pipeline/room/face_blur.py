# ============================================================
# FACE BLUR. HIS RULE (2026-12-03, after v1): do NOT blur anybody's face unless he asks. Use mode 'none' for photos (strips GPS, blurs only RECTS).
# (History: school vlog, 2026-12-03: students are minors; his rule: a person who looks at the camera gets a SOFT blur)
# What : finds frontal faces (YuNet) in a photo or a video and blurs them softly (an oval, feathered edge).
#        mode "all"    : every face is blurred (a crowd shot)
#        mode "glasses": every face is blurred EXCEPT the one wearing sunglasses (Anthony), which stays clear even when he turns
#        mode "main"   : every face is blurred EXCEPT the track with the biggest total face area (Anthony, the subject of a shot); use on clips where he is the subject
#        mode "keep1"  : the LARGEST face in the shot is kept clear (it is Anthony; use only on shots where he is the biggest face),
#                        every other face is blurred
#        Video: faces are found on every frame, boxes are smoothed over time and held for 0.3 s when a face is missed, so the blur never flickers off.
#        Photos are also written WITHOUT their metadata (phones store the GPS position in a photo).
# Use  : python3 face_blur.py in.jpg out.jpg all|keep1 [strength]      python3 face_blur.py in.mp4 out.mp4 all|keep1 [strength] [start_s dur_s]
# Never: never blurs him (keep1 only where he is the largest face; check a still); never leaves a clear face of a student on a published frame:
#        check stills afterwards, and add a hand rectangle (--extra x0,y0,x1,y1 as fractions) when a profile face is missed.
# ============================================================
import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageOps
try:
    from pillow_heif import register_heif_opener; register_heif_opener()
except Exception: pass
MODEL = '/home/user/Videos/models/yunet.onnx'

def detect(det, img, thr=0.55):
    h, w = img.shape[:2]; s = 1280 / max(h, w) if max(h, w) > 1280 else 1.0
    small = cv2.resize(img, (int(w * s), int(h * s))) if s != 1 else img
    det.setInputSize((small.shape[1], small.shape[0])); det.setScoreThreshold(thr)
    _, f = det.detect(small)
    out = []
    if f is not None:
        for r in f:
            x, y, bw, bh = r[:4] / s; out.append((float(x), float(y), float(bw), float(bh)))
    return out

def detect_rows(det, img, thr=0.55):
    # like detect(), but each face also says whether it wears sunglasses (the eye strip is much darker than the cheek strip): that is Anthony
    h, w = img.shape[:2]; s = 1280 / max(h, w) if max(h, w) > 1280 else 1.0
    small = cv2.resize(img, (int(w * s), int(h * s))) if s != 1 else img
    det.setInputSize((small.shape[1], small.shape[0])); det.setScoreThreshold(thr)
    _, f = det.detect(small)
    out = []
    if f is not None:
        g = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY).astype(np.float32)
        for r in f:
            x, y, bw, bh = r[:4]; re_, le = r[4:6], r[6:8]; nose = r[8:10]; ey = (re_[1] + le[1]) / 2
            ex0, ex1 = int(min(re_[0], le[0]) - bw * 0.08), int(max(re_[0], le[0]) + bw * 0.08)
            eyes = g[max(int(ey - bh * 0.07), 0):max(int(ey + bh * 0.07), 1), max(ex0, 0):max(ex1, 1)]
            cheek = g[max(int(nose[1] - bh * 0.02), 0):max(int(nose[1] + bh * 0.14), 1), max(ex0, 0):max(ex1, 1)]
            ratio = eyes.mean() / max(cheek.mean(), 1) if eyes.size and cheek.size else 1.0
            out.append(((float(x / s), float(y / s), float(bw / s), float(bh / s)), ratio))
    return out

def blur_oval(img, boxes, strength=1.0):
    if not boxes: return img
    h, w = img.shape[:2]; mask = np.zeros((h, w), np.float32)
    for x, y, bw, bh in boxes:
        cx, cy = x + bw / 2, y + bh / 2
        cv2.ellipse(mask, (int(cx), int(cy - bh * 0.05)), (int(bw * 0.78), int(bh * 0.92)), 0, 0, 360, 1.0, -1)
    k = max(w, h) / 1080
    mask = cv2.GaussianBlur(mask, (0, 0), 7 * k)[..., None]
    big = max(bw for _, _, bw, _ in boxes)
    sig = max(18.0, 0.22 * big) * strength
    blurred = cv2.GaussianBlur(img, (0, 0), sig)
    return (img * (1 - mask) + blurred * mask).astype(np.uint8)

def choose(boxes, mode, keep_at=None, size=None):
    if mode == 'none': return []              # his note 2026-12-03: never blur faces unless he asks; 'none' still strips GPS and blurs RECTS (names on a wall)
    if keep_at and size:                      # keep the face that contains this point (fractions of the picture): it is Anthony
        kx, ky = keep_at[0] * size[0], keep_at[1] * size[1]
        return [b for b in boxes if not (b[0] - b[2] * 0.3 <= kx <= b[0] + b[2] * 1.3 and b[1] - b[3] * 0.3 <= ky <= b[1] + b[3] * 1.3)]
    if mode == 'keep1' and boxes:
        big = max(boxes, key=lambda b: b[2] * b[3]); return [b for b in boxes if b is not big]
    return boxes

def photo(inp, out, mode, strength):
    im = ImageOps.exif_transpose(Image.open(inp)).convert('RGB'); a = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    det = cv2.FaceDetectorYN.create(MODEL, '', (320, 320), 0.55)
    import os
    ka = os.environ.get('KEEP_AT'); ka = tuple(float(v) for v in ka.split(',')) if ka else None
    bx = choose(detect(det, a), mode, ka, (a.shape[1], a.shape[0])); print(inp, 'faces', len(bx))
    r = blur_oval(a, bx, strength)
    for rc in (os.environ.get('RECTS') or '').split(';'):      # names written on a wall: x0,y0,x1,y1 as fractions of the picture
        if rc:
            x0, y0, x1, y1 = [float(v) for v in rc.split(',')]; H_, W_ = r.shape[:2]; X0, Y0, X1, Y1 = int(x0 * W_), int(y0 * H_), int(x1 * W_), int(y1 * H_)
            m = np.zeros((H_, W_), np.float32); m[Y0:Y1, X0:X1] = 1; m = cv2.GaussianBlur(m, (0, 0), 12)[..., None]
            r = (r * (1 - m) + cv2.GaussianBlur(r, (0, 0), 28) * m).astype(np.uint8)
    Image.fromarray(cv2.cvtColor(r, cv2.COLOR_BGR2RGB)).save(out, quality=95)       # a new file: no EXIF, no GPS

def video(inp, out, mode, strength, ss=None, dur=None):
    pr = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', inp], capture_output=True, text=True).stdout.strip().split(',')
    W, H = int(pr[0]), int(pr[1]); fps = 30
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss)] if ss is not None else []) + ['-i', inp] + (['-t', str(dur)] if dur else []) + ['-vf', f'fps={fps}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
    dec = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-an', out], stdin=subprocess.PIPE)
    det = cv2.FaceDetectorYN.create(MODEL, '', (320, 320), 0.55)
    tracks = []      # each: [x, y, w, h, age_since_seen]
    n = 0
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
        if mode == 'glasses':                                # Anthony wears sunglasses: his track is kept clear (and stays clear when he turns), every other face is blurred
            rows = detect_rows(det, f); now = [b for b, _ in rows]; sun = [r < 0.62 for _, r in rows]
        else: now = choose(detect(det, f), mode); sun = [False] * len(now)
        for t in tracks: t[4] += 1
        for bx, sg in zip(now, sun):                     # match to a track (centre distance), else start one; t[5] = how many frames it wore sunglasses
            cx, cy = bx[0] + bx[2] / 2, bx[1] + bx[3] / 2; best = None
            for t in tracks:
                d = np.hypot(cx - (t[0] + t[2] / 2), cy - (t[1] + t[3] / 2))
                if d < max(t[2], bx[2]) * 1.2 and (best is None or d < best[0]): best = (d, t)
            if best: t = best[1]; t[:4] = [0.5 * t[i] + 0.5 * bx[i] for i in range(4)]; t[4] = 0; t[5] += 1 if sg else 0
            else: tracks.append([bx[0], bx[1], bx[2], bx[3], 0, 1 if sg else 0])
        tracks = [t for t in tracks if t[4] <= (9 if t[5] < 2 else 45)]            # held for 0.3 s after a miss (1.5 s for Anthony's track)
        pad = 1.15                                           # a little bigger than the detector's box
        boxes = [(t[0] - t[2] * (pad - 1) / 2, t[1] - t[3] * (pad - 1) / 2, t[2] * pad, t[3] * pad) for t in tracks if not (mode == 'glasses' and t[5] >= 2)]
        enc.stdin.write(blur_oval(f, boxes, strength).tobytes()); n += 1
    enc.stdin.close(); enc.wait(); print(inp, '->', out, n, 'frames')

def video_glasses(inp, out, strength, ss=None, dur=None, main=False):
    # Two passes. Pass 1 finds and tracks every face and notes which tracks wear sunglasses (Anthony); a track is clear for its WHOLE life
    # once sunglasses are seen on it twice, so he is never blurred at the start of a shot when he is still small and far away.
    # Pass 2 draws the soft blur on every other track.
    pr = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', inp], capture_output=True, text=True).stdout.strip().split(',')
    W, H = int(pr[0]), int(pr[1]); fps = 30
    def rd():
        cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss)] if ss is not None else []) + ['-i', inp] + (['-t', str(dur)] if dur else []) + ['-vf', f'fps={fps}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
        return subprocess.Popen(cmd, stdout=subprocess.PIPE)
    det = cv2.FaceDetectorYN.create(MODEL, '', (320, 320), 0.55)
    tracks, nid, frames, sun = [], 0, [], {}
    dec = rd()
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        rows = detect_rows(det, f)
        for t in tracks: t['age'] += 1
        for bx, ratio in rows:
            cx, cy = bx[0] + bx[2] / 2, bx[1] + bx[3] / 2; best = None
            for t in tracks:
                d = np.hypot(cx - (t['b'][0] + t['b'][2] / 2), cy - (t['b'][1] + t['b'][3] / 2))
                if d < max(t['b'][2], bx[2]) * 1.2 and (best is None or d < best[0]): best = (d, t)
            if best: t = best[1]; t['b'] = [0.5 * t['b'][i] + 0.5 * bx[i] for i in range(4)]; t['age'] = 0
            else: nid += 1; t = dict(id=nid, b=list(bx), age=0); tracks.append(t)
            if main: sun[t['id']] = sun.get(t['id'], 0) + bx[2] * bx[3]        # main: the track with the biggest total face area is Anthony
            elif ratio < 0.62: sun[t['id']] = sun.get(t['id'], 0) + 1
        tracks = [t for t in tracks if t['age'] <= 9]
        frames.append([(t['id'], list(t['b'])) for t in tracks])
    dec.wait()
    mx = max(sun.values()) if sun else 0
    keep = {i for i, n in sun.items() if n >= 0.35 * mx} if main else {i for i, n in sun.items() if n >= 2}
    print(inp, 'tracks', nid, 'kept clear (sunglasses):', sorted(keep))
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-an', out], stdin=subprocess.PIPE)
    dec = rd(); pad = 1.15
    for fr in frames:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
        kb = [(x + w / 2, y + h / 2, w) for i, (x, y, w, h) in fr if i in keep]       # a stray duplicate box on Anthony is never blurred
        near = lambda x, y, w, h: any(np.hypot(x + w / 2 - cx, y + h / 2 - cy) < 0.9 * max(w, kw) for cx, cy, kw in kb)
        boxes = [(x - w * (pad - 1) / 2, y - h * (pad - 1) / 2, w * pad, h * pad) for i, (x, y, w, h) in fr if i not in keep and not near(x, y, w, h)]
        enc.stdin.write(blur_oval(f, boxes, strength).tobytes())
    enc.stdin.close(); enc.wait(); dec.wait(); print(inp, '->', out, len(frames), 'frames')

if __name__ == '__main__':
    a = sys.argv; inp, out, mode = a[1], a[2], a[3]; strength = float(a[4]) if len(a) > 4 else 1.0
    if inp.lower().endswith(('.mp4', '.mov')) and mode in ('glasses', 'main'): video_glasses(inp, out, strength, float(a[5]) if len(a) > 5 else None, float(a[6]) if len(a) > 6 else None, main=(mode == 'main'))
    elif inp.lower().endswith(('.mp4', '.mov')): video(inp, out, mode, strength, float(a[5]) if len(a) > 5 else None, float(a[6]) if len(a) > 6 else None)
    else: photo(inp, out, mode, strength)
