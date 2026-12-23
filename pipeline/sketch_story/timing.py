# WHAT: joins the recorded lines into one voice track and gives every script word a time. NEVER: invent a word the script does not have.
import glob,json,re,sys,difflib,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
from lines import L
SPD=float(sys.argv[1]) if len(sys.argv)>1 else 1.1
PICK=json.load(open('pick.json')) if glob.glob('pick.json') else {}
GAP={0:.34,1:.28,2:.28,3:.28,4:.34,5:.32,6:.2,7:.34,8:.34,9:.36,10:.36,11:.3,12:.26,13:.45,14:.2,15:.5,16:.4,17:.4,18:.35,19:.4,20:.45,21:0}
nm=lambda s:re.sub(r'[^a-z0-9]','',s.lower());m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4);T=.25;out=[];seg=[];words=[];sr=24000;out.append(np.zeros(int(T*sr)))
for i,(txt,_) in enumerate(L):
    a,sr=sf.read(f"tts/s{i:02d}_{PICK.get(str(i),7)}.wav");sf.write('_t.wav',a,sr);import subprocess;rate=len(txt.split())*sr/len(a);spd=min(max(3.2/rate,.94),1.12) if len(txt.split())>3 else 1;subprocess.run(['ffmpeg','-y','-v','error','-i','_t.wav','-af',f'atempo={spd}','_u.wav']);a,sr=sf.read('_u.wav');e=np.convolve(np.abs(a),np.ones(480)/480,'same');k=np.where(e>.006)[0];s0=max(k[0]-int(.04*sr),0);s1=min(k[-1]+int(.10*sr),len(a));a=a[s0:s1].copy()
    r=np.sqrt(np.mean(a[np.abs(a)>.02]**2));a*=.12/r;f=int(.01*sr);a[:f]*=np.linspace(0,1,f);a[-f*4:]*=np.linspace(1,0,f*4)
    import librosa;w16=librosa.resample(a.astype(np.float32),orig_sr=sr,target_sr=16000);S,_=m.transcribe(w16,word_timestamps=True,language='en',initial_prompt='StellaXafe AI. Amara. Claude.');H=[(w.word.strip(),w.start,w.end) for s in S for w in s.words]
    txt=txt.replace('Stellax Safe','StellaXafe').replace('as, "AI','as "AI');R=txt.split();h=[nm(x[0]) for x in H];rr=[nm(x) for x in R];t=[None]*len(R)
    for op,a0,a1,b0,b1 in difflib.SequenceMatcher(None,rr,h,autojunk=False).get_opcodes():
        if op=='equal':
            for q in range(a1-a0):t[a0+q]=H[b0+q][1:]
        elif op=='replace':
            x0,x1=H[b0][1],H[b1-1][2]
            for q in range(a1-a0):t[a0+q]=(x0+(x1-x0)*q/(a1-a0),x0+(x1-x0)*(q+1)/(a1-a0))
        if op!='equal':print(i,op,R[a0:a1],'heard',[x[0] for x in H[b0:b1]])
    D=len(a)/sr
    for q in range(len(R)):
        if t[q] is None:p=t[q-1][1] if q else 0;t[q]=(p,p+.05)
    # invented laughs and long gaps are cut: 0.08 s before the first word, 0.5 s at most between words, 0.25 s after the last
    cuts=[(0,max(t[0][0]-.08,0))]+[(p[1]+.25,n_[0]-.25) for p,n_ in zip(t,t[1:]) if n_[0]-p[1]>.6]+[(t[-1][1]+.25,D)];cuts=[(x,y) for x,y in cuts if y-x>.04]
    fd=int(.012*sr);P=[];at=0
    for x,y in cuts+[(D,D)]:
        z=a[int(at*sr):int(x*sr)].copy()
        if len(z)>2*fd:z[:fd]*=np.linspace(0,1,fd);z[-fd:]*=np.linspace(1,0,fd)
        P.append(z);at=y
    a=np.concatenate(P);mv=lambda v:v-sum(min(max(v-x,0),y-x) for x,y in cuts);t=[(mv(x),mv(y)) for x,y in t];D=len(a)/sr
    for q,x in enumerate(R):words.append(dict(i=i,w=x,s=round(T+t[q][0],3),e=round(T+min(t[q][1],D),3)))
    seg.append((round(T,3),round(T+D,3)));out.append(a);g=GAP[i];out.append(np.zeros(int(g*sr)));T+=len(a)/sr+int(g*sr)/sr
END=T+1.6;out.append(np.zeros(int(1.6*sr)));sf.write('voice_raw.wav',np.concatenate(out),sr);json.dump(dict(seg=seg,words=words,end=round(END,3)),open('tim.json','w'));print('END',END)
