const { createCanvas, Path2D, Image } = require('@napi-rs/canvas'), fs = require('fs');
global.Path2D = Path2D; global.document = { hidden: false, createElement: () => createCanvas(10, 10) };
global.devicePixelRatio = 1; global.requestAnimationFrame = () => 0;
const src = fs.readFileSync('/tmp/v3/phao.js', 'utf8');
const T = new Function(`const kep=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ngau=(a,b)=>a+Math.random()*(b-a),it={matches:false};${src};return {taoChum,veNo,veLen,taoTroi,LOAI,quang,gon}`)();
const W = 1500, H = 1000, cv = createCanvas(W, H), g = cv.getContext('2d'); g.fillStyle = '#14040a'; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'lighter'; g.lineCap = 'round';
const K = [['cuc','vang'],['mau','do','vang'],['lieu','vang'],['dua','vang'],['vong','nga'],['lap','do']];
K.forEach(([k, m, m2], i) => { [.25, .9, 1.7].forEach((t, j) => { const c = T.taoChum(125 + i * 250, 170 + j * 320, 118, { kieu: k, mau: m, mau2: m2 || '' }); T.veNo(g, c, t * (k === 'lieu' ? 1.5 : 1), false); }); });
fs.writeFileSync('/tmp/v3/phao.png', cv.toBuffer('image/png'));
