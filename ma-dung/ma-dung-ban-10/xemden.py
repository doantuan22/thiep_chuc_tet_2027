import sys;sys.path.insert(0,'/tmp/r')
from hop_ghep import *
def lopden(f,ex=1.25,bloom=.03):
    a=np.load(f'{P}{f}.npy');al=np.clip(a[...,3:],0,1);c=np.where(al>1e-3,a[...,:3]/np.maximum(al,1e-3),0);return np.dstack([grade(c,ex,bloom=bloom,sat=1.06,vig=0,grain=0,con=.34,black=.012),al[...,0]])
def khoi3d(t):
    """đậm dần về mép cho khối tròn, thêm vệt sáng xiên phía trái trên"""
    h,w=t.shape[:2];a=t[...,3];b=np.asarray(Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(w*.085))).astype(np.float32)/255;f=np.clip((b-.42)/.50,0,1);f=f*f*(3-2*f)
    y,x=np.mgrid[0:h,0:w];f=np.where(y<h*.205,np.maximum(f,.75),f)[...,None];c=t[...,:3];k=np.array([.34,.62,.70]);c=c*(1-k*(1-f)*1.0)
    # ánh đèn phòng lướt trên lụa
    g=np.exp(-(((x/w-.27)*np.cos(.5)+(y/h*2-.60)*np.sin(.5))/.045)**2-(((y/h*2-.62)*np.cos(.5)-(x/w-.27)*np.sin(.5))/.17)**2)[...,None];c=c+(1-c)*g*.20*np.array([1,.82,.62]);return np.dstack([np.clip(c,0,1),a])
if __name__=='__main__':
    o=[]
    for k in sys.argv[3:]:
        a=khoi3d(lopden(f'dl_{k}_than{sys.argv[2]}'));h,w=a.shape[:2];d=np.ones((h,w,3))*np.array([.32,.035,.03]);d=de(d,lopden(f'dl_{k}_tua{sys.argv[2]}'));o.append(de(d,a))
    Image.fromarray((np.clip(np.hstack(o),0,1)*255).astype(np.uint8)).save(sys.argv[1])
