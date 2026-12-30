const { createCanvas, Path2D, loadImage } = require('@napi-rs/canvas'), fs = require('fs');
let now=0;const cbs=[];global.Path2D = Path2D; global.document = { hidden: false, createElement: () => createCanvas(10, 10) };global.devicePixelRatio = 1; global.requestAnimationFrame = f => cbs.push(f);global.performance={now:()=>now};
const src = fs.readFileSync('/tmp/v3/phao.js', 'utf8');
const T = new Function(`const kep=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ngau=(a,b)=>a+Math.random()*(b-a),it={matches:false};${src};return {taoTroi}`)();
(async()=>{const im=await loadImage('/tmp/r/out/danang_W.png'),W=1000,H=562,O=createCanvas(W*2,H*2),o=O.getContext('2d');const cv=createCanvas(W,H),t=T.taoTroi(cv,()=>[W,H]);t.nuoc=H*.715;t.dat=H*.69;t.phunLua(W*.733,H*.302,W*.17,-.62,1500);
let k=0;for(const s of [.35,.8,1.4,1.9]){now=s*1000;const f=cbs.pop();cbs.length=0;f(now);o.drawImage(im,(k%2)*W,(k>>1)*H,W,H);o.drawImage(cv,(k%2)*W,(k>>1)*H);k++}
fs.writeFileSync('/tmp/v3/lua.png',O.toBuffer('image/png'))})();
