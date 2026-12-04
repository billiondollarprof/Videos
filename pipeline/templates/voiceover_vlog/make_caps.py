# Caption words for the school vlog: his words (as Whisper heard them, corrected below against his own transcript),
# timed by a second Whisper pass over the CUT voice (so timing is true on the final timeline).
import json, re, difflib
E=json.load(open('work/edl.json')); C=json.load(open('work/cut_words.json'))['words']
W=json.load(open('words.json'))['words']
FIX={}   # word number -> his spelling ('' drops a word). Fill from HIS transcript, per video.
n=lambda t:re.sub(r"[^a-z0-9']","",t.lower())
exec(open('work/keep.py').read())
HK=globals().get('HOOK')
exp=[{'i':i,'w':W[i]['w']} for a,b in ([HK] if HK else [])+KEEP for i in range(a,b+1)]; ew=[n(w['w']) for w in exp]; gw=[n(w['w']) for w in C]
# timing per expected word from the cut transcript
sm=difflib.SequenceMatcher(None,ew,gw,autojunk=False)
T=[None]*len(exp)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for k in range(i2-i1): T[i1+k]=(C[j1+k]['s'],C[j1+k]['e'])
    elif tag in('replace',) and j2>j1:
        a,b=C[j1]['s'],C[j2-1]['e']; m=i2-i1
        for k in range(m): T[i1+k]=(a+(b-a)*k/m,a+(b-a)*(k+1)/m)
for k in range(len(T)):                      # unmatched words: spread between neighbours
    if T[k] is None:
        l=k-1
        while l>=0 and T[l] is None: l-=1
        r=k+1
        while r<len(T) and T[r] is None: r+=1
        a=T[l][1] if l>=0 else 0.0; b=T[r][0] if r<len(T) else a+0.3*(r-l)
        if b<a: b=a+0.2
        m=r-l-1; idx=k-l-1
        T[k]=(a+(b-a)*idx/m,a+(b-a)*(idx+1)/m)
caps=[]
for w,(s,e) in zip(exp,T):
    t=FIX.get(w['i'],w['w'])
    if not t: continue
    if caps and s<caps[-1]['s']+0.03: s=caps[-1]['s']+0.03
    caps.append({'w':t,'s':round(s,3),'e':round(max(e,s+0.06),3),'i':w['i']})
for a,b in zip(caps,caps[1:]):                # a word never runs into the next
    if a['e']>b['s']: a['e']=round(b['s'],3)
# v4 (his note 2026-12-04: the caption said "understanding" where he said "organic"): a FIX that turns a word into a
# DIFFERENT word, while both Whisper passes heard the original, is written to work/caption_review.json for
# 17_quality_check.py (check 15). A fix that was checked by ear goes in FIX_OK.
FIX_OK=set()   # fixes checked by ear (or confirmed by him)
heard={}
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for k in range(i2-i1): heard[exp[i1+k]['i']]=C[j1+k]['w']
rev=[]
for i,t in FIX.items():
    if not t or i in FIX_OK: continue
    o_=n(W[i]['w']); f_=n(t)
    if difflib.SequenceMatcher(None,o_,f_).ratio()<0.6 and n(heard.get(i,W[i]['w']))==o_:
        rev.append({'i':i,'heard':W[i]['w'],'caption':t})
json.dump(rev,open('work/caption_review.json','w'))
json.dump(caps,open('caps_raw.json','w')); open('work/script.txt','w').write(' '.join(c['w'] for c in caps))   # v4: the word check reads this; it must follow the captions; json.dump(caps,open('caps.json','w'))
print(len(caps),'words, match',round(sm.ratio(),3)); print(' '.join(f"{i}:{c['w']}" for i,c in enumerate(caps))[:1800])
