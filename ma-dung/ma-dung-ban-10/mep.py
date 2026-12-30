# Mép giấy cắt lớp giữa tranh và trang chữ trong thiệp: sóng màu riêng của mỗi nơi, sóng son, rồi giấy kem
import sys
s=open('/tmp/r/s/hop.py').read();exec(compile(s[:s.index('# ---------- đáy hộp')],'hop','exec'))
giay('KEM',(.88,.76,.55),.7)
Hh=1.10
def dong(z,r,mt,y,lech,bien,k0,vach=3):
    P=[Box(-2.8,-3,2.8,z)];C=[];n=int(3/r)+2
    for i in range(-n,n+1):
        x=(i*2+lech)*r*.92
        if abs(x)>3.0: continue
        zz=z+bien*math.sin(x*1.15+k0);P.append(tron(x,zz,r));P.append(Box(x-r,-3,x+r,zz));C.append((x,zz))
    g=unary_union(P);dat(g,mt,y,'mat',.05)
    for x,zz in C:
        for j in range(vach): q=r*(.82-.24*j);net([(x+q*math.cos(pi*t/20),zz+q*math.sin(pi*t/20)) for t in range(21)],y-.026,'mat',.0075,'VANG')
dong(.04,.180,'GR',.50,0,.07,0);dong(-.13,.165,'G1',.27,1,.06,2.0);dong(-.30,.150,'KEM',.05,0,.045,3.6,0)
P=[Box(-2.8,-3,2.8,-.33)]
for y_,z_,e_ in((.40,.24,3.0),(.17,.06,3.0)): glow(f'l{y_}',(1,.45,.14),e_);o=dat(Box(-2.8,z_-.32,2.8,z_-.26),f'l{y_}',y_,'mat',.02,.002);o.visible_camera=False
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,.72,.45,1);w.node_tree.nodes['Background'].inputs[1].default_value=.42
light('AREA',(-4.6,-6.5,6.2),620,(1,.88,.70),1.3,(0,0,0));light('AREA',(5.5,-5,1.5),45,(1,.62,.36),3.0,(0,0,0))
camera((0,-30,0),(0,0,0),30*36/5.0);S.camera.data.sensor_fit='HORIZONTAL';S.camera.data.sensor_width=36;flush()
S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';ww,hh=960,int(960*Hh/5);render(f'mep_{T}',ww,hh,40,6);im=bpy.data.images.load(f'/tmp/r/out/mep_{T}.exr');a=np.empty(ww*hh*4,np.float32);im.pixels.foreach_get(a);np.save(f'/tmp/r/out/mep_{T}.npy',a.reshape(hh,ww,4)[::-1].copy())
