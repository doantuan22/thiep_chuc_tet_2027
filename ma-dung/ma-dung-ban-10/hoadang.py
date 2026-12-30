# hoa đăng thả sông: đèn giấy hình sen, nến bên trong
import sys;sys.path.insert(0,'/tmp/r/s')
from kit import *
random.seed(4);HAZE['d']=0
def giayden(n,col,e,c2):
    mat(n,col,.7);nt=bpy.data.materials[n].node_tree;N=nt.nodes;L=nt.links;b=[q for q in N if q.type=='BSDF_PRINCIPLED'][0];q=NB(nt);out=[x for x in N if x.type=='OUTPUT_MATERIAL'][0]
    tr=N.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(*col,1);mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value=.6;L.new(b.outputs[0],mx.inputs[1]);L.new(tr.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0])
    z=q.sep(q.pos)[2];k=q.ramp(z,.75,.02);L.new(q.mix(k,c2,(1,.66,.24)),b.inputs['Emission Color']);L.new(q.ramp(z,.85,.0,e*.18,e),b.inputs['Emission Strength'])
giayden('HONG',(.95,.20,.24),1.0,(1,.16,.14));giayden('VANGG',(1,.62,.18),1.2,(1,.45,.08));mat('LA',(.02,.10,.05),.5);glow('LUA_',(1,.80,.45),14)
def canh(a,l,w,ng,mt,z0=.05,r0=.13):
    vs=[];U=10;W=8;ca,sa=math.cos(a),math.sin(a)
    for i in range(U+1):
        t=i/U;hw=w*(math.sin(pi*min(1,.10+.90*t))**.75)*(1-.0*t);el=ng*(.35+.65*t);r=r0+l*(t*math.cos(el*.85));z=z0+l*t*math.sin(el*.95)+.05*t*t
        for j in range(W+1): q=j/W*2-1;x=r-.10*q*q*hw*2*(1-t*.3);y=q*hw;zz=z+.16*q*q*hw*1.6;vs.append((x*ca-y*sa,x*sa+y*ca,zz))
    add(mt,vs,[(i*(W+1)+j,i*(W+1)+j+1,(i+1)*(W+1)+j+1,(i+1)*(W+1)+j) for i in range(U) for j in range(W)],True)
K=ARG.get('kieu','hong');A,B=('HONG','VANGG') if K=='hong' else ('VANGG','HONG')
for k in range(9): canh(2*pi*k/9,.62,.19,.42,A)
for k in range(8): canh(2*pi*(k+.5)/8,.58,.18,.85,A,.06,.11)
for k in range(6): canh(2*pi*(k+.3)/6,.46,.15,1.20,B,.07,.09)
for k in range(9): canh(2*pi*(k+.5)/9,.60,.20,.10,'LA',.0,.16)
cyl('VANGG',(0,0,.05),(0,0,.22),.05,seg=16);ball('LUA_',(0,0,.32),.045,12,1.9)
light('POINT',(0,0,.32),9,(1,.60,.24),.05);light('AREA',(-2,-3,3),25,(1,.5,.3),1,(0,0,.2))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.01,.008,1)
camera((0,-6,1.35),(0,0,.27),50);c=S.camera.data;c.sensor_width=36;c.lens=36*6.1/1.75;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
render(f'hd_{K}',320,240,96,8);im=bpy.data.images.load(f'/tmp/r/out/hd_{K}.exr');a=np.empty(320*240*4,np.float32);im.pixels.foreach_get(a);np.save(f'/tmp/r/out/hd_{K}.npy',a.reshape(240,320,4)[::-1].copy())
