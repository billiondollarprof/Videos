# the graded picture of the finished cut, once: base.py v1 k n. Writes v1/b/k.mp4 (picture), k_m.mkv (his outline, half size), k.json (face position)
import sys,json,subprocess,cv2,numpy as np,mediapipe as mp;from mediapipe.tasks.python import vision,BaseOptions
from matte import Matte;import grade
cv2.setNumThreads(1);d,k,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);E=json.load(open(d+'/edl.json'));P=E['P'];A=json.load(open(d+'/away.json'));N=int(E['D']/1.1*30)+16
def raw(i):
    t=i/30*1.1;p=[p for p in P if p['t']<=t+1e-6][-1];return min(int(round((p['s']+min(t-p['t'],p['d'] if p is not P[-1] else 9))*30)),24185)
L=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='face_landmarker.task'),min_face_detection_confidence=.3))
a,b=N*k//n,N*(k+1)//n
if len(sys.argv)>4:b=a+int(sys.argv[4])
enc=lambda f,s,x:subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt {f} -s {s} -r 30 -i - {x}'.split(),stdin=subprocess.PIPE)
o=enc('bgr24','1080x1920',f'-c:v libx264 -preset veryfast -crf 13 -threads 1 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {d}/b/{k}.mp4');q=enc('gray','540x960',f'-c:v ffv1 {d}/b/{k}_m.mkv')
v=cv2.VideoCapture('../raw/main.mp4');at=-99;m=Matte(.3,1);J=[];g=None;al=None
for i in range(a,b):
    if g is not None and any(x+8<i<y-8 for x,y in A):o.stdin.write(g.tobytes());q.stdin.write(al.tobytes());J.append(None);continue
    r=raw(i)
    if r!=at or g is None:
        if not 0<r-at<=4:
            s=max(r-6,0);v.set(1,s);at=s-1;m.reset()
        while at<r:
            f=v.read()[1];at+=1;fg,mm=m(f)
        z=L.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=f[...,::-1].copy())).face_landmarks;l=[(p.x,p.y) for p in z[0]] if z else None
        g=grade.grade(f,mm.copy(),l);al=(cv2.resize(mm,(540,960),interpolation=cv2.INTER_AREA)*255).astype(np.uint8);jj=[round(l[152][1]*1920),round(l[10][1]*1920),round(l[1][0]*1080)] if l else None
    o.stdin.write(g.tobytes());q.stdin.write(al.tobytes());J.append(jj)
for z in(o,q):z.stdin.close();z.wait()
json.dump(J,open(f'{d}/b/{k}.json','w'));print('done',d,k,a,b,flush=True)
