// chữ có vừa khung nằm ngang thấp không
const fs=require('fs'),{createCanvas,GlobalFonts}=require('/tmp/test/node_modules/@napi-rs/canvas');
for(const f of fs.readdirSync('/tmp/test/f'))if(/BeVietnamPro/.test(f)&&/400/.test(f))GlobalFonts.registerFromPath('/tmp/test/f/'+f,'BeV');
GlobalFonts.registerFromPath('/tmp/r/f/NSD-500-normal.ttf','NSD');
const c=createCanvas(10,10).getContext('2d');const s=fs.readFileSync('/tmp/v4/index.html','utf8');
const i=s.indexOf('const THIEP');const a=(new Function(s.slice(i,s.indexOf('];',i)+2)+';return THIEP'))();
const d=(t,w,f)=>{c.font=f;let n=1,l='';for(const x of t.split(' ')){const q=l?l+' '+x:x;if(c.measureText(q).width>w){n++;l=x}else l=q}return n};
for(const [W,H] of [[844,390],[667,375],[800,360],[740,360]]){const s0=Math.min(.46*W,320),bay=Math.min(.92*W,640),w=bay-s0-36,h=H-74;
console.log(W,H,a.map(t=>{const p=t.loi||t.loiChuc||Object.values(t).find(Array.isArray);let u=28+d(p[0],w,'18px NSD')*18*1.3;for(const x of p.slice(1))u+=8+d(x,w,'14px BeV')*14*1.45;return Math.round(h-u-8-22)}).join(' '))}
