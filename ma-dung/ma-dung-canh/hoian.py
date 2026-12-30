import sys;sys.path.insert(0,'/tmp/r/s')
from kit import *
random.seed(7)
HAZE.update(col=(.10,.020,.014),d=.006)
tile=cu('ngoi',(.33,.150,.095),(.13,.085,.062),.78,dirt=(.022,.019,.014),streak=.3,crev=.75,aod=.14,ps=2.4,fine=13,bump=.5,bd=.02,bev=0,moss=.75)
ridge=cu('bo',(.46,.38,.30),(.14,.12,.10),.85,dirt=(.025,.021,.017),streak=.85,crev=.8,aod=.2,ps=2.6,fine=14,bump=.5,bd=.015,bev=0,moss=.8);su=mat('su',(.62,.66,.74),.22,noise=.2,nscale=9,coat=.5)
wood=cu('go',(.165,.068,.040),(.075,.038,.026),.62,streak=.6,crev=.7,aod=.2,ps=2.4,fine=14,lines=('van',2.6,.17,.010),bump=.45,bd=.015,bev=.0)
wood2=cu('go2',(.36,.135,.080),(.20,.105,.070),.6,streak=.6,crev=.7,aod=.2,ps=2.6,fine=15,bump=.4,bd=.012,bev=.012)
pink=cu('hong',(.60,.215,.165),(.46,.33,.26),.9,dirt=(.045,.030,.022),streak=.9,wash=.45,crev=.6,aod=.3,ps=1.3,fine=9,bump=.45,bd=.02,bev=.03,moss=.5,base=(1.6,3.0))
yel=cu('vang',(.80,.47,.115),(.50,.33,.13),.88,dirt=(.045,.032,.018),streak=.85,wash=.25,crev=.6,aod=.35,ps=1.0,fine=8,bump=.4,bd=.02,bev=.03,base=(1.0,2.6))
yel2=cu('vang2',(.74,.40,.095),(.42,.29,.12),.88,dirt=(.045,.032,.018),streak=.9,wash=.3,crev=.6,aod=.35,ps=1.2,fine=8,bump=.4,bd=.02,bev=.03,base=(1.0,2.8))
stone=cu('da',(.42,.335,.255),(.19,.155,.125),.9,dirt=(.022,.020,.015),streak=.7,wash=.35,crev=.8,aod=.4,ps=1.5,fine=9,lines=('gach',.46,.105,.010),bump=.7,bd=.035,bev=.03,moss=.7,base=(-.1,.75))
stone2=cu('da2',(.38,.31,.24),(.16,.135,.11),.88,dirt=(.022,.020,.015),streak=.9,wash=.3,crev=.75,aod=.3,ps=1.7,fine=10,bump=.55,bd=.03,bev=.03,moss=.9)
green=mat('cua',(.045,.075,.05),.5,noise=.3,nscale=3)
leafm=mat('la',(.035,.05,.02),.6,noise=.6,nscale=3)
leafm2=mat('la2',(.06,.07,.025),.6,noise=.6,nscale=3)
bark=mat('vo',(.10,.06,.04),.9,noise=.4,bump=.8)
warm=phong('am',(1,.47,.15),.80);warm2=phong('am2',(1,.40,.11),.42)
gold=mat('vangk',(.85,.50,.12),.3,.8)
LN=[]
for i,(e_,c_,q) in enumerate([((1,.045,.015),(1,.30,.07),3.4),((1,.05,.02),(1,.26,.06),3.0),((1,.20,.03),(1,.52,.14),3.6),((1,.34,.06),(1,.68,.26),3.4),((.95,.04,.03),(1,.22,.07),3.2)]): LN.append(longden('ld%d'%i,e_,c_,q))
dark=mat('toi',(.02,.012,.01),.8)
def lantern(x,y,z,r=.22,m=None,cord=.3,shape=0):
    m=m or random.choice(LN)
    pr=[(r*.32,-r*1.15),(r*.75,-r*.8),(r,-r*.15),(r,.15*r),(r*.75,r*.8),(r*.32,r*1.15)] if shape==0 else [(r*.25,-r*1.5),(r*.55,-r*1.1),(r*.8,-r*.3),(r*1.05,r*.55),(r*.7,r*1.0),(r*.3,r*1.15)]
    lathe(m,(x,y,z),pr,14)
    for zz in(-r*1.2,r*1.2): lathe(dark,(x,y,z+zz),[(.01,-.03),(r*.36,-.03),(r*.36,.03),(.01,.03)],8,smooth=False)
    for k in range(7): a=2*pi*k/7;tube(dark,[(x+q*1.012*math.cos(a),y+q*1.012*math.sin(a),z+zz) for q,zz in pr],r*.022,3)
    cyl(gold,(x,y,z-r*1.2),(x,y,z-r*2.3),r*.05,r*.10,5);cyl(dark,(x,y,z+r*1.2),(x,y,z+r*1.2+cord),.008,seg=3)
# ===== CHÙA CẦU (tâm x=0, y=0; mặt nước z=0) =====
W=9.2;D=1.55
arc=lambda x:1.95+.55*(1-(x/W)**2)       # sàn cầu cong nhẹ
rz=lambda x:arc(x)+2.75                   # diềm mái
for x,w in [(-7.9,1.5),(-4.9,.95),(-1.75,.95),(1.75,.95),(4.9,.95),(7.9,1.5)]:
    box(stone,(x,0,.55),(w,3.9,2.7));box(stone2,(x,0,1.72),(w+.35,4.2,.28))
    if abs(x)<7: plate(stone,[(-2.0,-.8),(-2.6,-.8),(-2.0,1.4)],x-w/2,x+w/2,.02,plane='yz')
for a,b in [(-7.15,-5.375),(-4.425,-2.225),(2.225,4.425),(5.375,7.15)]: # vòm gạch nhỏ giữa các mố, nhịp giữa để ngang
    m_=(a+b)/2;w_=(b-a)/2
    for y0,y1 in[(-1.95,-1.55),(1.55,1.95)]: plate(stone,[(a-.05,1.62)]+[(m_-w_*math.cos(pi*k/14),.62+min(.92,w_*.9)*math.sin(pi*k/14)) for k in range(15)]+[(b+.05,1.62)],y0,y1,.02)
N=44
def strip(m,y0,y1,z0f,z1f,xa=-W,xb=W,n=N):
    vs=[];fs=[]
    for i in range(n+1):
        x=lerp(xa,xb,i/n);a,b=z0f(x),z1f(x);vs+=[(x,y0,a),(x,y1,a),(x,y1,b),(x,y0,b)]
    for i in range(n):
        o=i*4;fs+=[(o,o+4,o+5,o+1),(o+1,o+5,o+6,o+2),(o+2,o+6,o+7,o+3),(o+3,o+7,o+4,o)]
    fs+=[(0,1,2,3),(n*4+3,n*4+2,n*4+1,n*4)];add(m,vs,fs)
strip(wood,-1.85,1.85,lambda x:arc(x)-.34,lambda x:arc(x));strip(wood2,-1.93,-1.8,lambda x:arc(x)-.42,lambda x:arc(x)-.02)
for i in range(13): x=lerp(-7.6,7.6,i/12);cyl(wood2,(x,-1.72,arc(x)-.3),(x,-1.72,rz(x)+.1),.115,seg=10);cyl(wood,(x,1.6,arc(x)),(x,1.6,rz(x)+.1),.11,seg=8);box(gold,(x,-1.72,rz(x)-.28),(.30,.30,.05))
strip(wood2,-1.80,-1.66,lambda x:arc(x)+.92,lambda x:arc(x)+1.02,-7.7,7.7);strip(wood2,-1.78,-1.68,lambda x:arc(x)+.16,lambda x:arc(x)+.24,-7.7,7.7);strip(wood2,-1.78,-1.68,lambda x:arc(x)+.62,lambda x:arc(x)+.68,-7.7,7.7)
for i in range(110): x=lerp(-7.6,7.6,i/109);cyl(wood2,(x,-1.73,arc(x)+.18),(x,-1.73,arc(x)+.64),.024,seg=5)
strip(wood2,-1.82,-1.64,lambda x:rz(x)-.24,lambda x:rz(x)-.02,-7.8,7.8);strip(wood,-1.78,-1.68,lambda x:rz(x)-.62,lambda x:rz(x)-.52,-7.8,7.8)
for i in range(70): x=lerp(-7.6,7.6,i/69);box(wood2,(x,-1.73,rz(x)-.40),(.04,.05,.26))
strip(warm2,1.5,1.55,lambda x:arc(x)+.1,lambda x:rz(x)-.2,-7.6,7.6)
for i in range(46): x=lerp(-7.4,7.4,i/45);box(wood,(x,1.44,arc(x)+1.35),(.045,.05,2.5))
for q in(.55,1.0,1.9,2.25): strip(wood,1.42,1.46,lambda x,q=q:arc(x)+q,lambda x,q=q:arc(x)+q+.05,-7.6,7.6)
for i in range(12): # vách gỗ sau có cửa
    x=lerp(-7,7,i/11);box(wood,(x,1.45,arc(x)+1.3),(.55,.08,2.4))
# mái dài cong theo cầu
def broof(xa,xb,b,h,z0,n=60,st=.24):
    prof=lambda t:h*(t*.6+.4*t**2)
    for s in(-1,1):
        vs=[];fs=[];K=8
        for i in range(n+1):
            x=lerp(xa,xb,i/n)
            for k in range(K+1): t=k/K;vs.append((x,s*b*(1-t),z0(x)+prof(t)))
        for i in range(n):
            for k in range(K): fs.append((i*(K+1)+k,(i+1)*(K+1)+k,(i+1)*(K+1)+k+1,i*(K+1)+k+1))
        add(tile,vs,fs,True)
        m=int((xb-xa)/st)
        for i in range(m+1):
            x=lerp(xa,xb,i/m);tube(tile,[(x,s*b*(1-t),z0(x)+prof(t)+.035) for t in(0,.25,.5,.75,1)],.062,6);lathe(su,(0,0,0),[(.001,.0),(.075,.0),(.082,-.03)],10,Matrix.Translation(V((x,s*(b+.045),z0(x)+.035)))@Matrix.Rotation(s*-pi/2,4,'X'))
    P=[(lerp(xa,xb,i/n),0,z0(lerp(xa,xb,i/n))+h+.10) for i in range(n+1)];tube(ridge,P,.17,8);tube(ridge,[(p[0],0,p[2]+.2) for p in P],.10,6)
broof(-6.6,6.6,2.55,1.55,lambda x:rz(x)-.10)
# hoa văn trên nóc: hai rồng nhỏ chầu mặt trời ở giữa
zt=rz(0)+1.55
for s in(-1,1):
    pts=spline([(s*3.0,zt+.05),(s*2.4,zt+.62),(s*1.8,zt+.25),(s*1.2,zt+.72),(s*.72,zt+.55)],8);tube(ridge,[(p[0],0,p[1]) for p in pts],lambda t:.06+.07*t,7);rong_nho(ridge,(s*.75,0,zt+.35),.38,-s)
    rong_nho(ridge,(s*6.2,0,rz(6.2)+1.55),.62,s)
ball(gold,(0,0,zt+.68),.24,12)
for k in range(8): a=pi*k/7;tube(gold,[(math.cos(a)*q,0,zt+.68+math.sin(a)*q) for q in(.26,.38,.5)],lambda t:.045*(1-t)+.008,5)
# hai đầu cầu: nhà thấp tường hồng, mái chồng
for s in(-1,1):
    x=s*8.0
    for (cx,w) in [(s*7.05,.5),(s*9.25,.7)]: box(pink,(cx,-1.72,3.35),(w,.34,2.9))
    plate(pink,[(x-1.45,4.75),(x+1.6,4.75),(x+1.6,5.15),(x-1.45,5.15)],-1.9,-1.55,.04)
    A=[(x-.98,1.9),(x-.98,3.6)]+[(x+.02-1.0*math.cos(pi*k/12),3.6+.62*math.sin(pi*k/12)) for k in range(13)]+[(x+1.02,3.6),(x+1.02,1.9)]
    plate(warm2,A,-1.42,-1.40);box(wood2,(x,-1.62,3.05),(.10,.1,2.4))
    for z in(2.6,3.4): box(wood2,(x,-1.62,z),(2.0,.08,.07))
    for q in(-.5,.5): box(wood2,(x+q,-1.62,3.0),(.07,.08,2.4))
    plate(pink,A[1:-1]+[(x+1.3,3.6),(x+1.3,4.8),(x-1.3,4.8),(x-1.3,3.6)][::1],-1.80,-1.6,.0) if 0 else None
    box(pink,(x,1.6,3.4),(3.0,.3,3));roof(tile,ridge,x,0,5.02,2.15,2.65,1.75,1.05,.42,.24,.062,cap=.10)
    rong_nho(ridge,(x-1.05,0,6.75),.5,-1);rong_nho(ridge,(x+1.05,0,6.75),.5,1)
# đèn lồng dọc hiên cầu
for i in range(15): x=lerp(-6.3,6.3,i/14);lantern(x,-2.12,rz(x)-.60,.215,LN[0 if i%2 else 3],.22)
for i in range(5): x=lerp(-5,5,i/4);light('POINT',(x,-.4,arc(x)+2.1),70,(1,.52,.20),.5)
for i in range(4): x=lerp(-5.5,5.5,i/3);light('POINT',(x,-2.7,rz(x)-.9),42,(1,.40,.14),.5)
# ===== dãy nhà cổ hai bên =====
def house(cx,cy,w,h1,h2,m,rzr,depth=6,seed=0,shop=True):
    """mặt tiền hướng -y (xoay rzr), hai tầng, mái dốc trước"""
    R=Matrix.Translation(V((cx,cy,1.15)))@Matrix.Rotation(rzr,4,'Z');rnd=random.Random(seed);H=h1+h2
    box(m,(0,depth/2,H/2),(w,depth,H),M=R);box(stone2,(0,-.15,.08),(w+.1,.5,.3),M=R)
    # tầng trệt: cửa gỗ, ánh đèn
    n=max(2,int(w/1.5))
    for i in range(n):
        x=-w/2+(i+.5)*w/n;ww=w/n*.72;box(wood,(x,-.03,h1*.44),(ww+.16,.14,h1*.86),M=R);box(warm if rnd.random()<.75 else warm2,(x,-.08,h1*.44),(ww-.05,.1,h1*.78),M=R)
        for q in range(4): box(wood,(x-ww/2+ww*(q+.5)/4+.0,-.13,h1*.44),(.045,.07,h1*.8),M=R)
        box(wood,(x,-.13,h1*.30),(ww,.07,.07),M=R);box(wood2,(x,-.13,h1*.14),(ww*.98,.06,h1*.2),M=R)
    # mái hiên
    for k in range(9):
        t0,t1=k/9,(k+1)/9;y0,y1=-1.35+1.35*t0,-1.35+1.35*t1;z0,z1=h1+.02+.62*t0**1.1,h1+.02+.62*t1**1.1;add(tile,[(-w/2,y0,z0),(w/2,y0,z0),(w/2,y1,z1),(-w/2,y1,z1)],[(0,1,2,3)],True,R)
    for j in range(int(w/.24)+1):
        x=-w/2+j*w/int(w/.24);tube(tile,[(x,-1.35+1.35*t,h1+.05+.62*t**1.1) for t in(0,.5,1)],.06,5,M=R);ball(ridge,(x,-1.36,h1+.04),.07,5,M=R)
    for x in(-w/2+.15,0,w/2-.15): cyl(wood,(x,-1.2,0),(x,-1.2,h1),.075,seg=8,M=R)
    box(wood,(0,-1.2,h1-.08),(w,.1,.14),M=R)
    # tầng hai: ban công gỗ, cửa sổ lá sách
    n=max(2,int(w/1.7))
    for i in range(n):
        x=-w/2+(i+.5)*w/n;lit=rnd.random()<.7;hh=h2*.56;zc=h1+h2*.50;box(ridge,(x,-.02,zc),(1.0,.1,hh+.18),M=R);box(warm if lit else dark,(x,-.05,zc),(.78,.1,hh),M=R)
        for q in(-1,1):
            box(green,(x+q*.66,-.09,zc),(.42,.07,hh),M=R)
            for k in range(9): box(green,(x+q*.66,-.13,zc-hh/2+hh*(k+.5)/9),(.34,.05,.05),M=R)
        box(wood,(x,-.11,zc),(.05,.05,hh),M=R);box(wood,(x,-.11,zc+hh*.18),(.78,.05,.05),M=R)
    box(ridge,(0,-.08,H-.1),(w+.06,.24,.16),M=R)
    # mái chính
    dy=depth/2+.45;hh=1.9
    for s in(0,1):
        for k in range(8):
            t0,t1=k/8,(k+1)/8;f=lambda t:(-.45+dy*t) if s==0 else (depth+.45-dy*t);g=lambda t:H+hh*(.65*t+.35*t*t);add(tile,[(-w/2-.12,f(t0),g(t0)),(w/2+.12,f(t0),g(t0)),(w/2+.12,f(t1),g(t1)),(-w/2-.12,f(t1),g(t1))],[(0,1,2,3)],True,R)
        for j in range(int(w/.24)+1): x=-w/2+j*w/int(w/.24);tube(tile,[(x,(-.45+dy*t) if s==0 else (depth+.45-dy*t),H+.03+hh*(.65*t+.35*t*t)) for t in(0,.25,.5,.75,1)],.06,5,M=R)
    for s in(-1,1): plate(m,[(-.0,H-.2),(depth,H-.2),(depth/2,H+hh-.05)],s*w/2-.09,s*w/2+.09,.02,M=R,plane='yz');tube(ridge,[(s*(w/2+.06),-.5+dy*t,H+.12+hh*(.65*t+.35*t*t)) for t in [k/8 for k in range(9)]],.10,6,M=R)
    tube(ridge,[(-w/2-.15,depth/2,H+hh+.2),(-w*.3,depth/2,H+hh+.08),(w*.3,depth/2,H+hh+.08),(w/2+.15,depth/2,H+hh+.2)],.14,6,M=R)
    # lồng đèn dưới hiên
    k=max(3,int(w/.85))
    for i in range(k):
        x=-w/2+(i+.5)*w/k;p=R@V((x,-1.42,h1-.42-rnd.random()*.22));lantern(p.x,p.y,p.z,rnd.uniform(.17,.26),shape=rnd.random()<.35)
    p=R@V((0,-2.1,h1*.6));light('POINT',p,150,(1,.45,.17),.6);p=R@V((0,-1.6,h1+h2*.9));light('POINT',p,130,(1,.5,.22),.5)
def tree(x,y,z,h,r,n=260,seed=0,m=(leafm,leafm2)):
    rnd=random.Random(seed);tube(bark,[(x,y,z),(x+.1*h*.3,y,z+h*.3),(x-.05*h,y,z+h*.62)],lambda t:.17*h/6*(1-.5*t),8)
    cl=[(rnd.gauss(0,.45)*r,rnd.gauss(0,.45)*r,h*.72+rnd.gauss(0,.24)*r) for _ in range(9)]
    for c in cl: tube(bark,[(x-.05*h,y,z+h*.55),(x+c[0]*.6,y+c[1]*.6,z+c[2]*.9),(x+c[0],y+c[1],z+c[2])],lambda t:.06*(1-t)+.012,5)
    for i in range(n*6):
        c=rnd.choice(cl);d=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,.7))).normalized()*r*.42*rnd.random()**.33;p=V((x+c[0],y+c[1],z+c[2]))+d;a=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized();b=a.cross(V((.3,.2,1))).normalized();s=rnd.uniform(.10,.19)*r/1.6;add(rnd.choice(m),[p-a*s,p+b*s*.45,p+a*s,p-b*s*.45],[(0,1,2,3)])
ST=[]
# bờ trái / bờ phải (kè đá) đưa vào chiều sâu
for s in(-1,1):
    box(stone,(s*17.2,-6,.1),(15,30,2.1));box(stone2,(s*9.85,-6,1.2),(.5,30,.22))
    for k in range(5): box(stone,(s*(9.6-.0),-7.5,1.0-.3*k),(.6+.55*k,2.6,.3))
    for i in range(9): y=-20+i*2.4;cyl(stone2,(s*9.9,y,1.2),(s*9.9,y,2.0),.09,seg=8) if abs(y+7.5)>1.6 else None
house(-14.6,3.0,6.4,3.0,2.9,yel,.10,seed=1);house(-13.6,-4.6,6.6,3.1,3.1,yel2,1.12,seed=2)
house(14.8,3.2,6.6,3.1,2.8,yel2,-.10,seed=3);house(13.9,-4.4,6.8,3.0,3.1,yel,-1.12,seed=4)
house(-6.4,10.5,5.6,3.2,3.2,yel2,.0,seed=5);house(-.4,12,6.0,3.0,3.4,yel,0,seed=6);house(6.0,10.8,6.0,3.3,3.0,yel2,0,seed=7)
box(stone,(0,14,.1),(60,9,2.1))
tree(-10.6,4.2,1.1,7.8,2.5,seed=1);tree(10.8,4.6,1.1,8.6,2.8,seed=2);tree(3.0,9,1.1,8.8,2.4,seed=3)
# dây đèn lồng căng ngang phía trước
def string(a,b,n,sag,r):
    P=[V(a).lerp(V(b),i/40)-V((0,0,sag*4*(i/40)*(1-i/40))) for i in range(41)];tube(dark,P,.014,4)
    for i in range(n): t=(i+.5)/n;p=V(a).lerp(V(b),t)-V((0,0,sag*4*t*(1-t)));lantern(p.x,p.y,p.z-.42,r*random.uniform(.85,1.15),cord=.14,shape=random.random()<.4)
string((-13,-3.6,7.4),(13.2,-3.4,7.6),13,1.5,.30)
# hoa đăng và thuyền
paper=[glow('hd%d'%i,c,e) for i,(c,e) in enumerate([((1,.50,.16),5),((1,.30,.08),5),((1,.62,.26),5)])]
for i in range(44):
    x=random.uniform(-8.8,8.8);y=random.uniform(-15,-2.8)
    if abs(x-3.4)<3 and abs(y+8.3)<1.6: continue
    r=random.uniform(.10,.16);lathe(random.choice(paper),(x,y,.03),[(r*.6,0),(r,r*1.0)],6,smooth=False);ball(warm,(x,y,.12),.035,6)
def boat(x,y,L,rz_):
    R=Matrix.Translation(V((x,y,0)))@Matrix.Rotation(rz_,4,'Z');n=22;vs=[];fs=[]
    for i in range(n+1):
        t=i/n*2-1;w=.62*(1-abs(t)**2.6)+.03;lift=.55*abs(t)**2.4;
        for k in range(7): a=pi*k/6;vs.append((t*L/2,-math.cos(a)*w,.42+lift-math.sin(a)*(.50)))
    for i in range(n):
        for k in range(6): fs.append((i*7+k,(i+1)*7+k,(i+1)*7+k+1,i*7+k+1))
    add(wood,vs,fs,True,R);add(wood2,[(p[0],p[1]*.86,p[2]+.02) for p in vs],[f[::-1] for f in fs],True,R)
    for s in(-1,1): tube(wood2,[(t*L/2,s*(.62*(1-abs(t)**2.6)+.03),.44+.55*abs(t)**2.4) for t in [i/20*2-1 for i in range(21)]],.035,5,M=R)
    for q in(-.25,.1,.4): box(wood,(q*L/2,0,.40),(.22,1.1,.05),M=R)
    cyl(wood,(L*.40,0,.5),(L*.42,0,2.0),.03,seg=6,M=R);p=R@V((L*.42,0,1.72));lantern(p.x,p.y-.02,p.z,.2,LN[2],.08);light('POINT',(p.x,p.y-.3,p.z-.2),18,(1,.5,.2),.2)
    for q in(-.1,.25): p=R@V((q*L/2,0,.62));lantern(p.x,p.y,p.z,.15,LN[1],.01)
boat(3.6,-8.4,5.0,.16)
water(0,400,scale=.9,strength=.30,stretch=2.2,rough=.045)
sky(cloud=.45,seed=5,low=(.13,.034,.023),mid=(.026,.0062,.0115))
for x in(-6.3,-3.3,0,3.3,6.3): light('SPOT',(x,-3.0,.15),150,(1,.60,.26),.12,(x,-1.6,2.6),86,.9)
for x in(-5,-2.5,0,2.5,5): light('SPOT',(x,-3.6,rz(x)+.05),120,(1,.60,.27),.12,(x,-.8,rz(x)+1.5),86,.9)
light('AREA',(6,-15,12),700,(1,.50,.24),6,(0,0,5.5));light('AREA',(-4,-8,13),520,(1,.45,.2),4,(0,0,6.4));light('AREA',(-9,-12,8),260,(1,.42,.2),4,(0,0,5.5));light('SUN',(0,0,50),.05,(1,.45,.4),.3,(20,30,0))
camera((-8.4,-22.0,2.5),(.4,1.2,4.75),26)
go('hoian')
