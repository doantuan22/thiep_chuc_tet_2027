import sys;sys.path.insert(0,'/tmp/r/s')
from kit import *
random.seed(8)
HAZE.update(col=(.145,.036,.025),d=.0023)
wood=cu('go',(.21,.088,.042),(.085,.036,.020),.52,streak=.55,ps=1.3,fine=8,lines=('van',4.5,.30,.022),bump=.55,bd=.03,bev=.02,aod=.4);wood2=cu('go2',(.37,.165,.070),(.17,.070,.030),.5,streak=.5,ps=1.6,fine=9,bump=.4,bev=.02,aod=.3);dark=mat('toi',(.02,.012,.012),.7);rope=mat('day',(.20,.12,.07),.8)
warm=phong('am',(1,.52,.18),1.25,o=.9);warm2=phong('am2',(1,.40,.11),.7,o=.9);lr=glow('ld',(1,.10,.03),6);lamp=glow('den',(1,.72,.38),10);gold=mat('kim',(.9,.54,.14),.3,.8)
def vaibuom():
    """vải bố nhuộm củ nâu: nếp nhăn chéo, tấm vá lệch màu, đèn sau lưng xuyên qua"""
    mat('buom',(.5,.07,.03),.85);m=bpy.data.materials['buom'];nt=m.node_tree;b=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0];q=NB(nt);p=q.sep(q.pos)
    big=q.noise(.35,5,.6,off=3);mid=q.noise(1.6,8,.65,dis=.6,off=8);w=q.noise(1.,5,.6,st=(2.6,2.6,.42),dis=1.3,off=21);w2=q.noise(1.,4,.6,st=(7,7,.8),dis=.8,off=33);fi=q.noise(26,3,.6,off=41)
    c=q.mix(q.ramp(big,.36,.64),(.60,.095,.036),(.34,.045,.022));c=q.mix(q.ramp(mid,.5,.72,0,.55),c,(.20,.030,.018));st=q.ramp(q.noise(1.,6,.6,st=(3.5,3.5,.16),off=51),.52,.70);c=q.mix(q.m('MULTIPLY',st,.4),c,(.10,.020,.014))
    q.L.new(c,b.inputs['Base Color']);h=q.m('ADD',q.m('ADD',q.m('MULTIPLY',w,1.),q.m('MULTIPLY',w2,.35)),q.m('MULTIPLY',fi,.03));bp=q.bump(h,.9,.22);q.L.new(bp,b.inputs['Normal'])
    out=[n for n in q.N if n.type=='OUTPUT_MATERIAL'][0];src=out.inputs[0].links[0].from_socket;tr=q.N.new('ShaderNodeBsdfTranslucent');q.L.new(q.mix(.35,c,(1.,.20,.05)),tr.inputs[0]);q.L.new(bp,tr.inputs['Normal'])
    ms=q.N.new('ShaderNodeMixShader');ms.inputs[0].default_value=.42;l=b.outputs[0].links[0];to=l.to_socket;q.L.new(b.outputs[0],ms.inputs[1]);q.L.new(tr.outputs[0],ms.inputs[2]);q.L.new(ms.outputs[0],to);return 'buom'
sail=vaibuom()
def rock_mat(nm,veg):
    """đá vôi: xám trắng, vệt đen vệt gỉ chảy dọc, rêu cây phủ chỗ thoải, chân ngập ngấn hà sẫm"""
    cu(nm,(.40,.325,.255),(.17,.135,.11),.93,dirt=(.035,.027,.022),streak=0,crev=.85,aod=3.5,edge=0,bev=0,ps=.16,fine=1.1,bump=0)
    m=bpy.data.materials[nm];nt=m.node_tree;b=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0];q=NB(nt);src=b.inputs['Base Color'].links[0].from_socket;p=q.sep(q.pos);nz=q.sep(q.nor)[2]
    s1=q.noise(1.,7,.65,st=(.42,.42,.035),dis=.4,off=7);s2=q.noise(1.,6,.65,st=(1.3,1.3,.10),off=17);c=q.mix(q.m('MULTIPLY',q.ramp(q.m('ADD',q.m('MULTIPLY',s1,.6),q.m('MULTIPLY',s2,.4)),.50,.62),.85),src,(.040,.032,.028));c=q.mix(q.m('MULTIPLY',q.ramp(s2,.60,.74),.7),c,(.66,.56,.45));c=q.mix(q.m('MULTIPLY',q.ramp(q.noise(1.,5,.6,st=(.6,.6,.06),off=27),.60,.72),.6),c,(.34,.16,.075))
    v=q.noise(.16,8,.68,off=37);g=q.ramp(q.m('ADD',q.m('ADD',q.m('MULTIPLY',nz,.75),v),q.ramp(p[2],8,60,-.06,.24,False)),.60,.78);gc=q.mix(q.ramp(q.noise(.9,6,.7,off=47),.35,.65),(.034,.060,.018),(.125,.150,.040));c=q.mix(q.m('MULTIPLY',g,.96),c,gc)
    wl=q.ramp(q.m('ADD',p[2],q.m('MULTIPLY',q.m('SUBTRACT',v,.5),1.2)),2.0,1.1);c=q.mix(q.m('MULTIPLY',wl,.92),c,(.018,.014,.012));q.L.new(c,b.inputs['Base Color'])
    h=q.m('ADD',q.m('ADD',q.m('MULTIPLY',q.noise(.45,9,.72,dis=.6,off=57),1.),q.m('MULTIPLY',s2,.7)),q.m('MULTIPLY',q.noise(2.2,6,.7,off=61),.3));q.L.new(q.bump(h,1.,1.6),b.inputs['Normal'])
rock_mat('nui',1);leafm=mat('la',(.038,.062,.017),.75,noise=.6,nscale=.4);leafm2=mat('la2',(.115,.125,.034),.75,noise=.6,nscale=.4)
def rid(p,oc=5):
    v=0;a=.5;f=1.
    for _ in range(oc): v+=a*(1-abs(mnoise.noise(p*f))*2);f*=2.05;a*=.5
    return v
def karst(cx,cy,R,H,seed=0,sq=.75,lean=0,veg=0,nz=110,na=240,under=.84):
    """núi đá vôi: vách dựng đứng có rãnh dọc, đỉnh tròn phủ cây, chân bị sóng khoét"""
    vs=[];fs=[];o=V((seed*13.7,seed*5.1,seed*2.3));P=[];sc=R/16
    for i in range(nz+1):
        t=i/nz;base=(1-t**3.4)**.60 if t<1 else 0;foot=lerp(under,1,min(1,t/.035))
        for k in range(na):
            a=2*pi*k/na;c,s_=math.cos(a),math.sin(a);d=V((c,s_,0));q=d*1.25+V((0,0,t*H/R*.42))+o
            big=.40*mnoise.noise(q)+.20*mnoise.noise(q*2.3)
            groove=rid(V((c*R*.16,s_*R*.16,t*H*.022))+o,4)-.45       # rãnh dọc
            crag=rid(V((c*R*.22,s_*R*.22,t*H*.20))+o,5)-.45          # hốc, gờ đá
            ledge=.05*math.tanh(6*mnoise.noise(V((c*1.1,s_*1.1,t*H*.13))+o))
            rr=R*base*foot*(1+big)+min(1,base*1.6)*(groove*2.4*sc**.5+crag*2.0*sc**.5+ledge*R*.8)
            z=H*t*(1+.26*mnoise.noise(V((c*1.0,s_*1.0,7))+o)*t+.12*mnoise.noise(V((c*3.2*base,s_*3.2*base,3))+o)*t)-1.2+crag*1.2*t
            p=V((cx+c*rr+lean*t*t,cy+s_*rr*sq,z));vs.append(p);P.append((p,t))
    for i in range(nz):
        for k in range(na): q=(k+1)%na;fs.append((i*na+k,i*na+q,(i+1)*na+q,(i+1)*na+k))
    add('nui',vs,fs,True)
    rnd=random.Random(seed);n=0;tries=0
    while n<veg and tries<veg*12:
        tries+=1;i=rnd.randrange(2,nz-1);k=rnd.randrange(na);a=vs[i*na+k];up=vs[(i+1)*na+k]-a;sl=1-max(0,up.z)/max(1e-6,up.length)   # chỗ thoải thì có cây
        if rnd.random()>max(.16,min(1,sl*3.2-.05))*(1 if i/nz>.10 else 0)*(1 if mnoise.noise(a*.09+o)>-.22-.40*i/nz else .10): continue
        n+=1;r=rnd.uniform(.40,1.25)*sc**.6*1.15
        for q in range(15): d=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(.45,.6))).normalized()*r*rnd.random()**.4;e=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized();b=e.cross(V((.3,.2,1))).normalized();w=r*rnd.uniform(.13,.27);c=a+d;add(rnd.choice([leafm,leafm,leafm2,leafm2]),[c-e*w,c+b*w*.6,c+e*w,c-b*w*.6],[(0,1,2,3)])
# cụm đảo: gần, giữa, xa
A=[(-74,78,17,52,1,3),(-60,84,14,38,2,-2),(-92,92,20,40,3,0),(-47,92,9,20,4,0),
   (72,96,17,62,5,-3),(90,104,20,48,6,2),(57,102,11,30,7,0),(108,112,22,36,8,0)]
for (x,y,R,H,s,l) in A: karst(x,y,R,H,s,.8,l,int(9500*(R/17)**1.3*(H/45)**.8),150,320,.70)
B=[(-18,190,20,60,11),(-40,205,24,44,12),(4,200,15,38,13),(26,230,24,70,14),(48,240,26,50,15),(-130,220,34,80,16),(-105,235,28,58,17),(130,230,34,86,18),(160,250,36,60,19)]
for (x,y,R,H,s) in B: karst(x,y,R,H,s,.8,random.uniform(-6,6),4200,90,190,.78)
for i in range(34): x=-520+i*32+random.uniform(-9,9);karst(x,random.uniform(400,640),random.uniform(24,44),random.uniform(50,130),30+i,.8,random.uniform(-10,10),0,34,70)
# hòn Trống Mái: hai tảng đá chụm mỏ, chân thắt nhỏ
def gaga(cx,cy,k,flip,seed):
    prof=spline([(-1.2,0),(-1.5,.9),(-3.1,2.2),(-4.0,4.2),(-3.4,6.4),(-1.8,7.4),(-.4,9.0),(1.2,9.7),(2.6,8.9),(3.2,8.3),(2.2,7.6),(1.8,6.2),(2.7,4.4),(2.4,2.4),(1.3,1.1),(1.1,0)],5);n=len(prof);M=Matrix.Translation(V((cx,cy,-.6)))@Matrix.Scale(k,4);vs=[];fs=[];K=22;cz=[p[1] for p in prof];zs=[9.7*i/44 for i in range(45)]
    def ext(z):
        xs=[]
        for a,b in zip(prof,prof[1:]):
            if (a[1]-z)*(b[1]-z)<=0 and abs(a[1]-b[1])>1e-9: xs.append(lerp(a[0],b[0],(z-a[1])/(b[1]-a[1])))
        return (min(xs),max(xs)) if len(xs)>1 else (1.2,1.25)
    for z in zs:
        a,b=ext(min(9.66,max(.02,z)));m,w=(a+b)/2,(b-a)/2
        for q in range(K): an=2*pi*q/K;f=1+.16*mnoise.noise(V((math.cos(an)*2,math.sin(an)*2,z*.6+seed)));vs.append((flip*(m+math.cos(an)*w*f),math.sin(an)*w*.62*f,z))
    for i in range(len(zs)-1):
        for q in range(K): fs.append((i*K+q,i*K+(q+1)%K,(i+1)*K+(q+1)%K,(i+1)*K+q))
    add('nui',vs,fs,True,M);rnd=random.Random(seed)
    for _ in range(26):
        c=M@V((flip*rnd.uniform(-2.5,1.8),rnd.uniform(-1,1),rnd.uniform(7,9.4)))
        for q in range(10): d=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(.4,.7)))*.35*k;a=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized();b=a.cross(V((.3,.2,1))).normalized();s=.22*k;p=c+d;add(leafm,[p-a*s,p+b*s*.6,p+a*s,p-b*s*.6],[(0,1,2,3)])
# ===== THUYỀN BUỒM =====
def junk(cx,cy,rz_,k):
    M=Matrix.Translation(V((cx,cy,0)))@Matrix.Rotation(rz_,4,'Z')@Matrix.Scale(k,4);n=40;K=12;vs=[];L=13.
    sh=lambda t:2.1+1.5*max(0,t)**2.6+2.5*max(0,-t)**2.4
    wd=lambda t:3.0*(1-max(0,t)**3.2*.95)*(1-max(0,-t)**4*.42)
    for i in range(n+1):
        t=i/n*2-1
        for q in range(K+1): a=pi*q/K;s_=math.sin(a);y=-math.cos(a)*wd(t)*(1-.18*s_);z=sh(t)-(sh(t)+.7)*s_**.75;vs.append((t*L+(1.6*(1-s_) if t>0.6 else 0)*(t-.6)*2.5,y,z))
    add(wood,vs,[(i*(K+1)+q,(i+1)*(K+1)+q,(i+1)*(K+1)+q+1,i*(K+1)+q+1) for i in range(n) for q in range(K)],True,M);add(wood,[vs[q] for q in range(K+1)],[tuple(range(K+1))],False,M)
    dk=[];
    for i in range(n+1): t=i/n*2-1;dk+=[(t*L,-wd(t)*.97,sh(t)-.7),(t*L,wd(t)*.97,sh(t)-.7)]
    add(wood2,dk,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],False,M)
    for s in(-1,1):
        for dz,r,m in [(.02,.13,wood2),(-.55,.08,gold),(-1.05,.07,wood2)]: tube(m,[(t*L+(1.6*(t-.6)*2.5 if t>.6 else 0)*(1 if dz>-.3 else .85),s*wd(t)*(1.02 if dz>-.3 else .995+.0),sh(t)+dz) for t in [i/30*2-1 for i in range(31)]],r,6,M=M)
        for i in range(9): t=-.62+i*.14;ball(warm,(t*L,s*wd(t)*.965,sh(t)-1.5),.21,8,M=M)
        for i in range(24): t=-.95+i*.075;cyl(wood2,(t*L,s*wd(t)*.95,sh(t)),(t*L,s*wd(t)*.95,sh(t)+.75),.045,seg=5,M=M)
        tube(wood2,[(t*L,s*wd(t)*.95,sh(t)+.75) for t in [i/24*1.85-.95 for i in range(25)]],.06,5,M=M)
    # khoang hai tầng
    for (xa,xb,z0,h,w) in [(-9.4,3.4,1.75,2.0,4.3),(-9.8,-2.6,4.0,1.85,3.9)]:
        box(wood2,((xa+xb)/2,0,z0+h/2),(xb-xa,w,h),M=M);box(wood,((xa+xb)/2,0,z0+h+.08),(xb-xa+.9,w+1.0,.16),M=M);nn=int((xb-xa)/1.05)
        for i in range(nn):
            x=xa+(i+.5)*(xb-xa)/nn
            for s in(-1,1): box(warm if i%4 else warm2,(x,s*(w/2+.02),z0+h*.55),(.70,.06,h*.55),M=M);box(wood,(x,s*(w/2+.06),z0+h*.55),(.06,.05,h*.55),M=M);box(wood,(x,s*(w/2+.06),z0+h*.62),(.72,.05,.05),M=M);box(wood,(x,s*(w/2+.06),z0+h*.46),(.72,.05,.05),M=M);box(wood2,(x,s*(w/2+.07),z0+h*.27),(.86,.08,.07),M=M);box(wood2,(x,s*(w/2+.07),z0+h*.83),(.86,.08,.07),M=M)
        for s in(-1,1):
            nn=int((xb-xa)/1.2)
            for i in range(nn+1): x=xa+i*(xb-xa)/nn;cyl(gold,(x,s*(w/2+.42),z0+h),(x,s*(w/2+.42),z0+h+.65),.04,seg=5,M=M)
            cyl(wood2,(xa,s*(w/2+.42),z0+h+.65),(xb,s*(w/2+.42),z0+h+.65),.05,seg=5,M=M)
            for i in range(nn): x=xa+(i+.5)*(xb-xa)/nn;ball(lr if i%2 else lamp,(x,s*(w/2+.45),z0+h-.28),.16,8,1.2,M=M)
    # ba buồm cánh dơi có nan
    def lug(x,z0,h,w,rk):
        cyl(wood2,(x,0,1.4),(x-rk*.4,0,z0+h+1.2),.20,.09,8,M=M);lead=[];lea=[];n=7
        for i in range(n+1):
            t=i/n;lead.append((x+w*(.30-.05*t)+rk*t,z0+h*(t*.80)));lea.append((x-w*(.72+.16*math.sin(pi*t*.9))*(1-.52*t**2.2)+rk*t*.3,z0+h*(t*1.02+.06*math.sin(t*pi/2))))
        for i in range(n):
            vs=[];fs=[];A1=16
            for a in range(A1+1):
                u=a/A1;p=np.array(lead[i])*(1-u)+np.array(lea[i])*u;q=np.array(lead[i+1])*(1-u)+np.array(lea[i+1])*u
                for v in range(7): vv=v/6;c=p*(1-vv)+q*vv;ed=-.34*math.sin(pi*vv) if a==A1 else 0;vs.append((c[0]-ed,-.75*math.sin(pi*u*.95)-.26*math.sin(pi*vv)*(.55+.45*math.sin(u*7+i)),c[1]+.05*math.sin(u*19+i*2)*math.sin(pi*vv)))
            for a in range(A1):
                for v in range(6): fs.append((a*7+v,(a+1)*7+v,(a+1)*7+v+1,a*7+v+1))
            add(sail,vs,fs,True,M)
        for i in range(n+1): tube(wood2,[((1-u)*lead[i][0]+u*lea[i][0],-.75*math.sin(pi*u*.95)-.07,(1-u)*lead[i][1]+u*lea[i][1]) for u in [q/8 for q in range(9)]],.075 if 0<i<n else .11,6,M=M)
        for i in range(1,n+1): cyl(rope,(lea[i][0],-.1,lea[i][1]),(x-w*.95,0,z0-.6),.026,seg=3,M=M)
        for s_ in(-1,1): # dây chằng cột và thang dây
            for q in(-1.3,-.4,.5,1.4): cyl(rope,(x-rk*.35,0,z0+h*.92),(x+q,s_*2.7,2.4),.022,seg=4,M=M)
        for i in range(n+1): cyl(rope,(lead[i][0]+.1,.12,lead[i][1]),(x-rk*.4*i/n-.1,.12,lead[i][1]+.05),.03,seg=4,M=M)
        ball(gold,(x-rk*.4,0,z0+h+1.3),.16,8,M=M)
    lug(1.6,5.0,14.0,7.2,1.4);lug(9.2,4.3,9.6,5.0,1.6);lug(-8.8,6.9,8.2,4.4,.9)
    tube(rope,[(13.6,0,3.7),(9.6,0,14.6),(1.2,0,20.2),(-9,0,16.2),(-12.8,0,5)],.03,4,M=M)
    for (a,b) in [((13.6,3.7),(9.6,14.6)),((9.6,14.6),(1.2,20.2)),((1.2,20.2),(-9,16.2))]:
        for i in range(1,9): t=i/9;ball(lamp if i%2 else lr,tuple(M@V((lerp(a[0],b[0],t),0,lerp(a[1],b[1],t)-.35*math.sin(pi*t)))),.08*k,6)
    # cờ đuôi nheo nhỏ
    plate(lr,[(1.1,20.4),(-.6,20.0),(1.1,19.6)],-.02,.02,M=M)
    for x in(-6,0,6.5): light('POINT',tuple(M@V((x,-4.2,3.4))),420*k*k,(1,.55,.22),.5)
    light('SPOT',tuple(M@V((-2,-17,2.2))),2600*k*k,(1,.50,.22),1.2,tuple(M@V((0,-3,1.6))),70,.9)
    light('SPOT',tuple(M@V((5.5,-6.5,2.2))),5200*k*k,(1,.50,.20),.5,tuple(M@V((-.5,0,12.5))),62);light('SPOT',tuple(M@V((12.5,-4.5,3))),1800*k*k,(1,.5,.2),.5,tuple(M@V((8.5,0,9.5))),60);light('SPOT',tuple(M@V((-5,-6,5))),1700*k*k,(1,.5,.2),.5,tuple(M@V((-9,0,12))),60)
junk(-6.0,19,.30,1.0)
def small(cx,cy,rz_,k): # thuyền buồm xa, chỉ cần dáng
    M=Matrix.Translation(V((cx,cy,0)))@Matrix.Rotation(rz_,4,'Z')@Matrix.Scale(k,4);box(wood,(0,0,1),(18,4,2),M=M);box(warm2,(-2,-2.05,2.6),(10,.1,1.0),M=M);box(wood2,(-2,0,2.7),(10.4,4,1.5),M=M)
    for x,z0,h,w in [(1.5,4,12,6.5),(7.5,3.5,8,4.5),(-7,4.5,7,4)]: plate(sail,[(x+w*.3,z0),(x-w*.7,z0),(x-w*.85,z0+h*.5),(x-w*.3,z0+h),(x+w*.35,z0+h*.8)],-.05,.05,M=M)
    light('SPOT',tuple(M@V((4,-9,2))),3000*k*k,(1,.5,.2),.5,tuple(M@V((0,0,8))),70)
small(8,128,-.2,.8);0
for i in range(16): x,y=random.uniform(-90,95),random.uniform(70,260);ball(lamp,(x,y,1.6),.30,6)
water(0,3000,scale=.30,strength=.42,stretch=1.8,rough=.05)
sky(cloud=.6,seed=17,low=(.24,.058,.030),mid=(.036,.0080,.0125))
# đèn hắt vách đá từ chân lên, viền sáng từ trời phía sau
for x,y,tx,ty,tz,e,z in [(-58,40,-74,78,8,13000,10),(-34,62,-55,84,6,8000,8),(46,52,72,96,10,20000,10),(40,80,57,102,5,6500,8),(-10,140,-18,190,12,30000,14),(8,170,30,232,12,42000,14),(-90,170,-110,228,36,60000,16),(110,170,132,232,36,60000,16)]: light('AREA',(x,y,1.2),e*1.7,(1,.64,.33),z,(tx,ty,tz))
light('AREA',(0,-10,16),900,(1,.5,.25),10,(-9,14,8))
light('SUN',(0,0,50),.45,(1,.36,.18),.25,(-30,-60,-22));light('SUN',(0,0,50),.05,(1,.45,.4),.3,(20,30,0))
camera((3,-24,3.2),(3.0,40,14.2),25)
go('halong')
