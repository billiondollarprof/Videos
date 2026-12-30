# every frame of him: does the table, the arm or the wall jump in brightness between two frames of the same view? chk.py v1 1.025 file a b -> prints jumps, saves a sheet of him every 0.6 s
import sys,os;d,sp,F,A,B,out=sys.argv[1:7];os.environ['SPEED']=sp;sys.argv=['f',d];import film,cv2,numpy as np
v=cv2.VideoCapture(F);A,B=int(A),int(B);v.set(1,A);p=None;C=[];J=[]
for n in range(A,min(B,film.N)):
    f=v.read()[1]
    if f is None:break
    if any(film.state(film.OLD[min(max(n+k,0),film.N-1)])>=0 for k in(-4,0,4)):p=None;continue
    g=cv2.resize(f,(108,192),interpolation=cv2.INTER_AREA).astype(np.float32)
    if p is not None:
        e=np.abs(g-p).mean(2);w=e[10:140,82:].mean();t=np.median(e[150:,95:])
        if (w>7 or t>16) and abs(film.RAW[n]-film.RAW[n-1])<=1:J.append((round(n/30,2),round(float(w),1),round(float(t),1)))
    p=g
    if n%18==0:s=cv2.resize(f,(198,352),interpolation=cv2.INTER_AREA);cv2.putText(s,'%.1f'%(n/30),(4,14),0,.45,(255,255,255),1);C.append(s)
print(A,'jumps',J[:20],len(J))
while len(C)%13:C.append(np.zeros((352,198,3),np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(C[i:i+13]) for i in range(0,len(C),13)]))
