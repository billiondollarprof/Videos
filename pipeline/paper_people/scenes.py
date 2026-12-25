# SCENES of the Ahead Ahead group video. Times are in beats of the song (1 beat = .4918 s). Change one scene, redo only that scene.
from kit import *
CUT=[0,15,21,25,35,41,47,55,63,71,76,84,87,103];WIPE={15:INK,21:INK,25:INK,35:OR,47:INK,63:OR,71:INK,87:OR}
def room(f,x=0):
    c=f.back;line(c,[(-700,972),(W+700,956)],9,INK,1,1,f.bo)
def sun(c,x,y,r,f):line(c,ell(x,y,r,n=30),8,INK,1,3,f.bo,fill=OR);rays(c,x,y,r*1.3,r*1.65+14*kick(f.b),0,330,12,OR,10,1,3,f.bo)
def street(f,v=620,su=1):   # houses, palms and a yellow bus going past
    c=f.back;o=f.t*v;Y=880
    for i in range(6):mx=(i*620-o*.12)%3720-600;mountain(c,mx,Y,760,230+60*(i%3),i,f.bo)
    T=3300
    if su:sun(c,1690,180,64,f)
    for x,w,h,s,k in((0,300,330,1,PA),(520,210,450,2,PA),(1050,360,280,3,PA),(1640,240,400,5,PA),(2150,330,340,6,PA),(2720,260,470,7,PA)):
        X=(x-o*.55)%T-500;house(c,X,Y,w,h,s,f.bo,k)
    for x,h in((380,360),(900,300),(1480,390),(2020,320),(2580,370),(3080,330)):palm(c,(x-o*.7)%T-400,Y+4,h,x,f.bo)
    bx=(2600-o*1.25)%4600-700;bus(c,bx,Y+34,1.15,4,f.bo)
    line(c,[(-60,Y+4),(W+60,Y+4)],8,INK,1,1,f.bo);line(c,[(-60,1042),(W+60,1042)],10,INK,1,2,f.bo)
    for i in range(9):x=(i*300-o*1.6)%2700-300;line(c,[(x,962),(x+150,962)],13,OR,1,i,f.bo)
# 0-11: he sits there. The weeks fly past.
def s0(f):
    b=f.b;z0=-.17*math.exp(-3.2*b);f.cam(1+.003*b+z0+.012*kick(b)*(b>=7),0,0,.12*z0);room(f);c=f.back;F=f.front;i=abs((f.n*.7)%60-30)
    line(c,[(40,130),(280,125),(285,430),(45,435)],8,INK,1,4,f.bo,close=True);line(c,[(162,128),(165,432)],6,INK,1,5,f.bo);line(c,[(42,280),(283,277)],6,INK,1,6,f.bo)
    line(c,ell(620,170,82,n=26),9,INK,1,7,f.bo,fill=WH);a=b*1.1;line(c,[(620,170),(620+58*math.sin(a),170-58*math.cos(a))],7,INK,1,8,f.bo);line(c,[(620,170),(620+36*math.sin(a/12+2),170-36*math.cos(a/12+2))],9,DO,1,9,f.bo)
    man(f.ppl,'desk',i,560,1010,.72,True)
    if b>=3:
        z=slam(b,3);on=b<7 or (b<13 and int(b*4)%3);bulb(F,420,205-6*math.sin(b*3),66*min(z,1.25),1 if on else 0,3,f.bo)
    if b<1.6:speed(F,int(14*(1-b/1.6)),b,60,1020,2,f.bo,OR,5200,9)
    if b<7:
        x=1450;text(F,'Have something',x,300,150,mw=780,sc=1+.05*kick(b),anchor='c',bo=f.bo)
        if b>=1:text(F,'you want to',x,455,150,mw=700,sc=slam(b,1),anchor='c',bo=f.bo)
        if b>=2.6:brush(F,1110,590,1830,560,170,OR,(b-2.6)/.6,3)
        if b>=3:text(F,'accomplish?',x,632,186,mw=730,sc=slam(b,3),anchor='c',bo=f.bo)
    else:
        x,y=1140,150;w,h=640,650
        for k,(at,s) in enumerate(((7,'WEEK'),(9,'MONTH'),(11,'YEAR'))):
            nx=(9,11,99)[k];g=cl((b-nx)/.8)
            if b<at-.02 or g>=1:continue
            for q in(f.front,):
                q.save();q.translate(x+w/2,y);q.translate(900*g**1.5,-500*g+300*g*g);q.rotate(math.radians(-3+70*g));q.translate(-w/2,0);s0_=1+.10*math.exp(-6*(b-at));q.scale(s0_,s0_)
                line(q,[(0,0),(w,0),(w,h),(0,h)],9,INK,1,k,f.bo,close=True,fill=WH);line(q,[(0,0),(w,0),(w,150),(0,150)],9,INK,1,k+5,f.bo,close=True,fill=(OR,DO,INK)[k])
                for z in(110,320,530):line(q,[(z,-34),(z,34)],16,INK,1,z,f.bo)
                text(q,'this',w/2,112,112,WH if k else INK,anchor='c',rot=0,bo=f.bo);text(q,s+('?' if k==2 else ''),w/2,440,{0:226,1:196,2:216}[k],DO if k<2 else INK,anchor='c',rot=-4,font='Permanent Marker' if 0 else 'Caveat Brush',bo=f.bo)
                r=np.random.default_rng(k)
                for m in range(7):line(q,[(60+m*78,545),(60+m*78+44,545),(60+m*78+44,592),(60+m*78,592)],4,INK,1,m,f.bo,close=True,fill=OR if m<=k*2+1 else None)
                q.restore()
# 11-15: it is all in his head
def s1(f):
    b=f.b-15;f.cam(1+.006*b+.012*kick(b));i=abs((f.n*.7)%60-30);c=f.back
    man(f.ppl,'desk',i,500,1600,1.15,True)
    r=np.random.default_rng(2);p=[(440+270*math.cos(a*1.0)*(.35+.65*abs(math.sin(a*.37+1))),215+160*math.sin(a*1.31)*(.45+.55*abs(math.cos(a*.23)))) for a in np.linspace(0,34,230)]
    line(c,p,7,INK,.25+b*.4,2,f.bo,passes=1)
    if b>.3:bulb(f.front,440,212,104*min(1,slam(b,.3)),1,3,f.bo)
    F=f.front;text(F,"Don't just",1535,360,170,mw=560,sc=max(1,slam(b,0)) if b>=0 else 1,anchor='c',bo=f.bo);
    if b>=1:text(F,'keep it in',1535,530,170,mw=560,sc=slam(b,1),anchor='c',bo=f.bo)
    if b>=1.8:brush(F,1265,700,1780,676,170,OR,(b-1.8)/.4,5)
    if b>=2:text(F,'your head.',1535,740,186,mw=560,sc=slam(b,2),anchor='c',bo=f.bo)
# 15-19: DECLARE IT
def s2(f):
    b=f.b-21;f.paper='o';k=kick(b,5);f.cam(1.0+.035*k+.01*b);c=f.back
    man(f.ppl,'mega',f.n-300,560,1180,1.16+.0*k,True,rot=-2+2*k,sx=1+.02*k,sy=1-.02*k)
    for j in range(5):
        r=(b*560+j*230)%1150+60;a=cl(1-(r-60)/1150);line(c,ell(880,330,r,None,-38,38,22),6+22*a,WH if j%2 else INK,1,j,f.bo)
    F=f.front;line(F,[(960,560),(1850,520),(1866,1010),(940,1030)],0,seed=1,fill=None)
    if b>=.0:text(F,'DECLARE',1365,500,300,WH,mw=920,sc=max(1,slam(b,0)),anchor='c',rot=-5,bo=f.bo,edge=INK)
    if b>=1:text(F,'IT!',1400,860,390,WH,sc=slam(b,1),anchor='c',rot=-5,bo=f.bo,edge=INK)
# 19-23: he gets up
def s3(f):
    b=f.b-35;f.cam(1.0+.02*kick(b)+.02*b);room(f);i=30+min(b/1.7,1)*16;c=f.back;man(f.ppl,'desk',i,560,1015,.78,True,sy=1+.035*kick(b,6),sx=1-.015*kick(b,6))
    e=out((b-1.2)/.5)
    if e>0:rays(c,690,300,330,330+230*e,-150,-28,8,OR,20,1,4,f.bo)
    F=f.front;text(F,'Start',1460,430,300,mw=600,sc=max(1,slam(b,0)),anchor='c',rot=-5,bo=f.bo)
    if b>=1.6:brush(F,1130,655,1740,618,215,OR,(b-1.6)/.4,6)
    if b>=2:text(F,'working',1450,700,240,mw=590,sc=slam(b,2),anchor='c',rot=-5,bo=f.bo)
# 23-27: she arranges things
def s4(f):
    b=f.b-41;f.cam(1+.02*kick(b)+.012*b);room(f);man(f.ppl,'boxes',4+29*out(b/3.8),660,985,.84);F=f.front
    text(F,'Start',1530,330,200,mw=500,sc=1,anchor='c',rot=-5,bo=f.bo);text(F,'working',1530,520,200,mw=560,sc=1,anchor='c',rot=-5,bo=f.bo)
    brush(F,1290,700,1820,668,200,OR,(b+.2)/.4,7);text(F,'on it.',1550,735,240,sc=max(1,slam(b,0)),anchor='c',rot=-5,bo=f.bo)
    if b>2:rays(c:=f.back,330,330,300,390+30*kick(b),-150,-30,6,OR,16,1,5,f.bo)
# 25-35: why declare it? Because the plan itself stays locked. Big words that come at you
def s5(f):
    b=f.b-25;f.paper='k';k=kick(b,6);f.cam(1+.006*b+.022*k*(b>=2));F=f.front
    rays(f.back,960,470,700,1500,0,345,24,(.27,.25,.24),20,1,5,f.bo)
    z=max(1,slam(b,0));text(F,"You don't have to share",960,190,240,WH,mw=1560,sc=z,anchor='c',rot=-2,bo=f.bo)
    if b>=1.6:brush(F,90,445,1830,385,270,OR,(b-1.6)/.4,9)
    if b>=2:q=(b-2);text(F,'THE DETAILS!',960,490,330,INK,mw=1440,sc=(.25+.75*out(q/.5))*(1+.10*math.exp(-3*max(q-.5,0))*math.sin(9*max(q-.5,0)))+.004*q,anchor='c',rot=-2,bo=f.bo)
    if b>=3:                                   # the box comes up, he stands behind it, the lock snaps shut
        u=out((b-3)/.7);y=1500-440*u;m=out((b-3.6)/.7);man(f.ppl,'win',f.n%80,960,y+520-300*m-14*abs(math.sin(b*math.pi)),.62)
        q=f.ppl;q.save();q.translate(960-430,y);line(q,[(0,30),(0,-250),(860,-250),(860,30)],12,PA,1,3,f.bo,close=True,fill=(.80,.60,.36));line(q,[(-22,-262),(882,-262),(882,-212),(-22,-212)],8,PA,1,4,f.bo,close=True,fill=(.66,.47,.25));pass
        l=0 if b>=6 else 46*(1-cl((b-5.7)/.3));w=1+.18*math.exp(-6*max(b-6,0))*(b>=6);q.save();q.translate(215,-110);q.scale(w,w);line(q,ell(0,-52-l,52,62,180,360,14),17,INK,1,6,f.bo);line(q,[(-82,-55),(82,-55),(82,82),(-82,82)],9,INK,1,7,f.bo,close=True,fill=OR);line(q,ell(0,2,15,n=10),6,INK,1,8,f.bo,fill=INK);line(q,[(0,6),(0,46)],12,INK,1,9,f.bo);q.restore()
        text(q,'my plan',580,-55,150,INK,anchor='c',rot=-2,bo=f.bo);q.restore()
        if b>=6:rays(F,745,y-110,150,195+20*k,150,215,4,WH,10,cl((b-6)*4),4,f.bo)
# 31-39: the singer drops in. JUST MOVE
def s6(f):
    b=f.b-47;k=kick(b,6);z=1.03+.035*k;f.cam(z,0,-14*k);street(f,900,b<4);F=f.front;B=f.back
    a=out(b/1.2);
    if b<4:
        text(B,'JUST',470,420,420,DO,mw=720,sc=max(1,slam(b,0)),anchor='c',rot=-6,bo=f.bo,edge=PA)
        if b>=1:text(B,'MOVE!!!',1180,720,430,DO,mw=1200,sc=slam(b,1),anchor='c',rot=-6,bo=f.bo,edge=PA)
        man(f.ppl,'run',cyc('run',f.n*1.35),-420+690*b,1040,.86,rot=5)
    else:
        f.paper='o';q=b-4;text(B,'JUST',440,385,320,WH,mw=660,sc=1+.08*k,anchor='c',rot=-6,bo=f.bo,edge=INK);text(B,'MOVE!!!',1285,345,320,WH,mw=920,sc=1+.08*k,anchor='c',rot=-6,bo=f.bo,edge=INK)
        man(f.ppl,'run',cyc('run',f.n*1.35),1190+90*q,1046,.70,rot=5);man(f.ppl,'wrun',cyc('wrun',f.n*1.4),-300+960*out(q/1.1)+40*q,1052,.71,rot=5)
    speed(F,16,f.b,120,1000,4,f.n//2,INK,4200,7)
# 39-47: start with what you have. A hill, and his foot is really on it in every frame
SL=-.44                                        # how steep the hill is
def hill(x):return 1010+SL*(x-640)
@functools.lru_cache(None)
def foot(i,k):                                 # how far down to put him so the lowest shoe touches the hill
    a=clip('climb')[0][i][::-1,::-1,3]>200;h,w=a.shape;xs=np.where(a[:h//3].any(0))[0];bot=a[:,xs].argmax(0)-14*0;return min(hill(640+(x-w/2)*k)+(q)*k for x,q in zip(xs,bot))
def s7(f):
    b=f.b-55;f.cam(1+.012*kick(b));c=f.back;o=f.t*430;F=f.front
    sun(c,1640,210,64,f)if b<4 else None;X=2560-b*195;y=hill(X);line(c,[(X,y),(X,y-360)],12,INK,1,1,f.bo);w=12*math.sin(f.t*9);line(c,curve([(X,y-360),(X+80,y-380+w),(X+190,y-348-w),(X+190,y-235-w),(X+80,y-262+w),(X,y-244)],8),8,INK,1,2,f.bo,fill=DO)
    if b>3:rays(c,X+80,y-305,190,235+30*kick(b),-170,-10,7,OR,12,1,2,f.bo)
    line(c,[(-200,hill(-200)),(2200,hill(2200)),(2200,1400),(-200,1400)],11,INK,1,5,f.bo,fill=OR,close=True)
    for j in range(14):                        # stones and grass go past
        x=(j*197-o)%2600-300;d=(j*73)%5*62+50
        if j%2:line(c,ell(x,hill(x)+d+30,20+j%3*8,13,n=10),6,INK,1,j,f.bo,fill=DO)
        else:line(c,[(x,hill(x)+d),(x+52,hill(x+52)+d)],8,INK,1,j,f.bo)
        if j%3==0:
            for z in(-12,0,12):line(c,[(x+z,hill(x+z)),(x+z*1.9,hill(x+z)-36)],6,INK,1,j+z,f.bo)
    i=cyc('climb',f.n*1.3);man(f.ppl,'climb',i,640,foot(i,.56)+5,.56,True);speed(c,5,f.b,430,900,3,f.n//2,INK,2600,5)
    if b<4:
        text(F,'You may not have',500,150,140,mw=840,sc=max(1,slam(b,0)),anchor='c',bo=f.bo)
        if b>=1:text(F,'all the resources...',500,290,140,mw=840,sc=slam(b,1),anchor='c',bo=f.bo)
    else:
        text(F,'Start with',480,145,150,mw=700,sc=slam(b,4),anchor='c',bo=f.bo)
        if b>=4.6:brush(F,90,275,930,242,165,WH,(b-4.6)/.4,8)
        if b>=5:text(F,'what you have.',510,305,170,DO,mw=800,sc=slam(b,5),anchor='c',bo=f.bo)
# 47-55: people join him
def s8(f):
    b=f.b-63;k=kick(b,6);f.cam(1.02+.02*k);street(f,760,0);F=f.front;p=f.ppl;I=f.n*1.3
    if b>=4.5:man(p,'run',cyc('run',I+31),-300+760*out((b-4.5)/1.1),1000,.70,rot=4,solid=INK)
    if b>=5.3:man(p,'wrun',cyc('wrun',I+17),W+300-640*out((b-5.3)/1.1),1000,.72,rot=4,solid=INK)
    if b>=6:man(p,'run',cyc('run',I+52),-300+520*out((b-6)/1.0),1012,.72,rot=4,solid=DO)
    man(p,'run',cyc('run',I),1130,1046,.78,rot=4)
    if b>=3:man(p,'wrun',cyc('wrun',I),-300+1050*out((b-3)/1.1),1052,.80,rot=4)
    if b<3:text(F,'You never know who might...',960,190,170,mw=1600,sc=max(1,slam(b,0)),anchor='c',rot=-2,bo=f.bo,edge=PA)
    else:
        for at,s,x,cc in((3,'help,',250,DO),(4.5,'collaborate',830,INK),(6,'or join you.',1530,DO)):
            if b>=at:text(F,s,x,205,190,cc,mw=640,sc=1+.25*(slam(b,at)-1),anchor='c',rot=-3,bo=f.bo,edge=PA)
    speed(F,8,f.b,420,1000,6,f.n//2,INK,3600,6)
# 55-59: the name
def s9(f):
    b=f.b-71;k=kick(b,5);f.paper='o';f.cam(1+.03*k+.012*b);F=f.front
    rays(f.back,960,540,560,1300,0,345,24,WH,16,cl(b*2),5,f.bo);text(F,"That's what",960,250,170,INK,sc=max(1,slam(b,0)),anchor='c',rot=-3,bo=f.bo)
    brush(F,120,585,1800,525,390,INK,(b+.1)/.6,9);
    if b>=1:text(F,'AHEAD',545,640,330,WH,mw=700,sc=slam(b,1),anchor='c',rot=-2,bo=f.bo)
    if b>=2:text(F,'AHEAD',1375,612,330,OR,mw=700,sc=slam(b,2),anchor='c',rot=-2,bo=f.bo)
    if b>=3:text(F,'is about.',960,920,190,INK,sc=slam(b,3),anchor='c',rot=-3,bo=f.bo)
# 59-64: what we do, one picture a beat
def s10(f):
    b=f.b-76;f.cam(1+.012*kick(b));F=f.front
    for j in range(4):x=24+j*470;line(f.back,[(x,40),(x+452,34),(x+456,1040),(x+4,1046)],7,INK,1,j,f.bo,close=True,fill=WH)
    for j,(n,s1,s2,bg,i,k,fl) in enumerate((('mega','Share','our goals',OR,f.n,.60,True),('boxes','Take','action',PA,8+b*5,.36,False),('win','Support','one another',PA,f.n%80,.60,False),('run','Keep moving','forward',OR,cyc('run',f.n*1.3),.60,False))):
        if b<2*j and j:continue
        x=24+j*470;z=max(.05,slam(b,2*j)) if j else 1;c=f.back;c.save();c.translate(x+230,540);c.scale(min(z,1.06),min(z,1.06));c.translate(-x-230,-540);line(c,[(x,40),(x+452,34),(x+456,1040),(x+4,1046)],11,INK,1,j,f.bo,close=True,fill=bg);c.restore()
        p=f.ppl;p.save();p.rectangle(x+8,44,438,990);p.clip();dy=-46*abs(math.sin(b*math.pi)) if n=='win' else 0;q=1-dy/900
        if n=='win':man(p,'win',(f.n+30)%80,x+128,1010-46*abs(math.cos(b*math.pi)),.50,True,solid=DO);man(p,n,i,x+300,1020+dy,k)
        else:man(p,n,i,x+226+(-6 if n=='boxes' else 0),1015,k,fl,rot=4 if n=='run' else 0)
        p.restore();text(F,s1,x+228,170,104 if len(s1)>8 else 140,INK,mw=390,sc=z,anchor='c',rot=-3,bo=f.bo);text(F,s2,x+228,296,104 if len(s2)<10 else 96,INK if bg==OR else DO,mw=390,sc=z,anchor='c',rot=-3,bo=f.bo)
# 84-87: STOP PROCRASTINATING (the voice says it too)
def confetti(c,b,n,seed,bo):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=r.uniform(-60,W+60)+40*math.sin(b*2+i);y=(r.uniform(-1300,-40)+b*P*r.uniform(520,900));a=b*r.uniform(2,6)+i
        if -40<y<H+40:line(c,[(x-15*math.cos(a),y-15*math.sin(a)),(x+15*math.cos(a),y+15*math.sin(a))],r.uniform(12,20),(OR,DO,INK)[i%3],1,i,bo,passes=1)
def s11(f):
    b=f.b-84;k=kick(b,5);j=abs(math.sin(b*math.pi));f.cam(1.02+.03*k);c=f.back;rays(c,480,430,330,520+80*k,-200,20,15,OR,22,1,2,f.bo);mountain(c,480,1130,1700,330,7,f.bo)
    x,y=800,888;line(c,[(x,y),(x+6,y-520)],13,INK,1,1,f.bo);w=16*math.sin(f.t*10);line(c,curve([(x+6,y-520),(x+90,y-548+w),(x+210,y-505-w),(x+212,y-370-w),(x+100,y-405+w),(x+6,y-385)],8),8,INK,1,2,f.bo,fill=OR);confetti(c,b+1.2,90,4,f.bo)
    man(f.ppl,'win',f.n%80,480,822-95*j,.58,sx=1-.03*j,sy=1+.04*j);F=f.front
    text(F,'STOP',1430,410,330,DO,sc=max(1,slam(b,0)),anchor='c',rot=-4,bo=f.bo,edge=PA)
    if b>=.7:brush(F,1070,640,1830,600,210,OR,(b-.7)/.35,4)
    if b>=1:text(F,'procrastinating!',1445,670,205,mw=770,sc=slam(b,1),anchor='c',rot=-4,bo=f.bo)
# 87-end: the logo. The words come when the voice says them
@functools.lru_cache(None)
def logo():
    im=cv2.imread('../raw/logo.png').astype(np.float32);L=im.max(2);sat=im.max(2)-im.min(2);a=np.maximum(np.clip((222-L)/110,0,1),np.clip((sat-45)/95,0,1));pp=np.float32([232,240,247]);col=np.where(a[...,None]>.03,(im-pp*(1-a[...,None]))/np.maximum(a[...,None],.03),0).clip(0,255);h=np.dstack([col*a[...,None],a*255]).astype(np.uint8);return np.ascontiguousarray(cv2.resize(h,(1000,1000),interpolation=cv2.INTER_AREA))
def s12(f):
    b=f.b-87;k=kick(b,5) if b<11.9 else 0;f.cam(1+.014*k);confetti(f.back,b+4.2,90,4,f.bo) if b<4 else None;c=f.front;im=logo();s=cairo.ImageSurface.create_for_data(im,cairo.FORMAT_ARGB32,1000,1000)
    z=max(slam(b,0),.0) if b>0 else 1;z+=sum(.07*math.exp(-3*(b-q))*(b>=q) for q in(1.7,2.3));c.save();c.translate(560,540);c.scale(z,z);g=1
    if g<1:c.move_to(0,0);c.arc(0,0,760,-math.pi/2,-math.pi/2+2*math.pi*g);c.close_path();c.clip()
    c.set_source_surface(s,-500,-500);c.paint();c.restore();x=1490
    if b>=.4:text(c,'JOIN US!',x,290,250,DO,mw=640,sc=slam(b,.4)*(1+.03*k),anchor='c',rot=-3,bo=f.bo)
    if b>=3.65:text(c,"Let's hold each",x,450,118,mw=640,sc=slam(b,3.65),anchor='c',rot=-3,bo=f.bo)
    if b>=5.0:text(c,'other accountable.',x,575,118,mw=690,sc=slam(b,5.0),anchor='c',rot=-3,bo=f.bo)
    if b>=7.1:brush(c,1170,765,1800,731,280,OR,(b-7.1)/.4,5)
    if b>=7.4:text(c,'Check my profile',x,730,116,mw=600,sc=slam(b,7.4),anchor='c',rot=-3,bo=f.bo);text(c,'for the group link',x,853,124,mw=610,sc=slam(b,8.0)*(1+.03*k),anchor='c',rot=-3,bo=f.bo)
    if b>=10.7:text(c,'or around this video',x,985,104,DO,mw=600,sc=slam(b,10.7),anchor='c',rot=-3,bo=f.bo)
S=[s0,s1,s2,s5,s3,s4,s6,s7,s8,s9,s10,s11,s12]
def frame(n):
    b=n/FPS/P+1e-6;j=max(i for i in range(13) if CUT[i]<=b);f=Frame(n);S[j](f)
    for at,col in WIPE.items():wipe(f,at,col)
    return f.done()
def edges(j):return [math.ceil(CUT[j]*P*FPS-1e-4),math.ceil(CUT[j+1]*P*FPS-1e-4)]
