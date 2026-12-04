# Clean-up of a short talking clip (the "Groove" job, 2026-12-04): whiter teeth, a tidied wall fitting, wall marks removed, quieter room

Order, in a project folder with `raw/<clip>.mp4`, `work/`, and `models/` (see `pipeline/setup.sh`):
1. `matte.py` (the person matte, Robust Video Matting) -> `work/alpha.npy`.
2. `audio.sh` (RNNoise + a gentle noise floor; the voice is never shifted), then level to -14 LUFS, peaks under -1.5 dB.
3. `process.py chunk <first> <count>` in 4 parallel chunks, then join with `ffmpeg -f concat -c copy`, mux the audio, re-encode `-crf 19`.
   `process.py still 6 20` writes before/after stills to look at first.

What the first attempt got wrong, and the rule it gave (also in `LESSONS.md`):
- A global background "clean" (smoothing, lightening, colour evening) made the picture look processed. It is OFF. Only LOCAL fixes: wall marks,
  the socket plate, the teeth. Never smooth the whole background unless he asks for that look after seeing a still.
- Teeth found by colour, then the mouth box turned and turned back, gave a soft blob around the mouth and a shake. Now: MediaPipe Face Landmarker
  (open source, Google) gives the inner-lip outline, the teeth are the bright not-red pixels inside it, the picture is never resampled, the mask is
  smoothed over time, and a lost mouth fades out. **Always look at 10 consecutive frames before and after for a shake.**
- The model file: https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task -> `work/face_landmarker.task`.
