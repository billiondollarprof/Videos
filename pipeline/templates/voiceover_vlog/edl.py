# EDIT LIST, school vlog (2026-12-03): the kept stretches by word number (his retakes cut: the LAST clean take stays),
# played at 1.2. Pauses kept short but real: a breath after a sentence, a tiny one inside it.
# Reads: words.json, face48k_df.wav.  Writes: work/edl.json (items with source and timeline times, words on the timeline)
import json, subprocess, numpy as np, sys
W=json.load(open('words.json'))['words']
SP=1.1                                     # 1.1 for a face video (his choice), 1.2 for a voiceover; per-sentence pace adds up to 0.1
exec(open('work/keep.py').read())          # KEEP=[(a,b), ...]  (see work/plan.py for the names)
M=[]                                      # v3b: stretches that touch (b+1 == next a) are one stretch: no cut between kept words
for a,b in KEEP:
    if M and M[-1][1]+1==a: M[-1]=(M[-1][0],b)
    else: M.append((a,b))
KEEP=M
x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','face48k_df.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
H=160; db=20*np.log10(np.array([np.sqrt((x[i:i+H]**2).mean()+1e-12) for i in range(0,len(x)-H,H)]))
def runs_below(lo,hi,th=-65,min_len=5):
    # quiet stretches (10 ms frames under th) of at least min_len frames between lo and hi seconds
    i0,i1=max(int(lo*100),0),min(int(hi*100),len(db)-1); out=[]; i=i0
    while i<=i1:
        if db[i]<th:
            j=i
            while j<=i1 and db[j]<th: j+=1
            if j-i>=min_len: out.append((i/100,j/100))
            i=j
        else: i+=1
    return out
def quiet_edge(t,direction,lo,hi):
    # v3b (check 10 found clipped edges; his note on v2: "the beginning of the sentence did not come out").
    # Whisper's word edges can be 0.1 to 0.3 s off, so the cut goes in the nearest REAL quiet (50 ms or more under -65 dB on
    # the DeepFilterNet voice) on the outside of the word, inside the window [lo, hi] (bounded by the neighbouring words).
    # A 20 ms closure before a "t" release is not quiet: the release is kept. Keep up to 40 ms of the quiet next to the word.
    # No quiet at all (he runs straight into a removed word): cut at the deepest dip in the window.
    R=runs_below(lo,hi)
    if direction>0:                        # end of a kept stretch
        after=[r for r in R if r[0]>=t-0.03]; before=[r for r in R if r[0]<t-0.03]
        r=after[0] if after else (before[-1] if before else None)
        if r: return min(r[1],r[0]+0.04)
    else:                                  # start of a kept stretch
        before=[r for r in R if r[1]<=t+0.03]; after=[r for r in R if r[1]>t+0.03]
        r=before[-1] if before else (after[0] if after else None)
        if r: return max(r[0],r[1]-0.04)
    i0,i1=int(lo*100),int(hi*100)
    if i1-i0<2: return t
    return (i0+int(np.argmin(db[i0:i1+1])))/100
SIL=-65                                   # DeepFilterNet voice: the room is near -100 dB, below -65 is silence
# v3 speed (his note on v2): not one speed for all. His pace per sentence (syllables per second of speech) decides it:
# a normal sentence plays at 1.2, a slow one up to 1.3, so the whole video feels evenly paced. Steps of 0.05.
sys.path.insert(0,'../../pipeline'); from pace import syl   # one syllable counter for the edit list and the check
kept=sorted(set(i for a,b in KEEP for i in range(a,b+1)))
sent_of={}; cur=[]; sents=[]
for i in kept:
    cur.append(i)
    if W[i]['w'].rstrip().endswith(('.','?','!')) or (i+1 not in sent_of and i+1 not in kept): sents.append(cur); cur=[]
if cur: sents.append(cur)
rates=[]
for sw in sents:
    talk=sum(W[i]['e']-W[i]['s'] for i in sw); n=sum(syl(W[i]['w']) for i in sw)
    rates.append(n/max(talk,0.3) if len(sw)>=4 else None)
med=float(np.median([r for r in rates if r]))
SPEED_OF={}
for sw,r in zip(sents,rates):
    sp=SP if r is None or r>=0.92*med else (SP+0.05 if r>=0.87*med else SP+0.1)   # v3b: 0.87 (check 12 found one at 1.25 still slow)     # only CLEARLY slow sentences go faster
    for i in sw: SPEED_OF[i]=round(sp,2)
import os
PF=json.load(open('work/pace_fix.json')) if os.path.exists('work/pace_fix.json') else {}   # from 17_quality_check.py check 12
for k,v in PF.items():
    for sw in sents:
        if int(k) in sw:
            for i in sw: SPEED_OF[i]=max(SPEED_OF[i],v)
def speed_at(t):
    k=min(kept,key=lambda i:abs((W[i]['s']+W[i]['e'])/2-t)); return SPEED_OF[k]
items=[]
HK=globals().get('HOOK')
for a,b in ([HK] if HK else [])+KEEP:
    lo=max(W[a]['s']-0.40,(W[a-1]['s']+0.05) if a>0 else 0.0); hi=W[a]['s']+min(0.15,(W[a]['e']-W[a]['s'])/2)
    s=max(quiet_edge(W[a]['s'],-1,lo,hi),0)
    s=globals().get('START',{}).get(a,s)        # v5: a start set by hand from the loudness (keep.py START={word: source time})
    lo=W[b]['e']-min(0.15,(W[b]['e']-W[b]['s'])/2); hi=min(W[b]['e']+0.40,(W[b+1]['e']-0.05) if b+1<len(W) else 1e9)
    e=quiet_edge(W[b]['e'],+1,lo,hi)
    q=db[int(s*100):int(e*100)]<SIL; segs=[]; cur=s; i=0
    while i<len(q):
        if not q[i]: i+=1; continue
        j=i
        while j<len(q) and q[j]: j+=1
        gs,ge=s+i/100,s+j/100; i=j
        # which word ends just before this gap? a sentence end keeps a longer breath
        before=max((k for k in range(a,b+1) if W[k]['e']<=gs+0.05),default=a)
        sent=W[before]['w'].rstrip().endswith(('.','?','!'))
        tail,lead=(0.14,0.16) if sent else (0.07,0.12)          # v3: a longer lead, so a soft first sound (h, s, f) is never cut
        if ge-gs>tail+lead+0.04:
            segs.append((cur,gs+tail)); cur=ge-lead
    segs.append((cur,e))
    for p,q_ in segs:
        if q_-p>0.03: items.append({'type':'room','s':round(p,3),'e':round(q_,3),'speed':speed_at((p+q_)/2)})
# v5 (Thanksgiving, 2026-12-08): CUTS by exact SOURCE time (CLAUDE.md Cutting 3a). His voice runs one word into the next
# ("us because especially", "initially the the speed"), so a word cut can find no quiet and leaves the word in.
# CUTS=[(s,e), ...] in work/keep.py removes exactly that stretch from every piece it touches. Times read from the
# loudness every 10 ms and the large Whisper model, never from Whisper medium alone.
for cs,ce in globals().get('CUTS',[]):
    out=[]
    for it in items:
        if it['e']<=cs or it['s']>=ce: out.append(it); continue
        if it['s']<cs-0.03: out.append(dict(it,e=round(cs,3)))
        if it['e']>ce+0.03: out.append(dict(it,s=round(ce,3)))
    items=out
if HK:                                    # v4: the hook, then a breath of silence (type 'gap'), then the video
    n_hook=sum(1 for it in items if HK[0]<=next((k for k,w_ in enumerate(W) if it['s']<=(w_['s']+w_['e'])/2<it['e']),-1)<=HK[1])
    items.insert(n_hook,{'type':'gap','dur':HOOK_GAP,'speed':1.0,'s':0,'e':0})
TAIL=globals().get('TAIL',0)                # v5: the last shot runs on a moment after his last word (a clear ending, never a cut-off)
if TAIL: items[-1]['e']=round(min(items[-1]['e']+TAIL,len(x)/16000-0.1),3)
tl=0; words=[]
for it in items:
    it['t0']=round(tl,3)
    if it['type']=='gap': tl+=it['dur']; it['t1']=round(tl,3); continue
    for k,w_ in enumerate(W):
        m=(w_['s']+w_['e'])/2
        if it['s']<=m<it['e']:
            words.append({'i':k,'w':w_['w'],'s':round(tl+(max(w_['s'],it['s'])-it['s'])/it['speed'],3),'e':round(tl+(min(w_['e'],it['e'])-it['s'])/it['speed'],3)})
    tl+=(it['e']-it['s'])/it['speed']; it['t1']=round(tl,3)
from collections import Counter
print('speeds (pieces):',dict(Counter(it['speed'] for it in items)),'median pace',round(med,2),'syllables/s')
json.dump({'items':items,'words':words,'length':round(tl,3),'speed':SP},open('work/edl.json','w'),indent=1)
kept=set(w['i'] for w in words); want=set(i for a,b in KEEP for i in range(a,b+1))
print('pieces',len(items),'length',round(tl,1),'s; missing words',sorted(want-kept),'extra',sorted(kept-want))
