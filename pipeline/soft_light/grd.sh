export OMP_NUM_THREADS=1; d=$1; n=8
W(){ for k in $(seq 0 7); do mkdir $d/lock/$k 2>/dev/null || continue; $1 python3 rawbase.py $d $k 2>&1 | grep -E "done|rror" || echo FAIL $k; done; }
W "taskset -c 3" & while pgrep -f "paint.py" >/dev/null; do sleep 2; done
for p in $(pgrep -f "rawbase.py"); do taskset -acp 0-3 $p >/dev/null 2>&1; done
W "" & W "" & W "" & wait; echo ALLDONE
