# ============================================================
# 04d DEEPFILTER: take the room noise out of his voice with DeepFilterNet3 (a speech-cleaning AI model, MIT/Apache licence)
# What : reads a voice file, removes the background noise (hiss, room, fans, far voices) and writes a 48 kHz mono file.
# Why  : his note on the school vlog v2 (2026-12-03): "there are still background noises... not still very clear".
#        RNNoise + afftdn left the room about 8 to 15 dB louder than DeepFilterNet3 does (measured on the same 20 s).
# Setup: pip install --no-deps deepfilternet safetensors; then the weights, from Hugging Face (GitHub downloads are blocked here):
#          HF_HUB_DISABLE_XET=1 python3 pipeline/04d_deepfilter.py --fetch
#        df/io.py needs one patch for torchaudio 2.x (setup.sh does it): AudioMetaData = object
# Use  : python3 pipeline/04d_deepfilter.py in.wav out.wav       (then a highpass at 70 Hz; no other cleaning, no room bed)
# Never: never run it twice on the same voice (it starts to eat the words), never add a room bed after it.
# ============================================================
import os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(HERE, "..", "models", "DeepFilterNet3")

# ---------- 1. Fetch the weights once (fal/DeepFilterNet3 on Hugging Face: the official DeepFilterNet3 weights) ----------
if "--fetch" in sys.argv:
    import shutil, torch
    from huggingface_hub import hf_hub_download
    from safetensors.torch import load_file
    os.makedirs(os.path.join(MODEL_DIR, "checkpoints"), exist_ok=True)
    shutil.copy(hf_hub_download("fal/DeepFilterNet3", "config.ini"), os.path.join(MODEL_DIR, "config.ini"))
    torch.save(load_file(hf_hub_download("fal/DeepFilterNet3", "model.safetensors")), os.path.join(MODEL_DIR, "checkpoints", "model_120.ckpt.best"))
    print("weights in", MODEL_DIR); sys.exit(0)

# ---------- 2. Clean ----------
import torch
from df.enhance import enhance, init_df
src, out = sys.argv[1], sys.argv[2]
if not os.path.exists(os.path.join(MODEL_DIR, "config.ini")):
    sys.exit("STOP: DeepFilterNet3 weights missing. Run: HF_HUB_DISABLE_XET=1 python3 pipeline/04d_deepfilter.py --fetch")
model, st, _ = init_df(MODEL_DIR, log_level="ERROR")
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()
CH = 48000 * 60                                         # one minute at a time (memory), with 1 s of overlap crossfaded
y = np.zeros_like(x); pos = 0
while pos < len(x):
    a = max(pos - 48000, 0); b = min(pos + CH, len(x))
    e = enhance(model, st, torch.from_numpy(x[a:b])[None]).squeeze(0).numpy()[: b - a]
    seg = e[pos - a:]
    if pos > 0:                                         # crossfade the first second into what is already there
        n = min(48000, len(seg)); w = np.linspace(0, 1, n, dtype=np.float32)
        y[pos - n:pos] = y[pos - n:pos] * (1 - w) + e[pos - a - n:pos - a] * w
    y[pos:b] = seg; pos = b
    print(f"  {b / 48000:.0f} s of {len(x) / 48000:.0f} s", flush=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", "highpass=f=70", out],
               input=y.astype(np.float32).tobytes(), check=True)
print("wrote", out)
