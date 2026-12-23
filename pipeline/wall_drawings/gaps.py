# finds the old wall between arm and body for the WHOLE cut first, then trusts only what lasts: a real gap is there for many frames,
# a "gap" on a fast hand is there for one. Writes gaps.npz (small packed masks, one per finished frame).   use: gaps.py 0..3, then gaps.py join
import sys,json,cv2,numpy as np
import gapfix as G
Y0,X0,X1=1500,120,500
if __name__=='__main__' and sys.argv[1]!='join':
    import base as B
    k=int(sys.argv[1]);cv2.setNumThreads(1);q=B.N//4+1;S=[];L=[]
    for n in range(k*q,min((k+1)*q,B.N)):
        _,v,x=B.where(n/30);e=B.SRC.get(v,int(round(x*30))).astype(np.float32);s=G.both(e);S.append(np.packbits(np.zeros((420,380),np.uint8) if s is None else s[Y0:,X0:X1]))
        p,ok=G._P;z=slice(100,500);gn=np.clip(np.median(e[z,60:1000:7].reshape(-1,3),0)/np.median(p[z,60:1000:7].reshape(-1,3),0),.8,1.25)
        u=cv2.GaussianBlur(e[Y0:,X0:X1],(0,0),1);d=u-p[Y0:,X0:X1]*gn;m=((np.abs(d).max(2)<46)&(d.max(2)-d.min(2)<30)&(ok[Y0:,X0:X1]>0)&(u.max(2)>84)).astype(np.uint8)
        L.append(np.packbits(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))))
    np.savez_compressed(f'gp{k}.npz',S=S,L=L)
elif __name__=='__main__':
    import base as B
    f=[np.load(f'gp{k}.npz') for k in range(4)];S=np.concatenate([z['S'] for z in f]);L=np.concatenate([z['L'] for z in f]);N=len(S)
    un=lambda a:np.unpackbits(a)[:420*380].reshape(420,380);P=np.array([B.where(n/30)[0] for n in range(N)]);V=[B.where(n/30)[1:] for n in range(N)];O=[]
    near=lambda a,b:V[a][0]==V[b][0] and abs(V[a][1]-V[b][1])<.6
    for n in range(N):
        ks=[k for k in range(max(n-6,0),min(n+7,N)) if near(k,n)];c=sum(cv2.dilate(un(S[k]),np.ones((9,9),np.uint8)).astype(np.int16) for k in ks);need=max(3,min(5,len(ks)//2))
        core=(c>=need);o=np.zeros((420,380),np.uint8);l=un(L[n])|(un(S[n])&core);m,lab,st,_=cv2.connectedComponentsWithStats(l.astype(np.uint8))
        for i in range(1,m):
            r=lab==i;h=(r&core).sum()
            if st[i,4]>=60 and h>.35*st[i,4]:o|=r.astype(np.uint8)
        O.append(np.packbits(o))
    O=[un(q).copy() for q in O]                            # follow a known gap from frame to frame, both ways; a sudden jump in size (a hand joining it) is refused
    for step in(1,-1):
        for n in (range(1,N) if step==1 else range(N-2,-1,-1)):
            k=n-step;b=O[k]
            if b.sum()<300 or not near(k,n):continue
            m,lab,st,_=cv2.connectedComponentsWithStats(((un(L[n])>0)|(O[n]>0)).astype(np.uint8));bb=cv2.dilate(b,np.ones((15,15),np.uint8))
            for i in range(1,m):
                r=lab==i;A=st[i,4]
                if A<300 or (O[n][r]>0).mean()>.8:continue
                h=(r&(bb>0)).sum()
                if h>.45*A and A<1.6*b.sum()+400 and st[i,3]+st[i,1]>=415:O[n]|=r.astype(np.uint8)
    bad=0                                                  # last word: real wall is ONE SOLID, evenly lit piece. A match on a palm is ragged: thrown out (seen at 38.3, 64.6, 88.0 s)
    for n in range(N):
        m,lab,st,_=cv2.connectedComponentsWithStats(O[n]);o=np.zeros_like(O[n])
        for i in range(1,m):
            r=(lab==i).astype(np.uint8);c,_=cv2.findContours(r,0,1);h=cv2.contourArea(cv2.convexHull(np.vstack(c)));k=st[i,4]/max(h,1);good=k>=.87 or st[i,4]<250
            if not good and k>=.76:
                _,v,x=B.where(n/30);e=B.SRC.get(v,int(round(x*30))).astype(np.float32);G.both(e);d=cv2.GaussianBlur(e[Y0:,X0:X1],(0,0),1.5)-G._P[0][Y0:,X0:X1];q=cv2.erode(r,np.ones((7,7)))>0;good=q.sum()>50 and d[q].std(0).max()<9
            if good:o|=r
            else:bad+=1
        O[n]=o
    print('ragged pieces thrown out',bad)
    O=[np.packbits(q) for q in O]
    np.savez_compressed('gaps.npz',O=np.array(O));g=np.array([un(a).sum() for a in O]);s=np.array([un(a).sum() for a in S]);print(N,'frames, with a gap now',(g>0).sum(),'before',(s>0).sum(),'frames only before',((s>0)&(g==0)).sum(),'only now',((s==0)&(g>0)).sum())
