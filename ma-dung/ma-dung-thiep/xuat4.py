# ảnh bìa, lớp vàng, hai lớp trong thiệp, giấy dó -> webp
import sys,os;sys.path.insert(0,'/tmp/r/s');sys.path.insert(0,'/tmp/r')
from post import *
from anhbia import bia
O='/tmp/v4/anh/';P='/tmp/r/out/'
for n in ['danang','hanoi','halong','hue','hoian','saigon','lung']:
    f=f'{P}bia_{n}_F.npy'
    if os.path.exists(f):
        a=bia(f'bia_{n}_F',1.10);Image.fromarray((a*255).astype(np.uint8)).resize((720,1152),Image.LANCZOS).save(O+f'bia-{n}.webp',quality=84,method=6)
        if n!='lung' and os.path.exists(f'{P}bia_{n}_kim_F.npy'):
            k=np.clip(np.load(f'{P}bia_{n}_kim_F.npy').max(-1),0,1);al=(k*255).astype(np.uint8);im=Image.new('LA',(al.shape[1],al.shape[0]),255);im.putalpha(Image.fromarray(al));im.convert('RGBA').resize((420,672),Image.LANCZOS).save(O+f'bia-{n}-kim.webp',quality=40,alpha_quality=60,method=6)
    if os.path.exists(f'{P}tach_{n}_alpha.npy') and np.load(f'{P}tach_{n}_nen.npy',mmap_mode='r').shape[1]==960:
        a=grade(np.load(f'{P}tach_{n}_nen.npy'),1.2,grain=.004,vig=.2);Image.fromarray((a*255).astype(np.uint8)).save(O+f'trong-{n}-nen.webp',quality=82,method=6)
        b=grade(np.load(f'{P}tach_{n}_chinh.npy'),1.2,bloom=.03,grain=0,vig=0);al=np.clip(np.load(f'{P}tach_{n}_alpha.npy'),0,1);im=Image.fromarray((np.dstack([b,al])*255).astype(np.uint8),'RGBA');im.save(O+f'trong-{n}-chinh.webp',quality=82,alpha_quality=85,method=6)
# giấy dó: nền ngà, sợi mờ, vài mảnh điệp lấp lánh, ghép liền mép
r=np.random.default_rng(5);n=512;c=Image.new('L',(n*2,n*2),128);from PIL import ImageDraw;d=ImageDraw.Draw(c)
for _ in range(520):
    x,y=r.uniform(0,n,2);t=r.uniform(0,6.3);L=r.uniform(14,70);pts=[]
    for k in range(9): pts.append((x,y));t+=r.normal(0,.22);x+=np.cos(t)*L/9;y+=np.sin(t)*L/9
    v=int(128+r.choice([-1,1])*r.uniform(8,30))
    for ox in(0,n):
        for oy in(0,n): d.line([(p[0]+ox,p[1]+oy) for p in pts],fill=v,width=1)
f=np.asarray(c.filter(ImageFilter.GaussianBlur(.8))).astype(float)[n//2:n//2+n,n//2:n//2+n]-128
def nh(s):
    a=np.fft.fft2(r.normal(0,1,(n,n)));k=np.fft.fftfreq(n)*n;g=np.exp(-(k[:,None]**2+k[None]**2)/(2*s*s));z=np.real(np.fft.ifft2(a*g));return z/z.std()
g=np.array([247,235,213.])+ (nh(5)*2.2+nh(40)*1.6+f*.42)[...,None]*np.array([1,1.05,1.25]);Image.fromarray(np.clip(g,0,255).astype(np.uint8)).save(O+'giay.webp',quality=80,method=6)
for x in sorted(os.listdir(O)):
    if x.startswith(('bia','trong','giay')): print(x,os.path.getsize(O+x)//1000,end=' | ')
