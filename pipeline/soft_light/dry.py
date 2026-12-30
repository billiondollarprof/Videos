# runs every drawing of a video once every 6 frames on an empty picture, so a crash shows in seconds and not in the middle of a render: dry.py v2 k
import sys,os;d,k=sys.argv[1],int(sys.argv[2]);sys.argv=['f',d];import film,numpy as np
B=set();f=np.zeros((1920,1080,3),np.uint8);m=np.zeros((1920,1080),np.uint8)
for n in range(k*6,film.N,24):
    try:film.wall(f.copy(),film.OLD[n],m)
    except Exception as e:B.add((round(film.OLD[n]),repr(e)[:80]))
print(k,'faults',sorted(B)[:10])
