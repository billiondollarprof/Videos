# Lessons

Every note Anthony gives, with the date and where it now lives as a rule.
Newest at the bottom. Read this before every edit.

## Video 1: Clean your Gmail with Claude (2026-11-05)

| Note | Now lives in |
|---|---|
| Give me the raw videos, not my own cut, so you can make every cut yourself. | `vertical-edit` |
| Whisper may mishear my accent. Use my ChatGPT transcript for the words, Whisper for the timing. | `transcript-captions`, CLAUDE.md 5 |
| The screen share started at 0:58 on "So you open your Claude account". Ask for a cue like this. | `sync-recordings` |
| About 5 minutes. Cut over-explaining and repeats. | `cut-plan` |
| Keep the second telling of a point, not the first, when the screen already shows it. | `cut-plan` |
| End on the first "thank you". Do not keep the awkward line after it. | `cut-plan` |
| Blur names that are not mine, fully, in a greeting. | CLAUDE.md 5, `privacy-blur` |
| Every Gmail address: blur the start, keep "@gmail.com" so people see it is Gmail. Blur half of each name. The business account may show. | CLAUDE.md 5, `privacy-blur` |
| Use my website's colours: yellow, bright blue, navy, white. | CLAUDE.md 5 |
| Sound effects are important. Camera sound and camera effect at the start and towards the end. Those little professional touches. | `sound-mix`, `11_finish.py` |
| Background music: I add it in TikTok, then reuse that file on other platforms. | `sound-mix` |
| I want the skills to keep getting better. | `lesson` |

## Found while editing video 1 (not notes from Anthony, but they cost time)

- The face video and screen video drifted 0.19 s apart over 8 minutes. Measure drift along the whole length.
- The face circle first showed mostly curtain. Check the circle is centred on his face.
- The account chooser on the Google sign-in screen shows other people's names and emails.
  Always scan sign-in screens.
- Text reading at double size took 47 s a frame and found nothing more. Read at normal size.
- A mono file measures 3 dB quieter than stereo. Measure loudness on the stereo delivery.
- The raw voice sits near -27 LUFS. Boosting it 13 dB into a plain limiter left peaks at +4 dB
  after AAC encoding. `11_finish.py` now uses two-pass loudnorm and measures the encoded sound.

## Video 1, round 2 (2026-11-05)

| Note | Now lives in |
|---|---|
| Keep a record of every improvement, so the next video is better than the last. | `IMPROVEMENTS.md`, CLAUDE.md 1 |
| The phone's status bar (time, network, battery) must not show. Crop it out. | CLAUDE.md 5 (Look) |
| The video needs B-roll. Plan it yourself; ask me for a ChatGPT image only if one is needed. | `vertical-edit`, `IMPROVEMENTS.md` |
- Text reading misses words on a scrolling list (it read "Copy code: 852029" as "coe )"), and
  tracking the scroll locks onto the wrong row because rows look alike. For scrolling B-roll of
  an inbox or feed: blur the whole list lightly and keep only bars with nothing private sharp.
  Then check the bottom strip too: when the tab bar hides while scrolling, real emails show there.
- A flash timed in seconds left one unflashed frame (a flicker). Time flashes in frame numbers.

## Video 1, notes on version 1 (2026-11-05)

| Note | Now lives in |
|---|---|
| The first 5 seconds repeat "so your mailbox is full" with an awkward silence. Re-transcribe the opening carefully, start where he starts cleanly, and move the title there. | `cut-plan` (the opening gets its own careful pass) |
| Never write what the editing is doing on screen ("Speeding up"). On screen is only his message, the B-roll and what concerns the video. Speed-ups stay, silently. | CLAUDE.md 5 (Look), Overlays |
| His speech at 1.1 times speed. | CLAUDE.md 5 (Cutting), `09_build_tracks.py` |
| Cut fillers all through: "uh", "um", "eh", "so now", "alright", "so so", repeated starts. They are his own kind of fillers, not only the usual ones. | `cut-plan`, `filler` step |
| The face drifts right inside the circle when he moves. Track the face and keep it centred. | `People.tsx` face tracking |
| A little blur on my background before the screen share, and a soft light behind me, so the focus is on me. Keep it subtle. | `09c_soft_background.py`, CLAUDE.md 5 (Look) |

## Video 1, notes on version 2 (2026-11-05)

| Note | Now lives in |
|---|---|
| Remove every silence, completely. No gaps between phrases. Aim for about 3 minutes. | CLAUDE.md 5 (2a), `06_edl.py`, `cut-plan` |
| Do not speed up again once the silences are gone. | `speed-change` (1.1 stays) |
| The first frames are washed white (it was the camera flash on frame 0). | `11_finish.py`, CLAUDE.md 5 (Look 7) |
| Less blur on the background. The light did not show: darken the background a bit and use a coloured light, blue to red. (Tried, then reversed: see the next row.) | `09c_soft_background.py` |
| The coloured light looks fake because the room is not dark. Remove it. Tone the blur down and brighten the background a tiny bit. | `09c_soft_background.py`, CLAUDE.md 5 (Look 6) |
| "filling in, filling up" said twice. Cut the repeat. | `cut-plan` step 3 |

## Found while checking version 3 of video 1 (2026-11-05)

- The word-number cuts missed 4 tics ("Yeah,", "Okay," and two "right?"): his voice runs on from the
  tic into the next word, so the sound stayed in while the caption went. Cut tics by exact time.
- The small Whisper model heard "cool" for "full" and "jobs" for "junk". Check the final video with the
  medium model (`12_check_final.py`), and look at the sound level before blaming a cut.
- The only silence left in version 3 was the end card. A silence check must ignore it.

## Anthony's own cut of video 1 (2026-11-05)

He did not use version 3. He cut version 2 by hand, because version 3 "was too much... I actually needed that little silence".

| What his cut shows | Now lives in |
|---|---|
| Keep small pauses: "it gives room for breathing, even if less than 1 second". His cut: 60 pauses, 17 s in 3:27 (median 0.15 s). Fully tight (v3) felt rushed; v2's 82 pauses felt slow. | CLAUDE.md 5 (2a), `06_edl.py` pause rule, `cut-plan` |
| Longer pauses only where the screen is doing something: while he types, and when Claude starts working (long waits shortened from 10 s to 2 s and 0.8 s, normal speed). | `06_edl.py` (screen activity), `cut-plan` |
| He stammers a lot at the start: the opening needs a careful pass. He found it manageable. | `cut-plan` step 2 |
| He left an "uh" and an "um" in his own cut, and kept "filling in, filling up". Tics are his call: list them, do not hide them. | `cut-plan` step 4 |
| He wants a short version (about the first half) for Instagram, Shorts and TikTok that stops at a hook and sends people to his YouTube, and a long version for YouTube. No 35 minute re-render for that. | skill `short-cut` |
| End card: never show the subscriber count, never the whole channel. Only the header (photo, name, handle), in YouTube's red with a big play button and a sound. Do not tell people to find a "link in bio". | `short-cut` step 2, `pipeline/endcard/Root.tsx` |
| Thumbnail hook: "Stop deleting emails. Do this instead." beats "Claude does it for you" (that gives the answer away). Keep the verbs exact: Claude trashes, one conversation per call. | `thumbnail` |

## Notes for later, from Anthony (2026-11-06)

| Note | Now lives in |
|---|---|
| His voice must never be changed: it is unique. Only clean, balance and even it out. A little low warmth only if he has heard it A/B and approved. | CLAUDE.md 5 (Sound 0), `IMPROVEMENTS.md` plan 3 |
| He is getting a mic: make the sound feel like a strong mic, still his own voice. A voice profile he picks by ear. | `IMPROVEMENTS.md` plan 3 |
| He is getting a light: a darker room, white light on his face. | `IMPROVEMENTS.md` plan 2 |
| Prefer his own room, improved (cut him out, clean the empty background, sharpen, brighten, remove stains, put him back), over a replacement. One or several backgrounds depending on whether he moved. | CLAUDE.md 5 (Look 5a), `IMPROVEMENTS.md` plan 1 |

## Voiceover video 1 (2026-11-07)

| Note | Now lives in |
|---|---|
| Under 3 minutes. Do it once and do it well. Make it clean. | `voiceover-edit` step 3 |
| "Our papa" means the President: put it in quotes in the captions. | `voiceover-edit` step 6 |
| Follow the post's wording where he reads it. He said 33 states. Fix mishearings from what is on screen. | `voiceover-edit` step 6 |
| Repetitions: the first take is usually the mistake. Keep the later one. | `voiceover-edit` step 5, `cut-plan` |
| Do not fast-forward. Cut pauses but keep short breaths. | `vo_01_cut.py` |
| Animate the pictures: light flowing across, light zoom, movement on every shot. | `vo_03_render.py`, `voiceover-edit` |
| Record every step, and turn new work into a skill. | `voiceover-edit`, this file |
| No faces of people in pictures. | `voiceover-edit` step 7 |
| The screen share must read properly, with the phone top cut off. Show exactly the line I am reading at that moment. | `vo_02b_post_lines.py`, `vo_03_render.py`, `voiceover-edit` step 7 |

## Found while editing voiceover video 1

- A claim in his commentary (Benue) did not match his own research (Plateau). Cut it and told him.
- A false start (a restarted phrase) hid inside one
  2-second "word" in the raw times. Found with a loudness plot. Now `voiceover-edit` step 5.
- The filler prompt made Whisper invent "Obi," before each sentence of the cut voice, and call
  the first 28 s laughter. Check the cut voice without the prompt.
- Zooming a phone post cuts text at the sides. Posts get only a 4% zoom; the highlight carries the eye.

## Voiceover video 1, notes on version 1 (2026-11-07)

| Note | Now lives in |
|---|---|
| The opening showed the post. Open on a moving picture instead. | `vo_03_render.py` header, `voiceover-edit` step 7 |
| "Obi, Obi" at every joint. Cause: the room tone was one second taken from one spot, and that spot was his voice. Room tone is now built from the 200 quietest slices, and checked. | `vo_01_cut.py` section 3 |
| Gaps still a little too long. Pauses now 0.06 s inside a sentence, 0.16 s between, 0.22 s at a cut. | `vo_config.example.json`, `voiceover-edit` |
| Repeats were still in. Two were hidden inside words Whisper stretched over 2 to 4 s. Every raw word longer than 0.9 s is now re-listened to on its own. | `voiceover-edit` step 5 |
| Add music: without it the video does not flow. Our own music, made in code. | `music/make_music.py`, `vo_04_mix.py` |
| Motion was not top notch. Pictures rise from the bottom with a soft bounce while the old one leaves upward. Cards float and tilt. The post is a floating sheet that moves while he reads. Labels and caption words pop. | `vo_03_render.py` |
| A picture must arrive with the words it shows: the candle came in on the power line, before kidnapping was mentioned. Anchor each picture to the exact phrase it illustrates, not to the start of the sentence before. | `voiceover-edit` step 7 |
| "M" sounds and a repeat at the end. A cut had left half of "making" and an "um". Cuts are now set on the loudness plot, at the silence between words, never inside a word. | `voiceover-edit` step 5 |

## Voiceover video 1, notes on version 2 (2026-11-07)

| Note | Now lives in |
|---|---|
| While he reads the post, a picture is a short insert (2 to 3 s) on the exact words it shows, then the video goes back to the post, on the line he is reading, before the next picture. Pictures only stay long while he comments. | `vo_03_render.py` (`add(..., dur=, back=True)`), `voiceover-edit` step 7 |
| Pictures stayed too long. Make 2 to 4 AI pictures for his commentary (prompts in the skill). | `voiceover-edit` step 7 |
| Pops, not whooshes, for pictures in a voiceover (no camera, the pictures are graphics): a soft pop with a tiny air swipe when a picture arrives, a lower pop when it goes back to the post. One camera shutter on the hook and one on the end card. | `sfx/make_sfx.py`, `vo_04_mix.py` |
| The food came too early. Food on "delicious cuisine", the map on "Akwa Ibom", each short, with the post between. | `voiceover-edit` step 7 |
| The last word ("accountable") was cut off. The end mark was set on the loudness plot at the end of the last word, not after it. Keep 0.4 s after his last word, then a 0.3 s breath before the end card. | `voiceover-edit` step 4 |

## Voiceover video 1, notes on version 3 (2026-11-07)

| Note | Now lives in |
|---|---|
| I can only hear whoosh, no pop. Cause: the pops sat 18 dB under the voice, and a small air swipe under each one sounded like a whoosh. Pops now mix about as loud as the voice, with no swipe and no whoosh. After mixing, measure the pop level against the voice. | `vo_04_mix.py`, `sfx/make_sfx.py` |
| The music was not nice: "ting ting ting", fake. If no soft tone can be found, no music. Music is off by default. The code-made bed (plucks, hi-hats) is not good enough: for music, use TikTok's library or YouTube's Audio Library. | `vo_04_mix.py` (`--music`), `music/make_music.py` header |
| Pop, pop, pop on every transition, please. | `vo_04_mix.py` |

## Voiceover video 1, notes on version 4 (2026-11-08)

| Note | Now lives in |
|---|---|
| "This part cracked me up": show someone laughing, or his own laughing photo, not clapping hands. | `voiceover-edit/prompts.md` |
| Kidnapping line: show people being taken away by force (illustrated, invented characters, no blood), not a candle vigil. | `voiceover-edit/prompts.md` |
| "Playing opposition": one more picture, invented Nigerian politicians against the government, as a semi-realistic cartoon (his usual style for this). Invented characters are fine; real people are not. Inserts are quick. | `voiceover-edit/prompts.md` |
| Match each picture to the words, not the topic around them. | `voiceover-edit` step 7 |
| Remove the clapping hands and the candle vigil: they make no sense for the words. Laughter line: a picture of young Nigerians laughing, one laughing hardest, shown briefly. Kidnapping line: the illustrated picture of people being taken away. Opposition lines: ballot boxes, the chamber and the politicians facing the government, each a quick insert. | `voiceover-edit` step 7 |
| He names files by hand and not always in order: look at each picture and match it by what it shows, then say the mapping back. | `voiceover-edit` step 1 |

## Voiceover video 1, notes on version 5 (2026-11-08)

| Note | Now lives in |
|---|---|
| An underlying background sound and small cracks are still there. Voice cleaner, purer, without changing it. Even with no music it must sound nice. | `04c_polish_voice.py`, `vo_01_cut.py` |
| Cause 1: low rumble (120 to 250 Hz) in the pauses, lifted by the loudness step. Fixed by a gentle second clean-up: pauses went from -64 dB to -83 dB, voice level and tone unchanged. | `04c_polish_voice.py` |
| Cause 2: the "cracks". 67 of 91 pieces began with the voice already loud, because the lead-in was only 0.03 s, so the fade-in clipped the start of a word. Lead-in is now 0.07 s, tail 0.09 s, fades 12 and 15 ms. Now 5 of 91. | `vo_01_cut.py` |
| The polish step delays the sound by 25 ms. It is measured and removed in the script, so cuts do not move. | `04c_polish_voice.py` |

## Voiceover video 1, notes on version 6 (2026-11-08)

| Note | Now lives in |
|---|---|
| Opening picture: a semi-realistic AI picture of Peter Obi cooking a cap in a pot, as satire. He checked that satire is allowed. | `vo_shots.py` (his project), `voiceover-edit` |
| An AI picture of a real person carries a small "AI-GENERATED SATIRE" tag on screen, and he switches on the platform's AI label when posting. A tall picture is shown whole (`full=True`), never cropped through the joke. | `vo_03_render.py` (`tag=`, `full=`, `focus=`) |
| Two files can have the same name in his Drive ("ai 9"): check the creation time and say which one is used. | `voiceover-edit` step 1 |
| Dead air: the polished pauses rounded to exact zero (315 slices, 3 s). The cleaned source also has a few exact-zero stretches, and the "quietest slices" picker chose them. A faint continuous room bed (-76 dB) now runs under the whole voice, built from slices that are never dead-silent. Check: zero slices of dead silence in the cut voice. | `vo_01_cut.py` |
| A "pause floor" measured on the finished file is not comparable to one measured on the cleaned voice (pauses are mostly word tails). Compare the same metric on the previous version. | `voiceover-edit` step 11 |

## Life video 1, "Why Life is Beautiful" (2026-11-25)

| Note | Now lives in |
|---|---|
| A new series: talking-head videos about life, raw files in the Drive folder "Video Editing / Life". | `vertical-edit` (start from it) |
| He trims a little himself first. Still cut the awkward bits, and tighten the joins at the places he already cut. | `cut-plan` |
| He likes the camera shutter with the light flash: keep it for this series. | `sound-mix` |
| He has a mic now: the sound is good. Enhance it and remove any distraction, still his own voice. | `sound-mix` |
| Zoom in and out on his face through the talk (he uses it in his own videos): a punch-in or pull-out every few seconds, at phrase joins. | `vertical-edit` step 4 |
| Short reaction clips that land on certain words (the "surprise" clips in Nigerian videos) make it lively. He brings the clips; we never take them from someone else's video. Check the licence of each, and tell him plainly when a clip is someone else's copyright. | `vertical-edit` step 4 |
| Write him AI picture prompts for moments in what he says. | `voiceover-edit/prompts.md` |
| The video must feel lively and flow. Speed never above 1.1. | `speed-change` |
| His own background, cleaned up and made top notch, still real. Not a replacement. | `IMPROVEMENTS.md` clean-plate plan |
| His first 30 s came 21 dB louder than the rest (his editing app boosted one clip): measure loudness along the whole raw file and level each clip before anything else. | `sound-mix` |

## Reference videos (2026-11-25): three talking-head shorts he likes

- Two from one creator (podcast mic, bookshelf, warm light, shallow depth of field): a cut or zoom
  jump every 1.4 s on average. The frame jumps between wide and close at phrase joins.
  On certain words a 1 to 2 s clip lands: a film or Nollywood reaction, an icon card popping over his
  blurred picture, or a book cover on a grey gradient with a bold title. Then straight back to him.
  Captions: small bold white capitals low in the frame, the spoken word in grey-to-white.
- The third (a creator in front of purple lights and warm lamps): one take, no cuts, no inserts; it
  works on his energy and a lit, colourful room.
- Copy the ideas (pace, punch-ins, quick inserts on exact words, icon cards over a blurred him), never
  their footage.

## Life video 1, answers to the plan (2026-11-25)

| Note | Now lives in |
|---|---|
| Cut list approved: keep "a better life today", the second "you should be", the first and last "little things" (the saying is "little things that matter"). | his project `cut list` |
| Level the loud clip down to the quiet one, never the quiet one up. | `sound-mix` |
| Speed: 1.1 at most, and check first whether it needs any speed-up at all. Try 1.0 and 1.05 before 1.1. | `speed-change` |
| The iPad he holds should show some of the time, clean, with its logo visible. Close zooms may hide it. | `vertical-edit` step 4 |
| His room should look as if he sits further from the wall: more depth behind him. Still his own room, never a fake backdrop. The bookshelf sample was only to show how clean a room can look. | `09c_soft_background.py`, clean-plate plan |

## Life video 1, notes on the room test (2026-11-25)

| Note | Now lives in |
|---|---|
| The cut-out showed: a light fringe round his head, ear and shoulder, and the edge changed as he moved. Anyone could tell it was a cut-out. Nothing may show an edge, ever. Cause: the selfie model's edge is coarse, and the darker, blurred room no longer matched the light edge pixels. | `IMPROVEMENTS.md` clean-plate plan |
| The cleaned door looked smeared and blotchy (my fill-in of the poster and the noise removal). An area I fill in myself must look like the real thing, or it stays as filmed. | `IMPROVEMENTS.md` clean-plate plan |
| His idea: he makes the clean empty room himself from a screenshot in ChatGPT, we put it behind him, but it must never shake or look like a cut-out. | `IMPROVEMENTS.md` clean-plate plan |

## Life video 1, reaction clips and the flip (2026-11-25)

| Note | Now lives in |
|---|---|
| Clips he downloads (Nollywood and skit reactions) are a library for every video: catalogue each clip once, by time: the 1 to 2.5 s moments worth using, the expression, the words, and what kind of line each suits. Any agent reuses the catalogue instead of watching the clips again. | skill `reaction-clips`, `clips/CATALOGUE.md` |
| A picture made as a collage (several in one image) is cut into its single pictures. | skill `reaction-clips` |
| Flip a front-camera video so writing reads the right way, when it costs nothing else. | `vertical-edit` step 1 |
| A new Drive folder is private by default: ask him to share the folder itself ("Anyone with the link"), so every file in it can be downloaded. | skill `drive-footage` |

## Life video 1, notes on tests A2 and B (2026-11-25)

| Note | Now lives in |
|---|---|
| Option B chosen: his ChatGPT room behind him, with the video matting edge. | `IMPROVEMENTS.md` |
| A2: the patch over the poster shimmered and blinked. Cause: the blend was worked out again on every frame, so it changed with the noise. A patch must be computed once and held still (or tracked), never re-blended per frame. | `IMPROVEMENTS.md` (option A notes) |
| B: the room is too bright. Calmer atmosphere: the background darker and softer, less bright green, the light focused on him, a nicer, richer quality. Take the look from his reference shorts (warm, dark room, shallow focus, bright subject). | `IMPROVEMENTS.md` clean-plate plan |
| B v2 room approved, clip plan approved (wide eyes on "gap 2 people", "This is business!" on "sales", Pawpaw "no time for gossip" on "someone else's life"). | his project |
| The edge round his head, neck and shoulders still showed a light rim against the darker room. Blend it: take the old room's light out of the edge pixels (un-mix with the clean plate), then let a little of the new room's light wrap onto his edge. | `IMPROVEMENTS.md` clean-plate plan |

## Life video 1, notes on version 1 (2026-11-25)

| Note | Now lives in |
|---|---|
| Speed 1.1. | `speed-change`, his project |
| Pictures and clips fill the whole screen, as a screen of their own, his voice carrying on underneath. Never a card over his blurred picture. (His reference shorts do this.) | `reaction-clips` B.4, `vertical-edit` |
| Captions too plain: he has put caption samples in Drive to study. | `transcript-captions` |
| Still too bright: stronger corner darkening, softer light overall. | `pipeline/room/room_full.py`, `assemble.py` |
| Zooms too small and too slow: zoom in further and move faster, like his reference shorts (a jump every 1 to 2 s). | `vertical-edit` step 4 |
| Pauses at most about 0.3 s. | `cut-plan` |
| He will regenerate the 3 narrow pictures from the collage. | his project |
| Study the cinematic colour sample he put in Drive and take what enriches the look. | `study-reference` |
| The phone clip (crying girl) after "someone else's life" is the one he meant. | his project |
| The opening is too calm: the captions and things on screen must carry energy from the first second. If 1.1 still feels calm, try 1.2 or 1.3. | `vertical-edit` step 4, `speed-change` |

## His caption and colour samples (2026-11-25)

- **Caption 1** (a creator talking in a warm room): words build up one by one into a stacked phrase
  beside his head. Three voices: small lowercase, a big bold word, a glowing orange italic serif for
  the feeling word ("crazy text", "follow"). Key words in colour (yellow "LOOKS", red "BIG", glowing "LONG").
- **Caption 2** (a creator in a white room): one or two words at a time, large lowercase, soft shadow,
  above her head; emphasis in a small italic serif ("to deliver", "gatekeeping") or bold red ("not").
- **Cinematic colour sample**: warm rich skin, slightly teal shadows, muted colour elsewhere, soft
  contrast with highlights rolled off, dark edges; small captions with one peach accent word.
- Now in `pipeline/room/kinetic.py` (captions) and `grade()` in `pipeline/room/assemble.py` (colour).
  Built in our own code: no outside caption tool was needed. Fonts: Plus Jakarta Sans and Instrument Serif
  Italic (free, SIL Open Font Licence).

## Life video 1, notes on version 2 (2026-11-25)

| Note | Now lives in |
|---|---|
| Far better than before. | `IMPROVEMENTS.md` |
| The opening runs too long before the first picture or clip: put one in early (in the first 5 to 8 s). | `reaction-clips` B.2, `vertical-edit` |
| Pawpaw's "no time for gossip" came at the wrong moment and looked like a mistake: removed. A clip must answer the line just said, or it is left out. | `reaction-clips` B.1 |
| Too dark now: go back to the brightness of his ChatGPT room as it was given. The calm comes from softness, not darkness. | `pipeline/room/room_full.py` |
| Some joints flop (a cut not done cleanly): check every joint, and hide each cut with a zoom change. | `pipeline/room/edl.py`, `assemble.py` |
| Better transitions and zooms. Speed 1.3. | `assemble.py`, `speed-change` |

## Life video 1, notes on version 3 (2026-11-26)

| Note | Now lives in |
|---|---|
| Speed 1.3 is right for the opening (0 to about 28 s); from there to the end 1.1. Speed can change inside a video. | `speed-change`, `pipeline/room/edl.py` |
| The edge round him still reads as a shadow against the ChatGPT room. Try his own room again, cleaned and softly blurred; the poster blurred rather than patched (the patch looked messy). | `IMPROVEMENTS.md` clean-plate plan |
| Do not re-render the whole video for a local change: render only the parts that changed. | `pipeline/room/assemble.py` (chunks) |
| The opening is still a little slow: one more picture before the first one. | `vertical-edit` step 4 |
| Caption colours: no peach, no dim red. Bright yellow, white, bright red; silver is fine. The italic serif is hard to read: drop it. | `pipeline/room/kinetic.py`, `transcript-captions` |
| Captions that pop in get a small sound (a soft pop), as in his samples. | `pipeline/room/mix.py`, `sound-mix` |
| Plan for v4 approved. Fonts: he likes stylish fonts too, mixed (bold, italic, stylish) by what is said. Italics are fine. The rule is that everything looks good and reads easily. | `pipeline/room/kinetic.py`, `transcript-captions` |

## Found while finishing the life video (2026-11-26, a second session)

- **Process error, so it never happens again:** I rebuilt "Why Life is Beautiful" from an older work archive in Drive and
  sent it as "v4" (1:42). A newer session had already sent the real v4 (1:56) with all his version 3 notes in it. Mine
  was the old design (ChatGPT room, no own-room blur, one speed) and must be ignored. Before any build, read the newest
  handover first: the Drive doc "HANDOVER - read first (video editing)" and `HANDOVER.md` on the newest branch
  (`git fetch origin` then `git branch -r`), not only the branch you were given.
- The polish step (`04c`) left dead air in the pauses (559 slices of 10 ms on this video, 315 on voiceover 1). It now
  puts a faint room bed (-76 dB) in itself, so every video gets it; `vo_01_cut.py` skips its own bed when the polished
  voice exists.
- Scripts written in another session pointed at `/home/user/Videos/...` (capital V). Check paths first.


## Life video 1, notes on version 4 (2026-11-26)

| Note | Now lives in |
|---|---|
| The pop sound on a big caption distracts from the video. Reduce it a lot, or take it out, or use a sound that fits the video and does not pull the ear (not a cartoon pop). | `pipeline/room/mix.py`, `sound-mix` |
| The captions cover the face. Put them low, near the stomach and chest, never over the face. They must stay engaging: improve the styling, make them beautiful. | `pipeline/room/kinetic.py`, `transcript-captions` |
| New picture "appreciate little things" in Drive `Life/Pictures`: show it where he first talks about appreciating the little things, and animate it in. | his project (`assemble.py` card list) |
| Make the video cleaner and finer overall. | `pipeline/room/assemble.py`, `room_own_full.py` |
| Sound: he hears a voice breaking in the background. His phone app boosted the opening clip (0 to about 28 s): bring it down to match the rest. The rest is fine because he used the mic. Check the whole sound for breaking, clipping and joints. | `04b_clean_voice.py` step, `HANDOVER.md` section 5.3 |


## Voiceover video 2 (hospital story), notes (2026-11-26)

| Note | Now lives in |
|---|---|
| Blur a person's face only when they look at the camera. People who are not looking at it stay clear. The blur is soft, never hard or blocky. (This replaces "blur every staff face".) | `privacy-blur`, `voiceover-edit` |
| When he names a product (Amara, StellaXafe), show a phone-sized screenshot or screen record of it, animated in. When he talks about the app he built, play a walkthrough on a phone-sized screen from login to the home page. His face and the people he meets appear where he talks about them. | `voiceover-edit` |
| Say "millions of naira" in the voice only. No amount on screen. | `voiceover-edit` |
| Re-rendering takes too long. Render in cached pieces, use all cores, review a small draft first, do the full render once. Manage time and usage credits: every plan says what it will cost in time. | `voiceover-edit`, `pipeline/vo_03_render.py` |
| Background replacement must not show a halo, outline or shadow around his body, especially when he moves his neck. He bought lights. The new background must blend with a bright, well-lit talking head. | `pipeline/room/`, a future `room-replace` skill |


## Voiceover video 2 (hospital story), notes on version 1 (2026-11-27)

| Note | Now lives in |
|---|---|
| The pacing of the voice and sound is right: calm, not rushed. Keep it. | `vo_01_cut.py` settings, `vlog_mix.py` |
| More pictures in places: long single-picture shots feel thin. Cut them into shorter shots with different pictures. | `vlog_shots.py` |
| A hidden name must look clean, not rough: no smudge. Paint the board out so it reads as a blank board; keep a soft edge. | `vlog_render.py` `erase_text` |
| Screens are shown FULL SCREEN (the whole 1080 x 1920), not small inside a phone frame. Shoot app screens at 9:16 so they fit. | `vlog_render.py` kind `screen` |
| A landing page or hero section (Amara, StellaXafe) zooms in and out slowly, so it is not a still. | `vlog_render.py` zoom path |
| Photos of staff must move: stronger push and pan, a second crop for long shots, a little hand-held drift. | `vlog_render.py` photo path |
| Where he talks about building his own software, show generated pictures, not StellaXafe. StellaXafe appears only when he names it, with its own screen record at that moment. | `vlog_shots.py` |
| An iPhone screenshot: never blur its top. Crop the status bar and browser bars off, or leave it as it is. No phone-notch overlay on top of it. | `vlog_render.py` |


## Voiceover video 2 (hospital story), notes on version 2 (2026-11-27)

| Note | Now lives in |
|---|---|
| He says "proffer a solution", not "provide": a caption must carry the word he SAID, and the sense depends on it ("after I proffer, I build"). Whisper hears "proffer" as "provide": check every word that changes the meaning against what he meant. | `script.txt` of the project; `voiceover-edit` step 6 |
| A hidden name board must be painted out EXACTLY on the board's own shape. Never over the white parapet or the wall around it. Nobody should notice anything was covered. | `vlog_render.py` `erase_text` (polygon, not rectangle) |
| When he names StellaXafe use the SCREENSHOT (it shows "Private AI that already knows your company", so people understand it is an AI platform), not the screen record. | `vlog_shots.py` |
| Match the picture to the topic word: "Forex" shows a forex chart (a trading screen); "building software" shows the developer pictures; the screen record plays at the SECOND time he talks about building his software. | `vlog_shots.py` |
| Captions need more personality and interest, because a voiceover has nothing else to carry it: marker highlights, tilted key words, a light sweep, brand colours for product names, number emphasis, varied entrances. | `pipeline/room/kinetic.py` (`personality`), `transcript-captions` |
| A staff face (a woman at the pharmacy desk) gets a LIGHT blur: her face is not clear, but the blur is not heavy. | `vlog_shots.py` `blur_strength` |


## Reference studied: "30 Bricks on Caption" (a TikTok tutorial on text animation), 2026-11-28

Measured, not watched whole: 94 s, 576 x 1024, 188 words a minute, 7 pauses over 0.4 s, no dead air. Ideas only; none of its footage or graphics is copied.

| What it does | Rule for our captions |
|---|---|
| **Two layers.** A running caption low on the screen (about 80 percent down), and now and then a big "headline" in the middle for the one idea. | Keep our low caption. Add a headline layer for the key phrase of a scene. |
| **The running caption is calm:** all capitals, one bold clean sans (Inter or Poppins style), a dark outline, 2 to 4 words in one line, centred. The line stays still while he speaks it. | Calm and readable first. The movement belongs to the highlight, not the position. |
| **The highlight walks through the words.** White text; the word being said turns yellow, then the next, in step with the voice (checked at 0.1 s steps). Yellow is the "now" marker, not a decoration. | Karaoke highlight: the active word yellow, the rest white. |
| **The headline builds word by word, with font contrast.** "THIS" small wide white, "TEXT" huge wide heavy yellow, "animation." red soft italic serif. It appears on the spoken words and leaves with the phrase. Wide extended display face for the strong words, an italic serif for the idea word. | Headline: one small word, one huge word, one italic-serif word in red. Never more than 3 words, never every sentence. |
| **Emphasis is rare** (his own advice: "if every word is screaming for attention, your audience may not know where to look"). | A headline only for the few phrases that carry the point. |
| **Show the thing he talks about:** the fonts as a card on a dark grid, an editing app inside a phone on a dark grid, a "reply to comment" sticker as the hook. The low caption stays on the whole time. | Cutaways keep the low caption; use a dark grid backdrop for explainer screens. |
| **Transitions are short and bright** (an orange light swirl between the face and a cutaway). | Light flashes, short. |
| **His sound advice:** a soft ping or pop as each word lands "makes it satisfying". | Anthony disliked a pop on captions (2026-11-26): none, unless he asks. |


## Clean-up of a short talking clip ("Groove"), 2026-12-04

| Note | Now lives in |
|---|---|
| Asked: whiter teeth (the lower ones especially), a cleaner ceiling and wall, the broken side of the wall at the socket fixed, less noise. No captions, nothing added. | `pipeline/cleanup/` |
| The background clean-up made the video look WORSE ("maybe there is no need for the cleaning"). Smoothing and lightening the whole background looks processed. Keep fixes local (marks, the fitting) and leave the rest of the room as filmed. | `pipeline/cleanup/process.py` (the global step is off) |
| The teeth looked like a shaking blob around the mouth. Use an open-source landmark model for the mouth opening, never resample the picture, smooth the mask over time, and check consecutive frames for a shake before sending. | `pipeline/cleanup/teeth_mp.py` |
| He asked why we do not download an open-source tool for this instead of building it. Do that first: search for a proven open-source model, try it on his clip, then build only the glue. | `HANDOVER.md` section 2 |


## Business video 1, "Solving business problems" (2026-12-02)

| Note | Now lives in |
|---|---|
| Raw is over 6 minutes: cut to 3 minutes or less. Cut the silent stretch. | his project, `cut-plan` |
| No pauses at all for this video, no breaths: words back to back. | `cut-plan`, `pipeline/room/edl.py` |
| Shutter sound with the flash, as before. | `sound-mix` |
| Photograph style: pictures float in like photos in 3D (tilt, depth, a shadow), sometimes 2 or 3 stacked together. For an object he names, show it twice or more. | `pipeline/room/assemble.py` |
| Copy the style of the sample videos he uploads with each job. | `study-reference` |
| Be fast: render only the parts that change; plan once, edit in pieces. | `HANDOVER.md`, `pipeline/room/` |

## Editing tips he was given (2026-12-02), for ideas

Five editors a friend recommends studying: Steve Womack (shows how to make an effect from scratch),
AEO Visuals (South Africa, YouTube: effects for vlogs and cinematic content), Patrick Key (YouTube:
caption styles of every kind, real-estate style edits), Rubik ("king of cloning" edits, inspiration),
Vivian the Digital Creator. When he asks for a named effect, look for how these do it.

### Business video 1, his answers to the plan (2026-12-02)

| Note | Now lives in |
|---|---|
| No speed-up for this video. Remove every pause instead: no breathing room anywhere. | `cut-plan`, his project |
| The mic was far from his mouth: clean the sound harder (still his own voice). | `sound-mix`, `04b`/`04c` |
| No white flash light on scene changes, at the start or anywhere: unnecessary. (The shutter sound alone is not the problem.) | `pipeline/room/assemble.py`, `vlog_render.py` |
| Copy the caption style and the short sound effects of the new reference "What's going on with furniture these days" (and of "Great editing 01"); our short sounds are different from theirs. | `docs/CAPTION-IDEAS.md`, `sfx/` |
| The Nollywood reaction clips inside the reference videos (Kagan's and his own) are free to reuse in Nigeria (his decision): cut every reaction out, name it, and add it to the clip library as a map any agent can pick from. | skill `reaction-clips`, `clips/CATALOGUE.md` |
| Clean the white table top (spots) and the iPad stand's back in the business video, a little. | his project |
| Canva is connected again: use it for the pictures. | his project |
| He mentions StellaXafe at length: reuse the StellaXafe screen clip from the hospital vlog (in his client folder in Drive). | his project |
| Cut list approved (11 keeps). Instead of cutting "monitor and maintain", play that slower section at 1.1 so the whole fits in 3 minutes. Speed can be used on a slow section only. | his project, `speed-change` |
| His decision: use the American TV and film reaction inserts from the reference videos too ("Kagan is also not paying for it"). Risk told to him once: a platform can mute or remove a video for a well-known show's clip; keep each use short (under 1.5 s). | `clips/CATALOGUE.md` Library 2, skill `reaction-clips` |

## Business video 1, notes on version 1 (2026-12-02)

| Note | Now lives in |
|---|---|
| **The worst thing: a constant hiss ("CSH") under the whole video.** Find where it comes in, remove it, polish the voice properly and make it louder, background noise kept away. | `sound-mix`, his project `voice_final.wav` |
| Captions covered his face: lower them. The big words spilled off the screen ("OPEN FOR CONTRACTS"): every caption must fit the width, break a long one into lines. | `pipeline/room/calm_captions.py`, `kinetic.py` |
| Captions too small. Keep our animated captions (bigger, moving) and ADD the reference's idea: an emphatic word in its own bold style. A new idea never replaces the base look. Check his caption samples again. | `docs/CAPTION-IDEAS.md`, `transcript-captions` |
| The short sounds were weak and slow ("begging"), not sharp, not cinematic. | `sfx/make_sfx.py`, `vlog_mix.py` |
| The shutter sound and the flash are welcome when done well and not overused. | `sound-mix` |
| Zooms that slide his picture from top to bottom made it feel slow. Keep the framing steady; change it with a quick punch. | `pipeline/vlog_render.py` (face shots) |
| Speed 1.1 for this video. | his project |
| Light on him, the background dimmer, following his shape as he moves (a spotlight look). | his project face cut |
| Photo stacks overused: two or three times is enough. Mix it up: full-screen pictures, two pictures, a stack, a full-screen clip; zoom in and out, float. | `pipeline/vlog_render.py`, `vertical-edit` |
| Pictures: give him prompts; he makes them in ChatGPT as collages (4 + 1 per set) and pastes them in the chat. No Drive needed for pictures. | `voiceover-edit/prompts.md`, `vertical-edit` |
| The new snap sound sounded like "ta-ta-ta": wrong. Use the real camera shutter sound (as in his earlier videos and his references), with a flash, where a flash is worth it. Never the snap again. | `vlog_mix.py`, `sound-mix` |

## Business video 1, notes on version 2 (2026-12-02)

| Note | Now lives in |
|---|---|
| The sound is better but his voice must come out bolder: full, present, owning what it says, with no background noise. Still his own voice (EQ and compression only, no pitch or voice effect). | `sound-mix`, `pipeline/room/bold_voice.py` |
| His head drifted down the screen during zooms (the gap between his head and the top of the frame grew). Never: every zoom is anchored on his eyes, which stay at the same height on screen through every zoom level and push-in. | `pipeline/vlog_render.py` face shots, his project |
| He likes the spotlight (the room a little darker, the focus on him). But when he moves, a dash or band shows across the room: fix the mask, keep the look. | his project face cut, `pipeline/room/face_cut_clean.py` |
| Clean the white table and the iPad (case and stand) more, carefully, so they look clean. **Keep that clean-up as a saved recipe: he will reuse the same desk in other videos.** | `pipeline/room/desk_clean.py` |
| The StellaXafe screen showing a payment receipt is fine to show (a family payment, no issue). | his project |
| The ChatGPT collages arrived (2 sets of 4): use them sparingly, mixed full screen and stack. | his project |

## Business video 1, notes on version 3 (2026-12-02)

| Note | Now lives in |
|---|---|
| The video is clean now. Left: places where he says "mm" / "um" or repeats himself, most of all in the StellaXafe part. Find them by listening, list them, cut them. | `cut-plan`, his project |
| Captions: the pronoun "I" (and I'm, I've) must be a capital, and "AI" must stay "AI", even in the small lowercase style. Proper nouns keep their capitals. | `pipeline/room/calm_captions.py`, `kinetic.py` |
| He likes the caption look now (the running caption plus the big marker word on the interesting parts). Keep it. | `docs/CAPTION-IDEAS.md` |
| TikTok's saved background music sometimes fails him. Build a folder of background music that is free to use (licence checked) and a few nice sound effects that lift a video, in his Drive. | `sfx/`, `THIRD_PARTY.md`, his Drive |
| Next: a Life video, the same steps. | `HANDOVER.md` |

## Business video 1, voice A or B (2026-12-02)
| Note | Now lives in |
|---|---|
| He did not notice the two voice samples and hears them as almost the same. Decision: keep A (no added warmth). What matters to him: no background noise, no awkward sound, every sound controlled, studio-level shutter and effects. Do not offer a warmth A/B again unless he asks. | `sound-mix`, `bold_voice.py` (WARM stays off) |

## School vlog (voiceover video 3, 2026-12-03): his brief
| Note | Now lives in |
|---|---|
| A school vlog: he spoke to the SS3 students at his former secondary school. Files in Drive folder "vlog": `Ufuoma Sch.mp4` (22 min, silent, 1080x1920), 11 photos (two are HEIF: convert), `Sapele 9.m4a` (12 min voice note with his own retakes). Keep him in charge of sound and cuts; he leaves layout and motion graphics to the agent. | `projects/school_01` |
| Length: under 5 minutes, ideally 3 minutes or less (Instagram Reels and YouTube Shorts). Speed 1.2. | `speed-change`, this project |
| Clean the sound better than the hospital vlog. Cut his own retakes and slips in the voice note ("who cut this", "let's take it again", the several takes of the last line): keep the last clean take. | `cut-plan`, `voiceover-edit` |
| He wants real motion graphics, made by the agent in Remotion (animations and depictions of what he says), not only photos and captions. He said we had never used Remotion for the vlogs. | `pipeline/remotion`, `voiceover-edit` |
| Sounds must VARY: soft swoosh on a move, camera shutter on a photo, a sharper shutter where it fits. Never the same sound all the time. | `vlog_mix.py`, `sound-mix` |
| Give him prompts for 3 collages of 4 pictures (ChatGPT) for what he says. | `voiceover-edit/prompts.md` |
| Once the first video is right we do not fully re-render: use the cached renderer. | `vlog_render.py` |
| He offered to switch to Opus; the first full edit of a vlog is worth Opus. Tell him on the first line. | CLAUDE.md section 4 |
| Photos carry GPS in their data: never publish a photo file as is; the render re-encodes, so it is stripped. Students are minors: blur every face that looks at the camera, softly (REVERSED by him the same day: never blur faces). | `privacy-blur` |

### 2026-12-03, school vlog v1 (my own findings, no new note from Anthony yet)
| Finding | Where it went |
|---|---|
| Face blur must keep Anthony clear and blur students: use `face_blur.py main` on clips where he is the subject, `all` on crowd clips. Check a sheet of frames after. | `pipeline/room/face_blur.py` |
| Motion scenes that have their own text need captions off (`nocap`). | `pipeline/vlog_render.py`, `vlog_shots.py` |
| Check every clip is long enough for its shot (ss + length). | `vlog_shots.py` |
| The caption fonts live in `projects/*/work/*.ttf` (not in git): copy them into a new project's `work/`. | this note |

## School vlog v1, his notes (2026-12-03)
| Note | Now lives in |
|---|---|
| Make a skill that LOOPS until the video is right before he sees it, above all the sound. | `.claude/skills/quality-loop`, `pipeline/17_quality_check.py` |
| The voice still has a disturbing background noise (he thinks the mic). Remove it properly. | `quality-loop`, `sound-mix`, `04b_clean_voice.py` |
| Motion graphics are nice but TOO MUCH. Use them sparingly; mix them with pictures and real video sliding in. Where a picture tells it better (the two boys), use the picture. | `voiceover-edit` |
| Never OPEN on a motion graphic. Open on a real picture or video of him with the students. | `voiceover-edit`, `vertical-edit` |
| v1 cut too much: it skipped whole parts of the story. Length 3 to 5 minutes is fine; never over 5. Keep the story whole. | `cut-plan`, `voiceover-edit` |
| He did not hear the sound effects. They must be audible, on pictures flipping and sliding in, fitting each moment. | `vlog_mix.py`, `sound-mix` |
| Do NOT blur anybody's face (students included). He never asked for it. Reverses my earlier rule for this kind of video. | `privacy-blur`, `face_blur.py` header |
| Show his real words on screen: "pornography", not "unsafe content". Do not soften what he said. | `voiceover-edit` |
| Use the pictures he sends (collages) in the video. | `voiceover-edit` |
| Business video 1 is already uploaded by him: nothing more to do on it. | `HANDOVER.md` |

## School vlog v2, his notes (2026-12-03)
| Note | Now lives in |
|---|---|
| Background noise is STILL easy to hear: the main issue. The voice must be clear. | `quality-loop` (noise under speech, not only pauses), the voice chain |
| Some cuts are too tight: the start of a sentence does not come out, and it makes the sound feel inconsistent. | `cut-plan`, the project `edl.py`, `17_quality_check.py` (clipped starts, level jumps) |
| Picture must match the words: "she" (a girl imagining A1) was shown with a boy. Match gender and subject. He can make a new picture from a prompt if needed. | `voiceover-edit` |
| Speed: some sections are slower than others. Not one speed for all: 1.2 where he is normal, 1.3 where he is slow, so the pace feels even. The check must find slow sections itself. | `speed-change`, `17_quality_check.py` |
| The quality check must be sophisticated enough to find these by itself (noise, clipped starts, uneven pace), without him naming the places. | `quality-loop` |
| (agent, 2026-12-03) A check must be calibrated on the version he complained about: it must FAIL that one. The first "noise under speech" check scored v3 worse than v2 and was replaced. | `quality-loop` ("When a check is wrong") |

## School vlog v3, his notes (2026-12-04)
| Note | Now lives in |
|---|---|
| Background noise is STILL there, and the cleaning seems to have made the sound worse. Work on the sound first, one step at a time. Cause found: the fast compressors in `bold_voice.py` lifted the hiss band 18 dB against his voice. Now one slow compressor and a high shelf. | `bold_voice.py`, `17_quality_check.py` check 13, `sound-mix` |
| Cut "telling them things" in the "advising kings and presidents" part. | project `keep.py` |
| Cut the "it's for free" line there: it did not land (he meant imagination is free). | project `keep.py` |
| Keep the example "advising people like President Trump", then go straight on. | project `keep.py` |
| A caption was wrong at "organic nomenclature" ("understanding...", my wrong spelling fix). Every caption word must be checked against what he said. | `transcript-captions`, `make_caps.py`, check 15 |
| Effects sounded like one whoosh only. Mix them by moment: a LOUD camera shutter he can hear, swipe, pop for things popping up, short ticks when several pictures show in a row, swoosh for something coming in, a short sound with every flash, a zoom sound where the picture zooms in. | `vlog_mix.py`, `sound-mix` |
| The opening needs no flash: a more dramatic entry instead. | `voiceover-edit`, `vlog_shots.py` |
| Open with a 1 to 2 s HOOK: a curious or controversial line he says later in the video, put at the very start, so people stay to understand it. | `voiceover-edit`, `short-cut`, `cut-plan` |
| (2026-12-04, on v3b) The sound is better now (gentle finishing). | `bold_voice.py` |
| "Advising" must be said once only in that part: keep the take "advising people like President Trump" (it came out better), cut the other "advising kings/presidents". Never keep two takes of one word close together. | project `keep.py`, `cut-plan` |
| (2026-12-04) He said "feel pressured to abandon their dreams" (Whisper heard prejudged/prejudiced). When a word is unsure, ask him: he knows. | `make_caps.py` |
| (2026-12-04) School vlog v4 approved: "everything is done". The recipe that got there: DeepFilterNet voice, gentle finishing, cuts from the sound, speed per sentence, a hook he picks, effects by moment, `quality-loop` until ALL PASS. | `voiceover-edit`, `quality-loop`, `IMPROVEMENTS.md` |


## Clean-up of a short talking clip ("Groove"), notes on version 2 (2026-12-04)

| Note | Now lives in |
|---|---|
| Version 2 looks okay. Still background noise: remove it entirely if possible without it sounding awkward; look for a better open-source noise remover. | `pipeline/04d_deepfilter.py` (already in the repo from the school vlog), `pipeline/cleanup/README.md` |
| A cut he made before "Thank you, Jesus" shows: make it flow as if there was no cut. | `pipeline/cleanup/morph_cut.py` |
| The bottom of the teeth is manageable but not clean: make it cleaner without a blob, a shadow or anything fake. The landmark method he liked stays. | `pipeline/cleanup/teeth_mp.py` (lower-teeth rule) |


## Clean-up of a short talking clip ("Groove"), notes on version 3 (2026-12-04)

| Note | Now lives in |
|---|---|
| In the first 5 to 10 seconds the teeth around the mouth look like a little blob or a shake. Check it. | `pipeline/cleanup/process.py` (fade in and out), `teeth_mp.py` (loose rule only grows out of teeth) |
| The noise remover cut his SINGING off at the ends of notes while his mouth was still open ("my life, beautiful sea"). Keep the singing; every other thing stays the same. | `pipeline/cleanup/restore_tails.py` |
| Cut the ending one second after "Thank you, Jesus". Do not leave it hanging. | `pipeline/cleanup/README.md` |
| A rule for the future: a speech-cleaning model treats singing, humming and laughing as noise. Check long notes by level before sending, not only the room noise. | `HANDOVER.md` |

## Thanksgiving video, his brief (2026-12-08)
| Note | Now lives in |
|---|---|
| "Make all the decisions yourself": the cut, speed, captions, motion graphics, language, length. Loop until it looks and sounds nice. Volume is fine; clean and shape the sound a little. | `vertical-edit`, `quality-loop` |
| When he talks about StellaXafe or the hospital software, show the real app being clicked through (screen recordings). No client name may show. | `vertical-edit`, `privacy-blur` |

## Thanksgiving, his notes on version 1 (2026-12-08)
| Note | Now lives in |
|---|---|
| Remove the sound cleaning: "the original sound was better". Leave his recorded sound as it is (only the cut and the loudness). | `vertical-edit`, `sound-mix`, project `cut_voice.py` |
| Too many sounds; a "pew pew" one is a distraction. Keep ONLY the sound when a picture comes in and the sound when a motion graphic comes in. | `vlog_mix.py` (`SFX_STYLE = "calm"`), `sound-mix` |
| The hospital platform must be shown clicked through for real: an agent did it before for a video about it. Check the repositories and record it. No client name on screen. | `vertical-edit` (app click-throughs) |
| The cutting felt like chaos or noise, maybe rushed or cutting words. A calm, reflective video is not rushed: cut only mistakes and long silences, keep his natural pace and breaths, normal speed. | `cut-plan`, `speed-change`, project `edl.py` |
| Motion graphics should draw real objects (a phone in SVG, a house), not only text boxes. | `MotionRoot.tsx`, `vertical-edit` |
| (v2, found by me) Demo data in an app can hold names that look like real staff: read every name on screen and swap them for plainly made-up ones before recording. | `pipeline/app_clickthrough/README.md` |

## Thanksgiving, his notes on version 2 (2026-12-08)
| Note | Now lives in |
|---|---|
| The first "forget" did not come out whole. Cause: a cut by exact time sat on its soft "f" (and the word removed was "just", misheard as "best"; the join read "we don't get"). Before cutting a word that runs into the next one, let large-v3 AND medium read the join AND the uncut original: if the uncut original is a clean sentence, do not cut. A soft first sound (f, s, h, th) shows in the high band only, not in the loudness. | `cut-plan` 4b |
| He still hears "background noise" and blames the mic. Found: the cause was OURS. His file peaks at +14 dB above full scale (AAC can hold that); taking the sound out to 16-bit cut 5 percent of the samples flat, a crackle on every loud word. Now the sound is lowered to -1 dB peak before it is written (24-bit). Level only, his voice unchanged. A before/after was sent. | `04b_clean_voice.py`, `sound-mix` FIRST |

## Competence Over Gender, his brief (2026-12-13)
| Note | Now lives in |
|---|---|
| He may cut the silences himself. Then: no cutting, no speed change, and the sound is left alone (no cleaning, no level change beyond what the export needs). | `vertical-edit` (the kind of video) |
| Colour grade his talking videos: a calm, natural grade (in the style of CapCut's film looks), skin kept true. | `vertical-edit` |
| Animations: never take his video off the screen entirely. Use the headroom at the top, or shrink his video to a top corner, animate in the free space, then bring him back full. Animations in Remotion. | `vertical-edit` |
| A calm video: few or no sound effects. | `sound-mix` |
| Movement: subtle zoom in and out; now and then a mirror flip at a cut, never so often that it gets busy. | `vertical-edit` |
| The grade: "use your judgment, like well-edited videos online". Chosen: Natural (face brightest, skin true, yellow wall and red shirt toned down a little). Show 3 looks on one still only when unsure. | `vertical-edit` |
| Caption words where Whisper and his transcript differ: he decides line by line (he kept his own "Esther fasted", took the audio's "A woman", "she went", "When the king", "worth it"). Send the numbered list. | `transcript-captions` |
| Even on a video he cut himself, a filler ("eh") and a repeated word ("between between") he names are cut by exact time, proven by large-v3 and medium, on whole frames. | `cut-plan` 4b |
| (Found by me) His phone file came in at +0.3 LUFS with 13 percent of samples over full scale: brought down to -14 LUFS with a soft limiter (volume only), else it crackles on every phone. | `sound-mix` FIRST |

## Competence Over Gender, his notes on version 1 (2026-12-13)
| Note | Now lives in |
|---|---|
| He likes it calm. | `vertical-edit` (a video he cut himself) |
| A corner scene must not hold the small screen for long with half the space empty (Esther: the right side stayed empty until Mordecai came). Go back and forth between full screen and the corner, each corner stretch only while its drawing is filling. | `TalkRoot.tsx`, `vertical-edit` |
| Story moments can use a few (about 4) small generated pictures in a matching style (ancient, for a Bible story), and the drawn shapes should match the era (ancient Jewish and Persian shapes, not modern icons). | `vertical-edit` |
| His room: wants a cleaner ceiling (a white POP ceiling, or the existing ceiling made one even pure white), an ash/grey wall instead of yellow, a darker curtain and background, him still bright, like a studio. Never an outline, rim or shadow round him. Asked for the research on how others replace backgrounds, once and for all. | `IMPROVEMENTS.md` background research |
| Room test: the curtain must NOT go dark (keep its own colours, at most the room's gentle dim). The ceiling must be one even white right up to the wall: no darker band or smudges at the corner where it meets the wall. | `pipeline/room/recolour_room.py` |
| Room test 2 (2026-12-13): the ceiling near his head "shakes" as his head moves (the ceiling edge was guessed from what his head left visible), and there is a light outline on the wall round him. It must look like the room was **painted**, not removed or replaced: keep the room's own light, shading and texture, change only the colour. Nothing near him may move when he moves. | `pipeline/room/recolour_room.py` |
| He will film on a tripod from now on, so the room paint gets easier: paint the empty room once, put him over it. Save every method so it is used again next time. | skill `room-paint` |
| Room test 3 (2026-12-13): when he raises his head, the ceiling line behind his head "blinks" (the whole line jumps on and off), and it looks fake. Every line in the room must stay locked to the room for the whole video, frame after frame, whatever his head covers. | `pipeline/room/recolour_room.py`, skill `room-paint` |
| Room test 4 (2026-12-13): "It's not working... forget about it. Don't do it again. It's better it doesn't look clean than looking fake." The room repaint is dropped. His room stays as filmed (with the video's normal grade). Do not repaint, replace or re-colour his room again unless he asks for it himself. At most a gentle clean that cannot create edges or lines. | skill `room-paint` (shelved), `vertical-edit` |
| His idea for the ceiling (2026-12-14): do not whiten it (the brown part behind his head would flicker). Instead bring the whiter, peeled patches down to match the brown, in one cleaner, even brown, and leave the part behind his head alone. | `pipeline/room/` |
| Drive files do NOT need to be set back to Restricted (2026-12-14: "It's not like I'm hiding it"). Stop reminding him. | `drive-footage` |
| Render time makes editing hard (2026-12-14). Keep every change round short: render only the part that changed, and show quick previews before the full render. | `vertical-edit`, `quality-loop` |
| Reference "Bad Habits" (2026-12-16, ideas only, never copy): a 117 s animated explainer. Part 1 is an illustrated story (wolf, knife, snow) with camera pushes and colour grades. Part 2 is a black screen with a plain stick figure on a grey floor, and small icons that pop in for each idea (button, scales, slot machine, bed, phone, heart, hourglass, fire, chain). One caption word at a time, small, centred, white, key words in yellow. The picture changes about every 1 to 3 seconds. Part 2 is fully reproducible with Remotion, free. | `docs/ANIMATED-VIDEO-OPTIONS.md` |
| How we work, from his answers (2026-12-22, after reading the Opus 5.6 tips article). 1) A video he will post gets ONE review round before he sees a draft: build it, a fresh reviewer helper looks at the frames and lists what looks fake, fix the worst, then show him. 2) Long jobs: one line of plan first, then a short update at each big step or slow render. 3) Big jobs: give the rough time, the model tier and the effort level, then WAIT for his yes. 4) Extras: fix tiny faults in the same file and say so after. Bigger extras go in a short list at the end, untouched. Never touch his footage, face or voice this way. 5) Checks: run what changed once. Do not re-render or re-test parts that passed (render time makes editing hard). 6) Give a goal and how it will be judged, leave the steps open. | `vertical-edit`, `voiceover-edit`, `quality-loop`, `CLAUDE.md` |

## "Just start" (his story, two takes), his brief (2026-12-22)
| Note | Now lives in |
|---|---|
| Two takes of one story: take 1 is the base. Take from take 2 only what it says better or what take 1 leaves out. Never say the same point twice. Rearrange so it is structured and engaging. | `cut-plan` |
| No breath between phrases: words back to back. But never cut into a word ("make sure not to cut out any place where my word is"). | `cut-plan` 4b, `quality-loop` check 10 |
| Where he searches for a word out loud ("that column... is it a cell? No. The row"), keep only the right one: here it is "row" (one member per row; it turns from red to green when the message is sent). | `cut-plan` 3 |
| In his transcript, "amuses", never "abuses". | captions |
| Plan approved (2026-12-22): order hook, start, learning, mess, turn, now, close; about 4 minutes at 1.1; both takes flipped so the shirt reads correctly; "I reached out" is the true version, "they reached out to me" is cut. The wall stays as filmed. Drawings go on the empty wall beside him. | his project |

## Just start, version 1 (2026-12-22)
- A fresh reviewer found what I had passed: drawings touching his face when he leans in, a naira sign that read as "NO",
  an app screen left blank for 10 seconds, endings gone in half a second. Now `render.py free` measures his face through the
  whole scene, and every payoff is checked for how long it stays.
- Colour matching two takes: a full match greyed his face. A third of the way, as plain light, is enough.
- A tic that runs into the word before it stays in. Never risk clipping a word to remove a "yeah".
- His apps are filmed from their practice screens with made-up names, in a copy, never the live app or a client name.
- **His verdict (2026-12-22): version 1 approved as it is, the first time a version 1 needed no changes.** "The drawing is the
  attention grabber... it's kind of giving you the proper imagination of the scenario that is being played out." The drawings
  work because they draw themselves while he talks and act out the exact thing he is saying.

## "Just start", his notes after watching version 1 again (2026-12-23)
| Note | Now lives in |
|---|---|
| The table beside him looks dirty: make it pure white, or wood. The camera never moves, so the table is repainted in a fixed shape and only its grey pixels change. | `pipeline/wall_drawings/look.py` |
| Always colour grade. He asked for a little blue light, or blue to purple, on the room. Three looks were sent as a short moving test before any full render. | `look.py` |
| Lips look too dark, face may need a light clean: automatic only, never by hand. The lips are warmed, the shine is calmed. Skin tone and face shape are never changed. | `look.py` |
| Rendering that takes up to an hour is discouraging. | short tests first, then one full render |
| He is open to music in the file when TikTok has nothing good. | waiting for his track |
| He chose look C (2026-12-23): blue light turning purple on the wall, white table, warmed lips. Set with `LOOK=purple TABLE=white`. The whole video was compared with version 1 frame by frame: no blinking on the wall or face (`blink.py`). | `render.py`, `look.py`, `blink.py` |

## The first sketch story, from a written script (2026-12-23)
| Note | Now lives in |
|---|---|
| He likes the drawings best of all: "I like those drawings, those sketching, the way you would do it. Make it engaging, colourful, nice." | skill `sketch-story`, `pipeline/sketch_story/` |
| Voiceover that is not his, and music in the background. | `voice.py`, `mix.py` |
| Under 3 minutes. | one line per picture, speech at 1.1 |
| Version 1: an AI voice saying "I" does not work, everybody knows it is AI. Make it a story ABOUT Anthony, quoting him, then advice for somebody just starting out. "You never truly know what you're capable of doing until you start." | skill `sketch-story`, step 1 |
| Version 1: the voice was too slow and flat. He wants nuance (the rise and fall of a real speaker). | skill `sketch-story`, step 2 |

## A mistake we missed on "Just start" version 2, already posted (his note, 2026-12-23)
| Note | Now lives in |
|---|---|
| When he raised his hand, his palm had blue patches (0:39 to 0:41), "almost unreal". Cause: the coloured light finds the wall by its colour. His palm is much paler than his face, so it was taken for wall. We checked the face and the wall, and never a frame with a raised hand. | `look.py` header, skill `vertical-edit` |
| Next time there is any coloured light: cut the whole person out first (body, arms, hands), so the light can only land behind him. Then look at EVERY raised hand, palm open, beside the frame without the light. Never deliver without that. | same |
| The posted video is not re-edited. | |

## "Perfect the way I am" (his story, three takes), his brief (2026-12-23)
| Note | Now lives in |
|---|---|
| Three takes of one story: take the best parts of each and build one whole video. V3 carries the story, V1 and V2 start better. No breath, no silence, no repeats, same shape as "Just start". | `cut-plan`, his project |
| He asked for krokro (rough cast) on the wall, saw the painted one and said: "It looks fake, just make it like the previous video. No krokro and don't forget the table" (2026-12-23). So: **never paint a new wall.** His real wall as filmed, blue light turning purple on it, dimmed as on "Just start", and the table wiped to clean white. | `pipeline/wall_drawings/room.py` |
| Check the hands whenever light or colour is added. Now the wall is a separate picture behind a full cut-out of him, so its colour cannot reach his skin. | `pipeline/wall_drawings/base.py` |
| Soft light and smoothness on the face. | `base.py` (`soft`) |
| Clean the table every time. A cracked switch or fan regulator on the wall: remove it, or replace it with a new one. | `vertical-edit` |
| (Found by me) A colour rule for "old wall between arm and body" also matched his palms, twice. Look at the moments where the mask jumps most (`gsheet.py`), not only at an even spread. | `pipeline/wall_drawings/gaps.py` |
| (Found by me) Put a still from the last approved video beside the new one before rendering: the new light was too bright, and that is only seen side by side. | `pipeline/wall_drawings/README.md` |
| (Found by the reviewer) A thing behind him that is half cut out (his chair) looks like a torn patch. Keep it whole or take it out whole. | `pipeline/wall_drawings/base.py` |
| (Found by the reviewer) No empty wall for more than 2 seconds just before the main proof; words of a drawing must clear his head while he says them. | `pipeline/wall_drawings/README.md` |

## "Movement" (a story told at his desk, one take), his brief (2026-12-23)
| Note | Now lives in |
|---|---|
| Use what was made better on the last video. Whiten the table every time. | `vertical-edit` |
| The switch and the fan regulator on the wall: "keep the wall bare", or whichever looks better. Taken off, with his own wall in their place. | `pipeline/wall_drawings/remove_switch.py` |
| (Found by me) A plain copy of the wall over the switch showed as a faint lighter box. Spread the light in from the edges first, then check with the contrast pushed up. | `remove_switch.py` |
| (Found by me) At a desk the old colour rule marked the white table as "gap". One bright wedge at the bottom, against a dark sleeve, has its own rule. | `pipeline/wall_drawings/gap3.py` |
| (Found by me) Measure sound levels on a float WAV (one that keeps decimals). On whole numbers the quiet parts measured wrong. | `cut-plan` |
| (Found by me) A Drive file that is private downloads as a small sign-in page. Check the size and the type before starting. | `drive-footage` |
| (Found by me) He leans in, so a caption at a fixed height landed on his mouth. Measure his chin through the whole video and set the caption height under it before the last layer. | `transcript-captions` |
| (Found by the reviewer) Bright wall in the small gap between arm and body looks like a hole in him. Low in the frame, put that gap in shadow. | `pipeline/wall_drawings/README.md` |
| (Found by the reviewer) A drawing said "while you sleep", which he never said. Words on a drawing are his words, or they stay off. | `pipeline/wall_drawings/README.md` |
| He watched version 1: "It's good, but there are places where you cut off my word" (2026-12-23). A "to" ran into the next word, and "their" was gone. Short stops inside a phrase had been squeezed, soft last letters dropped, and my check knew the script so it did not notice. | `CLAUDE.md` 2b, `cut-plan`, `pipeline/wall_drawings/cut.py`, `hear_blind.py` |

## "Ahead ahead" (2026-12-23), filmed at night in front of his own curtain

| Note | Now lives in |
|---|---|
| No point changing the background: the curtain is his, new that night. Introduce the lighting, soften the light on his face, "let the light not be too much on my face". | `pipeline/wall_drawings/base_night.py` |
| Cut silences, repeats and the places where his words are mumbled. He expected under 3 minutes. | `cut-plan` |
| (Found by me) A phone filming at night gets darker and redder minute by minute. Measure his face every 40 seconds and give every moment the brightness and colour of the start. Then his skin is the same brown all through. | `base_night.py` (`gain`, `colour`) |
| (Found by me) The cut-out took bright curtain leaves for him, so coloured light would have blinked there. A leaf is yellow-green, skin is red-brown: test the colour, and never test his face. | `base_night.py` (`leaf`) |
| (Found by me) Coloured light left a purple line on the edge of a white vest. Bright, colourless cloth keeps its own edge. | `base_night.py` |
| (Found by me) When his face fills the frame, the drawings go above his head and the top of the background is dimmed all through, so white lines read on a busy pattern. | `pipeline/wall_drawings/README.md` |
| (Found by me) His phone recorded far over full scale. Decoded as decimals the sound was whole. Never decode a loud file to whole numbers first. | `cut-plan` |
| (Found by me) His raised hand and a vest strap turned purple: the blue palm again. Skin colour and white cloth now refuse the coloured light anywhere in the frame, even where the cut-out misses them. Check every moment a hand comes up. | `base_night.py` (`his`) |
| (Found by the reviewer) Dark footage lifted all the way showed black specks, red blotches and chalky shine on his skin. Lift it part of the way, take the specks out first, and give the face one even colour taken from his own skin. Compare at full size with the recording, not on small stills. | `base_night.py` (`quiet`, `even`) |
| (Found by the reviewer) Words that finish writing just as the scene ends cannot be read. Have them whole at least 0.6 s before the drawing goes. | `pipeline/wall_drawings/README.md` |
| **His note on version 1 (2026-12-24):** no coloured light on his curtain or his singlet. "We'll only be using the color lights when we have a wall." With anything else behind him, the background and his clothes keep their natural colour. | `CLAUDE.md`, `README.md` |
| **His note:** the original light and the original sound were better than mine. "You shouldn't touch the audio." Use the recording as it is: no light, no cleaning, no compressor, no sound effects, natural speed. Only turn the volume down as a whole. | `CLAUDE.md`, `audio_untouched.sh` |
| **His note:** words still cut short, the worst one a last word that was missing completely. "If he's saying a word, allow the word to finish." The speech-to-text check had written the missing word in by guessing. Check with `sounds_all.py`, which writes only the sounds that are there, on the recording and on the cut, and compare the two. | `cut-plan` |
| (Found by me) Whisper puts word ends 0.2 to 0.3 s too early. Set every edge from the sound level, never from Whisper's times. Look at starts too: two pieces began on the tail of another word. | `cut-plan` |
| (Found by me) Drawings read on a busy natural background with a soft dark edge round their own lines. No need to dim the background. | `README.md` |
| He likes: the drawings, and repeats of the same point cut down to one. | `cut-plan` |
| **He sped version 2 up to 1.1 himself, to about 2:55** (2026-12-24). A talking video for the short platforms ends under 3 minutes. Say the length before the long render. | `cut-plan` |

## A calm prayer video (his brief, 2026-12-24)

| Note | Now lives in |
|---|---|
| Hook: about 15 seconds of the part that touches the heart, then a short silence with a sound coming in, then the video starts. The hook part also stays in its own place later. | `cut-plan` |
| Calm means natural speed and breathing room. In up to 3 heavy places, leave a longer silence so the listener can reflect. | `cut-plan` |
| A small laugh or a clap is part of him. Never cut it. A transcript does not show it, so listen for it. | `cut-plan` |
| Filmed in daylight: no blue or purple light. Dim and blur the background slightly so the eye goes to him, with no edge or bubble round his body. A curtain keeps its colour. | `CLAUDE.md` |
| **His note on the first rough cut of the prayer video (2026-12-24):** I took out 9 of his lines to get under 3 minutes. "Bring them back, all of them. They are the ingredients that make it make sense. Otherwise it will look robotic." Asides, small stories and "I don't know how" are what make him sound like somebody talking to you. Cut only stumbles, words said twice in a row, and silence. **The time limit never outranks his sentences**: if the words alone are longer than the limit, say so with the number. | `cut-plan`, `CLAUDE.md` |
| If the video is too long, the hook goes first, before any of his lines (2026-12-24). | `cut-plan` |
| **Background for the calm video (his correction, 2026-12-24):** grey was meant for the wall paint only, never over the curtain. When the wall alone cannot be done well, leave the room as it is: his own wall and curtain in their own colours, the light on them turned down, a slight blur, and the focus on him. | `CLAUDE.md`, `pipeline/wall_drawings/README.md` |
| **A draft he watches is a whole video (2026-12-24):** "This one does not even have subtitles, does not have the sketches." Subtitles, drawings, picture and sound are all in before he sees it. A half-made step is checked by the agent, or shown as one still picture that is clearly called a still. | `CLAUDE.md` section 6 |
| Close to 4 minutes (3:59) is fine for a prayer video when all of it is him talking (2026-12-24). | `cut-plan` |
| **A patterned curtain dimmed and blurred "looks like it is dirty" (2026-12-24).** Dim only the plain wall. The curtain keeps all of its light and its own colours, with at most a touch of blur (2.5 px). | `CLAUDE.md`, `pipeline/wall_drawings/room_soft.py` |
| **Repeats go, even inside a prayer (2026-12-24).** A sentence, an idea or a request he already made is said once. Keep the clearer one, remove the less clear one. When both are clear, keep the one with quiet on both sides. His own sentences that say something new still stay. List what was removed. | `cut-plan` |
| **A word he struggled with (2026-12-24):** take it out. If the meaning needs it, close the gap round it instead. | `cut-plan` |
| **Captions are checked against the sound, not only his transcript (2026-12-24).** Two listeners (Whisper and wav2vec2) on every doubtful place, then what makes sense. You and Your get a capital when he speaks to God, like Him. Pidgin stays Pidgin. | `transcript-captions` |
| (Found by me) Two sentences joined with no breath run into each other ("God the reason" was heard as one word). Leave about 0.2 s between sentences at every join, then listen to 3.6 s round each join. | `cut-plan` |
| (Found by me) A colour rule run over his face eats into shiny skin. Find the outline of his face first, clean only outside it, and only cloth that touches the background. | `pipeline/wall_drawings/README.md` |

## 2026-12-24 and 25

- **After a jump in his own recording, check every frame for a glow round him** (`pipeline/wall_drawings/glow.py`). The outline from before the jump stays for a few frames. It was in Prayer of Humility for 9 frames and two checks of stills missed it.
- **A promo with no talking (his brief for the Ahead Ahead group):** people must understand it just by watching. People taking action, few words, energy, his crayon on paper look, 30 to 45 s, landscape for YouTube.
- **Build so a change never means redoing the whole video** (his words: "you're not going to edit the entire video"). Each scene is its own file. See `pipeline/paper_people/`.
- **When he gives a song from two videos, use only the sound**, join it on the beat, and leave out TikTok's own jingle at the end of each.
- **Answer the viewer's question straight away** (his note on the group video): after "Declare it" people ask "why should I?", so "You don't have to share the details" comes next, big, zooming in, and stays long enough to read.
- **Give every text a little longer** than feels right to us. 45 to 50 s is fine for a promo.
- **Make it alive from the first second**: a whoosh, a camera move, sounds on what you see.
- **End a promo with a call and a voice**: a calm, deep advert voice ("Stop procrastinating. Join us."). He allows "link in my bio" or "on my profile" for the group video.
- **Never cut or repeat a song where somebody is singing** (his note: "the song stopped halfway"). When he gives two parts, play part 1 whole, then part 2 whole, blended on the beat. If the video is longer than the song, repeat only the beat before the singing starts.
- **An advert voice must flow** (his note: "as if it was counting the word"). About 3 words a second, one breath into the next. The name of the group or brand is said slower and louder than the rest, never rushed.
- **Say the brand name in the voice line**, and show him the phrase before it goes into the video.

## 2026-12-30, "AI and Humans" (his brief)

- **When he read from a tablet, the viewer must never notice.** Take out the parts where his face is away from the camera. Where a good word was said while he looked away, keep the word and cover it with a **full screen illustration**. When he looks at the camera, the small drawings above his head stay.
- **Never cut a word, and let every word finish** (said again). Little gaps between sentences: small, not zero.
- **Under 3 minutes** for this one, with a small speed-up at the end if it needs it.
- **Light on his face softer, never too much.** His reference is a TikTok look: warm, low contrast, soft skin tones, darker room.
- **His own yellow wall, softened, is better than the grey one.** The eye goes to him.
- **No transcript needed from him.** Use what the video is about to correct a word that sounds wrong. He asked for a skill that does this.
- **(Found by the reviewer) A 1 second return to his face between 2 pictures is where his eyes still drift.** Run one picture into the next, and stay on his face only when he holds the camera for longer.
- **(Found by the reviewer) Look at every painted picture for heads, legs, hands and floating things** before it goes in, and paint it again if one is wrong.
- **The last picture carries his closing words**, held about 3 seconds, so the lesson lands.

### His notes on "AI and Humans", video 1 (2026-12-30)
- **"Please leave the original audio the way it is."** The 1.1 speed tool blurred the start of every word, so he sounded far away, on a bad speaker. His own sound now goes in as recorded. `check_sound.py` proves it, piece by piece, on the finished file. He raises the volume himself in VN.
- **More vivid means more scene changes.** A new view about every 2 seconds: him, him closer, a picture, the picture closer. Nothing over about 4 seconds.
- **Fast paced, but never cut a word.** Only silence gets shorter. The soft end of a word stays. Listen to the finished sound again after every new cut.
- **The ending must feel ended.** Use his own closing words from the recording if he has them, then a closing picture that shuts, like the end of a film.
- **"Remember the last time we always cleaned the table."** The rule was in the old recipe, and a new recipe was used without reading the old one. The rules for every video now sit in `CLAUDE.md` section 5 as a list to tick before the first render. He had to wait for a second full render because of this.
- **The Bible's pages count as the table.** Any white thing that looks dirty is cleaned, even if it is dimmed afterwards.
- **His face looked dull.** The soft light had flattened it: the recording itself was livelier. Now a soft lamp on the face only, more contrast, and his skin's own colour back. Side by side with the recording before every render.
- **A lamp behind him that turns slowly from blue to purple, on his own yellow wall.** Blue straight into yellow makes grey, and he does not want grey, so the blue fades out through purple. It runs on the finished video's clock, so it does not jump at a cut.
- **A small speed-up without touching the sound (his idea, 1.025).** `slim.py` lifts out single repeats of a held vowel and slivers of silence. Word starts are never touched. The amount needed is length divided by length wanted: 3:10 to under 3:00 is 1.055, not 1.025. Say the sum before starting.
- **(Found while checking video 2) Look at his eyes every 0.3 seconds on the finished cut**, not only where his head turns. Three moments with his eyes down had slipped past the head check. `eyes.py` makes the sheet.
- **Do not write the same words above his head and again on the next picture.** Once is enough.
- **"There's nothing like trial and error" with paid credits.** Free tools first, then a price check, then one paid take. The rules are in `CLAUDE.md` section 5a.
- **The people drawn must be Black, and the voices Nigerian**, because that is who he makes the videos for. "Brown-skinned" in the prompt was not enough: video 2's pictures were painted again with "Black Nigerian, dark brown skin".
- **Just under 3 minutes was the length he liked** (video 1, the version at 1.055). He felt he had been speaking too slowly.
- **"It's making my elbow shake"** (his arm on the cleaned table). The table was being wiped up to the edge of the cut-out of him, and that edge moves a few pixels in every frame. Now the wipe follows the edge the camera filmed: how white a pixel is decides how much is wiped, and where the Bible lies nothing is blurred. After any work next to him, look at 6 frames in a row, close up, beside the recording. One still never shows a shake.
- **Choosing a voice sample for cloning** (measured 2026-12-30, 9 of his recordings side by side). His phone with no mic was the most open and had almost no distortion. The clip mic crackled on loud words. A clone also copies the mood, so the sample must be him talking as in a video, not reading a notice: 1.5 to 2 minutes, one room, no hesitations. Never process the sample.
- **"I'll record with my face and talk. If I don't record my face, it's a voiceover, then use the cloned voice."** So never offer a generated video of him again. The rule is in `CLAUDE.md` section 5a.

## Launch trailer from his own drawn pictures (2026-12-30)
- **No paid video tools for this kind of job: only his cloned voice, one take.** Everything else is made here for free. The whole voice cost under 200 credits.
- **"Generate some images and add to it... make it more warm."** Ink and watercolour paintings (FLUX.2 klein, free) on the same cream paper as his drawings: divide the painting by its own paper colour, then multiply it into his paper, and fade the notebook edges. It looks like one sketchbook.
- **"They should understand what they watched."** Every spoken line needs a picture that shows that thing. The reviewer caught "templates" being said with no template on screen.
- His drawings are cut into pieces and moved, never redrawn. Put the pieces back together and compare with the original before animating.
- His own story shows hands and things only. Faces are the people the video is for.
- The song goes low when he talks and comes up when he stops. Every move lands on the beat. Drop the song for the turning point and bring it back on the hit.
- Text on screen needs at least 0.8 s after it lands. Also give him a copy without the song.
- **"The heavy sound, we couldn't hear it properly because the music was covering it."** Deep hits live below what a phone speaker can play. Give every heavy hit a knock and a body between 300 and 3000 Hz, dip the song about 7 to 9 dB for a moment under each hit, and measure effect against song in the 300 to 8000 Hz band, not the full sound.
- **A story needs the turn.** "Things broke, people said no, then a client paid me" skipped how he got better. Check the script for what changed between the problem and the win before making the voice.
- **Adding a line to a finished voiceover:** make only the new line (one take), match its loudness, and put in one whole bar of the song so every later hit stays on the beat. Before cutting, listen for a small first word sitting before a pause: a cut by loudness alone dropped the "I".

## Story first advert for his own product (2026-12-31)
- **"Please make sure that any text you put on screen is readable, legible text."** For every video. Captions at least 60 px high on a 1080 wide frame, a clean font, strong contrast with a dark backing. When a real app or TV screen is shown, move close enough that the line that matters can be read on a small phone, and say it in the caption too. Check by looking at the frame shrunk to 360 px wide.
- **Move in close on phones and TVs.** In a tall video a whole phone in somebody's hand is too small to read. Push in slowly until the message is about the width of the frame, and make the picture dark behind the caption.
- **One caption leaves before the next one comes.** Two captions fading at the same moment sit on top of each other and neither can be read.
- **Contact details stay fully visible for at least 5 seconds.** Count from the moment the last line is solid, not from the start of the end card. Keep them above the bottom fifth, where the apps put their own buttons.
- **The picture must do what the line says.** On "he looked up", his eyes must come up. Check the clip frame by frame against the words.
- **Never ask a video tool for "film" or "film grain".** It added scratches and dust we then had to clean off.
- **One short bought clip is enough.** Free paintings, moved slowly like a camera shot, carried the rest. A silent clip cost half of the estimate.
- **Real screens go on a painted dark TV or phone**, in their own shape. If the painted TV has the wrong shape, change the painting, never the screen.
- 2026-12-31: **People sit the way real people sit.** A TV goes at eye level, the head stays straight and the neck relaxed. If somebody has to bend to see a thing, move the thing, not the neck. Fix the cause at the first note: a TV hung too high cost three rounds of bending his head.
- 2026-12-31: **Eyes must land on what the line says.** On "until he looked up" the viewer must see the eyes start low and lift. Check the gaze in the close shot and from behind.
- 2026-12-31: **Names and messages must match on every screen.** The same guest, room and words on the TV, his phone and the staff phone. Use the real app with made up data for a missing screen, never a drawing.
- 2026-12-31: Playing a clip backwards can give the movement you need for free (eyes going down becomes eyes coming up).
- 2026-12-31: When he asks for words (a caption, a title), put them in the last message in full. Words sent in the middle of the work may not reach his screen.
- 2026-12-31: **Change only what he named.** When he asks for one fix, keep the room, the furniture, the colours, the size of things and the lighting exactly as they were in the video he liked. Measure the new frames against the old video before rendering. Do not repaint a whole scene to fix one thing in it.
- 2026-12-31: **The TV hangs on the wall, big and flat**, at eye level. Not on a stand.
- 2026-12-31: Before replacing a picture, save the old one under a new name and look at the saved copy. A backup that already exists may be an older picture.
- 2026-12-31: **How a straight head looks from behind.** The back of the neck shows above the collar, the hairline is low and neat, and the crown swirl is out of sight. If the crown faces the camera and there is no neck, he looks bowed. Check this in every shot of a person's back.
- 2026-12-31: When he says "only this", fix that one thing, then compare the new video with the old one frame by frame to prove nothing else changed.
- 2026-12-31: **A bowed head is mostly about the ears.** On a level head seen from behind, the ears sit near the middle, the crown is out of sight, and there is a long straight neck above the collar. Low ears make him look at the floor, however long the neck is. Lean: 5 degrees, 10 at the most.
- 2026-12-31: **His eyes go where the screen is.** Seen from behind, his ears should be in front of the TV screen, not at its bottom edge. Set the head first, then move the TV a little so every line of its text sits above his head.
- 2026-12-31: "Same image, only the posture" means the same angle, TV, bed and light. Never offer a new angle instead.
- 2026-12-31: **Picture first, video only after his yes.** When a picture inside a video is being corrected, send the picture and wait. Do not start the render, even when it is free. He stopped one that began without asking.
- 2026-12-31: When the screen goes up, his head tilts up a little with it. From behind, that shows as the hairline coming closer to the collar and a soft fold in the neck.
- 2026-12-31: **Use a ruler before guessing at posture** (his idea). Draw an upright line from the midpoint of the shoulders, then measure the midpoint of the collar, neck and head against it. A drift of 8 pixels was enough for him to see a bent neck. Fix the drift, and leave the shoulders alone unless he asks.
- 2026-12-31: Raising or squaring the shoulders to fake good posture looks like a shrug. He rejected it.
- 2026-12-31: **Posture reads from the side, not from behind** (his idea). Hours went on the back of a head; one new picture from beside his arm (ear, cheek, neck and shoulder in one line) settled it. For a person looking at a screen, start with a three quarter back view, the screen still flat to the camera, and his head beside the words, never under them.
- 2026-12-31: Show the still and wait for his yes before rendering, even when the render is free.

## Expression video: his face, big words, no talking (2026-12-31)
- **No AI image and no AI person.** Only his own recording, his own photos, and words, light and moving shapes made in code.
- **Words are part of the picture.** Not small talking head captions. One big word behind his head, one short line low in front. A few words at a time, in his own order of ideas.
- **Every cut lands on a bar of the song**, and his expression matches the line being sung. Leave out the parts where he moves the camera. Avoid old clips where he wears a vest.
- **Never let his lips look painted** ("its original form is better than a painted lip"). Keep their own colour, lines and shine, with only a breath of warmth. The dark eyelids can be lifted gently towards his cheek colour. The eyebrows stay black. Find the dark skin by its colour, not only by the face finder: with his head back or his hands on his chin, the finder draws the lips too low.
- **Use the photos he gives.** He notices when some are left out. Choose the good ones and put something round them (a print, a ring of light, a door).
- A photo cut out and moved over itself shows a second face behind. Move the person and the background together, or paint the person out of the background first.
- When the words thank other people, the picture should show other people if he has given one.
- Bright light behind his head eats his hair. Keep the light golden, not white, and the rim soft.
- Thin elegant letters lose their thin strokes on a phone. Use the sturdier cut of the font for every small line ("Him" read as "IIim").
- To repeat a short song, join on the beat at a line that follows on, and listen to the join for whole words.
- **Words on screen must be easy to take in** (his note on the first version). No line that has to shrink to fit: break it into 2 or 3 short lines at the same good size (about 105 px on a 1080 wide picture). Long lines come in earlier, so they stay longer. Keep the small joining words (to, for, and, in), they help the reader.
- People he thanks follow each other straight away: pastor, then family and friends, then the new people he met.
- Check the bottom of a cut-out: a raised knee with a gap beside it looks wrong. Fade it into the dark, or choose another moment.
- A change of words does not need the whole film again: render only the changed scenes and join them to the rest.
- **One strong word beats a second sentence.** He cut "That addiction is defeated": the number breaks, SHATTERED jumps out of the break and flies into the screen to open the next scene. Do not say the same thing twice.
- **His signature picture** (big smile, red striped shirt, yellow and green room) belongs on the words about himself. Use it as it is: only the background is removed.
- **Thank-you moments need character.** Each group (family, friends, new people) gets its own colour, a big bold word that flies in, and its own sound. Do it inside the same length of video.
- **A person he thanks by role can have their own photo**, shown as it was taken, never placed beside him as if they stood together. One family photo can stand for the whole family.
