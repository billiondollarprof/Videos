# Project step: put a 2.4 s gap in the voice where a clip's own sound plays, and move every caption after it.
import json, wave, numpy as np
caps0 = json.load(open("caps_raw.json"))
assert caps0[177]["w"].startswith("it"), "word 177 should be the 'it.' that ends 'And walked them through it.'"
T_INS, G = round(caps0[177]["e"] + 0.05, 3), 2.4                          # the gap goes right after "walked them through it."
json.dump({"T_INS": T_INS, "G": G}, open("timeline.json", "w"))
w = wave.open("voice_cut.wav"); SR = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
i = int(T_INS * SR)
rng = np.random.default_rng(1)
room = (rng.standard_normal(int(G * SR)) * 7).astype(np.int16)           # about -76 dB room bed, never dead air
y = np.concatenate([x[:i], room, x[i:]])
wo = wave.open("voice_final.wav", "w"); wo.setnchannels(1); wo.setsampwidth(2); wo.setframerate(SR); wo.writeframes(y.tobytes()); wo.close()
caps = json.load(open("caps_raw.json"))
for c in caps:
    if c["s"] >= T_INS - 0.05: c["s"] += G; c["e"] += G
json.dump(caps, open("caps.json", "w"))
extra = [{"w": a, "s": round(T_INS + s, 3), "e": round(T_INS + e, 3), "clip": True} for a, s, e in
         [("Thank", 0.05, 0.6), ("you", 0.6, 1.2), ("very", 1.3, 1.8), ("much.", 1.8, 2.3)]]
json.dump(extra, open("caps_extra.json", "w"))
print("voice_final", len(y) / SR, "s; caps", len(caps))
