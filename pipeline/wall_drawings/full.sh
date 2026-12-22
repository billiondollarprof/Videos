N=$(python3 -c "import render;print(render.N)" ); q=$((N/8+1)); rm -f part_*.mp4
seq 0 7 | xargs -P4 -I{} bash -c "python3 render.py part \$(({}*$q)) \$((({}+1)*$q)) part_{}.mp4 || echo FAIL {}"
for i in 0 1 2 3 4 5 6 7; do echo "file part_$i.mp4"; done > parts.txt
ffmpeg -v error -y -f concat -safe 0 -i parts.txt -i master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart just_start_v1b.mp4
echo frames wanted $N; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 just_start_v1b.mp4; ls -la just_start_v1b.mp4
