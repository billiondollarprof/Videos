# ============================================================
# RECOLOUR ROOM (Competence Over Gender v2, his note 2026-12-13): his OWN room, re-coloured in place, him untouched.
# What : for every frame, Robust Video Matting finds him (a soft 0..1 matte, hair included). Only the room behind him
#        changes: the ceiling becomes one even, clean white (plank lines and stains softened away), the yellow wall
#        becomes ash grey, the curtain keeps its own colours (gently dimmed), the room darker towards the corners, darker towards the corners. He gets a small lift
#        so he is the brightest thing in the frame.
# Why  : the phone moves (up to 500 px in this video), so a pasted-in room would slide. Re-colouring the real room
#        moves with the camera by itself. Nothing is pasted behind him, so no outline or rim can appear: his edge
#        pixels are re-coloured smoothly by the same matte.
# Use  : python3 recolour_room.py in.mp4 out.mp4 [start_s] [seconds]   (writes video only; sound is muxed later)
# Never: never change his face, skin, body or shirt (matte > 0.5 is left as filmed, apart from the even lift);
#        never a per-frame region that can flicker (all region weights are smooth functions, then smoothed in time).
# ============================================================
import sys, subprocess, numpy as np, torch, cv2, os

SRC, OUT = sys.argv[1], sys.argv[2]
SS = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
DUR = float(sys.argv[4]) if len(sys.argv) > 4 else None
W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
torch.set_num_threads(4)

# --- 1. Settings (the look): a dim, calm room, a clean white ceiling, an ash wall ---
ROOM_DIM = 0.62        # the whole room's light, against him
WALL_GREY = 0.80       # the wall's brightness after it loses its yellow (before ROOM_DIM)
WALL_TINT = np.array([1.00, 0.985, 0.955])   # BGR: ash with a hint of cool
CEIL_WHITE = 1.00      # the ceiling's even white (before ROOM_DIM, lifted by CEIL_KEEP below)
CEIL_KEEP = 0.93       # the ceiling's white, against him (a white ceiling, a touch under his brightness)
VIGNETTE = 0.38        # corners this much darker (room only)
LIFT = 1.06            # him: a gentle brightness lift
CURTAIN_KEEP = 0.88    # the curtain keeps its own colours, only gently dimmed (his note 2026-12-13)
EDGE_IN = 0.05         # matte values under this count as room

def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

# vignette, made once
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W * 0.5) / (W * 0.62)) ** 2 + ((yy - H * 0.48) / (H * 0.62)) ** 2)
VIG = (1 - VIGNETTE * smooth(r, 0.45, 1.25))[..., None]

# --- 2. The matte model (RVM, GPL-3.0, see THIRD_PARTY.md) ---
model = torch.jit.load(os.path.join(HERE, '..', '..', 'models', 'rvm_mobilenetv3.torchscript')).eval()
rec = [None] * 4

args = ['ffmpeg', '-loglevel', 'error', '-ss', str(SS), '-i', SRC] + (['-t', str(DUR)] if DUR else []) + \
       ['-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
dec = subprocess.Popen(args, stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30',
                        '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
prev_w = None; prev_c = None; n = 0
with torch.no_grad():
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        # 3. his matte
        t = torch.from_numpy(f[..., ::-1].copy()).permute(2, 0, 1)[None].float() / 255
        fgr, pha, *rec = model(t, *rec, downsample_ratio=0.25)
        fg = fgr[0].permute(1, 2, 0).numpy()[..., ::-1]        # his colour with the old room taken out of the edge (BGR)
        a = pha[0, 0].numpy()
        a = np.clip((a - EDGE_IN) / (1 - EDGE_IN), 0, 1)
        a = cv2.GaussianBlur(np.clip((a - 0.12) / 0.88, 0, 1) ** 1.3, (0, 0), 1.0)[..., None]   # pulled in a little, softened by a pixel: no warm line
        x = f.astype(np.float32) / 255
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32)
        S, V = hsv[..., 1] / 255, hsv[..., 2] / 255
        Hh = hsv[..., 0] * 2                         # degrees
        # 4. regions (measured on this room: ceiling hue about 30, wall about 42, curtain dark and patterned)
        #    curtain: wherever the room is dark on average (the wall and ceiling are light)
        curt = 1 - smooth(cv2.blur(V, (41, 41)), 0.38, 0.46)
        # room-only pixels: away from his edge band. Weights near him are filled in from the room just outside
        # (never from his edge pixels: the red shirt's edge looked like ceiling and made a glow)
        m = (cv2.dilate((a[..., 0] > 0.02).astype(np.uint8), np.ones((17, 17), np.uint8)) == 0).astype(np.float32)
        mb = cv2.GaussianBlur(m, (0, 0), 14) + 1e-4
        fill = lambda z: cv2.GaussianBlur(z * m, (0, 0), 14) / mb
        #    ceiling: the ceiling is one flat surface, so in the picture it is a convex shape with straight edges.
        #    Take its pixels by colour, join the plank grooves, keep the big pieces, then take their convex hull:
        #    that reaches every corner and the wall line exactly, with no dark band or smudge at the junction.
        raw = ((Hh < 35.5) & (S < 0.46) & (V > 0.30) & (m > 0) & (curt < 0.5)).astype(np.uint8)
        raw = cv2.morphologyEx(raw, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
        raw = cv2.morphologyEx(raw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
        nlab, lab, st, _ = cv2.connectedComponentsWithStats(raw)
        big = np.isin(lab, [i for i in range(1, nlab) if st[i, 4] > 0.01 * raw.size]).astype(np.uint8)
        hull = np.zeros_like(big)
        pts = cv2.findNonZero(big)
        if pts is not None: cv2.fillConvexPoly(hull, cv2.convexHull(pts), 1)
        #    the white trim along the junction belongs to the ceiling too (a pale strip just outside the hull)
        near = cv2.dilate(hull, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
        trim = (near > 0) & (S < 0.30) & (V > 0.70) & (m > 0)
        ceil = np.maximum(hull, trim).astype(np.float32)
        ceil = cv2.morphologyEx(ceil, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
        ceil = cv2.GaussianBlur(ceil, (0, 0), 1.2)                 # a crisp line, anti-aliased only
        if prev_c is not None: ceil = 0.3 * prev_c + 0.7 * ceil    # tiny steadying; the camera moves, so no lag
        prev_c = ceil
        wall = smooth(Hh, 33, 37) * (1 - smooth(Hh, 62, 72)) * smooth(S, 0.18, 0.26) * (1 - curt)   # shadowed wall too: no yellow left
        wgt = np.stack([fill(wall * m), fill(curt)], -1)
        wgt = cv2.GaussianBlur(wgt, (0, 0), 3)
        if prev_w is not None: wgt = 0.6 * prev_w + 0.4 * wgt   # steady in time: no flicker
        prev_w = wgt
        wall, curt = wgt[..., 0:1] * (1 - wgt[..., 1:2]), wgt[..., 1:2]
        ceil = ceil[..., None]
        # 5. the new room
        Y0 = 0.114 * x[..., 0] + 0.587 * x[..., 1] + 0.299 * x[..., 2]
        Y = (Y0 * m + fill(Y0) * (1 - m))[..., None]
        Yb = cv2.GaussianBlur(Y, (0, 0), 40)[..., None]
        c_ceil = CEIL_WHITE * CEIL_KEEP * np.ones(3)                              # one even white, edge to edge
        c_room = x * CURTAIN_KEEP * VIG                                          # curtain and the rest: their own colours
        Yb2 = cv2.GaussianBlur(Y, (0, 0), 90)[..., None]
        c_wall = (Y / np.maximum(Yb2, 1e-3)) ** 0.25 * Yb2 ** 0.7 * 0.66 ** 0.3 * WALL_GREY * WALL_TINT * ROOM_DIM * VIG
        rest = (1 - wall).clip(0, 1)
        room = (c_room * rest + c_wall * wall) * (1 - ceil) + c_ceil * ceil
        # 6. him: as filmed, a gentle lift; the edge is mixed by the same matte
        him = np.where(a > 0.97, x, fg)                          # solid: as filmed; edge: un-mixed colour
        out = a * np.clip(him * LIFT, 0, 1) + (1 - a) * room
        enc.stdin.write((np.clip(out, 0, 1) * 255).astype(np.uint8).tobytes())
        n += 1
        if n % 60 == 0: print(n, flush=True)
enc.stdin.close(); enc.wait(); print('wrote', OUT, n, 'frames')
