---
name: sound-mix
description: Clean the voice, place sound effects on visible actions, mix, set loudness for TikTok and Shorts, add the camera flash, and make the final MP4. Use after the silent render, or when Anthony gives a note about sound.
---

# Sound

## FIRST: ask what the recording needs (Thanksgiving v1, 2026-12-08: "the original sound was better")
On a good clip-mic recording in a quiet room he prefers his sound AS RECORDED: no DeepFilterNet, no finishing chain.
Cut it with 40 ms joins (`VOICE=face48k_raw.wav` for `cut_voice.py`), set `VOICE_AS_RECORDED=True` in `keep.py`, and let
the mix only set the loudness. **Never clip on the way in** (Thanksgiving v2: his "background noise" was OUR clipping):
a phone's AAC sound can peak far above full scale; `04b_clean_voice.py` now lowers it to -1 dB peak before writing a 24-bit
WAV. Check any older `face48k_raw.wav`: more than a handful of samples at full scale means re-extract it. Clean only a noisy recording, and send him a 10 s before/after first.
Effects for a calm talking video: `SFX_STYLE = "calm"`: ONLY a soft shutter when a picture or app screen comes in and the
air whoosh when a motion graphic comes in. Nothing on face shots, captions or the hook. (His note: "too many sounds, a
pew pew one is a distraction".)

## Voice, first choice since the school vlog v3 (2026-12-03): DeepFilterNet3
`python3 ../../pipeline/04d_deepfilter.py voice48k_raw.wav face48k_df.wav` (a speech-cleaning AI model). He said twice that the
RNNoise voice still had background noise; DeepFilterNet left the short gaps between words 57 dB under the speech (RNNoise: 39).
Then cut, then `bold_voice.py` with QUIET=1. No room bed. Then the skill `quality-loop`.
**Never fast heavy compression** (his note on v3, 2026-12-04: "it made the sound even worse"): two compressors with a 4 ms
attack lifted the hiss (5 to 12 kHz) 18 dB against his voice. One slow compressor (20 ms attack, 2.5:1) and a -4 dB high
shelf at 5 kHz keep it where the recording has it. Check 13 fails if the finishing lifts it more than 3 dB.
When he says the sound is worse, send a 15 s before and after of the voice alone, same stretch, same loudness.

## Voice, the older chain (before the cut: `python3 ../../pipeline/04b_clean_voice.py raw/face.mov`)
`ffmpeg -i <face video> -vn -ac 1 -ar 48000 voice48k_raw.wav`, then clean it with
RNNoise (a free voice noise remover; the model file is `sh.rnnn` from
GregorR/rnnoise-models), a gentle noise floor, a little warmth taken out at 200 Hz,
a little clarity at 3.5 kHz, and light compression:

`highpass=f=80,arnndn=m=sh.rnnn:mix=0.9,afftdn=nr=8:nf=-45,equalizer=f=200:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.5:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=10:release=150:makeup=2`

Video 1: room noise went down 16 dB, the voice ended up 40 dB above the room.

## Bold finish for a far mic (business video 1, 2026-12-02: "let my voice come out bolder")
After the voice is cut: `python3 ../../pipeline/room/bold_voice.py work/voice_cut.wav voice_final.wav`. Gate first (so the
compressors never lift the room: that lift was the v1 hiss), mud out, presence up, two gentle compressors, a soft de-esser.
EQ and compression only. `WARM=1` makes the version with a little low warmth: only for an A/B he hears, never used until he says yes.
Check: 10 ms frames, the 1st percentile at least 60 dB under the voiced median.

## Sound effects
- Voiceover vlogs: style `mixed` in `vlog_mix.py` (see `voiceover-edit`). New sounds in `make_sfx.py`: `zoom-in`, `hit-soft` (the
  "pom"), `tick-short`, `riser`. The camera shutter goes at -3, loud enough to hear (his note 2026-12-04).
- The palette is in `sfx/`. `make_sfx.py` makes our own (whooshes, taps, a warm tick,
  paper, a camera shutter). The mouse click is CC0 from Wikimedia Commons.
- One sound per **visible** action. Not every cut. Vary them.
- The cue list is in `11_finish.py`, section 1. Change it there, not by hand.

## Finish
`python3 ../../pipeline/11_finish.py video_silent.mp4 voice_cut_raw.wav final.mp4 remotion/src/data.json`
(`finish_all.sh` runs it after the render, then `12_check_final.py`.)

It mixes in stereo, sets -14 LUFS (the loudness unit the platforms use) with peaks at
or below -1.5 dB, measured on the stereo file (a mono file reads 3 dB quieter), adds
the camera flash on the end card only (never on the first frame: it washed the first frame white),
and prints the measured result. Report those numbers.

## Music
Not in the file unless he asks. TikTok and Instagram have licensed music in the app.
For long-form YouTube, YouTube Studio has a free **Audio Library**. If he asks for music
in the file, it sits 11 dB under the voice (9 to 14) and dips under speech.

## A clip his phone app boosted (life video 1, 2026-11-26)
If part of the recording is far louder than the rest (the app boosted it) it is probably hard-clipped: count the samples
at full scale. Clipping cannot be undone (declipping filters do not rebuild a waveform that is up to a third flat).
`04b_clean_voice.py --boosted-start N` runs `04a_fix_boosted_start.py`: it matches the clip's voiced level to the rest
(a fixed -21 dB left it 3.6 dB too quiet), takes one extra noise pass, and after the cleaner matches the tone to the rest
of his own recording (within 6 dB). Check: the voiced average, the pauses and the top of the 3 to 9 kHz band of the clip
against the rest. Tell him the distortion is in the recording and can only be made less noticeable.
Never put a pop sound on captions.

## Log (newest last)

Each time this skill is improved, add one dated line: what went wrong, and what changed.

- 2026-12-21: log started. Earlier changes are in the git history of this folder.
