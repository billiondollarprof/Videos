# the drawings, in story order. Each scene: (first kept part/word, last moment, function(d,t)); t = seconds in the finished video.
# Box: x 0..360, y 0..760 on the empty wall. c(n,'word',k) = when he says that word in kept part n.
import json,math,re
from marker import *
CAP=json.load(open('cap.json'))
nm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def c(n,w,k=0,end=False):
    m=[q for q in CAP if q['n']==n and nm(q['w'])==nm(w)]
    if len(m)<=k:raise KeyError((n,w,[q['w'] for q in CAP if q['n']==n]))
    return m[k]['e' if end else 's']
def at(n,last=False):q=[q for q in CAP if q['n']==n];return q[-1]['e'] if last else q[0]['s']
SC=[]
def scene(a,b,name=None,sfx=None):
    def g(f):SC.append(dict(a=a,b=b,f=f,name=f.__name__));return f
    return g
bob=lambda t,s=1:3*math.sin(t*3*s)

@scene(0,c(0,'guy',1)-.05)
def onefile(d,t):                                  # one endless page of code, he holds it up
    p=1;h=190+290*io(pr(t,c(0,'over'),1.6))
    d.paper(120,40,210,h,p,lines=max(int(h/26),2))
    n=int(100000*io(pr(t,c(0,'over'),1.2)));d.text(f'{n:,}',222,570,64,pr(t,c(0,'over'),.2),col=Y);d.text('lines of code',222,622,34,pr(t,c(0,'lines'),.4))
    d.text('1 FILE',222,8,48,1,col=R)
    d.man(50,h+40 if h<430 else 520,1.15,p,la=20,ra=95,re=20,mood='o' if t>c(0,'code') else 'flat')
@scene(c(0,'discussing')-.15,at(0,True)-.05)
def enterprise(d,t):
    d.building(195,60,155,360,pr(t,c(0,'discussing'),.6),sign=None);d.building(120,190,64,230,pr(t,c(0,'discussing')+.3,.5))
    d.man(52,430,1.1,pr(t,c(0,'discussing'),.4),ra=60+8*math.sin(t*7),re=60,face=1)
    p=pr(t,c(0,'deploying'),.4);x=60+190*io(pr(t,c(0,'AI'),.7));y=200-110*math.sin(math.pi*io(pr(t,c(0,'AI'),.7)))
    if p>0:d.box(x-42,y-30,84,60,p,col=Y,w=7,fill=(12,20,50));d.text('AI',x,y,40,p,col=Y)
    d.line(0,432,360,432,pr(t,c(0,'discussing'),.5))
@scene(c(2,'2026')-.75,c(2,'only')-.05)
def may(d,t):
    p=pr(t,c(2,'2026')-.75,.5);d.box(70,30,230,220,p);d.line(70,90,300,90,p,w=6);d.text('MAY',185,60,42,p,col=Y);d.text('2026',185,168,72,pr(t,c(2,'2026'),.35))
    q=c(2,'software');d.text('software',185,330,46,pr(t,q,.3));d.text('engineer',185,382,46,pr(t,q+.3,.3));d.line(60,372,310,342,pr(t,q+.65,.25),col=R,w=9)
    d.man(185,610,1.15,p,la=55,ra=55,le=50,re=50,mood='sad')
@scene(at(3)-.05,at(3,True))
def church(d,t):
    p=pr(t,at(3),.6);d.path([(90,420),(90,210),(185,120),(280,210),(280,420),(90,420)],p);d.line(185,118,185,50,pr(p,.7,.3),w=8);d.line(163,76,207,76,pr(p,.8,.2),w=8)
    d.box(158,330,54,90,pr(p,.6,.4));d.circ(185,235,24,pr(p,.6,.4))
    for i,(x,w) in enumerate(((30,'following'),(330,'first'),(185,'timer'))):
        q=pr(t,c(3,w),.4);d.bubble(x-42,(440,470,500)[i]+bob(t+i),84,50,q,left=i!=1,col=G);d.text('Hi!',x,(465,495,525)[i]+bob(t+i),28,q,col=G)
    d.text('Gemini',185,8,44,pr(t,c(3,'Google'),.5),col=B)
NAMES=['Ada','Tunde','Grace','Emeka']
def sheet(d,t,p,green,press=None):
    d.box(10,60,340,300,p,r=4);d.text('Excel',180,28,44,p,col=G)
    for i in range(4):
        y=60+75*i;q=pr(p,.2+.12*i,.4)
        if i:d.line(10,y,350,y,q,w=4)
        g=i in green;k=green.get(i,0) if g else 0
        d.box(20,y+10,215,55,q,r=5,col=G if g else R,w=4,fill=((38,140,70) if g else (170,48,48)) if k!=.5 else (255,255,255));d.text(NAMES[i],125,y+37,36,q)
        d.box(252,y+14,84,46,q,r=8,col=Y,w=4,fill=(255,210,63) if press==i else None);d.text('SEND',294,y+37,25,q,col=K if press==i else Y)
@scene(c(4,'person')-.1,c(5,'So',0)-.05)
def excel1(d,t):
    k=c(4,'button');o=c(5,'WhatsApp');sheet(d,t,pr(t,c(4,'person'),.8),{},press=0 if k<t<k+.35 else None)
    x=294+(1-ease(pr(t,c(4,'click')-.3,.6)))*70;y=112+(1-ease(pr(t,c(4,'click')-.3,.6)))*140
    if t>c(4,'click')-.3:d.path([(x,y),(x,y+46),(x+12,y+36),(x+24,y+56),(x+32,y+51),(x+21,y+32),(x+36,y+30),(x,y)],1,w=4,fill=(255,255,255),col=K,wob=False)
    q=pr(t,o-.1,.4);d.box(95,400,170,250,q,r=20);d.text('WhatsApp',180,432,28,q,col=G)
    r=pr(t,c(5,'send'),.4);d.bubble(102,468,156,64,r,left=False,col=G,fill=(28,110,60));d.text('Welcome!',180,500,33,r)
    d.tick(222,560,11,pr(t,c(5,'timer'),.3),col=B,w=5)
@scene(c(5,'So',0)+.02,at(5,True))
def nosave(d,t):
    p=pr(t,c(5,'So'),.5);d.box(95,60,170,300,p,r=24);d.text('Contacts',180,100,30,p,col=B)
    for i in range(3):d.circ(128,155+i*62,15,pr(p,.3+.15*i,.4));d.line(156,155+i*62,235,155+i*62,pr(p,.4+.15*i,.4))
    d.cross(180,210,105,pr(t,c(5,'save'),.5),w=14);d.text('no saving',180,410,42,pr(t,c(5,'number'),.4),col=Y);d.text('of numbers',180,458,42,pr(t,c(5,'number')+.3,.4),col=Y)
@scene(at(6)-.03,at(7,True)+.1)
def excel2(d,t):
    u=c(7,'update');k=c(6,'click');g={}
    if t>=u:g[0]=1
    if t>=u+.35:g[1]=1
    if t>=u+.6:g[2]=1
    if t>=u+.8:g[3]=1
    sheet(d,t,pr(t,at(6)-.3,.4),g,press=0 if k<t<k+.4 else None)
    r=c(7,'row');q=pr(t,r,.35)*(t<u);
    if q:d.box(2,52,346,75,q,col=Y,w=9)
    for i in g:d.tick(215,60+75*i+36,13,pr(t,u+.3*i,.3),w=7,col=W)
    d.text('red to green',180,410,44,pr(t,u+.2,.5),col=G)
@scene(at(8)-.03,at(8,True))
def html(d,t):
    p=pr(t,at(8),.4);d.man(80,640,1.2,p,la=25,ra=150,re=25,mood='sad' if t>c(8,'but') else 'flat')
    a=c(8,'graphic')-.1;q=pr(t,a,.5);d.box(150,60,190,150,q);d.circ(205,120,26,pr(q,.4,.4),col=Y);d.path([(245,170),(285,100),(325,170),(245,170)],pr(q,.5,.5),col=B);d.text('design',245,28,38,q);d.tick(318,60,24,pr(t,c(8,'very'),.3),w=10)
    b=c(8,'simple');q=pr(t,b,.5);d.box(150,290,190,120,q);d.text('<html>',245,350,46,pr(t,b+.3,.4),col=B);d.cross(318,290,24,pr(t,c(8,'interface',1),.4),w=10)
@scene(c(9,'platform')-.5,at(10)-.05)
def friends(d,t):
    p=c(9,'platform')-.5
    for i,(x,s) in enumerate(((60,SHIRT),(180,(60,110,190)),(300,(50,140,90)))):d.man(x,430,1.0,pr(t,p+.2*i,.4),la=60 if i else 20,ra=60 if i<2 else 20,shirt=s)
    d.box(90,60,180,120,pr(t,p+.2,.5),r=6);d.path([(70,200),(290,200),(270,182),(90,182),(70,200)],pr(t,p+.4,.4));d.text('our app',180,120,36,pr(t,p+.5,.4),col=Y)
@scene(at(10)-.03,at(12,True))
def broke(d,t):
    p=pr(t,at(10),.4);d.man(180,470,1.4,p,la=48,ra=48,le=-10,re=-10,mood='sad' if t<c(12,'do') else 'smile')
    q=pr(t,c(10,'cash'),.4);d.text('N',105,110,92,q);d.circ(170,110,27,q,ry=35,w=10);d.text('cash',268,112,62,q,col=Y)
    if q>.6:d.line(68,102,142,102,1,w=6);d.line(68,120,142,120,1,w=6)
    d.text("can't hire a dev",180,190,40,pr(t,c(10,'hire'),.5))
    d.text('DO IT MYSELF',180,540,46,pr(t,c(12,'something'),.6),col=Y)
@scene(c(13,'course')-.25,c(13,'decided')-.1)
def course(d,t):
    d.man(66,640,1.1,pr(t,c(13,'course')-.2,.4),ra=30,mood='o' if t>c(13,'bogus') else 'smile',face=1);a=c(13,'start');z=c(13,'long',0,True)
    n=1+int(12*max(0,min((t-a)/(z-a),1)));
    for i in range(n):
        y=600-i*44;d.box(150+(i*37%17),y,190,38,pr(t,a+(z-a)*(i-1)/12 if i else c(13,'course')-.1,.25),r=4,col=(W,Y,B,G)[i%4],w=5);d.text(f'Lesson {i+1}',245+(i*37%17),y+19,31,pr(t,a+(z-a)*(i-1)/12+.1 if i else c(13,'course'),.25))
    d.text('TOO LONG',245,38,46,pr(t,c(13,'very'),.35),col=R)
@scene(c(13,'since')-.1,c(15,'and')-.05)
def claude(d,t):
    a=c(13,'since');d.man(58,560,1.1,pr(t,a,.4),ra=60,re=40,face=1);q=pr(t,a+.3,.5);d.box(120,370,145,120,q,r=10);d.path([(102,515),(284,515),(265,492),(120,492),(102,515)],q)
    d.text('AI' if t<c(14,'Claude') else 'Claude',192,430,48 if t<c(14,'Claude') else 38,1 if t>a+.6 else 0,col=Y)
    r=pr(t,c(14,'using'),.4);d.bubble(0,200,170,100,r);d.text('teach me',85,250,40,r)
    s=pr(t,c(15,'april'),.4);d.box(175,40,130,130,s);d.line(175,80,305,80,s);d.text('APRIL',240,60,34,s,col=Y)
    for i in range(12):
        if s>.5:d.box(188+(i%4)*28,90+(i//4)*25,16,14,1,r=2,w=3,col=Y if i>=9 and t>c(15,'end') else W)
@scene(c(15,'and')+.05,c(15,'bam')-.1)
def frontend(d,t):
    a=c(15,'and');z=c(15,'front');k=(t-a)/(z-a)
    d.box(20,90,320,250,pr(t,a,.5),r=10);d.line(20,130,340,130,pr(t,a+.3,.3))
    for i in range(3):d.circ(42+i*22,110,6,pr(t,a+.4+.1*i,.2),col=(R,Y,G)[i],w=5)
    d.box(40,150,280,70,pr(k,.3,.15),col=B,fill=(40,90,190) if k>.55 else None);d.text('my app',180,185,38,pr(k,.45,.12))
    for i in range(3):d.box(40+98*i,240,84,80,pr(k,.55+.1*i,.15),col=(Y,G,R)[i])
    d.text('front end',180,45,50,pr(t,z,.35),col=Y);d.man(180,640,1.2,pr(t,a,.4),la=120+10*math.sin(t*4),ra=120-10*math.sin(t*4),mood='smile')
    q=pr(t,c(15,'asking'),.35);d.text('?',60,430,70,q,col=Y,rot=12);d.text('?',300,440,80,pr(t,c(15,'questions'),.35),col=B,rot=-12)
STEP=[('GitHub','GitHub',0),('Cloudflare','Cloudflare',0),('AWS','AWS',0),('Supabase','Supabase',0),('Neon','Neon',0)]
@scene(c(15,'bam')-.05,at(15,True)+.12)
def stairs(d,t):                                   # he climbs one step for each platform
    T=[c(15,'moved'),c(15,'Cloudflare'),c(15,'AWS'),c(15,'Supabase'),c(15,'Neon')];col=(W,Y,B,G,R);px,py=30,650
    for i,n in enumerate(('GitHub','Cloudflare','AWS','Supabase','Neon')):
        x,y=40+i*24,560-i*100;d.box(x,y,200,56,pr(t,T[i]-.12,.35),r=6,col=col[i],w=6);d.text(n,x+100,y+28,34,pr(t,T[i],.3),col=col[i])
        q=(t-T[i]-.1)/.3
        if q>=1:px,py=x+240,y+56
        elif q>0:
            nx,ny=x+240,y+56;e=io(q);py0=py;px,py=px+(nx-px)*e,py+(ny-py)*e-60*math.sin(math.pi*e)
    if t<T[0]+.1:px,py=280,680
    d.man(min(px,352),py,.72,1,la=130 if py<200 else 30,ra=130 if py<200 else 30,mood='smile')
@scene(at(16)-.02,at(16,True)+.03)
def confused(d,t):
    u=c(16,'but');v=c(16,'minutes');d.man(180,560,1.35,pr(t,at(16),.4),la=150 if t<u else 30,ra=150 if t<u else 30,le=40 if t<u else 0,re=40 if t<u else 0,mood='sad' if t<u else 'smile')
    if t<v-.1:
        P=[(180+(8+i*1.25)*math.cos(i*.35+t*1.5)*1.6,190+(8+i*1.25)*math.sin(i*.35+t*1.5)) for i in range(70)];d.path(P,pr(t,c(16,'fact'),1.5),w=6)
        for i,(x,y) in enumerate(((40,110),(325,100),(50,270),(320,280))):d.text('?',x,y+bob(t+i,2),64,pr(t,c(16,'fact')+.4+.3*i,.3),col=(Y,B,R,G)[i])
        d.text("it didn't stop me",180,640,38,pr(t,c(16,'stop')-.2,.5)*(t<u),col=Y)
    else:
        q=pr(t,v,.4);d.circ(180,180,62,q,130,410,col=Y,w=8);d.path([(140,228),(155,270),(205,270),(220,228)],q,col=Y,w=8);d.line(158,290,202,290,q,w=7)
        for g in range(-160,-10,30):r=math.radians(g);d.line(180+85*math.cos(r),180+85*math.sin(r),180+(112+4*math.sin(t*9))*math.cos(r),180+112*math.sin(r),pr(t,v+.2,.3),col=Y)
        for i,w in enumerate(('next','click','go')):
            tt=c(16,w);
            if i!=1:d.text(('what next?','','where to go!')[i],180,630+26*i,48,pr(t,tt-(.2 if i==0 else .95),.35),col=(W,W,Y)[i])
@scene(at(17)-.02,at(17,True)+.15)
def amara(d,t):
    p=pr(t,at(17),.5);d.box(90,90,180,320,p,r=26);d.line(155,108,205,108,p,w=5);d.text('AMARA',180,250,48,pr(t,c(17,'Amara')-.1,.4),col=Y);d.text('my first app',180,470,42,pr(t,c(17,'first'),.5));d.circ(180,382,10,p)
@scene(at(18)-.02+.2,at(18,True))
def folder(d,t):
    a=at(18)+.2;p=pr(t,a,.5);d.path([(30,470),(30,190),(150,190),(175,222),(330,222),(330,470),(30,470)],p,col=Y,w=7)
    f=c(18,'different')
    if t<f-.1:
        for i in range(3):d.line(60,280+i*62,300,280+i*62,pr(t,c(18,'section')+.15*i,.3),w=4)
        d.text('sections?',180,130,50,pr(t,c(18,'section')-.1,.4))
    else:
        for i,n in enumerate(('home','login','menu','pay')):
            e=ease(pr(t,f+.22*i,.5));x=62+(i%2)*130;y=250+(i//2)*105-(1-e)*190
            if t>f+.22*i:d.box(x,y,108,86,1,r=4,w=5);d.text(n,x+54,y+43,40,1,col=(W,G,B,R)[i])
        d.text('many files',180,110,46,pr(t,f,.4));d.text('1 folder',180,520,44,pr(t,c(18,'folder')-.1,.35),col=Y)
@scene(at(19)-.02,at(19,True))
def aisilent(d,t):
    p=pr(t,at(19),.4);d.man(90,560,1.15,p,la=35,ra=60,re=60,mood='flat',face=1);d.box(210,280,140,130,p,r=18,col=B)
    for x in(255,305):d.circ(x,330,8,p,col=B,w=7)
    d.line(258,372,302,372,pr(t,c(19,'not'),.2),col=B,w=7);d.line(280,280,280,250,p,col=B);d.circ(280,242,8,p,col=B);d.path([(235,410),(235,520),(325,520),(325,410)],p,col=B)
    q=pr(t,c(19,'because'),.4);d.bubble(150,90,200,100,q,left=False)
    for i in range(3):d.circ(205+45*i,140+(6*math.sin(t*6+i)),6,pr(q,.6,.4),w=8)
    d.text('it did not say',180,630,48,pr(t,c(19,'tell'),.5),col=Y)
@scene(at(20)-.02,at(21,True)+.12)
def giant(d,t):                                    # one file swells until it cracks
    a=c(20,'packing');z=c(21,'one');k=io((t-a)/(z-a));w=120+190*k;h=160+300*k;sh=(4*math.sin(t*50) if k>.75 else 0)*(t<z+.5);x=180-w/2+sh
    d.paper(x,560-h,w,h,pr(t,at(20),.5),lines=int(5+13*k),col=W if k<.8 else R);d.text('React.js' if t<a else '1 file',180,560-h-36,46,pr(t,c(20,'React') if t<a else a,.3),col=B if t<a else Y)
    q=pr(t,z-.05,.35);d.path([(x+w*.5,560-h),(x+w*.38,560-h*.8),(x+w*.6,560-h*.6),(x+w*.42,560-h*.42),(x+w*.62,560-h*.2),(x+w*.5,560)],q,col=R,w=12)
    d.man(180,740,.95,pr(t,at(20),.4),la=165 if k>.4 else 20,ra=165 if k>.4 else 20,mood='sad' if k>.6 else 'flat')
@scene(at(22)-.02,at(22,True)+.1)
def leak(d,t):                                     # plug one leak, the pipe bursts somewhere else
    p=pr(t,at(22),.5);d.line(0,210,360,210,p,w=8);d.line(0,280,360,280,p,w=8);f=c(22,'fix');b=c(22,'another')
    def spray(x,y0,s=1):
        for i in range(5):
            g=(-60+30*i);r=math.radians(g-90);u=(t*2.2+i*.37)%1;L=26+80*u;d.line(x+L*math.cos(r),y0+s*L*math.sin(r)+60*u*u,x+(L+18)*math.cos(r),y0+s*(L+18)*math.sin(r)+60*u*u,1,col=B,w=6)
    if t<f+.45:spray(90,205)
    else:d.box(60,196,60,98,pr(t,f+.35,.2),col=G,fill=(38,140,70))
    if t>b:d.path([(270,212),(255,230),(280,250),(262,278)],1,col=R,w=8);spray(270,205)
    x=90+0*t;d.man(x if t<b+.4 else 90+120*io(pr(t,b+.4,.4)),560,1.35,p,la=20,ra=165 if t>f-.2 and t<b+.4 else 120,mood='o' if t>b else 'smile',face=1 if t>b else 0)
    d.text('fixed',80,150,38,pr(t,f+.4,.2)*(t<c(22,'looking')),col=G);d.text('broken!',268,130,44,pr(t,b+.3,.3)*(t<c(22,'looking')),col=R)
    d.text('looks good outside',180,640,36,pr(t,c(22,'looking'),.5),col=Y)
@scene(at(23)-.02,at(24,True)+.1)
def hero(d,t):
    p=pr(t,at(23)-.02,.5);ch=c(23,'change');br=c(24,'break');d.box(10,60,235,200,p,r=8);d.text('website',128,28,38,p)
    d.box(28,80,200,82,pr(t,ch-.2,.3),col=Y,w=7,fill=(190,140,20) if t>ch+.3 else None);d.text('hero',128,120,42,pr(t,c(23,'hero'),.25));
    for i in range(3):d.box(28+70*i,185,58,55,pr(p,.4+.1*i,.4),w=4)
    d.path([(128,262),(128,340),(250,340),(250,390)],pr(t,c(24,'marketing') if t<br else 0,.6),w=6,col=R if t>br else W)
    s=5*math.sin(t*45) if br<t<br+.7 else 0;q=pr(t,c(24,'marketing')-.4,.5);d.box(185+s,395,130,235,q,r=20,col=R if t>br else W);d.text('app',250+s,430,38,q)
    if t>br:d.path([(190+s,480),(230+s,500),(215+s,540),(265+s,555),(250+s,600),(312+s,615)],pr(t,br,.3),col=R,w=9)
    d.man(85,640,1.1,p,la=20,ra=40 if t<br else 150,re=0 if t<br else 40,mood='flat' if t<br else 'o',face=1)
@scene(at(25)-.02,at(26)-.03)
def twodash(d,t):
    for y,w,tt,cl in((40,'Business',c(25,'business')-.7,B),(340,'Partners',c(25,'partners')-.9,Y)):
        q=pr(t,tt,.5);d.box(20,y,320,240,q,r=12,col=cl,w=7);d.text(w,180,y+42,46,pr(t,tt+.3,.3),col=cl)
        for i in range(4):d.line(60+70*i,y+215,60+70*i,y+215-(50+(i*53%80)),pr(t,tt+.4+.1*i,.3),col=W,w=22)
@scene(at(26)-.02,at(27,True)+.1)
def race(d,t):
    r0=c(27,'racing');s=c(27,'taking');p=pr(t,at(26),.4)
    if t<at(27)-.02:
        d.box(210,150,130,270,p,col=Y,w=7);d.text('Partners',275,110,36,p,col=Y);d.circ(232,290,8,p,w=6);x=40+70*io(pr(t,c(26,'trying'),.8));d.man(x,420,1.15,p,ra=80,walk=t*8 if t<c(26,'trying')+.8 else None,face=1);d.line(0,422,360,422,p)
    else:
        u=t-at(27);n=pr(t,s-.3,.5)
        for y,cl,w,sp in((70,B,'Business',1),(220,Y,'Partners',.8)):
            e=min(max(u-.2,0)/(s-at(27)),1);x=e*178*sp+6*math.sin(t*20+y);d.box(x,y,150,86,1,r=10,col=cl,w=7);d.text(w,x+75,y+38,30,1,col=cl)
            for q in(35,115):d.circ(x+q,y+92,15,1,w=6);d.line(x+q,y+92,x+q+13*math.cos(t*18),y+92+13*math.sin(t*18),1,w=4)
            d.line(0,y+110,360,y+110,1,w=4)
            for i in range(3):d.line(x-20-10*i,y+20+22*i,x-50-10*i,y+20+22*i,1 if e<1 else 0,w=4)
        for i in range(8):
            if (i//2+i)%2==0:d.box(342+(i%2)*9,60+i*34,10,34,1,r=1,w=3,fill=(255,255,255))
        d.man(90+75*io(n),620,1.1,1,la=20,ra=100 if n>0 else 20,mood='o',walk=t*10 if 0<n<1 else None,lean=12*(0<n<1));q=pr(t,s-.1,.4);d.box(255,450,95,170,q,col=B,w=7);d.text('Business',282,425,36,q,col=B)
@scene(at(28)-.02,at(28,True)+.1)
def scattered(d,t):
    a=c(28,'just');e=ease(pr(t,a,.7));g=pr(t,at(28),.3)
    for i,(x,y,dx,dy) in enumerate(((60,90,-50,-40),(180,90,20,-80),(60,200,-40,60),(180,200,60,20),(60,310,-55,60),(180,310,70,60))):
        r=math.radians((i*47%60-30)*e);cx,cy=x+55+dx*e*1.1,y+50+dy*e;P=[(cx+u*math.cos(r)-v*math.sin(r),cy+u*math.sin(r)+v*math.cos(r)) for u,v in((-52,-46),(52,-46),(52,46),(-52,46),(-52,-46))];d.path(P,g,col=(W,Y,B,R,G,W)[i],w=7)
    d.man(180,720,1.05,g,la=150,ra=150,le=40,re=40,mood='sad')
@scene(c(29,'spent')-.2,at(29,True))
def months(d,t):
    a=c(29,'three')
    for i in range(3):q=pr(t,a+.25*i,.35);d.box(5+120*i,70,108,120,q,col=R,w=6);d.line(5+120*i,102,113+120*i,102,q,col=R,w=5);d.text(('M1','M2','M3')[i],59+120*i,148,40,q)
    d.text('3 months',180,30,50,pr(t,a,.4),col=R);b=c(29,'less');q=pr(t,b,.4);d.box(126,300,108,120,q,col=G,w=6);d.line(126,332,234,332,q,col=G,w=5);d.text('M1',180,378,40,q);d.text('less than 1 month',180,262,36,pr(t,b+.1,.5),col=G)
    d.text('no experience',180,478,48,pr(t,c(29,'Why'),.45),col=Y);d.man(180,735,1.1,pr(t,a,.4),la=45,ra=45,le=60 if t>b else 0,re=60 if t>b else 0,mood='sad')
@scene(c(30,'had')-.1,at(31,True)+.1)
def rebuild(d,t):
    a=c(30,'had');z=c(30,'again');w=c(31,'time');nx=t>w
    for i in range(9):q=pr(t,a+(z-a)*i/8,.2);d.box(120+(i%3)*78,430-(i//3)*62,74,56,q,r=4,w=5,col=W if not nx else B,fill=None if not nx else (30,60,140))
    if nx:d.text('Next.js',235,250,54,pr(t,c(31,'Next.js')-.05,.35),col=Y);d.man(235,690,1.1,1,la=120+12*math.sin(t*6),ra=120,mood='smile')
    else:
        d.man(55,488,1.1,pr(t,a,.3),ra=80+20*math.sin(t*6) if t<z else 150,re=30,face=1,mood='flat')
        q=pr(t,c(30,'what'),.4);d.text('which one?',200,215,54,q,col=Y);0
@scene(at(32)-.02,at(32,True)+.03)
def better(d,t):
    a=at(32);d.path([(20,430),(110,370),(180,385),(250,270),(345,150)],pr(t,a+.2,1.6),col=G,w=11);
    if t>a+1.7:d.path([(295,150),(346,148),(340,200)],1,col=G,w=11)
    d.line(20,440,350,440,pr(t,a,.3));d.line(20,440,20,130,pr(t,a,.3));s=c(32,'security')-.3;d.man(95,690,1.1,pr(t,a,.4),la=20,ra=60 if t>s else 20,re=40 if t>s else 0,face=1)
    q=pr(t,s,.4);d.path([(250,500),(310,522),(306,600),(250,650),(194,600),(190,522),(250,500)],q,col=Y,w=8);d.tick(250,575,24,pr(t,s+.35,.25),w=9)
@scene(c(33,'I',1)-.05,at(33,True)+3)
def referrals(d,t):
    a=c(33,'I',1);d.building(110,60,140,200,pr(t,a,.5),cross=True);r=c(33,'referred')
    for i,x in enumerate((25,225)):d.arrow(180,275,x+55,395,pr(t,r+.15*i,.4),col=Y,w=8);d.building(x,430,110,170,pr(t,c(33,'two')-.1+.25*i,.45),cross=True)
    d.text('paid + referred' if t<r else '2 more hospitals',180,20,40,pr(t,a if t<r else c(33,'two'),.5),col=G if t<r else Y)
    d.man(55,262,.8,pr(t,a,.4),la=140,ra=140,mood='smile')
@scene(c(36,'who')-.1,at(37)-.02)
def looking(d,t):
    a=c(36,'who')-.1;s=70*math.sin((t-a)*1.7);d.building(20,300,110,210,pr(t,a,.5));d.man(230,510,1.15,pr(t,a,.4),ra=100,re=40,la=20,shirt=(60,110,190),face=1 if s>0 else -1,mood='flat')
    d.circ(210+s,170,58,pr(t,a+.2,.4),col=Y,w=9);d.line(210+s+42,212,210+s+88,262,pr(t,a+.4,.3),col=Y,w=14);d.text('who can do this?',180,60,38,pr(t,a+.15,.5))
    d.cross(75,560,24,pr(t,c(36,'not'),.4));d.cross(150,560,24,pr(t,c(36,'not')+.2,.4));d.cross(225,560,24,pr(t,c(36,'not')+.4,.4))
@scene(at(37)-.01,at(38)+.6)
def chatbots(d,t):
    a=at(37);d.bubble(30,90,230,90,pr(t,a,.35),col=B);d.text('Hello!',145,135,44,pr(t,a+.2,.3),col=B);d.bubble(110,250,230,90,pr(t,a+.4,.35),left=False);d.text('How are you?',225,295,32,pr(t,a+.6,.3));d.text('only chatbots',180,440,50,pr(t,c(37,'chatbots')-.3,.4),col=Y)
@scene(c(38,'one')-.1,at(38,True))
def docs(d,t):
    d.paper(110,50,140,180,pr(t,c(38,'one'),.5)*(t<c(38,'Excel')-.1),col=Y);m=t>c(38,'exactly')
    for i,(n,l,cl,fl,w) in enumerate((('Excel','X',G,(28,120,66),'Excel'),('PowerPoint','P',(255,140,90),(190,72,38),'PowerPoint'),('Word','W',B,(38,82,180),'Word'))):
        q=pr(t,c(38,w)-.1,.35);y=40+i*160;d.path([(40,y),(130,y),(160,y+30),(160,y+130),(40,y+130),(40,y)],q,col=cl,w=6,fill=fl);d.text(l,100,y+75,64,pr(q,.7,.3));d.text(n,176,y+65,33,q,col=cl,mid=False);d.tick(190+0*i,y+112,16,pr(t,c(38,'exactly')+.15*i,.25),w=8)
    d.man(180,745,.95,pr(t,c(38,'exactly'),.3),la=140+10*math.sin(t*8),ra=140-10*math.sin(t*8))
@scene(c(39,'way')-.1,at(39,True)+.05)
def lock(d,t):
    a=c(39,'way');q=pr(t,a,.5);d.circ(180,215,52,q,180,360,w=12,col=Y);d.box(105,215,150,120,q,r=12,col=Y,w=8,fill=(150,108,16));d.circ(180,262,12,q,w=8);d.line(180,272,180,302,q,w=8);d.text('company data',180,120,38,pr(t,c(39,'system')-.1,.5))
    b=c(39,'AI');q=pr(t,b,.4);d.box(125,520,110,90,q,r=16,col=B,w=7);d.text('AI',180,565,46,q,col=B);d.arrow(180,350,180,505,pr(t,b,.4),w=7);d.cross(180,425,34,pr(t,c(39,'model'),.35),w=13)
    h=c(39,'chats');q=pr(t,h-.1,.35);d.bubble(262,205,95,66,q,left=False,col=G);d.bubble(5,240,86,60,pr(t,h+.1,.35),col=G);d.text('never used to train',180,665,34,pr(t,c(39,'train',1),.5),col=Y)
@scene(at(40)+.4,at(42)-.05)
def shake(d,t):
    a=at(40)+.4;w=c(41,'work');k=6*math.sin(t*13) if t>w else 0;d.man(100,560,1.3,pr(t,a,.4),ra=62,re=26+k,face=1);d.man(268,560,1.3,pr(t,a+.15,.4),la=62,le=26+k,shirt=(60,110,190),face=-1,mood='o' if t<w else 'smile')
    d.bubble(130,165,225,105,pr(t,w-.2,.35),left=False,col=Y);d.text("let's work",242,218,38,pr(t,w,.35),col=Y)
@scene(at(42)-.02,at(42,True)+.12)
def contract(d,t):
    a=at(42);d.box(45,60,270,400,pr(t,a,.5),r=5);d.text('CONTRACT',180,105,46,pr(t,c(42,'contract'),.4))
    for i in range(3):d.line(80,165+i*36,280-(i%2)*50,165+i*36,pr(t,a+.5+.15*i,.3),w=5)
    e=c(42,'saying')-.55;d.text('AI ENGINEER',180,320,36,pr(t,e-.1,.45),col=Y);d.circ(180,320,142,pr(t,e+.25,.35),-100,275,ry=46,col=R,w=9);d.path([(90,410),(120,390),(135,420),(160,392),(185,415),(260,400)],pr(t,a+1.1,.5),w=5)
    d.man(180,700,1.05,pr(t,a,.4),la=150+8*math.sin(t*8),ra=150-8*math.sin(t*8))
@scene(at(43)-.02,at(44)-.02)
def nudge(d,t):
    p=pr(t,at(43),.4);w=c(43,'step');d.man(130,620,1.35,p,walk=(t-w)*7 if t>w else None,mood='flat' if t<w else 'smile',face=1)
    d.circ(210,190,128,pr(t,at(43)+.2,.6),ry=88);d.circ(165,325,16,pr(t,at(43)+.4,.2));d.circ(145,372,9,pr(t,at(43)+.5,.2));d.text('take a',210,165,46,pr(t,c(43,'take'),.3),col=Y);d.text('step',210,215,56,pr(t,w-.1,.3),col=Y);d.line(0,624,300,624,p)
@scene(at(44)-.01,at(45)-.02)
def later(d,t):
    a=at(44);k=c(44,'keep')
    d.man(180,620,1.3,pr(t,a,.3),la=20,ra=20,mood='smile' if t<k else 'flat');T=[k,c(44,'postponing')-.1,c(44,'postponing')+.35,c(44,'postponing',1)-.15]
    d.text('MOVE!',180,90,80,pr(t,a,.25)*(t<k-.05),col=Y)
    for i,q in enumerate(T):
        x,y=20+(i%2)*165,40+(i//2)*140
        if t>q:d.box(x,y,158,126,pr(t,q,.18),r=3,w=4,col=Y,fill=(214,172,44));d.text(('later','next week','January','one day')[i],x+77,y+62,36,pr(t,q+.08,.2),col=K,rot=(5,-4,3,-6,4,-3)[i])
@scene(at(45)-.01,at(45,True)+9)
def start(d,t):
    a=at(45);w=c(45,'not');p=pr(t,a,.4);g=max(t-w,0);x=60+min(g*95,235);d.line(0,560,335,560,p,w=8);d.line(110,535,110,585,pr(t,a+.2,.3),col=Y,w=10);d.text('START',110,620,38,pr(t,a+.3,.3),col=Y)
    d.man(x,556,1.35,p,walk=t*9 if 0<g<2.45 else None,mood='sad' if g<=0 else 'smile',face=1 if g>0 else 0,la=20 if g<2.45 else 150,ra=20 if g<2.45 else 150)
    d.text('JUST',180,120,110,pr(t,w,.25),col=W);d.text('START',180,235,110,pr(t,w+.2,.3),col=Y)
# split screen: his real apps on top, him below
FILM=[dict(a=c(33,'built')-.1,b=c(33,'I',1)-.06,k='hospital'),dict(a=c(34,'platform')-.05,b=c(36,'who')-.12,k='stella')]
END=at(45,True)
if __name__=='__main__':
    for s in SC:print(f"{s['name']} {s['a']:.2f}-{s['b']:.2f}",end=' | ')
    print(FILM,END)
