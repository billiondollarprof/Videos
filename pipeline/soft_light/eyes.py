# his eyes every 0.3 s wherever he is on screen, from the graded frames: eyes.py v2 k of out
import sys;d,k,of,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];sys.argv=['f',d];import film,cv2,numpy as np
C=[]
L=[n for n in range(0,film.N,9) if film.state(film.OLD[n])<0];q=-(-len(L)//of)
for n in L[k*q:(k+1)*q]:
    f=film.frame(n)[300:1150,60:1000];c=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml').detectMultiScale(cv2.resize(f,None,fx=.35,fy=.35),1.1,3)
    x,y,w,h=(max(c,key=lambda r:r[2])/.35).astype(int) if len(c) else (150,80,560,560)
    s=cv2.resize(f[max(0,y+int(.12*h)):y+int(.62*h),x:x+w],(250,125));cv2.putText(s,'%.1f'%film.OLD[n],(4,16),0,.5,(0,255,255),1);C.append(s)
while len(C)%10:C.append(np.zeros((125,250,3),np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(C[i:i+10]) for i in range(0,len(C),10)]))
