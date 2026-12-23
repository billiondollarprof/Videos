# remove_switch.py: takes a light switch or a fan regulator off his wall.
#
# What it does: fills the shape with the wall's own colour just there (the light runs
#   smoothly in from all the edges), then adds the wall's own marks from a clean piece beside it.
# Why: he asked for a bare wall instead of a cracked switch (2026-12-23). A plain copy of
#   the wall beside it showed as a faint lighter box, because the light changes across a wall.
# Never: used on a moving camera, or with another object inside the box or the clean piece.
#
# Use:  off = maker(plate, shape, box, shift, ref);  frame = off(frame)
#   plate  the empty room, float32   shape  points round the switch
#   box    (x0, x1, y0, y1), about 40 px bigger than the shape on every side
#   shift  how many px to the right the clean piece of wall is
#   ref    (x0, x1, y0, y1), a bit of bare wall, to follow the camera's own brightness changes
import cv2
import numpy as np


def maker(plate, shape, box, shift, ref):
    blur = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
    H, W = plate.shape[:2]
    x0, x1, y0, y1 = box
    sx, sy = slice(x0, x1), slice(y0, y1)
    # 1. The shape, and the wall that is clear of it
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.int32(shape)], 255)
    clear = (cv2.dilate(m, np.ones((9, 9))) == 0)[sy, sx].astype(np.float32)
    # 2. The light, small, spread from the edges until it is smooth across the hole
    light = blur(plate[sy, sx] * clear[..., None], 7) / (blur(clear, 7)[..., None] + 1e-3)
    small = ((x1 - x0) // 4, (y1 - y0) // 4)
    f = cv2.resize(light, small, interpolation=cv2.INTER_AREA)
    e = cv2.resize(clear, small, interpolation=cv2.INTER_AREA)[..., None] > .98
    f = np.float32(np.where(e, f, f[e[..., 0]].mean(0)))
    f0, k = f.copy(), np.float32([[0, .25, 0], [.25, 0, .25], [0, .25, 0]])
    for _ in range(6000):
        f = np.where(e, f0, cv2.filter2D(f, -1, k))
    # 3. The marks of the clean piece of wall, on that light
    h = plate[sy, slice(x0 + shift, x1 + shift)]
    patch = cv2.resize(f, (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC) * (h / np.maximum(blur(h, 9), 8))
    soft = blur(m.astype(np.float32) / 255, 4)[sy, sx][..., None]
    a0, a1, b0, b1 = ref
    base = np.median(plate[b0:b1, a0:a1].reshape(-1, 3), 0)

    def off(im):
        o = im.copy()
        g = np.clip(np.median(im[b0:b1:3, a0:a1:3].reshape(-1, 3), 0) / base, .8, 1.25)
        o[sy, sx] = im[sy, sx] * (1 - soft) + patch * g * soft
        return o
    return off
