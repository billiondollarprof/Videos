# ============================================================
# FACE TRACK (his note on business v2, 2026-12-02: "my head is floating down the screen")
# What : finds his eyes in every 3rd frame of a face video (YuNet face detector, OpenCV) and writes a smooth track
#        work/face_track.json = {"fps": 10, "x": [...], "y": [...]} (eye centre, 0..1 of the source frame).
#        vlog_render.py uses it ("anchor" on a clip shot) so every zoom keeps his eyes at the same height on screen.
# Use  : python3 pipeline/room/face_track.py work/face_cut.mp4 [work/face_track.json]
# Never: never changes the video; a frame with no face keeps the last position.
# ============================================================
import sys, json, subprocess, numpy as np, cv2
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else 'work/face_track.json'
W, H, FPS = 270, 480, 10
det = cv2.FaceDetectorYN.create('/home/user/Videos/models/yunet.onnx', '', (W, H), 0.6)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps={FPS},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
xs, ys, last = [], [], (0.5, 0.3)
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    _, f = det.detect(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    if f is not None and len(f):
        r = max(f, key=lambda r: r[2] * r[3])
        last = ((r[4] + r[6]) / 2 / W, (r[5] + r[7]) / 2 / H)     # the middle of the two eyes
    xs.append(last[0]); ys.append(last[1])
# smooth over about 0.8 s, so the frame follows his body calmly, never jitters
k = np.ones(9) / 9
sm = lambda a: np.convolve(np.pad(a, 4, mode='edge'), k, 'valid').tolist()
json.dump(dict(fps=FPS, x=sm(np.array(xs)), y=sm(np.array(ys))), open(out, 'w'))
print('tracked', len(xs), 'frames; eye height median', round(float(np.median(ys)), 3), 'range', round(min(ys), 3), round(max(ys), 3))
