# ============================================================
# RESTORE TAILS: put back the sung notes that DeepFilterNet cut off.
# What : DeepFilterNet3 is a SPEECH cleaner. It treats a held sung note, a hum or a laugh as noise and cuts it (up to 60 dB), so his voice stopped while his mouth was
#        still open. Where the raw sound has a voice (clearly above the room) and DeepFilterNet removed most of it, this blends in the RNNoise-cleaned version of the
#        same sound (RNNoise is gentler and keeps held notes) instead. Everywhere else the DeepFilterNet sound is kept.
# Use  : python3 restore_tails.py raw.wav deepfilter.wav rnnoise.wav out.wav
# Never: never change the voice's pitch or tone. This only chooses between two cleaned copies of his own voice.
# ============================================================
import sys, wave
import numpy as np
def load(f):
    w = wave.open(f); return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64)
raw, df, rn = load(sys.argv[1]), load(sys.argv[2]), load(sys.argv[3]); SR = 48000
n = min(len(raw), len(df), len(rn)); raw, df, rn = raw[:n], df[:n], rn[:n]
hop = SR // 50; k = n // hop
def level(x): return np.array([20 * np.log10(np.sqrt((x[i * hop:(i + 1) * hop] ** 2).mean()) / 32768 + 1e-9) for i in range(k)])
R, D = level(raw), level(df)
floor = np.percentile(R, 10)
voiced = R > floor + 6                                       # clearly above the room
cut = np.clip(((R - D) - 2.0) / 8.0, 0, 1)                   # 0 when DeepFilterNet kept it, 1 when it removed 12 dB or more
w0 = voiced * cut
w = np.maximum.reduce([np.roll(w0, s) for s in range(-5, 6)])          # 100 ms either side: the attack and the whole tail
w = np.convolve(w, np.ones(5) / 5, mode="same")                        # smooth
wt = np.interp(np.arange(n), (np.arange(k) + 0.5) * hop, w)
out = df * (1 - wt) + rn * wt
print("frames restored:", int((w > 0.5).sum()), "of", k, "| share of the video", round(100 * float((w > 0.5).mean()), 1), "%")
wo = wave.open(sys.argv[4], "w"); wo.setnchannels(1); wo.setsampwidth(2); wo.setframerate(SR)
wo.writeframes(np.clip(out, -32768, 32767).astype(np.int16).tobytes()); wo.close()
