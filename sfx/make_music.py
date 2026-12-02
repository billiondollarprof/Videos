# ============================================================
# MAKE MUSIC (his note, 2026-12-02: TikTok's saved music sometimes fails; build a folder of background music for his videos)
# What : builds three original, loop-friendly background tracks from synthesised sounds (soft pads, plucks, a gentle
#        beat). We wrote every note, so there is no licence to check and nothing can be muted or claimed.
#        Tracks: calm_focus (slow, warm, for talking over), light_groove (a little pulse, for business and tips),
#        bright_lift (open, hopeful, for endings and wins).
# Use  : python3 sfx/make_music.py out_dir        -> out_dir/<name>.mp3 (90 s each, about 1 MB, made to sit UNDER a voice)
# Never: never louder than about -30 LUFS (a bed, not the star); no copied melodies.
# ============================================================
import sys, os, subprocess, numpy as np
SR = 44100; rng = np.random.default_rng(7)
def midi(n): return 440 * 2 ** ((n - 69) / 12)
def env(n, a, r, sr=SR):
    t = np.arange(n) / sr; e = np.minimum(1, t / a) * np.exp(-t / r); return e
def tone(f, dur, a=0.01, r=0.5, harm=(1, .5, .25, .12), det=0.0):
    n = int(dur * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k, h in enumerate(harm, 1): y += h * np.sin(2 * np.pi * f * k * t + k) + h * 0.6 * np.sin(2 * np.pi * f * (1 + det) * k * t)
    return y * env(n, a, r)
def pad(f, dur): 
    n = int(dur * SR); t = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * (1 + d) * t) for d in (-0.003, 0, 0.004)) + 0.4 * np.sin(2 * np.pi * f * 2 * t)
    e = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.5); return y * e * 0.25
def kick(): 
    n = int(0.35 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (45 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 9)
def hat(): 
    n = int(0.06 * SR); x = rng.normal(0, 1, n); x = np.diff(x, prepend=0); return x * np.exp(-np.arange(n) / SR * 70) * 0.25
def lowpass(x, c): 
    a = np.exp(-2 * np.pi * c / SR); y = np.zeros_like(x); s = 0
    for i, v in enumerate(x): s = a * s + (1 - a) * v; y[i] = s
    return y
def build(name, bpm, prog, root, beat, pluck_pat, bars=None, seconds=90):
    spb = 60 / bpm; bar = 4 * spb; nb = int(seconds / bar) + 1; n = int(nb * bar * SR) + SR * 3
    out = np.zeros(n)
    def put(x, t):
        i = int(t * SR); out[i:i + len(x)] += x[:max(0, n - i)] if i + len(x) <= n else x[:n - i]
    for b in range(nb):
        ch = prog[b % len(prog)]; t0 = b * bar
        for k, off in enumerate(ch): put(pad(midi(root + off), bar + 1.0), t0)
        put(tone(midi(root + ch[0] - 12), bar, 0.02, 1.2, (1, .3)) * 0.5, t0)                 # bass note
        for s_, step in enumerate(pluck_pat):
            if step is None: continue
            put(tone(midi(root + 12 + ch[step % len(ch)]), 0.9, 0.005, 0.25, (1, .4, .15)) * 0.22, t0 + s_ * spb / 2)
        if beat:
            for q in range(4):
                if q in (0, 2): put(kick() * 0.5, t0 + q * spb)
                put(hat(), t0 + q * spb + spb / 2)
    y = out[:int(seconds * SR)]
    y = lowpass(y, 5500)                                              # soft, warm: nothing sharp to fight his voice
    fade = int(2 * SR); y[:fade] *= np.linspace(0, 1, fade); y[-fade:] *= np.linspace(1, 0, fade)
    y = y / (np.abs(y).max() + 1e-9) * 0.5
    return y.astype(np.float32)
TRACKS = {
    'calm_focus':   dict(bpm=72, root=57, prog=[[0, 4, 7], [-3, 4, 9], [-5, 2, 7], [-7, 0, 5]], beat=False, pluck_pat=[0, None, 1, None, 2, None, 1, None]),
    'light_groove': dict(bpm=96, root=55, prog=[[0, 3, 7], [-4, 0, 3], [-2, 2, 5], [-5, 0, 4]], beat=True,  pluck_pat=[0, None, 2, 1, None, 2, 1, None]),
    'bright_lift':  dict(bpm=84, root=60, prog=[[0, 4, 7], [5, 9, 12], [-3, 0, 4], [-5, -1, 2]], beat=True, pluck_pat=[2, 1, 0, None, 2, 1, 0, 2]),
}
if __name__ == '__main__':
    od = sys.argv[1]; os.makedirs(od, exist_ok=True)
    for name, kw in TRACKS.items():
        y = build(name, **kw); wav = os.path.join(od, name + '.wav')
        import wave; w = wave.open(wav, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-af', 'loudnorm=I=-26:TP=-3', '-b:a', '96k', os.path.join(od, name + '.mp3')], check=True); os.remove(wav)
        print('wrote', name)
