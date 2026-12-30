# PAINTER: makes the full screen pictures on this machine (FLUX.2 klein 4B, Apache 2.0). paint.py enc | paint.py go [names]
import sys,time,torch,gc,os;from arts import A
torch.set_grad_enabled(False);M=__import__('os').environ.get('MODELS','models')+'/klein';W,H=int(os.environ.get('PW',720)),int(os.environ.get('PH',1280))
T="Stylised 3D animated film illustration, vertical. %s Soft clay-like materials, warm amber light, deep teal shadows, cinematic depth of field, rich detail. Main subject in the middle of the frame, plain simple floor in the bottom quarter. No text, no letters, no logos."
from diffusers import Flux2KleinPipeline as P
if sys.argv[1]=='enc':
    p=P.from_pretrained(M,transformer=None,vae=None,torch_dtype=torch.bfloat16);E=torch.load('emb.pt') if os.path.exists('emb.pt') else {};t=time.time()
    for n,(s,q) in A.items():
        if n in E and E[n][0]==q or os.path.exists(f"art/{n}.png"):continue
        E[n]=(q,p.encode_prompt(prompt=(T.replace(" Main subject in the middle of the frame, plain simple floor in the bottom quarter.","") if n in("factory","crowd","heart","bird") else T)%q,device='cpu',num_images_per_prompt=1,max_sequence_length=512)[0].clone())
        torch.save(E,'emb.pt');print('enc',n,round(time.time()-t),flush=True)
else:
    p=P.from_pretrained(M,text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16);p.set_progress_bar_config(disable=True)
    for n in sys.argv[2:] or list(A):
        if os.path.exists(f'art/{n}.png'):continue
        E=torch.load('emb.pt');t=time.time();im=p(prompt_embeds=E[n][1],width=W,height=H,num_inference_steps=4,guidance_scale=1.0,generator=torch.Generator().manual_seed(A[n][0])).images[0];im.save(f'art/{n}.png');print(n,round(time.time()-t),'s',flush=True);gc.collect()
