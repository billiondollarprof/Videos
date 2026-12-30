# where his head and eyes point, 10 times a second. part k of n.
import sys,subprocess,numpy as np,json,mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
k,n=int(sys.argv[1]),int(sys.argv[2]);D=806.2;a=D*k/n;d=D/n
L=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='face_landmarker.task'),output_face_blendshapes=True,output_facial_transformation_matrixes=True,min_face_detection_confidence=.3))
p=subprocess.Popen(f'ffmpeg -v error -threads 1 -ss {a:.3f} -i ../raw/main.mp4 -t {d:.3f} -vf fps=10,scale=540:960 -f rawvideo -pix_fmt rgb24 -',shell=True,stdout=subprocess.PIPE)
o=[];i=0
while 1:
    b=p.stdout.read(540*960*3)
    if len(b)<540*960*3:break
    f=np.frombuffer(b,np.uint8).reshape(960,540,3);r=L.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=f.copy()));t=a+i/10;i+=1
    if not r.face_landmarks:o.append([round(t,2)]+[None]*8);continue
    B={c.category_name:c.score for c in r.face_blendshapes[0]};M=r.facial_transformation_matrixes[0][:3,:3];M=M/np.linalg.norm(M,axis=0)
    yaw=np.degrees(np.arctan2(M[0,2],M[2,2]));pit=np.degrees(-np.arcsin(M[1,2]));P=r.face_landmarks[0]
    ex=((B['eyeLookOutLeft']-B['eyeLookInLeft'])+(B['eyeLookInRight']-B['eyeLookOutRight']))/2;ey=((B['eyeLookDownLeft']+B['eyeLookDownRight'])-(B['eyeLookUpLeft']+B['eyeLookUpRight']))/2
    o.append([round(t,2)]+[round(float(v),3) for v in(yaw,pit,ex,ey,(B['eyeBlinkLeft']+B['eyeBlinkRight'])/2,P[1].x,P[1].y,P[152].y-P[10].y)])
json.dump(o,open(f'gz{k}.json','w'))
