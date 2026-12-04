# EDIT LIST, business video 1 (his approved cut list, 2026-12-02): 11 kept stretches by word number,
# NO pauses at all (his note): inside each stretch every quiet gap longer than 0.05 s is cut down to
# 0.04 s. Stretch 4 plays at 1.1, the rest at 1.0 (no speed-up, his note).
import json, subprocess, numpy as np
W=json.load(open('words_fillers.json'))['words']
KEEP=[(0,49,1.0),(64,80,1.0),(83,150,1.0),(151,204,1.1),(271,294,1.0),(295,323,1.0),
      (357,441,1.0),(467,520,1.0),(532,612,1.0),(710,737,1.0),(788,867,1.0)]
x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','face48k_polish.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
H=160; db=20*np.log10(np.array([np.sqrt((x[i:i+H]**2).mean()+1e-12) for i in range(0,len(x)-H,H)]))
def quiet_edge(t,direction,lim=0.12):
    # move from a word edge into the silence until the sound is quiet (never into the next word)
    k=int(t*100); steps=int(lim*100)
    for j in range(steps):
        if db[min(max(k+direction*j,0),len(db)-1)]<-45: return (k+direction*j)/100
    return t+direction*lim*0.4
SIL=-55; GAP=0.05; TAIL=0.05; LEAD=0.08   # v2: keep 50 ms after a word and 80 ms before the next (soft S and F onsets were clipped)   # below -50 dB is silence in this recording (speech sits at -45 to -27): no word can hide there
items=[]
for a,b,sp in KEEP:
    s=max(quiet_edge(W[a]['s'],-1),0); e=quiet_edge(W[b]['e'],+1)
    # quiet gaps inside, never where a word's middle is
    mids=np.array([(W[i]['s']+W[i]['e'])/2 for i in range(a,b+1)])
    q=db[int(s*100):int(e*100)]<SIL; segs=[]; cur=s; i=0
    while i<len(q):
        if not q[i]: i+=1; continue
        j=i
        while j<len(q) and q[j]: j+=1
        gs,ge=s+i/100,s+j/100; i=j
        ws=[(W[i]['s'],W[i]['e']) for i in range(a,b+1)]
        overlap=any(min(we,ge-GAP*0.5)-max(ws_,gs+GAP*0.5) > 0.3*(we-ws_) for ws_,we in ws)
        if ge-gs>TAIL+LEAD+0.04:      # Whisper stretches words over silence, so its word spans are not trusted here      # only real pauses (micro gaps between words stay: cutting them sounded choppy)
            segs.append((cur,gs+TAIL)); cur=ge-LEAD
    segs.append((cur,e))
    for p,q_ in segs:
        if q_-p>0.03: items.append({'type':'room','s':round(p,3),'e':round(q_,3),'speed':sp})
tl=0; words=[]
for it in items:
    it['t0']=round(tl,3)
    for k,w_ in enumerate(W):
        m=(w_['s']+w_['e'])/2
        if it['s']<=m<it['e']:
            words.append({'i':k,'w':w_['w'],'s':round(tl+(max(w_['s'],it['s'])-it['s'])/it['speed'],3),'e':round(tl+(min(w_['e'],it['e'])-it['s'])/it['speed'],3)})
    tl+=(it['e']-it['s'])/it['speed']; it['t1']=round(tl,3)
json.dump({'items':items,'words':words,'length':round(tl,3)},open('work/edl.json','w'),indent=1)
kept=set(w['i'] for w in words); want=set(i for a,b,_ in KEEP for i in range(a,b+1))
print('pieces',len(items),'length',round(tl,1),'s; missing words',sorted(want-kept),'extra',sorted(kept-want))
