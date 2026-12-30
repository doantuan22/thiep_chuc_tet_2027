# Bức tường đêm phía sau cuốn lịch: vôi đỏ cũ, đèn lồng, cành mai vàng
import sys;sys.path.insert(0,'/tmp/r/s')
from kit import *
random.seed(5);rnd=random.Random(5)
# tường vôi: hai lớp màu loang, có vết sờn
wall=mat('tuong',(.30,.030,.020),.88,noise=.55,nscale=.7,bump=.30,bscale=9);light('SPOT',(-2.5,-7,3.5),900,(1,.48,.20),1.0,(0,0,.2),40,1.0)
m=bpy.data.materials['tuong'];nt=m.node_tree;N=nt.nodes;L=nt.links;b=[n for n in N if n.type=='BSDF_PRINCIPLED'][0];src=b.inputs['Base Color'].links[0].from_socket
g=N.new('ShaderNodeNewGeometry');t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=.55;t.inputs['Detail'].default_value=12;t.inputs['Roughness'].default_value=.72;L.new(g.outputs['Position'],t.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.60;r.inputs['From Max'].default_value=.66;L.new(t.outputs['Fac'],r.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(r.outputs[0],mx.inputs['Factor']);L.new(src,mx.inputs['A']);mx.inputs['B'].default_value=(.40,.085,.040,1);L.new(mx.outputs['Result'],b.inputs['Base Color'])
wood=mat('go',(.16,.030,.016),.35,noise=.35,nscale=3,streak=.35,coat=.35);gold=mat('kim',(.9,.54,.14),.28,.85);dark=mat('toi',(.02,.012,.01),.8);bark=mat('vo',(.085,.045,.028),.85,noise=.5,nscale=6,bump=.7,bscale=16)
pet=mat('mai',(1.0,.60,.05),.5,noise=.10,nscale=6,emit=.025,ecol=(1,.42,.03));b=bpy.data.materials['mai'].node_tree.nodes['Principled BSDF'] if 'Principled BSDF' in bpy.data.materials['mai'].node_tree.nodes else [n for n in bpy.data.materials['mai'].node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0];b.inputs['Subsurface Weight'].default_value=.25;b.inputs['Subsurface Radius'].default_value=(.05,.03,.01)
bud=mat('nu',(.42,.40,.07),.5);stamen=mat('nhi',(.80,.24,.03),.5);leaf=mat('loc',(.22,.16,.035),.45)
silk=longden('lua',(1,.045,.015),(1,.36,.09),2.1)
box(wall,(0,.5,0),(40,1,30))
box(wood,(0,-.12,-4.35),(40,.34,.5));box(gold,(0,-.31,-4.14),(40,.03,.04));box(wood,(0,-.05,-5.6),(40,.12,2.4))
for i in range(28): x=-13.5+i;box(wood,(x,-.14,-5.6),(.10,.1,2.4))
def lantern(x,y,z,r):
    pr=[(r*.34,-r*.92),(r*.66,-r*.74),(r*.92,-r*.38),(r,0),(r*.92,r*.38),(r*.66,r*.74),(r*.34,r*.92)];pr=spline([(a,b) for a,b in pr],4)
    lathe(silk,(x,y,z),pr,40)
    for k in range(16): a=2*pi*k/16;tube(dark,[(x+q*1.006*math.cos(a),y+q*1.006*math.sin(a),z+zz) for q,zz in pr],r*.010,5)
    for s in(-1,1): lathe(wood,(x,y,z+s*r*.95),[(.001,-r*.07),(r*.37,-r*.07),(r*.40,0),(r*.37,r*.07),(.001,r*.07)],24);lathe(gold,(x,y,z+s*r*.95),[(r*.405,-r*.018),(r*.415,0),(r*.405,r*.018)],24)
    cyl(gold,(x,y,z-r),(x,y,z-r*1.22),r*.03,r*.03,8);ball(gold,(x,y,z-r*1.26),r*.09,12)
    for k in range(40): a=2*pi*k/40;q=r*.075;tube(gold if k%3 else silk,[(x+q*.6*math.cos(a),y+q*.6*math.sin(a),z-r*1.3),(x+q*math.cos(a),y+q*math.sin(a),z-r*1.75),(x+q*1.1*math.cos(a),y+q*1.1*math.sin(a),z-r*2.25)],r*.009,4)
    cyl(dark,(x,y,z+r),(x,y,z+9),r*.012,seg=5)
DOCK=bool(ARG.get('doc'))
LT=[(-2.05,-2.3,3.75,.66),(2.45,-1.6,4.35,.46)] if DOCK else [(-5.75,-2.4,2.05,.95),(6.15,-2.0,2.45,.74),(-4.0,-1.4,3.25,.46),(4.45,-1.4,3.4,.42)]
# đèn lồng giờ là ảnh riêng (denlong.py), ở đây chỉ còn ánh đèn hắt lên tường và hoa
def flower(p,n,r):
    n=V(n).normalized();a,b=frame(n);M=lambda u,v,w:V(p)+a*u+b*v+n*w;ph=rnd.random()*6
    for k in range(5):
        an=ph+2*pi*k/5+rnd.uniform(-.08,.08);vs=[];U=7;W=6
        for i in range(U+1):
            t=i/U;w=r*.40*(math.sin(pi*min(1,(t**1.35*.86+.06)))**.62);l=r*(.12+.90*t)
            for j in range(W+1): q=j/W*2-1;x=l*(1-.10*q*q*t);y=q*w;z=r*(.08+.16*t**1.3-.10*t**3+.05*q*q*t)+rnd.uniform(-1,1)*r*.012;vs.append(M(x*math.cos(an)-y*math.sin(an),x*math.sin(an)+y*math.cos(an),z))
        add(pet,vs,[(i*(W+1)+j,i*(W+1)+j+1,(i+1)*(W+1)+j+1,(i+1)*(W+1)+j) for i in range(U) for j in range(W)],True)
    for k in range(16): an=rnd.random()*2*pi;l=r*rnd.uniform(.12,.30);e=M(math.cos(an)*l,math.sin(an)*l,r*rnd.uniform(.28,.40));tube(pet,[M(0,0,r*.1),e],r*.012,4);ball(stamen,e,r*.034,6)
def budd(p,n,r): n=V(n).normalized();tube(bud,[V(p),V(p)+n*r*.5,V(p)+n*r*1.1],lambda t:r*.34*math.sin(pi*(t*.8+.15)),8);
def branch(P,r0,depth,fl):
    pts=[V(p) for p in spline(P,7)];pts=[p+V((mnoise.noise(p*2.2),mnoise.noise(p*2.2+V((5,0,0)))*.6,mnoise.noise(p*2.2+V((0,5,0)))))*.10*(1 if i else 0) for i,p in enumerate(pts)];tube(bark,pts,lambda t:r0*(1-.72*t)*(1+.12*math.sin(t*40)),8)
    n=len(pts)
    for i in range(3,n):
        d=(pts[i]-pts[i-1]).normalized();s,u=frame(d,V((0,-1,0)));f=i/n
        if depth<2 and i%(5 if depth==0 else 5)==0:
            sg=1 if (i//5)%2 else -1;q=(d*.75+s*sg*rnd.uniform(.6,.95)+V((0,-.12,.10))).normalized();l=(2.7 if depth==0 else 1.35)*(1-.45*f)*rnd.uniform(.8,1.2);e=V((rnd.uniform(-.2,.2),rnd.uniform(-.1,.05),.25*l));branch([pts[i],pts[i]+q*l*.4,pts[i]+q*l*.75+e*.5,pts[i]+q*l+e],r0*(1-.72*f)*.55,depth+1,fl)
        if f>.25 and rnd.random()<fl*(.16 if depth==0 else .52):
            o=(s*rnd.uniform(-1.4,1.4)+V((0,-1.0,0))+V((0,0,rnd.uniform(-.4,.8)))).normalized();p=pts[i]+o*r0*.8
            if rnd.random()<.62: r=rnd.uniform(.17,.25);tube(bud,[pts[i],p+o*.07],.014,5);flower(p+o*.10,o*.45+V((rnd.uniform(-.45,.45),-1.1,rnd.uniform(-.2,.6))),r)
            else: tube(bud,[pts[i],p+o*.10],.012,5);budd(p+o*.10,o,rnd.uniform(.09,.13))
        if f>.4 and rnd.random()<.12: a=(d+s*rnd.uniform(-1,1)).normalized();c=pts[i];b_=a.cross(V((0,-1,0))).normalized();w=.05;l=rnd.uniform(.22,.36);add(leaf,[c,c+a*l*.5+b_*w-V((0,.03,0)),c+a*l-V((0,.05,0)),c+a*l*.5-b_*w-V((0,.03,0))],[(0,1,2,3)],True)
if DOCK:
    branch([(4.6,-1.0,5.6),(3.3,-1.0,4.5),(2.0,-.9,4.35),(.7,-.8,4.1),(-.3,-.8,3.7)],.12,0,.8)
    branch([(4.4,-.9,2.6),(3.5,-.9,2.7),(2.9,-.8,2.2),(2.5,-.8,1.4)],.08,1,.8)
    branch([(-4.6,-1.0,-5.0),(-3.4,-1.0,-4.35),(-2.3,-.9,-4.3),(-1.0,-.8,-4.5),(.2,-.8,-4.9)],.12,0,.8)
    branch([(4.6,-.9,-3.9),(3.5,-.9,-3.5),(2.6,-.8,-3.6),(1.9,-.8,-4.1)],.08,1,.8)
else:
    branch([(-9.8,-1.0,-4.9),(-8.0,-1.0,-3.4),(-6.2,-.9,-2.7),(-4.6,-.8,-2.7),(-3.1,-.8,-3.3)],.18,0,.8)
    branch([(-9.4,-.9,-1.2),(-7.9,-.9,-.4),(-6.6,-.8,-.5),(-5.4,-.7,-.1)],.10,0,.8)
    branch([(10.2,-1.0,5.2),(8.4,-1.0,4.4),(6.2,-.9,4.5),(4.4,-.8,4.1),(3.0,-.8,3.4)],.17,0,.8)
    branch([(9.8,-.9,-3.6),(8.2,-.9,-2.7),(6.8,-.8,-2.7),(5.3,-.7,-3.1)],.11,0,.8)
sky(cloud=0,stars=False,low=(.010,.0025,.003),mid=(.008,.002,.003),top=(.006,.001,.002))
light('AREA',(-5.4,-5.5,5.6),210,(1,.50,.19),1.0,(-.3,0,-.4));light('AREA',(6.8,-3.6,4.2),120,(1,.36,.13),.9,(3.6,0,.6));[light('POINT',(q[0],q[1]-.0,q[2]),165*q[3]**1.5,(1,.36,.10),q[3]*.7) for q in LT]
light('AREA',(0,-9,0),130,(1,.45,.25),6,(0,0,-1))
for o in list(bpy.data.objects):
    if o.type=='LIGHT' and o.data.type=='POINT': pass
camera((0,-15.5,0),(0,0,0),36)
c=S.camera.data;c.dof.use_dof=True;c.dof.focus_distance=15.3;c.dof.aperture_fstop=1.2
go('lich')
