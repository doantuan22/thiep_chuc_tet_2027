import sys;sys.path.insert(0,'/tmp/r/s')
from kit import *
random.seed(4)
HAZE.update(col=(.115,.026,.020),d=.0009)
gold=thep('thep',(.82,.47,.055),wear=1.25);gold2=thep('thep2',(.66,.225,.022),.40,wear=1.25);deep=thep('thep3',(.46,.105,.014),.5,wear=1.2)
led=glow('led',(1,.60,.16),9)
ledr=glow('ledr',(1,.16,.05),5)
eye=glow('mat',(1,.84,.58),1.05);lb=glow('lb',(1,.52,.14),3.2)
con=cu('betong',(.36,.29,.23),(.17,.13,.10),.85,streak=.75,ps=.35,fine=3,bump=.4,bd=.05,bev=.06)
asp=mat('duong',(.05,.04,.04),.55)
rail=mat('lancan',(.35,.22,.16),.5,.4)
white=mat('nanh',(.95,.88,.74),.3)
dark=mat('toi',(.02,.01,.01),.7)
DZ=11.  # mặt cầu
# ---- mặt cầu và trụ
X0,X1=-420,95
box(con,((X0+X1)/2,0,DZ-1.1),(X1-X0,15,2.0));box(con,((X0+X1)/2,0,DZ-.25),(X1-X0,31,.5));box(asp,((X0+X1)/2,0,DZ+.02),(X1-X0,28,.06))
for s in(-1,1):
    box(gold2,((X0+X1)/2,s*15.6,DZ-.35),(X1-X0,.35,.7));box(lb,((X0+X1)/2,s*15.82,DZ-.62),(X1-X0,.05,.05))
    for k in range(3): cyl(rail,(X0,s*15.4,DZ+.45+.35*k),(X1,s*15.4,DZ+.45+.35*k),.045,seg=5)
    for i in range(int((X1-X0)/2.6)): box(rail,(X0+i*2.6,s*15.4,DZ+.6),(.09,.09,1.2))
    box(con,((X0+X1)/2,s*2.8,DZ+.35),(X1-X0,.5,.7))
    for i in range(18): # cột đèn
        x=X1-14-i*26
        if s<0 and -24<x<34: continue
        cyl(rail,(x,s*14.2,DZ),(x,s*14.2,DZ+9),.13,.08,8);tube(rail,[(x,s*14.2,DZ+9),(x,s*13.4,DZ+9.8),(x,s*11.6,DZ+10)],.07,6);ball(led,(x,s*11.6,DZ+9.85),.34,8,.5)
SP=[(-35,-119),(-137,-231),(-250,-344)]
for x in(-25,-128,-240.5,-354):
    plate(con,[(x-9,DZ-2),(x+9,DZ-2),(x+4.2,2.2),(x+4.2,-3),(x-4.2,-3),(x-4.2,2.2)],-5.5,5.5,.3);box(con,(x,0,.2),(14,19,1.6))
# ---- thân rồng: 5 ống thép uốn vòm, khung nhện, vảy lá
TB=[(-2.3,0),(-1.55,1.35),(0,1.95),(1.55,1.35),(2.3,0)] # (y, z) mặt cắt
def leaf(mt,c,ux,uz,ny,L,W,th=.10,bend=.0):
    """vảy hình lá nhọn"""
    P=[(0,-.12),(.30,-.36),(.62,-.40),(.86,-.20),(1.12,0),(.86,.20),(.62,.40),(.30,.36),(0,.12)]
    c,ux,uz=V(c),V(ux).normalized(),V(uz).normalized();n=ux.cross(uz).normalized()*(1 if ny>0 else -1)
    vs=[];mid=[]
    for t in(0,.4,.8,1.12): mid.append(c+ux*t*L+n*(th*2.6*math.sin(min(1,t)*pi)+bend*t*t))
    pts=[c+ux*p[0]*L+uz*p[1]*W+n*(bend*p[0]**2) for p in P]
    vs=pts+mid;fs=[(0,1,9),(1,2,10,9),(2,3,11,10),(3,4,12,11),(4,5,11,12),(5,6,10,11),(6,7,9,10),(7,8,9),(8,0,9)]
    back=[p-n*th for p in pts];o=len(vs);vs+=back;N=9
    fs+=[(i,(i+1)%N,o+(i+1)%N,o+i) for i in range(N)]+[tuple(range(o+N-1,o-1,-1))]
    if ny<0: fs=[f[::-1] for f in fs]
    add(mt,vs,fs,False)
def arch(xa,xb,H,n=46):
    f=lambda t:V((lerp(xa,xb,t),0,DZ-1+H*(1-(2*t-1)**2)**.86))
    P=[f(i/n) for i in range(n+1)]
    for i in range(n):
        pass
    fr=[]
    for i in range(n+1):
        d=(P[min(n,i+1)]-P[max(0,i-1)]).normalized();up=V((-d.z,0,d.x));up=up if up.z>0 else -up;fr.append((d,up))
    sg=1 if xb<xa else -1
    for (y,z) in TB: tube(gold,[P[i]+V((0,y,0))+fr[i][1]*z for i in range(n+1)],.58,16,True,None,V((0,1,0)))
    for i in range(1,n): # đai ôm bó ống, vành răng lá xếp gối nhau trên lưng
        d,up=fr[i];p=P[i]
        if p.z<DZ+.6: continue
        el=lambda a,ry,rz:V((0,ry*math.cos(a),0))+up*(rz*math.sin(a)-.15)
        if i%2: tube(gold2,[p+el(pi*k/24*1.16-.25,2.98,2.72) for k in range(25)],.20,7,True,None,d)
        m=9 if i%2 else 8;vs=[];nn=m*8
        for k in range(nn+1):
            u=(k%8)/8;t=(1-abs(2*u-1))**.6;a=lerp(.10,pi-.10,k/nn);tilt=.5*t
            vs+=[p+el(a,2.92,2.62),p+el(a,2.92+tilt,2.62+tilt)+d*sg*(.45+1.75*t)]
        F=[(2*k,2*k+2,2*k+3,2*k+1) for k in range(nn)];add(gold2 if i%2 else gold,vs,F,False);add(deep,[V(q)-(up*.07) for q in vs],[f[::-1] for f in F],False)
        if i%3==0: q=p+up*2.75;leaf(gold2,q,(d*sg*1.5+up*1.25),(up-d*.7),1,2.0,1.4,.12)
    for i in range(2,n-1,4): # giằng chéo giữa các ống
        a,b=P[i],P[i+2]
        if a.z<DZ+1: continue
        for s_ in(-1,1): cyl(deep,a+V((0,s_*2.2,0)),b+V((0,-s_*2.2,0)),.10,seg=6)
    for i in range(3,n-2,2): # dây treo
        p=P[i]
        if p.z>DZ+3:
            for y in(-.7,.7): cyl(rail,(p.x,y,DZ),(p.x,y,p.z),.06,seg=5)
    for i in range(n*2): # đèn hắt dọc thân
        t=i/(n*2);p=f(t)
        if p.z>DZ+1.5 and i%2==0:
            for s in(-1,1): ball(led,(p.x,s*3.3,p.z-1.6),.12,5)
for i,(a,b) in enumerate(SP): arch(a,b,[25,27,24][i])
# ---- đầu rồng: dựng theo ảnh thật cầu Rồng: nhiều lát tôn cắt đứng song song, nối bằng ống ngang
HX,HZ,K,GOC=-7.6,DZ+12.6,.0345,math.radians(5)
def hp(P):
    o=[]
    for p in P: x,z=(p[0]-400)*K,(260-p[1])*K;o.append((HX+x*math.cos(GOC)-z*math.sin(GOC),HZ+x*math.sin(GOC)+z*math.cos(GOC)))
    return o
h1=lambda x,y:hp([(x,y)])[0]
def lat(mt,P,y,th,bev=.05,n=5):
    q=hp(muot(P,n))
    for s in(-1,1): plate(mt,q,s*y,s*(y+th),bev)
def dia(mt,c,r,y,th,n=28,bev=.05):
    x,z=h1(*c)
    for s in(-1,1): plate(mt,[(x+r*K*math.cos(2*pi*k/n),z+r*K*math.sin(2*pi*k/n)) for k in range(n)],s*y,s*(y+th),bev)
S1=1
SAU=[(195,138,1),(238,88,1),(290,99),(331,102,1),(348,80),(380,69),(414,80),(440,130,1),(500,150),(560,240),(640,296),(669,292,1),(668,325),(640,363,1),(628,318,1),(612,340),(606,371),(580,391,1),(571,368,1),(556,362),(530,384,1),(505,410),(470,425),(430,446),(404,476,1),(394,455),(393,430,1),(340,432,1),(330,456),(292,480),(240,486,1),(268,430),(306,392),(352,371,1),(312,387),(262,400),(200,391),(145,360,1),(185,347),(240,345),(296,330),(320,312,1),(272,336),(205,336),(157,315,1),(190,297),(236,292),(286,281),(318,246,1),(280,263),(230,286),(155,288),(108,285,1),(126,258),(196,239),(258,233),(261,205,1),(222,225),(180,238),(122,246),(74,238),(48,200),(56,163),(82,149),(112,149),(140,165),(153,189),(200,186),(257,167,1),(229,153,1),(251,137,1)]
# lát trong: hàm và râu thò ra trước, xuống dưới, tỏa thành lá
TRONG=[(200,140,1),(243,96,1),(330,106,1),(350,84),(382,74),(412,84),(440,132,1),(500,160),(560,246),(648,262),(700,228,1),(722,262),(702,282,1),(718,306),(700,338),(676,352,1),(680,392),(650,420,1),(636,392,1),(628,432),(596,456,1),(588,420,1),(566,462),(528,490,1),(524,452,1),(490,500),(448,522,1),(450,478,1),(408,520),(356,536,1),(370,486,1),(330,520),(268,528,1),(300,474),(340,440),(376,400,1),(312,396),(262,408),(212,404),(168,380,1),(200,362),(246,352),(300,336),(322,318,1),(272,338),(215,340),(176,322,1),(200,302),(240,298),(290,285),(318,250,1),(262,240),(222,240),(150,240),(170,195),(257,170,1),(236,156,1),(254,140,1)]
MAT=[(437,128,1),(412,146),(388,176),(373,210),(373,244),(386,262,1),(339,300,1),(382,312,1),(375,350,1),(438,345,1),(455,397,1),(500,345,1),(530,381,1),(568,331,1),(591,353,1),(618,300,1),(641,316,1),(650,284,1),(688,293,1),(672,274,1),(694,251,1),(662,226),(638,214),(628,222),(614,238),(585,246),(556,250),(538,244,1),(520,196),(492,160),(460,138)]
MUI=[(520,166,1),(540,150),(560,122),(592,104),(618,112),(642,120),(655,146),(652,178),(636,198),(616,194),(606,186,1),(584,196),(562,222),(546,240,1),(532,204)]
MAY=[(449,107,1),(470,118),(500,142),(530,176),(546,212),(544,244),(533,258),(520,250),(524,222),(512,190),(486,158),(463,140)]
TAI=[(280,232,1),(300,206),(330,190),(360,188),(384,196),(374,250,1),(322,242)]
def ong(mt,c,r,y0,y1,n=28,caps=True):
    x,z=h1(*c);R=r*K;tube(mt,[(x,y0,z),(x,y1,z)],R,n,caps,up=V((1,0,0)))
def vien(mt,c,r,y0,w,n=9,k=1.05):
    """vành răng lá ôm quanh ống ngang"""
    x,z=h1(*c);R=r*K*k;m=n*8;vs=[]
    for i in range(m+1):
        a=2*pi*i/m;u=(i%8)/8;t=(1-abs(2*u-1))**.62;vs+=[(x+R*math.cos(a),y0,z+R*math.sin(a)),(x+R*1.02*math.cos(a),y0+w*(.25+.75*t),z+R*1.02*math.sin(a))]
    add(mt,vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(m)],False);add(mt,[(p[0]*.985+x*.015,p[1],p[2]*.985+z*.015) for p in vs],[(2*i+1,2*i+3,2*i+2,2*i) for i in range(m)],False)
YN=4.3;LAT=[YN,2.75,1.0]
for i,y in enumerate(LAT[1:]):
    lat('thep3' if i%2 else 'thep2',TRONG,y,.22);lat('thep2',MUI,y,.24)
lat('thep3',SAU,YN,.24);lat('thep',TAI,YN+.24,.16);lat('thep',MAT,YN+.62,.20);lat('thep',MUI,YN+.40,.26);lat('thep',MAY,YN+.98,.20)
for c,r in [((592,133),28),((632,172),22)]: dia('thep',c,r,YN+.66,.18)
dia('thep',(533,246),12,YN+1.18,.14,18)
for c in [(449,141),(424,153),(402,176),(389,201),(387,228),(551,265),(577,264),(604,267),(628,252),(646,234)]: dia('thep',c,10.5,YN+.82,.17,20,.04)
for c in [(393,267),(424,305),(474,329),(530,317),(580,296),(630,279)]:
    dia('toi',c,10,YN+.823,.004,20,0);x,z=h1(*c)
    for s in(-1,1): tube('thep2',[(x+10.5*K*math.cos(2*pi*k/20),s*(YN+.83),z+10.5*K*math.sin(2*pi*k/20)) for k in range(21)],.035,5)
# mắt: ống tròn nhô ra, tròng trắng hình trái tim phát sáng
dia('thep2',(474,195),31,YN+.82,.66,36,.06);dia('toi',(476,192),25,YN+1.481,.01,30,0)
lat('mat',[(476,215,1),(459,199),(454,182),(463,171),(474,174),(481,181,1),(490,172),(500,177),(500,192),(491,206)],YN+1.492,.05,.02)
# ống ngang nối các lát: mũi, trán, cuộn bờm
for c,r in [((592,133),25),((632,170),19),((384,116),42),((101,197),46),((560,245),12),((650,262),16)]: ong('thep3',c,r,-YN,YN)
for c,r,n,w in [((592,133),25,7,.95),((384,116),42,10,1.05),((101,197),46,11,1.25)]:
    for y in(-YN,-2.75,-1.0,1.22,2.97): vien('thep',c,r,y+.0,w,n)
    for y in(YN,2.75,1.0,-1.22,-2.97): vien('thep2',c,r,y,-w*.9,n,1.08)
# lõi tối và giằng trong
cx,cz=h1(455,260);box('toi',(cx,0,cz),(6.2,7.8,4.6))
for c in [(300,300),(260,365),(350,420),(520,420),(600,330)]: ong('thep3',c,8,-YN,YN,10)
def bz(P,r,mt,y,n=12):
    q=spline(P,n);tube(mt,[(p[0],y(i/(len(q)-1)) if callable(y) else y,p[1]) for i,p in enumerate(q)],r,20,True,None,V((0,1,0)));return q
CO=[([(-25.6,DZ-.6),(-24.9,DZ+3.6),(-21.2,DZ+9.0),(-16.6,DZ+11.3),(-11.4,DZ+12.2)],lambda t,s=s:s*(2.0-.3*t),.74) for s in(-1,1)]+[([(-22.6,DZ-.6),(-21.4,DZ+2.9),(-18.0,DZ+6.9),(-14.1,DZ+8.6),(-9.6,DZ+9.4)],lambda t,s=s:s*(2.9+.1*t),.78) for s in(-1,1)]+[([(-20.2,DZ-.6),(-18.9,DZ+2.6),(-15.5,DZ+5.9),(-11.5,DZ+7.6),(-8,DZ+8.4)],lambda t:0,.80)]
for P,y,r in CO:
    q=bz(P,r,'thep',y);n=len(q)-1
    for t in(.06,.40,.44): # mặt bích, bu lông, đèn pha nhỏ gắn trên cổ ống
        i=int(t*n);a,b=q[i],q[i+1];d=V((b[0]-a[0],0,b[1]-a[1])).normalized();c=V((a[0],y(t),a[1]));tube('thep2',[c-d*.11,c+d*.11],r*1.17,24,True,None,V((0,1,0)));u=V((-d.z,0,d.x))
        for k in range(12): an=2*pi*k/12;p=c+V((0,1,0))*math.cos(an)*r*1.10+u*math.sin(an)*r*1.10;cyl('lancan',p-d*.16,p+d*.16,.045,seg=6)
        if t==.44:
            for an in(.5,1.3,1.9,2.7,-.6): p=c+V((0,1,0))*math.cos(an)*r*1.35*(1 if y(t)>=0 else -1)+u*math.sin(an)*r*1.35;cyl('lancan',c+V((0,1,0))*math.cos(an)*r*(1 if y(t)>=0 else -1)+u*math.sin(an)*r,p,.04,seg=5);cyl('lancan',p-d*.12,p+d*.22,.10,.14,8);ball('led',p+d*.25,.10,8)
# tấm lưới che gáy
for s in(-1,1):
    for k in range(4): plate('thep3',[(-21.6+k*.5,DZ+7.6+.75*k),(-14.6,DZ+10.6+.45*k),(-14.6,DZ+10.75+.45*k),(-23.2+k*.5,DZ+7.9+.75*k)],s*(2.35+.12*k),s*(2.42+.12*k),.01)
# bệ bê tông răng cưa
for y0,y1,k in [(-4.2,-1.5,1),(-1.5,1.5,.8),(1.5,4.2,1)]: plate('betong',[(-29.5,DZ-.2),(-27.6,DZ+2.1*k),(-26.6,DZ+1.2*k),(-25.2,DZ+2.5*k),(-24.0,DZ+1.3*k),(-22.4,DZ+2.2*k),(-19.0,DZ+1.7*k),(-15.4,DZ-.2)],y0+.05,y1-.05,.05)
# ---- bờ xa: phố, nhà cao tầng, vòng quay
bld=[mat('nha%d'%i,c,.7) for i,c in enumerate([(.10,.045,.035),(.075,.03,.028),(.13,.06,.04)])]
wl=[glow('cs%d'%i,c,e) for i,(c,e) in enumerate([((1,.62,.25),3.2),((1,.42,.12),2.4),((1,.80,.5),3.6)])]
FC=[facade('fc%d'%i,random.choice([2.0,2.3,2.6]),random.choice([3.0,3.2]),l,e,(.06,.022,.02),seed=i) for i,(l,e) in enumerate([(.24,1.6),(.36,1.9),(.30,2.2),(.42,1.5)])]
def tower(x,y,w,d,h,sp=3.4):
    m=random.choice(FC);box(m,(x,y,h/2),(w,d,h))
    if random.random()<.4: box(m,(x,y,h+3),(w*.6,d*.7,6));h+=6
    if random.random()<.45: box(random.choice([led,ledr]),(x,y-d/2-.1,h-.4),(w*.6,.2,.5))
    return
    m=random.choice(bld);box(m,(x,y,h/2),(w,d,h))
    nx=max(2,int(w/3.4));nz=int(h/sp)
    for j in range(1,nz):
        for i in range(nx):
            if random.random()<.52: box(random.choice(wl),(x-w/2+(i+.5)*w/nx,y-d/2-.05,j*sp),(w/nx*.5,.1,sp*.42))
    if random.random()<.5: box(random.choice([led,ledr]),(x,y-d/2-.1,h-.4),(w,.2,.5))
for i in range(150):
    x=-900+i*10.5+random.uniform(-4,4);h=random.choice([14,18,24,30,40,52,66,84])*random.uniform(.7,1.2);tower(x,330+random.uniform(0,120),random.uniform(9,17),12,h)
box(bld[1],(0,322,1.2),(2600,30,2.4))
for i in range(150): x=-900+i*12.;ball(led,(x,305,4.6),.42,6)
C=V((-108,300,36));
for r in(30,27): tube(rail,[C+V((r*math.cos(a),0,r*math.sin(a))) for a in [2*pi*k/48 for k in range(49)]],.35,6)
for k in range(24): a=2*pi*k/24;cyl(rail,C,C+V((30*math.cos(a),0,30*math.sin(a))),.13,seg=4);[ball(ledr if k%2 else led,C+V((q*math.cos(a),-.6,q*math.sin(a))),.24 if q<30 else .55,5) for q in(12,16,20,24,27,30)]
hill=mat('nui',(.05,.02,.02),.9)
for k in range(3): pts=[(-1600+i*40,60+55*mnoise.noise(V((i*.13,k*7.1,0)))+45*mnoise.noise(V((i*.05,k*3.3,2)))-k*12) for i in range(82)];plate(hill,[(-1600,-5)]+pts+[(1640,-5)],900-k*120,905-k*120)
water(0,4000,scale=.16,strength=.75,stretch=1.6,rough=.05)
sky(cloud=.5,seed=2,low=(.17,.040,.027),mid=(.026,.0062,.0115),top=(.0055,.0018,.0042))
# ---- ánh sáng
light('SPOT',(HX+15,-11.5,DZ+1.6),9000,(1,.78,.44),.45,(HX+2,-4.6,HZ+1.5),84,.9) # đèn pha chính: chiếu xiên sát mặt tôn, từ dưới lên
light('SPOT',(HX-9,-10.5,DZ+1.2),6000,(1,.56,.21),.6,(HX-3.5,-4.6,HZ+2),80,.9)
light('SPOT',(HX+2,-10.8,DZ+1.2),2600,(1,.58,.22),.6,(HX+1,-4.6,HZ+4),70,.9)
light('AREA',(HX+16,-42,HZ+16),3000,(1,.50,.26),12,(HX,0,HZ))
for y in(-3.4,-1.9,0,1.9,3.4): # đèn đỏ giấu giữa các lát tôn
    light('POINT',(HX+4.0,y,HZ-3.2),170*(.35 if abs(y)>3 else 1),(1,.17,.04),.3);light('POINT',(HX-4,y,HZ-4.0),120,(1,.18,.05),.3);light('POINT',(HX+7.0,y,HZ+3.2),70,(1,.20,.05),.25)
light('SPOT',(16,24,HZ+14),42000,(1,.20,.06),3,(HX,0,HZ+2),70);light('SPOT',(-34,22,HZ+6),26000,(1,.28,.09),3,(HX-3,0,HZ+2),60)
for y in(-3,3): light('SPOT',(-29,y*2.2,DZ+.8),1500,(1,.45,.13),.4,(-19,y*.5,DZ+7),70)
for a,b in SP:
    for t in(.12,.32,.5,.68,.88):
        x=lerp(a,b,t)
        for s in(-1,1): light('SPOT',(x,s*11,DZ+.6),7600,(1,.62,.25),1.2,(x-2,0,DZ+22*(1-(2*t-1)**2)+1),75)
for x in(-25,-128): light('SPOT',(x+12,-16,1.5),2600,(1,.42,.18),1,(x,0,6),80)
light('SUN',(0,0,50),.10,(1,.45,.35),.3,(-30,40,0))
cam=ARG.get('cam','wide')
if cam=='head': camera((20,-44,16),(HX-1.5,0,HZ-.8),44)
else: camera((44,-66,9.5),(-34,0,22.5),30)
go('danang')
_m=h1(652,205);_g=h1(900,60);print('mieng',project((_m[0],0,_m[1])),'goc',project((_g[0],0,_g[1])))
