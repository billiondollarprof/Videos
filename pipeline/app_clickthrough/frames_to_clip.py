# FRAMES TO CLIP (Thanksgiving v2, 2026-12-08)
# What : joins the sharp screenshots from record_hospital_app.cjs (app/f_<name>/NNNN.png + times.json) into a smooth
#        30 fps clip, assets/app_<name>.mp4 (1290 x 2796). Each shot is held until the next one, then minterpolate
#        (motion-smoothed in-between frames) makes the scrolls glide instead of stepping.
# Why  : Playwright's own video recording is soft and small; screenshots at 3x are sharp.
# Never: write into the repo (run it inside projects/<name>/, which git ignores).
import json, os, subprocess, sys
names = sys.argv[1:] or ['staff', 'activity', 'money', 'debts']
for n in names:
    # 1. the frame list with each frame's real duration
    d = f'app/f_{n}'; T = json.load(open(f'{d}/times.json'))
    fs = sorted(f for f in os.listdir(d) if f.endswith('.png'))
    with open(f'{d}/list.txt', 'w') as f:
        for i, fn in enumerate(fs):
            dur = (T[i + 1] - T[i]) if i + 1 < len(T) else 0.1
            f.write(f"file '{os.path.abspath(d)}/{fn}'\nduration {max(dur, 0.02):.3f}\n")
        f.write(f"file '{os.path.abspath(d)}/{fs[-1]}'\n")
    # 2. join, smooth to 30 fps, encode
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{d}/list.txt', '-vf',
                    'fps=30,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=1290:2796,format=yuv420p',
                    '-c:v', 'libx264', '-crf', '16', f'assets/app_{n}.mp4'], check=True)
    print('wrote', f'assets/app_{n}.mp4')
