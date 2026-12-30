# xuất ảnh bản 10: lớp bìa, lớp che, mái vàng, hoa đăng, đèn lồng, mép giấy
import sys,os,io,json,base64;sys.path.insert(0,'/tmp/r')
from xemden import *
O=os.environ.get('RA','/tmp/repo/thiep_chuc_tet_2027/anh/');N6=['halong','hanoi','hue','danang','hoian','saigon']
im8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8)
def luu(t,ten,w,h,q=82,aq=80):
    a=t.copy()
    if a.shape[2]==4: a[...,:3]=np.where(a[...,3:]>.004,a[...,:3],0)
    im=Image.fromarray(im8(a),'RGBA' if a.shape[2]==4 else 'RGB')
    if im.mode=='RGBA': im=im.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA') if im.size!=(w,h) else im
    elif im.size!=(w,h): im=im.resize((w,h),Image.LANCZOS)
    im.save(O+ten,quality=q,alpha_quality=aq,method=6);print(ten,os.path.getsize(O+ten)//1000,'KB')
def bia10(t='_F',L=N6):
    KIM={}
    for n in L:
        nen,c,v,m=baylop(n,t);h,w=nen.shape[:2]
        o=nen[...,:3].copy()
        for x in(c,v,m): o=de(o,x)
        luu(o,f'bia-{n}.webp',720,1152,86)
        # nền chỉ cần phần lộ qua ô, còn lại tô phẳng cho nhẹ
        y,x=np.mgrid[0:h,0:w];r=np.hypot((x-w/2)/(h/8),(y-(4-.98)*h/8)/(h/8));k=np.clip((2.45-r)/.2,0,1)[...,None];nn=nen[...,:3]*k+np.array([.12,.02,.015])*(1-k)
        luu(nn,f'lop-{n}-nen.webp',600,960,80);
        for q,ten in((c,'chinh'),(v,'vien')): q=q.copy();q[...,3]*=k[...,0];luu(q,f'lop-{n}-{ten}.webp',720,1152,82,78)
        luu(m,f'lop-{n}-mat.webp',720,1152,84,82)
        a=np.load(f'{P}hop_{n}_mat_kim{t}.npy');al=Image.fromarray((np.clip(a[...,0],0,1)*255).astype(np.uint8)).resize((330,528),Image.LANCZOS);im=Image.new('RGBA',(330,528),(255,255,255,0));im.putalpha(al);b=io.BytesIO();im.save(b,'WEBP',quality=20,alpha_quality=30,method=6);KIM[n]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
    json.dump(KIM,open('/tmp/r/kim10.json','w'));print('kim',sum(map(len,KIM.values()))//1000,'KB')
    if os.path.exists(f'{P}hop_lung_mat{t}.npy'): luu(np.clip(lop('lung','mat',t)[...,:3],0,1),'bia-lung.webp',720,1152,82)
def nho():
    for n in('halong','hanoi'):
        a=np.clip(np.load(f'{P}mn_{n}.npy'),0,1);im=Image.new('RGBA',(900,506),(255,255,255,0));im.putalpha(Image.fromarray(im8(a)));im.save(O+f'rieng-{n}-che.webp',quality=20,alpha_quality=60,method=6);print(n,os.path.getsize(O+f'rieng-{n}-che.webp')//1000)
    g=np.asarray(Image.open(O+'ngang-hue-sang.webp').convert('RGB')).astype(np.float32)/255;l=g@np.array([.45,.45,.1]);l=np.asarray(Image.fromarray((l*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))).astype(np.float32)/255
    gx=np.abs(np.roll(l,-1,1)-np.roll(l,1,1));gy=np.abs(np.roll(l,-1,0)-np.roll(l,1,0));e=np.clip((np.maximum(gy*1.25,gx*.8)-.045)/.16,0,1);H,W=e.shape;y,x=np.mgrid[0:H,0:W];v=y/H;u=x/W
    e*=np.clip((.565-v)/.03,0,1)*np.clip((v-.15)/.02,0,1);e=e[int(.14*H):int(.60*H)];im=Image.new('RGBA',(1100,int(1100*e.shape[0]/e.shape[1])),(255,255,255,0));im.putalpha(Image.fromarray(im8(e)).resize(im.size,Image.LANCZOS));im.save(O+'rieng-hue-mai.webp',quality=20,alpha_quality=45,method=6);print('mai',os.path.getsize(O+'rieng-hue-mai.webp')//1000)
    for k in('hong','vang'): luu(lopden(f'hd_{k}',1.2,.02),f'rieng-sen-{k}.webp',240,180,82,80)
def denl():
    for k in('tron','cutoi','bau'):
        a=khoi3d(lopden(f'dl_{k}_than_F'));b=lopden(f'dl_{k}_tua_F');luu(a,f'den-{k}.webp',600,1200,86,84);luu(b,f'den-{k}-tua.webp',600,1200,84,82)
        s=np.clip(a[...,3]+b[...,3],0,1);im=Image.new('RGBA',(75,150),(20,1,3,0));im.putalpha(Image.fromarray(im8(s)).resize((75,150),Image.BOX).filter(ImageFilter.GaussianBlur(3.2)));im.save(O+f'den-{k}-bong.webp',quality=30,alpha_quality=70,method=6)
def meps(L=N6):
    for n in L:
        a=np.load(f'{P}mep_{n}.npy');al=np.clip(a[...,3:],0,1);c=np.where(al>1e-3,a[...,:3]/np.maximum(al,1e-3),0);t=kembong(np.dstack([mau(c,1.12,.01),al[...,0]]),.045,0,-.02,.6);h=t.shape[0];y=np.arange(h)/h;t[...,3]*=np.clip((.985-y)/.20,0,1)[:,None];luu(t,f'mep-{n}.webp',t.shape[1],h,84,82)
if __name__=='__main__':
    for f in sys.argv[1:]: eval(f)
