import sys,re,json,difflib,librosa;from faster_whisper import WhisperModel
d=sys.argv[1];a,b=float(sys.argv[2]),float(sys.argv[3]);x=librosa.load(d+'/'+sys.argv[4],sr=16000,offset=a,duration=b-a)[0];w=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=1)
n=lambda s:re.sub(r"[^a-z0-9' ]",'',s.lower()).split();h=n(' '.join(z.text for z in w.transcribe(x,language='en',condition_on_previous_text=False,initial_prompt='Um, uh, eh, so, AI.')[0]));c=[q for w_ in json.load(open(d+'/cap.json')) if a<=w_['s']<b for q in n(w_['w'])]
for t,i,j,k,l in difflib.SequenceMatcher(None,c,h,False).get_opcodes():
    if t!='equal':print(t,'said:',' '.join(c[max(i-1,0):j+1]),'| heard:',' '.join(h[max(k-1,0):l+1]))
