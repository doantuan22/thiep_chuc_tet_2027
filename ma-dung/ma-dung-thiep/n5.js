const {JSDOM,VirtualConsole}=require('jsdom'),fs=require('fs');
const html=fs.readFileSync('/tmp/v4/index.html','utf8').replace(/<link[^>]*>/g,'');
const wait=ms=>new Promise(r=>setTimeout(r,ms));
async function run(name,reduce,f,anhLoi){const errs=[];const vc=new VirtualConsole();vc.on('jsdomError',e=>errs.push(e.message));vc.on('error',(...a)=>errs.push(a.join(' ')));
 const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){
  w.matchMedia=()=>({matches:reduce});const cx=new Proxy({},{get:(t,k)=>/create.*Gradient/.test(k)?()=>({addColorStop(){}}):k in t?t[k]:(...a)=>{w.__calls=(w.__calls||0)+1;for(const v of a)if(typeof v==='number'&&!isFinite(v))errs.push('canvas NaN '+String(k))},set:(t,k,v)=>(t[k]=v,true)});w.HTMLCanvasElement.prototype.getContext=()=>cx;w.Path2D=class{moveTo(...a){if(a.some(v=>!isFinite(v)))errs.push('path NaN')}lineTo(...a){if(a.some(v=>!isFinite(v)))errs.push('path NaN')}};w.document.fonts={load:()=>Promise.resolve()};
  Object.defineProperty(w.HTMLImageElement.prototype,'src',{set(v){this._s=v;setTimeout(()=>anhLoi?this.onerror&&this.onerror({}):this.onload&&this.onload(),20)},get(){return this._s||''}});if(!anhLoi)Object.defineProperty(w.HTMLImageElement.prototype,'naturalWidth',{get(){return 960}});
  const all=new WeakMap();w.Element.prototype.getAnimations=function(){return[...(all.get(this)||[])]};
  w.Element.prototype.animate=function(k,o){const s=all.get(this)||new Set();all.set(this,s);let no,ok;const f=new w.Promise((a,b)=>{ok=a;no=b});let used=false;const a={cancel(){s.delete(a);clearTimeout(t);if(used)no(new w.DOMException('x','AbortError'))},get finished(){used=true;return f}};s.add(a);
   for(const q of k)if(/NaN|undefined/.test(JSON.stringify(q)))errs.push('NaN '+JSON.stringify(q));
   const t=setTimeout(()=>{if(!o.fill||o.fill==='backwards')s.delete(a);ok(a)},(o.duration||0)+(o.delay||0));return a};
  for(const[p,v]of[['offsetWidth',300],['offsetHeight',240]])Object.defineProperty(w.HTMLElement.prototype,p,{get(){return v}});
  w.Element.prototype.getBoundingClientRect=()=>({left:10,top:20,width:150,height:150});}});
 const w=dom.window,$=i=>w.document.getElementById(i);w.addEventListener('unhandledrejection',e=>errs.push('unh'));
 process.removeAllListeners('unhandledRejection');process.on('unhandledRejection',e=>errs.push('UNH '+(e&&e.name||String(e))));
 try{await f(w,$)}catch(e){errs.push('TEST '+e.stack)}console.log(name,errs.length?errs:'OK','| don:',!!w.document.querySelector('body>.don'));w.close()}
const cards=async(w,$)=>{for(let i=0;i<6;i++){$('the-'+i).click();await wait(1700);const t=w.document.querySelector('.trang').textContent;if($('doc').hidden||!$('doc').classList.contains('mo')||t.length<120)throw Error('open '+i);$('lai').click();await wait(1900);if(!$('doc').hidden)throw Error('close '+i)}console.log($('moi').textContent)};

(async()=>{await run('vuốt và phím',false,async(w,$)=>{while($('boqua').hidden)await wait(50);$('boqua').click();await wait(400);
const giua=()=>[...$('luoi').children].findIndex(e=>e.classList.contains('giua'));const P=(t,x,el)=>{const e=new w.Event(t,{bubbles:true});Object.assign(e,{clientX:x,clientY:300,pointerId:1,button:0,pointerType:'touch'});(el||w).dispatchEvent(e)};
if(giua()!==3)throw Error('giữa ban đầu '+giua());P('pointerdown',300,$('luoi'));for(let x=300;x>=60;x-=20){P('pointermove',x);await wait(12)}P('pointerup',60);$('the-3').click();await wait(900);if(!$('doc').hidden)throw Error('vuốt mà lại mở');const g=giua();if(g<=3)throw Error('vuốt không đổi '+g);
w.dispatchEvent(new w.KeyboardEvent('keydown',{key:'ArrowLeft'}));await wait(700);if(giua()!==g-1)throw Error('phím '+giua());w.document.querySelectorAll('.nut')[0].click();await wait(1000);if(giua()!==0)throw Error('chấm');w.document.querySelectorAll('.mui')[0].click();await wait(500);if(giua()!==0)throw Error('mũi tên đầu');w.document.querySelectorAll('.mui')[1].click();await wait(700);if(giua()!==1)throw Error('mũi tên');
$('the-5').click();await wait(4200);if(!$('doc').classList.contains('mo')||!/Sài Gòn/.test($('doc').getAttribute('aria-label')))throw Error('mở tấm xa');$('lai').click();await wait(2300);if(!$('doc').hidden)throw Error('đóng');console.log('z giữa',$('luoi').children[5].style.zIndex,$('luoi').children[5].style.transform)});process.exit()})()