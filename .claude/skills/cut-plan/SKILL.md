---
name: cut-plan
description: Cut a talking video tight - the opening, repeats, false starts, asides, over-explaining, reading the screen aloud, his fillers and tics ("uh", "um", "eh", "okay?", "so now", "alright"), stray sounds and silences - list it for Anthony, then build the edit list. Use after the words have times and before any rendering, and whenever he says a video has awkward bits, repeats or fillers.
---

# Cut plan

Everything here was learned on video 1. Each round of his notes makes this skill better:
add the new lesson to the right step, in the same change (skill `lesson`).

## 1. Transcribe for cutting (not only for captions)
1. `python3 ../../pipeline/01b_transcribe_fillers.py voice16k.wav face_words_fillers.json medium`
   The filler prompt makes Whisper write the "um"s down. The medium model gets the
   opening timings right; the small model guessed them, and the repeated opening of
   video 1 survived because of it.
2. Align his transcript to it: `02_align.py` with `face_words_fillers.json` as input.
   Expect 90% or more matched.
3. `python3 ../../pipeline/04_vad.py` (where his voice is, from loudness).

## 2. The opening gets its own pass (the first 15 seconds)
Viewers leave in the first seconds, and he often restarts there.
1. Print every word of the first 15 s with its time.
2. Find the **last clean start** of the opening line. Cut everything before it, pauses
   included. Video 1: "Okay, so, your, okay, so your mailbox is full and... so" was cut;
   it starts on the clean "your mailbox is full and then you have...".
3. The hook title goes on that first clean word.

## 3. Whole sentences
`python3 ../../pipeline/05_sentences.py > sentences.txt`, then mark for cutting:
- repeats and false starts (keep the last clean take),
- asides to himself ("Do I have two accounts here?"),
- the same point said twice (keep the shorter, clearer one; on video 1 he kept the
  second telling of the interview tip, because the screen already shows it),
- reading options aloud that the screen already shows,
- a doubled ending (end on the first clean "thank you").

**A story, a prayer or anything personal is cut much more gently** (his note, 2026-12-24). His asides
("I don't know how", "it was a teaching in my church") are what make it sound like a person talking.
Without them "it will look robotic". There, cut only stumbles, words said twice in a row, and silence.
Measure his words alone first. If they are longer than the time limit, tell him the number: never drop
his sentences to fit. The hook is the first thing to go, before any line of his.

## 4. Fillers and tics
`python3 ../../pipeline/05b_find_fillers.py`, then read `fillers.txt` line by line:
- **Cut:** "uh", "um", "eh"; "okay?" / "Okay," / "Yeah," / "right?" at a sentence edge;
  "So now" and "All right" opening a sentence; stray short sounds with no word.
- **Keep:** real speech that only looks like a stutter ("out of it, it will notify you").
- **Prefer time cuts** (`cut_times`, exact seconds from `face_words_fillers.json`) for tics and
  fillers. A word-number cut only removes the caption and the words' own span: when his voice
  runs on from the tic into the next word, the sound stays in (video 1 version 3: "Yeah,",
  "Okay," and two "right?" survived a word cut). Word-number cuts (`cuts`) are for whole sentences.
- Cut whole phrases or fillers with silence around them. Never a single word from the
  middle of a phrase: it clips the words next to it.

## 4b. Where exactly a cut goes (his note on the school vlog v2: "the beginning of the sentence did not come out")
- Never trust Whisper's word edges for the cut: they can be 0.3 s off. Find the edge from the SOUND: the nearest quiet of
  50 ms or more (under -65 dB on a DeepFilterNet voice) outside the word. A 20 ms gap before a "t" or "k" release is not quiet.
- Where he runs straight into a removed word (no quiet), cut at the deepest dip between the two.
- Two kept stretches that touch are one stretch: never cut between two kept words.
- `17_quality_check.py` check 10 must show 0 clipped edges.
- **Words he runs together** (Thanksgiving, 2026-12-08: "us because especially", "initially the the speed", "a slide, a slide
  deck"): a word cut finds no quiet and the word stays in. `edl.py` then lists it under "extra". Cut it by exact SOURCE time
  instead: `CUTS=[(s, e), ...]` in `work/keep.py`. Find s and e from the loudness every 10 ms (each syllable is a burst), then
  PROVE the cut: join the candidate pieces in numpy and let large-v3 AND medium read them (try 2 or 3 candidates at once).
  Medium and large-v3 word times on a clip can both be 0.2 to 0.4 s off; the loudness is the truth.
- **Prove a time cut against the uncut original too** (Thanksgiving v2, 2026-12-08: "the first 'forget' didn't come out").
  Let both models read the joined pieces AND the same stretch uncut. If the uncut stretch is already a clean sentence, the
  "word" may be a mishearing ("best" was really "just"): do not cut. A soft first sound (f, s, h, th) shows only in the high
  band (above about 3 kHz), not in the loudness, so look at both bands every 10 ms before placing a cut next to it.
- A "missing" word in `edl.py`'s list is usually Whisper stretching a word over a pause (its middle falls in the cut pause);
  the sound is kept. Check by ear (Whisper on the cut voice) before acting on it.
- A word that turns the meaning upside down ("we don't forget" where he means "we forget") is cut by exact time too, and
  the caption follows the cut.

## 4b2. How much to cut (Thanksgiving v1, 2026-12-08: "maybe only cut off mistakes and silences... not to rush it")
Match the cut to the video. A calm talk keeps every aside and breath; only mistakes, false starts, repeats he restarts,
fillers and long silences go. Tight cutting is for tutorials and fast business talk.

## 4c. The hook (his note on the school vlog v3, 2026-12-04)
List 3 or 4 lines of his, 1 to 2.5 s each, that make a stranger curious (a confession, a provocation, a mystery), with
their exact words and length, the strongest first. He picks. In `keep.py`: `HOOK=(first word, last word)`, `HOOK_GAP=0.5`.
School vlog: he picked "...an addiction that I could not live without." over "Because your mind is small."

## 5. The list for Anthony
Send a numbered list: time, the exact words, grouped (opening, sentences, fillers).
Give the length it comes to at his speed (`project.json` `speed`, 1.1 now). He can say
"just do it" for fillers; sentence cuts still go to him first.

## 6. Build and read back
1. `python3 ../../pipeline/06_edl.py`. **Tight, with a few real breaths** (learned by comparing
   his own hand-made cut of video 1 with my version 2 and my fully tight version 3):
   - Version 3 had no pauses at all and felt rushed: "I think I actually needed that little
     silence... it gives room for breathing". Version 2 had 82 pauses (22 s) and was too slow.
   - His cut: 60 pauses, 17 s in 3:27. Most joints tight, a breath of about 0.15 s between
     phrases, 0.25 to 0.5 s now and then, and longer ones **only where the screen is doing
     something worth watching**: while he types (0.5 s) and when Claude starts working (2 s and
     0.8 s, shortened from 10 s and 9 s, at normal speed, no fast-forward, no label).
   - So the script keeps a small share of each natural pause (`pauses.scale`, 5 percent),
     capped at 0.06 s inside a sentence, 0.18 s between sentences, 0.30 s while he types, and
     0.8 s for a very long wait (5 s or more) while the screen is busy. The pause is real room
     tone from beside the phrase (his face keeps its natural still moment), never a blank.
   - Result on video 1: 3:33 against his 3:27. Tune in `project.json` `"pauses"`:
     "a bit more room" = scale 0.08 and within 0.10; "too slow" = scale 0.03.
   - A silent stretch with the screen NOT changing never gets a long pause. Cut it.
   - `"fast_forward": true` brings the old 4 times fast-forward back (never labelled on screen).
2. Read `kept_text.txt` top to bottom. A sentence that no longer makes sense means a cut
   landed a few words off. A leftover "okay?" means a tic was missed.
3. After the final render run `python3 ../../pipeline/12_check_final.py final.mp4 kept_text.txt`.
   It transcribes the finished video with the medium model and lists every tic still in it,
   silences inside the talk, and the word match. Anything listed becomes a time cut; rebuild.
   A small-model transcript is not enough: it hears "cool" for "full" and hides real faults.

- **Measure levels on a float WAV** (`-c:a pcm_f32le`), not a 16 bit one: the quiet parts measure wrong on whole numbers (2026-12-23).
- **A loud phone recording can go far over full scale and still be whole.** Decode it as decimals first and turn it down after. Going straight to whole numbers breaks it (2026-12-23).

- **Never clip a word** (Anthony, 2026-12-23: "there are places where you cut off my word"). This wins over the pause caps above.
  1. A gap under 0.18 s inside a phrase is never shortened. It is the tongue stopping the air before t, k, p or d.
  2. Leave 0.05 s before a word and 0.09 s after it. A soft t or d can come 0.1 s after the vowel.
  3. A short quiet sound within 0.18 s of a word belongs to that word. It is not a breath.
  4. Check "eh" against the raw sound before cutting it: once it was the word "their".
  5. List what the cut leaves out, then read the voice back with no script given (`pipeline/wall_drawings/hear_blind.py`). A check that knows the script fills the missing word in by itself.
  6. **Speech-to-text guesses the end of a sentence, so it cannot prove a word is whole** (Anthony, 2026-12-24: a last word was missing and the check passed).
     Run `pipeline/wall_drawings/sounds_all.py` on the recording and on the cut. It writes only the sounds that are there. Compare every piece, first and last word above all.
  7. Whisper's word ends come 0.2 to 0.3 s early. Set edges from the sound level. In front of real quiet leave 0.14 s or more after a word; when the next word follows at once, cut at the lowest point between them.

- **A calm or prayer video** (Anthony, 2026-12-24): natural speed, breathing room between sentences, and up to 3 longer silences after the heaviest lines. Open with about 15 s of the most touching part, then a short silence with a sound coming in, then the start. That part also stays in its own place. Keep a laugh or a clap: listen for them, the transcript does not show them.

## Repeats and stumbles (his note, 2026-12-24)
1. Go through the whole talk sentence by sentence, prayers too. Mark every sentence, idea or request that comes a second time.
2. Keep the clearer one. A line that only sounds similar but asks for something new stays.
3. A word he struggled with goes out. If the meaning needs it, close the gap round it.
4. Put each cut at the quietest spot near the edge, leave about 0.2 s between two sentences, and listen to every join.
5. Tell him exactly which lines went.
