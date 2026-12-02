# Project step (run after vo_02_captions.py, before prep_timeline.py): Whisper missed words 358-369 ("what each person does,
# all of those stuff. And it's quite very"), so they were squeezed. Spread them evenly over the 4.5 s he really takes.
import json
c = json.load(open("caps_raw.json")); a, b, t0, t1 = 358, 369, 132.0, 136.5; step = (t1 - t0) / (b - a + 1)
for k, i in enumerate(range(a, b + 1)): c[i]["s"] = round(t0 + k * step, 3); c[i]["e"] = round(t0 + (k + 1) * step, 3)
c[370]["s"] = 136.5
json.dump(c, open("caps_raw.json", "w"))
