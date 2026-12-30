# Đèn lồng lụa Hội An dựng khối: nan tre, lụa căng võng giữa các nan, hoa thêu, đui gỗ sơn, nút thắt, tua chỉ. Xuất nền trong suốt, thân và tua riêng.
import sys;sys.path.insert(0,'/tmp/r/s')
from kit import *
from mathutils import Quaternion
KD=ARG['kieu'];random.seed(dict(tron=3,cutoi=5,bau=8)[KD]);R_=random;HAZE['d']=0
LUA=dict(tron=((.62,.012,.010),(1,.16,.03)),cutoi=((.80,.22,.015),(1,.42,.08)),bau=((.66,.020,.012),(1,.20,.04)))[KD]
def nd(n): m=bpy.data.materials[n];nt=m.node_tree;return nt,nt.nodes,nt.links,[q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'][0]
def lua(name,col,ecol,e,theu=0):
    """lụa: ánh đèn xuyên qua (translucent), thớ dệt, nếp dọc, quầng nóng quanh bóng đèn"""
    mat(name,col,.42,0,spec=.35);nt,N,L,b=nd(name);q=NB(nt);b.inputs['Sheen Weight'].default_value=.5
    out=[n for n in N if n.type=='OUTPUT_MATERIAL'][0];tr=N.new('ShaderNodeBsdfTranslucent');mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value=.62
    th=q.noise(160,2,.5,st=(1,1,.35));gap=q.noise(9,4,.6,st=(1,1,.10),off=4);lo=q.noise(1.7,4,.55,off=9)
    c=q.mix(q.ramp(lo,.35,.68),col,tuple(x*.62 for x in col));c=q.mix(q.ramp(gap,.42,.66,0,.45),c,tuple(x*.55 for x in col));L.new(c,b.inputs['Base Color'])
    tr.inputs[0].default_value=(*[min(1,x*1.15) for x in ecol],1)
    h=q.m('ADD',q.m('MULTIPLY',th,.25),q.m('MULTIPLY',gap,1.2));bm=q.bump(h,.35,.02);L.new(bm,b.inputs['Normal']);L.new(bm,tr.inputs['Normal'])
    # quầng nóng: gần trục nhìn tới bóng đèn thì sáng vàng
    g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeVectorMath');s.operation='DISTANCE';s.inputs[1].default_value=(.02,-1.0,-.10);L.new(g.outputs['Position'],s.inputs[0]);k=q.ramp(s.outputs['Value'],1.05,.05,0,1);k2=q.m('POWER',k,1.8)
    mo=q.ramp(gap,.35,.7,1.1,.72,False);fr=q.ramp(th,.3,.7,.90,1.08,False);L.new(q.mix(k2,ecol,(1,.62,.20)),b.inputs['Emission Color']);lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;fa=q.ramp(lw.outputs['Facing'],.15,.95,1.0,.30);L.new(q.m('MULTIPLY',fa,q.m('MULTIPLY',q.m('MULTIPLY',q.m('ADD',q.m('MULTIPLY',k2,e*1.45),e*.10),mo),fr)),b.inputs['Emission Strength'])
    L.new(b.outputs[0],mx.inputs[1]);L.new(tr.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0]);return name
lua('LUA',LUA[0],LUA[1],1.0);lua('THEU',(1.0,.62,.12),(1,.50,.10),1.75)
mat('TRE',(.20,.030,.012),.35,coat=.5);mat('GO',(.075,.012,.008),.22,coat=.9,noise=.3,nscale=6);mat('VANG',(1,.62,.22),.20,1.0);mat('CHI',(.62,.020,.014),.45,spec=.5);mat('CHIV',(.95,.52,.13),.40,.35);mat('NGOC',(.03,.32,.20),.12,coat=1,spec=.8);mat('DAY',(.12,.02,.012),.6)
N_=dict(tron=12,cutoi=10,bau=12)[KD]
PR=dict(tron=[(.30,.80),(.62,.70),(.90,.42),(1.0,.02),(.92,-.38),(.64,-.70),(.30,-.82)],
        cutoi=[(.22,1.06),(.42,.93),(.80,.60),(1.0,.16),(.86,-.30),(.46,-.72),(.20,-.98)],
        bau=[(.26,1.12),(.58,.98),(.84,.62),(.90,.10),(.84,-.45),(.56,-.88),(.26,-1.04)])[KD]
P=spline(PR,8);TOP,BOT=PR[0][1],PR[-1][1]
def be(i,th,d=0):
    """điểm trên mặt lụa: hàng i, góc th; lụa căng thẳng rồi hơi võng vào giữa hai nan"""
    r,z=P[i];a=(th%(2*pi/N_))-pi/N_;t=1-abs(a)/(pi/N_);k=math.cos(pi/N_)/math.cos(a);k-=.060*(t*(2-t))*math.sin(pi*i/(len(P)-1))**.6
    r2=(r+d)*k;return V((r2*math.cos(th),r2*math.sin(th),z))
SEG=N_*14;vs=[be(i,2*pi*k/SEG) for i in range(len(P)) for k in range(SEG)];fs=[(i*SEG+k,(i+1)*SEG+k,(i+1)*SEG+(k+1)%SEG,i*SEG+(k+1)%SEG) for i in range(len(P)-1) for k in range(SEG)]
XO=.13+(0 if KD!='cutoi' else .06)
def xoay(v): c,s=math.cos(XO),math.sin(XO);return V((v[0]*c-v[1]*s,v[0]*s+v[1]*c,v[2]))
add('LUA',[xoay(v) for v in vs],fs,True)
def noisuy(f,th,d):
    i=min(len(P)-2,max(0,int(f)));t=f-i;return xoay(be(i,th,d).lerp(be(i+1,th,d),t))
for k in range(N_): # nan tre viền chỉ vàng
    a=2*pi*k/N_;tube('TRE',[noisuy(i,a,.004) for i in range(len(P)-1)]+[noisuy(len(P)-1.001,a,.004)],.0125,8);tube('VANG',[noisuy(i,a,.014) for i in range(len(P)-1)],.0075,6)
for j in(3,len(P)-4): # hai vòng đai
    tube('VANG',[noisuy(j,2*pi*q/SEG,.006) for q in range(SEG+1)],.007,6)
# hoa mai và cành lá thêu trên từng múi
zf=lambda z:min(range(len(P)),key=lambda i:abs(P[i][1]-z))
def mat_theu(k,cu,cz,poly):
    """dán hình phẳng (u,v) lên múi k"""
    a0=2*pi*(k+.5)/N_;n=len(poly);ct=(sum(p[0] for p in poly)/n,sum(p[1] for p in poly)/n)
    def pt(u,v):
        z=cz+v
        f=next((i+(P[i][1]-z)/(P[i][1]-P[i+1][1]) for i in range(len(P)-1) if P[i][1]>=z>=P[i+1][1]),len(P)/2);r=P[int(f)][0];return noisuy(f,a0+(cu+u)/max(.3,r),.004)
    K=5;v=[pt(*ct)];F=[]
    for r in range(1,K+1): v+= [pt(ct[0]+(p[0]-ct[0])*r/K,ct[1]+(p[1]-ct[1])*r/K) for p in poly]
    for i in range(n): F.append((0,1+i,1+(i+1)%n))
    for r in range(K-1):
        for i in range(n): a,b=1+r*n+i,1+r*n+(i+1)%n;F.append((a,a+n,b+n,b))
    add('THEU',v,F,True)
def canh(cx,cy,a,l,w): 
    o=[]
    for i in range(17): t=i/16*2*pi;x=l*(.5-.5*math.cos(t));y=w*math.sin(t)*(1+.35*(x/l-.5));o.append((cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)))
    return o
for k in range(N_):
    s=.92 if KD!='cutoi' else 1.05
    cz=.06 if k%2 else -.02
    for i in range(5): a=pi/2+i*2*pi/5;mat_theu(k,0,cz,canh(.018*math.cos(a)*s,.018*math.sin(a)*s,a,.105*s,.044*s))
    for sg in(-1,1):
        for i in range(2): mat_theu(k,0,cz+sg*(.19+.13*i)*s,canh(0,0,sg*pi/2+(.62 if i==0 else -.62)*1,.085*s,.020*s));mat_theu(k,0,cz+sg*(.19+.13*i)*s,canh(0,0,sg*pi/2-(.62 if i==0 else -.62)*1,.085*s,.020*s))
        mat_theu(k,0,cz+sg*.43*s,canh(0,0,sg*pi/2,.07*s,.017*s))
# đui gỗ sơn, viền vàng
def dui(z,s,r):
    lathe('GO',(0,0,z),[(.001,-.055*s),(r*.98,-.055*s),(r*1.10,-.03*s),(r*1.10,.03*s),(r*.86,.075*s),(r*.60,.10*s),(r*.55,.135*s),(.001,.135*s)][::(1 if s>0 else -1)],64)
    for zz,rr,w in((-.034,1.11,.010),(.034,1.11,.010),(.105,.63,.007)): tube('VANG',[(r*rr*math.cos(t/32*pi),r*rr*math.sin(t/32*pi),z+zz*s) for t in range(65)],w,8)
    for k in range(24): a=2*pi*k/24;ball('VANG',(r*1.115*math.cos(a),r*1.115*math.sin(a),z),.011,8)
dui(TOP+.03,1,PR[0][0]*1.12);dui(BOT-.03,-1,PR[-1][0]*1.16)
ztop=TOP+.17;ball('VANG',(0,0,ztop+.02),.045,20);tube('VANG',[(.042*math.cos(t/16*pi),0,ztop+.10+.055*math.sin(t/16*pi)) for t in range(33)],.011,8)
for s in(-1,1): tube('CHI',[(s*.010*math.cos(t*.9),s*.010*math.sin(t*.9),ztop+.14+t*.03) for t in range(130)],.0085,6)
flush();THAN=[o for o in bpy.data.objects if o.type=='MESH']
# dây nối, hạt ngọc, nút đồng tâm, tua
z0=BOT-.17;ball('VANG',(0,0,z0-.02),.040,20);cyl('CHI',(0,0,z0),(0,0,z0-.16),.010);ball('NGOC',(0,0,z0-.17),.062,24);lathe('VANG',(0,0,z0-.17),[(.03,-.060),(.045,-.066),(.03,-.072)],24);lathe('VANG',(0,0,z0-.17),[(.03,.060),(.045,.066),(.03,.072)],24)
zk=z0-.36
for i in range(-2,3): # nút thắt đồng tâm: các vòng chỉ đan chéo
    for sg in(-1,1):
        o=i*.040;pts=[];l=.105
        for (t,e) in((-l,-1),(l,1)): pass
        c,s_=math.cos(pi/4*sg),math.sin(pi/4*sg)
        pp=[(-l,o),(-l*.5,o),(0,o),(l*.5,o),(l,o)]
        tube('CHI',[(x*c-y*s_,-.012*math.sin(j*pi/1+i)+.004*sg,zk+x*s_+y*c) for j,(x,y) in enumerate(pp)],.0155,8)
        for e in(-1,1): a=[(e*(l+.018*math.sin(q/6*pi)),o-.02+.04*q/6) for q in range(7)];tube('CHI',[(x*c-y*s_,0,zk+x*s_+y*c) for x,y in a],.0145,8)
cyl('CHI',(0,0,z0-.22),(0,0,z0-.27),.010);cyl('CHI',(0,0,zk-.13),(0,0,zk-.24),.010);zt=zk-.25
lathe('VANG',(0,0,zt),[(.001,.03),(.030,.03),(.052,.005),(.056,-.05),(.050,-.075),(.001,-.075)],32)
for k in range(5): tube('CHI' if k%2 else 'CHIV',[(.057*math.cos(t/16*pi),.057*math.sin(t/16*pi),zt-.085-k*.012) for t in range(33)],.0075,6)
for k in range(420): # chỉ tua
    a=R_.uniform(0,2*pi);q=math.sqrt(R_.random());l=.82*R_.uniform(.95,1.02);dx,dy=R_.uniform(-1,1)*.012,R_.uniform(-1,1)*.012;pts=[]
    for i in range(9): t=i/8;rr=.050*q*(1+.55*math.sin(pi*min(1,t*1.6)*.5)+.25*t);pts.append((rr*math.cos(a)+dx*t+.004*math.sin(t*9+k),rr*math.sin(a)+dy*t,zt-.10-l*t))
    tube('CHIV' if k%6==0 else 'CHI',pts,.0036,4)
flush();TUA=[o for o in bpy.data.objects if o.type=='MESH' and o not in THAN]
light('POINT',(0,0,-.10),12.5,(1,.58,.24),.17)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;N=nt.nodes;L=nt.links;bg=N['Background'];tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0]);r=N.new('ShaderNodeValToRGB');mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-1;L.new(sp.outputs[2],mr.inputs[0]);L.new(mr.outputs[0],r.inputs[0]);e=r.color_ramp.elements
e[0].color=(.10,.016,.010,1);e[1].color=(.55,.30,.16,1);q=e.new(.45);q.color=(.14,.016,.010,1);q=e.new(.60);q.color=(.60,.26,.12,1);q=e.new(.72);q.color=(.10,.02,.012,1);L.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.85
light('AREA',(-3.2,-3.8,3.6),330,(1,.78,.54),.8,(0,0,0));light('AREA',(3.4,1.6,1.0),130,(1,.36,.14),1.2,(0,0,-.2));light('AREA',(-3.0,2.2,.6),60,(1,.45,.2),1.0,(0,0,0))
# máy ảnh nhìn hơi từ dưới lên, như người đứng ngước nhìn đèn
camera((0,-11,-.95),(0,0,-.42),50);c=S.camera.data;c.sensor_fit='HORIZONTAL';WR=2.56;c.sensor_width=36;c.lens=36*11.0/WR;HR=2.0
k=float(ARG.get('k',1));w_=int(480*k);h_=int(960*k);S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';sp=int(ARG.get('spp',128))
print('TREO',project((0,0,ztop+.14)),'TUA',project((0,0,z0)),'TAM',project((0,0,0)),'RONG',[project((x,0,0))[0] for x in(-1,1)])
for l,on,off in(('than',THAN,TUA),('tua',TUA,THAN)):
    for o in on:o.visible_camera=True
    for o in off:o.visible_camera=False
    t=f'dl_{KD}_{l}'+ARG.get('t','');render(t,w_,h_,sp,10);im=bpy.data.images.load(f'/tmp/r/out/{t}.exr');a=np.empty(w_*h_*4,np.float32);im.pixels.foreach_get(a);np.save(f'/tmp/r/out/{t}.npy',a.reshape(h_,w_,4)[::-1].copy())
