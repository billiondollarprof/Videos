# table corner, every frame of the finished video: does anything pop beside his arm? measures one-frame jumps that come straight back
import sys,cv2,numpy as np;f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);v=cv2.VideoCapture(f);v.set(1,a);p=[];n=a;R=[]
while n<b:
    ok,x=v.read()
    if not ok:break
    q=cv2.resize(x[1300:1920,540:],(135,155),interpolation=cv2.INTER_AREA).astype(np.float32).mean(2);p=(p+[q])[-3:]
    if len(p)==3:
        A,B,C=p;j=np.minimum(np.abs(B-A),np.abs(B-C))*(np.abs(A-C)<4);cut=np.abs(A-C).mean()>8
        if not cut and (j>14).sum()>=25:R.append((round((n-1)/30,2),int((j>14).sum())))
    n+=1
print(R)
