# the 20 drawings, one for each line of the script. c(i,'word') = the moment that word is said in line i. t = seconds in the video.
import json,re
from sketch import *
TM=json.load(open('tim.json'));SEG=TM['seg'];CAP=TM['words'];END=TM['end']
nm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def c(i,w,k=0,e=False):
    m=[q for q in CAP if q['i']==i and nm(q['w'])==nm(w)]
    if len(m)<=k:raise KeyError((i,w,[q['w'] for q in CAP if q['i']==i]))
    return m[k]['e' if e else 's']
A=lambda i:SEG[i][0]
YOU=dict(shirt=YEL,skin=hx('#A06A48'),hair=hx('#2B1A12'))      # the one who is just starting: yellow shirt
SC=[]
def scene(a,bg,tr='ink',at=(540,800)):
    def g(f):SC.append(dict(a=a,bg=hx(bg),f=f,tr=tr,at=at,n=f.__name__));return f
    return g
def ground(d,y,p=1,**k):d.line(-300,y,1400,y,p,w=9,**k)

@scene(0,'#FFC928')
def roll(d,t):                                     # the page that never ends: it unrolls and the count climbs
    q=io(pr(t,c(0,'wrote')+.6,c(0,'100000')+1.1-c(0,'wrote')-.6));n=int(100000*q)
    d.push();d.cam(1.06-.06*ease(t/.9),540,800)
    L=420+760*q;yy=1290-L if L<900 else 390
    d.page(560,1290-min(L,960),400,min(L,960)+40,1,lines=int(8+18*q),seed=2)
    for i in range(int(6*q)):d.page(520-26*i,1330+6*i-20,470,34,1,lines=0,fill=CRM)
    d.box(530,1290-min(L,960)-34,460,60,1,r=28,fill=ORG);jump=-60*abs(math.sin(t*5))*(q>.05)*(q<1)
    d.man(285,1370+jump,2.75,1,lh=(-50,-80+20*math.sin(t*6)),rh=(58,-150-8*math.sin(t*8)),mood='o' if .05<q<1 else 'grin',look=(.8,-.4),sq=.04*math.sin(t*10)*(q>.05))
    d.pop()
    if q>0:d.text(f'{n:,}',400,300,150+14*math.sin(t*9)*(q<1),1,col=RED,out=WHITE,rot=-4);d.text('lines of code',400,420,74,pr(t,c(0,'lines'),.35),out=WHITE,rot=-4)
    else:
        o=1-pr(t,c(0,'wrote')+.5,.14)
        if o>0:d.text('FROM 1 FILE',540,310,126,1,out=WHITE,rot=-3,al=o);d.text('TO AI ENGINEER',540,445,108,1,col=RED,out=WHITE,rot=-3,al=o);d.text('Anthony',285,640,86,pr(t,.2,.3),col=BLU,out=WHITE,rot=-4,al=o);d.arrow(285,700,285,775,pr(t,.4,.25),al=o)
    s=pr(t,c(0,'one')-.05,.18)
    if s>0:d.push(760,760,2.2-1.2*back(s),-.2);d.box(-190,-80,380,160,1,fill=RED);d.text('1 FILE',0,0,108,col=WHITE);d.pop()
@scene(c(0,'to',1)-.12 if len([q for q in CAP if q['i']==0 and nm(q['w'])=='to'])>1 else c(0,'discussing')-.25,'#4FC3E8','wipe')
def boardroom(d,t):                                # big city, he plugs AI in and the windows light up
    a=c(0,'discussing');on=io(pr(t,c(0,'ai')+.1,.9));d.cam(1+.05*pr(t,a,3.2),560,900)
    d.cloud(190,330+4*math.sin(t),1,pr(t,a-.2,.4));d.cloud(900,250,.8,pr(t,a,.4))
    d.building(410,470,270,830,pr(t,a-.25,.6),fill=PUR,lit=on,rows=7);d.building(700,620,300,680,pr(t,a-.1,.6),fill=ORG,lit=on,rows=6);ground(d,1300,pr(t,a-.3,.4))
    k=io(pr(t,c(0,'enterprise'),.5));z=1+.12*math.sin(t*7)*on;d.push(545,600+0*k,z*k if k else .001)
    d.box(-120,-85,240,170,pr(t,c(0,'enterprise'),.4),fill=YEL,r=26);[d.line(sg*120,y,sg*165,y,k,w=9) for sg in(-1,1) for y in(-45,0,45)];d.text('AI',0,0,120,k);d.pop()
    d.curve([(330,1105),(400,1180),(470,1000),(545,700)],pr(t,c(0,'ai')-.2,.45),w=10,col=YEL);d.burst(545,600,170,300,pr(t,c(0,'ai')+.15,.6),col=WHITE)
    d.man(215,1370,2.6,1,rh=(48,-108),lh=(-44,-70),mood='grin',look=(.9,-.5),tie=True);d.text('ENTERPRISE',540,1215,72,0)
@scene(A(1)-.12,'#FF8FA3','page')
def badge(d,t):                                    # the name badge will not stick
    a=A(1);p=pr(t,a-.1,.5);d.box(250,250,580,430,p,fill=WHITE);d.box(250,250,580,120,p,fill=RED);[d.line(x,215,x,290,p,w=14) for x in(370,710)]
    d.text('MAY',540,312,96,pr(t,c(1,'May')-.1,.25),col=WHITE);d.text('2026',540,530,200,pr(t,c(1,'2026')-.1,.4))
    f=pr(t,c(1,'engineer')+.25,.75);g=f*f;x,y=640+60*g,1060+260*g;ground(d,1390,p)
    q=pr(t,c(1,'confidently')-.1,.4)
    if q>0:d.push(x+90,y,1,.06+.7*g);d.box(-215,-95,430,190,q,fill=CRM);d.box(-215,-95,430,56,q,fill=BLU,hatch=False);d.text('software',0,-2,60,pr(t,c(1,'software')-.05,.25));d.text('engineer',0,56,60,pr(t,c(1,'engineer')-.05,.25));d.pop()
    d.man(420,1390,2.75,p,rh=(52,-104) if f<=0 else (52,-150),lh=(-44,-70) if f<=0 else (-52,-150),mood='worry' if f<=0 else 'shock',look=(.7,.2+.6*g))
    if f>0:d.text('?',790,820,190,pr(f,.3,.3),col=WHITE,rot=12);d.text('?',905,900,130,pr(f,.5,.3),col=WHITE,rot=-8)
@scene(A(2)-.12,'#B8F2D0','ink',(300,900))
def painter(d,t):                                  # brilliant with a brush, hopeless with a web page
    a=A(2);b=c(2,'but')-.15
    if t<b:
        p=pr(t,a-.1,.45);d.cam(.96+.03*pr(t,a,4),540,800);d.line(560,1390,680,560,p,w=14);d.line(960,1390,840,560,p,w=14);d.box(520,420,480,640,p,fill=WHITE,hatch=False)
        q=lambda i:pr(t,a+.35+.28*i,.45);d.circ(850,560,70,q(0),fill=YEL);d.poly([(540,1040),(660,760),(780,960),(860,820),(980,1040)],q(1),fill=PUR);d.curve([(540,900),(640,860),(760,900),(880,850),(980,890)],q(2),col=BLU,w=26);d.circ(640,600,60,q(3),fill=PNK);d.circ(720,690,44,q(4),fill=TEA)
        g=t*5;d.man(270,1390,2.9,p,rh=(62,-142+12*math.sin(g)),lh=(-52,-104),mood='happy',look=(.8,-.2));d.push(270+2.9*62,1390-2.9*(142-12*math.sin(g)));d.line(-10,20,70,-60,w=16,col=ORG);d.circ(76,-68,16,fill=RED,w=6);d.pop()
        d.circ(120,1100,70,p,ry=52,fill=ORG);[d.circ(120+34*math.cos(k),1100+26*math.sin(k),11,p,fill=C,w=4,hatch=False) for k,C in((0,RED),(1.5,BLU),(3,GRN),(4.5,YEL))]
        for i,(x,y) in enumerate(((430,330),(1010,330),(470,1130))):d.burst(x,y,10,60,((t*1.1+i*.33)%1),n=6,col=RED)
    else:
        u=t-b;f=pr(t,c(2,'simple')+.05,.7);p=pr(u,0,.35);d.box(330,330,620,560,p,fill=WHITE,hatch=False);d.box(330,330,620,84,p,fill=GREY,hatch=False);[d.circ(380+48*i,372,13,p,fill=C,w=5,hatch=False) for i,C in enumerate((RED,YEL,GRN))]
        r=np.random.RandomState(4)
        for i,(x,y,w,h,C) in enumerate(((370,450,540,120,BLU),(370,600,160,150,YEL),(560,600,160,150,PNK),(750,600,160,150,GRN),(370,780,360,70,PUR))):
            z=max(f-.08*i,0);e=min(620*z*z*2.2,1230-y-h*.5+i*6);d.push(x+w/2+r.normal(0,40)*z,y+h/2+e,1,r.normal(0,.7)*min(z*2,1));d.box(-w/2,-h/2,w,h,pr(u,.15+.08*i,.25),fill=C);d.pop()
        ground(d,1390,p);d.man(210,1390,2.7,p,lh=(-30,-182) if f>.1 else (-46,-70),rh=(30,-182) if f>.1 else (56,-120),mood='shock' if f>.1 else 'smile',look=(.8,-.2+.8*f))
@scene(A(3)-.12,'#6FA8FF','wipe')
def friends(d,t):                                  # friends at one table, then an empty wallet
    a=A(3);b=c(3,'but')-.12
    if t<b:
        p=pr(t,a-.1,.4);d.cam(.93+.03*pr(t,a,5),540,850)
        for i,(x,S,K) in enumerate(((200,PNK,hx('#8A5A3C')),(540,SHIRT,SKIN),(880,GRN,hx('#5B3524')))):d.man(x,1330,2.7,pr(t,a-.1+.12*i,.35),shirt=S,skin=K,lh=(-40,-104),rh=(40,-104),mood=('happy','smile','grin')[i],look=((.8,.3),(0,.4),(-.8,.3))[i],hair=(INK,INK,hx('#3A2418'))[i])
        d.poly([(40,1130),(1040,1130),(1080,1220),(0,1220)],p,fill=ORG);d.line(120,1220,120,1400,p,w=16);d.line(960,1220,960,1400,p,w=16);[d.laptop(x,1135,.62,pr(t,a+.2+.1*i,.3),glow=C) for i,(x,C) in enumerate(((200,PUR),(540,TEA),(880,PNK)))]
        q=pr(t,c(3,'platform')-.2,.4);d.push(540,430+8*math.sin(t*4),.4+.9*back(q) if q else .01);d.bulb(0,0,1.3,q);d.pop()
    else:
        p=pr(t,b,.35);m=pr(t,c(3,'money')-.15,.5);ground(d,1390,p)
        d.man(330,1390,3.0,p,lh=(-30,-104),rh=(60,-100),mood='sad' if m>.4 else 'worry',look=(.7,.5));BR=hx('#A8623A');d.push(640,1130,1.25,.04*math.sin(t*3));o=70*back(m)
        d.poly([(-120,-60-o),(120,-60-o),(130,40),(-130,40)],p,fill=dark(BR,.35));m>.3 and d.text('empty',0,-28-o*.55,54,m,col=CRM);d.box(-140,-20,280,170,p,fill=BR);d.path([(-120,0),(120,0)],p,w=4,col=CRM);d.box(80,40,80,56,p,fill=YEL,r=20);d.circ(108,68,9,p,fill=INK,w=2);d.pop()
        for i in range(3):
            q=pr(t,c(3,'money')+.05+.16*i,1.8)
            if q>0:x=600+110*math.sin(q*7+i*2)+105*i-60;y=1010-420*q-40*i;fl=22*abs(math.sin(t*22+i));d.push(x,y,1.2);d.poly([(0,0),(-34,-fl),(-26,16)],fill=GREY,w=5,hatch=False);d.poly([(0,0),(34,-fl),(26,16)],fill=GREY,w=5,hatch=False);d.pop()
        k=pr(t,c(3,'hire')-.1,.4)
        if k>0:d.push(560,440,back(k),-.05);d.box(-330,-110,660,220,k,fill=YEL);d.text('HIRE A DEVELOPER',0,-40,62,k);d.coin(-150,48,36,k);d.coin(-60,48,36,k);d.coin(30,48,36,k);d.coin(120,48,36,k);d.pop();d.line(250,540,880,340,pr(t,c(3,'developer')+.1,.25),col=RED,w=22)
@scene(A(4)-.12,'#FF9F5A','ink',(540,1000))
def learn(d,t):                                    # one laptop, one helper, a lot of questions
    a=A(4);p=pr(t,a-.1,.4);d.cam(1+.07*pr(t,a,3.4),560,850);d.rays(700,900,330,470+20*math.sin(t*5),11,col=YEL,w=16)
    d.man(310,1390,2.9,p,rh=(60,-112+7*math.sin(t*16)),lh=(50,-104-7*math.sin(t*16)),mood='o' if t<c(4,'learn') else 'grin',look=(.9,-.1))
    d.poly([(420,1180),(1010,1180),(1040,1230),(400,1230)],p,fill=hx('#A8623A'));d.line(460,1230,460,1400,p,w=15);d.line(970,1230,970,1400,p,w=15);d.laptop(720,1180,1.45,p,glow=hx('#2A2F63'))
    r=np.random.RandomState(5);[d.line(530,930+30*i,560+r.randint(80,330)*pr(t,a+.3+.22*i,.3),930+30*i,1,col=(YEL,PNK,TEA,WHITE)[i%4],w=9,amp=1) for i in range(8) if t>a+.3+.22*i]
    q=pr(t,c(4,'Claude')-.12,.35)
    if q>0:d.push(700,560,back(q));d.bubble(-250,-130,500,210,1,tail=(20,190));d.text('Claude',0,-24,120,1,col=ORG);d.pop()
    [d.text('?',150+90*i,560-60*(i%2)-30*((t*1.3+i*.4)%1),110,pr(t,a+.1+.2*i,.2),col=WHITE,rot=(-14,8,18)[i],al=1-.6*((t*1.3+i*.4)%1)) for i in range(3) if t<c(4,'learn')]
    z=pr(t,c(4,'build')-.1,.4)
    if z>0:d.push(540,300,back(z),-.03);d.text('build it',-230,0,104,1,out=WHITE);d.text('MYSELF',210,0,124,pr(t,c(4,'myself')-.1,.3),col=RED,out=WHITE);d.pop()
@scene(A(5)-.12,'#6D4AE0','wipe')
def amara(d,t):                                    # the curtain goes up
    a=A(5);d.cam(1+.05*pr(t,a,2.5),540,800);[d.path([(x,120),(x-s*220-170,1360),(x-s*220+170,1360),(x,120)],1,w=0,fill=WHITE,al=.13,hatch=False) for x,s in((200,-1),(880,1))]
    d.box(140,1330,800,70,1,fill=ORG);u=back(pr(t,c(5,'called')-.25,.5));y=1330-0*u
    d.push(620,1330,max(u,.02));d.box(-170,-640,340,610,1,r=44,fill=INK);d.box(-146,-600,292,530,1,r=20,fill=WHITE,hatch=False);d.box(-146,-600,292,150,1,r=20,fill=PNK);d.text('AMARA',0,-520,66,pr(t,c(5,'Amara')-.08,.3),col=INK);[d.box(-120+130*(i%2),-420+150*(i//2),112,124,pr(t,c(5,'Amara')+.08*i,.25),fill=(YEL,TEA,GRN,BLU)[i]) for i in range(4)];d.pop()
    d.man(290,1330,2.7,1,rh=(58,-160),lh=(-56,-160+14*math.sin(t*9)),mood='grin',look=(.8,-.3));d.confetti(t-c(5,'Amara')-.05,60,3,560,620)
    d.text('his first platform',540,300,92,pr(t,a,.7),col=YEL,rot=-3)
@scene(A(6)-.12,'#FFE08A','page')
def structure(d,t):                                # everybody else has tidy folders
    a=A(6);b=c(6,'had')-.3;p=pr(t,a-.1,.4);d.cam(1+.04*pr(t,a,8),540,820);ground(d,1390,p)
    lost=t<b;d.man(270 if lost else 190,1390,2.8,p,rh=(28,-186+5*math.sin(t*12)) if lost else (50,-90),lh=(-48,-80) if lost else (-50,-90),mood='worry' if lost else 'o',look=(.5,-.7))
    if lost:
        g=pr(t,a+.2,.6);r=np.random.RandomState(8);P=[(700+150*math.cos(k*2.4)*(1+.12*k%1),720+230*math.sin(k*1.7)) for k in np.linspace(0,9,40)];d.curve(P[::2],pr(t,a+.2,b-a-.6),w=14,col=PUR)
        [d.text('?',x,y+10*math.sin(t*4+i),s,pr(t,a+.4+.35*i,.25),col=C,rot=o) for i,(x,y,s,C,o) in enumerate(((560,420,190,RED,-12),(880,480,150,BLU,14),(940,1000,170,ORG,8),(540,960,130,GRN,-6)))]
    else:
        d.folder(530,330,300,200,pr(t,b+.1,.35),fill=BLU,size=74);d.text('APP',680,455,78,pr(t,b+.25,.3),col=WHITE);F=c(6,'separated')-.1;ys=((480,PNK,'design'),(710,GRN,'logins'),(940,ORG,'data'))
        d.line(680,535,680,600,pr(t,F-.3,.2));d.line(455,600,899,600,pr(t,F-.2,.3))
        for i,(n,C) in enumerate((('design',PNK),('data',GRN),('login',ORG))):
            x=360+222*i;q=pr(t,F+.5*i,.35);d.line(x+95,600,x+95,650,q);d.folder(x,650,194,140,q,fill=C,label=n,size=44)
            for j in range(2):
                q2=pr(t,c(6,'organised')-.2+.13*(i+3*j)*.8,.3);fly=(1-ease(q2));d.push(x+45+70*j,850+0*j-300*fly,1,fly*2);q2>0 and d.page(-34,0,72,100,1,lines=3,seed=i*2+j);d.pop()
        d.text('?',190,650+8*math.sin(t*5),150,pr(t,F+.3,.3),col=RED,rot=-8)
@scene(A(7)-.12,'#FF7A59','ink',(300,1000))
def stuffing(d,t):                                 # one folder eats it all
    a=A(7);u=t-a;k=pr(t,a,2.6);g=1+.55*io(k);sh=6*math.sin(t*34)*k;d.push(690+sh,1390,g*(1+.03*math.sin(t*17)));d.folder(-210,-420,430,420,pr(t,a-.1,.35),fill=YEL);d.text('1 FILE',0,-275,104,pr(t,a+.1,.3),col=INK)
    [(d.circ(x,-165,32,1,fill=WHITE,w=6,hatch=False),d.circ(x-6,-163+5*math.sin(t*5),12,1,fill=INK,w=2,hatch=False)) for x in(-80,80)];d.circ(0,-85,36,k,ry=14+10*abs(math.sin(t*12)),fill=RED,w=6);d.pop();top=1390-420*g
    r=np.random.RandomState(2)
    for i in range(11):
        z=(u*2.9-i*.62)
        if 0<z<1.0:x=300+(690-300)*z;y=1020-(1020-top)*z-300*math.sin(math.pi*z);d.push(x,y,1.15,z*5+i);d.page(-50,-66,100,132,1,lines=4,seed=i);d.pop()
    d.man(220,1390,2.75,pr(t,a-.1,.3),rh=(58,-140-26*math.sin(u*18)),lh=(-52,-120+26*math.sin(u*18)),mood='grin' if u<1.8 else 'worry',look=(.9,-.2),lean=6);d.line(-100,1392,1300,1392,1)
    [d.burst(690,top+60,330,420,((t*2)%1),n=14,col=WHITE) for _ in[0] if k>.75]
@scene(A(8)-.12,'#3BB6C9','wipe')
def leaks(d,t):                                    # fix one leak, the next one bursts
    a=A(8);P=pr(t,a-.1,.35);F=c(8,'fixed');B=c(8,'break');X=(300,560,830);d.path([(-60,560),(1140,560)],1,w=112);d.path([(-60,560),(1140,560)],1,w=90,col=GREY);[d.box(x-22,490,44,140,P,r=6,fill=ORG) for x in(170,430,700,970)]
    lev=pr(t,a,B+1.0-a);wy=1500-260*io(lev);on=[t<F,t>F+.2 and t<c(8,'another')+.35 or t>B+.35,t>c(8,'another')]
    for i,x in enumerate(X):
        if on[i]:
            for j in range(15):
                z=(t*2.6+j*.37)%1;v=(j%5-2)*78;d.line(x+v*z,640+560*z*z,x+v*(z+.09),640+560*(z+.09)**2,1,col=(BLU,WHITE,SKY)[j%3],w=16)
            d.poly([(x-30,600),(x-8,570),(x+4,598),(x+30,560),(x+16,612),(x+34,622)],1,w=6,fill=INK)
        elif t>F and i==0 or i==1 and t>F+.2:d.push(x,585,1.1,.1);d.box(-62,-34,124,68,1,fill=YEL);d.line(-30,-20,30,20,w=8);d.line(30,-20,-30,20,w=8);d.pop()
    tgt=0 if t<F+.25 else 1 if t<c(8,'another')+.4 else 2;pt=getattr(leaks,'x',None);x=300 if t<F+.25 else 300+260*io(pr(t,F+.25,.3)) if t<c(8,'another')+.4 else 560+270*io(pr(t,c(8,'another')+.4,.3))
    both=t>B+.3;d.man(x,1390,2.95,P,rh=(48,-190),lh=(-48,-190) if not both else (-60,-170),mood='shock' if both else 'worry' if t>F+.2 else 'o',look=(0,-1) if not both else (-1,-.3))
    if t>a and t<F+.2:d.text('THE RESULT?',540,330,116,pr(t,a,.35),col=WHITE,rot=-3)
    if t>=F:d.text('fixed!',X[0],420,92,pr(t,F-.05,.2),col=YEL,rot=-8)
    if t>B-.1:q=back(pr(t,B-.08,.25));d.push(740,370,max(q,.05),.08);d.text('BROKEN!',0,0,112,1,col=RED,out=WHITE);d.pop()
    d.path([(-20,1960),(-20,wy)]+[(xx,wy+16*math.sin(xx/70+t*6)) for xx in range(0,1100,40)]+[(1100,1960),(-20,1960)],1,fill=BLU,al=.72,w=9)
@scene(A(9)-.12,'#243B7A','page')
def months(d,t):                                   # three months go up, come down, and start again
    a=A(9);T=c(9,'three');Lm=c(9,'less');R=c(9,'rebuild');ground(d,1390,1);n=3;f=pr(t,c(9,'eventually')-.1,.8);r=np.random.RandomState(3)
    for i in range(6):
        q=pr(t,T-.1+.17*i,.3);yy=1390-130*(i+1)
        if q>0 and f<1.0:g=max(f-.05*(5-i),0);e=min(1500*g*g,1390-120-yy)if g>0 else 0;d.push(700+r.normal(0,130)*min(g*2,1),yy+65+e-(1-ease(q))*500,1,r.normal(0,1.)*min(g*2,1)+.03*(-1)**i);d.box(-150+8*i,-62,300-16*i,122,1,fill=(ORG,PNK,TEA,YEL,PUR,GRN)[i]);d.pop()
    for i in range(3):
        q=pr(t,T-.05+.3*i,.3)
        if q>0 and t<R-.1:d.push(210+190*i,350,back(q),(-.06,.04,-.03)[i]);d.box(-82,-90,164,180,1,fill=WHITE,hatch=False);d.box(-82,-90,164,50,1,fill=RED,hatch=False);d.text(str(i+1),0,22,116,1,col=INK);d.pop()
    if T+.3<t<R-.1:d.text('3 months',395,500,86,pr(t,c(9,'months')-.1,.3),col=YEL)
    if Lm-.1<t<R-.1:q=back(pr(t,Lm-.1,.35));d.push(290,700,max(q,.05),-.05);d.box(-210,-100,420,200,1,fill=GRN);d.text('should take',0,-42,58,1,col=INK);d.text('< 1 month',0,36,82,1,col=WHITE);d.pop()
    z=pr(t,R-.12,.4);bx=1-pr(t,R,.5)
    if z>0:d.text('REBUILD',560,430,190,z,col=YEL,rot=-4);[d.box(560+0*i,1390-100*(i+1)-(1-ease(pr(t,R+.15+.2*i,.25)))*400,260,96,pr(t,R+.15+.2*i,.05),fill=C) for i,C in enumerate((TEA,ORG,PNK,YEL))]
    m='grin' if t<c(9,'could') else 'flat' if f<=0 else 'shock' if z<=0 else 'smug';d.man(270,1390,2.75,1,rh=(56,-150) if t<c(9,'could') or z>0 else (28,-184) if f>0 else (46,-70),lh=(-28,-184) if 0<f and z<=0 else (-46,-70),mood=m,look=(.8,-.3))
@scene(A(10)-.12,'#8EE3A1','ink',(540,900))
def stairs(d,t):                                   # he laughs, then climbs
    a=A(10);K=c(10,'kept')-.3
    if t<K:
        p=pr(t,a-.1,.4);d.cam(1+.025*pr(t,a,4),540,800);q=pr(t,a,.5);d.push(715,670,1,.04+.02*math.sin(t*3));d.box(-260,-330,520,640,q,fill=ORG);d.box(-215,-285,430,550,q,fill=CRM,hatch=False);d.push(0,235,1.);d.man(-60,0,1.7,q,mood='worry',lh=(-26,-180),rh=(26,-180));d.folder(60,-150,140,150,q,label='1 FILE',size=34);d.pop();d.pop()
        hh=c(10,'laughs');d.man(290,1390,3.1,p,mood='laugh' if t>hh-.2 else 'smile',rh=(58,-140),lh=(-8,-92),look=(.6,-.1),lean=-5*pr(t,hh-.2,.3),sq=.03*math.sin(t*24)*(t>hh-.2));ground(d,1390,p)
        [d.text('HA',(150,275,403)[i],610-50*i-60*pr(t,hh+.15*i,1.2),84+8*i,pr(t,hh+.15*i,.15),col=RED,rot=-14+12*i) for i in range(3)]
        d.text('taught me a lot',540,262,78,pr(t,c(10,'taught')-.1,.6),rot=-2)
    else:
        W_=(('learning',BLU),('building',ORG),('better',YEL));p=pr(t,K,.3);T=[c(10,w)-.15 for w,_ in W_]
        for i,(w,C) in enumerate(W_):q=pr(t,K+.1+.12*i,.3);h=230*(i+1);d.box(250+270*i,1390-h,272,h+20,q,r=4,fill=C);d.text(w if i<2 else 'BETTER',386+270*i,1390-h+80,52 if i<2 else 60,pr(t,T[i],.25),col=WHITE if i<2 else INK)
        n=sum(t>x for x in T);X=[120,386,656,926];Y=[1390,1160,930,700];i=max(n-1,0);e=pr(t,T[i],.35) if n else 0;x=X[i]+(X[i+1]-X[i])*io(e);y=Y[i]+(Y[i+1]-Y[i])*io(e)-120*math.sin(math.pi*e)
        d.man(x,y,2.2,1,lh=(-46,-150) if n==3 and e>=1 else (-46,-80),rh=(46,-190) if n==3 else (46,-80),walk=t*12 if 0<e<1 else None,mood='grin' if n else 'smile',look=(.7,-.6));ground(d,1392,p);d.circ(200,380,90,p,fill=YEL);[d.line(200+115*math.cos(g+t*.6),380+115*math.sin(g+t*.6),200+155*math.cos(g+t*.6),380+155*math.sin(g+t*.6),p,w=12) for g in np.linspace(0,6.28,9)[:-1]]
        d.confetti(t-T[2]-.35,40,8,926,330,.6)
@scene(A(11)-.12,'#7FD1FF','page')
def hospital(d,t):                                 # built it, got paid, and they told two others
    a=A(11);S=c(11,'that',1)-.25 if len([q for q in CAP if q['i']==11 and nm(q['w'])=='that'])>1 else c(11,'that')-.1;p=pr(t,a-.1,.5);z=io(pr(t,S,.6));d.cam(1-.0*z,540,800);ground(d,1390,p)
    d.push(540+130*(1-z),1390-560*z,1-.38*z);d.building(-270,-900,540,900,pr(t,c(11,'built')-.2,.7),fill=WHITE,cross=True,rows=4,lit=.6);d.pop()
    if z<1:
        g=c(11,'paid');d.man(190+350*z,1390,2.7-.4*z,p,walk=t*13 if z>0 else None,rh=(58,-150) if t>g-.3 else (50,-100),lh=(-44,-70) if t<g-.3 else (-54,-150),mood='grin' if t>g-.2 else 'smile',look=(.8,-.3))
        for i in range(9):
            q=(t-g+.25-.07*i)/.6
            if 0<q<1 and t<S:x=700+(352-700)*q;y=880+(970-880)*q-330*math.sin(math.pi*q);d.push(x,y,1,q*4+i);d.box(-62,-34,124,68,1,r=5,fill=GRN,w=6,hatch=False);d.circ(0,0,17,1,fill=WHITE,w=5,hatch=False);d.pop()
        q=pr(t,g-.05,.2)
        if q>0 and z<=0:d.push(270,560,2-back(q),-.2);d.box(-180,-80,360,160,1,fill=GRN);d.text('PAID',0,0,140,1,col=WHITE);d.pop()
    if z>0:
        Q=c(11,'referred')-.05
        for i,(x,C) in enumerate(((250,PNK),(830,YEL))):q=pr(t,Q+.18*i,.4);d.arrow(540+(-90,90)[i],850,x+(40,-40)[i],990,q,w=16,col=RED,bend=(.15,-.15)[i]);q>.3 and d.push(x,1390,max(back(pr(t,Q+.15+.18*i,.4)),.05)) or None;q>.3 and (d.building(-160,-370,320,370,1,fill=C,cross=True,rows=2,cols=3),d.pop())
        z>=1 and d.man(540,1390,2.3,1,lh=(-58,-180),rh=(58,-180),mood='laugh',sq=.03*math.sin(t*14))
        d.text('+2',540,980,150,0)
@scene(A(12)-.12,'#B79BFF','wipe')
def plane(d,t):                                    # he sends it out, it flies to the company
    a=A(12);X=c(12,'StellaXafe');p=pr(t,a-.1,.4);ground(d,1390,p);d.building(680,520,330,870,p,fill=TEA,rows=6);d.cloud(300,300,1,p)
    f=pr(t,c(12,'reached')-.05,1.5);q=io(f);x,y=455+335*q,880-300*math.sin(q*2.3)
    d.man(210,1390,2.7,p,rh=(56,-168) if f<.9 else (50,-150),lh=(-46,-70),mood='o' if t<X else 'grin',look=(.8,-.5))
    if f<1:[d.line(455+335*(u-.03),880-300*math.sin((u-.03)*2.3),455+335*u,880-300*math.sin(u*2.3),1,w=6,col=WHITE) for u in np.arange(.08,q,.09)];d.push(x,y,1.5,-.5+1.1*q);d.poly([(-60,-20),(70,0),(-60,24),(-34,4)],fill=WHITE,hatch=False);d.line(70,0,-34,4);d.pop()
    z=pr(t,X-.15,.4)
    if z>0:d.push(500,540,max(back(z),.05),-.03+.01*math.sin(t*3));d.box(-370,-240,740,470,1,r=34,fill=INK);d.box(-340,-210,680,410,1,r=20,fill=WHITE,hatch=False);d.text('StellaXafe AI',0,-130,92,pr(t,X-.05,.4),col=PUR);[d.push(-215+215*i,60,back(pr(t,X+.35+.14*i,.3)) or .01) or d.page(-72,-90,144,180,1,lines=4,seed=i+4) or d.pop() for i in range(3)];d.pop()
@scene(A(13)-.12,'#20264F','ink',(540,700))
def contract(d,t):                                 # the light finds one line
    a=A(13);S=c(13,'role')-.25;E=c(13,'ai')-.06;p=pr(t,a-.1,.5);z=io(pr(t,S,1.0));k=pr(t,E,.3)
    d.push();d.cam(1+.12*z,540,800+60*z);h=250+800*io(pr(t,c(13,'contract')-.5,.8));d.page(210,300,660,h,1,lines=0,fill=CRM);d.box(180,270,720,62,1,r=30,fill=ORG);d.box(180,300+h-20,720,62,1,r=30,fill=ORG)
    d.text('CONTRACT',540,420,110,pr(t,c(13,'contract')-.1,.4),col=INK)
    if h>900:r=np.random.RandomState(1);[d.line(290,540+62*i,290+r.randint(300,500),540+62*i,pr(t,c(13,'contract')+.3+.07*i,.2),col=GREY,w=12) for i in range(8) if i not in(4,5)];d.text('Role:',360,820,64,pr(t,S,.3),col=INK);d.text('? ? ?',655,820,84,pr(t,S+.6,.4),col=RED)
    d.pop()
    if k<=0:
        g=t*1.4;x,y=540+230*math.sin(g*1.3)*(1-z)+130*z,900+200*math.cos(g)*(1-z)-145*z;d.circ(x,y,150,p,fill=SKY,al=.32,w=22,col=YEL,hatch=False);d.line(x+110,y+110,x+260,y+270,p,w=34,col=YEL)
        d.man(108,1400,1.9,p,rh=(44,-150),mood='o',look=(.8,-.7));
    else:
        q=back(k);[d.line(540+430*math.cos(g+t*.5),840+520*math.sin(g+t*.5),540+900*math.cos(g+t*.5),840+900*math.sin(g+t*.5),k,col=(YEL,PNK,TEA)[i%3],w=26) for i,g in enumerate(np.linspace(0,6.28,19)[:-1])]
        d.confetti(t-E-.1,70,12,540,760);d.push(540,840,2.1-1.1*q,-.05);d.box(-450,-190,900,380,1,r=40,fill=RED);d.text('AI',0,-78,180,1,col=WHITE);d.text('ENGINEER',0,82,146,pr(t,c(13,'engineer')-.08,.22),col=YEL);d.pop();
        d.man(108,1400,1.9,1,lh=(-46,-185),rh=(46,-185),mood='shock' if t<E+.9 else 'laugh',look=(.6,-1))
@scene(A(14)-.12,'#FFD23F','ink',(540,840))
def laughs(d,t):                                   # close on his face
    a=A(14);s=1+.02*math.sin(t*22);d.push(540,2010+8*math.sin(t*22),6.6*s);d.man(0,0,1,1,mood='smug' if t<c(14,'amused')-.25 else 'laugh',lh=(-44,-70),rh=(44,-70),look=(0,0),hat=None);d.pop()
    [d.text('HA',(150,900,190,890,540)[i],(420,360,900,960,250)[i]-40*pr(t,c(14,'amused')+.1*i-.1,1),130+(i%2)*40,pr(t,c(14,'amused')-.1+.1*i,.15),col=(RED,BLU,PUR,GRN,ORG)[i],rot=(-16,14,10,-12,0)[i],out=WHITE) for i in range(5)]
@scene(A(15)-.12,'#9BE7DE','page')
def farback(d,t):                                  # no crown. Just look how far back he began
    a=A(15);b=c(15,'but')-.05;p=pr(t,a-.1,.4)
    if t<b:
        o=pr(t,c(15,'expert')-.1,.5);ground(d,1390,p);d.man(540,1390,3.3,p,lh=(-44,-70),rh=(44,-70) if o<=0 else (52,-150),mood='smug' if o<=0 else 'laugh',look=(0,-.8 if o<=0 else 0));q=pr(t,c(15,'because')-.1,.35);d.push(540+260*o,1390-3.3*206-260*(1-ease(q))-120*math.sin(math.pi*o)+520*o*o,1.25,2.6*o);q>0 and d.poly([(-90,40),(-110,-60),(-50,-10),(0,-90),(50,-10),(110,-60),(90,40)],1,fill=YEL);d.pop()
        d.text('EXPERT',540,360,150,pr(t,c(15,'became')-.1,.25),col=PUR,rot=-3);d.line(270,400,820,310,o,col=RED,w=26)
    else:
        z=io(pr(t,b,2.6));P=[(150,520),(420,640),(250,820),(620,900),(420,1090),(840,1200),(860,1390)];d.curve(P,1,w=120,col=hx('#4C4A6B'));d.curve(P,1,w=6,col=YEL)
        q=pr(t,c(15,'started')-.6,.4);d.man(150,520,.95,pr(t,c(15,'remember')-.1,.4),mood='worry',lh=(-26,-180),rh=(26,-180));d.push(330,360);d.box(-20,-60,300,110,q,fill=WHITE);d.text('the start',130,-4,52,q,col=INK);d.pop()
        for i in range(6):u=pr(t,c(15,'far')-.1+.13*i,.25);x,y=((300,590),(330,745),(440,865),(520,985),(610,1140),(850,1260))[i];d.line(x,y,x,y-70,u,w=8);u>.4 and d.poly([(x,y-70),(x+56,y-52),(x,y-34)],1,fill=(RED,BLU,YEL,PNK,GRN,PUR)[i],w=6,hatch=False)
        d.man(860,1400,2.6,1,lh=(-56,-176+8*math.sin(t*9)),rh=(44,-70),mood='o' if t<c(15,'far') else 'smile',look=(-1,-.9))
@scene(A(16)-.12,'#FF9E7A','wipe')
def bridge(d,t):                                   # the bridge only appears under a moving foot
    a=A(16);p=pr(t,a-.1,.5);G=c(16,'covered')-.1;E=c(16,'starting',1)+.25;q=io(pr(t,G,E-G)) if t<E else 1.;sun=1
    d.circ(540,330,120,p,fill=YEL);d.poly([(-40,2000),(-40,1000),(260,1000),(300,1120),(270,1300),(320,2000)],p,fill=GRN);d.poly([(1120,2000),(1120,1000),(820,1000),(790,1130),(820,1300),(770,2000)],p,fill=GRN)
    d.push(165,470,1,-.04);u=pr(t,c(16,'where')-.1,.4);d.box(-145,-80,290,160,u,fill=WHITE);d.text('where',0,-34,52,u,col=INK);d.text('YOU ARE',0,28,60,u,col=RED);d.line(0,80,0,530,u,w=14);d.pop()
    d.push(885,470,1,.04);u=pr(t,c(16,'where',1)-.1,.4);d.box(-175,-80,350,160,u,fill=WHITE);d.text('where you',0,-34,52,u,col=INK);d.text('WANT TO BE',0,28,49,u,col=BLU);d.line(0,80,0,530,u,w=14);d.pop()
    D=c(16,'distance')-.15
    if t<D:d.text('just starting out?',640,560,72,pr(t,a+.2,.6),col=WHITE,out=INK);d.text('THIS IS FOR YOU',650,680,76,pr(t,c(16,'this')-.05,.5),col=YEL,out=INK)
    n=6;x=190+700*q
    for i in range(n):
        z=pr(q,(i-.15)/n*.86+.06,.09)
        if z>0:d.push(330+84*i,1022-0*z+90*(1-back(z)),1,.05*(-1)**i);d.box(-40,-14,80,34,1,r=5,fill=ORG,w=7);d.pop()
    wlk=0<q<1;d.man(x,1000,2.05,p,**YOU,walk=t*9 if wlk else None,mood='worry' if q<=0 else 'o' if q<.5 else 'grin',look=(.8,.5 if q<.5 else -.2),lh=(-52,-150) if wlk else (-46,-70),rh=(52,-150) if wlk else (46,-70) if q<1 else (50,-190))
    if q>.05:d.text('things you only learn',540,1200,72,pr(t,c(16,'things')-.1,.5),col=WHITE,out=INK);d.text('BY STARTING',540,1300,104,pr(t,c(16,'actually')-.1,.5),col=YEL,out=INK)
@scene(A(17)-.12,'#3A3F8F','page')
def later(d,t):                                    # you, on the sofa, with the idea in the cloud
    a=A(17);p=pr(t,a-.1,.4);d.cam(1+.05*pr(t,a,4),540,900);d.box(180,1090,720,230,p,r=50,fill=PNK);d.box(130,1010,120,320,p,r=46,fill=RED);d.box(830,1010,120,320,p,r=46,fill=RED);ground(d,1395,p)
    d.man(540,1390,2.7,p,sit=True,lh=(-24,-150),rh=(34,-88),shirt=YEL,skin=hx('#A06A48'),mood='worry',look=(.3,-1),hair=hx('#2B1A12'))
    q=pr(t,c(17,'something')-.2,.5);b=8*math.sin(t*2);[d.circ(610+34*i,850-70*i+b,16+9*i,pr(t,a+.15*i,.2),fill=WHITE,hatch=False) for i in range(3)];d.cloud(590,510+b,2.7,q,fill=WHITE,hatch=False)
    ic=pr(t,c(17,'something')-.05,.35)*(t<c(17,'because')+.42);d.push(590,480+b);d.bulb(-120,-10,1.,ic,on=0);d.laptop(90,50,.72,pr(t,c(17,'something')+.1,.3)*(t<c(17,'because')+.42),glow=TEA);d.pop()
    z=pr(t,c(17,'because')+.2,.25)
    if z>0:d.push(590,480+b,2-back(z),-.12);d.box(-230,-80,460,160,1,fill=RED);d.text('LATER...',0,0,104,1,col=WHITE);d.pop()
    [d.text('z',300-40*i,960-90*i-40*((t*.8)%1),70+20*i,pr(t,a+.5+.3*i,.2),col=SKY) for i in range(0)]
@scene(A(18)-.12,'#2FBF71','ink',(540,900))
def start(d,t):                                    # up off the sofa, onto the line
    a=A(18);S=c(18,'start')-.08;p=pr(t,a-.1,.3);k=pr(t,S,.25);d.poly([(-40,1300),(1120,1300),(1120,1960),(-40,1960)],1,fill=hx('#E8714A'));[d.line(-40,1300+0*i,1120,1300,1,w=9) for i in[0]];[d.box(620+44*(i%3),1312+44*(i//3),44,44,1,r=2,fill=WHITE if (i%3+i//3)%2 else INK,w=3,hatch=False,off=(0,0)) for i in range(42)]
    d.text('then',540,400,120,pr(t,a-.05,.55),col=WHITE,rot=-2)
    if k>0:d.push(540,620,2.2-1.2*back(k),-.04);d.text('START',0,0,272,1,col=YEL,out=INK);d.pop();d.burst(540,620,380,560,pr(t,S+.05,.6),n=18,col=WHITE,w=16)
    r=io(pr(t,S+.05,1.1));d.man(330+420*r,1390,2.6,p,walk=t*15 if r>0 else None,shirt=GRN if 0 else YEL,skin=hx('#A06A48'),hair=hx('#2B1A12'),lean=10*r,lh=(-50,-120+30*math.sin(t*15)) if r else (-40,-90),rh=(50,-120-30*math.sin(t*15)) if r else (50,-100),mood='grin' if r else 'o',look=(.8,0))
@scene(A(19)-.12,'#FFE08A','page')
def advice(d,t):                                   # four small things to do, each one drawn and ticked
    a=A(19);T=[c(19,'pick')-.1,c(19,'build')-.1,c(19,'ask')-.1,c(19,'breaks')-.15];n=sum(t>k+.5 for k in T);ground(d,1390,1)
    for i,(C,h1) in enumerate(((SKY,'PICK ONE'),(PNK,'BUILD IT'),(hx('#A8F0C6'),'ASK'),(hx('#FFB27A'),'FIX, REPEAT'))):
        q=pr(t,T[i],.35)
        if q<=0:continue
        d.push(290+500*(i%2),410+450*(i//2),.8+.2*back(q),(-.03,.025,.02,-.025)[i]);d.box(-225,-205,450,410,q,r=30,fill=C);d.text(h1,0,112,62 if i<3 else 58,pr(t,T[i]+.1,.3),col=INK);k=lambda o,w=.4:pr(t,T[i]+o,w)
        if i==0:[d.circ(-120+120*j,-50+(8 if j!=1 else 0),(58,30,70)[j],k(.1),fill=GREY if j!=1 else YEL,hatch=False) for j in(0,2,1)];d.circ(0,-50,54,k(.5),col=RED,w=10)
        elif i==1:
            m=t*3;d.poly([(-90,70),(-104,-40),(80,-60),(98,70)],k(.1),fill=WHITE);d.poly([(-130,-34),(-20,-150),(110,-58)],k(.3),fill=RED);d.box(-40,0,50,70,k(.5),r=4,fill=BLU);d.box(30,-20,44,40,k(.6),r=4,fill=YEL);p2=pr(t,c(19,'ugly')-.1,.3);p2>0 and d.text('ugly is ok',0,170,42,p2,col=RED,out=WHITE)
        elif i==2:d.bubble(-150,-150,220,150,k(.1),tail=(-120,60));d.text('?',-40,-75,120,k(.25),col=PUR);d.bubble(0,-60,170,110,k(.5),tail=(130,90),fill=YEL);d.text('!',85,-5,90,k(.7),col=RED)
        else:
            g0=t*2.2;[d.path([(92*math.cos(g0+o+u),-50+92*math.sin(g0+o+u)) for u in np.linspace(0,2.5,14)],k(.1),w=18,col=INK) for o in(0,math.pi)]
            for o in(0,math.pi):
                e=g0+o+2.5;X,Y=92*math.cos(e),-50+92*math.sin(e);v=e+math.pi/2;k(.1)>=1 and d.poly([(X+44*math.cos(v),Y+44*math.sin(v)),(X+34*math.cos(e),Y+34*math.sin(e)),(X-34*math.cos(e),Y-34*math.sin(e))],1,fill=INK,hatch=False)
            d.box(-34,-72,68,44,k(.3),r=6,fill=YEL,w=6);d.line(-16,-62,16,-38,k(.4),w=6);d.line(16,-62,-16,-38,k(.4),w=6)
        v=pr(t,T[i]+.75,.25);v>0 and (d.circ(190,-180,46,v,fill=GRN,w=7,hatch=False),d.path([(166,-182),(184,-160),(216,-204)],pr(v,.4,.6),col=WHITE,w=13));d.pop()
    d.man(540,1390,1.35,1,**YOU,mood=('worry','smile','smile','grin','laugh')[n],lh=(-46,-70) if n<3 else (-52,-180),rh=(46,-70) if n<3 else (52,-180),look=(0,-1),sq=.05*max(0,math.sin((t-T[max(n-1,0)]-.5)*12))*(t-T[max(n-1,0)]<1))
@scene(A(20)-.12,'#2B2A66','wipe')
def steps(d,t):                                    # only the first step is lit. Step on it, and the next one lights
    a=A(20);F=c(20,'first');T2=c(20,'sometimes');K=[F+.25,c(20,'taking',1)+.1,c(20,'how')-.1,c(20,'learn')-.05,c(20,'know',1)-.05];n=sum(t>k for k in K);i=max(n-1,0);e=io(pr(t,K[i],.45)) if n else 0
    dawn=io(pr(t,K[2],2.6));X=[150,300,450,600,750,900];Y=[1390,1270,1150,1030,910,790];d.c.save();d.c.set_source_rgba(*hx('#FF8A4C'),.93*dawn);d.c.paint();d.c.restore();d.circ(860,560-200*dawn+260*(1-dawn),150,1 if dawn>.02 else 0,fill=YEL,w=9)
    r=np.random.RandomState(3)
    for j in range(26):x,y=r.randint(40,1040),r.randint(120,900);s=(1-dawn)*(.5+.5*math.sin(t*3+j));s>.05 and (d.line(x-9*s,y,x+9*s,y,1,col=WHITE,w=5,al=s),d.line(x,y-9*s,x,y+9*s,1,col=WHITE,w=5,al=s))
    for j in range(5):
        lit=pr(t,F-.5,.4) if j==0 else pr(t,K[min(j,4)]-.25,.35) if j<5 else 0;C=(YEL,ORG,PNK,TEA,GRN)[j];x,y=X[j+1]-75,Y[j+1]
        if lit>0:d.box(x,y,150,1400-y,1,r=4,fill=mix(hx('#3B3A7C'),C,lit));lit<1 and d.burst(x+75,y,60,150,lit,n=8,col=C)
        else:d.box(x,y,150,1400-y,1,r=4,col=hx('#5A58A8'),w=5)
    ground(d,1392,1);x=X[i]+(X[i+1]-X[i])*e;y=Y[i]+(Y[i+1]-Y[i])*e-70*math.sin(math.pi*e)
    [d.text('?',430+190*j,500+60*(j%2)+10*math.sin(t*3+j),150,pr(t,a+.2+.2*j,.2)*(t<F-.1),col=(PNK,SKY,YEL)[j],rot=(-10,8,14)[j]) for j in range(3)]
    d.man(x,y,2.15,1,**YOU,walk=t*12 if 0<e<1 else None,mood='worry' if n==0 else 'o' if n<2 else 'grin' if n<5 else 'laugh',look=(.7,-.4 if n else .4),rh=(48,-90) if n<5 else (54,-190),lh=(-46,-80) if n<5 else (-54,-190))
    d.text('take the',300,250,84,pr(t,F-.35,.3),col=WHITE,out=INK,rot=-3);d.text('FIRST STEP',360,360,112,pr(t,F-.05,.4),col=YEL,out=INK,rot=-3);d.confetti(t-K[4]-.3,60,21,880,420,.8)
@scene(A(21)-.12,'#3BB6C9','ink',(740,900))
def couldbe(d,t):                                  # Anthony, and an empty outline beside him that turns into you
    a=A(21);Y=c(21,'you')-.1;N=c(21,'never')-.15;S=c(21,'start')-.1;y=pr(t,Y,.35);f=pr(t,S,.25);ground(d,1390,1);d.rays(740,1010,330,440+18*math.sin(t*6),11,col=YEL,w=15) if y>0 else None
    if t<N:d.text('today',310,520,84,pr(t,a,.3),col=WHITE);d.text('ANTHONY',310,630,104,pr(t,c(21,'Anthony')-.1,.3),col=YEL,out=INK);d.text('tomorrow',760,520,84,pr(t,c(21,'tomorrow')-.1,.35),col=WHITE);y>0 and (d.push(760,630,2-back(y)),d.text('YOU',0,0,150,1,col=YEL,out=INK),d.pop())
    d.man(310,1390,2.75,1,mood='grin' if t<S else 'laugh',look=(.8,0),rh=(56,-150) if t>c(21,'tomorrow')-.1 else (46,-70),lh=(-46,-70) if f<=0 else (-52,-185))
    if y<=0:                                       # the empty outline
        P=pr(t,c(21,'tomorrow')-.25,.5);X,z=750,2.75;al=.55+.3*math.sin(t*6);d.circ(X,1390-166*z,36*z,P,col=WHITE,w=9,al=al);d.poly([(X+z*u,1390+z*v) for u,v in((-13,-131),(-33,-118),(-27,-99),(-19,-105),(-20,-62),(20,-62),(19,-105),(27,-99),(33,-118),(13,-131))],P,col=WHITE,w=9,al=al);[d.line(X+sg*9*z,1390-64*z,X+sg*15*z,1390,P,col=WHITE,w=9,al=al) for sg in(-1,1)];d.text('?',X,1390-160*z,120,P,col=WHITE,al=al)
    else:d.push(750,1390,.6+.4*back(y));d.man(0,0,2.75,1,**YOU,mood='o' if t<Y+.7 else 'grin' if t<S else 'laugh',look=(-.4,-.2),lh=(-46,-70) if t<S else (-52,-185),rh=(46,-70) if t<S else (52,-185),sq=.03*math.sin(t*15)*(t>S));d.pop();d.burst(750,1010,330,470,pr(t,Y,.6),n=14,col=WHITE,w=13)
    if t>=N:d.text('you never know',540,290,96,pr(t,N,.5),col=WHITE,rot=-2);d.text('until you',540,420,92,pr(t,c(21,'until')-.05,.3),col=WHITE,rot=-2)
    if f>0:d.confetti(t-S-.05,80,31,540,700,1.1);d.push(540,590,2.1-1.1*back(f),-.04);d.text('START',0,0,240,1,col=YEL,out=INK);d.pop()
SC=[dict(s,b=(SC[i+1]['a'] if i+1<len(SC) else END)) for i,s in enumerate(SC)]
