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

## Version 3 additions (2026-12-04)
- **Sound:** use DeepFilterNet3 (`pipeline/04d_deepfilter.py`) on the raw voice, then only a level (no compressor, no EQ, no room bed). On the Groove clip it left the room
  about 60 dB under the voice (the RNNoise chain left it about 45 dB under). It also kept the sung voice: the loud frames lost only 0.5 to 1.2 dB across 100 Hz to 12 kHz.
  Container install: `pip install --no-deps deepfilternet deepfilterlib safetensors loguru appdirs`, `torchaudio` from the CPU index, patch `df/io.py`
  (`AudioMetaData = object`), then `--fetch` the weights.
- **A jump cut hidden: `morph_cut.py in out A B`** replaces the frames between two good frames with optical-flow in-between pictures (OpenCV DIS flow, open source): the
  length does not change. Find the jump as the biggest frame-to-frame change (`mean |frame - previous|`, here 39.6 against a median of 4.9). Afterwards the change per frame was
  8 to 15 for 10 frames, with no spike. Run it BEFORE `process.py` (set `GROOVE_SRC`).
- **Lower teeth:** a looser rule in the lower half of the lip opening (still not red, so the tongue and gums are untouched) and a stronger lift there. No flat painting, so the gaps between teeth stay.

## Version 4 fixes (2026-12-04)
- **A speech cleaner cuts SUNG notes.** DeepFilterNet3 removed held notes by up to 60 dB (his voice stopped while his mouth was open). `restore_tails.py raw.wav deepfilter.wav rnnoise.wav out.wav`
  blends the RNNoise-cleaned copy back wherever the raw sound has a voice and DeepFilterNet removed most of it (100 ms either side). Result: the sung notes are within about 1 dB of the
  raw, the room stays about 59 dB under the voice. For a sung or hummed video ALWAYS run this after DeepFilterNet and check the long notes by level. Level and peaks are measured on the
  delivered file in a loop (the first limiter changes the loudness, so the gain is found by measuring, not by arithmetic).
- **A pop in the teeth whitening** (the "shake" in the first seconds): the mouth is lost for a few frames when his head turns and the effect snapped back on. It now fades in over about 6
  frames and out over about 5. The loose rule for the lower teeth only counts where it grows out of teeth the strict rule already found (a bright patch on the lower lip is never whitened).
  Biggest frame-to-frame change of the effect: 5562 px before, 2177 after.
- **An ending**: end the file one second after the last word's decay (here 42.4 s) with a 150 ms audio fade.
