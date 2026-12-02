# NEXT SESSION: do the room-replace test (Anthony asked for this to be left to you, 2026-12-01)

He does not want to spend tokens on this in the current session. **You do it, from start to finish.** He only has to send the short video.
Read `HANDOVER.md`, `docs/ROOM-REPLACE-PLAN.md` (why an outline shows, and the fixes) and `pipeline/room/README.md` first. This file is the process.
Opus is worth it for this job (only he can switch: `/model`). Say the tier on the first line.

## 0. What he sends, and what you ask for if it is missing

1. A short talking clip (about 10 to 20 s) under his NEW lights, with his normal head and neck movement.
2. About 3 s of the empty room (him out of the shot) from the same spot, same exposure.
3. The studio picture he wants behind him (or "pick one": then use two plain studio pictures: one warm, one cool).
Look for them in his Drive (Video Editing folder, newest files; skill `drive-footage`). If anything is missing, ask in ONE numbered list of taps. Do not ask for more.

## 1. Look at the footage first (10 minutes, cheap)

- Frame size, frame rate, mirrored or not (his front camera records mirrored; the render flips back), audio present.
- **Light report:** brightness of the face (mean and spread), is the face lit evenly, any shadow of him on the wall, colour of the light on the face against
  the wall (mixed colours are the worst), noise in the dark parts, a blown-out forehead. Tell him in 5 short lines what is good and what to change when he
  films next (one numbered list). The recommended setup is in `ROOM-REPLACE-PLAN.md` ("How he films").

## 2. Cutout test on his hardest frames (the main job)

1. Pick 5 hard frames: neck turned, a hand near the edge, hair against the wall, shoulders against a corner, the most blurred movement.
2. Make mattes with each candidate on the SAME frames:
   - **Robust Video Matting** (already used: `pipeline/room/room_own_full.py`, model `models/rvm_mobilenetv3.torchscript`, see `pipeline/setup.sh`).
   - **MatAnyone** and **BiRefNet** (not yet tried on his footage). Install with pip or from Hugging Face. If the container blocks a host, read the
     documentation with `read_documentation` topic `environment.network` and propose adding ONLY the exact hosts needed (the user approves a prompt),
     or skip that candidate and say so. Do not promise any tool before it has run on his footage.
3. Composite each result on his studio picture with the same settings: edge un-mix with the clean plate (`pipeline/room/plate.py`), a 1 to 2 pixel soft edge
   (never hard), a light match (the picture's brightness and colour moved toward his face's), a light wrap (a thin spill of the picture's colour on his edge),
   and a very soft shadow under and behind him.
4. Judge at 100 percent on edge crops (neck, hair, ears, hands), not on a thumbnail. Also check **shimmer**: render 2 seconds of the hardest part for each
   candidate and look at 6 consecutive frames; smooth the matte over time (a small blend of the frame before and after).
5. Make ONE picture for him: a grid with each candidate's result on the same frame, labelled A, B, C (never model names in words he must understand:
   "A, B, C", and what each looks like). Send it in the chat. He picks. Never change his face, body or voice; only the background.

## 3. After he picks

1. Render a 10 to 20 s version of his clip with the winner, using the cached renderer method (see `pipeline/vlog_render.py`: pieces, fingerprint, all cores),
   so a tweak costs minutes, not an hour. The slow part (the matte) depends only on his footage: keep it, never redo it for a look change.
2. Checks before you send: stills at 8 moments (head turns especially), 100 percent edge crops, sound untouched (his voice is never changed), say plainly
   what you could not check.
3. Send in the chat (phone copy, `-crf 24`). Write his notes into `LESSONS.md` FIRST, then apply them.
4. When he approves: turn it into a skill `.claude/skills/room-replace/SKILL.md`, add the wins to `IMPROVEMENTS.md`, update `HANDOVER.md` and `docs/CAPTION-IDEAS.md`'s
   log if captions were part of the video. Commit and push to `claude/sharp-allen-671eyb`.

## 4. How to talk to him about it (his rules, short)

- Answer first. Plain British English, short sentences, no em dashes. Give the plain meaning of a technical word in brackets the first time.
- Anything he does is a numbered list of taps. Say what is already done before what is left. Say what you did and did not check.
- He is token and time conscious: do not narrate; do the work; one message when the comparison is ready.

## 5. Also on your list (small)

Remind him once: set the shared Drive folders back to private; the client app's Next.js upgrade question; whether Life video v5 is approved.
