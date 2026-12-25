# finds the person in every frame of a clip; saves colours + outline, cropped, as one npz
import sys,cv2,numpy as np;sys.path.insert(0,'../../humility/work')
from matte import Matte
n=sys.argv[1];v=cv2.VideoCapture(f'gen/{n}.mp4');F=[]
while 1:
    ok,f=v.read()
    if not ok:break
    F.append(f)
m=Matte(.6,1)
for f in F[:10][::-1]:m(f)
P,A=[],[]
for f in F:
    fg,a=m(f);P.append((np.clip(fg,0,1)*255).astype(np.uint8));A.append((np.clip(a,0,1)*255).astype(np.uint8))
np.savez(f'gen/{n}.npz',rgb=np.array(P),a=np.array(A),raw=np.array(F));print(n,len(F),flush=True)
