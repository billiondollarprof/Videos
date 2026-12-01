# ============================================================
# MAKE CHART: draws a dark trading-screen picture (candles, a moving average, volume, a price tag) as a vertical 1080 x 1920 JPG
# Why  : the hospital vlog needed "a forex chart" when Canva's image credits had run out. A drawn graphic is enough as B-roll and is
#        never mistaken for a real account. It uses a generic pair name and made-up prices.
# Use  : python3 make_chart.py assets/gen_forex_chart.jpg      (run in a project folder with work/PlusJakartaSans.ttf)
# Never: never present it as a real trading result. It is a picture.
# ============================================================
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1] if len(sys.argv) > 1 else "gen_forex_chart.jpg"
W, H = 1080, 1920
rng = np.random.default_rng(11)
im = Image.new("RGB", (W, H), (11, 14, 20)); d = ImageDraw.Draw(im)
def font(size, weight):
    f = ImageFont.truetype("work/PlusJakartaSans.ttf", size); f.set_variation_by_axes([weight]); return f
Fm, Fs, Fb = font(34, 600), font(26, 500), font(44, 800)

# 1. The header and the grid
d.rectangle([0, 0, W, 150], fill=(16, 20, 29)); d.text((40, 40), "EUR/USD", font=Fb, fill=(235, 238, 245)); d.text((330, 52), "1H", font=Fm, fill=(120, 130, 150))
d.text((40, 100), "Euro / US Dollar", font=Fs, fill=(120, 130, 150))
L, T, R, B = 40, 200, W - 150, 1500
for i in range(9): y = T + (B - T) * i / 8; d.line([(L, y), (R, y)], fill=(28, 34, 46), width=2)
for i in range(7): x = L + (R - L) * i / 6; d.line([(x, T), (x, B)], fill=(28, 34, 46), width=2)

# 2. A made-up price walk, grouped into candles
n = 64; p = [1.0820]
for i in range(n * 3): p.append(p[-1] + rng.normal(0.00015, 0.0011) + 0.0006 * np.sin(i / 9))
p = np.array(p); o, c, hi, lo = [], [], [], []
for i in range(n):
    seg = p[i * 3:i * 3 + 4]; o.append(seg[0]); c.append(seg[-1])
    hi.append(seg.max() + abs(rng.normal(0, 0.0005))); lo.append(seg.min() - abs(rng.normal(0, 0.0005)))
o, c, hi, lo = map(np.array, (o, c, hi, lo)); lo_p, hi_p = lo.min() - 0.001, hi.max() + 0.001
Y = lambda v: B - (v - lo_p) / (hi_p - lo_p) * (B - T - 260)
cw = (R - L) / n
for i in range(n):
    x = L + cw * (i + 0.5); up = c[i] >= o[i]; col = (38, 196, 125) if up else (240, 75, 85)
    d.line([(x, Y(hi[i])), (x, Y(lo[i]))], fill=col, width=3)
    y0, y1 = sorted([Y(o[i]), Y(c[i])]); d.rectangle([x - cw * 0.32, y0, x + cw * 0.32, max(y1, y0 + 3)], fill=col)
ma = np.convolve(c, np.ones(8) / 8, mode="valid")
d.line([(L + cw * (i + 7.5), Y(ma[i])) for i in range(len(ma))], fill=(255, 196, 60), width=5, joint="curve")

# 3. Volume, the price scale and tag, the buttons, the time bar
for i in range(n):
    x = L + cw * (i + 0.5); v = 40 + abs(rng.normal(0, 60)); up = c[i] >= o[i]
    d.rectangle([x - cw * 0.32, B + 170 - v, x + cw * 0.32, B + 170], fill=((24, 110, 76) if up else (130, 44, 52)))
for i in range(8):
    yy = T + (B - T - 260) * i / 7; d.text((R + 14, yy - 14), f"{hi_p - (hi_p - lo_p) * i / 7:.4f}", font=Fs, fill=(120, 130, 150))
yl = Y(c[-1]); d.rectangle([R, yl - 22, W - 8, yl + 22], fill=(38, 196, 125)); d.text((R + 10, yl - 16), f"{c[-1]:.4f}", font=Fs, fill=(10, 14, 20))
d.line([(L, yl), (R, yl)], fill=(38, 196, 125), width=2)
d.rectangle([0, 1760, W, H], fill=(16, 20, 29))
for i, t in enumerate(["1m", "5m", "15m", "1H", "4H", "1D"]): d.text((60 + i * 150, 1810), t, font=Fm, fill=((235, 238, 245) if t == "1H" else (120, 130, 150)))
d.rounded_rectangle([60, 1700, 260, 1750], radius=12, fill=(38, 196, 125)); d.text((100, 1706), "BUY", font=Fm, fill=(10, 14, 20))
d.rounded_rectangle([290, 1700, 490, 1750], radius=12, fill=(240, 75, 85)); d.text((325, 1706), "SELL", font=Fm, fill=(10, 14, 20))
glow = im.filter(ImageFilter.GaussianBlur(16)); im = Image.blend(im, glow.point(lambda v: min(255, int(v * 1.15))), 0.25)
im.save(OUT, quality=94); print("wrote", OUT)
