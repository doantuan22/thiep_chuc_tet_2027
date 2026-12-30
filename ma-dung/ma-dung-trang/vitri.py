# tính vị trí mép nước, chân trời, miệng rồng cho hai khung từ số đo trên khung ngang
import json,sys;sys.argv=['x']
DOC=dict(danang=(.55,.60,0),hoian=(.485,.66,.02),hanoi=(.52,.58,.0),hue=(.50,.66,.0),saigon=(.42,.67,0),halong=(.40,.63,0))
M=json.load(open('/tmp/v3/do.json'));o={}
for k in ['halong','hanoi','hue','danang','hoian','saigon']:
    cx,f,ex=DOC[k];v=lambda q:round(1-((1-q)*.5622+ex)/(f*1.5625),3) if q else 0;u=lambda q:round((q-cx)/f+.5,3);d=M[k]
    s=.5622;o[k]=dict(x=round(max(0,min(1,(d.get('cx',cx)-s/2)/(1-s)))*100),ngang=[d['dat'],d['nuoc']],doc=[v(d['dat']),v(d['nuoc'])])
    o[k]['the']=dict(halong=[.74,.19,.30,.11,1],hanoi=[.80,.21,.14,.17,1],hue=[.30,.16,.70,.15,.72],danang=[.25,.20,.45,.12,.9],hoian=[.30,.17,.70,.16,.8],saigon=[.42,.18,.40,.26,.85])[k]
    if 'mieng' in d: o[k]['mieng']=dict(ngang=d['mieng'],doc=[u(d['mieng'][0]),v(d['mieng'][1])])
json.dump(o,open('/tmp/v3/vitri.json','w'));print(o)
