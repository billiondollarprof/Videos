# ============================================================
# VLOG MIX: voice + a clip's own sound + soft effects, loudness for the platforms, and the final MP4
# What : - the clip sound(s) in vlog_shots.py SOUND_CLIPS play in the gap left in the voice (cleaned, levelled)
#        - effects follow a visible action: a soft air whoosh when a phone or TV arrives, a soft tap on each
#          tap ring, a camera shutter on a flash, shutter and a warm tick on the last shot. NOTHING on a caption
#          (his note, 2026-11-26: the caption pop distracted him)
#        - music only if he gives music.wav and asks (--music)
#        - two-pass loudnorm to -14 LUFS, true peak under -1.5 dB, measured on the AAC file
#        - the picture is NOT re-encoded: the finished pieces are joined, so the audio is simply added
# In   : voice_final.wav, video_silent.mp4, vlog_shots.py   Out: vlog_final.mp4
# Never: never change the voice itself. His voice is always the loudest thing.
# ============================================================
import importlib.util, json, os, subprocess, sys
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sfx") + "/"
spec = importlib.util.spec_from_file_location("vlog_shots", "vlog_shots.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
SH = sorted(m.SHOTS, key=lambda x: x["t0"]); LENGTH = m.LENGTH
DEVICE = ("phone", "phonevid", "tv", "screen", "wide")

# --- 1. Cues: (time, file, gain in dB) ---
STYLE = getattr(m, "SFX_STYLE", "soft")             # "snap": business video 1 (his note 2026-12-02: no flash, the references' short snap)
cues = [] if STYLE in ("snap", "shutter", "varied", "mixed", "calm") else [(0.10, S + "camera-shutter.wav", -17)]
for i, sh in enumerate(SH):
    if STYLE == "calm":
        # Thanksgiving v2 (his note 2026-12-08: "too many sounds... a pew pew sound is a distraction. Only leave the one that
        # transitions to images and the sound when you are showing motion graphics"). TWO sounds only, nothing else:
        #   a picture or an app screen comes in -> the camera shutter, soft (-9)
        #   a motion graphic comes in            -> the long air whoosh (-9)
        # No hook hit, no riser, no zoom sound, no pops, no snaps, no hits on caption words, nothing on face shots.
        mo_ = lambda x: x["kind"] == "clip" and x.get("file", "").startswith("motion/")
        face_ = lambda x: x["kind"] == "clip" and "face_cut" in x.get("file", "")
        if i == 0 or face_(sh): continue
        if mo_(sh): cues.append((sh["t0"] + 0.02, S + "whoosh-air.wav", -9))
        elif not face_(SH[i - 1]) and not mo_(SH[i - 1]) and SH[i - 1]["kind"] == sh["kind"]: continue   # a second picture in a row: no sound
        else: cues.append((sh["t0"], S + "camera-shutter.wav", -9))
        continue
    if STYLE == "mixed":
        # school vlog v4 (his note 2026-12-04: "the sound is mostly one sound effect, only the whoosh... I want the shutter
        # loud... different areas need different effects"). The sound follows what the PICTURE does:
        #   a picture lands          -> camera shutter, loud (-3); with a flash also the short snap
        #   pictures one after another -> a short tick and a soft swipe (not a shutter each time)
        #   real video slides in     -> short whoosh and soft swipe in turn; one that starts zoomed in -> the zoom sound
        #   a motion scene comes in  -> the long air whoosh; the ending lands on the warm tick
        #   a word pops up (kicker)  -> a pop
        #   a line that lands (the big caption words) -> the deep "pom" hit
        #   the opening after the hook -> a riser through the breath, the hit as the picture lands (no flash)
        mo_ = lambda x: x["kind"] == "clip" and x.get("file", "").startswith("motion/")
        t0 = sh["t0"]
        if i == 0:
            cues.append((0.0, S + "hit-soft.wav", -9))                  # the hook starts on a low hit
        elif sh.get("entry"):
            cues.append((t0 - 1.25, S + "riser.wav", -4)); cues.append((t0, S + "hit-soft.wav", -5))
        elif mo_(sh):
            cues.append((t0 + 0.02, S + "whoosh-air.wav", -7))
            if sh["file"].endswith("m_Ending.mp4"): cues.append((t0 + 2.95, S + "tick-warm.wav", -6))
        elif sh["kind"] == "photo":
            if SH[i - 1]["kind"] == "photo" and not sh.get("flash"):
                cues.append((t0, S + "tick-short.wav", -6)); cues.append((t0 + 0.01, S + "swipe-soft.wav", -5))
            else:
                cues.append((t0, S + "camera-shutter.wav", -3))
        else:
            if sh.get("z0", 1.0) >= 1.1:
                cues.append((t0 - 0.55, S + "zoom-in.wav", -8))
            else:
                nclip = sum(1 for x in SH[:i] if x["kind"] == "clip" and not mo_(x))
                cues.append((t0 - 0.04, S + ("whoosh-air-short.wav" if nclip % 2 == 0 else "swipe-soft.wav"), -7 if nclip % 2 == 0 else -4))
        if sh.get("flash"): cues.append((t0 + 0.01, S + "snap-short.wav", -7))
        if sh.get("kicker"): cues.append((t0 + sh.get("kt", 0.3), S + "pop-soft.wav", -6))
        continue
    if STYLE == "varied":
        # school vlog v2 (his note 2026-12-03: "I didn't really hear the sound effects"): every change of picture gets a sound he can HEAR,
        # chosen by what moves: a motion scene sweeps in (air whoosh), a photo lands (camera shutter, or a soft swipe on every other photo
        # so it never repeats), real video slides in (short whoosh), a flash adds the sharp snap, the last scene lands on a warm tick.
        mo_ = lambda x: x["kind"] == "clip" and x.get("file", "").startswith("motion/")
        if i == 0: continue                                         # the first frame: no sound before his first word
        if mo_(sh):
            cues.append((sh["t0"] + 0.02, S + "whoosh-air.wav", -8))
            if sh["file"].endswith("m_Ending.mp4"): cues.append((sh["t0"] + 2.95, S + "tick-warm.wav", -7))
        elif sh["kind"] == "photo":
            nphoto = sum(1 for x in SH[:i] if x["kind"] == "photo")
            cues.append((sh["t0"], S + ("camera-shutter.wav" if nphoto % 2 == 0 or sh.get("flash") else "swipe-soft.wav"), -6 if sh.get("flash") else -8))
        else:
            cues.append((sh["t0"] - 0.04, S + "whoosh-air-short.wav", -8))
        if sh.get("flash"): cues.append((sh["t0"] + 0.01, S + "snap-short.wav", -9))
        continue
    if STYLE in ("snap", "shutter"):
        # "shutter" (his note on business v1: the snap sounded "ta-ta-ta"; use the real camera shutter): a shutter when
        # an insert cuts in and when a photo drops on a stack, a little louder on a flash
        snd = S + ("snap-short.wav" if STYLE == "snap" else "camera-shutter.wav")
        face = lambda x: x["kind"] == "clip" and x.get("file", "").endswith("face_cut.mp4")
        if not face(sh) and (i == 0 or face(SH[i - 1]) or SH[i - 1]["kind"] != sh["kind"]): cues.append((sh["t0"], snd, -12 if sh.get("flash") else -15))
        for _, ti in sh.get("photos", [])[1:]: cues.append((ti, snd, -16))
        continue
    prev = SH[i - 1]["kind"] if i else None
    if sh["kind"] in DEVICE and prev not in DEVICE: cues.append((sh["t0"] + 0.02, S + "whoosh-air-short.wav", -21))
    if sh.get("flash") and i: cues.append((sh["t0"] + 0.05, S + "camera-shutter.wav", -19))
    for _, ti, tap in sh.get("screens", []):
        if tap: cues.append((ti - 0.30, S + "tap-soft.wav", -14))
if STYLE not in ("snap", "shutter", "varied", "mixed", "calm"): cues += [(SH[-1]["t0"] + 0.6, S + "tick-warm.wav", -15)]

if STYLE == "mixed":                                  # the deep hit on each line that lands (the big caption words)
    for ci in getattr(m, "CAPTION_KEYS", {}): cues.append((m.CAPS[ci]["s"] - 0.02, S + "hit-soft.wav", -8))
# --- 2. The clip sounds, cleaned and levelled ---
inp = ["-i", "voice_final.wav"]; f = []; n_in = 1                 # n_in = how many inputs are listed so far (input 0 is the voice)
for i, c in enumerate(m.SOUND_CLIPS):
    inp += ["-ss", str(c["ss"]), "-t", str(c["dur"]), "-i", c["file"]]
    f.append(f"[{n_in}]aresample=48000,aformat=channel_layouts=stereo,highpass=f=100,afftdn=nr=10:nf=-45,volume={c['gain']}dB,"
             f"afade=t=in:d=0.04,afade=t=out:st={c['dur'] - 0.08}:d=0.08,adelay={int(c['t'] * 1000)}:all=1[k{i}]")
    n_in += 1
nk = len(m.SOUND_CLIPS)
base = n_in
for i, (t, p, g) in enumerate(cues):
    inp += ["-i", p]; f.append(f"[{i + base}]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(t * 1000)}:all=1[c{i}]")
f.append("[0]aresample=48000,aformat=channel_layouts=stereo[v]")
labels = "".join(f"[k{i}]" for i in range(nk)) + "".join(f"[c{i}]" for i in range(len(cues)))
f.append(f"[v]{labels}amix=inputs={1 + nk + len(cues)}:normalize=0:duration=longest[m]")
json.dump([dict(t=round(t, 3), file=os.path.basename(p), gain=g) for t, p, g in cues], open("mix_cues.json", "w"), indent=0)   # read by 17_quality_check.py
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(f), "-map", "[m]", "-t", str(LENGTH), "mix.wav"], check=True)

# --- 3. Loudness: hold the voice's few loud peaks down softly, measure, add the exact gain to reach -14 LUFS, then a last limiter at -1.5 dB ---
LIM = "alimiter=limit=0.5:attack=3:release=90:level=disabled"
r = subprocess.run(["ffmpeg", "-i", "mix.wav", "-af", LIM + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(r[r.rindex("I:"):].split()[1])
gain = -13.1 - I                                   # aims a little above -14: the encoder and the last limiter take about 0.4 dB
lim_out = 0.78
for attempt in range(3):                                # the AAC encoder can add a little peak: tighten the last limiter until the true peak is under -1.5 dB
    af = f"{LIM},volume={gain:.2f}dB,alimiter=limit={lim_out:.2f}:attack=2:release=60:level=disabled,aresample=48000"
    print(f"measured {I:.1f} LUFS, gain {gain:+.2f} dB, last limiter {lim_out:.2f}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_silent.mp4", "-i", "mix.wav", "-af", af, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "vlog_final.mp4"], check=True)
    r = subprocess.run(["ffmpeg", "-i", "vlog_final.mp4", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    summary = r[r.rindex("Summary"):]
    tp = float(summary[summary.index("Peak:"):].split()[1])
    if tp <= -1.5: break
    lim_out -= 0.06
print(summary)
