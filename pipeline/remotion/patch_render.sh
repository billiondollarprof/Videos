#!/usr/bin/env bash
# ============================================================
# PATCH RENDER (his note 2026-12-14: "the render time makes editing difficult")
# What : re-renders ONLY the seconds that changed, and swaps them into the last full render, frame for frame.
#        A note that touches 10 seconds then costs about 2 minutes, not 20.
# Why  : a full Remotion render of a 2 minute video takes about 20 minutes on this 4-core machine.
# Use  : bash patch_render.sh <entry.tsx> <CompositionId> <props.json> <old_silent.mp4> <new_silent.mp4> <start_s> <end_s> [<start_s> <end_s> ...]
#        then mux the sound once onto new_silent.mp4, as always.
# Never: never use it when the footage under everything changed (a new grade, a new cut, the ceiling fix): then
#        every frame changed and only a full render is right. Never mux sound per piece: the sound goes on once,
#        on the whole video, so lip sync cannot drift. The frame count is checked at the end.
# ============================================================
set -euo pipefail
ENTRY=$1; COMP=$2; PROPS=$3; OLD=$4; NEW=$5; shift 5
FPS=30
TMP=$(mktemp -d)
N=$(ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=nb_read_packets -of csv=p=0 "$OLD" | tr -dc 0-9)
echo "old video: $N frames"

# 1. render each changed range (a little wider, 0.5 s each side, so every fade is complete)
RANGES=()
i=0
while [ $# -ge 2 ]; do
  A=$(python3 -c "print(max(0, int(($1 - 0.5) * $FPS)))"); B=$(python3 -c "print(min($N - 1, int(($2 + 0.5) * $FPS)))")
  npx remotion render "$ENTRY" "$COMP" "$TMP/p$i.mp4" --props="$PROPS" --muted --frames=$A-$B --concurrency=4 --codec=h264 --crf=16 >/dev/null
  RANGES+=("$A $B $TMP/p$i.mp4"); echo "rendered frames $A-$B"
  i=$((i+1)); shift 2
done

# 2. one pass: every frame comes from the old video, except inside a range, where it comes from that piece
python3 - "$OLD" "$NEW" "$N" "${RANGES[@]}" <<'EOF'
import sys, subprocess
old, new, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
rs = [r.split() for r in sys.argv[4:]]
rs = sorted([(int(a), int(b), p) for a, b, p in rs])
inputs = ['-i', old] + sum([['-i', p] for _, _, p in rs], [])
parts, cur, k = [], 0, 0
for j, (a, b, p) in enumerate(rs):
    if a > cur: parts.append(f'[0:v]trim=start_frame={cur}:end_frame={a},setpts=PTS-STARTPTS[s{k}]'); k += 1
    parts.append(f'[{j+1}:v]setpts=PTS-STARTPTS[s{k}]'); k += 1
    cur = b + 1
if cur < n: parts.append(f'[0:v]trim=start_frame={cur},setpts=PTS-STARTPTS[s{k}]'); k += 1
fc = ';'.join(parts) + ';' + ''.join(f'[s{i}]' for i in range(k)) + f'concat=n={k}:v=1:a=0,fps=30[v]'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y'] + inputs + ['-filter_complex', fc, '-map', '[v]', '-c:v', 'libx264',
                '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', new], check=True)
EOF

# 3. the frame count must match exactly, or the sound would drift
M=$(ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=nb_read_packets -of csv=p=0 "$NEW" | tr -dc 0-9)
rm -rf "$TMP"
if [ "$M" != "$N" ]; then echo "FRAME COUNT CHANGED: $N -> $M. Do a full render." >&2; exit 1; fi
echo "patched: $NEW ($M frames, same as before)"
