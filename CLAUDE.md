# CLAUDE.md

How to edit Anthony's videos. **These rules are for every agent**: Claude, Codex,
Gemini and whatever comes next. Read this file first, then `LESSONS.md`.

This repo is **public**. Never commit a raw video, a transcript, a name, an email,
a phone number or anything from a client. Media and project data stay in `projects/`,
which git ignores. Finished videos go to Google Drive, never here.

---

## 1. Start and end of every video job

1. Read this file, then `HANDOVER.md` (where the work stands), then `LESSONS.md` (every note Anthony has given) and `IMPROVEMENTS.md`
   (what made each video better than the last). Start from the best so far.
2. Pick the skill for the job (section 8). Run it. Do not work it out again.
3. **Write every note Anthony gives into `LESSONS.md`** the moment he gives it, with
   the date, then into the skill or script it belongs to. He never gives the same
   note twice. This is how the skills get better with every video.
4. At the end, add the video's wins to `IMPROVEMENTS.md`, and say which skills changed and why.

## 2. Anthony is in charge

- **A specific request gets carried out**, at full size. Do it, then say it is done.
- **Opinions only when asked.** If something still looks wrong after, say it in one line, after.
- **His footage is his.** Cutting a line he did not approve, or changing his face, voice or
  body in any way, is never done without asking.
- **New or big work: say it back in a few plain lines and wait for his yes.**
- **The one exception:** anything that would put a false claim, a private detail or
  someone else's copyright in front of the public. Say so plainly and wait.

## 2a. How we work (his answers, 2026-12-22)

1. One review round before he sees a draft he will post (fresh reviewer on the frames).
2. Long job: one line of plan first, then short updates at big steps.
3. Big job: time, model tier and effort level first, then wait for his yes.
4. Tiny faults in the same file: fix and say after. Bigger extras: list at the end. Never his footage, face or voice.
5. Check what changed once. Do not redo what passed.

## 3. His hardware

Anthony has a **phone and an iPad, no laptop**. He cannot run anything. He watches
every draft on his phone. So:
- Raw footage arrives through **Google Drive**. Finished videos go back the same way,
  or as a file sent in the chat.
- Never end a job with "run it locally".

## 4. How to talk to Anthony

- Plain, direct **British English**. **No em dashes, ever.** Numbers as numbers.
- **The answer first**, then what he has to do. Short sentences, one idea each.
- **Every technical term gets its plain meaning in brackets the first time** it comes up
  in a conversation. Example: LUFS (the loudness unit the platforms use).
- **Anything he does himself is a numbered list**: where he is, then each tap.
- **Say what is already done before what is left.**
- **Name the model tier on the first line**: Opus for the first full edit of a video
  (cut choices, layout, pace). Sonnet for changes after he has watched a draft.

## 5. The rules of an edit

Vertical first: **1080 x 1920, 30 fps**, for TikTok, Shorts and Reels.

**Cutting**
1. Cut **between phrases, never inside one**. A phrase is what is said in one breath.
2. **His sound stays exactly as he recorded it** (his words, 2026-12-30: "Don't touch the audio. Don't touch the sound."). No speed tool, no cleaning, no volume change, no added sounds, unless he asks for it on that video. The speed-up to 1.1 (his choice, 2026-11-05) blurred his voice and made him sound far away. Get pace from shorter silences and more scene changes.
2a. **Tight, with real breaths** (his own cut taught this, 2026-11-05; fully tight felt rushed).
   Keep a small share of each natural pause: at most 0.06 s inside a sentence, 0.18 s between
   sentences, 0.30 s while he types, 0.8 s for a long wait while the screen is busy. A still
   screen never gets a long pause. Never fast-forward with a label on screen.
2b. **Never clip a word** (his note, 2026-12-23). A gap under 0.18 s inside a phrase is part of the word
   (the stop before t, k, p, d): leave it. Leave 0.09 s after a word, so a soft last t or d stays.
3. Keep the last clean take of a repeated line, unless Anthony picks the other.
2c. **The time limit never outranks his sentences** in a story or a prayer (his note, 2026-12-24).
   Cut stumbles, doubles and silence. If the words alone are too long, say so with the number.
3a. **Cut tics by exact time**, not only by word number: his voice runs on from one word
   into the next, and a word cut can leave the tic's sound in (video 1, version 3).
3a. **Cut his fillers everywhere**: "uh", "um", "eh", "so now", "alright", "so so", repeated
   starts. Transcribe with a filler-friendly prompt so Whisper writes them down.
3b. The opening is where viewers leave. Give the first 15 seconds its own careful pass.
4. Cut lists go to Anthony **before** cutting, as numbered lines with times and words.
5. Select exact frames in **one pass** (no joining separately encoded pieces). Joining
   pieces drifts lip sync.
6. Two recordings of one session are lined up by their **sound**, and drift is measured
   along the whole length, not only at the start.

**Captions**
1. **His words, our timing.** Use his own transcript for the spelling. Use Whisper (a
   free speech-to-text tool) only for the timing of each word.
2. 1 to 3 words at a time. The word being said is highlighted.
3. Never over his mouth. Never white on a light background.
4. **All text on screen must be easy to read** (his note, 2026-12-31): at least 60 px high on a
   1080 wide frame, clean font, strong contrast. Real app screens are shown close enough to read
   the line that matters. Check the frame shrunk to 360 px wide.

**Privacy (decided 2026-11-05)**
1. Every email address: blur the part before "@". Keep "@gmail.com" readable.
2. Other people's names: blur the second half (the surname).
3. A name in a greeting that is not his: blur it fully.
4. A business account he names as public may stay readable.
5. Security codes, bank statements and account numbers: always blurred, even his own.
6. Scan **every frame** with text reading (skill `privacy-blur`). Never trust a few stills.

**Sound**
0. **His voice is his own and is never changed.** No pitch shift, no formant shift, no voice
   effects (his words, 2026-11-06: "I can never change my voice. My voice is very unique"). Only
   clean it, balance it (EQ) and even it out (compression). A small added warmth in the low
   voice is allowed, but only after he has heard it A/B against the natural one and said yes.
00. **When he says the original sound is better, use it untouched** (2026-12-24): no cleaning, no compressor, no
   effects, natural speed, only the whole volume turned down (`pipeline/wall_drawings/audio_untouched.sh`). Ask which
   he wants when a new recording is already clean.
0-. **First ask: does he want his sound touched at all?** Since 2026-12-30 the answer is no, unless he says so for that video. The cleaning and loudness steps below are only for when he asks.
0a. **Two passes of cleaning, never more** (`04b_clean_voice.py`, then `04c_polish_voice.py`). Check the pause floor
   (about -83 dB) and that the voiced level and tone did not move.
1. His voice is always the loudest thing.
2. Clean the room noise. Master near **-14 LUFS**, peaks at or below **-1.5 dB**.
   Measure the final file, not the parts.
3. **Sound effects follow a visible action**, not every cut. Soft palette: air
   whooshes, soft taps, dry clicks, paper, one warm tick for a tip, a camera shutter
   for a camera-style moment. No laser zaps, no pitch-drop plops.
4. Background music is added by Anthony inside TikTok (its own licensed library) unless
   he asks for it in the file. YouTube Studio has a free Audio Library for long form.

**Look**
0. Crop the phone's status bar (time, signal, battery) off every screen recording.
1. Brand colours from anthony.stellaxafe.com: navy, bright blue, yellow, white.
   Font: Plus Jakarta Sans.
2. Every shot moves a little (a slow push-in, a zoom at a cut). No frozen frames.
3. A hook in the first 3 seconds. A clear ending. Never claim a result he did not show.
4. **Never put the editing itself on screen** ("Speeding up", "Cut here", "Zooming"). On screen
   is only his message, the B-roll, and what concerns the video.
5. Track his face. In the circle it stays centred, however he moves.
5a. Prefer **his own room, improved**, over a replacement (his notes, 2026-11-06): see the
   clean-plate plan in `IMPROVEMENTS.md`.
6. His background gets a light blur and is made a tiny bit brighter (`09c_soft_background.py`).
   **Daylight recordings get no coloured light**: dim and blur the background slightly, with no edge round him (2026-12-24).
   His own wall and curtain stay, in their own colours. Never paint one plain colour over the curtain (his note, 2026-12-24).
   Dim the plain wall only. A dimmed, blurred curtain looks dirty: it keeps its own light (his note, 2026-12-24).
   **Coloured light only on a plain wall**, never on a curtain, a pattern or his clothes (his note, 2026-12-24).
   **No coloured lights** in a lit room: they looked fake in a lit room (his note, 2026-11-05). Coloured light
   only suits a really dark room. He is never changed, only the background.
7. Nothing white or washed out on the first frame: it is what people see before pressing play.

**Every video of him, without him asking** (his words, 2026-12-30: "Why do you have to make me tell you?"). Tick each one before the first full render,
whichever recipe or script is used, new ones too:
1. The white table is wiped clean and white. So is every white thing on it (the pages of a Bible, a stand, a case). Clean first, then dim it if the look needs it.
2. A cracked switch or fan regulator is off the wall.
3. His face looks awake: compare it with his own recording side by side. If the grade is duller than the recording, the grade is wrong. His own skin tone, never lighter.
4. His own wall, never a grey one. A soft blue to purple lamp behind him on a night recording, never on his skin or hands.
5. His sound as recorded.
6. A real ending.

## 5a. Paid tools, people and voices (his rules, 2026-12-30)

**Credits are money. Free first, always.** His words: "we'll explore free tools first before we use the credit". ElevenLabs (voices, sound,
pictures, short clips) is connected as `ElevenCreative`, and its credits must last the whole month.
1. Try the free ways first: our own painter and scripts here (`pipeline/soft_light/paint.py`), free models from Hugging Face, our own sounds in `sfx/`.
   Pay only for what they cannot do well enough.
2. **No trial and error with credits.** Settle the script, the look, the framing and the length with free drafts first. The paid run is the last step, one take.
3. Before any paid run: read the balance (`account_get_usage`), run the same call with `estimate_only`, and tell him the cost and what is left after it.
   Clips, and any batch of pictures, wait for his yes. Never call twice to retry: it charges again. Look at the result before making the next one.
4. Write what was spent, and on what, in the reply. Never put his balance or plan in this repo, it is public.
5. What things cost, measured 2026-12-30 (check again, prices move): 25 words of speech about 75 credits, one picture about 190, a clip of default length
   2,100 to 10,000 depending on the model. So speech is cheap, clips are dear: a still picture moved by `art3d.py` often does the job of a clip.
5a. **No generated video of his face** (his decision, 2026-12-30). If his face is in it, he records it himself. If he did not record his face, it is a
   voiceover: his cloned voice over pictures, screens and captions (skill `voiceover-edit`). For the record, a talking photo costs 3,333 credits or more per 10 seconds.
6. Canva: he does not want to pay for a subscription. Use only what is free there, and nothing that needs a card.

**People and voices.** His viewers are mostly Black people, so:
1. **Every person drawn or generated is Black, clearly so**: write "Black Nigerian, dark brown skin" in the prompt. "Brown-skinned" gave faces that did not
   look Black. Check it on every picture, cartoon or realistic, front and back.
2. **Voices are Nigerian**, with Nigerian ways of speaking, for men and women.
3. His cloned voice is saved in ElevenLabs as "Anthony01" (find it with `voices_list_mine`). It is only for lines he asked for. It never replaces or repairs his recorded voice in a video of him.
4. Generated people are presenters or actors in a story. Never a real customer or patient giving a review.

## 6. Nothing is done until it has been checked

**A draft is a whole video**: subtitles, drawings, picture and sound all in. Never send him a half-made step (his note, 2026-12-24).

Before he sees a draft, run the skill `quality-loop` until `17_quality_check.py` prints ALL PASS, then:
1. **Stills** at every key moment, looked at, not just rendered.
2. **Sync**: the screen and the face match the voice from start to end.
3. **Every word whole, and no fillers left**: `12_check_final.py` listens to the final video
   with the bigger Whisper model. It lists tics still in it, silences inside the talk, and the
   match with the kept words. Never say "no fillers" without running it.
4. **Privacy**: the text scan finds no unblurred email or name.
5. **Loudness and peaks** measured on the delivered file.
6. Say exactly what was checked, and what was not.

His watch on his phone is the final check. Nothing is "done" before he says so.

## 7. Files

- `pipeline/`: the scripts, one job each, numbered in the order they run. `setup.sh` installs
  everything in a fresh session; `build_all.sh` and `finish_all.sh` chain the build and the finish.
- `pipeline/endcard/`: the "watch on YouTube" end card and the thumbnail (Remotion).
- `pipeline/remotion/`: the layout, captions and overlays (Remotion, which builds video
  from code).
- `sfx/`: the sound palette. `make_sfx.py` builds our own sounds.
- `clips/CATALOGUE.md`: every reaction clip he has given us, moment by moment (the clips stay in Drive).
- `LESSONS.md`: every note, newest at the bottom.
- `IMPROVEMENTS.md`: what made each video better than the last.
- `THIRD_PARTY.md`: where anything borrowed came from, and its licence.
- `projects/<name>/`: raw footage and working files for one video. Git ignores it.

Every script opens with a header: what it is, why it exists, what it must never do.
Labelled, numbered sections inside. Written for the slowest engineer in the room.

## 8. Skills

Skills live in `.claude/skills/`. **Anything done more than twice becomes a skill.**
When a skill fails, it stops at the failing step and says which. Fix the cause, or fix
the skill in the same change and say so. Never skip a step.

| Job | Skill |
|---|---|
| The whole edit of a talking video with a phone screen | `vertical-edit` |
| A voiceover video: his voice over a post, photos, a map | `voiceover-edit` |
| A drawn story from a written script, with a voice that is not his | `sketch-story` |
| Get footage from Google Drive | `drive-footage` |
| Line up two recordings, find the drift | `sync-recordings` |
| Captions from his transcript | `transcript-captions` |
| Correct wrongly heard words from the meaning of the video | `word-sense` |
| Cut it tight: opening, repeats, fillers, tics, silences | `cut-plan` |
| Speed his speech up or down ("speed it up a bit" = 1.1) | `speed-change` |
| Blur names and emails | `privacy-blur` |
| Sound effects and the final mix | `sound-mix` |
| Make the short that stops at a hook and sends people to YouTube | `short-cut` |
| YouTube thumbnail from his real photo | `thumbnail` |
| Title, description, chapters, caption for posting | `publish-copy` |
| Reaction clips: catalogue them once, drop a 1 to 2.5 s moment on the exact words | `reaction-clips` |
| Learn from somebody else's video | `study-reference` |
| Turn a note from Anthony into a rule | `lesson` |
| Repaint his room: SHELVED, only if he asks himself (it looked fake, 2026-12-13) | `room-paint` |
| The loop before he sees anything: measure sound, picture, length, words; fix; repeat | `quality-loop` |
