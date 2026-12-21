---
name: quality-loop
description: The loop every video goes round until it is right, BEFORE Anthony sees it - measure the sound (noise between words, hum, loudness, effects he can hear), the picture (black frames, clips that run out, opening shot, how much motion graphics), the length and the words; fix what fails, rebuild, measure again; then look at stills. Use after every render and mix, and whenever he says a draft had noise, missing effects or glitches.
---

# Quality loop

His note (2026-12-03): "we need to create a skill that loops to make sure that the video is right, especially the sound."
Nothing goes to him until this loop ends with ALL PASS and the stills have been looked at.

## The loop
1. Build: `vlog_render.py` (cached), then `vlog_mix.py` (it writes `mix_cues.json`).
2. Measure: in the project folder, `python3 ../../pipeline/17_quality_check.py --listen`.
3. Every FAIL prints its fix. Do the fix in the step that caused it (never patch the final file), rebuild only what
   changed, and go back to 2. Never loosen a limit to pass.
4. When it prints ALL PASS: a contact sheet of a frame every 3 s plus stills at every key moment. LOOK at them:
   faces cut off, text on text, a caption over his mouth, a wrong picture for the words, anything white on the first frame.
   Anything wrong: fix, back to 1.
5. Only then send, and say exactly what was checked and what was not (CLAUDE.md section 6).

## The limits and why
| Check | Limit | Why |
|---|---|---|
| Pause floor | median under -60 dBFS between words | v1 school vlog: a room bed under the voice was lifted 20 dB by the finishing; he heard "disturbing background noise" |
| Hum | no tone 25 dB above the pauses' spectrum | a phone near a fan or a fridge |
| Loudness | -15 to -13 LUFS, true peak at or under -1.5 dB | the platforms |
| Effects | each effect's peak within 12 dB of the voice around it | v1: "I didn't really hear the sound effects" |
| Black / short clips | none | v1 had black frames where a scene ran out |
| Opening | a real photo or video of him, never a motion graphic | his note 2026-12-03 |
| Motion graphics | at most 1 in 6 shots, never two in a row | "too much"; pictures and real video carry the story |
| Length | at most 300 s | his limit for this kind of video |
| Noise inside the talk (1b) | the short gaps between words sit at least 50 dB under the speech | v2 sat at 39 and he said "still background noise"; v3 with DeepFilterNet sits at 57 |
| Clipped edges (10) | no cut where the sound goes on across it (loud 30 ms outside AND the cut not in a dip under -50 dB) | v2: "the beginning of the sentence did not come out" |
| Even level (11) | every 3 s window within 4 LU (loudness units) of the median | v2: "the sound is inconsistent" |
| Even pace (12) | no sentence under 80 percent of the median pace unless it already plays at his top speed 1.3 (those are listed: listen) | v2: "some places need 1.3" |
| Hiss not lifted (13) | the finishing loses at most 3 dB of the gap between his voice band and 5 to 12 kHz | v3: fast compressors lifted the hiss 18 dB; he said "the sound got worse" |
| Effects mixed (14) | 6 or more kinds, none over 35 percent of cues, 3 or more shutters | v3: "only the whoosh... no shutter" |
| Caption fixes (15) | no spelling fix that turns a word into another word Whisper heard twice | v3: "understanding" where he said "organic" |
| Words | 0 fillers, match at least 0.88 | `12_check_final.py` |

The word check compares with `work/script.txt`: `make_caps.py` rewrites it every time (an old one made a false filler).
A "filler" proven to be a mishearing (the raw take checked with large-v3 on that bit) goes in `work/heard_ok.json` with
its time and proof; nothing else is excused. Slow sentences found by check 12 are written to `work/pace_fix.json` and
`edl.py` plays them at 1.3 on the next build.

## A whole round, start to finish (school vlog v4, about 35 minutes)
`edl.py`, `cut_voice.py`, `QUIET=1 bold_voice.py`, the 16 kHz copy, `01b_transcribe_fillers.py` (medium), `make_caps.py`,
`vlog_render.py` (cached), `vlog_mix.py`, `17_quality_check.py --listen`. A caption or shot change alone: only make_caps,
render, mix, check. A sound change alone: only bold_voice, mix, check.

## The sound chain that passes (voiceover videos, v3 of the school vlog)
1. `python3 pipeline/04d_deepfilter.py raw.wav face48k_df.wav` (DeepFilterNet3, a speech-cleaning AI model; first time:
   `HF_HUB_DISABLE_XET=1 python3 pipeline/04d_deepfilter.py --fetch`). Not RNNoise: it left the room 8 to 15 dB louder.
   Never a room bed under a voice that will be compressed.
2. The edit list (`edl.py`): every cut in REAL quiet (50 ms or more under -65 dB, found from the sound, not from Whisper's word
   edges, which can be 0.3 s off); where he runs into a removed word, at the deepest dip. Touching stretches are never cut apart.
   Speed per sentence from his pace (`pipeline/pace.py`): 1.2 normal, 1.25 a bit slow, 1.3 slow.
3. Cut it (the project's `cut_voice.py`: 25 ms equal-power crossfades, one atempo per run of one speed).
4. `QUIET=1 python3 pipeline/room/bold_voice.py work/voice_cut.wav voice_final.wav` (gate, EQ, compressors, pause expander).
5. `vlog_mix.py` with `SFX_STYLE = "varied"`.

## When a check is wrong
A check that passes a video he then calls bad is the check's fault. Calibrate it on the version he complained about (it must
FAIL that one) and the fixed one (it must PASS), write both numbers in the script header, and say so in LESSONS.md.
Example: check 1b first ran DeepFilterNet over the final voice and scored the cleaner v3 WORSE than v2; it was replaced.

## Log (newest last)

Each time this skill is improved, add one dated line: what went wrong, and what changed.

- 2026-12-21: log started. Earlier changes are in the git history of this folder.
