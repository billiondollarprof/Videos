# the graded picture of only those frames of the recording that will be seen: rawbase.py v1 list | rawbase.py v1 k n. Writes v1/r/k.mp4, k_m.mkv, and (list) v1/r/index.json
# Why: keyed to the recording, not to the finished video, so a new cut never needs a new grade.
import sys,json,os
d=sys.argv[1];NC=8
if sys.argv[2]=='list':
    sys.argv=['film.py',d];import film
    F=sorted({film.RAW[n] for n in range(film.N) if any(film.state(film.OLD[min(max(n+k,0),film.N-1)])<0 for k in range(-4,5))});os.makedirs(d+'/r',exist_ok=True);c=len(F)//NC+1
    json.dump([(f,i//c,i%c) for i,f in enumerate(F)],open(d+'/r/index.json','w'));print(len(F),'frames');sys.exit()
import subprocess,cv2,numpy as np,mediapipe as mp;from mediapipe.tasks.python import vision,BaseOptions
from matte import Matte;import grade
cv2.setNumThreads(1);k=int(sys.argv[2]);F=[f for f,q,_ in json.load(open(d+'/r/index.json')) if q==k]
L=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='face_landmarker.task'),min_face_detection_confidence=.3))
enc=lambda f,s,x:subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt {f} -s {s} -r 30 -i - {x}'.split(),stdin=subprocess.PIPE)
o=enc('bgr24','1080x1920',f'-c:v libx264 -preset veryfast -crf 13 -g 30 -threads 1 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {d}/r/{k}.mp4');q=enc('gray','540x960',f'-c:v ffv1 {d}/r/{k}_m.mkv')
v=cv2.VideoCapture('../raw/main.mp4');at=-99;m=Matte(.3,1)
for r in F:
    if not 0<r-at<=8:s=max(r-6,0);v.set(1,s);at=s-1;m.reset()
    while at<r:f=v.read()[1];at+=1;fg,mm=m(f)
    z=L.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=f[...,::-1].copy())).face_landmarks;l=[(p.x,p.y) for p in z[0]] if z else None
    o.stdin.write(grade.grade(f,mm.copy(),l).tobytes());q.stdin.write((cv2.resize(mm,(540,960),interpolation=cv2.INTER_AREA)*255).astype(np.uint8).tobytes())
for z in(o,q):z.stdin.close();z.wait()
print('done',d,k,len(F),flush=True)
