---
name: sketch-story
description: Turn a written script or post from Anthony into a full-screen drawn story - a made voice that is not his, the little man in the red shirt, colourful paper, captions and music. Use when he gives a script and asks for a video with sketches or drawings, or a voiceover that is not his.
---

# Sketch story

Scripts: `pipeline/sketch_story/` (README has the order). Work in `projects/<name>/`. Never commit the script or the voice.

1. **Split the script into one line per picture**, his words unchanged. The title goes on the first frame. Hashtags go in the caption for posting.
2. **Start the voice first** (`voice.py`, speaker Ryan), it is the slow part. Draw while it runs.
   - Ask for "relaxed, low, natural" on every line. Words like "amused" or "laughing" lift the pitch and it sounds like another person.
     Run `listen.py voice_raw.wav p`: a line far above the others (over about 180 when the rest sit near 140) is recorded again.
   - Write names the way he says them: "Stellax Safe" for StellaXafe. The caption keeps the real spelling.
   - The voice sometimes invents a laugh. `timing.py` cuts it, and cuts any gap over 0.6 s. Read the final `listen.py` list for "haha".
3. **Draw what the sentence does, not the word.** Fix one leak and the next bursts. The bridge appears only under a moving foot.
   One idea per picture, a new paper colour each time, something moving all the time, and the drawing lands on the word.
4. **Check stills of every scene at 3 moments**: words off the edge, an arm across his mouth, a sign behind his head, words on top of words.
5. **Music**: FreePD tracks by Kevin MacLeod (public domain). About 13 dB under the voice, dipping when he speaks.
6. One reviewer looks at the real video, fix the worst, send it. Say that the voice is made by AI.
