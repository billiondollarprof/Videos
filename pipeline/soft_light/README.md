# Soft light (2026-12-30)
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

## The method now, with his sound untouched (2026-12-30, second round)
Steps 1 to 5 above stay. `base.py`, `sound.py`, `fast.sh` and `join.sh` are the first round's way and are kept only for reference.
1. `cut2.py v1 [end_from end_to]`: his sound as recorded, only silence made shorter. The two numbers add his closing words from the recording. Then `check_sound.py v1`: the worst difference must be under -90 dB (nobody can hear that).
2. `rawbase.py v1 list`, then `grd.sh v1`: the frames of him, graded by `grade.py` (clean table and Bible pages, soft lamp on his face, his own skin colour, softened yellow wall).
3. `python3 slim.py v1 1.025`: a small speed-up that never touches the start of a word. Rename its files `s_1.025.wav` and `w_1.025.json`. Work out the speed first: length now divided by length wanted.
4. `SPEED=1.025 python3 views.py v1`: every view and how long it stays. About 2 seconds on average, none over about 4.
5. `SPEED=1.025 python3 eyes.py v1 0 3 out0.jpg` (and 1, 2): his eyes every 0.3 seconds. Eyes closed or down for more than half a second: cover it with a picture.
6. `SPEED=1.025 python3 dry.py v1 0` (and 1, 2, 3): runs every drawing quickly, so a mistake shows before the render.
7. `make.sh v1 1.025 out.mp4`: 16 parts, 4 at a time, joined with his sound, and the sound in the finished file is proved.
8. `chk.py v1 1.025 out.mp4 from to sheet.jpg`: blinking on the wall or the table, and a sheet of stills. Then `lis.py` on the finished sound.

`glowl.py` is the lamp behind him, blue to purple. It falls on the wall only, never on him or the table.

`MODELS` is the folder with the model files.

## What goes wrong
- The painter gives a person or animal 2 heads, a missing leg or a floating object about 1 time in 5. Ask for one simple subject. For people, ask for "from the chest up, filling the frame".
- A short look at his face between 2 pictures is usually where he glances at the tablet. Run one picture into the next.
- Captions can sit on a face in a picture: `LOW` in `film.py` moves them down.
