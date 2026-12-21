---
name: voiceover-edit
description: The whole job for a voiceover video (his voice only, no face video) over a post, photos and a map - cut the voice tight with real breaths, time captions, draw moving shots with light sweeps and flashes, add shutter sounds, master the loudness. Use when Anthony sends a voice recording with pictures or a screen recording to talk over.
---

# Voiceover video

Built on voiceover video 1 (2026-11-07). Scripts: `pipeline/vo_01_cut.py` to `vo_04_mix.py`.
Work in `projects/<name>/`. Never commit his voice, the script or the shot list.

1. **Get the files** (skill `drive-footage`). He names pictures by hand and not always in order: open each
   one, match it by what it shows, and say the mapping back to him. If a download comes back as HTML, the file is not
   shared: ask him to share the folder. Sharing it yourself may be refused.
2. **Clean the voice**: `04b_clean_voice.py`, then `04c_polish_voice.py` (the last of the rumble and tiny
   crackles, voice unchanged; it prints the pause floor before and after), then `01b_transcribe_fillers.py` (medium) for
   `words.json`.
3. **Under the length he asked for.** Keep the post he reads whole. Cut his own commentary first.
   List the cuts with times and words for him (skill `cut-plan`).
   - **Check every claim** in his commentary against what he gave you. Video 1: he said Benue,
     his own research said Plateau. Cut it and tell him plainly.
4. **Cut**: `vo_config.json` (copy `vo_config.example.json`), then `python3 vo_01_cut.py`.
   Set `end` 0.4 s after the end of his last word on the loudness plot. Check the last word is whole.
5. **Listen for restarts after the cut, at the end too** (video 1 had one in the last line).
   List every raw word longer than 0.9 s inside the kept part. Transcribe each of those spots
   on its own (`condition_on_previous_text=False`) and plot its loudness every 100 ms. Video 1
   hid two repeats this way ("deserve to know how many" said twice, a restart before "if you do
   not fix power").
   - The gaps after the cut: `silencedetect=n=-40dB:d=0.25` must find nothing.
   - Set every cut edge in a silence on the 20 ms loudness plot, never inside a word (a cut
     inside "making" left an "m" sound).
   - Cracks at the joints: count the pieces that start already loud (the first 30 ms after a cut above
     -40 dB). It should be a handful, not dozens.
   - Dead air: the cut voice must have 0 slices of exact silence (below -120 dB over 10 ms). The script puts a
     faint room bed (-76 dB) under the whole voice for that.
   - Listen for a sound at the joints: the breaths must be room tone, never his voice. Transcribe the cut voice with the medium model and
   **no** filler prompt (with it, Whisper invented "Obi," tokens). A gap in the raw word times
   (a word lasting 2 s) hides a false start: plot the loudness every 50 ms, find the restart,
   cut the first take, keep the second. Then cut again.
6. **Captions**: write his words in `script.txt` (the post's own wording where he reads it,
   quotes where he means someone, numbers as he said them). Transcribe the cut voice with word
   times (`cut_words.json`). If Whisper calls the opening laughter, time the first words by hand
   in `vo_opening.json`. `python3 vo_02_captions.py`. Expect 90% matched or more.
7. **Pictures** (open on a moving picture with the hook, never on the post):
   - Post: grab a still at the top and one at the bottom of the screen recording
     (`ffmpeg -ss <t> -i post.mp4 -frames:v 1 post/top.png`). `python3 vo_02b_post_lines.py
     post/top.png post/bottom.png` stitches one tall page with the phone's top bar cut off,
     and maps every word he reads to its line. Look at `post/tall.png`: no status bar, no
     floating recorder button (paint it out with `post_blank`).
   - While the post is on screen, the line he is reading is highlighted and the page scrolls so
     that line sits a third of the way down, never under the captions.
   - Photos: no faces of private people, no watermarks, no graphics with claims he did not make.
     A map is drawn from Natural Earth (public domain).
   - **Short inserts while he reads the post.** `add('<phrase>', kind, file, dur=2.6, back=True)`:
     the picture arrives on the phrase, stays about 2 to 3 s, then the video goes back to the post
     on the line he is reading. While he comments (not reading), pictures run until the next one.
   - **Commentary needs its own pictures.** Offer him 2 to 4 AI image prompts, portrait 9:16, no
     face, no text, no real person (see the prompts in `voiceover-edit/prompts.md`).
   - Shot list in `vo_shots.py`: one `add('<spoken phrase>', kind, file, kick=..., y=..., hl=...)`
     per shot. A shot starts when the phrase it illustrates is said: the candle on "kidnapped", never a sentence early.
     A kicker says only what is said in the kept voice. A kicker is a few words in capitals.
8. **Look before rendering**: `python3 vo_03_render.py 0 <frame> <frame>` writes stills. Check
   the highlight is on the line he is reading, text is not cut at the sides, captions are readable.
8a. **Music**: none by default. The code-made bed sounded fake to him. He adds music in TikTok, or use
    YouTube's Audio Library for long form. `vo_04_mix.py --music` mixes a `music.wav` if he gives one.
9. **Render**: `python3 vo_03_render.py` (about 10 minutes for 3 minutes).
10. **Mix**: `python3 vo_04_mix.py` (a pop for each picture, a lower pop back to the post, one shutter on the
    hook and the end card). No whooshes. The script must show each pop at about the voice's level. Report the loudness (-14 LUFS) and true peak (under -1.5 dB).
11. **Check**: transcribe the final with the medium model; no missing words, no repeats. Stills at
    every shot. Send it with the caption, titles and photo credits (say which licences are unknown).

## Vlog mode (voiceover video 2, 2026-11-26): his voice over his own footage, photos, phone screens and a TV

Use `pipeline/vlog_render.py` and `pipeline/vlog_mix.py` instead of `vo_03` and `vo_04`. They are about 15 times faster
to change: the picture is drawn in 3 second pieces on all cores, every piece is kept in `cache/` under a fingerprint,
and a change redraws only the pieces it touches (a caption fix took 20 seconds, the first full render 4 minutes).
`DRAFT=1` draws a half-size look. `python3 vlog_render.py still 12 40` writes stills.

1. Steps 1 to 6 above are the same (`04b`, `04c`, transcribe, cut list for his yes, `vo_01_cut.py`, captions).
   `vo_01_cut.py` now copes with a very clean voice note (a gate gives a floor near -95 dB): pauses are compressed
   from the voice's peak, not from the floor.
2. Put the words in `script.txt`. After `vo_02_captions.py`, copy `caps.json` to `caps_raw.json`.
3. If a clip's own sound plays (one or two places, only where it is clear), `prep_timeline.py` (a project step) puts a 2.4 s
   gap in the voice (`voice_final.wav`), moves the captions after it, and writes the clip words to `caps_extra.json`.
4. `vlog_shots.py` (SHOTS, LENGTH, SOUND_CLIPS): every shot starts on a WORD NUMBER of `caps_raw.json`, never on a time,
   so a re-cut cannot move a picture off its words. Kinds: `photo`, `clip`, `phone` (screenshots, next screen
   slides in, tap ring), `phonevid` (a screen recording in a phone), `tv` (a landscape screen in a TV). Any shot can carry a
   kicker and a flash. Blurs are SOFT (feathered): hospital name boards, number plates, phone numbers, and a face
   only when the person looks at the camera (his rule, 2026-11-26).
5. App walkthrough: build the client's app with made-up data and a NEUTRAL name (scripts/screens in the client repo
   plus a brand key), screenshot each screen at 390 x 844 at 3x. Never the real name, never real data.
6. `python3 vlog_render.py`, then `python3 vlog_mix.py` (soft whoosh when a phone or TV arrives, a tap on each tap
   ring, a shutter on a flash, NOTHING on a caption; loudness -14 LUFS, true peak under -1.5 dB, picture not re-encoded).
7. Check: OCR every frame at 2 to 3 per second (`OMP_THREAD_LIMIT=1 tesseract ... --psm 11`, in 4 processes) for the hospital
   name and any long number; `12_check_final.py` on the final; stills at 20 places.
8. For chat, make a smaller copy (`-crf 24`); the render itself is large.

### Vlog mode, version 2 additions (2026-11-27)
- Screens (app, a landing page, a screen recording) are shown FULL SCREEN, kind `screen` (1080 x 1920). Shoot app screens at 390 x 693 (9:16)
  at 2.77x so they fit exactly; crop an iPhone screenshot's status bar and browser bars off (`crop=(0, 0.092, 1, 0.925)`); never put a phone-notch
  overlay on it and never blur it.
- A landing page or hero zooms in and out: `path=[(0, 1.0, x, y), (0.5, 1.4, x, y - 0.08), (1, 1.0, x, y)]`. A landscape page (a TV display) is kind `wide`.
- Photos always move: a push of 1.0 to 1.28 with a pan, plus a little hand-held drift. Long shots are cut into shorter ones with different pictures.
- A name board is PAINTED OUT (`erase=[tight board rect]`: the board's own colour and lighting, a little grain), never smudged. Small things
  (a number plate) get a small soft blur. Check by OCR afterwards.
- Pictures for "I was building my own software" can be generated (Canva `generate-image`, 9:16, no text, no logos), then put on a Canva design and exported
  at 1080 x 1920: the image tool itself only returns a tiny preview.
- The cache key includes a fingerprint of `vlog_render.py`, so any code change redraws everything (4 minutes); a shot-list or caption change redraws only
  its own pieces.

## His rules from the school vlog (2026-12-03), apply to every voiceover video
1. OPEN on a real photo or video of him (with the people of the story). Never on a motion graphic.
2. Motion graphics are a spice: about 1 in 12 shots, never two in a row, only where an animation says it better
   (a strike-through word, bars, a list). Pictures and real video carry the story; use the collages he sends.
3. Keep the story whole. 3 to 5 minutes is fine (never over 5): cut asides and repeats, never a whole part of the story.
4. Show his real words on screen, even hard ones ("pornography"). Never soften them.
5. Do not blur anybody's face unless he asks. Names written on walls are still blurred (privacy rule 2).
6. Every change of picture gets a sound he can HEAR (`SFX_STYLE = "varied"`), checked by `17_quality_check.py`.
7. Voice: denoise hard before the cut, no room bed, `bold_voice.py` with its pause expander. Then the `quality-loop` skill.

## His rules from the school vlog v3 (2026-12-04)
- **A hook first.** Find the 1 to 2.5 s line of his that makes a stranger curious (a confession, a provocation, a small
  mystery). Offer him 3 or 4 with their words and length, he picks, then it plays at the very start, a 0.5 s breath, and
  the video begins. In `keep.py`: `HOOK=(first word, last word)`, `HOOK_GAP=0.5`; `edl.py`, `cut_voice.py` and
  `make_caps.py` read it. School vlog: "...an addiction that I could not live without."
- **No flash on the opening.** A dramatic entry instead: a riser through the breath after the hook, a deep hit as the
  first picture lands, the picture pulling back (`entry=True` on that shot).
- **Effects follow what the picture does** (`SFX_STYLE = "mixed"` in `vlog_mix.py`): loud camera shutter when a picture
  lands, a short tick when pictures come one after another, short whoosh and swipe in turn on real video, the zoom sound
  on a shot that starts zoomed in, a pop when a word pops up, the deep "pom" on a line that lands. Check 14 fails one
  sound doing everything.
- **A word he says twice close together is said once.** Keep the take he likes (school vlog: "advising people like
  President Trump"), cut the other.

## Start the next one from the approved school vlog (2026-12-04)
Copy `pipeline/templates/voiceover_vlog/` (edit list, voice cut, captions) into the project's `scripts/`; read its README.
Clean the voice with `04d_deepfilter.py`, finish it with `QUIET=1 bold_voice.py`, mix with `SFX_STYLE = "mixed"`, and go
round `quality-loop` until ALL PASS before he sees anything.

## Log (newest last)

Each time this skill is improved, add one dated line: what went wrong, and what changed.

- 2026-12-21: log started. Earlier changes are in the git history of this folder.
