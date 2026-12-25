# words -> a moving person (LTX-Video on Hugging Face). vid.py name "words" seconds [seed]
import sys,shutil,time;from gradio_client import Client
n,p,d=sys.argv[1],sys.argv[2],float(sys.argv[3]);s=int(sys.argv[4]) if len(sys.argv)>4 else 11;t=time.time()
c=Client('Lightricks/ltx-video-distilled',token=False,verbose=False)
r=c.predict(prompt=p,negative_prompt='worst quality, blurry, distorted, extra limbs, deformed hands, cropped body, camera shake, text',input_image_filepath=None,input_video_filepath=None,height_ui=576,width_ui=1024,mode='text-to-video',duration_ui=d,ui_frames_to_use=9,seed_ui=s,randomize_seed=False,ui_guidance_scale=1,improve_texture_flag=True,api_name='/text_to_video')
shutil.copy(r[0]['video'],f'gen/{n}.mp4');print(n,'ok',round(time.time()-t),'s')
