# writes the SOUNDS that are there, letter by letter with times. No language guessing, so a missing word stays missing.
import torch,numpy as np,subprocess
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor
N='facebook/wav2vec2-large-960h-lv60-self'
P=Wav2Vec2Processor.from_pretrained(N);M=Wav2Vec2ForCTC.from_pretrained(N).eval();torch.set_num_threads(4)
V={v:k for k,v in P.tokenizer.get_vocab().items()}
def load(f):return np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac 1 -ar 16000 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
def words(x,off=0.):
    with torch.no_grad():l=M(P(x,sampling_rate=16000,return_tensors='pt').input_values).logits[0].argmax(-1).numpy()
    o=[];w='';s=e=0;last=0
    for i,k in enumerate(l):
        t=i*.02+off
        c=V[int(k)]
        if c=='|':
            if w:o.append((w,round(s,2),round(e,2)));w=''
        elif len(c)==1 and k!=last:
            if not w:s=t
            w+=c;e=t+.02
        elif len(c)==1:e=t+.02
        last=k
    if w:o.append((w,round(s,2),round(e,2)))
    return o
