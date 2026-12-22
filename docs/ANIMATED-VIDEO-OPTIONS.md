# Animated explainer video: what is free, what works, what does not (tested 2026-12-16)

Anthony's request (2026-12-16): his voice as the voiceover for a script, optionally his talking head, with illustrations, moving objects, sets of images,
illustrative video and motion graphics coming in between the talk. Free, no credits. This is what was tested from the cloud container (4 CPU cores, no GPU).

| Kind of scene | Free route | Tested here | Limits |
|---|---|---|---|
| Motion graphics (words, numbers, drawn objects, charts, steps) | Remotion (React, in `pipeline/remotion`, 17 scenes in `src/motion/MotionRoot.tsx`, words as props), rendered with the installed Chromium | Yes: a still of `Coins2` rendered in 12 s after `npm install` | Check Remotion's licence page for a company (free for individuals and very small companies, as far as I know; not verified) |
| A whole video over his talking head, from one JSON | `src/talk/TalkRoot.tsx`, `patch_render.sh` (only the changed seconds) | Existing work (school vlog) | |
| Illustration pictures (flat vector style) | **FLUX.1-schnell** (open model, Apache 2.0) through the free Hugging Face Space, `gradio_client`, no login: `Client("black-forest-labs/FLUX.1-schnell").predict(prompt=..., width=768, height=1344, num_inference_steps=4, api_name="/infer")` | Yes: a flat reception-desk illustration in seconds | Garbled text appears in the picture (prompt "no text", crop or paint it out). The free GPU quota is shared and can run out. |
| Moving those pictures | Our renderer (`pipeline/vlog_render.py`: push, pan, drift, zoom paths, kickers) and Remotion | Yes (the hospital vlog) | |
| An image that comes alive (AI video clip, 2 to 4 s) | LTX-Video (open) through the free Space `Lightricks/ltx-video-distilled`, script `pipeline/ai_clip.py` | **Yes, tested 2026-12-22 with Anthony's free account.** 4 s at 576x1024 in 13 to 38 s. | About 6 clips a day (300 s GPU a day; a clip needs 120 s left to start). The person must already be IN the picture: asked to move somebody who was not there, it invented them (a man walking in, a loose hand). Check every clip by eye. |
| Free stock video | Mixkit (free licence, commercial use) | Yes: `assets.mixkit.co/videos/<id>/<id>-1080.mp4` downloads | Pexels, Pixabay and Unsplash are blocked from the container (403). Anthony can download from them and put the files in Drive. |
| Illustration libraries (SVG) | unDraw (`undraw.co`, free licence), open icon sets | Site reachable | Animate the SVG parts in Remotion |
| Not usable | Pollinations (free tier 1 picture per 45 s per network, already throttled: HTTP 402), Canva generate-image (credits ran out 2026-11-27), LottieFiles asset host (403 from here) | | |

## The plan for such a video
1. His voice note and script. Cut list for his yes, then `vo_01_cut.py`, captions (the usual voiceover steps).
2. A scene plan: every sentence gets one of: his face, a motion scene, a FLUX illustration (moving), a stock clip, a screen. Shots tied to WORD NUMBERS (`vlog_shots.py`).
3. Make the pictures (FLUX), the motion scenes (Remotion), download the stock clips.
4. Render with `vlog_render.py` (cached, all cores), mix with `vlog_mix.py`, run the checks in `quality-loop`.
Cost: no money. Machine time for 3 minutes of video with about 12 scenes: roughly 30 minutes.

## What the reference video ("Bad Habits", 117 s) teaches
- Style A, story scenes: illustrated pictures, slow camera push-ins, colour grade shifts, falling snow. Free route: FLUX pictures plus push-ins and particles in `vlog_render.py` or Remotion. The characters will not move their limbs.
- Style B, explainer: black background, one stick figure, one icon per idea, icons pop in on the word. Free route: Remotion SVG scenes. No AI needed. This is the best match for free.
- Captions: one word at a time, yellow for key words. We already have `karaoke` and word timings.
- Pace: a new picture or a new icon about every 1 to 3 seconds.
