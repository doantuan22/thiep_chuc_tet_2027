# npy -> webp cho bản 5: cảnh lớn, bìa, lớp vàng (kim.json), hai lớp trong thiệp
import sys,os,io,json,base64;sys.path.insert(0,'/tmp/r/s');sys.path.insert(0,'/tmp/r')
from post import *
from anhbia import bia
O='/tmp/v5/anh/';P='/tmp/r/out/';EX=1.3;KIM={};L=sys.argv[1:] or ['danang','hanoi','halong','hue','hoian','saigon']
im8=lambda a:Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8))
for n in L:
    for t,bo in [('W','ngang'),('D','doc')]:
        for hau,ten in [('','-sang'),('m','-toi')]:
            if not os.path.exists(f'{P}{n}_{t}{hau}.ok'.replace('.ok','.npy')): continue
            a=grade(np.load(f'{P}{n}_{t}{hau}.npy'),EX*(1 if hau=='' else .95));im8(a).save(f'{O}{bo}-{n}{ten}.webp',quality=84 if hau=='' else 74,method=6);im8(a).save(f'{P}{n}_{t}{hau}.png')
    f=f'{P}bia_{n}_F.npy'
    a=bia(f'bia_{n}_F',1.10);im8(a).resize((720,1152),Image.LANCZOS).save(O+f'bia-{n}.webp',quality=84,method=6)
    k=np.clip(np.load(f'{P}bia_{n}_kim_F.npy').max(-1),0,1);al=Image.fromarray((k*255).astype(np.uint8)).resize((330,528),Image.LANCZOS);im=Image.new('RGBA',(330,528),(255,255,255,0));im.putalpha(al);b=io.BytesIO();im.save(b,'WEBP',quality=30,alpha_quality=35,method=6);KIM[n]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
    a=grade(np.load(f'{P}tach_{n}_nen.npy'),1.32,grain=.004,vig=.2);im8(a).save(O+f'trong-{n}-nen.webp',quality=82,method=6)
    b=grade(np.load(f'{P}tach_{n}_chinh.npy'),1.32,bloom=.03,grain=0,vig=0);al=np.clip(np.load(f'{P}tach_{n}_alpha.npy'),0,1);im=Image.fromarray((np.dstack([b,al])*255).astype(np.uint8),'RGBA');im.save(O+f'trong-{n}-chinh.webp',quality=82,alpha_quality=85,method=6)
json.dump(KIM,open('/tmp/v5/kim.json','w'))
import re
s=open('/tmp/v5/index.html').read();i=s.index('const KIM = ');j=s.index('\n',i);cu=json.loads(s[i+12:j].rstrip().rstrip(';'));cu.update(KIM);s=s[:i]+'const KIM = '+json.dumps(cu)+';'+s[j:];open('/tmp/v5/index.html','w').write(s)
print(sum(os.path.getsize(O+x) for x in os.listdir(O))//1000,'KB',len(s))
