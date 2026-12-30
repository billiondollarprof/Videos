import sys,cv2,numpy as np
r=[]
for n in sys.argv[2:]:
    i=cv2.imread(f'art/{n}.png');i=np.zeros((512,288,3),np.uint8) if i is None else cv2.resize(i,(288,512),interpolation=cv2.INTER_AREA);cv2.putText(i,n,(6,24),0,.8,(0,0,0),4);cv2.putText(i,n,(6,24),0,.8,(255,255,255),2);r.append(i)
while len(r)%7:r.append(np.zeros_like(r[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(r[k:k+7]) for k in range(0,len(r),7)]))
