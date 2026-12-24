"""
room_soft.py: his own room, a little darker and slightly out of focus, so the eye goes to him.

WHY: the wall is dimmed and softened, the patterned curtain is not.
     on the prayer video (2026-12-24) he turned down a grey wall that covered his curtain. He asked for his own
     wall with less light on it and "just a slight blur".
NEVER: change him, change the colour of the wall or the curtain, or leave an edge or glow round him.
USE:  out, mask = soft(frame, mask)   frame = 1080 x 1920 colour picture, mask = 0 to 255, white where he is.
"""
import cv2
import numpy as np

W, H = 1080, 1920
DIM = .66            # how much light stays on the room
BLUR = 6             # how soft the wall is, in pixels
CURTAIN_BLUR = 2.5   # the curtain: only a touch. Dimmed and blurred like the wall, it "looked dirty" to him (2026-12-24)
CURTAIN_TO, WALL_FROM = 345, 400   # the curtain ends at 345. The dark strip up to 400 hides the change from one to the other. Set these for each room
WALL_FROM_X = 500    # the plain bright wall is to the right of this. The thread clean-up runs only there: on the curtain side it darkened his ear
LOW_FROM, LOW_TO = 1060, 1360   # below this the room is left as filmed: only slivers show beside his arms, and a mask is weakest there

_y, _x = np.mgrid[0:H, 0:W].astype(np.float32)
_low = np.clip((_y - LOW_FROM) / (LOW_TO - LOW_FROM), 0, 1)
_low = _low * _low * (3 - 2 * _low)
_far = np.clip((np.hypot((_x - 540) / 900, (_y - 820) / 1150) - .35) / .8, 0, 1)
_curtain = np.clip((WALL_FROM - _x) / (WALL_FROM - CURTAIN_TO), 0, 1)
_curtain = (_curtain * _curtain * (3 - 2 * _curtain))[..., None]
_light = (DIM * (1 - .22 * _far))[..., None]
_light = _light * (1 - _curtain) + _curtain      # the curtain keeps all of its light


def soft(im, mask):
    # 1. The mask, from 0 (room) to 1 (him)
    a = np.clip((mask.astype(np.float32) / 255 - .03) / .94, 0, 1)

    # 2. The thread of bright wall caught on his outline: yellow and bright, so it belongs to the room
    f = im.astype(np.float32)
    red = np.maximum(f[..., 2], 1)
    edge = cv2.GaussianBlur(cv2.dilate(1 - a, np.ones((11, 11))), (0, 0), 1.5)
    thread = np.clip((f[..., 1] / red - .70) / .07, 0, 1) * np.clip((red - 105) / 40, 0, 1)
    thread *= np.clip(edge * 1.3, 0, 1) * np.clip((_x - WALL_FROM_X) / 60, 0, 1)
    a = a * (1 - cv2.GaussianBlur(cv2.dilate(thread, np.ones((3, 3))), (0, 0), .8))

    # 3. Blur the room only. He is left out of the sum, so none of his colour leaks into the wall
    small = lambda p: cv2.resize(p, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    room = cv2.erode(1 - small(a), np.ones((3, 3)))[..., None]
    s = small(im).astype(np.float32)
    blur = lambda p, z: cv2.GaussianBlur(p, (0, 0), z).reshape(H // 4, W // 4, -1)
    near, near_n = blur(s * room, BLUR / 4), blur(room, BLUR / 4)
    wide, wide_n = blur(s * room, 22), blur(room, 22)      # fills the place behind him
    k = np.clip(near_n / .2, 0, 1)
    b = near / np.maximum(near_n, 1e-3) * k + wide / np.maximum(wide_n, 1e-3) * (1 - k)

    # 4. Turn the light down, then put him back exactly as he was filmed
    b = cv2.resize(b, (W, H), interpolation=cv2.INTER_CUBIC)
    c = WALL_FROM + 20
    out = cv2.erode(1 - a[:, :c], np.ones((3, 3)))
    touch = lambda p: cv2.GaussianBlur(p, (0, 0), CURTAIN_BLUR)
    n = touch(out)
    cloth = touch(im[:, :c].astype(np.float32) * out[..., None]) / np.maximum(n, 1e-3)[..., None]
    k = (_curtain[:, :c, 0] * np.clip(n / .2, 0, 1))[..., None]
    b[:, :c] = b[:, :c] * (1 - k) + cloth * k
    b = b * _light
    keep = np.maximum(a, _low)[..., None]
    return np.clip(b * (1 - keep) + im * keep, 0, 255).astype(np.uint8), a
