import numpy as np,sys
from PIL import Image,ImageFilter
def blur(a,s):
    # làm nhòe nhanh bằng cách thu nhỏ rồi phóng to
    h,w=a.shape[:2];f=max(1,int(s/3));o=[]
    for c in range(3):
        im=Image.fromarray(a[...,c].astype(np.float32),'F')
        if f>1: im=im.resize((max(2,w//f),max(2,h//f)),Image.BOX)
        x=np.asarray(im);r=s/f;n=int(r*3)+1;k=np.exp(-np.arange(-n,n+1)**2/(2*r*r));k/=k.sum()
        x=np.pad(x,((n,n),(n,n)),'edge');x=np.apply_along_axis(lambda m:np.convolve(m,k,'valid'),0,x);x=np.apply_along_axis(lambda m:np.convolve(m,k,'valid'),1,x)
        o.append(np.asarray(Image.fromarray(x.astype(np.float32),'F').resize((w,h),Image.BICUBIC)))
    return np.stack(o,-1)
def tone(a,ex=1.0):
    a=np.maximum(a*ex,0);A,B,C,D,E=2.51,.03,2.43,.59,.14
    # giữ sắc đỏ vàng ở vùng sáng, chỉ cháy nhẹ sang trắng ngà
    L=a.max(-1,keepdims=True)+1e-6;m=(L*(A*L+B))/(L*(C*L+D)+E);m=np.clip(m,0,1);r=a/L;w=np.clip((L-1.2)/7,0,.75);r=r*(1-w)+np.array([1,.93,.78])*w
    pc=(a*(A*a+B))/(a*(C*a+D)+E)   # pha với tông phim từng kênh cho vùng sáng ngả vàng rồi trắng
    return np.clip(r*m*.45+np.clip(pc,0,1)*.55,0,1)
def grade(a,ex=1.0,bloom=.07,sat=1.10,vig=.30,grain=.006,con=.38,black=.022):
    h,w=a.shape[:2];s=w/1800;hot=np.minimum(np.maximum(a-.8,0),12)
    g=blur(hot,5*s)*.5+blur(hot,18*s)*.3+blur(hot,60*s)*.25+blur(hot,170*s)*.16
    a=a+g*bloom*8;t=tone(a,ex);t=t*(1-con)+con*(t*t*(3-2*t)) if 0 else t;t=np.where(t<=.0031308,12.92*t,1.055*np.maximum(t,1e-9)**(1/2.4)-.055)
    t=np.clip((t-black)/(1-black),0,1);t=t*(1-con)+con*(t*t*(3-2*t))*np.array([1,.98,.94])
    l=(t@np.array([.3,.59,.11]))[...,None];t=l+(t-l)*sat
    y,x=np.mgrid[0:h,0:w];d=((x/w-.5)**2*1.1+(y/h-.5)**2*1.2);t*=(1-vig*np.clip(d*2.2,0,1))[...,None]
    t+=np.random.default_rng(1).normal(0,grain,(h,w,1));return np.clip(t,0,1)
def save(t,p,q=82): Image.fromarray((t*255+.5).astype(np.uint8)).save(p,quality=q,method=6) if p.endswith('webp') else Image.fromarray((t*255+.5).astype(np.uint8)).save(p)
if __name__=='__main__':
    n=sys.argv[1];ex=float(sys.argv[2]) if len(sys.argv)>2 else 1;save(grade(np.load(f'/tmp/r/out/{n}.npy'),ex),f'/tmp/r/out/{n}.png')
