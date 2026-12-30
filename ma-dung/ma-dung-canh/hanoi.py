import sys;sys.path.insert(0,'/tmp/r/s')
from kit import *
random.seed(11)
HAZE.update(col=(.085,.020,.016),d=.0026)
st=cu('gach',(.56,.42,.27),(.24,.17,.115),.88,dirt=(.030,.024,.017),streak=.85,wash=.35,crev=.8,aod=.45,ps=1.1,fine=7,bump=.55,bd=.03,bev=.035,moss=.8,base=(1.2,3.2))
st2=cu('gach2',(.62,.48,.31),(.27,.19,.13),.86,dirt=(.030,.022,.016),streak=.75,crev=.8,aod=.3,ps=1.6,fine=9,bump=.5,bd=.025,bev=.03,moss=.9)
tile=cu('ngoi',(.27,.13,.075),(.085,.06,.045),.8,streak=.4,moss=.8,ps=2.2,fine=11,bump=.5,bev=.0,aod=.15)
ins=mat('trong',(.08,.05,.035),.9);insg=glow('trongs',(1,.46,.14),.8)
redw=cu('do',(.62,.050,.026),(.34,.022,.014),.45,streak=.45,ps=1.5,bev=.02,bump=.2);redd=cu('do2',(.36,.026,.016),(.18,.014,.010),.5,streak=.5,ps=1.5,bev=0)
leafm=mat('la',(.040,.052,.018),.6,noise=.6,nscale=2);leafm2=mat('la2',(.075,.070,.022),.6,noise=.6,nscale=2)
bark=mat('vo',(.09,.055,.04),.9,noise=.4,bump=.8);grass=mat('co',(.05,.055,.018),.9,noise=.6,nscale=3,bump=1,bscale=7);rock=mat('dab',(.16,.12,.10),.9,noise=.5,bump=1,bscale=3)
yel=mat('v',(.72,.40,.12),.8,noise=.3)
warm=glow('am',(1,.56,.2),3.4);warm2=glow('am2',(1,.4,.12),1.6);lamp=glow('den',(1,.76,.45),14);redl=glow('dl',(1,.08,.02),4)
dark=mat('toi',(.02,.012,.01),.8);gold=mat('kim',(.85,.5,.12),.3,.8)
# ===== THÁP RÙA =====
def ogee(w,h,hs,n=9,rnd=False):
    """vòm nhọn: rộng w, cao h, chân thẳng tới hs"""
    P=[(-w/2,0),(-w/2,hs)]
    if rnd: P+=[(-w/2*math.cos(pi*k/14),hs+(h-hs)*math.sin(pi*k/14)) for k in range(1,14)]
    else:
        L=[(-w/2*(1-t)**.0*(math.cos(t*pi/2)**.62),hs+(h-hs)*(t**1.0*.82+.18*t**5)) for t in [k/n for k in range(1,n)]];P+=L+[(0,h)]+[(-x,z) for x,z in L[::-1]]
    return P+[(w/2,hs),(w/2,0)]
def wall(m,L,H,th,ops,M):
    """tường dài L cao H với các ô cửa ops [(x, đường viền)]; ghép bằng dải cột đứng"""
    xs=sorted(set([-L/2,L/2]+[round(x+p[0],4) for x,P in ops for p in P]))
    def top(x):
        for cx,P in ops:
            q=x-cx;a=[p for p in P]
            for i in range(1,len(a)-2):
                if a[i][0]<=q<=a[i+1][0] and a[i+1][0]-a[i][0]>1e-6: return lerp(a[i][1],a[i+1][1],(q-a[i][0])/(a[i+1][0]-a[i][0]))
        return None
    for a,b in zip(xs,xs[1:]):
        if b-a<1e-4: continue
        e=1e-5;ta,tb=top(a+e),top(b-e);z0,z1=(0,0) if ta is None else (ta,tb)
        add(m,[(a,0,z0),(b,0,z1),(b,0,H),(a,0,H),(a,th,z0),(b,th,z1),(b,th,H),(a,th,H)],[(0,1,2,3),(5,4,7,6),(0,4,5,1),(3,2,6,7)]+([(0,3,7,4)] if a==-L/2 else [])+([(1,5,6,2)] if b==L/2 else []),False,M)
    for cx,P in ops: # má cửa
        P=[(cx+p[0],p[1]) for p in P];n=len(P);add(m,[(p[0],0,p[1]) for p in P]+[(p[0],th,p[1]) for p in P],[(i,n+i,n+i+1,i+1) for i in range(n-1)],False,M)
        q=[(cx+(p[0]-cx)*1.16,p[1]*1.0+(.10 if i not in(0,n-1) else 0)) for i,p in enumerate(P)];tube(st2,[(p[0],-.03,p[1]) for p in q],.055,5,M=M)
def tier(z,L,B,H,th,ol,ob):
    for ang,ln,dp,op in [(0,L,B,ol),(pi,L,B,ol),(pi/2,B-2*th+.02,L,ob),(-pi/2,B-2*th+.02,L,ob)]:
        M=Matrix.Translation(V((0,0,z)))@Matrix.Rotation(ang,4,'Z')@Matrix.Translation(V((0,-dp/2,0)));wall(st,ln,H,th,op,M)
def cornice(z,L,B,k=1.):
    for i,(d,h,o) in enumerate([(.10,.14,0),(.24,.12,.14),(.40,.16,.26),(.28,.10,.42)]): box(st2 if i%2 else st,(0,0,z+(o+h/2)*k),(L+2*d*k,B+2*d*k,h*k))
    for sx in(-1,1):
        for sy in(-1,1):
            x,y=sx*(L/2+.30*k),sy*(B/2+.30*k);tube(st2,[(x,y,z+.5*k),(x+sx*.10*k,y+sy*.1*k,z+.78*k),(x+sx*.30*k,y+sy*.3*k,z+1.0*k)],lambda t:.13*k*(1-t*.8),6)
def khung(z,x,w,h,L_,M): # khung chữ nhật đắp nổi quanh vòm
    for a in(-w/2,w/2): box(st2,(x+a,-.07,z+h/2),(.13,.16,h),M=M)
    box(st2,(x,-.07,z+h),(w+.13,.16,.13),M=M);box(st2,(x,-.09,z+.05),(w+.2,.2,.10),M=M)
def tru(z,x,w,h,M): box(st,(x,-.10,z+h/2),(w,.22,h),M=M);box(st2,(x,-.13,z+h-.10),(w+.10,.28,.16),M=M);box(st2,(x,-.13,z+.14),(w+.10,.28,.28),M=M)
def mat4(L,B): return [(Matrix.Rotation(a,4,'Z')@Matrix.Translation(V((0,-d/2,0))),l) for a,d,l in [(0,B,L),(pi,B,L),(pi/2,L,B),(-pi/2,L,B)]]
def lancan(z,L,B,h=.62): # tường hoa: con tiện thấp, trụ vuông có nắp
    box(st,(0,0,z+.05),(L,B,.10))
    for M,l in mat4(L,B):
        n=max(2,round(l/1.75))
        for i in range(n+1):
            if i==n: continue # trụ góc chỉ đặt một lần
            x=-l/2+l*i/n;box(st,(x,0,z+h*.55),(.30,.30,h*1.1),M=M);box(st2,(x,0,z+h*1.14),(.42,.42,.10),M=M)
            if i<n:
                for q in range(6): lathe(st2,(x+l/n*(q+1)/7,0,z+.12),[(.05,0),(.085,.10),(.045,.22),(.075,.34)],7,M)
        box(st,(0,0,z+h*.86),(l,.20,.14),M=M);box(st,(0,0,z+.10),(l,.22,.12),M=M)
# tỉ lệ theo ảnh thật: hai tầng dưới gần bằng nhau, tầng ba và lầu nhỏ thu hẳn lại
L1,B1,H1=6.6,4.9,2.72;L2,B2,H2=6.0,4.4,2.12
z0=1.0
box(st2,(0,0,z0),(8.6,6.8,.55));box(st,(0,0,z0+.36),(7.6,5.9,.35));z=z0+.52
A=ogee(1.50,2.02,.98,rnd=False);As=ogee(.86,1.86,1.02);tier(z,L1,B1,H1,.55,[(-2.05,As),(0,A),(2.05,As)],[(-1.05,As),(1.05,As)])
for k,(M,l) in enumerate(mat4(L1,B1)):
    if k<2: [khung(z,x,w,2.30,l,M) for x,w in[(-2.05,1.22),(0,1.92),(2.05,1.22)]];[tru(z,x,.42,H1,M) for x in(-3.06,-1.20,1.20,3.06)]
    else: [khung(z,x,1.24,2.30,l,M) for x in(-1.05,1.05)];[tru(z,x,.40,H1,M) for x in(-2.20,0,2.20)]
for d,h,o in [(.16,.13,0),(.34,.12,.13),(.46,.10,.25)]: box(st2 if d<.3 else st,(0,0,z+H1+o+h/2),(L1+2*d,B1+2*d,h))
box(st,(0,0,z+1.4),(2.2,1.2,2.8));zz=z+H1+.34;lancan(zz,L1+.62,B1+.62)
A2=ogee(1.14,1.62,.86);As2=ogee(.66,1.48,.84);tier(zz,L2,B2,H2,.45,[(-1.86,As2),(0,A2),(1.86,As2)],[(-.95,As2),(.95,As2)])
for k,(M,l) in enumerate(mat4(L2,B2)):
    if k<2: [khung(zz,x,w,1.84,l,M) for x,w in[(-1.86,.98),(0,1.52),(1.86,.98)]];[tru(zz,x,.38,H2,M) for x in(-2.78,-1.06,1.06,2.78)]
    else: [khung(zz,x,1.0,1.84,l,M) for x in(-.95,.95)];[tru(zz,x,.36,H2,M) for x in(-1.98,0,1.98)]
for d,h,o in [(.14,.12,0),(.30,.11,.12),(.42,.09,.23)]: box(st2 if d<.25 else st,(0,0,zz+H2+o+h/2),(L2+2*d,B2+2*d,h))
box(st,(0,0,zz+1.0),(1.8,.9,2.0));z3=zz+H2+.31;lancan(z3,L2+.5,B2+.5,.60)
L3,B3,H3=3.45,2.55,1.50 # tầng ba: tường đặc, trụ đắp, mái hắt ngói; trên cùng lầu nhỏ, mái cong đủ đôi rồng chầu
box(st,(0,0,z3+H3/2),(L3,B3,H3))
for M,l in mat4(L3,B3):
    n=5 if l>3 else 4
    for i in range(n+1): tru(z3,-l/2+.1+(l-.2)*i/n,.20,H3,M)
C_=ogee(.62,1.14,.66,rnd=True);box(ins,(0,-B3/2-.02,z3+.55),(.60,.08,1.05));tube(st2,[(p[0],-B3/2-.10,z3+p[1]) for p in C_],.07,6)
roof(tile,st2,0,0,z3+H3-.02,L3/2+.34,B3/2+.34,.42,L3/2-.25,.10,.17,.05,cap=.07,curl=False)
z4=z3+H3+.34;L4,B4,H4=2.75,1.85,.86;box(st,(0,0,z4+H4/2),(L4,B4,H4))
for M,l in mat4(L4,B4): [tru(z4,x,.18,H4,M) for x in(-l/2+.08,l/2-.08)];khung(z4+.04,0,l*.56,.62,l,M)
lathe(st2,(0,0,0),[(.22,0),(.27,.05),(.22,.1)],16,Matrix.Translation(V((0,-B4/2-.03,z4+.42)))@Matrix.Rotation(pi/2,4,'X'));lathe(ins,(0,0,0),[(.001,.05),(.21,.05)],16,Matrix.Translation(V((0,-B4/2-.03,z4+.42)))@Matrix.Rotation(pi/2,4,'X'))
zr=z4+H4-.02;roof(tile,st2,0,0,zr,L4/2+.42,B4/2+.42,.74,.78,.34,.17,.05,cap=.10)
def rongdap(s): # rồng đắp vữa bò trên nóc, uốn khúc, có vây
    P=spline([(s*1.02,zr+.78),(s*.98,zr+1.22),(s*.74,zr+1.02),(s*.52,zr+1.32),(s*.30,zr+1.14)],9);n=len(P);tube(st2,[(p[0],0,p[1]) for p in P],lambda t:.05+.075*math.sin(pi*min(1,t*.8+.1)),8)
    for i in range(1,n-1,2): a,b=P[i],P[i+1];cyl(st2,(a[0],0,a[1]+.06),(a[0]+s*.07,0,a[1]+.24),.045,.008,5)
    ball(st2,(s*.27,0,zr+1.20),.12,8);[cyl(st2,(s*.24,q*.05,zr+1.26),(s*.44,q*.12,zr+1.48),.03,.006,5) for q in(-1,1)]
for s in(-1,1):
    rongdap(s)
    for y in(-1,1): # đầu đao: rồng nhỏ vểnh ở góc mái
        x0,y0=s*(L4/2+.40),y*(B4/2+.40);u=V((s,y*.7,0)).normalized();Q=[V((x0,y0,zr+.36))+u*a+V((0,0,b)) for a,b in[(0,0),(.16,.12),(.20,.36),(.06,.52),(.14,.70)]];tube(st2,spline([tuple(q) for q in Q],5),lambda t:.10*(1-t)+.025,7)
        for q in Q[1:4]: cyl(st2,q,q+u*.20+V((0,0,.08)),.045,.008,5)
lathe(st2,(0,0,zr+.72),[(.20,0),(.24,.10),(.12,.22),(.17,.36),(.20,.50),(.12,.64),(.03,.80)],12)
for k in range(5): a=pi*(k+.5)/5;cyl(st2,(math.cos(a)*.14,0,zr+1.24+math.sin(a)*.1),(math.cos(a)*.34,0,zr+1.24+math.sin(a)*.30),.04,.006,5)
for x,y in[(2.45,-1.65),(-2.6,1.4)]: # bụi cây dại mọc trên sân tầng
    for q in range(260): d=V((random.gauss(0,.22),random.gauss(0,.22),abs(random.gauss(0,.24))));p=V((x,y,z3+.25))+d;a=V((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();b=a.cross(V((.3,.2,1))).normalized();add(random.choice([leafm,leafm2]),[p-a*.05,p+b*.025,p+a*.05,p-b*.025],[(0,1,2,3)])
for k,(M,l) in enumerate(mat4(L1,B1)[:1]): # dây leo bám góc tường
    for q in range(900): x=random.choice([-3.1,3.0,1.15])+random.gauss(0,.16);h=random.random()**1.6*2.6;p=M@V((x+math.sin(h*3)*.1,-.24-random.random()*.05,z+h));a=V((random.gauss(0,1),0,random.gauss(0,1))).normalized();add(leafm if q%3 else leafm2,[p-a*.045,p+V((a.z,-.3,-a.x))*.03,p+a*.045,p-V((a.z,.3,-a.x))*.03],[(0,1,2,3)])
# gò cỏ
vs=[];fs=[];n=48;m=14
for i in range(m+1):
    r=i/m
    for k in range(n): a=2*pi*k/n;R=1+.10*mnoise.noise(V((math.cos(a)*1.6,math.sin(a)*1.6,3)));vs.append((math.cos(a)*11.0*R*r,math.sin(a)*5.9*R*r,1.12*(1-r**5)-.25+.12*mnoise.noise(V((math.cos(a)*r*5,math.sin(a)*r*5,1)))*(1-r)))
for i in range(m):
    for k in range(n): q=(k+1)%n;fs.append((i*n+k,(i+1)*n+k,(i+1)*n+q,i*n+q))
add(grass,vs,fs,True)
for i in range(3800):
    a=random.uniform(0,2*pi);r=random.uniform(.40,.985);x,y=math.cos(a)*10.8*r,math.sin(a)*5.7*r
    if abs(x)<4.3 and abs(y)<3.4: continue
    h=random.uniform(.12,.34);b=random.uniform(-.1,.1);zg=1.12*(1-r**5)-.25;add(random.choice([leafm2,grass]),[(x-.025,y,zg),(x+.025,y,zg),(x+b,y+b*.5,zg+h)],[(0,1,2)])
for i in range(60): a=2*pi*i/60+random.uniform(-.03,.03);ball(rock,(math.cos(a)*10.7,math.sin(a)*5.75,-.02),random.uniform(.22,.5),8,.6)
def tree(x,y,z,h,r,n=300,seed=0,lean=0,sc=1):
    rnd=random.Random(seed);tube(bark,[(x,y,z),(x+lean*.4,y,z+h*.35),(x+lean,y,z+h*.62)],lambda t:.045*h*(1-.55*t),8)
    cl=[(lean+rnd.gauss(0,.5)*r,rnd.gauss(0,.4)*r,h*.74+rnd.gauss(0,.24)*r) for _ in range(11)]
    for c in cl: tube(bark,[(x+lean*.9,y,z+h*.52),(x+lerp(lean,c[0],.6),y+c[1]*.6,z+c[2]*.92),(x+c[0],y+c[1],z+c[2])],lambda t:.018*h*(1-t)+.02,5)
    for i in range(n*5):
        c=rnd.choice(cl);d=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,.65))).normalized()*r*.44*rnd.random()**.33;p=V((x+c[0],y+c[1],z+c[2]))+d;a=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized();b=a.cross(V((.3,.2,1))).normalized();s=rnd.uniform(.05,.09)*r*sc;add(rnd.choice([leafm,leafm2]),[p-a*s,p+b*s*.45,p+a*s,p-b*s*.45],[(0,1,2,3)])
tree(-6.3,1.6,.8,4.6,1.5,220,seed=3,lean=-.5);tree(6.6,1.9,.8,3.6,1.2,180,seed=4,lean=.4)
# ===== CẦU THÊ HÚC, đền Ngọc Sơn (bên phải, xa hơn) =====
BY=30;x0,x1=17,41;ar=lambda x:1.2+1.9*(1-((x-(x0+x1)/2)/((x1-x0)/2))**2)
pt=[(lerp(x0,x1,i/40),ar(lerp(x0,x1,i/40))) for i in range(41)]
for w in(-1.3,1.3):
    tube(redw,[(x,BY+w,z) for x,z in pt],.15,6);tube(redw,[(x,BY+w,z+1.12) for x,z in pt],.09,6);tube(redw,[(x,BY+w,z+.62) for x,z in pt],.05,5)
    for i in range(0,41,2):
        x,zq=pt[i];cyl(redw,(x,BY+w,zq),(x,BY+w,zq+1.3),.085,seg=8);ball(gold,(x,BY+w,zq+1.36),.11,8)
        if i<40: a,b=pt[i],pt[i+2];cyl(redw,(a[0],BY+w,a[1]+.15),(b[0],BY+w,b[1]+1.0),.035,seg=5);cyl(redw,(a[0],BY+w,a[1]+1.0),(b[0],BY+w,b[1]+.15),.035,seg=5)
for i in range(40): a,b=pt[i],pt[i+1];add(redd,[(a[0],BY-1.3,a[1]),(b[0],BY-1.3,b[1]),(b[0],BY+1.3,b[1]),(a[0],BY+1.3,a[1])],[(0,1,2,3)])
for i in range(2,40,3):
    x,zq=pt[i]
    for w in(-1,1): cyl(redw,(x,BY+w*1.9,-1.5),(x,BY+w*1.15,zq+.05),.15,seg=8)
    cyl(redw,(x,BY-1.4,zq-.25),(x,BY+1.4,zq-.25),.10,seg=6)
for i in range(6): x=lerp(x0+2,x1-2,i/5);light('POINT',(x,BY-3.2,1.0),120,(1,.42,.16),.6)
for i in range(1,40,4): x,zq=pt[i];ball(redl,(x,BY-1.45,zq+.75),.2,8,1.1)
# đền: lầu Đắc Nguyệt
gx=46;box(grass,(gx+14,BY+3,.3),(34,16,2.0));box(rock,(gx+12,BY-5,.1),(34,1.2,1.7))
box(yel,(gx,BY,3.0),(5.2,4.2,3.6));plate(insg,[(p[0]+gx-1.0,p[1]+1.3) for p in ogee(1.8,2.8,1.8,rnd=True)],BY-2.2,BY-2.12);roof(tile,st2,gx,BY,4.7,3.6,3.1,1.3,1.8,.6,.3,.07);box(yel,(gx,BY,6.6),(3.2,2.8,1.8))
for q in(-.8,.8): lathe(insg,(0,0,0),[(.001,0),(.42,0)],16,Matrix.Translation(V((gx+q,BY-1.45,6.7)))@Matrix.Rotation(pi/2,4,'X'))
roof(tile,st2,gx,BY,7.5,2.5,2.1,1.3,1.2,.6,.3,.07);light('POINT',(gx-1,BY-6,3.5),420,(1,.52,.22),1)
for i in range(9): tree(gx+3+i*3.4,BY+random.uniform(1,7),1.2,random.uniform(9,14),random.uniform(3.4,4.6),260,seed=20+i,lean=random.uniform(-1.5,.6))
tree(x0-2.5,BY+3,1.0,10,3.2,260,seed=41,lean=1.6)
# ===== bờ hồ xa: cây, đèn, phố =====
BK=74
box(rock,(0,BK-4,.2),(320,1,1.5));box(grass,(0,BK+20,.4),(320,48,1))
for i in range(40): x=-118+i*6.1+random.uniform(-1.6,1.6);tree(x,BK+random.uniform(0,6),.8,random.uniform(8,15),random.uniform(3.2,5),170,seed=100+i,sc=1.25)
for i in range(46): x=-120+i*5.3;cyl(dark,(x,BK-3,.8),(x,BK-3,4.4),.07,seg=5);ball(lamp,(x,BK-3,4.6),.24,8)
for i in range(12): light('POINT',(-110+i*20,BK-5,4),5200,(1,.60,.28),1)
bl=[mat('nh%d'%i,c,.8) for i,c in enumerate([(.16,.08,.05),(.12,.05,.04),(.20,.11,.06)])]
FC=[facade('fh%d'%i,random.choice([1.25,1.4,1.6]),2.7,l*.8,e*.6,(.075,.035,.030),seed=i) for i,(l,e) in enumerate([(.30,1.9),(.42,2.2),(.24,1.7),(.50,1.6)])]
for i in range(66):
    x=-160+i*4.9;h=random.choice([9,10,11,13,14,16,20])*random.uniform(.9,1.15);w=random.uniform(4.5,7.5);y=BK+24+random.uniform(0,16);box(random.choice(FC),(x,y,h/2),(w,8,h))
    if random.random()<.3: box(random.choice(FC),(x,y,h+1.2),(w*.5,5,2.4))
    if random.random()<.12: box(random.choice([warm,redl]),(x,y-4.1,h-.5),(w*.7,.15,.35))
for i in range(0):
    x=-150+i*5.9;h=random.choice([9,11,13,16,19,24])*random.uniform(.9,1.2);w=random.uniform(4.5,7);y=BK+24+random.uniform(0,16);box(random.choice(bl),(x,y,h/2),(w,8,h))
    for j in range(1,int(h/3.1)):
        for q in range(int(w/1.7)):
            if random.random()<.45: box(random.choice([warm,warm2,warm2]),(x-w/2+(q+.6)*1.7,y-4.05,j*3.1),(.9,.1,1.3))
water(0,900,scale=.55,strength=.5,stretch=2.2,rough=.05)
sky(cloud=.5,seed=9,low=(.15,.036,.025),mid=(.028,.0066,.012))
# đèn hắt chân tháp: từng chùm nhỏ sát tường như ảnh thật, sáng dưới tối dần lên
for x in(-3.06,-1.20,1.20,3.06): light('SPOT',(x,-B1/2-.75,z+.05),357,(1,.50,.14),.10,(x,-B1/2+.1,z+3.2),74,.8)
for x in(-2.78,-1.06,1.06,2.78): light('SPOT',(x,-B2/2-.42,zz+.25),176,(1,.50,.14),.07,(x,-B2/2+.1,zz+2.6),80,.8)
for x in(-1.4,-.5,.5,1.4): light('SPOT',(x,-B3/2-.45,z3+.25),102,(1,.52,.16),.06,(x,-B3/2,z3+2.2),84,.8)
for x in(-1.0,0,1.0): light('SPOT',(x,-B3/2-.62,z3+H3+.18),88,(1,.54,.18),.06,(x,-.6,zr+1),90,.8)
for y in(-1.9,0,1.9):
    light('SPOT',(-L1/2-.75,y,z+.05),272,(1,.46,.13),.10,(-L1/2+.1,y,z+3.2),74,.8);light('SPOT',(-L2/2-.42,y*.9,zz+.25),149,(1,.46,.13),.07,(-L2/2+.1,y*.9,zz+2.6),80,.8)
light('SPOT',(-L3/2-.45,0,z3+.25),136,(1,.5,.15),.06,(-L3/2,0,z3+2.4),100,.8)
for x in(-2.05,0,2.05): light('POINT',(x,-1.2,z+.5),88,(1,.40,.12),.15);light('POINT',(x*.9,-1.0,zz+.5),44,(1,.40,.12),.12)
for x,y in[(-7.5,-4.6),(-3,-5.4),(3,-5.4),(8,-3.6)]: light('POINT',(x,y,1.5),75,(1,.62,.26),.25)
for x,y,h in[(-6.3,-1.2,1.3),(6.6,-.8,1.2)]: light('SPOT',(x,y,h),420,(1,.60,.26),.3,(x,2.2,4.6),70)
light('SPOT',(-13,-15,3),4200,(1,.62,.34),1.5,(0,0,6.5),44,.9)
light('AREA',(-16,-12,7),160,(1,.5,.3),8,(0,0,5));light('SUN',(0,0,50),.05,(1,.45,.4),.3,(20,30,0))
camera((-7.5,-25,2.6),(4.6,4,6.0),30)
go('hanoi')
