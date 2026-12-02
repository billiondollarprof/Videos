# Summary of the week, 2026-11-25 to 2026-12-01 (handover)

Written for the next agent. Read `HANDOVER.md` first (where things stand), then this file (what happened and why). Public-safe: no client
name, no amount, no footage. Private details are in the Google Doc "HANDOVER 2 - private details" in his Video Editing folder.

## 1. The week in one paragraph

An earlier agent had edited a talking-head video ("Why Life is Beautiful") up to version 4. This session took over from its handover notes, applied his
notes to make version 5, then built a second video from scratch: a voiceover vlog about his first hospital client, through three versions in two days, and
posted the third. Along the way the render pipeline became about 15 times faster to change, captions gained personality and an ideas bank, and the
background-replacement problem was planned for next time. Nothing is broken or half-finished; the next job is a test he has to start by sending a clip.

## 2. Day by day

| Day | What happened |
|---|---|
| 11-25 and 11-26 | Took over: found the handover notes in Drive and on branch `claude/sharp-allen-671eyb`. **A mistake**: a stale 1:42 file (an older archive, missing his v3 notes) was sent as "v4". He was upset ("I don't want your own version 4"). It was discarded, the error recorded in `LESSONS.md` and `HANDOVER.md`, and the real v4 (1:56) was rebuilt from its own scripts. |
| 11-26 | **Life video v5 (1:55)** from his notes on v4: the caption pop sound removed; captions moved low (chest and stomach, never over the face) and restyled; a new picture that rises in on "appreciate"; the boosted, clipped opening (0 to 30.55 s) levelled, toned and de-noised (`04a_fix_boosted_start.py`); a faint -76 dB room bed so no pause is dead air; a finer encode. Sent. He has not yet said whether it is approved. |
| 11-26 | **Hospital vlog started.** Voice note 5:56 raw. Cut list of 24 numbered lines sent and approved; speed 1.1; cut to about 2:45. App walkthrough captured by building the client's app with a neutral name and made-up data; Amara TV page rendered from Vercel; new renderer built. Version 1 sent. |
| 11-27 | Notes on v1 -> **v2**: more pictures, full-screen screens, zoom in and out on landing pages, moving photos, generated pictures for "building my own software", a name board painted out. Notes on v2 -> **v3**: "proffer" not "provide", the board painted on its own shape, StellaXafe as a screenshot, a forex chart for "Forex", StellaXafe's screen record at the second mention of building software, caption personality, a light blur on one staff face. **He posted v3.** |
| 11-28 | He shared a caption tutorial video to study. One idea taken (the walking highlight) and a caption ideas bank created. A **misreading**: it was taken as "apply it and re-render the posted video" (a version 4 was rendered); he stopped it ("study for next videos"). Also: he thought the agent switched models by itself; it cannot (only he can, with `/model`). |
| 12-01 | Handover rewritten, example steps and this summary added. |

## 3. What was built or changed (all in this repo)

| Piece | What it does | Why it matters |
|---|---|---|
| `pipeline/04a_fix_boosted_start.py` (+ `04b` flag `--boosted-start`) | Levels, tones and de-noises a recording whose first seconds were boosted and clipped by his phone app, so the opening matches the rest of the voice. | The "voice breaking" he heard was clipping. Flat peaks cannot be rebuilt, only made less noticeable. |
| `pipeline/04c_polish_voice.py` | Adds a faint -76 dB room bed so no pause is dead silent. | Dead air sounds like a cut. |
| `pipeline/vo_01_cut.py` | Copes with a very clean voice note (gate floor near -95 dB): pauses compress from the voice's peak. | The first cut kept 0.5 to 0.7 s pauses. |
| `pipeline/vlog_render.py` | Draws a vertical vlog in 3 s pieces on all cores, caches each piece under a fingerprint (shots, captions, files, and the script itself), joins pieces with no re-encode. Shot kinds: photo, clip, screen, wide, phone, phonevid, tv; zoom paths, drift, kickers, flashes; `erase` (paint a board out on its own corners) and soft `blur`. | **Time.** First render about 4.5 minutes; a shot or caption change about 20 seconds. Voiceover 1 took about an hour for any change. |
| `pipeline/vlog_mix.py` | Voice + a clip's own sound + soft effects (nothing on a caption), soft peak limiter, -14 LUFS, true peak under -1.5 dB, picture not re-encoded. | One audio pass, no second video encode. |
| `pipeline/room/kinetic.py` | New flags `personality=True` (marker, tilt, light sweep, pulse, brand colours, side entrances) and `karaoke=True` (walking yellow highlight). Off by default. | His note: a voiceover needs captions with personality. |
| `pipeline/vlog_example/` | The project steps around the renderer, plus a chart drawer. | So a new session can rebuild the method, not just read about it. |
| `docs/CAPTION-IDEAS.md` | An ideas bank and a log: one new idea per video, a different mix each time. | His rule: do not repeat the same caption look. |
| `docs/ROOM-REPLACE-PLAN.md` | The plan for a clean cutout behind a studio picture. | Next job. |
| `.claude/skills/voiceover-edit/SKILL.md` ("Vlog mode"), `transcript-captions/SKILL.md`, `sound-mix/SKILL.md` | The method written as skills. | Anything done more than twice becomes a skill. |

## 4. Improvements, with numbers

- **Change time for a picture or caption edit:** about 1 hour -> about 20 seconds (first full render about 4.5 minutes).
- **Length:** raw voice note 5:56 -> 2:45 (cut list approved, speed 1.1, pauses from the voice's peak).
- **Loudness:** every delivered file at -14 LUFS (about -14.1 to -14.7) with true peak under -1.5 dB (-1.6 and lower).
- **Privacy:** every frame of the vlog scanned by OCR (3 frames a second) for the hospital's name and long numbers: 0 hits. The name board was first smudged
  (readable, rough), then painted out on its own four corners so nobody notices; one staff face has a light blur; people not looking at the camera stay clear.
- **Fillers:** 0 fillers or tics in each delivered file (listening check with the bigger Whisper model); word match 93% (vlog) and 98% (Life v5).
- **Captions:** from plain low captions to kinetic captions with personality, plus a banked "walking highlight".

## 5. His decisions this week (all in `LESSONS.md`)

Captions low, never over a face, no sound on a caption. Voice and pacing stay (calm, not rushed). Screens full screen, never in a small phone frame.
Landing pages zoom in and out; staff photos move. A hidden name must look clean. A face is blurred only if the person looks at the camera, and softly.
"Millions of naira" in the voice only. Pictures match the topic word (Forex -> a trading screen). One new caption idea per video. A caption must carry the word he
SAID ("proffer"). He is time and credit conscious.

## 6. Mistakes made, so they are not repeated

1. A stale file sent as the latest version. **Always confirm which file is the latest before sending.**
2. Shots tied to times broke on every re-cut. **Tie shots to word numbers.**
3. A "soft blur" of a name board read as a smudge, and a rectangle covered the wall. **Paint a board out on its own four corners.**
4. Whisper wrote "provide" for "proffer". **Check every word that changes the sense.**
5. Canva's image tool returns a 112-pixel preview, and its credits ran out. **Export through a design, or draw/use his own photos.**
6. Taking "study this for next videos" as "re-render the posted video". **Ask in one line when unsure whether he wants a new render.**
7. A clip's own sound was never heard by an agent. **Say what you could not check.**

## 7. Open items and the next job

Open for him: set the shared Drive folders back to private; answer whether to upgrade the client app's Next.js (it triggers a "known security problem" warning);
say whether Life v5 is approved. Open for the agent: after v5 is approved, write the wins into `IMPROVEMENTS.md` and turn `pipeline/room/` into a skill.

**Next job: room replace.** He will send a short clip under his new lights (plus 3 s of the empty room and the studio picture he wants). Follow
`docs/ROOM-REPLACE-PLAN.md`: a side-by-side cutout test on 5 hard frames (Robust Video Matting against MatAnyone and BiRefNet, none tested on his footage yet),
then light match, light wrap, soft edge and shadow. Opus is worth it; only he can switch the model (`/model`).

## 8. First ten minutes for a new session

1. Check out branch `claude/sharp-allen-671eyb`. Read `HANDOVER.md`, `CLAUDE.md`, this file, the bottom of `LESSONS.md`, `docs/CAPTION-IDEAS.md`.
2. Open the private Drive doc "HANDOVER 2 - private details".
3. Do not re-render the posted vlog. Do not re-ask what is answered.
4. Reply in his style: tier line first, plain British English, no em dashes, what is done before what is left, numbered steps for anything he does.
5. If he has sent a clip, start the room-replace test. If not, ask for it with the three things listed above, as a numbered list.
