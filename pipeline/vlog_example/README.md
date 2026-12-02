# Vlog project steps (examples from the hospital vlog, voiceover video 2)

These are the small project-specific steps that sit around `pipeline/vlog_render.py` and `pipeline/vlog_mix.py`.
Copy them into `projects/<name>/` (git ignores that folder) and change them. They hold no private data: the words,
the people and the footage stay in the project folder and in Google Drive.

Order, with the project folder as the current folder (run scripts by their full path):

1. `04b_clean_voice.py voice.m4a`, then `04c_polish_voice.py` (the cleaned voice and a faint room bed).
2. Transcribe the raw voice: `01b_transcribe_fillers.py`, then write the cut list for Anthony's yes, then `vo_config.json`
   (`cuts`, `speed` 1.1, `pauses`) and `vo_01_cut.py` -> `voice_cut.wav`.
3. Write his words in `script.txt`. Check every word that changes the SENSE against what he meant (Whisper heard "proffer" as
   "provide"). Transcribe the cut voice: `01_transcribe.py cut16k.wav cut_words.json medium` (make it a plain list of words).
4. `vo_02_captions.py` -> `caps.json`; `cp caps.json caps_raw.json`; `fix_caps.example.py` if Whisper missed words (spread them
   by hand); `prep_timeline.example.py` (the gap for a clip's own sound, the shifted captions, `timeline.json`).
5. `vlog_shots.example.py` -> `vlog_shots.py`: every shot starts on a WORD NUMBER of `caps_raw.json`.
6. `vlog_render.py still 5 40 90` to look; `vlog_render.py` to render (all cores, cached); `vlog_mix.py`.
7. Checks: OCR every frame for names and long numbers, `12_check_final.py final.mp4 script.txt`, stills.
8. `make_chart.py`: a drawn trading-screen picture (used when Canva's image credits ran out). Replace it with a real
   screenshot if he sends one.
