rm -f parts/*; for k in 0 1 2 3 4 5 6 7; do echo $k; done | xargs -P4 -I{} python3 render.py part {} 8
for k in 0 1 2 3 4 5 6 7; do echo "file 'p0$k.mp4'"; done > parts/l.txt
ffmpeg -y -v error -f concat -safe 0 -i parts/l.txt -i master.wav -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest $1
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration -of csv=p=0 $1; ls -la $1
