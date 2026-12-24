# the original sound, only turned down as a whole. His phone recorded it over the top (peaks past 0), so a guard catches just those peaks. No cleaning, no compressor, no tone change, no effects.
set -e
# measured on one channel; two equal channels play 3 dB louder, so -17 here is -14 finished
L=$(ffmpeg -hide_banner -i voice_cut.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(-17.0-($L))")
ffmpeg -v error -y -i voice_cut.wav -af "volume=${G}dB,pan=stereo|c0=c0|c1=c0,aresample=192000,alimiter=limit=0.8:attack=1:release=30:level=disabled,aresample=48000,apad=pad_dur=0.6" -ac 2 -c:a pcm_f32le master.wav
echo "was $L, volume change $G dB"; ffmpeg -hide_banner -i master.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
