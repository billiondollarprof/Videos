q=$(( $(python3 -c "import sys;sys.argv=['x','v1'];import film;print(film.N)")/12+1 ))
P(){ python3 film.py v1 part $(($1*q)) $((($1+1)*q)) v1/o/$1.mp4 && echo ok $1 || echo FAIL $1; }; export -f P; export q
echo 1 2 3 5 6 7 8 9 10 11 | tr ' ' '\n' | xargs -P3 -I{} bash -c "P {}"
until [ -s art/crowd_d.png ] && [ art/crowd_d.png -nt art/crowd.png ] && [ art/factory_d.png -nt art/factory.png ]; do sleep 2; done; (P 0 & P 4 & wait)
