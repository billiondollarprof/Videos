# ============================================================
# SOUND EFFECTS, MADE IN CODE
# What : builds a small, soft sound-effect palette as WAV files in this folder.
# Why  : sounds made here belong to us outright. No licence, no credit, no account.
#        The palette follows one rule from Nate Herk's editing playbook (MIT licence):
#        soft taps, dry clicks, paper and air. No laser zaps, no pitch-drop plops.
# Use  : python3 make_sfx.py      (writes the files next to this script)
# Never: never make a sound louder than the voice will sit. Levels are set at mix time.
# ============================================================
import os
import wave

import numpy as np

SR = 48000                                   # samples per second
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(7)               # fixed seed, so every run makes the same sounds


# --- 1. Small helpers ---
def save(name, x):
    """Normalise to a safe peak and write a 16-bit mono WAV."""
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.7
    with wave.open(os.path.join(HERE, name), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def noise(sec):
    return rng.standard_normal(int(sec * SR))


def lowpass(x, cutoff):
    """One-pole low-pass filter (softens a sound by removing high hiss)."""
    a = np.exp(-2 * np.pi * cutoff / SR); y = np.zeros_like(x); s = 0.0
    for i, v in enumerate(x):
        s = (1 - a) * v + a * s; y[i] = s
    return y


def highpass(x, cutoff):
    return x - lowpass(x, cutoff)


def env(n, attack, release):
    """A volume shape: rises over `attack` seconds, then dies away over `release`."""
    t = np.arange(n) / SR
    up = np.clip(t / max(attack, 1e-4), 0, 1)
    down = np.exp(-np.maximum(t - attack, 0) / release)
    return up * down


# --- 2. Air whoosh: for a real movement on screen (the face shrinking, a card sliding) ---
def whoosh(sec=0.55, lo=300, hi=2600):
    x = noise(sec); n = len(x)
    # sweep a soft band of noise upward, then back down, like air passing
    t = np.linspace(0, 1, n)
    centre = lo + (hi - lo) * np.sin(np.pi * t) ** 1.5
    out = np.zeros(n); block = 480
    for i in range(0, n, block):
        seg = x[i:i + block]
        c = centre[i]
        out[i:i + block] = highpass(lowpass(seg, c * 1.4), c * 0.6)
    shape = np.sin(np.pi * t) ** 2          # swell in and out
    return out * shape


# --- 3. Soft tap: a card or label landing ---
def soft_tap():
    n = int(0.12 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 170 * t) * env(n, 0.002, 0.03)
    knock = lowpass(noise(0.12), 1800) * env(n, 0.0005, 0.008)
    return body + 0.5 * knock


# --- 4. Warm tick: a tip or a success, one short tone (not a chime) ---
def warm_tick():
    n = int(0.35 * SR); t = np.arange(n) / SR
    tone = (np.sin(2 * np.pi * 660 * t) + 0.35 * np.sin(2 * np.pi * 990 * t)) * env(n, 0.004, 0.09)
    tap = 0.25 * soft_tap()                  # a small tap under the tone gives it a start
    tap = np.pad(tap, (0, n - len(tap)))     # make the tap as long as the tone
    return tone + tap


# --- 5. Camera shutter: two mechanical clicks (curtain open, curtain close) ---
def shutter():
    n = int(0.22 * SR); x = np.zeros(n)
    def clack(at, bright, level):
        m = int(0.03 * SR); s = int(at * SR)
        c = highpass(noise(0.03), bright) * env(m, 0.0003, 0.004)
        c += 0.6 * np.sin(2 * np.pi * 2300 * np.arange(m) / SR) * env(m, 0.0002, 0.003)
        x[s:s + m] += level * c
    clack(0.000, 1500, 1.0)                  # first curtain
    clack(0.075, 1100, 0.8)                  # second curtain, a little duller
    thump = np.sin(2 * np.pi * 95 * np.arange(n) / SR) * env(n, 0.001, 0.02)
    return x + 0.25 * thump


# --- 6. Paper: a quick page flick, for a list or a document appearing ---
def paper():
    x = highpass(noise(0.18), 2500); n = len(x)
    grain = (rng.random(n) < 0.02) * rng.standard_normal(n) * 3     # little crackles
    return (x * 0.5 + grain) * env(n, 0.01, 0.05)


# --- 7. Pops: for a picture that appears or goes away in a voiceover video (no face on camera) ---
# A pop is a short sine that starts high and falls fast, with a tiny click on top: a soft bubble.
def pop(f_start=260, f_end=820, glide=0.012, sec=0.2, tail=0.045):
    """A bubble pop: a round tone that rises fast then dies, a soft thump under it and a tiny click.
    Loud enough to hear over speech once mixed at about -4 dB (his note, 2026-11-07: "I can't hear any pop")."""
    n = int(sec * SR); t = np.arange(n) / SR
    f = f_end + (f_start - f_end) * np.exp(-t / glide)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.0015, tail)
    thump = np.sin(2 * np.pi * 110 * t) * env(n, 0.001, 0.05) * 0.5
    click = lowpass(noise(sec), 6000) * env(n, 0.0002, 0.003) * 0.35
    return body + thump + click

def swipe():
    # a very short breath of air, so the pop has a little movement around it
    x = highpass(lowpass(noise(0.2), 4200), 900); n = len(x)
    return x * np.sin(np.pi * np.linspace(0, 1, n)) ** 2


# --- 7b. Snap: the short bright transition sound of his reference shorts (measured 2026-12-02 on "what's going
#     on with furniture" and "Great editing 01": 0.1 to 0.2 s long, energy centred near 7 kHz, instant attack).
#     Ours: a 0.14 s burst of air band-passed around 5 to 9 kHz, a 2 ms attack, a fast decay, plus a tiny low knock
#     for weight. Used when a photo drops into a stack and when a full-screen clip or picture cuts in.
def snap(sec=0.14):
    x = highpass(lowpass(noise(sec), 9000), 5000); n = len(x)
    knock = np.sin(2 * np.pi * 150 * np.arange(n) / SR) * env(n, 0.001, 0.012) * 0.35
    return x * env(n, 0.002, 0.035) + knock


# --- 7c. School vlog v4 (his note 2026-12-04: "different areas need different effects... some areas need some pom-pom
#     effect... where multiple pictures show, a shorter sound... some places need a zoom sound... a more dramatic entry") ---
def zoom_in(sec=0.6):
    """Air that rises in pitch and swells to the end: the picture pushing in."""
    x = noise(sec); n = len(x); t = np.linspace(0, 1, n); out = np.zeros(n); block = 480
    for i in range(0, n, block):
        c = 400 + 4200 * t[i] ** 1.6
        out[i:i + block] = highpass(lowpass(x[i:i + block], c * 1.5), c * 0.5)
    tone = np.sin(2 * np.pi * np.cumsum(180 + 520 * t ** 1.5) / SR) * 0.12
    shape = t ** 1.8 * (1 - np.clip((t - 0.92) / 0.08, 0, 1))
    return (out + tone) * shape

def hit_soft(sec=0.7):
    """The "pom": a deep, round hit for a line that lands. A low tone easing from 95 to 62 Hz, a short felt knock on top."""
    n = int(sec * SR); t = np.arange(n) / SR
    f = 62 + 33 * np.exp(-t / 0.06)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.22)
    knock = lowpass(noise(sec), 900) * env(n, 0.001, 0.02) * 0.6
    return body + knock

def tick_short():
    """A short dry tick for pictures coming one after another: 40 ms, bright, no tail."""
    n = int(0.05 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1750 * t) * env(n, 0.0005, 0.008) + highpass(noise(0.05), 3000) * env(n, 0.0003, 0.004) * 0.5)

def riser(sec=1.4):
    """The dramatic entry: air and a soft tone rising for 1.4 s into the first picture."""
    x = noise(sec); n = len(x); t = np.linspace(0, 1, n); out = np.zeros(n); block = 480
    for i in range(0, n, block):
        c = 250 + 5000 * t[i] ** 2
        out[i:i + block] = highpass(lowpass(x[i:i + block], c * 1.4), c * 0.6)
    tone = np.sin(2 * np.pi * np.cumsum(110 + 330 * t ** 2) / SR) * 0.25
    return (out + tone) * t ** 2.2


# --- 8. Make them all ---
if __name__ == "__main__":
    save("whoosh-air.wav", whoosh())
    save("whoosh-air-short.wav", whoosh(0.32, 500, 3200))
    save("tap-soft.wav", soft_tap())
    save("tick-warm.wav", warm_tick())
    save("camera-shutter.wav", shutter())
    save("paper-flick.wav", paper())
    save("pop-soft.wav", pop())                       # a picture arrives
    save("pop-low.wav", pop(190, 520, 0.012, 0.22, 0.06))      # the picture goes, back to the post
    save("swipe-soft.wav", swipe())
    save("snap-short.wav", snap())                    # photo drop / clip cut-in (business video 1)
    save("zoom-in.wav", zoom_in())                    # a picture pushes in (school vlog v4)
    save("hit-soft.wav", hit_soft())                  # the "pom" for a line that lands
    save("tick-short.wav", tick_short())              # pictures one after another
    save("riser.wav", riser())                        # the opening entry
    print("made:", sorted(f for f in os.listdir(HERE) if f.endswith(".wav")))
