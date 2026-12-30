# Tách cảnh trong thiệp thành hai lớp: nền đêm và hình chính (trong suốt) để dựng đứng lên khi mở
import sys;sys.path.insert(0,'/tmp/r/s')
import kit;from kit import *
T=ARG['noi']
CAT=dict(danang=("# ---- mặt cầu và trụ","# ---- bờ xa"),halong=("junk(-6.0,19,.30,1.0)","def small("),hanoi=("# ===== THÁP RÙA","# ===== CẦU THÊ HÚC"),hue=("# ===== nền đài","# ===== sân, cầu"),saigon=("# ===== CHỢ BẾN THÀNH","# hai cánh thấp"),hoian=("# ===== CHÙA CẦU","# ===== dãy nhà cổ"))[T]
CUA=dict(danang=(.565,.56,835),halong=(.36,.56,930),hanoi=(.47,.54,860),hue=(.485,.50,850),saigon=(.506,.55,925),hoian=(.48,.68,965))[T]
s=open(f'/tmp/r/s/{T}.py').read();i=s.index(CAT[0]);j=s.index(CAT[1],i)
nhom={'nen':[],'chinh':[]}
def gom(k):
    a=set(bpy.data.objects);kit.flush();da=set(sum(nhom.values(),[]));nhom[k]+=[o for o in bpy.data.objects if o not in da and o.type in('MESH','FONT')]
ns=dict(__name__='x');exec(compile(s[:i].replace("from kit import *","from kit import *\ngo=lambda n:None"),'a','exec'),ns);gom('nen')
exec(compile(s[i:j],'b','exec'),ns);gom('chinh')
exec(compile(s[j:],'c','exec'),ns);gom('nen')

for o in nhom['chinh']: o.visible_camera=True
for o in nhom['nen']: o.visible_camera=False
for o in bpy.data.objects:
    if o.name.startswith('nuoc'): o.visible_camera=False
for m in bpy.data.materials:
    m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');e=nt.nodes.new('ShaderNodeEmission');nt.links.new(e.outputs[0],o.inputs[0])
S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
render(f'mn_{T}',900,506,16)
im=bpy.data.images.load(f'/tmp/r/out/mn_{T}.exr');w,h=im.size;a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a);np.save(f'/tmp/r/out/mn_{T}.npy',a.reshape(h,w,4)[::-1,:,3].copy())
