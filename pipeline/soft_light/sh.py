import sys,cv2,numpy as np;F,a,b,st,out=sys.argv[1],*map(float,sys.argv[2:5]),sys.argv[5]
v=cv2.VideoCapture(F);C=[];n=int(a*30);v.set(1,n);k=int(st*30)
while n<b*30:
    ok,f=v.read()
    if not ok:break
    if (n-int(a*30))%k==0:s=cv2.resize(f,(198,352),interpolation=cv2.INTER_AREA);cv2.putText(s,'%.1f'%(n/30),(4,14),0,.45,(255,255,255),1);C.append(s)
    n+=1
while len(C)%13:C.append(np.zeros((352,198,3),np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(C[i:i+13]) for i in range(0,len(C),13)]))
