import sys;sys.path.insert(0,'/tmp/r/s')
from kit import *
random.seed(3)
HAZE.update(col=(.088,.021,.016),d=.0022)
brick=cu('gach',(.36,.27,.205),(.13,.105,.088),.9,dirt=(.022,.019,.016),streak=.95,wash=.7,crev=.8,aod=.9,ps=.55,fine=5,lines=('gach',.62,.21,.022),bump=.6,bd=.045,bev=.05,moss=.7,base=(0,2.0))
stone=cu('da',(.50,.40,.30),(.21,.165,.125),.86,dirt=(.030,.025,.019),streak=.8,wash=.3,crev=.8,aod=.4,ps=.9,fine=7,bump=.5,bd=.03,bev=.035,moss=.8)
pave=cu('san',(.36,.26,.19),(.17,.125,.095),.42,streak=0,crev=.6,aod=.3,ps=.7,fine=4,bump=.35,bd=.02,bev=.0,moss=.25)
yt=cu('ngoiv',(.80,.42,.060),(.46,.20,.030),.34,dirt=(.06,.035,.015),streak=.35,crev=.75,aod=.18,ps=1.3,fine=8,bump=.25,bev=0,coat=.45,moss=.25);gt=cu('ngoix',(.070,.185,.085),(.035,.085,.042),.34,dirt=(.018,.018,.010),streak=.35,crev=.75,aod=.18,ps=1.3,fine=8,bump=.25,bev=0,coat=.45,moss=.25)
ye=cu('bov',(.74,.48,.20),(.36,.21,.09),.6,streak=.6,crev=.7,aod=.2,ps=1.8,fine=9,bump=.4,bev=0,moss=.4);cer=cu('su',(.62,.44,.26),(.25,.24,.17),.5,streak=.4,crev=.8,aod=.2,ps=3,fine=12,bump=.4,bev=0)
red=cu('son',(.50,.034,.020),(.27,.020,.013),.42,dirt=(.05,.012,.008),streak=.5,crev=.7,aod=.3,ps=1.2,fine=9,bump=.2,bev=.02,coat=.25,edge=.35);redd=cu('sond',(.27,.020,.013),(.13,.012,.009),.55,streak=.5,crev=.7,aod=.3,ps=1.2,fine=9,lines=('van',4.,.26,.015),bump=.35,bev=0)
gold=mat('vang',(.86,.48,.11),.36,.75,noise=.25,nscale=6);yel=mat('vv',(.72,.40,.12),.7,noise=.3,nscale=1)
warm=phong('am',(1,.42,.11),.55);warm2=phong('am2',(1,.33,.07),.25);lamp=glow('den',(1,.72,.38),9);lr=longden('ld',(1,.045,.015),(1,.30,.07),2.6);sen=longden('hd',(1,.10,.05),(1,.50,.16),3.0)
dv=cu('dv',(.60,.36,.075),(.30,.16,.035),.5,streak=.6,ps=1.4,fine=9,bump=.3,bev=.02);wd=glow('wd',(1,.36,.09),.10);dark=mat('toi',(.02,.012,.01),.8);leafm=mat('la',(.035,.05,.018),.6,noise=.6,nscale=2);leafm2=mat('la2',(.09,.090,.028),.6,noise=.6,nscale=2);bark=mat('vo',(.09,.055,.04),.9,noise=.4,bump=.8);lily=mat('sen',(.05,.095,.03),.35,noise=.5,nscale=3);pinkf=mat('hoa',(.85,.25,.28),.5)
RZ=lambda x,y,s=0:Matrix.Translation(V((x,y,0)))@Matrix.Rotation(s,4,'Z')
# ===== nền đài chữ U =====
H=6.2
def block(xa,xb,ya,yb,openS=()):
    """khối tường vát chân; openS: lỗ cửa ở mặt trước (y=ya)"""
    b=.55
    cx,cy=(xa+xb)/2,(ya+yb)/2;box(brick,(cx,cy,H/2),(xb-xa+b*2,yb-ya+b*2,H),taper=((xb-xa)/(xb-xa+2*b),(yb-ya)/(yb-ya+2*b)))
    box(stone,(cx,cy,.45),(xb-xa+b*2+.5,yb-ya+b*2+.5,.9));box(stone,(cx,cy,H-.75),(xb-xa+.5,yb-ya+.5,.22));box(stone,(cx,cy,H+.05),(xb-xa+.8,yb-ya+.8,.35))
block(-14.5,14.5,0,11);block(-27,-14.0,-15,11);block(14.0,27,-15,11)
# ba cửa vuông ở giữa
for x,w,h,m in [(0,4.4,4.4,gold),(-7.6,3.2,4.0,red),(7.6,3.2,4.0,red)]:
    y=-.42;box(stone,(x,y,h/2),(w+1.0,.5,h+.5));box(dark,(x,y-.18,h/2),(w,.3,h));box(wd,(x,y-.30,h/2),(w-.1,.08,h-.05))
    light('AREA',(x,y-.75,.3),70 if x==0 else 45,(1,.45,.14),1.2,(x,y-.3,4))
    for s in(-1,1): # cánh cửa mở
        dm=dv if x==0 else red;box(dm,(x+s*w/4,y-.40,h/2),(w/2-.07,.16,h-.1))
        for j in range(8):
            for q in range(4): ball(gold,(x+s*(.32+(w/2-.62)*q/3),y-.50,.42+j*(h-.84)/7),.075,8)
        lathe(gold,(0,0,0),[(.24,0),(.24,.05),(.17,.07),(.17,0)],16,Matrix.Translation(V((x+s*.34,y-.50,h*.46)))@Matrix.Rotation(pi/2,4,'X'))
        for zz in(.10,h*.5,h-.18): box(gold,(x+s*w/4,y-.49,zz),(w/2-.10,.03,.09))
    box(stone,(x,y-.2,h+.75),(w*.8,.35,.7));box(gold,(x,y-.40,h+.75),(w*.7,.08,.5))
# cửa vòm ở mặt trước hai cánh, hướng vào trong
for s in(-1,1):
    for yy in(-9.5,):
        A=[(yy-1.6,0),(yy-1.6,2.6)]+[(yy-1.6*math.cos(pi*k/12),2.6+1.5*math.sin(pi*k/12)) for k in range(1,12)]+[(yy+1.6,2.6),(yy+1.6,0)]
        plate(wd,A,s*13.32,s*13.28,plane='yz');light('POINT',(s*12.7,yy,.7),16,(1,.45,.14),.3);q=[(yy+(p[0]-yy)*1.17,p[1]*1.07) for p in A];tube(stone,[(s*13.35,p[0],p[1]) for p in q],.22,6)
# lan can hoa gạch men trên nền đài
def rail(a,b):
    a,b=V(a),V(b);n=max(2,int((b-a).length/1.1));d=(b-a);ang=math.atan2(d.y,d.x)
    for i in range(n+1):
        p=a.lerp(b,i/n);box(stone,(p.x,p.y,H+.75),(.26,.26,1.15));ball(cer,(p.x,p.y,H+1.42),.15,8)
        if i<n: q=a.lerp(b,(i+.5)/n);M=Matrix.Translation(q)@Matrix.Rotation(ang,4,'Z');box(yt if i%2 else gt,(0,0,H+.62),(.72,.10,.55),M=M);box(stone,(0,0,H+1.02),(1.1,.18,.14),M=M);box(stone,(0,0,H+.28),(1.1,.18,.14),M=M)
rail((-13.6,-.1,0),(13.6,-.1,0))
for s in(-1,1): rail((s*13.9,-.4,0),(s*13.9,-14.9,0));rail((s*14.2,-15.1,0),(s*26.9,-15.1,0));rail((s*27.1,-14.9,0),(s*27.1,10,0))
# ===== Lầu Ngũ Phụng =====
Z1=H+.35
def hall(cx,cy,a,b,h,bay,M=None,lit=True,back=True):
    """tầng cột: nửa rộng a, nửa sâu b, cao h"""
    M=M or Matrix.Identity(4);nx=max(2,round(2*a/bay));ny=max(2,round(2*b/bay))
    for i in range(nx+1):
        for y in(-b,b): x=-a+2*a*i/nx;cyl(red,(cx+x,cy+y,0),(cx+x,cy+y,h),.21,seg=10,M=M);lathe(stone,(cx+x,cy+y,0),[(.36,0),(.36,.12),(.24,.26)],10,M=M);box(gold,(cx+x,cy+y,h-.55),(.56,.56,.10),M=M)
    for j in range(1,ny):
        for x in(-a,a): y=-b+2*b*j/ny;cyl(red,(cx+x,cy+y,0),(cx+x,cy+y,h),.21,seg=10,M=M);lathe(stone,(cx+x,cy+y,0),[(.36,0),(.36,.12),(.24,.26)],10,M=M)
    for y in(-b,b):
        box(red,(cx,cy+y,h-.18),(2*a+.5,.26,.36),M=M);box(gold,(cx,cy+y*1.0-(.14 if y<0 else -.14),h-.18),(2*a+.3,.04,.16),M=M);box(redd,(cx,cy+y,h-.80),(2*a,.10,.40),M=M)
        for i in range(nx): x=-a+2*a*(i+.5)/nx;box(gold,(cx+x,cy+y-(.07 if y<0 else -.07),h-.80),(2*a/nx*.62,.05,.22),M=M)
        box(redd,(cx,cy+y,.62),(2*a,.08,.10),M=M)
        for i in range(int(2*a/.42)): box(redd,(cx-a+.21+i*.42,cy+y,.34),(.07,.07,.55),M=M)
    for x in(-a,a): box(red,(cx+x,cy,h-.18),(.26,2*b+.5,.36),M=M);box(redd,(cx+x,cy,h-.80),(.10,2*b,.40),M=M);box(redd,(cx+x,cy,.62),(.08,2*b,.10),M=M)
    # vách trong: cửa bức bàn son đỏ, ánh đèn lọt qua
    ia,ib=a-1.5,b-1.4
    if ib>.3:
        box(redd,(cx,cy,h/2),(2*ia,2*ib,h),M=M);n=max(2,int(2*ia/1.25))
        for i in range(n): x=-ia+2*ia*(i+.5)/n;[ (box(warm if (i%3!=1) else warm2,(cx+x,cy+y,h*.52),(2*ia/n*.66,.06,h*.56),M=M),box(red,(cx+x,cy+y*1.01,h*.52),(.06,.08,h*.56),M=M),box(red,(cx+x,cy+y*1.01,h*.60),(2*ia/n*.66,.08,.06),M=M),box(red,(cx+x,cy+y*1.01,h*.44),(2*ia/n*.66,.08,.06),M=M)) for y in(-ib-.03,ib+.03)]
        n=max(2,int(2*ib/1.25))
        for i in range(n): y=-ib+2*ib*(i+.5)/n;[ box(warm if i%3!=1 else warm2,(cx+x,cy+y,h*.52),(.06,2*ib/n*.66,h*.56),M=M) for x in(-ia-.03,ia+.03)]
        for j_ in range(max(2,int(2*ib/1.25))):
            n_=max(2,int(2*ib/1.25));y=-ib+2*ib*(j_+.5)/n_
            for sx in(-1,1):
                X=cx+sx*(ia+.07);W_=2*ib/n_*.66
                for q in(-.17,.17): box(red,(X,cy+y+q*W_,h*.52),(.05,.05,h*.56),M=M)
                for q in(.36,.47,.58,.69): box(red,(X,cy+y,h*q),(.05,W_,.05),M=M)
def fly(z,a,b,r,h,m,M,lift=.5,orn=1.,cap=.17):
    roof(m,ye,0,0,z,a,b,h,r,lift,.34,.085,M=M,cap=cap,under=redd,curl=False)
    for sx in(-1,1):
        for sy in(-1,1): tube(cer,[(sx*(a+.0),sy*(b+.0),z+lift+.12),(sx*(a+.28),sy*(b+.28),z+lift+.30),(sx*(a+.36),sy*(b+.36),z+lift+.62),(sx*(a+.18),sy*(b+.18),z+lift+.80)],lambda t:.14*(1-t)+.03,6,M=M)
    for s in(-1,1): rong_nho(cer,(s*(r+.05),0,z+h+.15),.62*orn,s,M=M)
    if orn>1.05: # lưỡng long chầu nhật
        ball(gold,(0,0,z+h+.85),.34,12,M=M)
        for k in range(9): an=pi*k/8;tube(gold,[(math.cos(an)*q,0,z+h+.85+math.sin(an)*q) for q in(.36,.55,.72)],lambda t:.07*(1-t)+.01,5,M=M)
        for s in(-1,1):
            pts=spline([(s*2.9,z+h+.2),(s*2.35,z+h+.85),(s*1.8,z+h+.35),(s*1.2,z+h+.95),(s*.75,z+h+.7)],8);tube(cer,[(p[0],0,p[1]) for p in pts],lambda t:.08+.07*t,7,M=M)
T=lambda x,y,z,r=0:Matrix.Translation(V((x,y,z)))@Matrix.Rotation(r,4,'Z')
h1=3.3
# tầng dưới chạy chữ U, mái chung màu xanh, giữa màu vàng
hall(0,5.2,12.4,3.9,h1,2.75,T(0,0,Z1));hall(0,0,12.2,3.9,h1,2.75,T(20.5,-2.0,Z1,pi/2));hall(0,0,12.2,3.9,h1,2.75,T(-20.5,-2.0,Z1,pi/2))
fly(0,14.2,5.3,11.2,2.1,gt,T(0,5.2,Z1+h1+.02),.5,.0001)
for s_ in(0,1):
    n_=44;P_=lambda x,t:V((x,5.2-5.3*(1-t),Z1+h1+.055+2.1*(t*.55+.45*t**2.2)));add(yt,[P_(lerp(-8.9,8.9,i/20),k/8) for k in range(9) for i in range(21)],[(k*21+i,k*21+i+1,(k+1)*21+i+1,(k+1)*21+i) for k in range(8) for i in range(20)],True) if s_==0 else [tube(yt,[P_(lerp(-8.9,8.9,(i+.5)/n_),k/6*.8)+V((0,0,.05)) for k in range(7)],.098,6) for i in range(n_)]
for s in(-1,1): fly(0,13.6,5.3,10.4,2.1,gt,T(s*20.5,-2.0,Z1+h1+.04,pi/2),.5,.0001)
Z2=Z1+h1+1.25;h2=2.5
def van(M,a,b,h):
    # tầng trên bưng ván son đỏ, nẹp dọc, chỉ chừa vài ô cửa nhỏ như ngoài đời
    box(redd,(0,0,h*.46),(2*a+.05,2*b+.05,h*.92),M=M)
    for y in(-b-.05,b+.05):
        n=max(3,int(2*a/.62))
        for i in range(n+1): box(red,(-a+2*a*i/n,y,h*.47),(.10,.08,h*.90),M=M)
        for z_ in(.10,h*.30,h*.80): box(red,(0,y,z_),(2*a+.1,.10,.12),M=M)
        for x in(-a*.5,a*.5): box(gold,(x,y*1.012,h*.55),(.80,.07,.80),M=M);box(warm,(x,y*1.03,h*.55),(.62,.06,.62),M=M);box(red,(x,y*1.045,h*.55),(.06,.06,.62),M=M);box(red,(x,y*1.045,h*.55),(.62,.06,.06),M=M)
    for x in(-a-.05,a+.05):
        n=max(3,int(2*b/.62))
        for i in range(n+1): box(red,(x,-b+2*b*i/n,h*.47),(.08,.10,h*.90),M=M)
        for z_ in(.10,h*.30,h*.80): box(red,(x,0,z_),(.10,2*b+.1,.12),M=M)
        box(gold,(x*1.012,0,h*.55),(.07,.80,.80),M=M);box(warm,(x*1.03,0,h*.55),(.06,.62,.62),M=M);box(red,(x*1.045,0,h*.55),(.06,.06,.62),M=M);box(red,(x*1.045,0,h*.55),(.06,.62,.06),M=M)
def hoarong(M,z,a,b,r,h,lift,k):
    # rồng mây khảm sành chạy dọc bờ mái, dày ở đầu đao và đầu nóc
    rr=random.Random(int(a*10));L=[]
    for sx in(-1,1):
        for q in range(5): L.append((sx*(r-.15-q*.42),0,z+h+.12,(1.05-.13*q)*k,-sx,0))
        for sy in(-1,1):
            for q in(.42,.55,.67,.78,.88,.97): t=1-q;L.append((sx*lerp(r,a,q),sy*lerp(0,b,q),z+h*(t*.55+.45*t**2.2)+lift*max(0,(q-.55)/.45)**2+.14,(.42+.55*max(0,q-.6)/.4)*k,sx,sy))
    for x,y,z_,s_,dx,dy in L:
        n=math.hypot(dx,dy) or 1;dx/=n;dy/=n
        for w in range(3):
            H_=s_*rr.uniform(.55,1.0);o=(w-1)*.20*s_;pts=spline([(o,-.05),(o+.16*H_,.30*H_),(o-.05*H_,.62*H_),(o+.20*H_,.88*H_),(o+.36*H_,.72*H_)],4)
            tube(cer if w!=1 else ye,[(x+dx*p[0],y+dy*p[0],z_+p[1]) for p in pts],lambda t:(.085-.06*t)*(.6+.5*s_),5,M=M)
def upper(x,y,r,a,b,h,ridge,rh,m,orn,extra=0):
    hall(0,0,a,b,h+extra,1.9,T(x,y,Z2,r));hoarong(T(x,y,Z2+h+extra+.02,r),0,a+1.35,b+1.35,ridge,rh,.5,.95 if orn>.9 else .75)
    if orn<1.05: van(T(x,y,Z2,r),a-.06,b-.06,h+extra)
    fly(0,a+1.35,b+1.35,ridge,rh,m,T(x,y,Z2+h+extra+.02,r),.5,orn)

upper(0,5.2,0,7.4,2.9,h2,6.3,2.3,yt,1.1,.55)          # lầu giữa cao nhất, ngói vàng
for s in(-1,1):
    upper(s*11.6,5.2,0,2.3,2.2,h2,1.5,1.5,gt,.7,-.15)
    upper(s*20.5,5.0,pi/2,2.7,2.3,h2,1.8,1.9,gt,.8,.2)
    upper(s*20.5,-2.2,pi/2,2.6,2.2,h2,1.7,1.8,gt,.7,-.1)
    upper(s*20.5,-10.2,pi/2,3.5,2.9,h2,2.2,2.1,gt,.95,1.15)
for x in(-6,-3,0,3,6): light('POINT',(x,-.2,Z1+2.4),150,(1,.50,.18),.5)
for s in(-1,1):
    for y in(-11.5,-6,-1): light('POINT',(s*15.6,y,Z1+2.4),130,(1,.50,.18),.5)
    for x in(17.5,21,24.5): light('POINT',(s*x,-15.3,Z1+2.4),110,(1,.50,.18),.5)
light('POINT',(0,1.4,Z2+2.7),130,(1,.5,.18),.5)
def lantern(x,y,z,r):
    lathe(lr,(x,y,z),[(r*.35,-r),(r*.85,-r*.6),(r,0),(r*.85,r*.6),(r*.35,r)],12)
    for q in(-1,1): lathe(gold,(x,y,z+q*r),[(.01,-.05),(r*.4,-.05),(r*.4,.05),(.01,.05)],8)
    cyl(gold,(x,y,z-r),(x,y,z-r*2),.03,.08,6);cyl(dark,(x,y,z+r),(x,y,z+r*2),.02,seg=4)
for i in range(9): x=-11+i*2.75;lantern(x,-.1+1.0,Z1+2.35,.33)
for s in(-1,1):
    for i in range(5): lantern(s*(16.9+0),-13+i*2.7,Z1+2.35,.33) if 0 else lantern(s*16.35,-13.2+i*2.75,Z1+2.35,.33)
    for i in range(4): lantern(s*(17.4+i*2.1),-14.5,Z1+2.35,.33)
# ===== sân, cầu Trung Đạo, hồ =====
box(stone,(0,-1.5,-.4),(74,34,.8));box(pave,(0,-20.5,-.15),(13,46,.36));box(stone,(0,-20.5,-.35),(13.8,47,.5))
jn=mat('mach',(.16,.10,.07),.7);dao=mat('dao',(.50,.37,.26),.26,noise=.35,nscale=.6,bump=.12,bscale=3)
box(dao,(0,-20.5,.035),(3.4,46,.02))
for i in range(30): box(jn,(0,-43+i*1.5,.046),(12.4,.05,.02))
for x in(-5.9,-3.8,-1.72,1.72,3.8,5.9): box(jn,(x,-20.5,.047),(.05,46,.02))
for s in(-1,1):
    n=17
    for i in range(n+1):
        y=-19.2-i*1.75;box(stone,(s*6.4,y,.55),(.34,.34,1.15));ball(cer,(s*6.4,y,1.25),.2,8)
        if i<n: box(yt if i%2 else gt,(s*6.4,y-.87,.42),(.12,1.2,.55));box(stone,(s*6.4,y-.87,.82),(.24,1.75,.16));box(stone,(s*6.4,y-.87,.08),(.24,1.75,.14))
    for i in range(0,n+1,2): y=-19.2-i*1.75;lathe(sen,(s*6.4,y,1.5),[(.10,-.12),(.20,.0),(.17,.16),(.05,.26)],8);light('POINT',(s*5.9,y,1.6),26,(1,.42,.15),.2)
    for i in range(26): # hoa đăng thả trên hồ
        x,y=s*random.uniform(8,32),random.uniform(-48,-21);[tube(sen,[(x+math.cos(a)*.08,y+math.sin(a)*.08,-.86),(x+math.cos(a)*.26,y+math.sin(a)*.26,-.72),(x+math.cos(a)*.34,y+math.sin(a)*.34,-.48)],lambda t:.12*math.sin(pi*(t*.85+.1))+.01,5) for a in [2*pi*k/8 for k in range(8)]];ball(lamp,(x,y,-.66),.07,6)
    for i in range(0):
        y=-20-i*5.0;cyl(redd,(s*5.5,y,0),(s*5.5,y,2.6),.07,seg=6);box(redd,(s*5.5,y,2.65),(.7,.08,.08));lantern(s*5.5,y,2.2,.30) if 0 else lantern(s*5.15,y,2.2,.26);light('POINT',(s*5.0,y,1.9),36,(1,.42,.15),.3)
    box(stone,(s*37,-19.2,.0),(60,.8,.9))
    for i in range(95):
        x=s*random.uniform(8,34);y=random.uniform(-46,-21);r=random.uniform(.25,.7);n=14
        if mnoise.noise(V((x*.13,y*.13,5)))<.02: continue
        lathe(lily,(x,y,-.86),[(.02,.0),(r*.8,.02),(r,.06)],n)
        if random.random()<.14: [tube(pinkf,[(x,y,-.7),(x+math.cos(a)*.16,y+math.sin(a)*.16,-.5),(x+math.cos(a)*.20,y+math.sin(a)*.2,-.25)],lambda t:.075*math.sin(pi*(t*.9+.05))+.01,5) for a in [2*pi*k/7 for k in range(7)]]
def tree(x,y,z,h,r,n=300,seed=0,lean=0):
    rnd=random.Random(seed);tube(bark,[(x,y,z),(x+lean*.4,y,z+h*.35),(x+lean,y,z+h*.62)],lambda t:.04*h*(1-.55*t),8)
    cl=[(lean+rnd.gauss(0,.5)*r,rnd.gauss(0,.4)*r,h*.74+rnd.gauss(0,.22)*r) for _ in range(12)]
    for c in cl: tube(bark,[(x+lean*.9,y,z+h*.52),(x+lerp(lean,c[0],.6),y+c[1]*.6,z+c[2]*.92),(x+c[0],y+c[1],z+c[2])],lambda t:.016*h*(1-t)+.02,5)
    for i in range(n*5):
        c=rnd.choice(cl);d=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,.65))).normalized()*r*.44*rnd.random()**.33;p=V((x+c[0],y+c[1],z+c[2]))+d;a=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized();b=a.cross(V((.3,.2,1))).normalized();s=rnd.uniform(.05,.09)*r;add(rnd.choice([leafm,leafm2]),[p-a*s,p+b*s*.45,p+a*s,p-b*s*.45],[(0,1,2,3)])
for s in(-1,1):
    for i in range(7): tree(s*(33+i*6.5),random.uniform(-10,6),0,random.uniform(9,14),random.uniform(3.6,4.8),260,seed=i+(50 if s>0 else 0))
    for i in range(5): tree(s*(8+i*9),24+random.uniform(0,6),0,random.uniform(11,15),4.4,160,seed=80+i+(50 if s>0 else 0))
water(-.9,700,scale=.8,strength=.25,stretch=2.0,rough=.05)
sky(cloud=.5,seed=13,low=(.15,.036,.024),mid=(.028,.0064,.0115))
for x in(-12.4,-10.2,-4.1,4.1,10.2,12.4): light('SPOT',(x,-1.7,.15),965,(1,.56,.20),.2,(x,-.3,6.5),78,.9)
for s in(-1,1):
    for x in(16.0,19.0,22.0,25.0): light('SPOT',(s*x,-17.1,.2),988,(1,.56,.20),.2,(s*x,-15.4,6.5),78,.9)
    for y in(-12.6,-6.4,-3): light('SPOT',(s*12.0,y,.2),690,(1,.52,.18),.2,(s*13.7,y,6.5),78,.9)
    for x in(17,20.5,24): light('SPOT',(s*x,-16.4,H+1.0),690,(1,.58,.22),.15,(s*x,-13.5,Z1+5.5),84,.9);light('SPOT',(s*x,-15.4,Z2-.35),299,(1,.58,.22),.12,(s*x,-13,Z2+4.6),88,.9)
for x in(-9,-5.4,-1.8,1.8,5.4,9): light('SPOT',(x,-1.4,H+1.0),758,(1,.60,.22),.15,(x,1.2,Z1+5.6),84,.9);light('SPOT',(x,.4,Z2-.30),345,(1,.62,.24),.12,(x,3.2,Z2+4.4),88,.9)
light('AREA',(0,-26,30),3000,(1,.52,.28),14,(0,3,12));light('AREA',(-30,-34,20),1500,(1,.42,.2),8,(-18,-6,11));light('SUN',(0,0,50),.05,(1,.45,.4),.3,(20,30,0))
camera((-7.5,-60,3.7),(.4,0,9.3),32)
go('hue')
