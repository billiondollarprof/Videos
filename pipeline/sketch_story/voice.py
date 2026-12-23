# WHAT: speaks every line with Qwen3-TTS (Apache 2.0) on our own machine. RUN: voice.py seed [line numbers]. NEVER: Anthony's voice, or any real person's.
import torch,time,sys,os,soundfile as sf
from qwen_tts import Qwen3TTSModel
from lines import L,W
torch.set_num_threads(4);m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice",device_map="cpu",dtype=torch.float32)
which=[int(x) for x in sys.argv[2:]] or range(len(L));seed=int(sys.argv[1])
for i in which:
    t,e=L[i];torch.manual_seed(seed);w,r=m.generate_custom_voice(text=t,language="English",speaker="Ryan",instruct=W+e);sf.write(f'tts/s{i:02d}_{seed}.wav',w[0],r);print(i,round(len(w[0])/r,2),flush=True)
print('DONE',flush=True)
