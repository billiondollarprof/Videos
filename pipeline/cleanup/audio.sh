#!/bin/bash
# Step A: the sound. Take out the room noise (the fan) and keep the voice natural; level to -14 LUFS with peaks under -1.5 dB.
# Never: never shift pitch or add effects. RNNoise (a free voice-aware noise remover) + a gentle noise floor, a little low-end cleanup, light compression.
set -e
M=/home/user/videos/models/sh.rnnn
ffmpeg -v error -y -i raw/groove.mp4 -vn -ac 1 -ar 48000 work/a_raw.wav
ffmpeg -v error -y -i work/a_raw.wav -af "highpass=f=70,arnndn=m=$M:mix=0.92,afftdn=nr=10:nf=-48,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3400:t=q:w=1.5:g=1.5,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:makeup=2" work/a_clean.wav
