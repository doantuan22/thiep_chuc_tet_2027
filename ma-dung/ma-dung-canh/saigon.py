import sys;sys.path.insert(0,'/tmp/r/s')
from kit import *
random.seed(21)
HAZE.update(col=(.105,.026,.019),d=.00125)
cream=cu('kem',(.68,.44,.27),(.46,.28,.17),.82,dirt=(.060,.040,.026),streak=.75,wash=.25,crev=.65,aod=.5,ps=.7,fine=6,lines=('gach',1.25,.42,.012),bump=.4,bd=.03,bev=.05)
cream2=cu('kem2',(.74,.57,.39),(.46,.34,.22),.8,dirt=(.060,.042,.028),streak=.7,crev=.7,aod=.35,ps=1.0,fine=8,bump=.35,bd=.02,bev=.045)
tile=cu('ngoi',(.46,.150,.080),(.22,.090,.055),.75,dirt=(.03,.02,.014),streak=.35,crev=.7,aod=.2,ps=1.5,fine=9,bump=.4,bev=0,moss=.4);ridge=cu('bo',(.46,.22,.14),(.22,.12,.085),.75,streak=.6,ps=1.4,bev=0)
ledw=glow('ledw',(1,.80,.50),4.2)
road=mat('duong',(.030,.022,.022),.16,noise=.4,nscale=.35,bump=.10,bscale=2.5,spec=.7);curb=mat('le',(.34,.26,.20),.7,noise=.3)
paint=mat('vach',(.65,.52,.38),.5);dark=mat('toi',(.02,.012,.012),.6);met=mat('sat',(.12,.07,.06),.4,.6);gold=mat('kim',(.9,.54,.14),.3,.8)
warm=glow('am',(1,.50,.16),1.6);warm2=phong('am2',(1,.46,.15),.62,o=1.8);lamp=glow('den',(1,.76,.42),16);lr=longden('ld',(1,.045,.015),(1,.30,.07),3.4);white=glow('mat',(1,.84,.60),1.25);blue=mat('xanh',(.05,.20,.26),.4);letter=mat('chu',(.60,.035,.02),.4,emit=1.1,ecol=(1,.12,.04));led=glow('led',(1,.62,.22),7);ledr=glow('ledr',(1,.14,.05),6)
leafm=mat('la',(.05,.075,.022),.6,noise=.6,nscale=2);leafm2=mat('la2',(.09,.085,.028),.6,noise=.6,nscale=2);bark=mat('vo',(.09,.055,.04),.9,noise=.4)
# ===== CHỢ BẾN THÀNH =====
def arcpl(cx,w,hs,n=16): return [(cx-w/2,0),(cx-w/2,hs)]+[(cx-w/2*math.cos(pi*k/n),hs+w/2*math.sin(pi*k/n)) for k in range(1,n)]+[(cx+w/2,hs),(cx+w/2,0)]
def wallarch(m,xa,xb,H,y0,y1,cx,w,hs):
    P=arcpl(cx,w,hs);box(m,((xa+cx-w/2)/2,(y0+y1)/2,H/2),(cx-w/2-xa,y1-y0,H));box(m,((xb+cx+w/2)/2,(y0+y1)/2,H/2),(xb-cx-w/2,y1-y0,H))
    for a,b in zip(P[1:-2],P[2:-1]): add(m,[(a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y0,H),(a[0],y0,H),(a[0],y1,a[1]),(b[0],y1,b[1]),(b[0],y1,H),(a[0],y1,H)],[(0,1,2,3),(5,4,7,6),(0,4,5,1),(3,2,6,7)])
wallarch(cream,-6.6,6.6,9.3,-1.2,5.5,0,5.6,3.1)
for r,d in [(1.0,.0),(1.07,.12)]: q=[(p[0]*r*1.06,p[1]*1.0+(.18*r if i not in(0,1,17,18) else 0)) for i,p in enumerate(arcpl(0,5.6,3.1))];tube(cream2,[(p[0],-1.28-d*.3,p[1]) for p in q],.17,7)
box(cream2,(0,2.2,.02),(13,8,.3))
for z,h,d in [(6.55,.22,.22),(8.55,.20,.18),(9.35,.34,.40)]: box(cream2,(0,2.1,z),(13.2+2*d,7+2*d,h))
for s in(-1,1): # trụ đắp nổi và khối bậc hai bên
    for x in(3.55,5.0,6.35): box(cream2,(s*x,-1.3,3.2),(.42,.28,6.4));box(cream,(s*x,-1.34,6.15),(.56,.32,.22))
    box(cream,(s*8.4,1.9,3.9),(3.6,5.6,7.8));box(cream2,(s*8.4,1.9,7.85),(4.0,6.0,.28));box(cream,(s*8.2,1.9,8.3),(3.0,5.2,.7))
    for x in(7.6,9.2): box(cream2,(s*x,-.98,4.0),(1.0,.12,4.6));box(warm2,(s*x,-1.06,4.5),(.66,.06,3.0));[box(cream,(s*x,-1.11,3.3+q*.6),(.7,.06,.08)) for q in range(5)]
    for x in(4.3,5.7): box(warm2,(s*x,-1.24,4.2),(.7,.08,2.0));[box(cream,(s*x,-1.3,3.5+q*.5),(.74,.05,.07)) for q in range(4)]
for s in(-1,1): # dải đèn trắng dọc trụ cổng như ngoài đời
    for x,h_ in[(3.55,8.3),(6.35,8.3)]:
        for q in(-.16,0,.16): box(ledw,(s*x+q,-1.50,h_/2+.35),(.055,.05,h_-.9))
# lòng cửa: sáng ấm, sạp hàng
box(warm2,(0,5.3,3),(5.4,.1,6));box(cream2,(0,2,6.2),(5.6,6,.1))
for i in range(5):
    x=-2.0+i*1.0;box(random.choice([tile,ridge,cream2]),(x,3.4+.3*(i%2),.8),(.8,.6,1.4));[ball(random.choice([warm,lr,gold]),(x+random.uniform(-.35,.35),3.1,1.6+random.uniform(0,.5)),.13,6) for _ in range(6)]
# chữ
import glob
fnt=[f for f in glob.glob('/tmp/test/f/*.ttf') if 'iet' in f];fb=[f for f in fnt if '700' in f or 'Bold' in f] or fnt
c=bpy.data.curves.new('t','FONT');c.body='CHỢ BẾN THÀNH';c.font=bpy.data.fonts.load(sorted(fb)[-1]);c.size=1.32;c.extrude=.10;c.align_x='CENTER';c.space_character=1.10;o=bpy.data.objects.new('t',c);o.rotation_euler=(pi/2,0,0);o.location=(-.22,-1.45,9.72);S.collection.objects.link(o);c.materials.append(bpy.data.materials[letter]);print(fb)
# tháp đồng hồ
box(cream,(0,2.4,11.6),(7.0,6.4,4.4));box(cream2,(0,2.4,11.2),(7.4,6.8,.3)) if 0 else None
for z,h,w in [(13.75,.32,7.7),(14.1,.3,7.2)]: box(cream2,(0,2.4,z),(w,w-.6,h))
box(cream,(0,2.4,16.7),(5.9,5.9,5.2))
for sx in(-1,1):
    for sy in(-1,1): box(cream2,(sx*2.75,2.4+sy*2.75,16.7),(.75,.75,5.2))
for z,h,w in [(19.15,.24,6.6),(19.5,.3,7.1)]: box(cream2,(0,2.4,z),(w,w,h))
box(cream,(0,2.4,20.3),(5.0,5.0,1.5))
for a in(0,pi/2,-pi/2):
    M=Matrix.Translation(V((0,2.4,0)))@Matrix.Rotation(a,4,'Z')
    for i in range(5): box(warm2,((i-2)*.82,-2.52,20.3),(.46,.08,.95),M=M)
    F=M@Matrix.Translation(V((0,-2.98,16.75)))@Matrix.Rotation(pi/2,4,'X')
    lathe(cream2,(0,0,0),[(2.12,0),(2.12,.22),(1.9,.30),(1.86,.10)],40,F);lathe(blue,(0,0,0),[(1.32,.10),(1.88,.10)],40,F);lathe(white,(0,0,0),[(.001,.12),(1.34,.12)],40,F)
    for k in range(12): an=2*pi*k/12;box(white,(1.62*math.cos(an),1.62*math.sin(an),.14),(.30,.09,.05),an,M=F)
    [box(dark,(-math.sin(q)*l*.42,math.cos(q)*l*.42,z),(w_,l,.05),q,M=F) for q,l,w_,z in [(.5236,1.32,.11,.20),(.043,.92,.17,.22)]]  # 11 giờ 55, sắp giao thừa;lathe(dark,(0,0,0),[(.001,.26),(.15,.26),(.15,.1)],12,F)
for a in(0,pi/2,pi,-pi/2): # trần mái hắt sáng, con sơn đỡ mái
    M=Matrix.Translation(V((0,2.4,0)))@Matrix.Rotation(a,4,'Z');box(ledw,(0,-3.02,20.98),(5.6,.06,.06),M=M)
    for i in range(9): x=(i-4)*.72;plate(cream2,[(-2.5,20.1),(-2.5,20.95),(-4.2,20.95),(-4.2,20.82),(-3.0,20.6)],x-.09,x+.09,.02,M=M,plane='yz')
    light('AREA',tuple(M@V((0,-3.3,20.25))),60,(1,.78,.46),3.0,tuple(M@V((0,-3.7,21.2))))
roof(tile,ridge,0,2.4,21.0,4.9,4.9,1.9,.45,.42,.30,.085,cap=.16,curl=True,under=cream2);cyl(ridge,(0,2.4,22.8),(0,2.4,23.6),.26,.14,8);ball(gold,(0,2.4,23.75),.22,10);cyl(gold,(0,2.4,23.9),(0,2.4,26.8),.06,.02,6)
# hai cánh thấp, mái ngói: dãy vòm có viền đèn, biển hiệu sáng, cửa cuốn sắt
bien=[mat('bien%d'%i,c,.4,emit=e,ecol=ec) for i,(c,e,ec) in enumerate([((.6,.05,.03),1.1,(1,.13,.04)),((.7,.45,.1),1.0,(1,.55,.14)),((.75,.6,.4),1.15,(1,.76,.44)),((.55,.12,.04),1.0,(1,.28,.06))])];cuon=cu('cuon',(.24,.19,.15),(.12,.09,.07),.5,lines=('van',6.,.11,.012),streak=.6,bump=.5,bev=0)
rb=random.Random(5)
for s in(-1,1):
    x0=10.3;BW=3.05
    box(cream,(s*26.5,6.2,2.7),(32.4,6,5.4))
    for i in range(10):
        q=s*(x0+(i+.5)*BW);wallarch(cream,q-BW/2,q+BW/2,5.3,.55,1.1,q,2.45,2.55);box(cream2,(s*(x0+i*BW),.48,2.65),(.46,.24,5.3));box(cream2,(s*(x0+i*BW),.44,.35),(.60,.34,.7));box(cream2,(s*(x0+i*BW),.44,2.62),(.58,.34,.14))
        P=arcpl(q,2.45,2.55)[1:-1];tube(ledw,[(q+(p[0]-q)*1.055,.50,2.55+(p[1]-2.55)*1.055) for p in P],.030,5);tube(cream2,[(q+(p[0]-q)*1.13,.52,2.55+(p[1]-2.55)*1.13) for p in P],.09,6)
        k=rb.random();y=1.25
        if i in(3,8): # lối vào chợ: sạp hàng bên trong
            box(warm2,(q,3.0,1.8),(2.4,.1,3.6));light('POINT',(q,1.9,2.6),42,(1,.62,.28),.3)
            for z_ in(.55,1.25,1.95): box(met,(q,2.4,z_),(2.3,.5,.05));[box(rb.choice([lr,gold,bien[2],bien[1],leafm2,ridge]),(q-1.05+u*.21,2.25,z_+.16),(.17,.25,rb.uniform(.16,.34))) for u in range(11)]
        else:
            box(cuon,(q,y,1.25),(2.4,.08,2.5));box(rb.choice(bien),(q,y-.14,1.95),(2.2,.08,1.05));box(met,(q,y-.10,1.95),(2.32,.08,1.17))
            for u in range(rb.randint(2,4)): box(bien[2] if u else dark,(q+rb.uniform(-.3,.3),y-.19,2.22-u*.24),(rb.uniform(.7,1.6),.02,.09))
        box(cuon,(q,1.28,3.15),(2.4,.08,1.3));[box(met,(q+(u-3)*.32,1.2,3.1),(.035,.04,1.2)) for u in range(7)]
    for z_,h_,d_ in[(5.38,.18,.55),(5.58,.14,.70)]: box(cream2,(s*26.0,3.4+.0,z_),(32.2+d_,6.2+d_,h_))
    for i in range(33): box(cream2,(s*(10.4+i*.96),.26,5.22),(.16,.42,.20))
    roof(tile,ridge,s*26,5,5.66,16.9,5.4,1.9,13.6,.12,.34,.085,cap=.14,curl=False);roof(tile,ridge,s*26,6.5,7.9,13.8,2.4,1.2,12.1,.1,.34,.085,cap=.12,curl=False)
    for i in range(3): roof(tile,ridge,s*(15+i*10),2.2,6.35,1.5,1.3,.75,.7,.08,.30,.07,cap=.10,curl=False);box(warm2,(s*(15+i*10),1.35,6.1),(1.9,.1,.5))
# ===== đường, xe, vệt đèn =====
box(road,(0,-60,-.15),(700,130,.3));box(curb,(0,-3.2,.02),(90,5.2,.36));
for i in range(26): box(paint,(-62+i*5,-17.5,.012),(2.4,.16,.012))
for i in range(12): box(paint,(-5.5+i*1.0,-9.5,.012),(.5,3.2,.012))
def person_bike(x,y,d,seed):
    r=random.Random(seed);M=Matrix.Translation(V((x,y,0)))@Matrix.Rotation(0 if d>0 else pi,4,'Z');bc=mat('xe%d'%seed,r.choice([(.45,.03,.02),(.05,.05,.07),(.6,.5,.4),(.08,.10,.16)]),.3,coat=.5);sh=mat('ao%d'%seed,r.choice([(.55,.10,.06),(.6,.42,.2),(.2,.14,.16),(.65,.5,.38)]),.8);skin=mat('da%d'%seed,(.45,.25,.16),.6)
    for q in(-.62,.62): lathe(dark,(0,0,0),[(.30,-.06),(.30,.06),(.20,.06),(.20,-.06),(.30,-.06)],16,M@Matrix.Translation(V((q,0,.30)))@Matrix.Rotation(pi/2,4,'X'))
    tube(bc,[(-.75,0,.62),(-.3,0,.70),(.1,0,.48),(.45,0,.55),(.58,0,.95)],lambda t:.15-.05*t,8,M=M);box(dark,(-.3,0,.80),(.72,.25,.10),M=M);cyl(met,(.62,0,.32),(.52,0,1.0),.035,seg=5,M=M);cyl(dark,(.50,-.3,1.02),(.50,.3,1.02),.025,seg=5,M=M);ball(lamp,(.68,0,.86),.075,8,M=M);ball(ledr,(-.80,0,.68),.06,6,M=M)
    for q in ([-.22] if r.random()<.5 else [-.10,-.48]):
        tube(sh,[(q,0,.88),(q+.03,0,1.15),(q+.08,0,1.38)],lambda t:.17-.03*t,8,M=M);ball(r.choice([bc,sh,dark]),(q+.12,0,1.62),.155,10,M=M);ball(skin,(q+.16,0,1.58),.12,8,M=M)
        for w in(-1,1): tube(sh,[(q+.06,w*.17,1.32),(q+.25,w*.24,1.08),(q+.58,w*.25,1.05)],.045,5,M=M);tube(dark,[(q,w*.1,.88),(q+.32,w*.15,.74),(q+.28,w*.14,.38)],.065,6,M=M)
    light('SPOT',tuple(M@V((.75,0,.86))),60,(1,.75,.45),.05,tuple(M@V((5,0,0))),50)
for i,(x,y,d) in enumerate([(-13.5,-13.2,1),(-9.8,-14.6,1),(-17.5,-15.2,1),(9.5,-12.8,1),(13.6,-14.4,1),(-3.6,-20.5,-1),(6.4,-21.8,-1),(-21,-12.6,1)][:0]): person_bike(x,y,d,i)
def xemay(x,y,rt,seed): # xe máy dựng chân chống, dáng xe số
    rr=random.Random(seed);M=Matrix.Translation(V((x,y,.18)))@Matrix.Rotation(rt,4,'Z')@Matrix.Rotation(.10,4,'X');bc=XM[seed%len(XM)]
    for q in(-.60,.62):
        lathe(dark,(0,0,0),[(.23,-.045),(.29,-.045),(.31,0),(.29,.045),(.23,.045),(.23,-.045)],20,M@Matrix.Translation(V((q,0,.30)))@Matrix.Rotation(pi/2,4,'X'));lathe(met,(0,0,0),[(.215,-.02),(.235,-.02),(.235,.02),(.215,.02),(.215,-.02)],18,M@Matrix.Translation(V((q,0,.30)))@Matrix.Rotation(pi/2,4,'X'))
        for k in range(5): a=2*pi*k/5;cyl(met,M@V((q,0,.30)),M@V((q+.22*math.cos(a),0,.30+.22*math.sin(a))),.014,seg=4)
        tube(bc,[(q+.36*math.cos(a),0,.30+.36*math.sin(a)) for a in [pi*(.15+.7*k/8) for k in range(9)]],.05,6,M=M)
    tube(bc,spline([(-.86,0,.68),(-.55,0,.66),(-.22,0,.58),(.04,0,.40),(.24,0,.40),(.42,0,.66),(.50,0,.92)],4),lambda t:.115-.03*math.sin(pi*t),9,M=M);tube(dark,spline([(-.74,0,.80),(-.45,0,.82),(-.10,0,.76),(.02,0,.70)],4),lambda t:.105*math.sin(pi*(.12+.8*t))+.03,8,M=M,flat=.55)
    cyl(met,M@V((.62,.05,.30)),M@V((.50,.05,.92)),.024,seg=6);cyl(met,M@V((.62,-.05,.30)),M@V((.50,-.05,.92)),.024,seg=6);tube(met,[(.42,-.33,1.04),(.47,-.14,1.02),(.50,0,.98),(.47,.14,1.02),(.42,.33,1.04)],.017,5,M=M);tube(met,[(-.1,.13,.30),(-.45,.15,.28),(-.82,.16,.36)],lambda t:.03+.025*t,7,M=M);box(met,(-.05,0,.30),(.36,.22,.26),M=M)
    ball(bc,(.55,0,.90),.10,8,M=M);ball(lamp if seed%7==0 else met,(.62,0,.90),.055,8,M=M);ball(ledr if seed%5==0 else bien[0],(-.90,0,.66),.045,6,M=M)
    for w in(-1,1): cyl(met,M@V((.44,w*.26,1.04)),M@V((.40,w*.34,1.24)),.008,seg=3);ball(met,(.40,w*.35,1.27),.05,6,M=M)
XM=[mat('xm%d'%i,c,.28,coat=.6) for i,c in enumerate([(.42,.025,.018),(.045,.045,.055),(.55,.50,.44),(.06,.08,.14),(.30,.18,.05),(.16,.02,.02)])]
xr=random.Random(31)
for i in range(46):
    x=-36+i*1.02
    if abs(x)<3.4: continue
    xemay(x+xr.uniform(-.12,.12),-1.95+xr.uniform(-.15,.15)-(.9 if abs(x)<10.4 else 0),-pi/2+xr.uniform(-.18,.18)+(pi if xr.random()<.2 else 0),i)
def nguoi(x,y,rt,seed,h=1.64): # người đứng, đi trước cổng chợ: chỉ là bóng dáng, tỉ lệ người thật
    rr=random.Random(seed);M=Matrix.Translation(V((x,y,.18 if y>-5.5 else 0)))@Matrix.Rotation(rt,4,'Z')@Matrix.Scale(h/1.64,4);a,b=rr.choice(AO),rr.choice(QU);st=rr.uniform(.02,.20)
    for w in(-1,1): tube(b,[(w*.075,0,.86),(w*.085,w*st*.55-.01,.48),(w*.085,w*st+.03,.07)],lambda t:.085-.035*t,8,M=M);box(dark,(w*.085,w*st-.02,.035),(.09,.24,.07),M=M);tube(a,[(w*.165,0,1.36),(w*.215,-w*st*.35,1.12),(w*.20,-w*st*.7-.05,.90)],lambda t:.050-.018*t,7,M=M);ball(da_,(w*.20,-w*st*.7-.06,.86),.036,6,M=M)
    tube(a,[(0,0,.80),(0,0,.98),(0,0,1.18),(0,0,1.33),(0,0,1.41)],lambda t:[.135,.125,.150,.150,.07][min(4,int(t*4+.5))],12,M=M,flat=.68);cyl(da_,M@V((0,0,1.38)),M@V((0,-.01,1.48)),.045,seg=8);ball(da_,(0,-.012,1.545),.088,10,1.22,M=M);ball(toc,(0,.018,1.575),.094,10,1.1,M=M)
    if seed%4==0: lathe(non,(0,0,0),[(.24,1.60),(.13,1.70),(.01,1.80)],18,M)
    if seed%3==1: box(rr.choice(AO),(.27,-.02,.70),(.05,.22,.28),M=M)
AO=[mat('ao%d'%i,c,.85) for i,c in enumerate([(.30,.06,.04),(.42,.30,.18),(.07,.07,.09),(.20,.12,.08),(.48,.42,.34)])];QU=[mat('qu%d'%i,c,.85) for i,c in enumerate([(.035,.035,.05),(.09,.07,.06),(.05,.045,.04)])];da_=mat('da_',(.40,.22,.14),.6);toc=mat('toc',(.012,.009,.008),.5);non=mat('non',(.58,.44,.26),.8,noise=.2,nscale=9)
for i,(x,y,rt) in enumerate([(-1.7,-2.6,.3),(-1.1,-2.9,3.4),(1.4,-3.3,2.9),(.3,.4,3.1),(-.8,1.6,.2),(2.0,-1.9,1.2),(-4.6,-5.0,1.5),(-5.3,-5.1,1.7),(5.4,-4.9,-1.4),(9.0,-5.2,-1.6),(13.8,-4.6,-1.5),(-12.4,-4.9,1.5),(20.3,-.4,.4)]): nguoi(x,y,rt,i,1.55+.17*((i*37)%10)/10)
for x in range(-40,41): # rào chắn thấp dọc vỉa hè
    if abs(x)>6: cyl(met,(x*1.0,-6.0,.1),(x*1.0,-6.0,.95),.028,seg=5)
for z_ in(.55,.95):
    for s in(-1,1): cyl(met,(s*6.5,-6.0,z_),(s*40,-6.0,z_),.026,seg=5)
trail=[glow('vet%d'%i,c,e) for i,(c,e) in enumerate([((1,.62,.25),1.7),((1,.10,.03),1.8),((1,.40,.12),1.3)])]
for i in range(24): # vệt đèn xe phơi sáng lâu
    y=random.uniform(-22,-11);z=random.uniform(.45,1.05);far=y<-16.5;m=trail[1] if far and random.random()<.7 else trail[random.choice([0,0,2])];a=random.uniform(-95,-20);L=random.uniform(30,110);tube(m,[(a+L*t,y+.5*math.sin(t*3+i)+(6*(max(0,abs(a+L*t)-26)/50)**2),z+.05*math.sin(t*9+i)) for t in [k/16 for k in range(17)]],lambda t:.022*math.sin(pi*(t*.98+.01))**.4,5)
for i in range(9): # cột đèn đường, băng đèn Tết
    x=-44+i*11
    if abs(x)<2: continue
    cyl(met,(x,-5.4,0),(x,-5.4,8.6),.10,.07,8);tube(met,[(x,-5.4,8.6),(x,-6.2,9.3),(x,-7.6,9.4)],.06,6);box(lamp,(x,-7.8,9.33),(.28,.8,.08));light('SPOT',(x,-7.8,9.2),420,(1,.66,.32),.3,(x,-9,0),110)
    for q in range(2): z=6.4-q*1.15;lathe(lr,(x-.55,-5.4,z),[(.12,-.40),(.34,-.24),(.40,0),(.34,.24),(.12,.40)],12);cyl(gold,(x-.55,-5.4,z-.4),(x-.55,-5.4,z-.75),.03,.07,5)
    box(met,(x-.35,-5.4,7.05),(.8,.05,.05))
def tree(x,y,z,h,r,n=300,seed=0,lean=0,top=.74):
    rnd=random.Random(seed);tube(bark,[(x,y,z),(x+lean*.4,y,z+h*.35),(x+lean,y,z+h*.62)],lambda t:.03*h*(1-.55*t),8)
    cl=[(lean+rnd.gauss(0,.5)*r,rnd.gauss(0,.4)*r,h*top+rnd.gauss(0,.22)*r) for _ in range(12)]
    for c in cl: tube(bark,[(x+lean*.9,y,z+h*.52),(x+c[0],y+c[1],z+c[2])],lambda t:.014*h*(1-t)+.02,5)
    for i in range(n*5):
        c=rnd.choice(cl);d=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,.65))).normalized()*r*.44*rnd.random()**.33;p=V((x+c[0],y+c[1],z+c[2]))+d;a=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized();b=a.cross(V((.3,.2,1))).normalized();s=rnd.uniform(.05,.09)*r;add(rnd.choice([leafm,leafm2]),[p-a*s,p+b*s*.45,p+a*s,p-b*s*.45],[(0,1,2,3)])
for i,x in enumerate((-38,-27.5,-16.5,16.5,27.5,38)): tree(x,-4.2,.2,8.0 if abs(x)>20 else 6.4,2.3 if abs(x)>20 else 1.7,620,seed=i)
# ===== BITEXCO (262 m): hai mảng kính ôm nhau, mảng trước vươn lên thành đỉnh vát, mảng sau dừng ở sân trực thăng =====
ledt=glow('ledt',(1,.50,.14),1.5);ledu=glow('ledu',(1,.20,.06),2.0);fl=facade('fl',1.2,2.2,.36,1.5,(.05,.02,.02),line=.10,seed=2)
mat('kinh',(.040,.028,.036),.13,.0,spec=1.,coat=.8,emit=.020,ecol=(1,.30,.26));mat('nep',(.42,.33,.29),.36,.6,emit=.012,ecol=(1,.42,.30))
for n_,c_,e_ in[('sg0',(1,.80,.52),1.35),('sg1',(1,.68,.36),.72),('sg2',(1,.50,.22),.30)]: glow(n_,c_,e_)
for i_ in range(5): mat('mu%d'%i_,(.45,.36,.30),.4,.3,emit=.05+.095*i_,ecol=(1,.80,.55))
glow('song',(1,.86,.64),4.2);mat('dia',(.36,.25,.19),.5,.3)
def noi(L,t): # nội suy trơn theo mốc (t, giá trị)
    for i,(a,b) in enumerate(zip(L,L[1:])):
        if t<=b[0]:
            m0=(L[i+1][1]-L[max(0,i-1)][1])/(L[i+1][0]-L[max(0,i-1)][0]);j=min(len(L)-1,i+2);m1=(L[j][1]-L[i][1])/(L[j][0]-L[i][0]);h=b[0]-a[0];u=(t-a[0])/h
            return (2*u**3-3*u*u+1)*a[1]+(u**3-2*u*u+u)*h*m0+(-2*u**3+3*u*u)*b[1]+(u**3-u*u)*h*m1
    return L[-1][1]
def bitexco(cx,cy,k,rot):
    M=Matrix.Translation(V((cx,cy,0)))@Matrix(((1,0,-.105,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)))@Matrix.Rotation(rot,4,'Z')@Matrix.Scale(k,4);rr=random.Random(81);HT=262;TS=.728
    XL=[(0,-26),(.25,-26.6),(.5,-26.3),(.73,-25.2),(.88,-24),(1,-22.6)];XS=[(0,15),(.3,16),(.55,13.5),(.73,7.6),(.86,-.6),(.95,-7.6),(1,-12.6)];XR=[(0,31),(.15,30.6),(.35,28),(.52,25.2),(.64,24.4),(.735,25.4)];DA=[(0,21),(.3,21),(.55,18.5),(.75,14.8),(.9,10.5),(1,7.2)]
    def f(u): return (1-abs(1-u/.55)**2.5)**(1/2.5) if u<.55 else 1-.36*((u-.55)/.45)**2
    def truoc(u,t): # mảng trước: u 0 (mép trái) .. 1 (sống)
        a,b,d=noi(XL,t),noi(XS,t),noi(DA,t);return V((lerp(a,b,u),-d*f(u),0))
    def sau(u,t): # mảng sau: từ sống vòng sang phải ra sau lưng
        c=noi(XS,min(t,.62))-9;R_=noi(XR,t);d=noi(DA,t)*.50;a=-pi/2+pi*u;e=.62;return V((c+(R_-c)*abs(math.cos(a))**e,d*math.copysign(abs(math.sin(a))**e,math.sin(a))*(1 if a<0 else 1.5),0))
    def z_(t,u): return HT*t-(HT*.062*(1-u)**.95)*max(0,(t-.78)/.22)**1.7 # đỉnh dốc: cao ở sống, thấp dần về mép trái
    NF=66
    def vo(fn,NP,t1,crown,lat=False):
        for i in range(int(NF*t1)):
            t0_,t1_=i/NF,min(t1,(i+1)/NF);tm=lerp(t0_,t1_,.34);on=0;P=[[fn(j/NP,t)+V((0,0,z_(t,1-j/NP if lat else j/NP))) for j in range(NP+1)] for t in(t0_,tm,t1_)]
            gian=i in(27,28) # tầng kỹ thuật tối
            pl=.0 if gian else rr.choice([.05,.10,.16,.22,.22,.55]);kind='sg0'
            for j in range(NP):
                a,b=P[1][j],P[1][j+1];n=(b-a).cross(V((0,0,1))).normalized()
                if on<=0 and rr.random()<pl*.24: on=rr.choice([1,2,3,3,4,5,6,8,11]);kind=rr.choice(['sg0','sg1','sg1','sg2','sg2'])
                g=kind if on>0 else 'kinh';on-=1
                if crown and t0_>.80:
                    q=(t0_-.80)/.20*(1.15-.55*abs(j/NP-.35)*1.6);g='mu%d'%max(0,min(4,int(q*5+rr.uniform(-.5,.5))))
                A_,B__=(P[2][j],P[2][j+1])
                if g[0]=='s' and g!='song': # ô đèn: phần trên tầng sáng, phần dưới là kính tối
                    add('kinh',[a,b,a.lerp(A_,.99).lerp(b.lerp(B__,.99),1),a.lerp(A_,.99)],[(0,1,2,3)],True,M);h0,h1_=.30,.92;add(g,[a.lerp(A_,h0)+n*.05,b.lerp(B__,h0)+n*.05,b.lerp(B__,h1_)+n*.05,a.lerp(A_,h1_)+n*.05],[(0,1,2,3)],True,M)
                else: add(g,[a,b,B__,A_],[(0,1,2,3)],True,M)
                o=n*.42;c,d=P[0][j],P[0][j+1];nm='nep' if not(crown and t0_>.80) else 'kinh' # gờ sàn từng tầng nhô ra
                add(nm,[c+o,d+o,b+o,a+o,a,b,c,d],[(0,1,2,3),(3,2,5,4),(6,7,1,0)],False,M)
                if j%4==0 and not(crown and t0_>.80): add('nep',[a+n*.02,a+n*.22,P[2][j]+n*.22,P[2][j]+n*.02],[(0,1,2,3)],False,M)
    vo(truoc,120,1.0,True)
    vo(lambda u,t:(lambda p:V((p.x,-p.y*.8,0)))(truoc(1-u,t)),40,1.0,True,True)
    vo(sau,100,TS,False)
    T_=[i/90 for i in range(91)];S_=[truoc(1,t)+V((0,0,z_(t,1))) for t in T_];B_=[V((p.x,truoc(1,t).y*-.8,p.z)) for p,t in zip(S_,T_)] # mặt cắt sau sống
    add('nep',S_+B_,[(i,i+1,92+i,91+i) for i in range(90)],True,M)
    tube('song',[p+V((.12,-.25,0)) for p in S_[5:]],.21,6,M=M);TP=[truoc(j/40,1)+V((0,0,z_(1,j/40))) for j in range(41)];tube('mu4',TP,.30,5,M=M);tube('mu3',[truoc(0,t)+V((-.1,0,z_(t,0))) for t in T_[70:]],.16,5,M=M)
    TB=[sau(j/40,TS)+V((0,0,HT*TS)) for j in range(41)];add('nep',TB+[V((noi(XS,TS)-14,0,HT*TS))],[(j,j+1,41) for j in range(40)],False,M)
    # sân trực thăng: đĩa mỏng, bụng vát có nan, tay đỡ ăn vào thân
    c=V((26.5,1.0,191.5));R=15.4
    lathe('dia',c,[(5.5,-6.8),(8.2,-4.4),(12.2,-2.2),(R,-.55),(R+.1,.15),(R-.3,.3),(.1,.3)],64,M)
    for j in range(28): a=2*pi*j/28;tube('nep',[c+V((q*math.cos(a),q*math.sin(a),h_)) for q,h_ in[(6,-6.7),(8.2,-4.62),(12.2,-2.4),(R,-.7)]],.13,4,M=M)
    for q,h_ in[(10.2,-3.45),(R+.05,-.25)]: tube('nep',[c+V((q*math.cos(2*pi*j/64),q*math.sin(2*pi*j/64),h_)) for j in range(65)],.22,5,M=M)
    lathe('dia',c+V((-5.5,0,0)),[(3.5,-15),(6.2,-10.5),(8.6,-6.2),(8.6,-5)],32,M)
    for j in range(40): a=2*pi*j/40;cyl('nep',M@(c+V(((R+.9)*math.cos(a),(R+.9)*math.sin(a),0))),M@(c+V((R*math.cos(a),R*math.sin(a),0))),.05,seg=3) if 0 else None
    for j in range(12): a=2*pi*(j+.5)/12;ball('song' if j%3 else ledr,c+V((R*math.cos(a),R*math.sin(a),.45)),.30,6,M=M)
    ball(ledr,S_[-1]+V((0,0,.8)),.5,6,M=M)
    W=lambda p:tuple(M@V(p))
    light('SPOT',W((-46,-80,18)),30000,(1,.66,.44),3,W((-4,0,120)),62,.9);light('SPOT',W((85,-60,18)),20000,(1,.52,.32),3,W((16,0,130)),62,.9);light('SPOT',W((26,-34,150)),6500,(1,.70,.46),1,W((24,0,190)),70,.9)
bitexco(-66 if ARG.get('doc') else -82,190,.60,math.radians(27))
# ===== LANDMARK 81 (461 m): bó ống vuông cao thấp so le, hẹp dần, trên cùng là tháp ăng ten vuông sáng đỏ =====
for n_,c_,e_ in[('ld0',(1,.80,.52),1.45),('ld1',(1,.68,.36),.80),('ld2',(1,.50,.22),.34),('chamd',(1,.17,.055),3.4),('chamv',(1,.56,.16),2.6),('dai',(1,.78,.50),1.25),('dai2',(1,.70,.40),.62),('an0',(1,.20,.075),1.7),('an1',(1,.075,.030),1.15),('an2',(1,.42,.20),2.5)]: glow(n_,c_,e_)
def landmark(cx,cy,k,rot):
    M=Matrix.Translation(V((cx,cy,0)))@Matrix.Rotation(rot,4,'Z')@Matrix.Scale(k,4);rr=random.Random(81);T_=4.7;C_=2.15
    def ong(x,y,wx,wy,h,z0=0,led=None): # một ống vuông: kính, gờ tầng, nẹp đứng, ô đèn; led: (từ cao độ, kiểu)
        box('kinh',(x,y,(z0+h)/2),(wx,wy,h-z0),M=M)
        for ax,n in[((1,0),(0,-1)),((0,1),(1,0)),((0,-1),(-1,0))]:
            L=wx if ax[0] else wy;D=(wy if ax[0] else wx)/2;nc=max(2,round(L/C_));cw=L/nc;P=lambda u,z,o:V((x+ax[0]*u+n[0]*(D+o),y+ax[1]*u+n[1]*(D+o),z));Q=lambda mt,u0,u1,za,zb,o:add(mt,[P(u0,za,o),P(u1,za,o),P(u1,zb,o),P(u0,zb,o)],[(0,1,2,3)],False,M)
            for i in range(int((h-z0)/T_)): # gờ tầng và ô sáng
                za=h-(i+1)*T_;Q('nep',-L/2,L/2,za,za+.75,.10);ky=(i%17==9)
                if ky: Q('kinh',-L/2,L/2,za,za+T_,.14);continue
                p=.55 if i<2 else rr.choice([.04,.08,.12,.20,.30]);on=0
                for j in range(nc):
                    if on<=0 and rr.random()<p*.6: on=rr.choice([1,1,2,2,3,4]);kd=rr.choice(['ld0','ld0','ld1','ld1','ld2'])
                    if on>0: Q(kd,-L/2+j*cw+.18,-L/2+(j+1)*cw-.18,za+1.5,za+T_-.45,.06)
                    on-=1
            for j in range(nc+1): u=-L/2+j*cw;Q('nep',u-.13,u+.13,z0,h,.22)
            if led:
                zl,kd=led
                if kd=='cham': # lưới chấm đèn trên các ống cao
                    for i in range(int((h-max(z0,zl))/T_)):
                        for j in range(0,nc+1,2): u=-L/2+j*cw;zc=h-i*T_-.4;m='chamd' if zc>262+rr.uniform(-22,22) else 'chamv';Q(m,u-.42,u+.42,zc-.42,zc+.42,.42)
                else: # dải sáng dọc ở phần thân dưới
                    for j in range(0,nc+1,1):
                        if rr.random()<.34: continue
                        u=-L/2+j*cw;t=h-rr.choice([1,2,3,5,8,12])*T_;Q('dai' if rr.random()<.6 else 'dai2',u-.20,u+.20,max(z0,t-rr.choice([10,16,22,30])*T_),t,.40)
        box('nep',(x,y,h+.35),(wx+.5,wy+.5,.7),M=M)
    # lõi: bốn ống cao nhất, so le từng tầng
    for x,y,h in[(-7.6,-7.6,392),(7.6,-7.6,381),(-7.6,7.6,398),(7.6,7.6,404)]: ong(x,y,15.2,15.2,h,150,(230,'cham'))
    # tầng ống thứ hai ôm quanh lõi
    ong(-5.5,-19.2,19.5,8,292,100,(170,'cham'));ong(19.2,-3.5,8,19.5,313,100,(170,'cham'));ong(-19.2,4.5,8,19.5,300,100,(170,'cham'));ong(5.5,19.2,19.5,8,306,100)
    ong(13.6,-17.6,11,9,236,80,(190,'cham'));ong(-17.8,-14.2,9,10,222,80,(190,'cham'))
    # tầng ống thứ ba
    ong(-13.5,-25.2,17,10.5,184,0,(0,'dai'));ong(5.2,-26.6,14.5,8.5,146,0,(0,'dai'));ong(25.0,-13.5,10.5,17,201,0,(0,'dai'));ong(26.4,5.5,8.5,14.5,166,0,(0,'dai'));ong(-26.2,-7.0,9.5,18,190,0,(0,'dai'));ong(-25.6,11,8.5,15,150,0,(0,'dai'))
    ong(18.5,-26.0,11,11,120,0,(0,'dai'));ong(-26,-23.5,11,11,112,0,(0,'dai'))
    # chân tháp
    ong(-4,-32.5,22,7,97,0,(0,'dai'));ong(32.5,-6,7,22,104,0,(0,'dai'));ong(-32.5,-10,7,20,90,0,(0,'dai'));ong(12,-34,14,6,62,0,(0,'dai'));ong(0,0,66,60,46,0)
    # tháp ăng ten: khung vuông bọc lưới, từng khoang sáng đỏ
    a=5.4;z0=396;zt=452;c=V((-1.0,1.5,0));nk=13;kh=(zt-z0)/nk
    box('an1',(c.x,c.y,(z0+zt)/2),(2*a-1.6,2*a-1.6,zt-z0),M=M)
    for i in range(nk):
        za=z0+i*kh
        for ax,n in[((1,0),(0,-1)),((0,1),(1,0)),((0,-1),(-1,0))]:
            P=lambda u,z,o:V((c.x+ax[0]*u+n[0]*(a+o),c.y+ax[1]*u+n[1]*(a+o),z))
            for q in range(3): add('an0' if q else 'an2',[P(-a,za+.5+q*kh*.28,0),P(a,za+.5+q*kh*.28,0),P(a,za+.5+q*kh*.28+(.8 if q else 1.1),0),P(-a,za+.5+q*kh*.28+(.8 if q else 1.1),0)],[(0,1,2,3)],False,M)
    for sx in(-1,1):
        for sy in(-1,1): box('nep',(c.x+sx*a,c.y+sy*a,(z0+zt)/2+.5),(.7,.7,zt-z0+1),M=M)
    lathe('nep',(c.x,c.y,zt),[(a*1.35,0),(a*.7,2.2),(1.1,3.2),(.5,9)],4,M@Matrix.Translation(V((c.x,c.y,0)))@Matrix.Rotation(pi/4,4,'Z')@Matrix.Translation(V((-c.x,-c.y,0))),smooth=False);ball(ledr,(c.x,c.y,461.4),1.0,6,M=M)
    ong(-13.0,-9.6,6,13,402,392);box('an1',(-7.6,-15.35,399),(13,.3,5),M=M)
    W=lambda p:tuple(M@V(p))
    light('SPOT',W((-70,-190,20)),52000,(1,.60,.36),4,W((0,0,190)),62,.9);light('SPOT',W((150,-120,20)),30000,(1,.46,.28),4,W((0,0,220)),62,.9);light('POINT',W((-2,-16,420)),900,(1,.18,.06),1.5)
landmark(114 if not ARG.get('doc') else 111,262,.575,math.radians(-17))
# ===== nhà cao tầng khác =====
F=[facade('f%d'%i,random.choice([1.7,2.0,2.4]),random.choice([3.0,3.3]),l,e,b,seed=10+i) for i,(l,e,b) in enumerate([(.30,2.0,(.06,.022,.02)),(.42,2.4,(.08,.03,.024)),(.24,1.8,(.05,.018,.02)),(.5,2.2,(.10,.04,.03))])]
for i in range(64):
    x=-330+i*10.6+random.uniform(-4,4);y=random.uniform(120,330);h=random.choice([26,34,42,52,66,84,100])*random.uniform(.8,1.15)
    if -150<x<-28 and y<400: h=min(h,44)
    if 40<x<150: h=min(h,46)
    if abs(x)<34: h=min(h,52)
    w=random.uniform(13,24);m=random.choice(F);box(m,(x,y,h/2),(w,16,h));r=random.random()
    if r<.35: box(m,(x,y,h+4),(w*.6,10,8));h+=8
    if r<.55: box(random.choice([led,ledr,warm2]),(x,y-8.1,h-.6),(w*(.6 if r<.35 else 1),.3,.55))
    if random.random()<.25: cyl(met,(x,y,h),(x,y,h+14),.3,.1,4);ball(ledr,(x,y,h+14),.6,6)
Fg=[facade('fg%d'%i,cw_,ch_,l,1.5,(.07,.028,.022),seed=40+i) for i,(cw_,ch_,l) in enumerate([(1.3,2.7,.34),(1.6,2.9,.42),(1.1,2.6,.28)])]
for i in range(30): x=-150+i*10.3;h=random.uniform(12,20);w=random.uniform(6,10);box(random.choice(Fg),(x,random.uniform(38,60),h/2),(w,10,h)) if abs(x)>14 else None
sky(cloud=.6,seed=4,low=(.17,.042,.028),mid=(.030,.0070,.0125))
for x in(-2.4,2.4): light('SPOT',(x,-3.5,9.6),1500,(1,.68,.38),.25,(x*.7,-.4,19),62,.9)
for x in(-5.0,5.0,-8.4,8.4): light('SPOT',(x,-3.6,.3),800,(1,.66,.34),.25,(x,-1,8),70,.9)
light('SPOT',(0,-14,1),900,(1,.60,.28),1,(0,0,8),62,.9);light('SPOT',(-9,-9,9.2),1700,(1,.58,.26),.4,(-3,1,17),60,.9);light('POINT',(0,1.5,4.6),170,(1,.60,.26),.6)
for s in(-1,1):
    for i in range(10): q=s*(10.3+(i+.5)*3.05);light('POINT',(q,-.15,3.5),17,(1,.70,.38),.25)
    for x in(15,24,33): light('SPOT',(s*x,-9,1),360,(1,.52,.24),.6,(s*x,5,8),80)
light('AREA',(0,-26,34),700,(1,.45,.22),16,(0,4,10))
if ARG.get('cam')=='bit': camera((-7.5,-41,1.9),(-90,190,96),40)
elif ARG.get('cam')=='lm': camera((-7.5,-41,1.9),(114,262,158),33)
else: camera((-7.5,-41,1.9),(1.0,6,16.3),23)
go('saigon')
