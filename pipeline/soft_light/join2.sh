# join2.sh v1 1.025 out.mp4 : joins the 16 parts, lays his sound under them, then proves the sound in the finished file is that sound
d=$1; O=$d/o_$2; for i in $(seq 0 15); do echo "file $i.mp4"; done > $O/l.txt
ffmpeg -v error -nostats -y -f concat -safe 0 -i $O/l.txt -i $d/s_$2.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -maxrate 5800k -bufsize 12M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af apad -c:a aac -b:a 320k -shortest -movflags +faststart $3 && echo JOINED $2
python3 - $d/s_$2.wav $3 <<'P'
import sys,subprocess,numpy as np,soundfile as sf
x,sr=sf.read(sys.argv[1]);x=x.reshape(len(x),-1);c=x.shape[1];y=np.frombuffer(subprocess.run(f'ffmpeg -v error -i {sys.argv[2]} -f f32le -ac {c} -ar {sr} -'.split(),capture_output=True).stdout,np.float32).reshape(-1,c)[:len(x)];x=x[:len(y)]
db=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9);print('sound in the finished file against his sound: difference %.1f dB below it; level %.2f and %.2f dB'%(db(x)-db(x-y),db(x),db(y)))
P
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of csv=p=0 $3; ls -la $3 | awk '{print $5/1e6" MB"}'
