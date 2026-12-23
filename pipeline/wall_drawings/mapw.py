# word times heard on the raw sound, moved onto the cut. A word goes to the kept pieces it overlaps; its start and end come from there.
import json
P=json.load(open('edl.json'))['P'];o=[]
for w in json.load(open('v1_words.json')):
    h=[p for p in P if min(p['e'],w['e'])-max(p['s'],w['s'])>.04]
    if not h:continue
    in_=sum(min(p['e'],w['e'])-max(p['s'],w['s']) for p in h)
    if len({p['n'] for p in h})==1 and in_<.3*(w['e']-w['s']) and in_<.1:continue
    n=max(h,key=lambda p:min(p['e'],w['e'])-max(p['s'],w['s']))['n'];h=[p for p in h if p['n']==n]
    a=h[0];b=h[-1];o.append(dict(w=w['w'],s=round(a['t']+max(w['s']-a['s'],0),3),e=round(b['t']+min(w['e'],b['e'])-b['s'],3)))
json.dump(o,open('words_raw.json','w'));print(len(o))
