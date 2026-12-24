# Wall drawings: a talking video with marker drawings on his real wall ("Just start", 2026-12-22)

What: two takes cut into one story, slow zooms, white-marker drawings with a small stick man in his shirt colour,
his real apps on a split screen, low captions with the spoken word in yellow. No Remotion: Python and OpenCV,
a 4 minute video renders in about 5 minutes.

Run inside `projects/<name>/work/` (git ignores it). Raw takes are `../raw/v1.mp4` and `v2.mp4`.
1. `keep.py`: the kept ranges `K=[(part, take, start, end)]`, `D` (tiny sounds to drop), `PAUSE`, `LEAD`, `TAIL`, `SPEED`. Written by hand per video.
2. `cut.py`: snaps every edge to a quiet dip, takes the gaps out, writes `edl.json` and `voice_cut.wav`.
3. `listen.py large-v3 2`: reads the cut back. Fix `keep.py` until every part reads whole. Save as `words_raw.json` with `edl_words.json`.
4. `kept_lines.txt`: his spelling, one line per kept part. `capwords.py` gives every word its time, even after a later trim.
5. `scenes.py`: one function per drawing, timed to a word with `c(part, 'word')`. Rewrite it for each video.
6. `render.py free`: measures the free wall in every scene, so no drawing touches his face. Check scenes where a hand is up.
7. `render.py still out.jpg 12.3 40`: look first. Then `audio.sh`, then `full.sh`.

Never: leave a finished drawing up under about 1 second, or use lettering under 32 pixels.
Run 2 large listening jobs at most beside nothing else: 4 beside an app build ran out of memory.

`look.py`: clean table, colour grade, coloured light on the wall, light touch-up of the lips and shine. Needs `pip install mediapipe`, `apt install libegl1 libgles2` and the free `face_landmarker.task` model.

Why it works (his words, 2026-12-22): "the attention grabber". Draw the scene he is describing, not a symbol for it,
let it draw itself while he says it, and keep the same stick man all through the story.

## His own wall behind a full cut-out (2026-12-23)
Phone on a stand, camera still. He is cut out whole and laid back over **his own filmed wall**, so the coloured light cannot reach his skin.
No painted wall: he saw one with a rough-cast texture and said it looked fake.
1. `plate.py`: the empty room, from the footage. 2. `room.py`: the light on the wall, the clean table, the iPad. Its table and iPad corners are
measured for one framing: measure them again for a new one. 3. `base.py part`: the picture and the cut-out mask, once (about 27 minutes for 2:50, 4 parts at once).
4. `render_cutout.py`: zooms, drawings (they pass behind him by the mask), captions. About 5 minutes, so drawings can change without step 3.
Before step 3, in this order: a still beside the last approved video; `gaps.py 0` to `gaps.py 3` at once, then `gaps.py join` (the old wall between arm and
body, for every frame); `gsheet.py` (the 40 moments where that mask jumps most: **look at every hand**). A real gap lasts and is one solid piece. A match on a palm
is ragged or there for one frame, and is thrown out. When unsure, leave a sliver of old wall: a hole in a hand is worse.
His black chair behind the shoulder is kept whole (`base.py`): half cut out, it looks like a torn patch.
Model: `rvm_mobilenetv3_fp32.onnx` from the RobustVideoMatting v1.0.0 release, in `models/`.

## Learnt on "Movement" (2026-12-23)
- A small gap between arm and body, low in the frame: put it in shadow, not bright wall. Bright wall there looks like a hole.
- Words on a drawing are his own words. Nothing he did not say.
- Keep big words 20 px or more from the edge of the screen, with the slow zoom counted in.
- Whole words: after `cut.py`, list every raw word the cut leaves out, and every sound left out within 0.35 s of a kept piece. Then run `hear_blind.py` **before** the long render.

## When his face fills the frame, or it was filmed at night
- **Curtain or pattern behind him: use the recording as it is** (his note, 2026-12-24). No light, no regrade. Coloured light is for a plain wall only.
- **Daylight, calm video:** `room_soft.py`. His own wall about a third darker and slightly out of focus. His curtain keeps its own light. Him untouched. It also dims the thin thread of bright wall that a mask leaves on his outline.
- `base_night.py`, only if he asks for light: keeps his own background, evens out a recording that gets darker, puts soft light on it.
- Drawings go in one band above his head (760 wide by 310 high, placed at 84, 84, scale 1.2). Leave the background as it is and give the drawing a soft dark edge (`cv2.dilate` of its lines, blurred, 80 percent).
- `chin.py` measures chin and forehead 5 times a second. Use it for the caption height and to check the band is free.
- `mapw.py` moves word times from the raw recording onto the cut, by overlap. Going by the middle of a word lost the first word of a phrase.
- Every word on a drawing is whole at least 0.6 s before the drawing goes.
- `sounds_all.py FILE OUT.json`: writes the sounds that are there with times (wav2vec2, about 1 minute for 5 minutes of sound). `audio_untouched.sh`: his own sound, volume only.
