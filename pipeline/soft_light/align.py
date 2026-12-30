# gives every caption word its time in the finished video (after the 1.1 speed). align.py v1
import re,sys,json,numpy as np,torch,text
from ctc import P as PR,M,V,load
torch.set_num_threads(2);d=sys.argv[1];T=getattr(text,d.upper());E=json.load(open(d+'/edl.json'))['P'];x=load(d+'/voice.wav');ID={v:k for k,v in V.items()};NUM={'50':'FIFTY','70':'SEVENTY','80':'EIGHTY'};out=[];sc=[]
for n in dict.fromkeys(p['n'] for p in E):
    q=[p for p in E if p['n']==n];a=q[0]['t'];b=q[-1]['t']+q[-1]['d'];y=x[int(a*16000):int(b*16000)]
    with torch.no_grad():lp=torch.log_softmax(M(PR(y,sampling_rate=16000,return_tensors='pt').input_values).logits[0],-1).numpy()
    ws=T[n].split();tk=[];ow=[]
    for i,w in enumerate(ws):
        u=NUM.get(w.strip(',.?'),re.sub(r"[^A-Z']",'',w.upper()))
        for ch in u:tk.append(ID[ch]);ow.append(i)
        if i<len(ws)-1:tk.append(ID['|']);ow.append(-1)
    S=[0];O=[-1]
    for t,o in zip(tk,ow):S+=[t,0];O+=[o,-1]
    S=np.array(S);F,J=len(lp),len(S);D=np.full(J,-1e9);D[0]=lp[0,0];D[1]=lp[0,S[1]];B=np.zeros((F,J),np.int8);sk=np.zeros(J,bool);sk[2:]=(S[2:]!=0)&(S[2:]!=S[:-2])
    for f in range(1,F):
        c0=D;c1=np.r_[-1e9,D[:-1]];c2=np.where(sk,np.r_[-1e9,-1e9,D[:-2]],-1e9);c=np.stack([c0,c1,c2]);k=c.argmax(0);B[f]=k;D=c.max(0)+lp[f,S]
    j=J-1 if D[-1]>D[-2] else J-2;pt=[]
    for f in range(F-1,-1,-1):pt.append(j);j=j-int(B[f,j])
    pt=pt[::-1];dt=(b-a)/F
    for i,w in enumerate(ws):
        fr=[f for f,j in enumerate(pt) if O[j]==i];s=a+max(fr[0]-1,0)*dt;e=a+(fr[-1]+2)*dt;sc.append((np.mean([lp[f,S[pt[f]]] for f in fr]),n,w));out.append(dict(w=w,n=n,s=round(s/1.1,3),e=round(min(e,b)/1.1,3)))
for p,q in zip(out,out[1:]):
    if q['s']<=p['s']:q['s']=round(p['s']+.04,3)
    p['e']=min(p['e'],q['s'])
json.dump(out,open(d+'/cap.json','w'));print(d,len(out),'weak:',[(n,w,round(float(s),1)) for s,n,w in sorted(sc)[:22]])
