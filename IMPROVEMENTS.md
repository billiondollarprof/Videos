# Improvements

What made each video better than the one before. One block per video, newest at the
bottom. Read it before every edit, so the next video starts from the best so far.

`LESSONS.md` holds the rules (what to always or never do). This file holds the wins
(what we added or did better, and what it did for the video).

## Video 1: Clean your Gmail with Claude (2026-11-05)

First edit. The starting point:
- Raw footage instead of a pre-cut video, so every cut is ours and the pace is even.
- His own transcript for the caption words, Whisper only for the timing.
- Face and screen lined up by sound, with the clock drift corrected.
- Brand layout: face full frame for the opening, then a face circle and a framed phone screen.
- Hook title, step labels, tip cards, progress bar, end card.
- Voice cleaned (room noise down 16 dB), loudness set for the platforms.
- Sound effects on visible actions, and a camera shutter with a flash at the start and end.
- Names, emails and codes blurred by a text scan of every frame.

### Version 2 (in progress)
- B-roll in the opening 30 seconds: his real inbox recording, and animations.
- Phone status bar cropped out of every screen recording.
- Opening re-cut to the last clean start, found with the medium model's exact timings.
- Fillers and his own tics cut all through (`05b_find_fillers.py` finds them).
- His speech at 1.1 times, applied in the same pass as the cuts.
- Nothing about the editing on screen (the "Speeding up" badge is gone).
- Face tracked and centred in the circle.
- Background softly blurred with a warm glow behind him.
- Skills `cut-plan` (rewritten) and `speed-change` (new) hold all of this for the next video.

### From Anthony's own cut (2026-11-05)
- Pause rule learned from his hand-made cut: tight, with a few real breaths, and longer pauses
  only where the screen is doing something (typing, Claude working). `06_edl.py`, `cut-plan`.
- Short version for Reels, Shorts and TikTok: the finished video cut at a hook, plus a 5 s
  "Watch the full video on YouTube" end card showing his channel page. `13_short_cut.py`, `short-cut`.
  No long re-render: about 2 minutes in total.
- Thumbnail from his real photo, background removed only, in his channel's style. `14_cutout.py`, `thumbnail`.

### Made ready for the next video (2026-11-05)
- One command sets up a fresh session (`pipeline/setup.sh`): tools, three models, Remotion packages.
- Voice cleaning, B-roll fitting and the B-roll sounds are scripts now (`04b`, `10b`), not steps done by hand.
- `build_all.sh` and `finish_all.sh` chain the build and the finish; `12_check_final.py` listens to the result.
- The end card and thumbnail folder is self-contained (`pipeline/endcard/`).
- New skill `publish-copy`: title options, description with chapters, short caption, hashtags.
- Checked: the repo's own `02_align` + `06_edl` rebuild video 1's exact edit list from `project.json`
  alone; `04b` ran on his real recording; `10b` reproduced the B-roll slot and 12 sound cues; the
  thumbnail renders from the repo folder identical to the one sent. Not yet run end to end on a new video:
  `build_all.sh` and `finish_all.sh` (syntax checked; each step they call was run on video 1).

### To try on the next video (Anthony, 2026-11-06)
- **Studio background instead of his room.** A first test frame worked but was rough: a faint curtain
  fringe round his hair, a flat backdrop, and a light that did not match his face. For a good result:
  a better video cut-out (hair edges), a proper studio picture he makes in ChatGPT (write him the
  prompt), the backdrop's colour and light matched to his face, a 10 second test clip for him to
  judge before any full video. Build it as a style option next to `09c_soft_background.py`.
- **Shirt colour change** is possible (the model can find the shirt). A different garment is not,
  and it touches his body: ask first.

### Plans from Anthony (2026-11-06): keep making the content better
**1. His own background, improved (the "clean plate").** What he used to do by hand: take himself out of
his own background, improve that background, put himself back. The plan:
- Build a **clean plate**: the empty background, with him removed. While the camera is still, the
  parts of the wall he covers in some frames are visible in others: a per-pixel median over the
  frames where the person mask says "background" gives the empty wall. Areas he always covers get
  filled in (inpainting).
- **Several backgrounds in one video:** if he moves or the phone moves, build one plate per camera
  position (up to 4 or 5), and switch at the cuts. A video where he does not move needs one.
- **Improve the plate once, not frame by frame:** remove stains and marks, denoise, sharpen, brighten
  and lift the colour (an upscaling model such as Real-ESRGAN for real extra sharpness). Then put
  him back on top of the improved plate, every frame, with the person mask.
- Honest limits: a phone's soft background gets sharper and cleaner, but not studio-grade. A
  handheld phone drifts, so the plate must be aligned first. His edge (hair) needs a good mask.
- Build it as a style option next to `09c_soft_background.py`: test on a 10 second clip first.

**2. Better light at the source.** He is getting a light: a darker room, white light on his face.
That makes everything easier: a cleaner face, less fixing. A darker room is also what makes
coloured background light believable (it looked fake in a lit room).

**3. Voice: a mic, and the sound made to feel like a strong mic, still his voice.**
- He is getting a microphone. Whatever the mic, the chain makes it feel solid: noise removal (done in
  `04b_clean_voice.py`), a little low warmth for body, presence around 3 to 5 kHz, a gentle
  de-esser, compression, loudness. **No pitch or formant shift, ever.**
- Make a **voice profile** he approves: three versions of the same 15 seconds (natural, warm,
  broadcast). He picks one by ear. The choice goes in the repo and becomes the default.
- Honest limit: EQ and compression get a cheap mic much closer to a good one, but not equal. Mic
  distance (a hand's width from his mouth, slightly off to the side) matters more than any filter.

### Next job (Anthony, 2026-11-07): a voiceover video, no face
A test post about an election in Nigeria: an opposition party's questions to the president about how
funds were mismanaged. His voice read over screen recordings of the party's posts and 5 to 7 free
photos, with camera-shutter sounds, a film-style colour grade and his voice enhanced (still his own).
Order: he records the voice and uploads it, pastes the word-for-word transcript, screen-records the
posts and uploads them. I pick the pictures from the script, he approves, I build, he posts.
Ground rules proposed (to confirm with him before they become rules): questions stay questions and are
attributed on screen; photos are free-licence only, each licence checked and credited; no AI images of
real people or real events (AI only for generic, labelled illustration); private people's names in the
recorded posts are blurred. Make it a skill (`voiceover-edit`) once it works.

## Voiceover video 1 (2026-11-07)

- A new kind of video: his voice only. New skill `voiceover-edit` and scripts `vo_01` to `vo_04`.
- Breaths at every joint come from his own room tone, never digital silence.
- Every shot moves: alternating zoom in and out, a slow pan, a drifting backdrop, a band of
  light across each picture and each highlighted line, kickers that slide in.
- Shot changes: a soft 5-frame flash with a camera shutter. End card with a whoosh and a tick.
- Frames drawn in Python straight into x264: no Remotion needed for this kind of video.
- Version 2: our own music bed, ducked under the voice. Room tone fixed (no more voice at the joints).
  Pictures rise and leave with easing, cards float, the post floats while it scrolls with his reading.
- Version 3: pictures are short inserts on the exact words, then back to the post line being read.
  Pops (and a tiny swipe) instead of whooshes for graphics; shutter only on hook and end card.
  AI pictures for the commentary, prompts kept in `voiceover-edit/prompts.md`.
- Voiceover 1, voice: `04c_polish_voice.py` (pauses -64 to -83 dB, voice untouched), longer cut lead-in so no
  word starts with a tick, and the 25 ms delay of the cleaner measured and removed.
- Voiceover 1 was approved by him on 2026-11-08 at version 6. Best so far for a voiceover: start from it
  (skill `voiceover-edit`, scripts `04c`, `vo_01` to `vo_04`, pops, no music, short inserts back to the post).

## Life video 1: "Why Life is Beautiful" (in progress, 2026-11-25)
- First of a new series: his talking videos about life, filmed on the front camera with a mic.
- His loud first clip (21 dB hotter) levelled down to the rest before cleaning: both parts now match.
- Room tests: a cut-out with the selfie model showed a fringe and he rejected it. What worked:
  - **Option A**: no cut-out at all. Flipped, gentle tone, fine sharpening, corners darker and softer,
    the poster covered with the door's own surface (seamless clone from 200 px below, fitted shape).
  - **Option B**: his ChatGPT picture of the empty room behind him, edge from Robust Video Matting
    (clean, steady), the iPad and lap kept as filmed (the model drops them). A ChatGPT room is not an
    exact copy of the real one, so it can only replace the whole background, never patch a part.
- **Option B chosen and made calmer** (his notes): room darker (55%), less green (62%), warm, slightly
  soft, a pool of light behind his head and darker corners: the light is on him. Edge: Robust Video
  Matting, pulled in where he is solid and softened by a pixel, the old room's light taken out of the
  thin edge band, then a little of the new room's light wrapped onto his edge. No rim, no specks.
- Cuts: only the 3 approved cuts, each at the quietest 10 ms near its edge, all three checked by
  listening. Pauses shortened only where the sound is truly quiet and no word's middle is inside
  (a plain loudness test swallowed soft words like "and" and "a"). His pauses were already short.
- Speed left at 1.0: he speaks about 170 words a minute, already brisk.
- Reaction clips are now a library: `clips/CATALOGUE.md`, skill `reaction-clips`, `15_clip_scan.py`.
- Next job after this one: a vlog (his voice note over his own footage). The brief is a private Google
  Doc in his Video Editing folder, "Vlog 1 brief"; it names a client, so it never comes into this repo.
- Version 1 delivered (2:16, 1080 x 1920, 30 fps): calm ChatGPT room behind him, wide and close shots
  in turn at each sentence with a slow push-in, 5 picture cards and 3 reaction clips on their exact
  words (2 with their own sound and their own captions), title hook, 4 camera flashes, captions in
  his brand font. Checked: 20 stills, edge at 16 moments, 0 fillers, 96% word match, -14.6 LUFS,
  peaks -1.7 dB. Scripts kept in `pipeline/room/` for the next talking video in a room.
- Version 2 (2:03): speed 1.1; pauses at most 0.3 s; pictures and clips full screen with a quick settle
  then a slow push; zoom jumps every 1.6 to 2.6 s (1.0 s in the opening) up to 1.6x with a 0.12 s punch;
  kinetic captions from his samples; cinematic grade and darker edges; the 3 pictures he regenerated.
  Mix: a whoosh next to a shutter is dropped (the doubled click made the encoder overshoot to +2.6 dB).
  Checked: 20 stills, 0 fillers, 96% word match, -14.7 LUFS, peaks -1.5 dB.
- Version 3 (1:42): speed 1.3; the room back near his ChatGPT picture's own light (the calm comes from
  softness, not darkness); a clip in the first 4 s; Pawpaw removed (wrong moment). Joints: approved cuts
  spliced between matching sounds ("better | life", "you | should"), every joint a 25 ms equal-power
  crossfade with the length kept (fade out then in had left an audible dip); a zoom change at every cut;
  a 0.16 s zoom-blur whip into and out of every insert; caption shadows doubled so text reads on the
  bright curtain. Checked: 20 stills, 0 fillers, 96% word match, -14.7 LUFS, peaks -2.1 dB.
- Version 4 (1:56): his own room, softly blurred, poster blurred (no rim: the colours at his edge match);
  speed 1.3 then 1.1 from "even in times of distress"; his opening picture at 7 s; captions bright white,
  yellow, red, silver small words, Anton for some key words, a soft pop on every key word.
  Checked: 20 stills, 0 fillers, 98% word match, -14.7 LUFS, peaks -2.1 dB.
- Voice: `04c_polish_voice.py` now ends with a faint room bed, so no pause is dead silent (559 slices on the life video).


## Hospital vlog (voiceover video 2), 2026-11-26

- **Render time.** New `vlog_render.py`: 3 second pieces, cached by fingerprint, drawn on all 4 cores, joined with no
  re-encode. First render 4 minutes; one change 20 seconds (voiceover 1 took about an hour for any change).
- **Shots tied to words, not times.** A re-cut moved every picture in the first attempt; word numbers fixed that for good.
- **Soft blur.** A feathered blur that is fully blurred inside the box and fades out beyond it (the first version only
  half-blurred and the sign stayed readable).
- **Clean voice notes.** `vo_01_cut.py` now compresses pauses from the voice's peak when the recording's floor is
  extremely low.

## Hospital vlog version 2, 2026-11-27

- A name board is painted out cleanly (per-column colour from the board's own dark pixels) instead of smudged: it reads as a blank board.
- Screens full screen at 9:16, hero pages zoom in and out, photos have a push, pan and drift, long shots are split. 45 shots in 2:45 (mean 3.7 s).
- Generated pictures (Canva) cover "building my own software"; StellaXafe's own screen record plays only where he names it.
- The render cache is keyed on the renderer's own fingerprint, so a stale piece can never be reused.


## Hospital vlog version 3, and what came after (2026-11-27 to 2026-12-01)

- **Version 3 is the one he posted.** The board is painted out on its own four corners (nobody notices); StellaXafe appears as a screenshot where he names it
  and as a screen record the second time he talks about building software; "Forex" shows a trading screen; a pharmacy face gets a light blur.
- **Captions with personality** (`personality=True`): marker, tilt, light sweep, pulse, brand colours, side entrances.
- **A caption ideas bank** (`docs/CAPTION-IDEAS.md`): one idea per reference, a different mix per video. First banked idea: the walking highlight
  (`karaoke=True`), from "30 Bricks on Caption".
- **A handover that survives a wiped container**: `HANDOVER.md` rewritten; `pipeline/vlog_example/` holds the project steps.
- **Lesson about his words:** "study this for the next videos" is not a request to re-render a posted video.

## Business video 1, "Solving business problems" (2026-12-02), version 1 sent

- A talking head (6:14 raw) cut to 3:04 with NO pauses at normal speed (one slow stretch at 1.1), by his approved cut list.
- No-pause cut: every stretch quieter than -50 dB cut down to 0.05 s after a word and 0.08 s before the next (tighter
  clipped soft S and F onsets: "StellaXafe" came out "Felate"). Whisper's word spans are not trusted for this (they run over silence).
- His face video cut in one pass with the edit list (`pipeline/room/face_cut_clean.py`), flipped, the white table and the
  iPad case and stand cleaned by colour only (blotches gone, his hands and body untouched).
- The cached renderer now draws his face too (a `clip` shot of the cut face video, `ss` = shot start), plus two new things from
  his references: `stack` shots (photos drop in tilted with white borders and shadows, 1 to 3 at a time, the same picture twice
  for an object) and calm captions (`pipeline/room/calm_captions.py`: small white words at chest height, key phrases big in a
  marker font). A `snap` sound measured from his references (0.14 s, about 7 kHz), no flash, no shutter.
- Clip library 2: 42 reactions cut from his reference videos, mapped in `clips/CATALOGUE.md`.
- Checks: 20 stills, 1 flagged word (a quoted "Okay," = real speech), 0 silences over 0.25 s, 90% word match, -13.3 LUFS, peaks -1.8 dB.
- Canva: 5 pictures made, then the credits ran out again (`quota_exceeded`). Full size: put the media ids in a design
  (create-design with references), then export-design as JPG; media.canva.com and export-download.canva.com must be allowed.

## Business video 1, version 2 (2026-12-02)
- The hiss is gone: the voice is rebuilt from the raw file with one noise reduction pass and no room bed (the bed was the hiss in v1).
- Speed 1.1 across the whole video, no pauses: 2:49.
- Captions sit at chest height, below his face; big marker words wrap and shrink to fit the width.
- Spotlight: he stays as he is, the room is dimmed around his shape (MediaPipe mask, eroded and lightly blurred, so no halo).
- Hard cuts with a short punch-in, a quicker flash, the real camera shutter sound used sparingly.
- 3 photo stacks only, mixed with full-screen pictures.
- Checks: 19 stills, 0 silences of 0.25 s or more, 2 "Okay" flags (both quoted speech, kept), 0.93 word match, -13.1 LUFS, peaks -2.0 dB.

## Business video 1, version 3 (2026-12-02)
- Head steady: his eyes are tracked (`room/face_track.py`) and every face zoom is anchored on them (`anchor` in `vlog_render.py`).
- Spotlight without the hard line at desk height; the mask follows him faster (no trail).
- Desk clean saved as a recipe (`room/desk_clean.py`): case stains gone, stand smoother, table whiter; shirt and hands untouched; 0.17 s a frame.
- Bold voice finish (`room/bold_voice.py`): gate first, mud out, presence up, two compressors. A/B with added warmth sent for his choice.
- His 8 ChatGPT collage pictures placed on their words; stacks down to 2.
- Checks: 20 stills, 0 silences, 3 flags (two quoted "Okay", one "yeah" in an approved line), 0.90 word match, -13.1 LUFS, peaks -5.4 dB.

## Business video 1, version 4 (2026-12-02)
- Captions keep a capital "I" and "AI" (`room/caption_case.py`), in both caption styles.
- 5 hums ("mm") and one repeated word cut by exact source time (`work/extra_cuts.json`, read by `edl.py`). Whisper does not write "mm" down, so they were found by sound: low-frequency-only stretches in the gaps between words.
- Three original background tracks (`sfx/make_music.py`), because free-music sites are blocked from the container.
- Checks: 16 stills, 0 silences of 0.25 s or more, 3 flags (two quoted "Okay", one "yeah" in an approved line), 0.90 word match, -13.1 LUFS, peaks -5.5 dB.

## School vlog (voiceover video 3, 2026-12-03), version 1
- First video with real Remotion motion graphics: nine scenes (title, quote, "imagination is free", grade steps, salary bars, chips, names, split, ending) rendered with his words and used as full-screen shots. A scene carries its own text, so captions are switched off on it (`nocap` in `vlog_shots.py`).
- Students are minors: `face_blur.py` mode `main` blurs every face except the biggest track (Anthony); the whole track stays clear for its whole life. Sunglasses detection did not work on dark skin tones, so do not use it.
- Sounds vary by moment (`SFX_STYLE = "varied"` in `vlog_mix.py`): air whoosh on a scene, camera shutter on a change of kind, sharp snap with a flash, soft swipe on clip to clip, a warm tick when the ending lands.
- 12 minutes of voice cut to 2:56 at 1.2 times speed. 0 fillers, 0.95 word match, -13.2 LUFS, peak -3.5 dB.
- Lesson for next time: a clip or scene shorter than its shot goes black. Check `ss + shot length` against the file before rendering (scenes are now padded with a held last frame).

## School vlog version 2 (2026-12-03), after his notes on v1
- New skill `quality-loop` and `pipeline/17_quality_check.py`: nothing is sent until it prints ALL PASS. It caught the effects
  13 dB under the voice (the reason he did not hear them) before he saw this draft.
- The noise: the polish step's room bed, lifted about 20 dB by the voice finishing. Now: full RNNoise + tracking denoise, no bed,
  and a soft pause expander in `bold_voice.py`. Pause floor -63.6 dBFS.
- The story kept whole: 4:54 (his limit 5:00). Opens on a real photo of him with the students. 5 motion scenes in 71 shots.
  His 3 collages split into 12 pictures and used where they fit (the two boys, the girls, the A1 student).
- No face blurred. "Pornography" on screen, his word.

## School vlog version 3 (2026-12-03), after his notes on v2
- Voice cleaned with DeepFilterNet3 (`pipeline/04d_deepfilter.py`, a speech-cleaning AI model) instead of RNNoise. The short gaps
  between words now sit 57 dB under his speech (v2: 39). Pause floor -86 dBFS (v2: -64). His voice itself is not changed.
- Cuts found from the sound, not Whisper's word edges (`edl.py` quiet_edge): 0 clipped starts or ends (v2's cut had 11).
- Speed per sentence from his pace (`pipeline/pace.py`): 1.2, 1.25 or 1.3, so the slow parts no longer drag.
- "She" is shown as a girl: the girl raising her hand from his collage, then the real student at her desk.
- `17_quality_check.py` now finds the three things he had to name on v2 by itself: noise inside the talk (1b), clipped edges
  (10), uneven level (11) and slow sentences (12). Each limit was calibrated so v2 FAILS and v3 passes.

## School vlog version 4 (2026-12-04), after his notes on v3
- The hiss: the finishing compressors had lifted it 18 dB. One slow compressor and a high shelf now keep it where the
  recording has it (he: "the sound is better now"). Check 13 guards it.
- A hook first: his own line "...an addiction that I could not live without", a breath, then a dramatic entry (riser, deep hit, pull-back, no flash).
- Effects follow the picture: 11 different sounds, 19 loud shutters, none over a quarter of the cues (check 14).
- "Advising" said once (the Trump take he liked). "Telling them things" and "it's for free" cut.
- Caption fixes are now checked against what Whisper heard twice (check 15): caught "pressured"; "organic" restored.
- Approved by him as done (2026-12-04). Start the next voiceover vlog from this version: `vlog_shots.py`, `edl.py`,
  `cut_voice.py` and `make_caps.py` of `projects/school_01` are the templates (copy them; they are not in git, so the
  skill `voiceover-edit` describes each part).

## Thanksgiving, version 1 (2026-12-08): the first video edited with every decision ours
- A talking-head face video cut with the voiceover templates (`edl.py`, `cut_voice.py`, `make_caps.py`) plus a one-pass
  `face_cut.py` (same edit list, so lips stay in sync) with the soft background. 5:19 raw to 3:24 at 1.1 (per-sentence up to 1.2).
- Words he runs together are cut by exact source time (`CUTS` in `keep.py`) and each join is PROVEN by large-v3 and medium
  reading the joined pieces: "we [best] forget", "us [because] especially", "the [the] speed", "[a slide,] a slide deck",
  "my design [for the medical] for the [uh] hospital". Check 10 skips those proven joins.
- A clear ending: the last shot runs on 1 s after "Jesus is Lord" (`TAIL`), from his real footage, not a frozen frame.
- Three new motion scenes in `MotionRoot.tsx`, words as props: `Change` (before, struck through, after: cost, time, score),
  `Count` (0 to 3 softwares) and `Ticks` (prayers answered). Every scene is padded with its held last frame (check 5).
- StellaXafe shown as its real screen recording at each mention, avoiding the greeting and the support queue (phone numbers).

## Thanksgiving, version 2 (2026-12-08), after his notes on v1
- His recorded sound, NOT cleaned: only the cut (40 ms joins), a slow level ride and one gain (`level_voice.py`). One soft
  line lifted 2.5 dB by hand (check 11). Checks 1, 1b and 13 report only when `VOICE_AS_RECORDED=True` in `keep.py`.
- Two sounds only (`SFX_STYLE="calm"`): a camera shutter when a picture or app screen comes in, an air whoosh when a motion
  scene comes in. Nothing on face shots. 17 cues in 4:23.
- Calm pace: speed 1.0, longer breaths (`PAUSES`), his asides kept; only mistakes, repeats and fillers cut. 3:24 became 4:23.
- His own app clicked through for real: a local build of its repository with made-up data, a neutral "Demo Hospital"
  brand, record numbers re-prefixed, staff names swapped for plainly made-up ones, a soft ring on each tap. Recorded as
  3x screenshots joined with minterpolate (`pipeline/app_clickthrough/`), so it is sharp at full screen.
- Motion scenes draw real objects in SVG (phone, house, head and thought cloud, laptop, tablet, coin stack, stopwatch,
  shield with a filling ring): `Prayed2`, `Mind2`, `Three2`, `Coins2`, `Clock2`, `Shield2` in `MotionRoot.tsx`.

## Thanksgiving, version 3 (2026-12-09), after his notes on v2
- The "background noise" was ours: his phone file peaks +14 dB above full scale, and extracting it to 16-bit cut 5 percent
  of the samples flat (a crackle on every loud word). `04b_clean_voice.py` now lowers it to -1 dB peak first (24-bit), and
  `level_voice.py` works in float with a soft limiter at -1.5 dB. No compressor: it lifted the hiss band (check 13).
  The hiss band now sits 30.6 dB under his voice (v2: 25.4, the clipping had added harsh highs).
- "that we just forget" restored whole: the time cut removed "just" (misheard as "best") and the soft "f" of "forget".

## Competence Over Gender, version 1 (2026-12-13): his own cut, our captions, grade and calm animation
- A new composition, `pipeline/remotion/src/talk/TalkRoot.tsx`, builds the whole video over his own footage from one JSON:
  slow zooms per sentence, 4 mirror flips, headroom lines on a navy pill, three corner scenes (his video glides to the
  top-left, an SVG scene fills the rest: by nature, the gender/competence scale, Esther and Mordecai), and one-word-lit
  captions low on the screen. He is never off the screen. No sound effects.
- Grade "Natural" and his two named cuts ("eh", the repeated "between") in one ffmpeg pass on whole frames.
- His phone file was 14 dB over full scale: brought to -14 LUFS with a soft limiter, so it no longer crackles.
- Captions follow his transcript, with his line-by-line choices where the audio differs.

## Competence Over Gender v2 (2026-12-13)
- The Esther and Mordecai part now goes back and forth: corner with a picture (Esther fasted), full screen with a
  picture in the headroom pill (the king's court), corner again (Mordecai), full screen (the sealed scroll).
  No corner stretch sits half empty.
- 4 realistic generated pictures (Canva), in arched frames like old stone doorways, with a gold step-pattern band
  and a clay oil lamp: ancient shapes, not modern icons. Headroom pills can now carry a small picture (`img`).
- Canva tip: when its design-generation credits run out, swap a picture into an existing design with
  `edit-design` (update_fill on the page background) and export that page. Editing used no credits.
- Not kept: repainting his room (4 tests). On a handheld video it looked fake. Shelved at his request.

## Competence Over Gender v3 (2026-12-14)
- His ceiling idea: the whiter peeled patches brought down to one clean brown (`pipeline/room/even_ceiling.py`),
  measured once for the whole video. The brown behind his head barely changes, so nothing flickers. Only big
  stretches of ceiling count, so the shine on his face is never touched (the first try tinted his nose green).
  About 12 minutes for a 2 minute video, with no matting model.
- `pipeline/remotion/patch_render.sh`: re-renders only the changed seconds. 3 seconds took 2 min 20 s instead of a
  20 minute full render. Tested: every frame lines up with the full render (0.3 average difference, re-saving only)
  and the frame count stays 4036.

## Just start, version 1 (2026-12-22)
- Marker drawings on his real wall, with a stick man in his red shirt who acts out the story (`pipeline/wall_drawings/`).
- Two takes become one story: framing and light matched, so the change of take is hard to see.
- His real apps on a split screen, him below: the typed request, the question, the finished Word file, in step with his words.
- 5 minute full render instead of about 40.
- **Approved at version 1, no changes.** The best so far for a story told to the camera: start here.

## The first sketch story (2026-12-23)
- Full screen, all drawn: 20 pictures on coloured paper, each one acting out its sentence, and a made voice that is not his.
- Three kinds of page change (ink hole, marker rub, page turn) instead of plain cuts. Captions in a white pill with a marker swipe.
- Full render in under 4 minutes.
- What the reviewer caught: the best picture came at 4 seconds, now 1.5. A joke needs its ending on screen before the page turns.
- He watched version 2 and closed it: "We are done with that."

## Movement, version 2 (2026-12-23)
- Every word whole: short stops inside a phrase are left alone, and the final voice is read back by a tool that is not shown the script.
- Captions follow his chin, so they are never on his mouth.

## Ahead ahead (2026-12-23)
- A dark night recording made even from start to end: brightness, skin colour and grain. His own curtain stays, with soft blue and purple light on it.
- 51 drawings above his head, one for each thing he says, none used before.
- 5:23 of talking cut to 2:46.

## AI and Humans, video 1 (2026-12-30)
- 13 minutes of talking, read from a tablet, became 2:58 on one lesson. The software part became its own video.
- 28 full screen 3D pictures cover the moments his eyes leave the camera. Painted here for free, then moved like camera shots.
- The same man, robot and colours in most pictures, so they feel like one film.
- His own yellow wall, softened, with warm light on him.
- What the reviewer caught: 4 short glances, 3 pictures with faults, and an ending that faded too soon.
- He chose the version under 3 minutes.

## AI and Humans, video 2 (2026-12-30)
- Everyone in the pictures is clearly Black, and it cost no credits: all painted here.
- His arm on the cleaned table is steady, because the cleaning follows the edge the camera filmed.
- The last words sit on a deep golden moon, so they can be read, and the picture closes like the end of a film.
- Approved on the first draft he saw. Faults were found and fixed before sending.

## Expression video for the end of the year (2026-12-31)
Sent to Anthony, waiting for his verdict.
- First video with no talking at all: his face, a few big words behind his head, one short line in front, and the song.
- Every scene change sits on the beat of the song. The song plays again from a line that follows on, so the join is not heard.
- All light, doors, prints, broken pieces and gold flakes are made in code. No AI image and no paid tool.
- His lips keep their own look. Only the dark eyelids are lifted.
- A fresh reviewer looked at the frames before he did and found 12 faults. All were worked on before the final render.
- Do better next time: show him one close picture of his face, before and after, at the start. The lips were redone late because he saw them late.
