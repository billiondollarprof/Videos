---
name: vertical-edit
description: The whole job for one of Anthony's vertical talking videos (his face, often with a phone screen recording) from raw footage to the finished video, the short for Reels, Shorts and TikTok, the thumbnail and the description. Use when Anthony hands over raw footage, or asks for an edit, a short, a thumbnail or the post copy.
---

# Vertical edit

The master checklist. Each step names the skill or script that does it, so nothing is worked out
again. Work in `projects/<name>/` (git ignores it). Stop at the first step that fails and say
which. **Model tier:** the first full edit (cut choices, layout, pace) is worth Opus. Changes after
he has watched a draft are Sonnet, and most need no re-render (see the end).

## 0. Every session
1. Read `CLAUDE.md`, `LESSONS.md`, `IMPROVEMENTS.md`.
2. `bash pipeline/setup.sh` (about 3 minutes: tools, 3 small models, Remotion packages). A cloud
   session starts empty, so this is needed every time. Network access must be Full, or the hosts
   listed at the top of that script.
3. Say back what he asked for in a few lines and wait for his yes (new or big work).

## 1. Footage and words
1. Footage from Drive: skill `drive-footage`. `ffprobe` both files: length, size, rotation.
2. His word-for-word transcript (ChatGPT: "word for word, including repeats and mistakes, do not
   clean it up"). Save as `transcript.txt`. Copy `pipeline/project.example.json` to `project.json`.
3. Sync two recordings: skill `sync-recordings` (`03_sync.py`; ask for a clap or the cue words).
4. Word timing: `01b_transcribe_fillers.py` (medium model, writes fillers down), `02_align.py`.
5. Clean voice: `04b_clean_voice.py raw/face.mov` (writes `face48k_clean.wav`).

## 2. Cuts (get his yes before building)
Skill `cut-plan`: `04_vad.py`, `05_sentences.py`, `05b_find_fillers.py`; opening pass, sentences,
fillers by exact time; the numbered list to him; then `06_edl.py` (the pause rule keeps real
breaths: tight, with longer pauses only while the screen is busy). Read `kept_text.txt` back.

## 3. Privacy
Skill `privacy-blur`: list the private details, fill `project.json` `privacy`, `07_ocr.py`,
`08_make_mask.py`. A scrolling clip used as B-roll is blurred as a whole.

## 4. Layout and build
1. Copy `pipeline/remotion/` to `projects/<name>/remotion/`, `npm install`. Fill `project.json`:
   hook text, steps, tips, `layout` (opening B-roll, tied to word numbers), `moments`, `broll`,
   `speed` (1.1). Speed changes: skill `speed-change`.
2. `bash ../../pipeline/build_all.sh` (cut tracks, face track, soft background, captions, B-roll).
   All four tracks must come out the same length.
3. Stills at 8 to 12 key moments (`npx remotion still src/Root.tsx Gmail s.png --frame=N --scale=0.3`)
   and look at them: hook, each layout change, steps, tips, the first frame (not white), the end
   card, his face centred in the circle, nothing over his mouth.

### His desk and his head (business video 1, 2026-12-02)
- At his desk (white table, purple iPad case, grey-lilac stand): run every frame through `pipeline/room/desk_clean.py` (`clean(frame)`)
  before anything else. It is his saved recipe for this desk; reuse it, check 4 stills against the raw.
- Face shots in `vlog_render.py`: track his eyes once (`python3 pipeline/room/face_track.py work/face_cut.mp4`) and give every face
  shot `anchor={"track": "work/face_track.json", "ty": <his eye height in the wide shot>}`. The eyes then stay at one height at every
  zoom level. Without it his head "floated down" the screen at each closer zoom (his note on v2).
- Spotlight (room dimmer, him lit): no hard line anywhere in the mask; the desk is lit with a soft ramp, the mask follows him quickly.

### Pace and look by the kind of video (Thanksgiving v1, 2026-12-08)
- A calm, reflective talk (thanks, faith, a story) is NOT rushed: speed 1.0 (`SPEED=1.0`, `PACE=False` in `keep.py`), real
  breaths (`PAUSES=(0.32,0.26,0.12,0.16)`), cut only mistakes, false starts, fillers and long silences. Keep his asides.
- Motion graphics draw real objects in SVG (a phone, a house, devices, coins, a stopwatch, a shield) and move slowly
  (`MotionRoot.tsx` scenes `Mind2`, `Prayed2`, `Three2`, `Coins2`, `Clock2`, `Shield2`). No bouncing text boxes.
- His own apps are shown clicked through for real: `pipeline/app_clickthrough/README.md`.

## 5. Render, sound, check
`bash ../../pipeline/finish_all.sh name.mp4` (run it in the background, about 35 minutes): render,
sound effects and mix (skill `sound-mix`), then `12_check_final.py` listens to the finished video.
Anything it lists (a tic, a silence) becomes a time cut; rebuild. Send the file in the chat and say
exactly what was checked and what was not.

## 6. Short, thumbnail, post copy (about 5 minutes together)
- The short for Reels, Shorts and TikTok: skill `short-cut` (cut at a hook, 6 s end card).
- The YouTube thumbnail: skill `thumbnail` (real photo, background removed only).
- Title, description, chapters, caption: skill `publish-copy`.

## 7. His notes
Skill `lesson` for every note: write it in `LESSONS.md`, put the rule where it belongs, then fix.
**Render time makes editing hard for him (2026-12-14).** A note that touches a few seconds of the Remotion layer:
`bash pipeline/remotion/patch_render.sh <entry> <Comp> <props> old_silent.mp4 new_silent.mp4 <start> <end> ...`
re-renders only those seconds (about 2 minutes) and checks the frame count; mux the sound once afterwards. A change
to the footage under everything (grade, cut, ceiling) still needs the full render: start it at once in the
background and send him stills of the change while it runs.
**Do not re-render the long video for a small note.** Most notes touch one layer: a caption
colour, a sound, a label. Collect his notes first, change them together, render once.

## Known traps
- Remotion cannot download its own browser here: `remotion.config.ts` uses the installed one.
- The browser does not trust this machine's network certificate, so Google Fonts fail: the font is
  served from `public/`.
- An iPhone face video can have an uneven frame rate: `09_build_tracks.py` sets 30 fps first.
- Small Whisper mishears his accent ("cool" for "full"). Check the finished video with the
  medium model before blaming a cut.

## A video he already cut himself (Competence Over Gender, 2026-12-13)
Captions, colour grade and calm animation only. No cutting (unless he names a filler or repeat), no speed change.
1. Words: `01b_transcribe_fillers.py` (medium) and the same with large-v3; `02_align.py`; send him the numbered list of
   places where his transcript and the audio differ; he decides each line.
2. Grade and his named cuts in ONE ffmpeg pass (`select` on whole frames + the grade filter) into `work/base.mp4`. Grade
   "a. Natural": `eq=gamma=1.16:contrast=1.06, huesaturation r -0.1, y -0.25, a gentle S curve`.
3. Sound: cut with 8 ms crossfades in float; only bring it to -14 LUFS with a soft limiter if it is over full scale.
4. `pipeline/remotion/src/talk/TalkRoot.tsx` draws the rest from one JSON (words, shots, headroom lines, corner scenes):
   slow zooms per sentence, a few mirror flips, lines on a navy pill in the headroom, corner scenes where his video
   glides to the top-left and an SVG scene fills the rest. He is never taken off the screen. No sound effects.

## A story told to the camera, steady phone, empty wall beside him

At a desk: whiten the table every time, and take a switch or fan regulator off the wall (`pipeline/wall_drawings/remove_switch.py`). Gaps between arm and body there: `gap3.py`.

Use the marker drawings: `pipeline/wall_drawings/README.md` has the steps. He approved it at version 1 (2026-12-22) and
called the drawings "the attention grabber". Each drawing acts out what he is saying, while he says it, and never touches
his face. Have a fresh reviewer look at the frames before he sees it.

**Coloured light: check his hands (2026-12-23, a fault that got posted).** The blue landed on his open palm. Light goes only behind a full
person cut-out, never on a wall found by colour alone. Before delivery, list every moment a hand goes up and look at each one, palm open,
next to the ungraded frame. Face, lips, palms, nails and forearms must keep their own colour.
