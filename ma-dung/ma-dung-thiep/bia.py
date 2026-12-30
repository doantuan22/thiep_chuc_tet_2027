# Bìa thiệp: tấm sơn mài đỏ, ô tròn khoét vào một đêm đen, một hình thếp vàng nổi nhô ra
import sys;sys.path.insert(0,'/tmp/r/s')
import kit
from kit import *
import re
T=ARG['noi'];KIM=bool(ARG.get('kim'));W,H=5.,8.
HAZE['d']=0
# ---------- vật liệu ----------
def nodes(n): m=bpy.data.materials[n];nt=m.node_tree;return nt,nt.nodes,nt.links,[q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'][0]
def vangla(name,col,rough=.27,leaf=.9):
    """vàng quỳ dán: từng lá vuông lệch sắc, mặt hơi nhăn"""
    mat(name,col,rough,1.0);nt,N,L,b=nodes(name)
    g0=N.new('ShaderNodeNewGeometry');t0=N.new('ShaderNodeTexNoise');t0.inputs['Scale'].default_value=9;t0.inputs['Detail'].default_value=7;L.new(g0.outputs['Position'],t0.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.02;L.new(t0.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    g=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/leaf,1/leaf,1/leaf);mp.inputs['Rotation'].default_value=(0,.21,0);L.new(g.outputs['Position'],mp.inputs[0])
    sp=N.new('ShaderNodeSeparateXYZ');L.new(mp.outputs[0],sp.inputs[0]);cb=N.new('ShaderNodeCombineXYZ')
    for i in(0,2): f=N.new('ShaderNodeMath');f.operation='FLOOR';L.new(sp.outputs[i],f.inputs[0]);L.new(f.outputs[0],cb.inputs[i])
    w=N.new('ShaderNodeTexWhiteNoise');L.new(cb.outputs[0],w.inputs['Vector']);t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.4;t.inputs['Detail'].default_value=9;L.new(g.outputs['Position'],t.inputs['Vector'])
    r=N.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=rough-.07;r.inputs['To Max'].default_value=rough+.12;L.new(w.outputs['Value'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Roughness'])
    k=N.new('ShaderNodeMath');k.operation='MULTIPLY_ADD';k.inputs[1].default_value=.5;L.new(w.outputs['Value'],k.inputs[0]);L.new(t.outputs['Fac'],k.inputs[2]);m=N.new('ShaderNodeMapRange');m.inputs['From Min'].default_value=.4;m.inputs['From Max'].default_value=1.1;m.inputs['To Min'].default_value=.80;m.inputs['To Max'].default_value=1.12;L.new(k.outputs[0],m.inputs[0]);v=N.new('ShaderNodeVectorMath');v.operation='SCALE';v.inputs[0].default_value=col;L.new(m.outputs[0],v.inputs['Scale']);L.new(v.outputs[0],b.inputs['Base Color'])
def sonmai(name,c1,c2,rough=.24):
    """sơn mài: nhiều lớp son mài lộ nhau, mặt phủ bóng"""
    mat(name,c1,.5,0,coat=.42,spec=.3);nt,N,L,b=nodes(name);b.inputs['Coat Roughness'].default_value=rough
    g=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.55);L.new(g.outputs['Position'],mp.inputs[0]);t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=.85;t.inputs['Detail'].default_value=10;t.inputs['Roughness'].default_value=.62;t.inputs['Distortion'].default_value=.9;L.new(mp.outputs[0],t.inputs['Vector'])
    r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.36;r.inputs['From Max'].default_value=.66;r.interpolation_type='SMOOTHSTEP';L.new(t.outputs['Fac'],r.inputs[0]);m=N.new('ShaderNodeMix');m.data_type='RGBA';L.new(r.outputs[0],m.inputs['Factor']);m.inputs['A'].default_value=(*c1,1);m.inputs['B'].default_value=(*c2,1);L.new(m.outputs['Result'],b.inputs['Base Color'])
vangla('K1',(1.0,.60,.20));vangla('K2',(.86,.42,.105),.33);vangla('K3',(.55,.22,.045),.42);sonmai('SON',(.095,.0028,.0050),(.195,.0062,.0062));sonmai('SON2',(.36,.010,.008),(.48,.022,.012),.10);sonmai('THEN',(.0065,.0022,.0032),(.013,.0035,.005),.12);mat('TRUNG',(.90,.80,.62),.42,noise=.10,nscale=14,coat=.4);mat('TOI',(.012,.004,.004),.5);vangla('NET',(.95,.55,.17),.30)
# ---------- hình chính: lấy mô hình của cảnh, ép dẹt thành phù điêu theo góc nhìn ----------
def cat(f,marks,ns):
    s=open(f'/tmp/r/s/{f}.py').read()
    for a,b in marks:
        i=s.index(a) if a else 0;j=s.index(b,i) if b else len(s);exec(compile(s[i:j],f,'exec'),ns)
ns={k:getattr(kit,k) for k in dir(kit) if not k.startswith('__')};ns.update(math=math,random=random,light=lambda *a,**k:None,V=V)
lay=[]
sm=lambda x:(lambda t:t*t*(3-2*t))(max(0,min(1,x)))
CX,CZ,R=0,1.05,2.02
def phudieu(cam,to,lens,neo,dat,tile,sau,truoc,mp,default='K1',nghieng=0,bo=(),loc=None,zc=1.05):
    """neo: điểm trong cảnh đặt vào toạ độ dat trên thiệp; tile: cỡ; sau/truoc: độ nhô (y âm là nhô ra trước)"""
    cam,to=V(cam),V(to);d=(to-cam).normalized();r=d.cross(V((0,0,1))).normalized();u=r.cross(d)
    def pj(p): q=V(p)-cam;z=q.dot(d);return q.dot(r)/z,q.dot(u)/z,1/z
    ax,az,_=pj(neo);keep={}
    for nm,m in Mesh.all.items():
        if nm in bo: continue
        P=[pj(p) for p in m.v];keep[nm]=(P,m.f,m.smooth)
    if loc: keep={nm:(P,[f for f in F if loc(sum((V(Mesh.all[nm].v[i]) for i in f),V((0,0,0)))/len(f))],S_) for nm,(P,F,S_) in keep.items()} if False else keep
    iz=[p[2] for P,_,_ in keep.values() for p in P];lo,hi=min(iz),max(iz)
    for nm,(P,F,S_) in keep.items():
        o=[]
        for x,z,i in P:
            X=dat[0]+(x-ax)*tile;Z=dat[1]+(z-az)*tile;y=lerp(sau,truoc,((i-lo)/(hi-lo+1e-9))**.8);o.append((X,y+nghieng*(dat[1]-Z),Z))
        F2=[];S2=[]
        for f,s_ in zip(F,S_): # chia nhỏ mặt lớn để uốn chìm sau ván cho mượt
            if len(f)==4:
                a,b,c,d_=[V(o[i]) for i in f];e1=max((b-a).length,(c-d_).length);e2=max((d_-a).length,(c-b).length)
                if max(e1,e2)>.22:
                    n1,n2=max(1,math.ceil(e1/.14)),max(1,math.ceil(e2/.14));k0=len(o)
                    for i in range(n2+1):
                        for j in range(n1+1): q=a.lerp(b,j/n1).lerp(d_.lerp(c,j/n1),i/n2);o.append((q.x,q.y,q.z))
                    for i in range(n2):
                        for j in range(n1): F2.append((k0+i*(n1+1)+j,k0+i*(n1+1)+j+1,k0+(i+1)*(n1+1)+j+1,k0+(i+1)*(n1+1)+j));S2.append(s_)
                    continue
            F2.append(f);S2.append(s_)
        F3=[];S3=[];Rc=R*.978 # phần dưới zc bị ô tròn che: cắt gọn theo vành
        for f,s_ in zip(F2,S2):
            zm=sum(o[i][2] for i in f)/len(f)
            if zm>=zc: F3.append(f);S3.append(s_);continue
            ds=[math.hypot(o[i][0]-CX,o[i][2]-CZ) for i in f]
            if max(ds)<=Rc: F3.append(f);S3.append(s_);continue
            xm=sum(o[i][0] for i in f)/len(f)-CX;l_=math.hypot(xm,zm-CZ) or 1;nx_,nz_=xm/l_,(zm-CZ)/l_;g=lambda q:(q[0]-CX)*nx_+(q[2]-CZ)*nz_-Rc;out=[]
            for a,b in zip(f,f[1:]+f[:1]):
                ga,gb=g(o[a]),g(o[b])
                if ga<=0: out.append(a)
                if ga*gb<0: t=ga/(ga-gb);out.append(len(o));o.append(tuple(lerp(o[a][q],o[b][q],t) for q in range(3)))
            if len(out)>2: F3.append(tuple(out));S3.append(s_)
        F2,S2=F3,S3
        lay.append((mp.get(nm,default),o,F2,S2))
    Mesh.all.clear()
VK=.62  # bề dày ván
CX,CZ,R=0,1.05,2.02  # ô tròn
if T=='danang':
    cat('danang',[("random.seed","# ---- mặt cầu"),("SP=[","# ---- bờ xa")],ns)
    phudieu((26,-46,19),(-9,0,30),40,(-7.,0,28.8),(.12,2.28),10.6,.42,-1.0,dict(thep='K1',thep2='K2',thep3='K3',nanh='TRUNG',luoi='SON2',toi='TOI',mat='SON2',betong='K3',lancan='K3'),nghieng=.10,bo=('led','ledr','lb','lancan','betong'),zc=.62)
elif T=='halong':
    s=open('/tmp/r/s/halong.py').read();cat('halong',[("random.seed","def rock_mat"),("def junk","\njunk(")],ns);ns['junk'](0,0,.30,1.0)
    phudieu((9,-44,3.2),(1.0,0,9.5),40,(0,0,9.5),(.02,1.62),8.6,.40,-.62,dict(go='K2',go2='K1',buom='K1',day='K3',kim='K1',am='SON2',am2='SON2',toi='TOI',ld='SON2',den='K1'),nghieng=.06,bo=('den',),zc=.80)
elif T=='hanoi':
    cat('hanoi',[("random.seed","# gò cỏ")],ns)
    phudieu((-7.5,-25,2.6),(0,0,6.4),30,(0,0,6.6),(.0,1.62),9.6,.42,-.55,dict(gach='K1',gach2='K1',ngoi='K2',trong='TOI',trongs='SON2'),nghieng=.07,zc=.9)
elif T=='hue':
    s=open('/tmp/r/s/hue.py').read()
    s2=s.replace("block(-14.5,14.5,0,11);block(-27,-14.0,-15,11);block(14.0,27,-15,11)","block(-7.6,7.6,0,9)").replace("(-7.6,3.2,4.0,red),(7.6,3.2,4.0,red)","")
    i=s2.index('random.seed');j=s2.index('# cửa vòm ở mặt trước');exec(compile(s2[i:j],'hue1','exec'),ns)
    i=s2.index('# lan can hoa');j=s2.index('rail((-13.6');exec(compile(s2[i:j],'hue2','exec'),ns);ns['rail'](V((-6.7,-.1,0)),V((6.7,-.1,0)))
    i=s2.index('# ===== Lầu');j=s2.index('# tầng dưới chạy');exec(compile(s2[i:j],'hue3','exec'),ns)
    i=s2.index('def hoarong');j=s2.index('def upper');exec(compile(s2[i:j],'hue4','exec'),ns)
    exec("hall(0,5.2,5.6,3.9,h1,2.3,T(0,0,Z1))\nfly(0,7.3,5.3,4.6,2.1,gt,T(0,5.2,Z1+h1+.02),.5,.7)\nZ2=Z1+h1+1.25;h2=2.5\ndef upper(x,y,r,a,b,h,ridge,rh,m,orn,extra=0):\n    hall(0,0,a,b,h+extra,1.9,T(x,y,Z2,r));fly(0,a+1.35,b+1.35,ridge,rh,m,T(x,y,Z2+h+extra+.02,r),.5,orn);hoarong(T(x,y,Z2+h+extra+.02,r),0,a+1.35,b+1.35,ridge,rh,.5,1.)\nupper(0,5.2,0,3.9,2.7,h2,2.8,2.5,yt,1.1,.6)",ns)
    phudieu((-9,-40,4),(0,3,9),32,(0,3,9.6),(0,1.22),11.2,.42,-.55,dict(gach='K2',da='K1',ngoiv='K1',ngoix='K1',bov='K1',su='K1',son='SON2',sond='SON',vang='K1',dv='K1',am='TRUNG',am2='K3',wd='TOI',toi='TOI',ld='SON2'),nghieng=.07,zc=.98)
elif T=='saigon':
    cat('saigon',[("random.seed","# hai cánh thấp")],ns)
    for o in list(bpy.data.objects):
        if o.type=='FONT': bpy.data.objects.remove(o)
    phudieu((-13,-44,3),(0,2,13.4),25,(0,2.4,13.6),(0,1.48),9.6,.42,-.6,dict(kem='K1',kem2='K1',ngoi='SON2',bo='K1',am='TRUNG',am2='K3',mat='TRUNG',xanh='TOI',toi='TOI',kim='K1',ld='SON2',den='K1',sat='K3',chu='SON2'),nghieng=.07,zc=1.2)
elif T=='lung': pass
elif T=='hoian':
    cat('hoian',[("random.seed","# ===== dãy nhà cổ")],ns)
    phudieu((-9,-30,3.2),(0,0,4.4),29,(0,0,4.2),(.15,.62),8.0,.44,.18,dict(ngoi='K2',bo='K1',go='K3',go2='K2',hong='K2',da='K3',da2='K3',am='TRUNG',am2='SON2',vangk='K1',toi='TOI',**{f'ld{i}':'SON2' for i in range(5)}),zc=9)
    # một chiếc đèn lồng lớn treo trước ô tròn
    def den(x,y,z,r):
        pr=spline([(r*.30,-r*1.05),(r*.62,-r*.84),(r*.92,-r*.40),(r*1.0,r*.02),(r*.92,r*.44),(r*.62,r*.84),(r*.30,r*1.05)],5);M=Matrix.Translation(V((x,y,z)))@Matrix.Scale(.62,4,V((0,1,0)))
        lathe('SON2',(0,0,0),pr,48,M)
        for k in range(18): a=2*pi*k/18;tube('K1',[(q*1.012*math.cos(a),q*1.012*math.sin(a),zz) for q,zz in pr],r*.017,6,M=M)
        for s in(-1,1): lathe('K1',(0,0,s*r*1.08),[(.001,-r*.09),(r*.33,-r*.09),(r*.38,-r*.03),(r*.38,r*.03),(r*.33,r*.09),(.001,r*.09)],30,M)
        lathe('K1',(0,0,-r*1.2),[(.001,0),(r*.10,.0),(r*.13,-r*.07),(r*.08,-r*.16),(.001,-r*.18)],16,M)
        for k in range(30): a=2*pi*k/30;q=r*.08;tube('K1' if k%4 else 'SON2',[(q*.5*math.cos(a),q*.5*math.sin(a),-r*1.34),(q*math.cos(a),q*math.sin(a),-r*1.8),(q*1.15*math.cos(a),q*1.15*math.sin(a),-r*2.35)],r*.012,5,M=M)
        cyl('K1',(x,y,z+r*1.1),(x,y,z+9),.018,seg=6)
        # bông sen thếp vàng trên thân đèn
        for k in range(7):
            a=pi*(.5+(k-3)*.155);L_=r*.52*(1-.05*abs(k-3));vs=[]
            for t in [i/8 for i in range(9)]:
                w=r*.115*math.sin(pi*(t*.86+.08))
                for q in(-1,1): X=math.cos(a)*L_*t-math.sin(a)*w*q;Z=math.sin(a)*L_*t+math.cos(a)*w*q-r*.24;rr=math.sqrt(max(0,(r*1.02)**2*(1-(Z/(r*1.18))**2)-X*X));vs.append((x+X,y-rr*.62-.018-.012*(3-abs(k-3)),z+Z))
            add('K1' if k%2 else 'NET',vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(8)],True)
    den(-.62,-.62,2.0,.92);den(1.45,-.40,2.75,.42)
for mt,v,f,sm in lay:
    m=Mesh.of(mt);o=len(m.v);m.v.extend(v);m.f.extend([tuple(i+o for i in q) for q in f]);m.smooth.extend(sm)
# ---------- ván đỏ khoét tròn ----------
n=160;ring=[(CX+R*math.cos(2*pi*k/n),CZ+R*math.sin(2*pi*k/n)) for k in range(n)]
def ngoai(x,z): # tia từ tâm ra mép ván
    dx,dz=x-CX,z-CZ;t=min((((W/2+.6)*(1 if dx>0 else -1)-CX)/dx if abs(dx)>1e-9 else 1e9),(((H/2+.6)*(1 if dz>0 else -1)-CZ)/dz if abs(dz)>1e-9 else 1e9));return CX+dx*t,CZ+dz*t
vs=[];fs=[]
prof=[(1.0,VK),(1.0,.05),(1.006,.018),(1.018,.0)]
for x,z in ring:
    for k,y in prof: vs.append((CX+(x-CX)*k,y,CZ+(z-CZ)*k))
    q=ngoai(x,z);vs.append((q[0],0,q[1]))
m_=len(prof)+1
for i in range(n):
    j=(i+1)%n
    for k in range(m_-1): fs.append((i*m_+k,i*m_+k+1,j*m_+k+1,j*m_+k))
add('SON',vs,fs,False)
for x_ in(-1,1): # bốn góc ván còn thiếu
    for z_ in(-1,1): box('SON',(x_*(W/2+.3),.02,z_*(H/2+.3)),(1.0,.04,1.0)) if 0 else None
box('SON',(0,.06,0),(W+2,.02,H+2)) if 0 else None
tube('K1',[(CX+R*1.012*math.cos(2*pi*k/n),-.012,CZ+R*1.012*math.sin(2*pi*k/n)) for k in range(n+1)],.034,10)
tube('NET',[(CX+R*1.062*math.cos(2*pi*k/n),.002,CZ+R*1.062*math.sin(2*pi*k/n)) for k in range(n+1)],.009,6)
# ---------- đêm trong ô tròn: then đen, tia pháo khắc vàng, sóng, bụi vàng ----------
box('THEN',(CX,VK+.05,CZ),(R*2.4,.1,R*2.4));random.seed(12);yb=VK-.004
px,pz=dict(danang=(-.95,2.05),halong=(1.05,2.25),hanoi=(1.12,2.05),hue=(1.2,2.35),saigon=(-1.15,2.0),hoian=(1.0,1.55),lung=(0,1.55)).get(T,(0,2))
for lp,(r0,r1,N_,w) in enumerate([(.10,.62,28,.0075),(.26,.98,56,.0055)]):
    for k in range(N_):
        a=2*pi*(k+.5*lp)/N_;l=r1*(.86+.22*random.random());P=[(px+math.cos(a)*lerp(r0,l,t),yb,pz+math.sin(a)*lerp(r0,l,t)-.16*l*t**2.2) for t in [i/7 for i in range(8)]]
        if all((p[0]-CX)**2+(p[2]-CZ)**2<(R*.985)**2 for p in P): tube('NET',P,lambda t,w=w:1.5*w*(.35+.85*t),5);ball('NET',P[-1],.017,8)
for r_ in range(6): # sóng vảy rồng
    zz=CZ-R+.02+r_*.135;s_=.36
    for i in range(-8,9):
        cx=i*s_+(s_/2 if r_%2 else 0)
        for q in(.175,.118,.062):
            P=[(cx+q*math.cos(pi*k/14),yb,zz+q*math.sin(pi*k/14)) for k in range(15)];P=[p for p in P if (p[0]-CX)**2+(p[2]-CZ)**2<(R*1.0)**2 and not any(False for _ in())]
            if len(P)>3: tube('NET',P,.0085*(1-.09*r_),4)
for i in range(330): # bụi vàng quỳ rắc
    a=random.uniform(0,2*pi);q=R*math.sqrt(random.random())*.98;x,z=CX+math.cos(a)*q,CZ+math.sin(a)*q
    if random.random()>.25+.75*((z-CZ)/R*.5+.5)**2: continue
    s_=random.choice([.006,.008,.011,.017])*random.uniform(.8,1.3);t=random.uniform(0,3);add('NET',[(x+s_*math.cos(t+k*2.1),yb-.002,z+s_*math.sin(t+k*2.1)) for k in range(3)],[(0,2,1)])
# ---------- chữ thếp vàng ----------
def chu(tx,x,z,size,font,mt='K1',ex=.022,al='LEFT',sp=1.0):
    c=bpy.data.curves.new('t','FONT');c.body=tx;c.font=bpy.data.fonts.load(font);c.size=size;c.extrude=ex;c.bevel_depth=.006 if ex>.01 else 0;c.bevel_resolution=2;c.align_x=al;c.space_character=sp;c.resolution_u=10;o=bpy.data.objects.new('t',c);o.rotation_euler=(pi/2,0,0);o.location=(x,-ex,z);S.collection.objects.link(o);c.materials.append(bpy.data.materials[mt])
TEN=dict(halong='Hạ Long',hanoi='Hà Nội',hue='Huế',danang='Đà Nẵng',hoian='Hội An',saigon='Sài Gòn',lung='2027')[T]
if T=='lung': chu(TEN,0,-2.55,1.0,'/tmp/r/f/NSD-500-normal.ttf',al='CENTER',sp=1.04)
else: chu(TEN,-2.05,-3.10,1.14,'/tmp/r/f/NSD-500-normal.ttf',sp=.985);chu('Một đêm',-2.02,-1.93,.40,'/tmp/r/f/NSD-400-italic.ttf','K1',.008,sp=1.02)
# ---------- ánh sáng phòng chụp ----------
if KIM:
    for m in bpy.data.materials:
        nt=m.node_tree;N=nt.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');v={'K1':1,'K2':.8,'K3':.45,'NET':.9}.get(m.name,0);e.inputs[0].default_value=(v,v,v,1);nt.links.new(e.outputs[0],o.inputs[0])
    w=bpy.data.worlds.new('w');S.world=w
else:
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;N=nt.nodes;L=nt.links;bg=N['Background'];tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0]);r=N.new('ShaderNodeValToRGB');mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-1;L.new(sp.outputs[2],mr.inputs[0]);L.new(mr.outputs[0],r.inputs[0]);e=r.color_ramp.elements
    e[0].color=(.30,.13,.06,1);e[1].color=(1.0,.80,.58,1);q=e.new(.40);q.color=(.10,.04,.025,1);q=e.new(.50);q.color=(.75,.50,.30,1);q=e.new(.62);q.color=(.95,.70,.45,1);q=e.new(.76);q.color=(.16,.08,.05,1);L.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.95
    light('AREA',(-4.6,-6.5,6.2),900,(1,.88,.70),1.7,(0,0,.6));light('AREA',(5.5,-5,1.5),95,(1,.62,.36),3.0,(0,0,.5));light('AREA',(0,-7,-6),45,(1,.6,.4),4,(0,0,-1));light('AREA',(-5.5,-1.6,1.0),120,(1,.7,.42),1.2,(0,-.3,1.2))
camera((0,-30,0),(0,0,0),30*36/8.0*(1.0));S.camera.data.sensor_fit='VERTICAL';S.camera.data.sensor_height=36;S.camera.data.lens=30*36/8.0
k=float(ARG.get('k',1))
render('bia_'+T+('_kim' if KIM else '')+ARG.get('t',''),int(800*k),int(1280*k),int(ARG.get('spp',64)))
