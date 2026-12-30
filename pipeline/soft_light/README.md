# Soft light (2026-12-30, being used for the first time)
- `grade.py`: takes the white lamp shine off his skin and gives it warm light, and puts his own yellow wall out of focus behind him. No skin smoothing. Needs the cut-out from `pipeline/wall_drawings/matte.py`.
- `gaze.py k n`: where his head and eyes point, 10 times a second. Head turned over 27 degrees, or no face found, means he is looking away: cover it with a full screen illustration or cut it.

## The whole method, in the order it runs
The working folder holds `v1/edl.json` (which pieces of the recording are kept), `arts.py` (name, seed and prompt of each picture) and `sc_v1.py` (picture times and drawings). Those carry his script, so they stay in `projects/`.
1. `gaze.py`, then `away.py v1`: every stretch where his eyes leave the camera, in finished time.
2. `align.py v1`: a time for each caption word.
3. `base.py v1 k 8`: the graded picture and his outline, in 8 pieces.
4. `paint.py enc`, then `paint.py go`: paints the full screen pictures here, free (FLUX.2 klein 4B, Apache 2.0). About 2 minutes each on 3 cores. Look at every one with `sheet.py` before using it.
5. `depth.py names`: how near each part of a picture is, so `art3d.py` can move it like a camera shot.
6. `sound.py v1`: his voice, volume only, and soft air under each picture.
7. `film.py v1 still out.jpg 12.3 ...` to look, then `film.py v1 part a b out.mp4` in parts, then `join.sh`. When one thing changes, render only the parts it touches.
8. `lis.py v1 0 90 master.wav`: listens to the finished sound and prints where it differs from the captions.

`MODELS` is the folder with the model files.

## What goes wrong
- The painter gives a person or animal 2 heads, a missing leg or a floating object about 1 time in 5. Ask for one simple subject. For people, ask for "from the chest up, filling the frame".
- A short look at his face between 2 pictures is usually where he glances at the tablet. Run one picture into the next.
- Captions can sit on a face in a picture: `LOW` in `film.py` moves them down.
