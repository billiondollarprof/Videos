# The old wall seen between his arm and his body, when it is one bright wedge at the bottom of the frame against dark sleeve and shirt.
# Colour and brightness only, kept if it lasts over neighbouring frames. Never: used on a take where a palm passes there without looking at every mark.
import sys,cv2,numpy as np,base as B
Y0,X0,X1=1640,290,620;S=(280,330)
if sys.argv[1]!='join':
    k=int(sys.argv[1]);q=B.N//4+1;O=[]
    for n in range(k*q,min((k+1)*q,B.N)):
        _,v,x=B.where(n/30);u=cv2.GaussianBlur(B.SRC.get(v,int(round(x*30)))[Y0:,X0:X1],(0,0),1).astype(np.float32);b,g,r=u[...,0],u[...,1],u[...,2]
        core=(r>74)&(r-b>14)&(g>.74*r)|(r>120)&(np.abs(r-b)<22)&(np.abs(r-g)<16);m=((r>50)&(r-b>9)&(g>.74*r)|(r>120)&(np.abs(r-b)<22)&(np.abs(r-g)<16)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
        c,l,s,_=cv2.connectedComponentsWithStats(m);o=np.zeros(S,np.uint8)
        for i in range(1,c):
            z=l==i
            if s[i,4]>40 and _[i][0]>70 and s[i,1]+s[i,3]>=225 and core[z].mean()>.2 and s[i,1]>60 and s[i,2]<130 and s[i,4]<9000:o|=z.astype(np.uint8)
        O.append(np.packbits(o))
    np.save(f'g3_{k}.npy',O)
else:
    O=np.concatenate([np.load(f'g3_{k}.npy') for k in range(4)]);un=lambda a:np.unpackbits(a).reshape(S);P=[B.where(n/30)[0] for n in range(len(O))];U=[un(a) for a in O];R=[]
    for n in range(len(O)):
        c=sum(cv2.dilate(U[k],np.ones((9,9),np.uint8)).astype(int) for k in range(max(n-3,0),min(n+4,len(O))) if P[k]==P[n] or abs(k-n)<2);R.append(np.packbits(U[n]&(c>=2)))
    for n in range(len(O)):                                # missed for a few frames between two good ones: the nearer good mask is used, so it never blinks
        if not R[n].any():
            a=next((k for k in range(n-1,max(n-15,-1),-1) if R[k].any() and P[k]==P[n]),None);b=next((k for k in range(n+1,min(n+15,len(O))) if U[k].any() and P[k]==P[n]),None)
            if a is not None and b is not None:R[n]=R[a] if n-a<=b-n else np.packbits(U[b])
    np.savez_compressed('gaps.npz',O=np.array(R));g=np.array([un(a).sum() for a in R]).astype(int);print('frames with a gap',(g>0).sum(),'biggest',g.max())
    d=np.abs(np.diff(g,prepend=0));pk=[]
    for n in np.argsort(-np.maximum(d,g/6)):
        if all(abs(n-m)>10 for m in pk):pk.append(int(n))
        if len(pk)==40:break
    T=[]
    for n in sorted(pk):
        _,v,x=B.where(n/30);e=B.SRC.get(v,int(round(x*30)))[1500:1920,200:680].copy();e[140:,90:420][un(R[n])>0]=(255,0,0);e=cv2.resize(e,(274,240));cv2.putText(e,f'{n/30:.2f}',(4,20),0,.6,(0,255,255),2);T.append(e)
    cv2.imwrite('gs.jpg',np.vstack([np.hstack(T[i:i+10]) for i in range(0,40,10)]))
