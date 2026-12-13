# ============================================================
# RECOLOUR ROOM (Competence Over Gender v2, his notes 2026-12-13): his OWN room, repainted in place, him untouched.
# What : for every frame, Robust Video Matting finds him (a soft 0..1 matte, hair included). Only the room behind him
#        changes colour, like fresh paint: the ceiling becomes white, the yellow wall becomes ash grey, the curtain
#        keeps its own colours. The room's own light, shading and texture stay (his note: "it's paint you painted,
#        not remove, not replace"). He gets a small lift so he is the brightest thing in the frame.
# Why  : the phone moves (up to 500 px in this video), so a pasted-in room would slide. Repainting the real room
#        moves with the camera by itself. Nothing is pasted behind him, so no outline or rim can appear.
# Use  : python3 recolour_room.py in.mp4 out.mp4 [start_s] [seconds]   (writes video only; sound is muxed later)
# Never: never change his face, skin, body or shirt (matte > 0.97 is left as filmed, apart from the even lift);
#        never let anything near him move when he moves: the ceiling's edge is two straight lines, fitted to
#        the visible wall junctions (his head hides part of the corner; guessing it from what is visible made the
#        ceiling "shake" in test 2), then carried along with the camera's own motion so they stay locked to the
#        room while his head hides them (a fresh guess each frame made the line "blink" in test 3), and nothing
#        in the room is measured from pixels that touch him.
# ============================================================
import sys, subprocess, numpy as np, torch, cv2, os

SRC, OUT = sys.argv[1], sys.argv[2]
SS = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
DUR = float(sys.argv[4]) if len(sys.argv) > 4 else None
W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
torch.set_num_threads(4)

# --- 1. Settings (the look): repainted, not replaced ---
WALL_PAINT = 0.72      # the wall's own light, kept, times this (a calm, slightly dim ash)
WALL_TINT = np.array([1.00, 0.985, 0.955])   # BGR: ash with a hint of cool
CEIL_WHITE = 0.93      # the brightest part of the ceiling after painting (a touch under his brightness)
CEIL_SHADE = 0.6       # how much of the ceiling's real light fall-off stays (0 flat, 1 all)
CEIL_DETAIL = 0.15     # how much of the plank grooves still show through the paint (0 none, 1 all)
CURTAIN_KEEP = 0.88    # the curtain keeps its own colours, only gently dimmed
VIGNETTE = 0.25        # corners this much darker (room only)
LIFT = 1.06            # him: a gentle brightness lift
EDGE_IN = 0.05         # matte values under this count as room

def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W * 0.5) / (W * 0.62)) ** 2 + ((yy - H * 0.48) / (H * 0.62)) ** 2)
VIG = (1 - VIGNETTE * smooth(r, 0.45, 1.25))[..., None]
ELL = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))

# --- 2. The ceiling's edge: straight lines fitted to the visible junctions ---
def ceiling_lines(big, near_him):
    """Fit one straight line to each visible edge of the ceiling where it meets a wall. Returns {group: (nx, ny, c)},
    the ceiling side being nx*x + ny*y < c. Group 0 is the right-hand wall junction, group 1 the left-hand one.
    Edge points next to him or the frame border are not used. A group with too few points is left out."""
    g = cv2.GaussianBlur(big.astype(np.float32), (0, 0), 4)
    gy, gx = np.gradient(g)
    edge = (cv2.morphologyEx(big, cv2.MORPH_GRADIENT, ELL(3)) > 0) & ~near_him
    edge[:8, :] = edge[-8:, :] = False; edge[:, :8] = edge[:, -8:] = False
    ys, xs = np.nonzero(edge)
    out = {}
    if len(xs) < 150: return out
    nx, ny = -gx[ys, xs], -gy[ys, xs]                   # outward normal (away from the ceiling)
    ang = np.degrees(np.arctan2(ny, nx))
    for gi, (lo, hi) in enumerate(((-20, 75), (75, 170))):
        k = (ang >= lo) & (ang < hi)
        if k.sum() < 150: continue                     # too little of this edge is visible: do not trust it
        P = np.stack([xs[k], ys[k]], 1).astype(np.float32)
        vx, vy, x0, y0 = cv2.fitLine(P, cv2.DIST_HUBER, 0, 0.01, 0.01).ravel()
        n = np.array([vy, -vx])
        if n @ np.array([nx[k].mean(), ny[k].mean()]) < 0: n = -n   # point out of the ceiling
        res = np.abs(P @ n - (n @ [x0, y0]))
        if np.median(res) > 4: continue                # not a straight edge: do not trust it
        out[gi] = (n[0], n[1], float(n @ [x0, y0]), P.mean(0))
    return out

def camera_motion(g0, g1, mask):
    """How the room moved between two frames (a similarity: shift, turn, zoom), from corners in the room only."""
    p0 = cv2.goodFeaturesToTrack(g0, 400, 0.01, 12, mask=mask)
    if p0 is None or len(p0) < 12: return None
    p1, ok, _ = cv2.calcOpticalFlowPyrLK(g0, g1, p0, None, winSize=(21, 21), maxLevel=3)
    ok = ok.ravel() == 1
    if ok.sum() < 12: return None
    M, inl = cv2.estimateAffinePartial2D(p0[ok], p1[ok], method=cv2.RANSAC, ransacReprojThreshold=2.0)
    return M

def move_line(line, M):
    """Carry a line (n . p = c) along with the camera motion M (p' = L p + t)."""
    nx_, ny_, c_ = line
    L, t = M[:, :2], M[:, 2]
    n2 = np.linalg.inv(L).T @ np.array([nx_, ny_])
    c2 = c_ + n2 @ t
    k = np.linalg.norm(n2)
    return (n2[0] / k, n2[1] / k, c2 / k)

# --- 3. The matte model (RVM, GPL-3.0, see THIRD_PARTY.md) ---
model = torch.jit.load(os.path.join(HERE, '..', '..', 'models', 'rvm_mobilenetv3.torchscript')).eval()
rec = [None] * 4

args = ['ffmpeg', '-loglevel', 'error', '-ss', str(SS), '-i', SRC] + (['-t', str(DUR)] if DUR else []) + \
       ['-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
dec = subprocess.Popen(args, stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30',
                        '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
prev_w = None; prev_gray = None; tracked = {}; n = 0
with torch.no_grad():
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        # 4. his matte
        t = torch.from_numpy(f[..., ::-1].copy()).permute(2, 0, 1)[None].float() / 255
        fgr, pha, *rec = model(t, *rec, downsample_ratio=0.25)
        fg = fgr[0].permute(1, 2, 0).numpy()[..., ::-1]        # his colour with the old room taken out of the edge (BGR)
        a = pha[0, 0].numpy()
        a = np.clip((a - EDGE_IN) / (1 - EDGE_IN), 0, 1)
        a = cv2.GaussianBlur(np.clip((a - 0.12) / 0.88, 0, 1) ** 1.3, (0, 0), 1.0)[..., None]
        x = f.astype(np.float32) / 255
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32)
        S, V = hsv[..., 1] / 255, hsv[..., 2] / 255
        Hh = hsv[..., 0] * 2                         # degrees
        # 5. room-only pixels (m), and a fill that carries the room in under his edge from the room just outside.
        #    Every room measurement uses only m pixels, so his skin and shirt never leak into the room (the light
        #    outline on the wall in test 2 came from his dark face darkening the curtain test near him).
        hm = (a[..., 0] > 0.02).astype(np.uint8)
        m = (cv2.dilate(hm, np.ones((17, 17), np.uint8)) == 0).astype(np.float32)
        mb = cv2.GaussianBlur(m, (0, 0), 14) + 1e-4
        fill = lambda z: cv2.GaussianBlur(z * m, (0, 0), 14) / mb
        xr = x * m[..., None] + np.stack([fill(x[..., c]) for c in range(3)], -1) * (1 - m[..., None])
        Y = 0.114 * xr[..., 0] + 0.587 * xr[..., 1] + 0.299 * xr[..., 2]
        Vr = cv2.blur(V * m, (41, 41)) / (cv2.blur(m, (41, 41)) + 1e-4)
        curt = 1 - smooth(Vr, 0.38, 0.46)            # the curtain: where the room is dark on average
        # 6. the ceiling: by colour, grooves joined, big pieces only; its edge from two fitted straight lines
        raw = ((Hh < 35.5) & (S < 0.46) & (V > 0.30) & (m > 0) & (curt < 0.5)).astype(np.uint8)
        raw = cv2.morphologyEx(raw, cv2.MORPH_CLOSE, ELL(31))
        raw = cv2.morphologyEx(raw, cv2.MORPH_OPEN, ELL(15))
        nlab, lab, st, _ = cv2.connectedComponentsWithStats(raw)
        big = np.isin(lab, [i for i in range(1, nlab) if st[i, 4] > 0.01 * raw.size]).astype(np.uint8)
        near_him = cv2.dilate(hm, ELL(61)) > 0
        # 6b. lock each ceiling line to the room: carry last frame's line with the camera's motion, then nudge it
        #     towards this frame's fit only when the fit agrees. When his head hides a line, it keeps its place.
        #     (Fitting fresh each frame made the left line jump on and off when he raised his head: room test 3.)
        gray = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        if prev_gray is not None and tracked:
            M = camera_motion(prev_gray, gray, ((m > 0) & ~near_him).astype(np.uint8) * 255)
            if M is not None: tracked = {k: move_line(v, M) for k, v in tracked.items()}
        prev_gray = gray
        fits = ceiling_lines(big, near_him) if big.sum() > 0 else {}
        for gi, (nx_, ny_, c_, ctr) in fits.items():
            if gi not in tracked:
                tracked[gi] = (nx_, ny_, c_); continue
            px, py, pc = tracked[gi]
            if np.degrees(np.arccos(np.clip(px * nx_ + py * ny_, -1, 1))) > 3: continue   # disagrees: ignore
            if abs(px * ctr[0] + py * ctr[1] - pc) > 12: continue                            # disagrees: ignore
            q = 0.25                                                                     # a gentle nudge
            v = np.array([px, py]) * (1 - q) + np.array([nx_, ny_]) * q; v /= np.linalg.norm(v)
            tracked[gi] = (v[0], v[1], pc * (1 - q) + c_ * q)
        if big.sum() == 0 and not tracked:
            ceil = np.zeros((H, W), np.float32)
        elif len(tracked) == 2:
            ceil = np.ones((H, W), np.float32)                                   # the ceiling is above both lines
        else:
            pts = cv2.findNonZero(big); hull = np.zeros_like(big)
            if pts is not None: cv2.fillConvexPoly(hull, cv2.convexHull(pts), 1)
            ceil = cv2.GaussianBlur(hull.astype(np.float32), (0, 0), 1.2)
        for nx_, ny_, c_ in tracked.values():
            ceil = ceil * np.clip(0.5 - (nx_ * xx + ny_ * yy - c_) / 1.5, 0, 1)   # a crisp, anti-aliased straight edge
        ceil = ceil[..., None]
        # 7. the wall and the curtain (smooth weights, filled under his edge, steady in time)
        wall = smooth(Hh, 33, 37) * (1 - smooth(Hh, 62, 72)) * smooth(S, 0.18, 0.26) * (1 - curt)
        wgt = np.stack([fill(wall), fill(curt)], -1)
        wgt = cv2.GaussianBlur(wgt, (0, 0), 3)
        if prev_w is not None: wgt = 0.3 * prev_w + 0.7 * wgt
        prev_w = wgt
        curt = wgt[..., 1:2]; wall = wgt[..., 0:1] * (1 - curt)
        # 8. the paint. Each surface keeps its own light; only its colour changes.
        Yv = Y[..., None]
        cw = (ceil[..., 0] * m) + 1e-4                                         # the ceiling's light, from ceiling pixels only
        Yc = (cv2.GaussianBlur(Y * cw, (0, 0), 30) / cv2.GaussianBlur(cw, (0, 0), 30))[..., None]
        ref = np.percentile(Yc[ceil[..., 0] > 0.5], 90) if (ceil > 0.5).sum() > 1000 else 0.66
        c_ceil = np.clip(CEIL_WHITE * (Yc / ref) ** CEIL_SHADE + CEIL_DETAIL * (Yv - Yc), 0, 1) * np.ones(3)
        c_wall = Yv * WALL_PAINT * WALL_TINT * VIG
        c_room = xr * CURTAIN_KEEP * VIG
        hsr = cv2.cvtColor((np.clip(xr, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
        wallpix = smooth(hsr[..., 0] * 2, 33, 37) * (1 - smooth(hsr[..., 0] * 2, 62, 72)) * smooth(hsr[..., 1] / 255, 0.2, 0.28) \
                  * smooth(hsr[..., 2] / 255, 0.50, 0.58) * (1 - smooth(curt[..., 0], 0.75, 0.95))
        c_room = c_room * (1 - wallpix[..., None]) + c_wall * wallpix[..., None]   # no yellow strip at the curtain's top
        room = (c_room * (1 - wall) + c_wall * wall) * (1 - ceil) + c_ceil * ceil
        # 9. him: as filmed, a gentle lift; the edge is mixed by the same matte
        him = np.where(a > 0.97, x, fg)
        out = a * np.clip(him * LIFT, 0, 1) + (1 - a) * room
        enc.stdin.write((np.clip(out, 0, 1) * 255).astype(np.uint8).tobytes())
        n += 1
        if n % 60 == 0: print(n, flush=True)
enc.stdin.close(); enc.wait(); print('wrote', OUT, n, 'frames')
