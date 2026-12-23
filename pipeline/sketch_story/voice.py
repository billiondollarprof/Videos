# WHAT: speaks every line with Qwen3-TTS (Apache 2.0) on our own machine, speaker Aiden. NEVER: Anthony's voice, or any real person's.
# RUN: gen.py seed [line numbers]
import torch,sys,soundfile as sf,librosa,numpy as np
from qwen_tts import Qwen3TTSModel
from lines import L
torch.set_num_threads(4);m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice",device_map="cpu",dtype=torch.float32)
s=int(sys.argv[1])
for i in [int(x) for x in sys.argv[2:]] or range(len(L)):
    t,e=L[i];torch.manual_seed(s);w,r=m.generate_custom_voice(text=t,language="English",speaker="Aiden",instruct=e);sf.write(f'tts/s{i:02d}_{s}.wav',w[0],r);f=librosa.yin(w[0].astype(np.float32),fmin=65,fmax=350,sr=r);print(i,s,round(len(w[0])/r,2),'s',round(len(t.split())*r/len(w[0]),1),'w/s pitch',int(np.median(f)),flush=True)
print('DONE',flush=True)
