import sys;sys.path.insert(0,'/tmp/r/s')
from post import *
def bia(n,ex=1.0): return grade(np.load(f'/tmp/r/out/{n}.npy'),ex,bloom=.012,sat=1.04,vig=.10,grain=.004,con=.30,black=.012)
if __name__=='__main__':
    L=sys.argv[2:];ims=[Image.fromarray((bia(n)*255).astype(np.uint8)) for n in L];w,h=ims[0].size;im=Image.new('RGB',(len(L)*(w+12),h),'#0b0204')
    for i,a in enumerate(ims): im.paste(a,(i*(w+12),0))
    im.save(sys.argv[1])
