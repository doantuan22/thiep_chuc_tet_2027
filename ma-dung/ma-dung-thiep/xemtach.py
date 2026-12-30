import sys;sys.path.insert(0,'/tmp/r/s')
from post import *
L=sys.argv[2:];o=[]
for n in L:
    a=grade(np.load(f'/tmp/r/out/tach_{n}_nen.npy'),1.2,grain=.003,vig=.2);b=grade(np.load(f'/tmp/r/out/tach_{n}_chinh.npy'),1.2,bloom=0,grain=.003,vig=0);al=np.clip(np.load(f'/tmp/r/out/tach_{n}_alpha.npy'),0,1)[...,None]
    h,w=b.shape[:2];im=np.ones((h+30,w,3))*np.array([.96,.91,.82]);im[-a.shape[0]:]=a;im[-h:]=im[-h:]*(1-al)+b*al;o.append(Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)))
w,h=o[0].size;k=Image.new('RGB',((w+10)*min(3,len(o)),(h+10)*((len(o)+2)//3)))
for i,a in enumerate(o): k.paste(a,((i%3)*(w+10),(i//3)*(h+10)))
k.save(sys.argv[1])
