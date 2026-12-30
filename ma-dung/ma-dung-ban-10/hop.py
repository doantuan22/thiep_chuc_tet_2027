# Bìa thiệp bản 10: hộp đèn giấy cắt lớp. Nhiều tấm giấy khoét lỗ xếp chồng, đèn giấu sau mỗi tấm, vầng sáng vàng ở đáy.
import sys;sys.path.insert(0,'/tmp/r/s')
from kit import *
from shapely.geometry import Polygon,Point,box as Box,LineString,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity as AF
T=ARG['noi'];KIM=bool(ARG.get('kim'));W,H=5.,8.;HAZE['d']=0;random.seed(hash(T)%1000 if 0 else sum(map(ord,T)));R=random
CX,CZ,RO=0,.98,2.14
def nodes(n): m=bpy.data.materials[n];nt=m.node_tree;return nt,nt.nodes,nt.links,[q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'][0]
def giay(name,col,rough=.62,coat=.0,tr=.0):
    """giấy mỹ thuật: thớ mịn, hơi loang"""
    mat(name,col,rough,0,noise=.16,nscale=1.3,coat=coat,spec=.35);nt,N,L,b=nodes(name)
    g=N.new('ShaderNodeNewGeometry');h=None
    for sc,am in((95,.55),(26,.35),(7,.25)):
        t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=5;L.new(g.outputs['Position'],t.inputs['Vector']);m=N.new('ShaderNodeMath');m.operation='MULTIPLY_ADD';m.inputs[1].default_value=am;L.new(t.outputs['Fac'],m.inputs[0])
        if h is not None: L.new(h,m.inputs[2])
        else: m.inputs[2].default_value=0
        h=m.outputs[0]
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.42;bp.inputs['Distance'].default_value=.014;L.new(h,bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    b.inputs['Coat Roughness'].default_value=.3
def kimnhu(name,col,rough):
    mat(name,col,rough,1.0);nt,N,L,b=nodes(name);g=N.new('ShaderNodeNewGeometry');t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=11;t.inputs['Detail'].default_value=6;L.new(g.outputs['Position'],t.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.02;L.new(t.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);b.inputs['Emission Color'].default_value=(1,.52,.14,1);b.inputs['Emission Strength'].default_value=.10
    r=N.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=rough-.08;r.inputs['To Max'].default_value=rough+.12;t2=N.new('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=2.2;L.new(g.outputs['Position'],t2.inputs['Vector']);L.new(t2.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Roughness'])
kimnhu('VANG',(1.0,.70,.30),.24);kimnhu('VANG2',(.95,.55,.18),.32)
# bốn sắc giấy từ ngoài vào trong; lớp thứ ba mang màu riêng của mỗi nơi
RIENG=dict(halong=(.010,.115,.110),hanoi=(.56,.095,.150),hue=(.115,.018,.120),danang=(.50,.105,.010),hoian=(.52,.200,.012),saigon=(.022,.040,.150),lung=(.3,.01,.01))[T]
XA=dict(halong=(.30,.060,.035),hanoi=(.36,.050,.022),hue=(.40,.075,.020),danang=(.42,.075,.020),hoian=(.36,.070,.018),saigon=(.30,.040,.030),lung=(.3,.03,.02))[T]
giay('G0',(.250,.0055,.0085),.50,.25);giay('G0B',(.200,.0040,.0065),.16,.9);giay('G1',(.42,.016,.010));giay('G2',(.60,.075,.012));giay('GR',RIENG);giay('GX',XA);giay('GX2',tuple(c*1.5+.03 for c in XA));giay('GD',(.80,.33,.06))
nhom={k:[] for k in('mat','vien','nen')}
def dat(pg,mt,y,k,day=.045,bev=.010):
    """tấm giấy cắt theo hình shapely, dày day, mép vát bắt sáng"""
    if pg.is_empty: return
    c=bpy.data.curves.new('p','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=day/2-bev;c.bevel_depth=bev;c.bevel_resolution=1;c.resolution_u=1
    for p in (pg.geoms if hasattr(pg,'geoms') else [pg]):
        if p.geom_type!='Polygon' or p.area<1e-4: continue
        for r in [p.exterior,*p.interiors]:
            q=list(r.coords)[:-1]
            if len(q)<3: continue
            s=c.splines.new('POLY');s.points.add(len(q)-1);s.use_cyclic_u=True
            for a,(x,z) in zip(s.points,q): a.co=(x,z,0,1)
    o=bpy.data.objects.new('p',c);o.rotation_euler=(pi/2,0,0);o.location=(0,y+day/2,0);c.materials.append(bpy.data.materials[mt]);S.collection.objects.link(o);nhom[k].append(o);return o
def chi(pg,d,y,k,w=.0105,mt='VANG',trong=None):
    """chỉ kim nhũ chạy song song mép cắt, cách mép d"""
    q=pg.buffer(-d,quad_segs=10)
    if trong is not None: q2=trong
    for p in (q.geoms if hasattr(q,'geoms') else [q]):
        if p.is_empty: continue
        for r in [p.exterior,*p.interiors]:
            L_=LineString(r.coords).intersection(trong if trong is not None else Box(-2.5,-4,2.5,4))
            for l in (L_.geoms if hasattr(L_,'geoms') else [L_]):
                if l.geom_type!='LineString' or l.length<.12: continue
                net(list(l.coords),y,k,w,mt)
def net(P,y,k,w=.0105,mt='VANG'):
    c=bpy.data.curves.new('n','CURVE');c.dimensions='3D';c.bevel_depth=w;c.bevel_resolution=2;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for a,q in zip(s.points,P): a.co=(q[0],y-.004,q[1],1)
    o=bpy.data.objects.new('n',c);c.materials.append(bpy.data.materials[mt]);S.collection.objects.link(o);nhom[k].append(o);return o
def den_sau(lo,y,e,col=(1,.42,.12)):
    """dải đèn giấu sau tấm giấy, hắt vào tấm kế tiếp"""
    v=lo.buffer(.24).difference(lo.buffer(.13)).intersection(Box(-2.66,-4.2,2.66,4.2));n=f'led{y}';glow(n,col,e);o=dat(v,n,y,'nen',.02,.002)
    if o: o.visible_camera=False;nhom['nen'].remove(o)
tron=lambda x,z,r:Point(x,z).buffer(r,quad_segs=40)
TAM=Box(-2.75,-4.25,2.75,4.25)
def may(x,z,s,h=1,n=5):
    """một cụm vân mây: các bướu tròn trên những dải dài đầu tròn"""
    P=[]
    for i in range(n):
        t=i/(n-1)*2-1;r=s*(.30+.22*(1-t*t))*R.uniform(.85,1.15);P.append(tron(x+t*s*.95*h,z+s*.22*(1-t*t),r))
    P.append(LineString([(x-s*1.55*h,z-s*.10),(x+s*1.25*h,z-s*.10)]).buffer(s*.17,quad_segs=16));P.append(LineString([(x-s*.9*h,z-s*.38),(x+s*1.75*h,z-s*.38)]).buffer(s*.13,quad_segs=16))
    return unary_union(P).buffer(s*.05).buffer(-s*.05)
def xoan(x,z,r,h,y,k,vg=1.35,w=.0105):
    P=[];a0=R.uniform(0,.6)
    for i in range(46): t=i/45;a=a0+t*vg*2*pi;q=r*(1-.78*t);P.append((x+h*q*math.cos(a),z+q*math.sin(a)))
    net(P,y,k,w)
def song(z,r,y0,mt,k,y,lech=0,bien=0,vach=3):
    """lớp sóng vảy tròn, mép trên nhấp nhô theo biên độ bien"""
    P=[Box(-2.75,-4.25,2.75,z)];C=[]
    n=int(3/r)+2
    for i in range(-n,n+1):
        x=(i*2+lech)*r*.92
        if abs(x)>2.9: continue
        zz=z+bien*math.sin(x*1.35+lech*2.1)-.02;P.append(tron(x,zz,r));P.append(Box(x-r,-4.25,x+r,zz));C.append((x,zz))
    g=unary_union(P).intersection(TAM);dat(g,mt,y,k)
    for x,zz in C:
        for j in range(vach):
            q=r*(.80-.24*j);net([(x+q*math.cos(pi*t/20),zz+q*math.sin(pi*t/20)) for t in range(21)],y-.023,k,.0085)
    return g
def silh(P): return Polygon([p[:2] for p in muot(P,8)]).buffer(0)
def nui(x,z,w,h,seed):
    q=random.Random(seed);n=9;L_=[];
    for i in range(n+1):
        t=i/n;e=math.sin(pi*t)**.45;L_.append((x-w/2+w*t,z+h*e*(1+.16*q.uniform(-1,1)) if 0<i<n else z))
    P=spline(L_,8);return Polygon(P+[(x+w/2,-4),(x-w/2,-4)]).buffer(0)
def nha(x,z,w,h,mai='dao'):
    """nhà cổ: thân và mái cong"""
    m=silh([(x-w*.66,z+h*.62,1),(x-w*.40,z+h*.72),(x-w*.16,z+h,1),(x+w*.16,z+h,1),(x+w*.40,z+h*.72),(x+w*.66,z+h*.62,1),(x+w*.5,z+h*.55,1),(x-w*.5,z+h*.55,1)])
    return unary_union([m,Box(x-w*.45,-4,x+w*.45,z+h*.6)])
def thap(x,w,z): return Box(x-w/2,-4,x+w/2,z)
def sen(x,z,r):
    P=[]
    for k in range(7):
        a=pi*(.5+(k-3)*.17);P.append(silh([(x,z,1),(x+math.cos(a+.30)*r*.55,z+math.sin(a+.30)*r*.55),(x+math.cos(a)*r,z+math.sin(a)*r,1),(x+math.cos(a-.30)*r*.55,z+math.sin(a-.30)*r*.55)]))
    return P
def denlong(x,z,r,k,y,dau=4.3):
    b=silh([(x-r*.34,z+r*1.0),(x+r*.34,z+r*1.0),(x+r,z+r*.15),(x+r*.34,z-r*1.0),(x-r*.34,z-r*1.0),(x-r,z+r*.15)]);n=f'dl{x:.2f}{z:.2f}'
    mat(n,(.75,.05,.012),.5,emit=1.1,ecol=(1,.16,.03),haze=False);nt,N,L,b_=nodes(n);g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeVectorMath');s.operation='DISTANCE';s.inputs[1].default_value=(x,y,z);L.new(g.outputs['Position'],s.inputs[0]);q=N.new('ShaderNodeMapRange');q.inputs['From Max'].default_value=r*1.05;q.inputs['To Min'].default_value=2.6;q.inputs['To Max'].default_value=.25;L.new(s.outputs['Value'],q.inputs[0]);L.new(q.outputs[0],b_.inputs['Emission Strength'])
    c=N.new('ShaderNodeMapRange');c.inputs['From Max'].default_value=r*.8;L.new(s.outputs['Value'],c.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(c.outputs[0],mx.inputs['Factor']);mx.inputs['A'].default_value=(1,.55,.16,1);mx.inputs['B'].default_value=(1,.10,.02,1);L.new(mx.outputs['Result'],b_.inputs['Emission Color'])
    dat(b,n,y,k,.05)
    for q in(-.62,-.22,.22,.62): net([(x+q*r*math.cos(t)*(1.02 if 1 else 1),z+r*1.0*math.sin(t)) for t in [(-.5+i/14)*pi*.92 for i in range(15)]],y-.028,k,r*.016)
    for s_ in(-1,1): dat(Box(x-r*.36,z+s_*r*1.0-r*.06,x+r*.36,z+s_*r*1.0+r*.06).buffer(r*.03),'VANG',y-.02,k,.06)
    net([(x,z+r),(x,dau)],y,k,.008);net([(x,z-r),(x,z-r*1.35)],y,k,r*.05)
    for i in range(-3,4): net([(x+i*r*.028,z-r*1.35),(x+i*r*.05,z-r*2.05)],y,k,r*.017,'VANG' if i%2 else 'VANG2')
# ---------- đáy hộp: vầng sáng ----------
MZ=dict(halong=1.30,hanoi=1.25,hue=1.15,danang=1.45,hoian=1.15,saigon=1.45,lung=1.2)[T]
mat('DAY',(.02,.004,.003),.9,emit=1,haze=False);nt,N,L,b=nodes('DAY');g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeVectorMath');s.operation='DISTANCE';s.inputs[1].default_value=(0,1.7,MZ);L.new(g.outputs['Position'],s.inputs[0]);r=N.new('ShaderNodeValToRGB');mr=N.new('ShaderNodeMapRange');mr.inputs['From Max'].default_value=3.2;L.new(s.outputs['Value'],mr.inputs[0]);L.new(mr.outputs[0],r.inputs[0]);e=r.color_ramp.elements
e[0].color=(1.15,.40,.085,1);e[1].position=1;e[1].color=(.16,.010,.012,1);q=e.new(.42);q.color=(.80,.150,.028,1);q=e.new(.68);q.color=(.38,.035,.016,1);L.new(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.05
dat(TAM,'DAY',1.70,'nen',.04)
mat('TRANG',(.9,.6,.2),.8,emit=1,haze=False);nt,N,L,b=nodes('TRANG');g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeVectorMath');s.operation='DISTANCE';s.inputs[1].default_value=(-.25,1.6,MZ+.25);L.new(g.outputs['Position'],s.inputs[0]);r=N.new('ShaderNodeValToRGB');mr=N.new('ShaderNodeMapRange');mr.inputs['From Max'].default_value=1.75;L.new(s.outputs['Value'],mr.inputs[0]);L.new(mr.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].color=(1.25,.70,.19,1);e[1].color=(.85,.27,.045,1);L.new(r.outputs[0],b.inputs['Emission Color'])
MR=1.38;dat(tron(0,MZ,MR),'TRANG',1.58,'nen',.05)
net([(MR*1.10*math.cos(a/60*pi),MZ+MR*1.10*math.sin(a/60*pi)) for a in range(121)],1.62,'nen',.012)
for i in range(72): # tia sáng như mặt trống đồng
    a=i*2*pi/72;r0,r1=MR*1.17,MR*(1.34 if i%2 else 1.52 if i%6 else 1.78);net([(r0*math.cos(a),MZ+r0*math.sin(a)),(r1*math.cos(a),MZ+r1*math.sin(a))],1.66,'nen',.0105 if i%6 else .015)
# ---------- hình xa ----------
if T=='halong':
    a=unary_union([nui(-1.75,-.2,1.35,2.1,3),nui(-.95,-.3,1.0,1.25,5),nui(1.95,-.2,1.5,2.65,8)]);b=unary_union([nui(1.05,-.2,.95,1.55,11),nui(-2.2,-.2,1.2,2.9,4),nui(.35,-.3,.6,.8,2)])
    dat(b,'GX2',1.42,'nen');chi(b,.05,1.415,'nen',.007,'VANG2');dat(a,'GX',1.22,'nen');chi(a,.055,1.215,'nen',.008)
elif T=='hanoi':
    def cay(x,z,s,sd): q=random.Random(sd);return unary_union([tron(x+math.cos(a_)*s*.62*q.uniform(.8,1.1),z+math.sin(a_)*s*.46*q.uniform(.8,1.1),s*q.uniform(.20,.30)) for a_ in [i*.449 for i in range(14)]]+[tron(x,z,s*.5),Box(x-s*.07,-4,x+s*.07,z)])
    a=unary_union([cay(-1.75,.35,.55,1),cay(-1.15,.02,.38,2),cay(1.75,.55,.60,3),cay(1.2,.08,.36,7),Box(-2.75,-4,2.75,-.12)]);b=unary_union([nha(-1.6,-.2,.9,1.7),nha(1.65,-.2,.8,1.95),thap(-.95,.4,.9),thap(1.0,.35,1.0)])
    dat(b,'GX2',1.42,'nen');dat(a,'GX',1.22,'nen');chi(a,.05,1.215,'nen',.008)
    cau=silh([(.7,-.35,1),(1.5,-.02),(2.8,-.10,1),(2.8,-.22,1),(1.5,-.16),(.7,-.50,1)]);dat(cau,'G1',1.12,'nen')
elif T=='hue':
    b=unary_union([Box(-.9+2.55,-4,.9+2.55,.2),nha(-1.95,.1,1.0,1.55),nha(1.95,.1,1.0,1.55),nha(-1.95,.9,.6,1.25),nha(1.95,.9,.6,1.25)]);dat(b,'GX',1.30,'nen');chi(b,.05,1.295,'nen',.008)
elif T=='danang':
    b=unary_union([nui(-2.0,-.2,2.2,1.15,3),nui(1.9,-.2,2.0,1.5,6)]);dat(b,'GX2',1.42,'nen')
    q=random.Random(4);a=unary_union([thap(-2.7+i*.23,.2,q.uniform(-.05,.95)) for i in range(24)]);dat(a,'GX',1.24,'nen');chi(a,.03,1.235,'nen',.006,'VANG2')
elif T=='hoian':
    co=lambda x,z,w,h:unary_union([silh([(x-w*.62,z,1),(x-w*.50,z+h*.42),(x-w*.40,z+h,1),(x+w*.40,z+h,1),(x+w*.50,z+h*.42),(x+w*.62,z,1)]),Box(x-w*.43,z+h*.9,x-w*.36,z+h*1.22),Box(x+w*.36,z+h*.9,x+w*.43,z+h*1.22),Box(x-w*.5,-4,x+w*.5,z+.05)])
    a=unary_union([co(-1.75,.85,1.25,.62),co(1.85,.70,1.35,.60)]);b=unary_union([co(-.75,.62,1.1,.45),co(.55,.75,1.2,.48)]);dat(b,'GX2',1.42,'nen');chi(b,.05,1.415,'nen',.007);dat(a,'GX',1.24,'nen');chi(a,.055,1.235,'nen',.008)
elif T=='saigon':
    bt=silh([(-1.62,-.3,1),(-1.56,1.2),(-1.30,2.35),(-1.12,2.72,1),(-1.0,2.2),(-.86,1.1),(-.84,-.3,1)]);bt=unary_union([bt,silh([(-1.05,1.72),(-.62,1.80),(-.58,1.70),(-1.05,1.60)])])
    lm=unary_union([Box(1.02,-4,1.92,.55),Box(1.10,-4,1.84,1.15),Box(1.18,-4,1.76,1.7),Box(1.26,-4,1.68,2.2),Box(1.35,-4,1.59,2.62),Box(1.44,-4,1.50,2.98)])
    q=random.Random(9);c=unary_union([thap(-2.7+i*.30,.27,q.uniform(-.1,.72)) for i in range(19)]);dat(c,'GX2',1.44,'nen')
    a=unary_union([bt,lm]);dat(a,'GX',1.26,'nen');chi(a,.045,1.255,'nen',.009)
    for i in range(11): z=-.05+i*.2;net([(-1.50+.012*i**1.1,z),(-.92,z+.05)],1.25,'nen',.005,'VANG2')
    for i in range(14): z=-.05+i*.2;w=.40 if z<.5 else .33 if z<1.1 else .25 if z<1.65 else .17 if z<2.15 else .08;net([(1.47-w,z),(1.47+w,z)],1.25,'nen',.005,'VANG2')
# ---------- hình gần ----------
if T in('halong','danang'):
    song(-.62,.30,0,'GR','vien',.86,0,.05);song(-.95,.33,0,'G2','vien',.70,1,.06)
elif T=='hanoi': song(-.78,.27,0,'GR','vien',.84,0,.03);song(-1.05,.30,0,'G2','vien',.70,1,.05)
elif T=='hue':
    song(-.80,.28,0,'GR','vien',.86,0,.03)
    for x,z,r in((-.62,-.86,.42),(.42,-.90,.36),(-.10,-.98,.30)):
        for i,p in enumerate(sorted(sen(x,z,r),key=lambda p:abs(p.centroid.x-x),reverse=True)): dat(p,'G2' if i%2 else 'GD','x' and .80-.02*i,'vien',.03);chi(p,.018,.80-.02*i,'vien',.0055)
elif T=='hoian':
    song(-.80,.28,0,'GR','vien',.86,0,.03)
    for x,z,r in((-.62,-.62,.27),(.55,-.66,.30),(.0,-.80,.23)):
        for i,p in enumerate(sorted(sen(x,z,r*1.15),key=lambda p:abs(p.centroid.x-x),reverse=True)): dat(p,'G2' if i%2 else 'GD',.80-.02*i,'vien',.03);chi(p,.014,.80-.02*i,'vien',.005)
        q=glow(f'nen{x}',(1,.55,.16),6);dat(tron(x,z+r*.30,r*.16),q,.62,'vien',.02,.004)
elif T=='saigon':
    a=unary_union([tron(-2.0+R.uniform(-.4,.4),-.55+R.uniform(-.1,.35),R.uniform(.16,.30)) for _ in range(9)]+[tron(2.0+R.uniform(-.4,.4),-.5+R.uniform(-.1,.35),R.uniform(.16,.30)) for _ in range(9)]+[Box(-2.75,-4,2.75,-.78)]);dat(a,'GR',.86,'vien');chi(a,.05,.855,'vien',.008)
    for i,(z,mt) in enumerate(((-.92,'VANG'),(-1.0,'VANG2'),(-1.07,'VANG'))): net([(x/10,z+.10*math.sin(x/10*.8+i*.5)) for x in range(-27,28)],.83,'vien',.013,mt)
# ---------- hai tấm vân mây viền ô, rồi tấm mặt ----------
def tamvien(r,mays,mt,y,k,e,dc=(.075,.135)):
    lo=tron(CX,CZ,r).difference(unary_union(mays)) if mays else tron(CX,CZ,r);pg=TAM.difference(lo).buffer(0);dat(pg,mt,y,k);vung=tron(CX,CZ,r+.75)
    for i,d in enumerate(dc): chi(pg,d,y-.002,k,.0115-.002*i,'VANG',vung if k=='mat' else None)
    den_sau(lo,y+.06,e);return lo
m2=[may(-1.62,-.30,.52,1),may(1.72,2.15,.46,-1),may(1.55,-.62,.42,-1)];m1=[may(1.75,-.42,.62,-1),may(-1.85,2.35,.50,1),may(-.95,-1.02,.44,1)]
m0=[may(-1.95,-.92,.62,1,6),may(2.05,.05+2.75,.40,-1)]
if T=='hoian': m2=[m2[0],m2[2]];m1=[m1[0],m1[2]];m0=[m0[0]]
if T=='lung':
    CZ=0;RO=1.55;m0=[];dat(TAM,'G0',0,'mat')
    for r_,w_ in((RO,.014),(RO-.07,.007),(1.18,.008),(1.12,.012),(.52,.008)): net([(r_*math.cos(a/60*pi),r_*math.sin(a/60*pi)) for a in range(121)],-.022,'mat',w_)
    for i in range(14): # ngôi sao mười bốn cánh giữa mặt trống đồng
        a=i*2*pi/14;b=pi/14;dat(silh([(.50*math.cos(a),.50*math.sin(a),1),(.19*math.cos(a+b),.19*math.sin(a+b),1),(0,0,1),(.19*math.cos(a-b),.19*math.sin(a-b),1)]),'VANG' if i%2 else 'VANG2',-.03,'mat',.02,.003)
    for i in range(48):
        a=i*2*pi/48;net([(.60*math.cos(a),.60*math.sin(a)),(.70*math.cos(a+.065),.70*math.sin(a+.065)),(.60*math.cos(a+.13),.60*math.sin(a+.13))],-.022,'mat',.006);net([(1.22*math.cos(a),1.22*math.sin(a)),(1.40*math.cos(a),1.40*math.sin(a))],-.022,'mat',.008)
        for q in(.80,.92,1.03): net([(q*math.cos(a)+.036*math.cos(t/8*pi),q*math.sin(a)+.036*math.sin(t/8*pi)) for t in range(17)],-.022,'mat',.0055)
else:
    tamvien(RO*.875,m2,'GR',.62,'vien',4);tamvien(RO*.94,m1,'G1',.33,'vien',4.5);tamvien(RO,m0,'G0',0,'mat',5)
if T=='hoian':
    denlong(-1.28,2.16,.40,'vien',.42);denlong(1.36,2.38,.33,'vien',.46);denlong(.62,2.62,.22,'vien',.50);denlong(-.52,2.66,.20,'vien',.50)
def vanmay(c,s,h,k,y):
    x,z=c;xoan(x-.10*s*h,z+.20*s,.33*s,h,y,k);xoan(x+.62*s*h,z+.08*s,.22*s,-h,y,k,1.1)
def vienmay(m,k,y): # nét vàng quanh cụm mây trên tấm mặt
    for d in (.055,.115):
        l=m.buffer(-d).exterior;net(list(l.coords),y,k,.0105)
for m in m0: vienmay(m,'mat',-.022)
if T!='lung': vanmay((-1.95,-.92),.62,1,'mat',-.022);vanmay((1.75,-.42),.62,-1,'vien',.278)
if T not in('hoian','lung'): vanmay((2.05,2.80),.40,-1,'mat',-.022);vanmay((-1.85,2.35),.50,1,'vien',.278)
# hoa văn dập chìm cùng màu trên tấm mặt: chỉ thấy khi ánh sáng lướt qua
def chim(P,w=.009): net(P,.001,'mat',w,'G0B')
ngoai=TAM.difference(unary_union([tron(CX,CZ,RO+.16),Box(-1.9,-3.75,1.9,-1.50) if T!='lung' else Box(0,0,.1,.1)]))
for r_ in range(-1,21):
    for i in range(-6,7):
        s_=.62;x=i*s_+(s_/2 if r_%2 else 0);z=-4.1+r_*.40*1.0
        for q in(.30,.20,.10):
            l=LineString([(x+q*math.cos(pi*t/16),z+q*math.sin(pi*t/16)) for t in range(17)]).intersection(ngoai)
            for g_ in (l.geoms if hasattr(l,'geoms') else [l]):
                if g_.geom_type=='LineString' and g_.length>.04: chim(list(g_.coords))
# khung chỉ vàng quanh thiệp, góc khuyết
def khung(d,g,w):
    x,z=W/2-d,H/2-d;P=[]
    for sx,sz,a0 in((1,1,-pi/2),(-1,1,0),(-1,-1,pi/2),(1,-1,pi)):
        pass
    c=Box(-x,-z,x,z)
    for sx in(-1,1):
        for sz in(-1,1): c=c.difference(tron(sx*x,sz*z,g))
    return c
for d,g,w in((.17,.30,.013),(.235,.30,.006)):
    q=khung(d,g,w).exterior.difference(unary_union([*m0,tron(CX,CZ,RO+.10)]).buffer(.03))
    for l in (q.geoms if hasattr(q,'geoms') else [q]): net(list(l.coords),-.022,'mat',w)
for sx in(-1,1): # hoa bốn cánh ở hai góc dưới
    for sz in(-1,):
        x,z=sx*(W/2-.30),sz*(H/2-.30)
        for k in range(4): a=k*pi/2+pi/4;dat(AF.translate(silh([(0,0,1),(.075*math.cos(a+.6),.075*math.sin(a+.6)),(.115*math.cos(a),.115*math.sin(a),1),(.075*math.cos(a-.6),.075*math.sin(a-.6))]),x,z),'VANG',-.03,'mat',.016,.004)
def chu(tx,x,z,size,font,mt='VANG',ex=.020,al='CENTER',sp=1.0):
    c=bpy.data.curves.new('t','FONT');c.body=tx;c.font=bpy.data.fonts.load(font);c.size=size;c.extrude=ex;c.bevel_depth=.007 if ex>.01 else .001;c.bevel_resolution=2;c.align_x=al;c.space_character=sp;c.resolution_u=12;o=bpy.data.objects.new('t',c);o.rotation_euler=(pi/2,0,0);o.location=(x,-.022-ex,z);S.collection.objects.link(o);c.materials.append(bpy.data.materials[mt]);nhom['mat'].append(o)
TEN='' if T=='lung' else dict(halong='Hạ Long',hanoi='Hà Nội',hue='Huế',danang='Đà Nẵng',hoian='Hội An',saigon='Sài Gòn')[T]
if T!='lung':
    chu(TEN,0,-3.02,1.12,'/tmp/r/f/NSD-500-normal.ttf',sp=.985);chu('Một đêm',0,-1.86,.40,'/tmp/r/f/NSD-400-italic.ttf','VANG',.008,sp=1.02)
    for h in(-1,1):
        net([(h*.86,-1.745),(h*1.62,-1.745)],-.022,'mat',.008);dat(AF.rotate(Box(h*.86-.028,-1.773,h*.86+.028,-1.717),45),'VANG',-.03,'mat',.014,.003)
    chu('2027',0,-3.60,.235,'/tmp/r/f/NSD-500-normal.ttf','VANG',.006,sp=1.5)
    for h in(-1,1): net([(h*.42,-3.525),(h*.95,-3.525)],-.022,'mat',.006)
# ---------- ánh sáng ----------
if KIM:
    for m in bpy.data.materials:
        m.use_nodes=True;nt=m.node_tree;N=nt.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');v={'VANG':1,'VANG2':.75}.get(m.name,0);e.inputs[0].default_value=(v,v,v,1);nt.links.new(e.outputs[0],o.inputs[0])
    S.world=bpy.data.worlds.new('w')
else:
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;N=nt.nodes;L=nt.links;bg=N['Background'];tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0]);r=N.new('ShaderNodeValToRGB');mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-1;L.new(sp.outputs[2],mr.inputs[0]);L.new(mr.outputs[0],r.inputs[0]);e=r.color_ramp.elements
    e[0].color=(.30,.13,.06,1);e[1].color=(1.0,.80,.58,1);q=e.new(.40);q.color=(.10,.04,.025,1);q=e.new(.50);q.color=(.75,.50,.30,1);q=e.new(.62);q.color=(.95,.70,.45,1);q=e.new(.76);q.color=(.16,.08,.05,1);L.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.62
    light('AREA',(-4.6,-6.5,6.2),560,(1,.88,.70),1.3,(0,0,.6));light('AREA',(5.5,-5,1.5),45,(1,.62,.36),3.0,(0,0,.5));light('AREA',(0,-7,-6),40,(1,.6,.4),4,(0,0,-1))
    light('POINT',(0,1.05,MZ),26,(1,.50,.16),.5)
camera((0,-30,0),(0,0,0),30*36/8.0);S.camera.data.sensor_fit='VERTICAL';S.camera.data.sensor_height=36
flush();k=float(ARG.get('k',1));w_,h_=int(720*k),int(1152*k);sp=int(ARG.get('spp',64));S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
den=[o for o in bpy.data.objects if o.type=='CURVE' and not any(o in g for g in nhom.values())]
for lop in ARG.get('lop','nen,vien,mat').split(','):
    for g,O in nhom.items():
        for o in O: o.visible_camera=(g==lop)
    ten=f'hop_{T}_{lop}'+('_kim' if KIM else '')+ARG.get('t','')
    render(ten,w_,h_,sp,8);im=bpy.data.images.load(f'/tmp/r/out/{ten}.exr');a=np.empty(w_*h_*4,np.float32);im.pixels.foreach_get(a);np.save(f'/tmp/r/out/{ten}.npy',a.reshape(h_,w_,4)[::-1].copy())
