# time maps: finished time -> his recording -> the old finished time that the scene lists were written in
import json,numpy as np
class Map:
    def __init__(s,d):
        s.P=json.load(open(d+'/new.json'))['P'];s.D=json.load(open(d+'/new.json'))['D'];o=json.load(open(d+'/edl.json'));s.O=[(p['s'],p['t'],p['d']) for p in o['P']]
        s.E=o['D'];e=[p for p in s.P if p['n']=='end']
        if e:s.O.append((e[0]['s'],o['D'],e[-1]['s']+e[-1]['d']-e[0]['s']));s.E+=s.O[-1][2]
    def raw(s,t):
        p=[p for p in s.P if p['t']<=t+1e-6][-1];return p['s']+min(t-p['t'],p['d']),p['n']
    def old(s,t):
        if t>=s.D:return s.E/1.1+t-s.D
        r,n=s.raw(t);b=min(s.O,key=lambda q:max(q[0]-r,r-q[0]-q[2],0));return (b[1]+min(max(r-b[0],0),b[2]))/1.1
    def new(s,o):                       # old finished time -> new finished time
        T=getattr(s,'T',None)
        if T is None:s.g=np.arange(0,s.D+6,.005);s.T=T=np.maximum.accumulate(np.array([s.old(v) for v in s.g]))
        return float(s.g[min(np.searchsorted(T,o),len(T)-1)])
