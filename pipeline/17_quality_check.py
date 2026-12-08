# ============================================================
# 17 QUALITY CHECK: the gate a video must pass before Anthony sees it (skill: quality-loop)
# What : measures the finished vlog and prints PASS or FAIL for each check, with the reason and the fix:
#          SOUND  1. pause floor: the voice between words is quiet (median under -60 dBFS)   (his note 2026-12-03: "background noise")
#                 1b. noise INSIDE the talk: the short gaps between words sit at least 50 dB under the speech
#                     (v2 was 39: his note on v2 "still background noises... not very clear")
#                 13. the finishing never lifts the hiss band (5 to 12 kHz) more than 3 dB against his voice (v3: 18 dB)
#                 2. no hum: no tone sticking out of the pauses' spectrum (40 to 400 Hz)
#                 3. loudness -15 to -13 LUFS, true peak at or under -1.5 dB, measured on the delivered file
#                 4. effects he can HEAR: every effect's peak sits within 12 dB of the voice around it   (his note 2026-12-03)
#                 14. a mix of effects: 6 or more kinds, none over 35 percent, 3 or more shutters   (his note on v3)
#          WORDS  15. no caption spelling fix that changes a word Whisper heard twice   (his note on v3: "organic")
#          PICTURE 5. no black frames, no shot whose clip or scene runs out before the shot ends
#                  6. the first shot is a real picture or video of him, not a motion graphic   (his note 2026-12-03)
#                  7. motion graphics are a spice: at most 1 in 6 shots, never two in a row
#          CUT    10. no clipped start or end: the source is quiet just outside every cut, or the cut sits in a dip under -50 dB   (his note on v2: "the beginning
#                     of the sentence did not come out")
#                 11. even level: the voice's loudness over 3 s windows stays within 4 LU (loudness units) of its median
#                 12. even pace: no sentence plays clearly slower than the rest (syllables per second, under 80 percent of the median)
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

# Thanksgiving v2 (his note 2026-12-08: "the original sound was better", "not rushed", "too many sounds"): a project can say
# in work/keep.py VOICE_AS_RECORDED=True (no cleaning: checks 1, 1b and 13 only report) and PACE=False (his natural speed:
# check 12 only reports, and writes no pace_fix). SFX_STYLE "calm" in vlog_shots.py: check 14 wants the two sounds only.
_K = {}
if os.path.exists("work/keep.py"): exec(open("work/keep.py").read(), _K)
RAW = bool(_K.get("VOICE_AS_RECORDED")); CALM_PACE = _K.get("PACE", True) is False
CALM_SFX = os.path.exists("vlog_shots.py") and 'SFX_STYLE = "calm"' in open("vlog_shots.py").read()
def report_raw(name, ok, detail, fix=""):
    report(name, ok or RAW, detail + (" (his recorded sound, not cleaned: report only)" if RAW and not ok else ""), fix)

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
report_raw("1 pause floor", med <= -60, f"median {med:.1f} dBFS in {len(spans)} pauses (limit -60)",
       "clean harder before the cut (arnndn mix 1.0 + afftdn), never add a room bed, keep the pause expander in bold_voice.py")
seg = np.concatenate([fin[a * 480:b * 480] for a, b in spans if b * 480 < len(fin)])[: 48000 * 20]
if len(seg) > 4800:
    S = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))); f = np.fft.rfftfreq(len(seg), 1 / 48000)
    m = (f > 40) & (f < 400); band = 20 * np.log10(S[m] + 1e-9); stick = float(band.max() - np.median(band))
    report("2 hum", stick < 25, f"strongest tone {f[m][band.argmax()]:.0f} Hz sticks out {stick:.0f} dB (limit 25)", "a notch at that frequency and its double")
else:
    report("2 hum", True, "pauses too short to measure")

# ---------- 1b. Noise inside the talk (the short gaps between words and syllables) ----------
# Measured on the school vlog: v2 (the one he said still had background noise) sat 39 dB under the speech here,
# v3 after DeepFilterNet 57 dB. (A first version ran DeepFilterNet over the final voice and called what it removed
# "noise"; it scored the cleaner voice WORSE, because it also counts the EQ and compression, so it was dropped.)
sp_ = rf > rf.max() - 30; K = 25
left = np.convolve(sp_, np.r_[np.zeros(K), np.ones(K)], "same") > 0    # speech in the 0.25 s before
right = np.convolve(sp_, np.r_[np.ones(K), np.zeros(K)], "same") > 0   # and in the 0.25 s after
gap = (~sp_) & left & right
rel = float(np.median(rf[gap]) - np.median(rf[sp_])) if gap.any() else -99.0
report_raw("1b noise inside the talk", rel <= -50, f"short gaps sit {-rel:.1f} dB under the speech (want at least 50)",
       "clean the raw voice with 04d_deepfilter.py (not RNNoise), never add a room bed, keep the pause expander")

# ---------- 13. The finishing never lifts the hiss ----------
# His note on v3 (2026-12-04): "background noise still... it made the sound even worse". The finishing compressors had
# lifted the 5 to 12 kHz band 18 dB against his voice. Here: the gap between his voice band (300 Hz to 3 kHz) and the
# hiss band during speech, in the cut voice and in the final voice. The final may lose at most 3 dB of that gap.
def hiss_gap(x):
    x = x[:48000 * 120]; N = 4096; f = np.fft.rfftfreq(N, 1 / 48000)
    fr = np.array([np.abs(np.fft.rfft(x[i:i + N] * np.hanning(N))) ** 2 for i in range(0, len(x) - N, N // 2)])
    lv = 10 * np.log10(fr.sum(1) + 1e-12); S = fr[lv > np.percentile(lv, 60)].mean(0)
    band = lambda lo, hi: 10 * np.log10(S[(f > lo) & (f < hi)].mean())
    return band(300, 3000) - band(5000, 12000)
g_cut, g_fin = hiss_gap(ref), hiss_gap(fin)
report_raw("13 hiss not lifted", g_cut - g_fin <= 3, f"hiss band {g_fin:.1f} dB under the voice (cut voice {g_cut:.1f}; may lose at most 3)",
       "gentler compression in bold_voice.py (slow attack), or a high shelf after it; never fast heavy compression")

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

# ---------- 14. A mix of effects, not one sound ----------
# His note on v3 (2026-12-04): "the sound is mostly one sound effect, only the whoosh... no shutter sound".
from collections import Counter
cnt = Counter(c["file"] for c in cues); top_f, top_n = cnt.most_common(1)[0] if cnt else ("none", 0)
ok14 = len(cnt) >= 6 and top_n <= 0.35 * max(len(cues), 1) and cnt.get("camera-shutter.wav", 0) >= 3
if CALM_SFX: ok14 = bool(cues) and set(cnt) <= {"camera-shutter.wav", "whoosh-air.wav"}   # calm: pictures and motion graphics only
report("14 effects mixed", ok14, f"{len(cnt)} different sounds; most used {top_f} {top_n} of {len(cues)}; shutters {cnt.get('camera-shutter.wav', 0)}"
       " (want 6 or more kinds, none over 35 percent, 3 or more shutters)", "vlog_mix.py style 'mixed': the sound follows what the picture does")

# ---------- 15. Caption words he said ----------
# His note on v3: the caption said "understanding" where he said "organic" (a wrong spelling fix of mine).
rv = json.load(open("work/caption_review.json")) if os.path.exists("work/caption_review.json") else []
report("15 caption fixes heard", not rv, f"{len(rv)} caption fixes change a word that Whisper heard twice" + (": " + "; ".join(f'{r["heard"]} -> {r["caption"]}' for r in rv[:6]) if rv else ""),
       "listen to that word; if the fix is right add it to FIX_OK in make_caps.py, else correct FIX")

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

# ---------- 10. Clipped starts and ends ----------
if os.path.exists("work/edl.json"):
    E = json.load(open("work/edl.json")); src_name = "face48k_df.wav" if os.path.exists("face48k_df.wav") else "face48k_polish.wav"
    srcv = load(src_name); ls = levels(srcv, 240)                       # 5 ms steps
    bad = []
    # Thanksgiving (2026-12-08): edges cut by exact time inside words he runs together (keep.py CUTS) and joins listed in
    # keep.py EARS (source times) were each PROVEN by large-v3 and medium reading the joined pieces (skill cut-plan 4b). Skip them.
    K = {}
    if os.path.exists("work/keep.py"): exec(open("work/keep.py").read(), K)
    proven = [t for c in K.get("CUTS", []) for t in c] + list(K.get("EARS", []))
    near = lambda t: any(abs(t - p) < 0.03 for p in proven)
    for it in E["items"]:
        if it.get("type") != "room": continue
        a = int(it["s"] * 200); b = int(it["e"] * 200)
        if near(it["s"]): a = -1
        if near(it["e"]): b = -1
        # clipped = sound goes on across the cut: loud in the 30 ms outside AND the cut itself is not in a dip.
        # (Where he runs straight into a removed retake there is no quiet, only a dip under -50 dB: a cut there is right.)
        before = ls[max(a - 6, 0):a] if a >= 0 else []; after = ls[b:b + 6] if b >= 0 else []
        at_a = ls[max(a - 1, 0):a + 1].max() if a >= 0 else -99; at_b = ls[max(b - 1, 0):b + 1].max() if b >= 0 else -99
        if a >= 0 and len(before) and before.max() > -45 and at_a > -50: bad.append(f'start {it["t0"]:.1f}s ({at_a:.0f} dB at the cut)')
        if b >= 0 and len(after) and after.max() > -45 and at_b > -50: bad.append(f'end {it["t1"]:.1f}s ({at_b:.0f} dB at the cut)')
    report("10 no clipped words", not bad, f"{len(bad)} cut edges inside sound" + (": " + ", ".join(bad[:8]) if bad else ""),
           "move that edge to real quiet (edl.py quiet_edge) or keep the whole phrase")

# ---------- 11. Even level ----------
st_ = levels(fin, 48000 * 3)                                            # 3 s windows
talk = st_[st_ > -40]; dev = np.abs(talk - np.median(talk)) if len(talk) else np.array([0])
wins = [f"{k * 3}s ({v:+.1f})" for k, v in enumerate(st_ - np.median(talk)) if st_[k] > -40 and abs(v) > 4]
report("11 even level", not wins, f"{len(wins)} of {len(talk)} windows more than 4 LU off" + (": " + ", ".join(wins[:6]) if wins else ""),
       "compression in bold_voice.py, or a quiet take: raise that stretch")

# ---------- 12. Even pace ----------
caps = json.load(open("caps_raw.json"))
sys.path.insert(0, HERE); from pace import syl                  # the same counter edl.py uses
sents, cur = [], []
for c in caps:
    cur.append(c)
    if c["w"].rstrip().endswith((".", "?", "!")): sents.append(cur); cur = []
if cur: sents.append(cur)
rates = [(s_[0]["s"], sum(syl(c["w"]) for c in s_) / max(sum(c["e"] - c["s"] for c in s_), 0.3), " ".join(c["w"] for c in s_[:6])) for s_ in sents if len(s_) >= 5]
src_of = {s_[0]["s"]: [c.get("i") for c in s_ if c.get("i") is not None] for s_ in sents}
mid_of = {s_[0]["s"]: s_[len(s_) // 2]["s"] for s_ in sents}      # the speed is read at the MIDDLE of a sentence (its first caption word can sit in the piece before)
medr = float(np.median([r for _, r, _ in rates]))
# the speed each sentence plays at (from the edit list): his ceiling is 1.3 (his note on v2: "some places need 1.3").
# A sentence at 1.3 that still reads slow is an emphatic line (a punchline, the last line): listed for the listening pass,
# never pushed past his number. A slow sentence under 1.3 is a FAIL.
TOP = 1.3; E12 = json.load(open("work/edl.json")) if os.path.exists("work/edl.json") else {"items": []}
def speed_at_t(t):
    for it in E12["items"]:
        if it.get("type") == "room" and it["t0"] <= t + 0.3 < it["t1"]: return it["speed"]
    return None
slow = [(t, r, w, speed_at_t(mid_of.get(t, t))) for t, r, w in rates if r < 0.8 * medr]
fail = [f"{t:.0f}s '{w}' ({r / medr:.0%} at {sp})" for t, r, w, sp in slow if sp is None or sp < TOP - 1e-6]
top = [f"{t:.0f}s '{w}' ({r / medr:.0%})" for t, r, w, sp in slow if sp is not None and sp >= TOP - 1e-6]
# the loop: write the slow sentences' source word numbers, one step faster, for edl.py to read on the next build
# (Whisper times a word differently on the raw take and on the cut, so the raw-take rule in edl.py can miss one)
if CALM_PACE: fail, top = [], []                    # his natural speed: report only
if fail:
    pf = json.load(open("work/pace_fix.json")) if os.path.exists("work/pace_fix.json") else {}
    for t, r, w, sp in slow:
        if sp is not None and sp < TOP - 1e-6:
            for i in src_of.get(t, []): pf[str(i)] = TOP          # his words: "where I am slow, 1.3" (a +0.05 step was still slow next round)
    json.dump(pf, open("work/pace_fix.json", "w"))
report("12 even pace", not fail, f"median {medr:.1f} syllables/s, {len(fail)} slow sentences under 1.3" + (": " + "; ".join(fail[:5]) if fail else "")
       + (f"; at his top speed 1.3, LISTEN to these: " + "; ".join(top) if top else ""),
       "written to work/pace_fix.json: run edl.py, cut_voice.py, bold_voice.py again (it reads that file)")

# ---------- 8. Length ----------
L = dur(FINAL)
report("8 length", L <= 300, f"{L:.1f} s (limit 300)", "cut asides, never a part of the story")

# ---------- 9. Words ----------
if "--listen" in sys.argv:
    out = subprocess.run([sys.executable, os.path.join(HERE, "12_check_final.py"), FINAL, "work/script.txt"], capture_output=True, text=True,
                         env={**os.environ, "HF_HUB_DISABLE_XET": "1"}).stdout
    tics = int(out.split(" filler")[0].split()[-1]) if " filler" in out else -1
    # a flagged "filler" that is PROVEN to be Whisper mishearing a kept word (the raw sound checked, with the large model)
    # is listed in work/heard_ok.json as {"t": seconds, "heard": "yeah", "is": "Today", "proof": "..."}; nothing else is excused.
    # (school vlog v4: "Today I went back" heard as "So yeah, I went back"; the recording is silent until "Today")
    ok_ = json.load(open("work/heard_ok.json")) if os.path.exists("work/heard_ok.json") else []
    import re as _re
    for l in out.splitlines():
        mt = _re.match(r"\s*([0-9.]+)s (?:tic|sound)\s.*\[(.*?)\]", l)   # v2: also a kept "sound" word he wrote in his own transcript ("Ah, man")
        if mt and any(abs(float(mt.group(1)) - h["t"]) < 1.0 and h["heard"].lower() in mt.group(2).lower() for h in ok_): tics -= 1
    match = float(out.split("kept words:")[1].split()[0]) if "kept words:" in out else 0
    where = [l.strip() for l in out.splitlines() if l.strip()[:1].isdigit() or "tic" in l.lower() or "filler" in l.lower()][:8]
    report("9 words", tics == 0 and match >= 0.88, f"{tics} fillers, match {match:.2f}" + ("" if tics == 0 else ": " + " | ".join(where)),
           "cut the listed tics by time")

print("\nALL PASS" if all(res) else f"\n{res.count(False)} FAIL: fix, rebuild, run again (do not send)")
sys.exit(0 if all(res) else 1)
