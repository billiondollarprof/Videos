# ============================================================
# BOLD VOICE (his note on business video 1 v2, 2026-12-02: "let my voice come out bolder... own what it is delivering,
# without any background noise")
# What : the finishing chain for his cut voice: mud taken out, presence (the clarity band) lifted, two gentle stages of
#        compression so every word comes forward at a steady level, a soft de-esser so the lift never hisses, a gate
#        that keeps the gaps between words silent. EQ and compression ONLY.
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
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", chain, "-ar", "48000", out], check=True)
print("wrote", out)
