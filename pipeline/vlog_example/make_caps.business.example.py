# Caption words for business video 1: every word of the approved stretches (none dropped), mapped to the cut
# timeline, with the words Whisper misheard set right (checked against what he meant).
import json
E = json.load(open('work/edl.json')); W = json.load(open('words_fillers.json'))['words']
KEEP = [(0,49),(64,80),(83,150),(151,204),(271,294),(295,323),(357,441),(467,520),(532,612),(710,737),(788,867)]
FIX = {0: 'As', 296: 'built', 301: 'StellaXafe.', 302: 'stellaxafe', 303: '.com', 328: 'chats',
       365: 'we', 384: 'model', 385: '', 377: 'Claude,', 378: 'ChatGPT,', 379: '', 380: 'OpenAI,', 381: '', 427: 'train', 456: 'chat', 724: 'proffer',
       168: "business's", 169: 'own'}
def to_out(t):
    best = None
    for it in E['items']:
        if it['s'] - 0.001 <= t <= it['e'] + 0.001: return it['t0'] + (t - it['s']) / it['speed']
        d = min(abs(t - it['s']), abs(t - it['e']))
        if best is None or d < best[0]: best = (d, it['t0'] if abs(t - it['s']) < abs(t - it['e']) else it['t1'])
    return best[1]
caps = []
for a, b in KEEP:
    for i in range(a, b + 1):
        w = FIX.get(i, W[i]['w'])
        if not w: continue
        s, e = to_out(W[i]['s']), to_out(W[i]['e'])
        if caps and s < caps[-1]['s'] + 0.02: s = caps[-1]['s'] + 0.02
        caps.append({'w': w.replace(' -', '-'), 's': round(s, 3), 'e': round(max(e, s + 0.05), 3), 'i': i})
json.dump(caps, open('caps_raw.json', 'w')); json.dump(caps, open('caps.json', 'w'))
print(len(caps), 'words;', ' '.join(c['w'] for c in caps)[:400])
