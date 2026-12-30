# npy -> webp, thêm hình nhỏ cho lưới
import sys,os;sys.path.insert(0,'/tmp/r/s')
from post import *
import json
EXP=json.load(open('/tmp/v3/exp.json'));os.makedirs('/tmp/v3/anh',exist_ok=True)
for n in sys.argv[1:]:
    e=EXP.get(n,1.15)
    for t,bo in [('W','ngang'),('D','doc')]:
        for hau,ten in ([('','')] if n=='lich' else [('','-sang'),('m','-toi')]):
            f=f'/tmp/r/out/{n}_{t}{hau}.npy'
            if not os.path.exists(f): print('chưa có',f);continue
            a=grade(np.load(f),e*(1 if hau=='' else .95),vig=.48 if n=='lich' else .30);q=(85 if hau=='' else 76) if n!='lich' else 82
            save(a,f'/tmp/v3/anh/{bo}-{n}{ten}.webp' if n!='lich' else f'/tmp/v3/anh/lich-{bo}.webp',q);Image.fromarray((a*255).astype(np.uint8)).save(f'/tmp/r/out/{n}_{t}{hau}.png')
            if t=='D' and hau=='' and n!='lich': Image.fromarray((a[-a.shape[1]:]*255).astype(np.uint8)).resize((560,560),Image.LANCZOS).save(f'/tmp/v3/anh/nho-{n}.webp',quality=84,method=6)
