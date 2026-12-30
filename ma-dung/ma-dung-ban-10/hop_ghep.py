# ghép bốn lớp bìa: nền, hình chính, viền, mặt -> ảnh xem và ảnh phẳng
import sys,os;sys.path.insert(0,'/tmp/r/s')
from post import *
P='/tmp/r/out/';A='/tmp/repo/thiep_chuc_tet_2027/anh/'
# hình chính: [tâm x, đáy z trên thiệp (đơn vị thiệp), bề rộng cả ảnh]
CHO=dict(halong=(.00,-.95,4.75),hanoi=(.36,-1.0,4.6),hue=(0,-1.02,4.3),danang=(-.78,-1.18,6.0),hoian=(-.02,-1.05,4.1),saigon=(.05,-.98,4.55))
def mau(a,ex=1.12,bloom=.02): return grade(a[...,:3],ex,bloom=bloom,sat=1.05,vig=0,grain=0,con=.30,black=.010)
def lop(n,l,t='',**k):
    a=np.load(f'{P}hop_{n}_{l}{t}.npy');al=np.clip(a[...,3:],0,1);rgb=a.copy();rgb[...,:3]=np.where(al>1e-3,a[...,:3]/np.maximum(al,1e-3),0);return np.dstack([mau(rgb,**k),al[...,0]])
def hinh(n,w,h):
    im=Image.open(A+f'trong-{n}-chinh.webp').convert('RGBA');cx,z,rg=CHO[n];s=h/8;W=round(rg*s);H=round(W*im.height/im.width);im=im.resize((W,H),Image.LANCZOS);o=Image.new('RGBA',(w,h));o.paste(im,(round(w/2+cx*s-W/2),round(h/2-z*s-H)));return np.asarray(o).astype(np.float32)/255
def de(d,t): a=t[...,3:];return d*(1-a)+t[...,:3]*a
def bong(al,h,sig,dx,dy,k):
    b=np.asarray(Image.fromarray((np.clip(al,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(h*sig))).astype(np.float32)/255;b=np.roll(b,(round(h*dy),round(h*dx)),(0,1));return b*k
def kembong(t,sig,dx,dy,k):
    """gắn bóng đổ vào chính lớp ảnh (màu nâu đen, trong suốt)"""
    h=t.shape[0];b=bong(t[...,3],h,sig,dx,dy,k);a=t[...,3];A=a+b*(1-a);c=(t[...,:3]*a[...,None]+np.array([.05,.004,.006])*(b*(1-a))[...,None])/np.maximum(A,1e-4)[...,None];return np.dstack([c,A])
def baylop(n,t=''):
    nen=lop(n,'nen',t,bloom=.05);nen[...,3]=1;h,w=nen.shape[:2]
    c=kembong(hinh(n,w,h),.012,.0,.004,.55);v=kembong(lop(n,'vien',t),.011,.006,.010,.78);m=kembong(lop(n,'mat',t),.012,.006,.011,.85);return nen,c,v,m
def phang(n,t=''):
    nen,*L=baylop(n,t);o=nen[...,:3]
    for x in L: o=de(o,x)
    return np.clip(o,0,1)
if __name__=='__main__':
    L=[Image.fromarray((phang(n,sys.argv[2] if sys.argv[2]!='-' else '')*255).astype(np.uint8)) for n in sys.argv[3:]];w,h=L[0].size;S=Image.new('RGB',(len(L)*(w+10),h),'#0b0204')
    for i,a in enumerate(L): S.paste(a,(i*(w+10),0))
    S.save(sys.argv[1])
