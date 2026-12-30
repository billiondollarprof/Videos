# make.sh v1 1.025 out.mp4 : renders in 16 parts, 4 at a time, and lays his own sound (slimmed by slim.py, nothing else) under it
d=$1; export d SPEED=$2; O=$d/o_$2; export O; N=$(python3 -c "import sys;sys.argv=['x','$d'];import film;print(film.N)"); export q=$((N/16+1)); mkdir -p $O; rm -f $O/*.mp4
P(){ python3 film.py $d part $(($1*q)) $((($1+1)*q)) $O/$1.mp4 && echo ok $1 || echo FAIL $1; }; export -f P
seq 0 15 | xargs -P4 -I{} bash -c "P {}"
bash join2.sh $d $2 $3
