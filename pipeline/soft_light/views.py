# lists every view of a video with its time and length: views.py v1. Warns about views too long or too short, and pictures on top of each other
import sys;d=sys.argv[1];sys.argv=['f',d];import film
p=None;L=[]
for n in range(film.N):
    t=film.OLD[n];i=film.state(t);v=('him',max(k for k in range(len(film.MARK)) if film.MARK[k]<=t+1e-3)) if i<0 else (film.SH[i][2],i)
    if v!=p:L.append([v[0],n,t]);p=v
D=[(b[1]-a[1])/30 for a,b in zip(L,L[1:]+[['',film.N]])];print(film.N/30,len(L),'views, average %.1f'%(sum(D)/len(D)));print([(a[0],round(a[2],1),round(q,1)) for a,q in zip(L,D)])
print('long',[(a[0],round(a[2],1),round(q,1)) for a,q in zip(L,D) if q>4],'short',[(a[0],round(a[2],1),round(q,1)) for a,q in zip(L,D) if q<.8],'overlap',[(a[2],b[2]) for a,b in zip(film.SH,film.SH[1:]) if a[1]>b[0]+.01])
