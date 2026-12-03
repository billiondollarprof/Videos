# ============================================================
# 17 QUALITY CHECK: the gate a video must pass before Anthony sees it (skill: quality-loop)
# What : measures the finished vlog and prints PASS or FAIL for each check, with the reason and the fix:
#          SOUND  1. pause floor: the voice between words is quiet (median under -60 dBFS)   (his note 2026-12-03: "background noise")
#                 2. no hum: no tone sticking out of the pauses' spectrum (40 to 400 Hz)
#                 3. loudness -15 to -13 LUFS, true peak at or under -1.5 dB, measured on the delivered file
#                 4. effects he can HEAR: every effect's peak sits within 12 dB of the voice around it   (his note 2026-12-03)
#          PICTURE 5. no black frames, no shot whose clip or scene runs out before the shot ends
#                  6. the first shot is a real picture or video of him, not a motion graphic   (his note 2026-12-03)
#                  7. motion graphics are a spice: at most 1 in 6 shots, never two in a row
#          LENGTH 8. at most 5 minutes (his note 2026-12-03)
#          WORDS  9. (--listen) 12_check_final.py: no fillers, word match
# Why  : v1 of the school vlog went to him with a hissing voice, effects he could not hear and black frames.
#        Nothing is sent until this prints ALL PASS. Then stills are looked at by eye (the script cannot judge taste).
# Use  : python3 pipeline/17_quality_check.py [--listen]      (in the project folder: vlog_final.mp4, voice_final.wav,
#        work/voice_cut.wav, mix_cues.json, vlog_shots.py)
# Never: never loosen a limit to make a video pass. Fix the video. If a limit is wrong, change it here AND say why in LESSONS.md.
# ============================================================
import importlib.util, json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SFX = os.path.join(HERE, "..", "sfx")
FINAL = "vlog_final.mp4"
res = []
def report(name, ok, detail, fix=""):
    res.append(ok); print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}" + ("" if ok or not fix else f"\n        fix: {fix}"))

def load(fn, sr=48000):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", fn, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.float32)

def levels(x, L=480):
    n = len(x) // L
    return 20 * np.log10(np.sqrt((x[:n * L].reshape(n, L) ** 2).mean(1)) + 1e-9)

# ---------- 1 and 2. The pauses ----------
ref = load("work/voice_cut.wav"); fin = load("voice_final.wav")
r = levels(ref); q = r < -45; spans = []; i = 0
while i < len(q):                                     # pauses: 120 ms or more of quiet in the cut voice, edges trimmed
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        if j - i >= 12: spans.append((i + 3, j - 3))
        i = j
    else: i += 1
rf = levels(fin)
pv = np.concatenate([rf[a:b] for a, b in spans if b < len(rf)]) if spans else np.array([-120.0])
med = float(np.median(pv))
report("1 pause floor", med <= -60, f"median {med:.1f} dBFS in {len(spans)} pauses (limit -60)",
       "clean harder before the cut (arnndn mix 1.0 + afftdn), never add a room bed, keep the pause expander in bold_voice.py")
seg = np.concatenate([fin[a * 480:b * 480] for a, b in spans if b * 480 < len(fin)])[: 48000 * 20]
if len(seg) > 4800:
    S = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))); f = np.fft.rfftfreq(len(seg), 1 / 48000)
    m = (f > 40) & (f < 400); band = 20 * np.log10(S[m] + 1e-9); stick = float(band.max() - np.median(band))
    report("2 hum", stick < 25, f"strongest tone {f[m][band.argmax()]:.0f} Hz sticks out {stick:.0f} dB (limit 25)", "a notch at that frequency and its double")
else:
    report("2 hum", True, "pauses too short to measure")

# ---------- 3. Loudness ----------
e = subprocess.run(["ffmpeg", "-i", FINAL, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
summ = e[e.rindex("Summary"):]; I = float(summ[summ.index("I:"):].split()[1]); tp = float(summ[summ.index("Peak:"):].split()[1])
report("3 loudness", -15 <= I <= -13 and tp <= -1.5, f"{I:.1f} LUFS, true peak {tp:.1f} dB (want -15..-13, <= -1.5)", "vlog_mix.py loudness step")

# ---------- 4. Effects he can hear ----------
cues = json.load(open("mix_cues.json")) if os.path.exists("mix_cues.json") else []
quiet = []
vfull = load("voice_final.wav")
for c in cues:
    s = load(os.path.join(SFX, c["file"])); pk = 20 * np.log10(np.abs(s).max() + 1e-9) + c["gain"]
    a = int(max(c["t"] - 0.5, 0) * 48000); b = int((c["t"] + 0.5) * 48000)
    vp = 20 * np.log10(np.abs(vfull[a:b]).max() + 1e-9) if b > a and a < len(vfull) else -60
    if pk < vp - 12: quiet.append(f'{c["t"]:.1f}s {c["file"]} ({pk:.0f} vs voice {vp:.0f})')
report("4 effects audible", len(cues) > 0 and not quiet, f"{len(cues)} effects, {len(quiet)} too quiet" + (": " + "; ".join(quiet[:6]) if quiet else ""),
       "raise those gains in vlog_mix.py (style 'varied')")

# ---------- 5, 6, 7. Picture ----------
spec = importlib.util.spec_from_file_location("vs", "vlog_shots.py"); vs = importlib.util.module_from_spec(spec); spec.loader.exec_module(vs)
SH = sorted(vs.SHOTS, key=lambda x: x["t0"])
dur = lambda fn: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", fn], capture_output=True, text=True).stdout)
short = []
for k, s in enumerate(SH):
    if s["kind"] != "clip": continue
    end = SH[k + 1]["t0"] if k + 1 < len(SH) else vs.LENGTH
    need = s.get("ss", 0) + (end - s["t0"]) * s.get("speed", 1.0)
    if need > dur(s["file"]) - 0.03: short.append(f'{s["t0"]:.1f}s {s["file"]} needs {need:.1f}s')
bd = subprocess.run(["ffmpeg", "-i", FINAL, "-vf", "blackdetect=d=0.1:pix_th=0.06", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
blacks = [l.split("black_start:")[1].split()[0] for l in bd.splitlines() if "black_start" in l]
report("5 no black, no clip runs out", not short and not blacks, f"{len(short)} short shots {short[:4]}, black at {blacks[:6]}",
       "start the clip earlier (ss) or end the shot sooner; motion scenes are padded with a held last frame")
mo = lambda s: s["kind"] == "clip" and s.get("file", "").startswith("motion/")
report("6 opening is real", not mo(SH[0]), f"first shot: {SH[0].get('file')}", "open on a photo or video of him with the students")
nmo = sum(mo(s) for s in SH); pairs = sum(mo(a) and mo(b) for a, b in zip(SH, SH[1:]))
report("7 motion is a spice", nmo * 6 <= len(SH) and pairs == 0, f"{nmo} motion scenes in {len(SH)} shots, {pairs} back to back", "swap some scenes for pictures or video")

# ---------- 8. Length ----------
L = dur(FINAL)
report("8 length", L <= 300, f"{L:.1f} s (limit 300)", "cut asides, never a part of the story")

# ---------- 9. Words ----------
if "--listen" in sys.argv:
    out = subprocess.run([sys.executable, os.path.join(HERE, "12_check_final.py"), FINAL, "work/script.txt"], capture_output=True, text=True,
                         env={**os.environ, "HF_HUB_DISABLE_XET": "1"}).stdout
    tics = int(out.split(" filler")[0].split()[-1]) if " filler" in out else -1
    match = float(out.split("kept words:")[1].split()[0]) if "kept words:" in out else 0
    report("9 words", tics == 0 and match >= 0.88, f"{tics} fillers, match {match:.2f}", "cut the listed tics by time")

print("\nALL PASS" if all(res) else f"\n{res.count(False)} FAIL: fix, rebuild, run again (do not send)")
sys.exit(0 if all(res) else 1)
