# joins the scene files and the song. Redo one scene: python3 go.py part N; bash join.sh
for i in $(seq -w 0 12); do echo "file $PWD/o/$i.mp4"; done > o/l.txt
ffmpeg -v error -y -f concat -safe 0 -i o/l.txt -i song_m.wav -map 0:v -map 1:a -c:v copy -af "volume=-0.6dB" -c:a aac -b:a 256k -shortest -movflags +faststart Ahead_Ahead_v1.mp4
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets,duration -of csv=p=0 Ahead_Ahead_v1.mp4; ls -l Ahead_Ahead_v1.mp4
