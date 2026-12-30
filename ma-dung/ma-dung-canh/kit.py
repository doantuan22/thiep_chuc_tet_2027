# Bộ dựng hình dùng chung: lưới, mái ngói, vật liệu, nước, trời, xuất ảnh
import bpy, math, random, sys, os, time
import numpy as np
from mathutils import Vector, Matrix
from mathutils import noise as mnoise
pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
V=Vector

def lerp(a,b,t): return a+(b-a)*t
class Mesh:
    all={}
    def __init__(s,mat): s.v=[];s.f=[];s.mat=mat;s.smooth=[]
    @staticmethod
    def of(mat):
        if mat not in Mesh.all: Mesh.all[mat]=Mesh(mat)
        return Mesh.all[mat]
def add(mat,verts,faces,smooth=False,M=None):
    m=Mesh.of(mat);o=len(m.v)
    if M is not None: verts=[M@V(p) for p in verts]
    m.v.extend([tuple(p) for p in verts]);m.f.extend([tuple(i+o for i in f) for f in faces]);m.smooth.extend([smooth]*len(faces))
def box(mat,c,s,rz=0,M=None,taper=(1,1)):
    x,y,z=s[0]/2,s[1]/2,s[2]/2;tx,ty=taper
    vs=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x*tx,-y*ty,z),(x*tx,-y*ty,z),(x*tx,y*ty,z),(-x*tx,y*ty,z)]
    T=Matrix.Translation(V(c))@Matrix.Rotation(rz,4,'Z')
    if M is not None: T=M@T
    add(mat,vs,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],False,T)
def frame(d,up=V((0,0,1))):
    d=d.normalized();s=d.cross(up)
    if s.length<1e-4: s=d.cross(V((0,1,0)))
    s.normalize();return s,s.cross(d)
def tube(mat,pts,r,seg=8,caps=True,M=None,up=V((0,0,1)),smooth=True,flat=1.0):
    pts=[V(p) for p in pts];n=len(pts)
    if n<2: return
    rf=r if callable(r) else (lambda t:r)
    vs=[];fs=[]
    for i,p in enumerate(pts):
        d=(pts[min(i+1,n-1)]-pts[max(i-1,0)]);a,b=frame(d,up);R=rf(i/(n-1))
        for k in range(seg):
            t=2*pi*k/seg;vs.append(p+a*math.cos(t)*R+b*math.sin(t)*R*flat)
    for i in range(n-1):
        for k in range(seg):
            q=(k+1)%seg;fs.append((i*seg+k,i*seg+q,(i+1)*seg+q,(i+1)*seg+k))
    if caps: fs.append(tuple(range(seg-1,-1,-1)));fs.append(tuple(range((n-1)*seg,n*seg)))
    add(mat,vs,fs,smooth,M)
def cyl(mat,p0,p1,r,r2=None,seg=12,M=None): tube(mat,[p0,p1],(lambda t:lerp(r,r if r2 is None else r2,t)),seg,True,M)
def lathe(mat,c,prof,seg=16,M=None,smooth=True):
    vs=[];fs=[];n=len(prof)
    for (r,z) in prof:
        for k in range(seg): t=2*pi*k/seg;vs.append((c[0]+r*math.cos(t),c[1]+r*math.sin(t),c[2]+z))
    for i in range(n-1):
        for k in range(seg): q=(k+1)%seg;fs.append((i*seg+k,i*seg+q,(i+1)*seg+q,(i+1)*seg+k))
    add(mat,vs,fs,smooth,M)
def ball(mat,c,r,seg=12,sz=1,M=None): lathe(mat,c,[(max(1e-3,r*math.sin(pi*i/seg)),-r*sz*math.cos(pi*i/seg)) for i in range(seg+1)],seg,M)
def bez(P,n=12):
    """P: danh sách điểm neo và điểm điều khiển kiểu cubic: p0,c1,c2,p1,c1,c2,p2..."""
    o=[]
    for i in range(0,len(P)-1,3):
        a,b,c,d=[np.array(q,float) for q in P[i:i+4]]
        for k in range(n):
            t=k/n;o.append(tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d))
    o.append(tuple(P[-1]));return o
def spline(P,n=10,closed=False):
    P=[np.array(p,float) for p in P];N=len(P);o=[];R=range(N if closed else N-1)
    for i in R:
        g=(lambda j:P[j%N]) if closed else (lambda j:P[max(0,min(N-1,j))])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n):
            t=k/n;o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    if not closed:o.append(tuple(P[-1]))
    return o
from mathutils.geometry import tessellate_polygon
def plate(mat,poly,y0,y1,bev=.0,M=None,plane='xz',dome=0):
    """tấm phẳng cắt theo đường viền poly (x,z), dày từ y0 tới y1, vát mép bev"""
    P=[p for i,p in enumerate(poly) if (abs(p[0]-poly[i-1][0])+abs(p[1]-poly[i-1][1]))>1e-5]
    ar=sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P)))
    if ar<0: P=P[::-1]
    n=len(P)
    def inset(d):
        o=[]
        for i in range(n):
            a,b,c=V(P[i-1]),V(P[i]),V(P[(i+1)%n]);u=(b-a).normalized();w=(c-b).normalized();nn=V((-u.y-w.y,u.x+w.x))
            L=nn.length
            if L<.3: o.append(b)
            else: o.append(b+nn/L*min(d/max(.45,L/2),d*2))
        return o
    q=inset(bev) if bev else [V(p) for p in P]
    tri=tessellate_polygon([[V((p[0],p[1],0)) for p in P]])
    mk=(lambda p,y:(p[0],y,p[1])) if plane=='xz' else ((lambda p,y:(y,p[0],p[1])) if plane=='yz' else (lambda p,y:(p[0],p[1],y)))
    vs=[mk(p,y0+(bev if y1>y0 else -bev)) for p in P]+[mk(p,y1-(bev if y1>y0 else -bev)) for p in P]+[mk(p,y0) for p in q]+[mk(p,y1) for p in q]
    fs=[]
    for i in range(n):
        j=(i+1)%n;fs.append((i,j,n+j,n+i))
        if bev: fs.append((2*n+i,2*n+j,j,i));fs.append((n+i,n+j,3*n+j,3*n+i))
    b=2*n if bev else 0;c=3*n if bev else n
    for t in tri: fs.append((b+t[0],b+t[1],b+t[2]));fs.append((c+t[2],c+t[1],c+t[0]))
    add(mat,vs,fs,False,M)

# ---------- mái ngói truyền thống ----------
def roof(tile,edge,cx,cy,z0,a,b,h,r,lift=.5,step=.3,rib=.07,M=None,pr=1.5,gable=0,sides='nsew',cap=.12,curl=True,under=None):
    """mái bốn phía: nửa rộng a, nửa sâu b, cao h, nửa bờ nóc r; gable: phần đầu hồi (0..1) như mái chồng Huế"""
    prof=lambda t:h*(t*.55+.45*t**2.2)
    def liftf(s,t): return lift*max(0,s)**5*(1-t)**2.2
    def P(side,x,t):
        if side in 'ns':
            sg=-1 if side=='s' else 1;m=lerp(a,r,t);s=abs(x)/max(1e-6,m);return V((cx+x,cy+sg*b*(1-t),z0+prof(t)+liftf(min(1,s),t)))
        sg=1 if side=='e' else -1;m=b*(1-t);s=abs(x)/max(1e-6,m) if m>1e-6 else 0;return V((cx+sg*lerp(a,r,t),cy+x,z0+prof(t)+liftf(min(1,s),t)))
    N=14
    for sd in sides:
        half0=a if sd in 'ns' else b;half1=r if sd in 'ns' else 0
        K=20;vs=[];fs=[]
        for i in range(N+1):
            t=i/N;m=lerp(half0,half1,t)
            for k in range(K+1): vs.append(P(sd,lerp(-m,m,k/K),t))
        for i in range(N):
            for k in range(K): fs.append((i*(K+1)+k,i*(K+1)+k+1,(i+1)*(K+1)+k+1,(i+1)*(K+1)+k))
        add(tile,vs,fs,True,M)
        if under:
            add(under,[v-V((0,0,.12)) for v in vs],[f[::-1] for f in fs],True,M)
        n=int(2*half0/step)
        for j in range(n+1):
            x=-half0+2*half0*(j+.5)/(n+1)
            tm=1 if abs(x)<=half1 else (half0-abs(x))/(half0-half1)
            if tm<.04: continue
            k=max(3,int(N*tm*.7));tube(tile,[P(sd,x,tm*i/k)+V((0,0,rib*.45)) for i in range(k+1)],rib,5,True,M)
            p=P(sd,x,0);ball(edge,(p.x,p.y,p.z+rib*.3),rib*1.15,5,1,M)
    # bờ quyết ở bốn góc, bờ nóc
    for sx in(-1,1):
        for sy in(-1,1):
            sd='s' if sy<0 else 'n'
            if sd not in sides: continue
            pts=[P(sd,sx*lerp(a,r,i/12),i/12)+V((0,0,cap*.7)) for i in range(13)]
            tube(edge,pts,lambda t:cap*(1.05-.1*t),6,True,M)
            if curl:
                p=pts[0];d=(pts[0]-pts[1]).normalized();q=[p]
                for k in range(1,9): ang=k/8*2.6;q.append(p+d*(cap*3.2*math.sin(ang*.9))+V((0,0,cap*3.4*(1-math.cos(ang)))))
                tube(edge,q,lambda t:cap*(1-.75*t),6,True,M)
    top=z0+h
    if r>.05:
        tube(edge,[(cx-r-.1,cy,top+cap*1.8),(cx-r*.5,cy,top+cap*.9),(cx,cy,top+cap*.75),(cx+r*.5,cy,top+cap*.9),(cx+r+.1,cy,top+cap*1.8)],cap*1.25,6,True,M)
    return top
def rong_nho(mat,c,s,dirx=1,M=None):
    """đầu đao hình rồng cách điệu trên bờ nóc"""
    x,y,z=c
    pts=spline([(0,0),(.35,.25),(.25,.75),(-.15,.95),(-.45,1.25),(-.2,1.6),(.2,1.55)],6)
    tube(mat,[(x+dirx*p[0]*s,y,z+p[1]*s) for p in pts],lambda t:s*(.17-.12*t),6,True,M)
    for k,(px,pz,l,an) in enumerate([(.3,.4,.5,.2),(.15,.85,.45,.9),(-.3,1.15,.4,1.9),(-.35,1.4,.35,2.4)]):
        tube(mat,[(x+dirx*(px+math.cos(an)*l*q)*s,y,z+(pz+math.sin(an)*l*q)*s) for q in(0,.5,1)],lambda t:s*(.08*(1-t)+.01),5,True,M)

# ---------- vật liệu ----------
HAZE=dict(col=(.20,.035,.028),d=0.0,h=0)
def mat(name,col,rough=.6,metal=0,emit=0,ecol=None,noise=0,nscale=2.,bump=0,bscale=8.,spec=.5,haze=True,brick=None,streak=0,coat=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;N.clear()
    out=N.new('ShaderNodeOutputMaterial');b=N.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    b.inputs['Specular IOR Level'].default_value=spec
    if coat: b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12
    geo=N.new('ShaderNodeNewGeometry')
    if noise or streak:
        mp=N.new('ShaderNodeMapping');L.new(geo.outputs['Position'],mp.inputs[0]);mp.inputs['Scale'].default_value=(1,1,.25 if streak else 1)
        t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=nscale;t.inputs['Detail'].default_value=8;t.inputs['Roughness'].default_value=.65;L.new(mp.outputs[0],t.inputs['Vector'])
        r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.3;r.inputs['From Max'].default_value=.7;r.inputs['To Min'].default_value=1-max(noise,streak);r.inputs['To Max'].default_value=1+max(noise,streak)*.5;L.new(t.outputs['Fac'],r.inputs[0])
        mx=N.new('ShaderNodeVectorMath');mx.operation='SCALE';mx.inputs[0].default_value=col;L.new(r.outputs[0],mx.inputs['Scale']);L.new(mx.outputs[0],b.inputs['Base Color'])
    if brick:
        bt=N.new('ShaderNodeTexBrick');bt.inputs['Scale'].default_value=brick;bt.inputs['Color1'].default_value=(*col,1);bt.inputs['Color2'].default_value=(*[c*.6 for c in col],1);bt.inputs['Mortar'].default_value=(*[c*1.5+.02 for c in col],1);bt.inputs['Mortar Size'].default_value=.018
        sp=N.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Position'],sp.inputs[0]);ad=N.new('ShaderNodeMath');L.new(sp.outputs[0],ad.inputs[0]);L.new(sp.outputs[1],ad.inputs[1]);cb=N.new('ShaderNodeCombineXYZ');L.new(ad.outputs[0],cb.inputs[0]);L.new(sp.outputs[2],cb.inputs[1]);L.new(cb.outputs[0],bt.inputs['Vector']);L.new(bt.outputs['Color'],b.inputs['Base Color'])
    if bump:
        t2=N.new('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=bscale;t2.inputs['Detail'].default_value=6;L.new(geo.outputs['Position'],t2.inputs['Vector'])
        bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=min(1,bump);bp.inputs['Distance'].default_value=.15*max(1,bump);L.new(t2.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    if emit: b.inputs['Emission Color'].default_value=(*(ecol or col),1);b.inputs['Emission Strength'].default_value=emit
    sh=b.outputs[0]
    if haze and HAZE['d']>0:
        cd=N.new('ShaderNodeCameraData');mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=-HAZE['d'];L.new(cd.outputs['View Distance'],mu.inputs[0]);ex=N.new('ShaderNodeMath');ex.operation='EXPONENT';L.new(mu.outputs[0],ex.inputs[0])
        em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*HAZE['col'],1);em.inputs[1].default_value=1
        mix=N.new('ShaderNodeMixShader');L.new(ex.outputs[0],mix.inputs[0]);L.new(em.outputs[0],mix.inputs[1]);L.new(sh,mix.inputs[2]);sh=mix.outputs[0]
    L.new(sh,out.inputs[0]);return name
def longden(name,edge,core,e):
    """vải lồng đèn: giữa sáng vàng, rìa đỏ đậm"""
    mat(name,(edge[0]*.5,edge[1]*.5,edge[2]*.5),.6,emit=1,haze=False);m=bpy.data.materials[name];N=m.node_tree.nodes;L=m.node_tree.links;b=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]
    w=N.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;r=N.new('ShaderNodeValToRGB');L.new(w.outputs['Facing'],r.inputs[0]);q=r.color_ramp.elements;q[0].position=0;q[0].color=(*[c*e for c in core],1);q[1].position=.92;q[1].color=(*[c*e*.16 for c in edge],1);x=q.new(.45);x.color=(*[c*e*.55 for c in edge],1)
    L.new(r.outputs[0],b.inputs['Emission Color']);return name
def facade(name,cw=3.2,ch=3.4,lit=.45,e=3.,base=(.05,.02,.02),cols=((1,.45,.14),(1,.78,.45)),pane=(.62,.55),seed=0,line=0,rough=.25):
    """mặt nhà cao tầng: ô cửa sáng tối ngẫu nhiên, tính ngay trong vật liệu"""
    mat(name,base,rough,.2,emit=1,ecol=(0,0,0));m=bpy.data.materials[name];nt=m.node_tree;N=nt.nodes;L=nt.links;b=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]
    def M(op,a,c=None):
        n=N.new('ShaderNodeMath');n.operation=op
        for i,q in enumerate((a,c)):
            if q is None: continue
            if isinstance(q,(int,float)): n.inputs[i].default_value=q
            else: L.new(q,n.inputs[i])
        return n.outputs[0]
    g=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],sp.inputs[0]);u=M('DIVIDE',M('ADD',sp.outputs[0],sp.outputs[1]),cw);v=M('DIVIDE',sp.outputs[2],ch)
    fu,fv=M('FRACT',u),M('FRACT',v);mask=M('MULTIPLY',M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',fu,.5)),pane[0]/2),M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',fv,.5)),pane[1]/2))
    cb=N.new('ShaderNodeCombineXYZ');L.new(M('FLOOR',u),cb.inputs[0]);L.new(M('FLOOR',v),cb.inputs[1]);cb.inputs[2].default_value=seed+.5;wn=N.new('ShaderNodeTexWhiteNoise');L.new(cb.outputs[0],wn.inputs['Vector'])
    # cả tầng cùng sáng một phần, cho nhịp tự nhiên
    c2=N.new('ShaderNodeCombineXYZ');L.new(M('FLOOR',v),c2.inputs[1]);c2.inputs[0].default_value=seed*3.1;L.new(M('FLOOR',M('DIVIDE',u,5)),c2.inputs[2]);w2=N.new('ShaderNodeTexWhiteNoise');L.new(c2.outputs[0],w2.inputs['Vector'])
    pr=M('ADD',M('MULTIPLY',wn.outputs['Value'],.6),M('MULTIPLY',w2.outputs['Value'],.4));on=M('LESS_THAN',pr,lit*.82+.09);sn=N.new('ShaderNodeSeparateColor');L.new(wn.outputs['Color'],sn.inputs[0]);st=M('MULTIPLY',M('MULTIPLY',mask,on),M('MULTIPLY',M('ADD',M('MULTIPLY',sn.outputs[1],.85),.15),e))
    ns=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],ns.inputs[0]);st=M('MULTIPLY',st,M('LESS_THAN',M('ABSOLUTE',ns.outputs[2]),.6))
    if line: st=M('ADD',st,M('MULTIPLY',M('LESS_THAN',fv,.09),line))
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(sn.outputs[2],mx.inputs['Factor']);mx.inputs['A'].default_value=(*cols[0],1);mx.inputs['B'].default_value=(*cols[1],1);L.new(mx.outputs['Result'],b.inputs['Emission Color']);L.new(st,b.inputs['Emission Strength']);return name
def glow(name,col,e): return mat(name,(0,0,0),emit=e,ecol=col,haze=False)

def water(z=0,size=4000,col=(.012,.003,.004),rough=.06,scale=.35,strength=.35,stretch=3.0,cy=0):
    m=bpy.data.materials.new('nuoc');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links
    b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.9;b.inputs['IOR'].default_value=1.45
    g=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/stretch,1,1);L.new(g.outputs['Position'],mp.inputs[0])
    t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=5;t.inputs['Roughness'].default_value=.55;L.new(mp.outputs[0],t.inputs['Vector'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=strength;bp.inputs['Distance'].default_value=.5/scale*.12;L.new(t.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    me=bpy.data.meshes.new('nuoc');me.from_pydata([(-size,-size+cy,z),(size,-size+cy,z),(size,size+cy,z),(-size,size+cy,z)],[],[(0,1,2,3)]);me.materials.append(m);ob=bpy.data.objects.new('nuoc',me);S.collection.objects.link(ob)

def sky(top=(.010,.0016,.004),mid=(.050,.0075,.011),low=(.30,.055,.028),cloud=.5,stars=True,seed=0,cs=2.2,glowaz=None):
    w=bpy.data.worlds.new('troi');S.world=w;w.use_nodes=True;nt=w.node_tree;N=nt.nodes;L=nt.links;N.clear()
    out=N.new('ShaderNodeOutputWorld');bg=N.new('ShaderNodeBackground');L.new(bg.outputs[0],out.inputs[0])
    tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0])
    r=N.new('ShaderNodeValToRGB');L.new(sp.outputs[2],r.inputs[0]);e=r.color_ramp.elements;e[0].position=0;e[0].color=(*low,1);e[1].position=1;e[1].color=(*top,1)
    x=e.new(.09);x.color=(*[lerp(l,m,.55) for l,m in zip(low,mid)],1);x=e.new(.24);x.color=(*mid,1);x=e.new(.6);x.color=(*[lerp(m,t,.7) for m,t in zip(mid,top)],1)
    last=r.outputs[0]
    if cloud:
        # mây kéo dẹt về chân trời, sáng nhẹ từ ánh đèn bên dưới
        dv=N.new('ShaderNodeMath');dv.operation='ADD';dv.inputs[1].default_value=.16;L.new(sp.outputs[2],dv.inputs[0]);cx=N.new('ShaderNodeMath');cx.operation='DIVIDE';L.new(sp.outputs[0],cx.inputs[0]);L.new(dv.outputs[0],cx.inputs[1]);cy=N.new('ShaderNodeMath');cy.operation='DIVIDE';L.new(sp.outputs[1],cy.inputs[0]);L.new(dv.outputs[0],cy.inputs[1])
        cb=N.new('ShaderNodeCombineXYZ');L.new(cx.outputs[0],cb.inputs[0]);L.new(cy.outputs[0],cb.inputs[1]);cb.inputs[2].default_value=seed*3.7
        t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=cs*.4;t.inputs['Detail'].default_value=9;t.inputs['Roughness'].default_value=.58;t.inputs['Distortion'].default_value=.35;L.new(cb.outputs[0],t.inputs['Vector'])
        m=N.new('ShaderNodeMapRange');m.inputs['From Min'].default_value=.46;m.inputs['From Max'].default_value=.78;m.interpolation_type='SMOOTHSTEP';L.new(t.outputs['Fac'],m.inputs[0])
        cl=N.new('ShaderNodeMix');cl.data_type='RGBA';cl.blend_type='ADD';fa=N.new('ShaderNodeMath');fa.operation='MULTIPLY';fa.inputs[1].default_value=cloud;L.new(m.outputs[0],fa.inputs[0]);L.new(fa.outputs[0],cl.inputs['Factor']);L.new(last,cl.inputs['A']);cl.inputs['B'].default_value=(.115,.020,.018,1);last=cl.outputs['Result']
    if stars:
        v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=95;L.new(tc.outputs['Generated'],v.inputs['Vector']);lt=N.new('ShaderNodeMapRange');lt.inputs['From Min'].default_value=.055;lt.inputs['From Max'].default_value=.02;lt.inputs['To Max'].default_value=1;L.new(v.outputs['Distance'],lt.inputs[0])
        wn=N.new('ShaderNodeTexWhiteNoise');L.new(v.outputs['Position'],wn.inputs['Vector']);pw=N.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=9;L.new(wn.outputs['Value'],pw.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(lt.outputs[0],mu.inputs[0]);L.new(pw.outputs[0],mu.inputs[1]);hz=N.new('ShaderNodeMapRange');hz.inputs['From Min'].default_value=.15;hz.inputs['From Max'].default_value=.5;L.new(sp.outputs[2],hz.inputs[0]);m2=N.new('ShaderNodeMath');m2.operation='MULTIPLY';L.new(mu.outputs[0],m2.inputs[0]);L.new(hz.outputs[0],m2.inputs[1])
        st=N.new('ShaderNodeMix');st.data_type='RGBA';st.blend_type='ADD';L.new(m2.outputs[0],st.inputs['Factor']);L.new(last,st.inputs['A']);st.inputs['B'].default_value=(1.3,1.0,.7,1);last=st.outputs['Result']
    L.new(last,bg.inputs[0]);return bg
def light(kind,loc,e,col=(1,.62,.28),size=1.,to=None,spot=60,blend=.6):
    l=bpy.data.lights.new('d',kind);l.energy=e;l.color=col
    if kind=='AREA': l.size=size
    elif kind=='SUN': l.angle=size
    else: l.shadow_soft_size=size
    if kind=='SPOT': l.spot_size=math.radians(spot);l.spot_blend=blend
    o=bpy.data.objects.new('d',l);o.location=loc;o.visible_camera=False;o.visible_glossy=(kind=='SUN')
    if to is not None: o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler()
    S.collection.objects.link(o);return o
def camera(loc,to,lens=35,shift=(0,0)):
    c=bpy.data.cameras.new('c');c.lens=lens;c.clip_end=9000;c.shift_x,c.shift_y=shift;o=bpy.data.objects.new('c',c);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);S.camera=o;return o
def flush():
    for name,m in Mesh.all.items():
        me=bpy.data.meshes.new(name);me.from_pydata(m.v,[],m.f);me.materials.append(bpy.data.materials[name]);me.polygons.foreach_set('use_smooth',m.smooth);me.update();S.collection.objects.link(bpy.data.objects.new(name,me))
    Mesh.all.clear()
def project(p):
    from bpy_extras.object_utils import world_to_camera_view as w
    bpy.context.view_layer.update();q=w(S,S.camera,V(p));return q.x,1-q.y,q.z
def dimmer(k=.10,e=.16):
    """bản lúc đèn chưa lên"""
    for l in bpy.data.lights: l.energy*=k*(6 if l.type=='SUN' else 1)
    for m in bpy.data.materials:
        for n in m.node_tree.nodes:
            if n.type!='BSDF_PRINCIPLED': continue
            s=n.inputs['Emission Strength']
            if s.is_linked:
                L=m.node_tree.links;src=s.links[0].from_socket;q=m.node_tree.nodes.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=e;L.new(src,q.inputs[0]);L.new(q.outputs[0],s)
            else: s.default_value*=e
def render(name,w=1800,h=1012,spp=96,bounces=6):
    if ARG.get('dim'): dimmer()
    flush();S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.max_bounces=bounces;c.diffuse_bounces=2;c.glossy_bounces=3;c.transmission_bounces=2;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4;c.sample_clamp_direct=0;c.use_adaptive_sampling=True;c.adaptive_threshold=.02
    try:c.denoiser='OPENIMAGEDENOISE'
    except Exception as e:print(e)
    S.render.resolution_x=w;S.render.resolution_y=h;S.render.resolution_percentage=100;S.view_settings.view_transform='Raw' if 'Raw' in [i.identifier for i in S.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Standard'
    S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='32';S.render.filepath=f'/tmp/r/out/{name}.exr'
    t=time.time();bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(S.render.filepath);a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a);a=a.reshape(h,w,4)[::-1,:,:3].copy();np.save(f'/tmp/r/out/{name}.npy',a);print(name,'render',round(time.time()-t),'s')
    return a
ARG=dict(a.split('=') for a in sys.argv[1:] if '=' in a)
# khung dọc cho điện thoại: lấy một cửa sổ (tâm cx, rộng f) của khung ngang, nới lên trời
DOC=dict(danang=(.55,.60,0),hoian=(.485,.66,.02),hanoi=(.52,.58,.0),hue=(.50,.66,.0),saigon=(.42,.67,0),halong=(.40,.63,0),lich=(.5,.40,.0))
def go(name):
    if ARG.get('doc'):
        cx,f,ex=DOC[name];c=S.camera.data;c.sensor_fit='HORIZONTAL';L=c.lens;c.lens=L/f;r=1500/960;by=-.2811-ex;c.shift_x=c.shift_x+(cx-.5)/f;c.shift_y=(by+f*r/2)/f+c.shift_y;k=float(ARG.get('k',1));return render(name+ARG.get('t',''),int(960*k),int(1500*k),int(ARG.get('spp',96)))
    k=float(ARG.get('k',1));return render(name+ARG.get('t',''),int(1800*k),int(1012*k),int(ARG.get('spp',96)))

# ================= VẬT LIỆU CŨ KỸ (bản 5): nhiều lớp màu, vệt mưa, bẩn khe, mòn cạnh, cạnh vát lúc tô bóng =================
class NB:
    """viết nút vật liệu cho gọn"""
    def __init__(s,nt): s.nt=nt;s.N=nt.nodes;s.L=nt.links;g=s.N.new('ShaderNodeNewGeometry');s.pos=g.outputs['Position'];s.nor=g.outputs['Normal'];s.tn=g.outputs['True Normal']
    def lk(s,a,sock):
        if a is None: return
        if isinstance(a,(int,float)): sock.default_value=a
        elif isinstance(a,tuple): sock.default_value=a if len(a)==len(sock.default_value) else (*a,1)
        else: s.L.new(a,sock)
    def m(s,op,a,b=None,c=None,cl=False):
        n=s.N.new('ShaderNodeMath');n.operation=op;n.use_clamp=cl
        for q,i in zip((a,b,c),n.inputs): s.lk(q,i)
        return n.outputs[0]
    def noise(s,sc,det=6,rg=.6,st=(1,1,1),dis=0,off=0):
        mp=s.N.new('ShaderNodeMapping');s.L.new(s.pos,mp.inputs[0]);mp.inputs['Scale'].default_value=st;mp.inputs['Location'].default_value=(off,off*1.7,off*.6);t=s.N.new('ShaderNodeTexNoise');s.L.new(mp.outputs[0],t.inputs['Vector']);t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=det;t.inputs['Roughness'].default_value=rg;t.inputs['Distortion'].default_value=dis;return t.outputs['Fac']
    def ramp(s,v,a,b,lo=0.,hi=1.,sm=True):
        r=s.N.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP' if sm else 'LINEAR';s.lk(v,r.inputs[0]);r.inputs['From Min'].default_value=a;r.inputs['From Max'].default_value=b;r.inputs['To Min'].default_value=lo;r.inputs['To Max'].default_value=hi;return r.outputs[0]
    def mix(s,f,a,b,bl='MIX'):
        n=s.N.new('ShaderNodeMix');n.data_type='RGBA';n.blend_type=bl;s.lk(f,n.inputs['Factor']);s.lk(a,n.inputs['A']);s.lk(b,n.inputs['B']);return n.outputs['Result']
    def sep(s,v): n=s.N.new('ShaderNodeSeparateXYZ');s.L.new(v,n.inputs[0]);return n.outputs
    def ao(s,d,n_=4,inside=False): n=s.N.new('ShaderNodeAmbientOcclusion');n.samples=n_;n.inputs['Distance'].default_value=d;n.inside=inside;return n.outputs['AO']
    def bevel(s,r): n=s.N.new('ShaderNodeBevel');n.samples=3;n.inputs['Radius'].default_value=r;return n.outputs[0]
    def dot(s,a,b): n=s.N.new('ShaderNodeVectorMath');n.operation='DOT_PRODUCT';s.L.new(a,n.inputs[0]);s.L.new(b,n.inputs[1]);return n.outputs['Value']
    def bump(s,h,st,dist,nor=None): n=s.N.new('ShaderNodeBump');n.inputs['Strength'].default_value=st;n.inputs['Distance'].default_value=dist;s.L.new(h,n.inputs['Height']);s.lk(nor,n.inputs['Normal']);return n.outputs[0]
def cu(name,col,col2=None,rough=.8,dirt=(.030,.020,.014),streak=.6,crev=.7,aod=.5,edge=.25,bev=.03,patch=.5,ps=.8,fine=6.,bump=.35,bd=.02,moss=0,mosscol=(.035,.045,.014),metal=0,spec=.4,coat=0,lines=None,base=None,haze=True,trans=0,wash=0,emit=0,ecol=None):
    """lines=(kiểu,cỡ x,cỡ z,độ sâu): gạch/ván/tấm; base=(z thấp,z cao): càng gần chân càng ẩm tối"""
    mat(name,col,rough,metal,emit,ecol,spec=spec,haze=haze,coat=coat);m=bpy.data.materials[name];b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0];q=NB(m.node_tree)
    col2=col2 or tuple(c*.55 for c in col);big=q.noise(ps*.35,5,.55,off=3);mid=q.noise(ps*1.6,8,.68,dis=.4,off=11);fi=q.noise(fine,7,.7,off=23)
    c=q.mix(q.ramp(q.m('ADD',q.m('MULTIPLY',big,.55),q.m('MULTIPLY',mid,.45)),.5-.16*1,.5+.16),col,q.mix(patch,col,col2))
    c=q.mix(q.ramp(fi,.35,.75,0,.35),c,tuple(x*.55 for x in col2))
    h=q.m('ADD',q.m('MULTIPLY',fi,.6),q.m('MULTIPLY',mid,.8))
    if lines:
        kd,lx,lz,ld=lines;p=q.sep(q.pos);u=q.m('ADD',p[0],p[1])
        cb=q.N.new('ShaderNodeCombineXYZ');bt=q.N.new('ShaderNodeTexBrick');bt.offset=.5 if kd=='gach' else (.37 if kd=='van' else .0);bt.inputs['Scale'].default_value=1
        warp=q.m('MULTIPLY',q.m('SUBTRACT',q.noise(1.3,3,.5,off=5),.5),.06 if kd!='tam' else 0);q.L.new(u,cb.inputs[0]);q.L.new(q.m('ADD',p[2],warp),cb.inputs[1]);q.L.new(cb.outputs[0],bt.inputs['Vector'])
        bt.inputs['Brick Width'].default_value=lx;bt.inputs['Row Height'].default_value=lz;bt.inputs['Mortar Size'].default_value=ld;bt.inputs['Mortar Smooth'].default_value=.4;bt.inputs['Bias'].default_value=0;bt.inputs['Color1'].default_value=(.62,.62,.62,1);bt.inputs['Color2'].default_value=(1.12,1.12,1.12,1);bt.inputs['Mortar'].default_value=(.32,.30,.28,1)
        c=q.mix(.85,c,bt.outputs['Color'],'MULTIPLY');h=q.m('SUBTRACT',h,q.m('MULTIPLY',bt.outputs['Fac'],1.6))
    nz=q.sep(q.nor)[2];wall=q.ramp(q.m('ABSOLUTE',nz),.85,.35)
    if streak:
        s1=q.noise(1.,7,.62,st=(2.6*ps**.5,2.6*ps**.5,.14),off=31);s2=q.noise(1.,5,.6,st=(7,7,.35),off=41);sm=q.m('MULTIPLY',q.ramp(q.m('ADD',q.m('MULTIPLY',s1,.65),q.m('MULTIPLY',s2,.35)),.47,.66),wall);c=q.mix(q.m('MULTIPLY',sm,streak),c,dirt)
    if wash: # vệt vôi trắng chảy
        s3=q.noise(1.,6,.6,st=(3.2,3.2,.12),off=57);c=q.mix(q.m('MULTIPLY',q.m('MULTIPLY',q.ramp(s3,.58,.72),wall),wash),c,tuple(min(1,x*1.7+.05) for x in col))
    if crev: c=q.mix(q.m('MULTIPLY',q.ramp(q.m('ADD',q.ao(aod),q.m('MULTIPLY',q.m('SUBTRACT',mid,.5),.5)),.80,.30),crev),c,dirt)
    if moss: c=q.mix(q.m('MULTIPLY',q.ramp(q.m('ADD',nz,q.m('MULTIPLY',mid,1.3)),1.05,1.45),moss),c,mosscol)
    if base: p=q.sep(q.pos);c=q.mix(q.m('MULTIPLY',q.ramp(q.m('ADD',p[2],q.m('MULTIPLY',q.m('SUBTRACT',mid,.5),(base[1]-base[0])*1.2)),base[1],base[0]),.75),c,tuple(x*.7 for x in dirt))
    nn=None
    if bev:
        nn=q.bevel(bev)
        if edge: ed=q.m('MULTIPLY',q.ramp(q.dot(nn,q.tn),.985,.80),q.ramp(mid,.38,.62));c=q.mix(q.m('MULTIPLY',ed,edge),c,tuple(min(1,x*1.35+.03) for x in col))
    q.L.new(c,b.inputs['Base Color']);q.L.new(q.m('ADD',q.ramp(mid,.3,.7,rough-.13,rough+.10,False),q.ramp(fi,.3,.7,-.05,.05,False),cl=True),b.inputs['Roughness'])
    if bump: nn=q.bump(h,bump,bd,nn)
    if nn is not None: q.L.new(nn,b.inputs['Normal'])
    if trans: b.inputs['Transmission Weight'].default_value=0;b.inputs['Subsurface Weight'].default_value=0
    return name
def thep(name,col,rough=.42,tam=(2.4,1.7),wear=.5,dirt=(.10,.035,.008),haze=True,wav=.5):
    """tôn thép sơn: mối ghép tấm, mặt hơi phập phồng, vệt gỉ chảy, mòn cạnh"""
    mat(name,col,rough,.0,haze=haze,spec=.5,coat=.12);m=bpy.data.materials[name];b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0];b.inputs['Coat Roughness'].default_value=.3;q=NB(m.node_tree)
    big=q.noise(.16,4,.55,off=2);mid=q.noise(1.1,8,.66,dis=.5,off=9);fi=q.noise(9,6,.7,off=17);p=q.sep(q.pos)
    c=q.mix(q.ramp(big,.36,.64),col,tuple(x*y for x,y in zip(col,(.80,.66,.55))));c=q.mix(q.ramp(mid,.50,.72,0,.45),c,tuple(x*y for x,y in zip(col,(.62,.48,.40))))
    s1=q.noise(1.,7,.62,st=(1.7,1.7,.10),off=31);s2=q.noise(1.,5,.6,st=(5,5,.3),off=41);sm=q.ramp(q.m('ADD',q.m('MULTIPLY',s1,.6),q.m('MULTIPLY',s2,.4)),.50,.68);c=q.mix(q.m('MULTIPLY',sm,.55*wear*1.2),c,dirt)
    cb=q.N.new('ShaderNodeCombineXYZ');q.L.new(p[0],cb.inputs[0]);q.L.new(p[2],cb.inputs[1]);bt=q.N.new('ShaderNodeTexBrick');q.L.new(cb.outputs[0],bt.inputs['Vector']);bt.offset=.45;bt.inputs['Scale'].default_value=1;bt.inputs['Brick Width'].default_value=tam[0];bt.inputs['Row Height'].default_value=tam[1];bt.inputs['Mortar Size'].default_value=.012;bt.inputs['Mortar Smooth'].default_value=.2;bt.inputs['Color1'].default_value=(.88,.88,.88,1);bt.inputs['Color2'].default_value=(1.06,1.06,1.06,1);bt.inputs['Mortar'].default_value=(.45,.42,.38,1);c=q.mix(.9,c,bt.outputs['Color'],'MULTIPLY')
    c=q.mix(q.m('MULTIPLY',q.ramp(q.m('ADD',q.ao(1.1),q.m('MULTIPLY',q.m('SUBTRACT',mid,.5),.6)),.72,.25),.75),c,dirt)
    nn=q.bevel(.045);ed=q.ramp(q.dot(nn,q.tn),.985,.80);c=q.mix(q.m('MULTIPLY',q.m('MULTIPLY',ed,q.ramp(fi,.45,.6)),wear),c,(.12,.055,.03));c=q.mix(q.m('MULTIPLY',q.m('MULTIPLY',ed,q.ramp(fi,.5,.35)),.45),c,tuple(min(1,x*1.35) for x in col))
    q.L.new(c,b.inputs['Base Color']);q.L.new(q.m('ADD',q.ramp(mid,.3,.7,rough-.12,rough+.16,False),q.m('MULTIPLY',sm,.18),cl=True),b.inputs['Roughness'])
    h=q.m('ADD',q.m('MULTIPLY',q.noise(.75,2,.4,off=4),wav),q.m('SUBTRACT',q.m('MULTIPLY',fi,.012),q.m('MULTIPLY',bt.outputs['Fac'],.05)));q.L.new(q.bump(h,.6,.10,nn),b.inputs['Normal']);return name
def muot(P,n=5):
    """đường khép kín: điểm (x,y) lượn mềm, điểm (x,y,1) giữ góc nhọn"""
    k=[i for i,p in enumerate(P) if len(p)>2 and p[2]]
    if not k: return spline([p[:2] for p in P],n,True)
    P=P[k[0]:]+P[:k[0]];P=P+[P[0]];o=[];seg=[P[0]]
    for p in P[1:]:
        seg.append(p)
        if len(p)>2 and p[2]: o+=spline([q[:2] for q in seg],n if len(seg)>2 else 1)[:-1];seg=[p]
    return o

def phong(name,col,e,o=1.3,rem=.55,sang=1.):
    """ô cửa sáng từ trong nhà: mỗi ô một độ sáng, rèm rủ dọc, bóng đồ đạc, chụp đèn; không còn là mảng vàng phẳng"""
    glow(name,col,e);m=bpy.data.materials[name];nt=m.node_tree;b=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0];q=NB(nt)
    a=q.noise(1.,3,.5,st=(1/o,1/o,.02),off=3);r=q.noise(1.,4,.6,st=(7,7,.12),off=13);d=q.noise(1.,5,.6,st=(1.1,1.1,1.5),off=23);t=q.noise(1.6,2,.5,off=43)
    k=q.m('MULTIPLY',q.ramp(a,.36,.62,.40,1.25,False),q.ramp(r,.35,.65,1-rem,1.12,False));k=q.m('MULTIPLY',k,q.ramp(d,.42,.60,.42,1.1,False));k=q.m('ADD',k,q.ramp(t,.62,.74,0,1.5*sang,False))
    c=q.mix(q.ramp(k,.2,1.7),(col[0],col[1]*.62,col[2]*.35),col);q.L.new(c,b.inputs['Emission Color']);q.L.new(q.m('MULTIPLY',k,e),b.inputs['Emission Strength']);return name
