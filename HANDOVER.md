# HANDOVER: read this before you say anything to Anthony (updated 2026-12-04)

You are taking over a video-editing job part way through. Anthony has already approved many decisions.
**Do not start again, do not re-ask what is answered here, do not re-plan what is approved.**
Read in this order: this file, `CLAUDE.md`, **`docs/WEEK-SUMMARY-2026-11-25-to-12-01.md` (what happened last week, what was built, the numbers, the mistakes)**,
the bottom half of `LESSONS.md`, `docs/CAPTION-IDEAS.md`, `IMPROVEMENTS.md` (the last sections). Everything lives on branch **`claude/sharp-allen-671eyb`** (check it out if you are on `main`:
`git fetch origin claude/sharp-allen-671eyb && git checkout claude/sharp-allen-671eyb`). This repo is public:
nothing private goes in it (no client name, no contract amount, no footage, no transcript). The private details are in a
Google Doc in his **Video Editing** folder, "HANDOVER - read first (video editing)", and the vlog brief next to it.

---

## 1. The jobs, and where each stands

| Job | State |
|---|---|
| Video 1, "Clean your Gmail with Claude" | Done (2026-11-05). |
| Voiceover video 1 (election post) | Approved, version 6 (2026-11-08). |
| **Life video 1, "Why Life is Beautiful"** | **Version 5 (1:55) sent 2026-11-26.** All his notes on v4 were applied (section 3). **He has not said yet whether v5 is approved.** When he does: write the wins into `IMPROVEMENTS.md`, turn `pipeline/room/` into a skill. |
| **Hospital vlog (voiceover video 2)** | **Done. Version 3 (2:45) is the one he posted. Do NOT re-render it.** Version 4 (same, with the walking caption highlight) was only a test, never posted. His later notes were about the NEXT videos. Section 4. |
| **Room replace (a clean cutout when he puts a studio picture behind him)** | **Next job, not started.** He will send a short clip under his new lights. Plan: `docs/ROOM-REPLACE-PLAN.md`. Use Opus for it (he switches with `/model`). Section 5. |
| Caption ideas | A bank and a log: `docs/CAPTION-IDEAS.md`. Section 6. |
| Business video 1 | Done: he uploaded it himself (2026-12-03). |
| **School vlog (voiceover video 3)** | **Done (2026-12-04): version 4 (4:49), he said "everything is done".** Files in `projects/school_01` (not in git). What made it work: `IMPROVEMENTS.md` (school vlog v1 to v4). The recipe for the next voiceover vlog: skill `voiceover-edit`, then `quality-loop` until ALL PASS. |

Still open for him (remind him, once, kindly): **the Drive folders he shared "anyone with the link" for us are still to be set
back to private.** A question to him that was never answered: the client's web app (built with Next.js) triggers a "known
security problem" warning on build; we did not upgrade it because that changes his product. Ask if he wants it upgraded.

## 2. How he works (short; the rest is `CLAUDE.md`)

- Phone and iPad only. He watches every draft on his phone. Never ask him to run anything. Anything he does is a numbered list of taps.
- British English, no em dashes, answer first, short sentences, plain meaning in brackets for technical words, first line of a reply
  names the model tier ("Sonnet is enough" or "this one is worth Opus"). **You cannot switch models. Only he can, with `/model`.**
  (He once thought we did. The session record showed he had switched himself.)
- He gives each note once. It goes into `LESSONS.md` FIRST, with the date, then into the script or skill it belongs to.
- **A specific request is carried out as asked.** "Study for next videos" means study. It does not mean re-render a video he has already
  posted (2026-11-28: he stopped a re-render for exactly that reason). If unsure whether he wants a new render, ask in one line.
- He is time and credit conscious: say what a plan costs in time, prefer the cached render, never redo slow work needlessly.
- Long renders run in the background; send the file when checked. Files go in the chat (Drive uploads from the container are limited to
  about 10 MB). A phone copy (`-crf 24`) of about 55 MB goes in the chat; the render itself is about 170 MB.
- Never change his face, body or voice. A person is blurred only if they look at the camera, and the blur is soft.
- **Look for a proven open-source tool first** (his note, 2026-12-04), try it on his clip, then build only the glue. Used so far: Robust Video Matting, RNNoise, MediaPipe Face Landmarker (teeth), Whisper, Remotion. Clean-up of a short clip: `pipeline/cleanup/README.md`.
- A speech cleaner (DeepFilterNet) CUTS sung and hummed notes: after it, run `pipeline/cleanup/restore_tails.py` and check the long notes by level.
- A global "clean" of a background looks processed: do local fixes only, and show him a still first.

## 3. Life video 1

- A 2:18 talking-head video, phone front camera, mic, 4K 60 fps, mirrored. Raw file in Drive: **Video Editing / Life / "Why Life is Beautiful.mp4"**.
- Version history and every note are in `LESSONS.md` ("Life video 1" sections) and `IMPROVEMENTS.md`. Version 5 applied his notes on version 4:
  captions low (chest and stomach, never over the face) and restyled, **no sound on a caption**, a new picture "appreciate little things" that rises in
  on the first "appreciate", the opening clip (0 to 30.55 s, boosted and clipped by his phone app) levelled and toned to match the rest
  (`pipeline/04a_fix_boosted_start.py`; the flat peaks cannot be rebuilt, only made less noticeable), a faint -76 dB room bed so no pause is dead,
  a finer encode. Checks: 20 stills, 0 fillers, 98% word match, -14.0 LUFS, peaks -4.3 dBFS.
- Approved and must stay (unless he says otherwise): only 3 content cuts; pauses at most 0.3 s; his own room softly blurred; full-screen pictures and
  clips with a 0.16 s zoom-blur in and out; a zoom change at every cut; clips: the crying girl on "spiraling into depression", the lawyer on "That's an
  improvement", the "This is business!" clip with its own sound; 6 pictures; shutter and flash at the start and end; -14 LUFS, peaks at or under -1.5 dB.
- Rebuild in a fresh session (the container is wiped; `projects/` is not in git): `bash pipeline/setup.sh`; `pip3 install torch fonttools brotli`;
  matting model from `github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.torchscript` into `models/`;
  Whisper always with `HF_HUB_DISABLE_XET=1`. From his Drive: the raw video, `life_01_work.tgz` (transcript, word times, edit list, face track, clean
  plate), the newest pictures, the clips. Fonts in `work/`: PlusJakartaSans, InstrumentSerif-Italic, Anton-Regular. Copy `pipeline/room/*.py` to
  `projects/life_01/scripts/`; order: `room_own_full.py` (about 1 hour; its result only depends on his footage, so keep it), `edl.py`, `cut_voice.py`,
  `assemble.py`, `mix.py`. Download from Drive with `curl "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"`.

## 4. The hospital vlog (voiceover video 2): what was built

A voiceover vlog: his voice note (5 min 56 s raw, cut to 2:45 at speed 1.1) over his own footage, photos, phone screens, a TV page and generated pictures.
A story, not an advert: he went to pitch a patient follow-up system and ended up building a hospital operations system. Rules from him: never show the
hospital's name; say "millions of naira" in the voice only, never an amount on screen; WhatsApp and SMS messaging were optional extras, never shown as
delivered. His private brief and voice note live in Drive (his Video Editing folder), not here.

**New tools (all in `pipeline/`, all documented in their headers and in `.claude/skills/voiceover-edit/SKILL.md`, "Vlog mode"):**
- `vlog_render.py`: draws the picture in 3 s pieces on all cores, caches each piece under a fingerprint of the shots, captions, files AND the file
  itself, joins pieces with no re-encode. First render about 4.5 minutes; a shot-list or caption change about 20 seconds. `DRAFT=1` for a half-size look;
  `python3 vlog_render.py still 12 40` for stills. Shot kinds: `photo`, `clip`, `screen` (full screen, tap rings, push between screens), `wide`, `phone`,
  `phonevid`, `tv`. A zoom `path` (zoom in then out), a hand-held drift, kickers, flashes. `erase=[four corners]` paints a name board out on its own shape
  (clean, nobody notices); `blur=[rect]` is a soft blur with feathered edges (small things, a face, `blur_strength` lighter or heavier).
- `vlog_mix.py`: voice + the clip's own sound + soft effects (whoosh when a screen arrives, tap on each tap ring, shutter on a flash; nothing on a caption),
  a soft peak limiter, -14 LUFS, true peak under -1.5 dB, and the picture is not re-encoded.
- `vo_01_cut.py` now copes with a very clean voice note (a gate gives a floor near -95 dB): pauses are compressed from the voice's peak.
- `room/kinetic.py` flags: `personality=True` (marker highlight, tilted key words, light sweep, pulse, brand colours, side entrances) and
  `karaoke=True` (ordinary words turn yellow while they are said). Off by default (the Life video is unchanged).
- `vlog_example/`: the project steps around the renderer (`prep_timeline`, `fix_caps`, a shot-list example, a chart drawer). Read its README.

**Method, in order:** clean the voice, cut list for his yes (numbered lines, times and words), cut, `script.txt` in his words (check every word that changes
the sense; Whisper heard "proffer" as "provide"), captions, shots tied to WORD NUMBERS (never times), render, mix, scan every frame for the hospital name
(OCR at 3 frames a second, in 4 processes, `OMP_THREAD_LIMIT=1`), `12_check_final.py`, stills, send.

**What was found, so you do not hit it again:**
- Shots tied to times broke on every re-cut: tie them to word numbers (`S(i)` in the example shot list).
- A "soft blur" of a name board still read as a smudge, and a rectangle covered the parapet. Final answer: paint the board out using its own four
  corners (measure them on a gridded 3x crop), in its own dark colour with the photo's grain.
- A phone-shaped frame around a screenshot looked small and its notch overlay looked like a blur on the top of an iPhone screenshot: show screens
  FULL SCREEN, crop the status and browser bars off (`crop=(0, 0.092, 1, 0.925)`), shoot app screens at 390 x 693 at 2.77x so they fit 9:16.
- The client's app can be shown without the client: build it from the client's repo into a scratch copy with a NEUTRAL brand name and the repo's own mock
  data (`scripts/screens`), never the real name, never real data, never the live site.
- Canva's `generate-image` returns only a 112 px preview. To get a full-size file: `create-design` with the media ids, then `export-design` as JPG.
  **Canva's credits ran out on 2026-11-27** (`quota_exceeded`). Anything more must be drawn locally or made from his own photos.
- Pharmacy staff and any person looking at the camera: soft blur; people not looking at the camera stay clear.
- Whisper can squeeze words it missed into a few tenths of a second: look for words longer than 0.9 s or shorter than 0.03 s in `caps_raw.json`
  and spread them by hand (`fix_caps.example.py`).
- The clip's own sound ("Thank you very much", quiet and muffled in the original) was cleaned and boosted but NEVER heard by an agent. Say so.
- A StellaXafe screen record shows a chat with naira figures about a hotel referral: not the contract amount, but he should know it is visible.

## 5. Next: the room-replace test (the next session does it; the process is `docs/NEXT-SESSION-ROOM-REPLACE.md`)

**Anthony asked (2026-12-01) that you do this from start to finish so he spends no tokens on it. Follow `docs/NEXT-SESSION-ROOM-REPLACE.md`.**

Read `docs/ROOM-REPLACE-PLAN.md`. In short: he sends about 20 s under his new lights plus 3 s of the empty room and says which studio picture he wants.
Run a side-by-side on 5 hard frames (Robust Video Matting, which the Life video used, against MatAnyone and BiRefNet; none of them tested on his footage
yet, do not promise), add a light match and a light wrap, a soft edge and a soft shadow, smooth the matte over time. He picks. Then render with the
cached renderer method and turn it into a skill `room-replace`. Opus is worth it.

## 6. Captions: one new idea per video

`docs/CAPTION-IDEAS.md` is the bank and the log. His rule (2026-11-28): from every caption video he shares take the ONE best idea, mix it into our own look,
and change the captions a little on every video so the viewers do not get bored. Do not copy a reference's layout, fonts or graphics. Studied so far:
"30 Bricks on Caption" -> the walking highlight (`karaoke=True`, used in the hospital vlog test) and two ideas banked, not built (a 3-word
mixed-font headline; a dark grid backdrop for explainer screens). Before every video: pick our base plus ONE idea the last video did not use, log it after.

## 7. Facts about the environment

- The GitHub MCP tools were retired; `git push` to `origin` works. `gh` is only for `gh api` REST calls.
- The session was created on Opus 5.5 and he switched it to Sonnet 5.5; you cannot change that.
- Google Drive: the connector reads and creates files; downloads work with the `curl` URL above for files shared "anyone with the link".
- The Chromium that is installed is Playwright's; `tesseract` is installed; `yt-dlp` cannot download YouTube video from the container.
- `projects/<name>/` (media, working files, caches) is not in git and is lost when the container is wiped: keep what matters in Drive.
