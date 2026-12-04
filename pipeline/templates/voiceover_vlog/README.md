# Voiceover vlog templates (from the school vlog, approved 2026-12-04)
Copy into `projects/<name>/scripts/`. Each reads `words.json` (Whisper on the raw voice) and `work/keep.py`:
```
KEEP=[(first word, last word), ...]     # the kept stretches by word number, in order
HOOK=(a, b); HOOK_GAP=0.5               # optional: his hook line first (skill cut-plan 4c)
```
- `edl.py`: cuts in real quiet found from the sound, speed per sentence (1.2 / 1.25 / 1.3, `pipeline/pace.py`),
  reads `work/pace_fix.json` from check 12. Writes `work/edl.json`.
- `cut_voice.py`: cuts `face48k_df.wav` (from `04d_deepfilter.py`) in one pass, 25 ms crossfades. Writes `work/voice_cut.wav`.
- `make_caps.py`: his spelling (FIX) on Whisper's timing of the cut voice; writes `caps_raw.json`, `work/script.txt`,
  `work/caption_review.json` (check 15).
Then `QUIET=1 pipeline/room/bold_voice.py`, `vlog_render.py`, `vlog_mix.py` (`SFX_STYLE = "mixed"`), and the skill `quality-loop`.
