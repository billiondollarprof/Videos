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
| Words | 0 fillers, match at least 0.88 | `12_check_final.py` |

## The sound chain that passes (voiceover videos)
1. `ffmpeg -af "highpass=f=70,arnndn=m=models/sh.rnnn:mix=1.0,afftdn=nr=12:nf=-55:tn=1"` on the raw voice (no room bed: do
   NOT use the bed from `04c_polish_voice.py` under a voice that will be compressed).
2. Cut it (the project's `cut_voice.py`).
3. `pipeline/room/bold_voice.py` (gate, EQ, two compressors, then the soft pause expander).
4. `vlog_mix.py` with `SFX_STYLE = "varied"`.
