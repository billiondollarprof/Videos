# Wall drawings: a talking video with marker drawings on his real wall ("Just start", 2026-12-22)

What: two takes cut into one story, slow zooms, white-marker drawings with a small stick man in his shirt colour,
his real apps on a split screen, low captions with the spoken word in yellow. No Remotion: Python and OpenCV,
a 4 minute video renders in about 5 minutes.

Run inside `projects/<name>/work/` (git ignores it). Raw takes are `../raw/v1.mp4` and `v2.mp4`.
1. `keep.py`: the kept ranges `K=[(part, take, start, end)]`, `D` (tiny sounds to drop), `GAP`, `SPEED`. Written by hand per video.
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

## The painted rough wall (2026-12-23)
Phone on a stand, camera still. `plate.py` builds the empty room from the footage, `wallpaint.py` paints it once (krokro, clean table), `base.py`
cuts him out whole and puts him over it. Model: `rvm_mobilenetv3_fp32.onnx` from the RobustVideoMatting v1.0.0 release, in `models/`.
The shapes of the table and the iPad at the top of `wallpaint.py` are measured for one framing: measure them again for a new one.
About 4 frames a second with 4 parts at once. Render the picture once, then lay drawings and captions on top.
