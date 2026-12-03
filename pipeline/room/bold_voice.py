# ============================================================
# BOLD VOICE (his note on business video 1 v2, 2026-12-02: "let my voice come out bolder... own what it is delivering,
# without any background noise")
# What : the finishing chain for his cut voice: mud taken out, presence (the clarity band) lifted, two gentle stages of
#        compression so every word comes forward at a steady level, a soft de-esser so the lift never hisses, a gate
#        that keeps the gaps between words silent, and a soft expander after it (the pauses). EQ, compression, gate ONLY.
# Never: no pitch shift, no formant shift, no voice effect (CLAUDE.md, Sound 0). No added low warmth unless he has
#        heard it A/B and said yes (WARM=1 makes the A/B version only).
# Use  : python3 pipeline/room/bold_voice.py work/voice_cut.wav voice_final.wav   [WARM=1 for the A/B]
# ============================================================
import os, sys, subprocess
src, out = sys.argv[1], sys.argv[2]
warm = ",equalizer=f=150:t=q:w=1:g=2" if os.environ.get("WARM") == "1" else ""
chain = (
    "highpass=f=80,"
    "agate=threshold=0.0056:ratio=4:attack=2:release=150:range=0.01,"          # gaps silent FIRST (about -45 dBFS), so the compressors never lift the room

    "equalizer=f=280:t=q:w=1.2:g=-2.5,"         # mud (the far-mic boxiness)
    "equalizer=f=3200:t=q:w=1.0:g=3,"            # presence: the words come forward
    "equalizer=f=6000:t=q:w=1.5:g=1" + warm + ","
    "deesser=i=0.35,"
    "acompressor=threshold=-26dB:ratio=3.5:attack=4:release=90:makeup=5:knee=4,"   # stage 1: steady level
    "acompressor=threshold=-14dB:ratio=2:attack=15:release=200:makeup=2,"          # stage 2: body, glues it
    "alimiter=limit=0.89:attack=3:release=60:level=false"
)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", chain, "-ar", "48000", "-ac", "1", out], check=True)

# --- Quiet pauses (his note 2026-12-03: "background noise that is just disturbing") ---
# The compressors lift the room between words by about 10 dB. This soft expander follows the voice's own level
# (10 ms steps, opens at once, closes over about 40 ms) and lowers ONLY what is below the voice: under -46 dBFS it eases
# down to -18 dB less. Words are never touched (they sit 30 dB above). Set QUIET=0 to skip it.
if os.environ.get("QUIET", "1") == "1":
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", out, "-f", "f32le", "-ac", "1", "-ar", "48000", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); sr = 48000; L = 480
    n = len(x) // L; lev = 20 * np.log10(np.sqrt((x[:n * L].reshape(n, L) ** 2).mean(1)) + 1e-9)
    env = np.empty(n); e = -100.0
    for i, v in enumerate(lev):                       # fast attack, slow release, so a word's start is never clipped
        e = v if v > e else e + (v - e) * 0.3; env[i] = e
    env = np.maximum(env, np.concatenate([env[1:], env[-1:]]))          # look ahead one step: open BEFORE the word
    g_db = np.clip((env + 46) * 1.8, -18, 0)                            # 0 dB above -46, down to -18 dB by about -56
    g = np.repeat(10 ** (g_db / 20), L); g = np.concatenate([g, np.full(len(x) - len(g), g[-1])])
    k = np.ones(240) / 240; g = np.convolve(g, k, mode="same")         # 5 ms smoothing: no clicks
    y = (x * g).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", out], input=y.tobytes(), check=True)
print("wrote", out)
