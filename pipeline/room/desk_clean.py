# ============================================================
# DESK CLEAN (his desk: the white table, the purple iPad case and its grey-lilac folding stand)
# Why  : his notes on business video 1 (v1 and v2, 2026-12-02): clean the table and the iPad carefully so they look
#        clean, and KEEP the recipe: he records at the same desk in other videos. Use it on every video at this desk.
# What : clean(frame_bgr) -> frame_bgr. Each surface is found by its colour (in the lower part of the frame only),
#        its blotches (dust, stains, smudges: middle-size marks) are replaced by the surface's own smooth colour,
#        and only the finest detail (edges, folds, grain) is put back, so it looks clean, not plastic.
# Never: never touches his skin or his red shirt (hue and saturation limits below were measured on his footage:
#        case hue 160-167 sat 120-135; stand hue about 150 sat about 50; shirt hue 175 sat 250; table hue 15 sat 55).
#        If he wears another colour that falls in these ranges, check stills before using it.
# Use  : from desk_clean import clean;  frame = clean(frame)   (1080 x 1920, already scaled, before flipping)
# ============================================================
import numpy as np, cv2

W, H = 1080, 1920
_yy = np.mgrid[0:H, 0:W][0]
_ZT = (_yy > 1460).astype(np.uint8)          # the table top lives at the bottom of the frame
_ZI = (_yy > 1330).astype(np.uint8)           # the iPad case and its stand

def _flatten(f, mask, sigma):
    # the surface's own smooth colour: a blur that only averages pixels of that surface (normalised convolution),
    # so nothing from his hands or shirt bleeds in. Big blurs are done at a quarter size (same result, 16 times faster).
    m = mask.astype(np.float32); h, w = m.shape
    if sigma >= 8:
        q = 4; fs = cv2.resize(f * m[..., None], (w // q, h // q), interpolation=cv2.INTER_AREA); ms = cv2.resize(m, (w // q, h // q), interpolation=cv2.INTER_AREA)
        num = cv2.resize(cv2.GaussianBlur(fs, (0, 0), sigma / q), (w, h), interpolation=cv2.INTER_LINEAR)
        den = cv2.resize(cv2.GaussianBlur(ms, (0, 0), sigma / q), (w, h), interpolation=cv2.INTER_LINEAR)[..., None] + 1e-4
        return num / den
    num = cv2.GaussianBlur(f * m[..., None], (0, 0), sigma)
    den = cv2.GaussianBlur(m, (0, 0), sigma)[..., None] + 1e-4
    return num / den

def _soft(mask, erode, blur):
    return cv2.GaussianBlur(cv2.erode(mask, np.ones((erode, erode), np.uint8)).astype(np.float32), (0, 0), blur)[..., None]

def masks(f):
    # f is the region from row TOP down
    TABLE_ZONE, IPAD_ZONE = _ZT[TOP:], _ZI[TOP:]
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    table = ((s < 65) & (v > 150) & ((h < 35) | (s < 25))).astype(np.uint8) * TABLE_ZONE
    case = ((h >= 140) & (h <= 169) & (s > 60) & (s < 200) & (v > 35)).astype(np.uint8) * IPAD_ZONE
    stand = ((h >= 115) & (h <= 169) & (s >= 12) & (s <= 75) & (v > 60) & (v < 220)).astype(np.uint8) * TABLE_ZONE
    k = lambda n: np.ones((n, n), np.uint8)
    table = cv2.morphologyEx(cv2.morphologyEx(table, cv2.MORPH_OPEN, k(7)), cv2.MORPH_CLOSE, k(9))
    case = cv2.morphologyEx(cv2.morphologyEx(case, cv2.MORPH_OPEN, k(9)), cv2.MORPH_CLOSE, k(15))     # close: specks inside are filled
    stand = cv2.morphologyEx(cv2.morphologyEx(stand, cv2.MORPH_OPEN, k(9)), cv2.MORPH_CLOSE, k(17))
    return table, case, stand

TOP = 1300                                           # only the bottom of the frame is touched (and computed)

def clean(frame):
    out_full = frame.copy()
    out_full[TOP:] = _clean_region(frame[TOP:])
    return out_full

def _clean_region(frame):
    f = frame.astype(np.float32)
    table, case, stand = masks(frame)
    out = f.copy()
    # table: its own smooth colour, a little whiter and more neutral, plus only the finest grain (so it is not plastic)
    t = _flatten(f, table, 24); t = np.clip(t * 1.06 + 8, 0, 255); g = t.mean(axis=2, keepdims=True); t = g + (t - g) * 0.45
    t = t + 0.35 * (f - _flatten(f, table, 1.5))
    m = _soft(table, 5, 3); out = out * (1 - m) + t * m
    # case and stand: blotches (middle-size marks) removed, edges and folds kept (fine detail added back)
    for surf, big in ((case, 30), (stand, 26)):
        c = _flatten(out, surf, big) + 0.7 * (out - _flatten(out, surf, 2.0))
        m = _soft(surf, 7, 3); out = out * (1 - m) + c * m
    return np.clip(out, 0, 255).astype(np.uint8)
