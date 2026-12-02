# 16b FIND INSERTS: the clip stretches inside a talking-head reference (see skill reaction-clips, C). Use: python3 16b_find_inserts.py <name> (refs/<name>.mp4)
# Find the inserted clips (reactions, memes) inside a talking-head reference: stretches whose look differs from
# the host's usual frame. Writes work/lib/<name>_inserts.json and a contact sheet per insert.
import sys, json, subprocess, numpy as np, cv2
name = sys.argv[1]; p = f'refs/{name}.mp4'
w, h, step = 90, 160, 0.2
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'fps={1/step},scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
hs = np.array([cv2.normalize(cv2.calcHist([cv2.cvtColor(f, cv2.COLOR_BGR2HSV)], [0, 1], None, [16, 8], [0, 180, 0, 256]), None).flatten() for f in F])
host = np.median(hs, axis=0)
d = np.array([cv2.compareHist(x.astype(np.float32), host.astype(np.float32), cv2.HISTCMP_BHATTACHARYYA) for x in hs])
thr = np.percentile(d, 50) + 0.18
ins = d > thr
segs = []; i = 0
while i < len(ins):
    if ins[i]:
        j = i
        while j < len(ins) and ins[j]: j += 1
        if (j - i) * step >= 0.6: segs.append((round(i * step, 2), round(j * step, 2)))
        i = j
    else: i += 1
json.dump(segs, open(f'work/lib/{name}_inserts.json', 'w'))
for k, (a, b) in enumerate(segs):
    n = min(8, max(2, int((b - a) / 0.4)))
    ts = np.linspace(a + 0.05, b - 0.05, n)
    ims = [cv2.resize(F[min(int(t / step), len(F) - 1)], (135, 240)) for t in ts]
    for im, t in zip(ims, ts): cv2.putText(im, f'{t:.1f}', (3, 14), 0, 0.45, (0, 255, 255), 1)
    cv2.imwrite(f'work/lib/{name}_{k:02d}.jpg', np.hstack(ims))
print(name, len(segs), segs)
