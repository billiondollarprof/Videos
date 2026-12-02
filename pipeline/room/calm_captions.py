# ============================================================
# CALM CAPTIONS (the caption idea of business video 1, 2026-12-02, from his reference
# "what's going on with furniture these days")
# What : the running caption is calm: 1 to 3 words at a time, small, white, lowercase, at chest height,
#        with a soft shadow; each group appears as it is said and stays still. Now and then one KEY phrase
#        (chosen in the project, never more than one every few seconds) lands BIG in a marker font,
#        bright yellow, with a white second word under it when given (like "EXPENSIVE / gorgeous").
#        No sound on a caption.
# Use  : from calm_captions import Calm; c = Calm(caps, keys={word_index: ("BIG WORD", "small line")});
#        c.draw(frame_float_rgb_order_bgr, t)
# Fonts: Plus Jakarta Sans (brand), Permanent Marker (Apache 2.0, google/fonts), in the project's work/.
# Never: never over his face (chest height by default, set y); never more than 3 small words at once.
# ============================================================
import numpy as np, cv2
from caption_case import style
from PIL import Image, ImageDraw, ImageFont

WHITE = (255, 255, 255); YELLOW = (255, 214, 0)

def _font(path, size, w=None):
    f = ImageFont.truetype(path, size)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f

def _layer(lines, OW):
    # lines: [(text, font, colour)], centred, stacked; returns an RGBA float array and its height
    pad = 30
    d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    boxes = [d0.textbbox((0, 0), t, font=f) for t, f, _ in lines]
    hts = [b[3] - b[1] for b in boxes]; H = sum(hts) + 14 * (len(lines) - 1) + 2 * pad
    img = Image.new('RGBA', (OW, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    y = pad
    for (t, f, col), b, h in zip(lines, boxes, hts):
        w = b[2] - b[0]; d.text(((OW - w) / 2 - b[0], y - b[1]), t, font=f, fill=col + (255,)); y += h + 14
    a = np.array(img).astype(np.float32) / 255
    alpha = a[..., 3]
    sh = np.clip(cv2.GaussianBlur(alpha, (0, 0), 6) * 0.9 + cv2.GaussianBlur(alpha, (0, 0), 16) * 0.5, 0, 0.85)
    rgb = a[..., :3] * 255 * alpha[..., None]
    A = np.maximum(alpha, sh)
    return np.dstack([rgb / np.maximum(A, 1e-4)[..., None], A]), H

class Calm:
    def __init__(s, caps, keys=None, OW=1080, y=1120, small=58, only_big=False, maxw=960, sans='work/PlusJakartaSans.ttf', marker='work/PermanentMarker-Regular.ttf'):
        s.OW, s.y = OW, y
        s.f_small = _font(sans, small, 600); s.f_sub = _font(sans, 64, 800); s.only_big = only_big
        s.marker, s.maxw = marker, maxw
        keys = keys or {}
        # groups of 1 to 3 words, broken at punctuation and at gaps
        groups, g = [], []
        for k, w in enumerate(caps):
            if g and (w['s'] - g[-1]['e'] > 0.25 or len(g) == 3 or g[-1]['w'][-1] in '.,?!'):
                groups.append(g); g = []
            g.append(dict(w, k=k))
        if g: groups.append(g)
        s.items = []
        for i, g in enumerate(groups):
            end = groups[i + 1][0]['s'] if i + 1 < len(groups) else g[-1]['e'] + 0.5
            s.items.append(('small', g[0]['s'] - 0.03, min(end, g[-1]['e'] + 0.6), style(' '.join(x['w'].strip() for x in g))))
        s.big = []
        for k, (big, sub) in keys.items():
            w = caps[k]; s.big.append((w['s'] - 0.03, w['s'] + 1.4, big, sub))
        s.cache = {}
    def _wrap(s, text):
        # a long key phrase is broken into lines so it never spills off the screen (his note on v1: "OPEN FOR CONTRACTS")
        words = text.split(); f = _font(s.marker, 150); d = ImageDraw.Draw(Image.new('L', (1, 1)))
        lines, cur = [], ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if cur and d.textlength(t, font=f) > s.maxw: lines.append(cur); cur = w
            else: cur = t
        return lines + [cur]
    def _fit(s, line):
        size = 150; d = ImageDraw.Draw(Image.new('L', (1, 1)))
        while size > 60 and d.textlength(line, font=_font(s.marker, size)) > s.maxw: size -= 8
        return _font(s.marker, size)
    def active(s, t): return any(t0 <= t < t1 for t0, t1, _, _ in s.big)
    def _get(s, key, lines):
        if key not in s.cache: s.cache[key] = _layer(lines, s.OW)
        return s.cache[key]
    def draw(s, frame, t):
        for t0, t1, big, sub in s.big:
            if t0 <= t < t1:
                lines = [(ln, s._fit(ln), YELLOW) for ln in s._wrap(big.upper())] + ([(sub.lower(), s.f_sub, WHITE)] if sub else [])
                L, h = s._get(('B', big, sub), lines)
                k = min(1.0, (t - t0) / 0.18); sc = 1.25 - 0.25 * (1 - (1 - k) ** 3)
                fade = min(1.0, (t1 - t) / 0.15)
                Ls = cv2.resize(L, None, fx=sc, fy=sc, interpolation=cv2.INTER_LINEAR) if abs(sc - 1) > 1e-3 else L
                _paste(frame, Ls, (s.OW - Ls.shape[1]) // 2, s.y - Ls.shape[0] // 2, fade)
                return
        if s.only_big: return
        for kind, t0, t1, text in s.items:
            if t0 <= t < t1:
                L, h = s._get(('S', text), [(text, s.f_small, WHITE)])
                a = min(1.0, (t - t0) / 0.08) * min(1.0, (t1 - t) / 0.08)
                _paste(frame, L, 0, s.y - h // 2, a)
                return

def _paste(frame, L, x, y, a):
    h, w = L.shape[:2]; H, W = frame.shape[:2]
    y0, x0 = max(y, 0), max(x, 0); y1, x1 = min(y + h, H), min(x + w, W)
    if y1 <= y0 or x1 <= x0: return
    sub = L[y0 - y:y1 - y, x0 - x:x1 - x]; al = sub[..., 3:4] * a
    reg = frame[y0:y1, x0:x1]; reg[:] = reg * (1 - al) + sub[..., :3][..., ::-1] * al
