"""
AI CLIP: turn one picture into a short moving clip, free.

What it is: sends a picture and a sentence to LTX-Video (an open AI video model)
running on a free Hugging Face Space, and saves the clip it sends back.
Why it exists: our cloud machine has no graphics card, so it cannot run the model.
What it must never do: hold, print or ask for the token. The token is saved in the
environment's network secrets and is added to each request on the way out.

IMPORTANT: keep token=False below. A placeholder token makes gradio_client send a
second header (x-hf-authorization) with the placeholder in it, and Hugging Face then
counts us as anonymous ("quota exceeded"). Found 2026-12-22.

Quota, measured 2026-12-22 on a free account: 300 s of GPU time a day. One 2 s clip
and six 4 s clips (576x1024) used 261 s. A new clip needs 120 s left to START.
So plan on about 6 clips a day.

Use: python3 ai_clip.py picture.jpg "what moves, static camera" out.mp4 [seconds]
Needs: pip install gradio_client
"""
import shutil
import sys

from gradio_client import Client, handle_file

# 1. What to make
picture, words, out = sys.argv[1:4]
seconds = float(sys.argv[4]) if len(sys.argv) > 4 else 4

# 2. Ask the Space for the clip
client = Client("Lightricks/ltx-video-distilled", token=False, verbose=False)
result = client.predict(
    prompt=words,
    negative_prompt="worst quality, blurry, distorted, jittery",
    input_image_filepath=handle_file(picture),
    input_video_filepath=None,
    height_ui=1024,
    width_ui=576,
    mode="image-to-video",
    duration_ui=seconds,
    ui_frames_to_use=9,
    seed_ui=42,
    randomize_seed=True,
    ui_guidance_scale=1,
    improve_texture_flag=True,
    api_name="/image_to_video",
)

# 3. Save it
shutil.copy(result[0]["video"], out)
print("saved", out, "seed", result[1])
