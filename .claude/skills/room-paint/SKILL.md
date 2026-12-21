---
name: room-paint
description: SHELVED, use only if Anthony asks himself. Repaint Anthony's real room behind him in a video (white ceiling, ash wall, curtain in its own colours, room a little dimmer, him untouched and bright) so it looks freshly painted, never removed or replaced. Use when he asks for a cleaner room, a white ceiling, a different wall colour, or a studio look.
---

# Room paint

**SHELVED (his decision, 2026-12-13): do not use this unless Anthony asks for it himself.** After 4 tests on a
handheld video he said it looked fake: "It's better it doesn't look clean than looking fake." His room stays as
filmed. This file stays only as a record of what was tried.

His words (2026-12-13): "It's paint you painted, it's not remove, not replace." The room keeps its own light,
shading and texture. Only the colours change. He is never changed, apart from a small even brightness lift.

## Rules
1. **Paint, not replace.** The wall keeps its texture, the ceiling keeps its light fall-off and faint plank lines,
   the trim line stays. A flat colour looks fake (room test 2).
2. **The ceiling is white right up to the wall line.** No dark band or smudge at the corner (room test 1).
3. **The curtain keeps its own colours**, only gently dimmed. Never dark and grey (room test 1).
4. **Nothing near him moves when he moves.** No outline or rim round him, no ceiling edge that shakes with his
   head (room test 2). Room measurements never use pixels that touch him.
5. Always a 10 second test with sound first. He watches it on his phone and says yes before the full video.

## Handheld phone (the camera moves): `pipeline/room/recolour_room.py`
1. `python3 pipeline/room/recolour_room.py work/base.mp4 work/rr_test.mp4 <start-1> 12`
   (start 1 s early so the matte settles, then drop the first second). About 30 s of work per 1 s of video.
2. Mux the sound from the same point; send `room_test.mp4`.
3. After his yes: run it on the whole video in the background (about 1 hour for 2 minutes), starting 1 s before
   the first frame if possible.
4. Check: stills of the ceiling line, his head edge, the curtain and the wall at 5 moments, and the shake check
   (step "Shake check" below).

How it works, in one line each:
- Robust Video Matting (RVM, see `THIRD_PARTY.md`) gives his soft matte.
- The ceiling is found by colour, its grooves joined, then its edge is **two straight lines fitted to the visible
  wall junctions**, so his head hiding the corner cannot move the edge.
- Each line is then **locked to the room**: every frame it is carried along with the camera's own motion
  (measured from corners in the room, away from him) and only nudged by a fresh fit that agrees. A fresh guess
  each frame made the line "blink" when he raised his head (room test 3).
- The wall and curtain are smooth weights, filled in under his edge from the room just outside him.
- The settings at the top of the script are the look: `WALL_PAINT`, `WALL_TINT`, `CEIL_WHITE`, `CEIL_SHADE`,
  `CEIL_DETAIL`, `CURTAIN_KEEP`, `VIGNETTE`, `LIFT`. The hue limits in step 6 and 7 are measured on his room
  (ceiling hue about 30 degrees, wall about 42). A different room: measure them again on 3 stills first.

## On a tripod (the camera does not move): much simpler and steadier
He will film on a tripod from now on (his note, 2026-12-13). Then:
1. Ask him to film **5 seconds of the empty room first** (him out of shot), same spot, same light.
2. Paint that empty room **once** (one still, by the same rules), and check it with him as a picture.
3. For every frame: his matte from RVM, then him over the painted still. Because the camera does not move, the
   ceiling, the wall and the curtain never need finding again, so nothing can shake, and it runs several times
   faster.
4. If the light changes during the video (a cloud, a door), match the painted still's brightness to the room
   pixels around him, smoothly over a second.

## Shake check
Compare frame-to-frame change in the room (away from him) in the output against the same in the raw video. The
output must not change more than the raw does, especially in a band around his head. Then tile 2 seconds of
frames where he moves his head most (`ffmpeg ... -vf "crop=...,scale=280:200,tile=6x6"`) and look: every line in
the room must sit in the same place relative to the room in every tile.

## Log (newest last)

Each time this skill is improved, add one dated line: what went wrong, and what changed.

- 2026-12-21: log started. Earlier changes are in the git history of this folder.
