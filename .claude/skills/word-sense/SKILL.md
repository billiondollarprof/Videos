---
name: word-sense
description: Correct wrongly heard words in Anthony's captions by using what the video is about, without a transcript from him. Use on every talking video after the listening step and before captions or cuts, and whenever a word in a caption does not make sense.
---

# Word sense

The listening tools write down a word that sounds close when they miss the real one. Anthony does not
need to send a transcript (his note, 2026-12-30). Use the meaning of the video to find the real word.

**The rule: correct what was heard wrongly. Never correct what he said.** His grammar, his Pidgin and his
own way of saying things stay.

1. Read the whole text once. Write one line: what the video is about, and the words that belong to it
   (names of tools, his work, his faith, his people).
2. Listen with two tools: Whisper (guesses from language, so it can write a word he never said) and
   `pipeline/wall_drawings/sounds_all.py` (writes only the sounds, so its spelling is poor but honest).
3. Line the two up. Mark a word when: the two disagree, Whisper's sureness is under 0.5, or the
   sentence makes no sense.
4. For each marked word, pick the word that passes **both** tests: it fits the sounds, and it fits the
   sentence and the subject. Example: "stimes to" in a sentence about doing more work is "times two".
   Example: "charge BT" in a video about AI is "ChatGPT".
5. If only one test passes, listen to that piece again alone, slower, with the larger model. If it is still not
   clear, cut the phrase only if the meaning survives, or show no caption for that word. Never invent.
6. Make a table: time, heard, corrected, why. Tell him only about the ones that are still a guess.
7. Listen to the finished cut again and compare it with the captions, word by word.
