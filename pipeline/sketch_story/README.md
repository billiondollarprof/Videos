# Sketch story
A full-screen drawn story with a made voice and music. No camera, no footage. Built 2026-12-23 (first one: 2 min 21 s).

Order: `voice.py` (the voice) > `timing.py` (1.1 speed, word times) > `listen.py` (check) > `mix.py` (voice, music, sounds) >
`render.py sheet out.jpg 300 t1 t2 ...` (look at stills) > `full.sh out.mp4`.

- `sketch.py`: the pen, the paper, the little man and his props. `man(lh=, rh=)` says where each hand goes.
- `scenes.py`: one function per line of the script. `c(line,'word')` is the moment that word is said.
- `lines.py`: the shape of the script file. The real script stays in `projects/`.
- Fonts needed beside it: `PermanentMarker-Regular.ttf` (install it in `~/.fonts`) and Plus Jakarta Sans as `PJS.ttf`.
- `pip install qwen-tts --no-deps`, then torch, torchaudio (CPU), transformers 4.57.3, accelerate, librosa, einops, pycairo. An empty `sox.py`
  with `class Transformer: pass` on `PYTHONPATH` gets past a missing part that is not used.
- The voice takes about 6 seconds of work for 1 second of speech. Start it first and draw while it runs, with rough timings.
