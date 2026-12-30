# Bản 4 = bản 3 + phần thiệp làm lại (màn chọn, bìa, lúc mở, trang lời chúc)
import sys
SRC=sys.argv[1] if len(sys.argv)>1 else '/mnt/project-files/thiep-tet-duong-2027/ban-3-canh-3d/index.html'
OUT=sys.argv[2] if len(sys.argv)>2 else '/tmp/v4/index.html'
s=open(SRC).read()
def rp(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
rp('family=Phudu:wght@500;700;800','family=Noto+Serif+Display:ital,wght@0,500;0,600;1,500&family=Phudu:wght@500;700;800')
rp('rồi sáu tấm thiệp hiện ra. Chọn một tấm để mở và đọc lời chúc riêng.','rồi sáu tấm thiệp sơn mài đỏ thếp vàng xòe ra như quạt. Chọn một tấm, bìa mở như cánh cửa, cảnh đêm dựng đứng lên cùng lời chúc riêng.')
# ---------- kích thước ----------
i=s.index("  /* cạnh tấm thiệp trong lưới");j=s.index("*{box-sizing",i)
s=s[:i]+'''  --khac:"Noto Serif Display","Be Vietnam Pro",Georgia,serif;
  /* bề ngang tấm thiệp trong quạt (--g) và khi mở (--s), thiệp cao gấp 1,6 lần */
  --g:max(150px,min(70vw,calc((100*var(--vh) - 236px)/1.6),310px));
  --s:max(236px,min(88vw,400px,calc((100*var(--vh) - 116px)/1.6)));
}
@supports(height:1svh){:root{--vh:1svh}}
@media(min-aspect-ratio:1/1){:root{
  --g:max(120px,min(27vw,calc((100*var(--vh) - 244px)/1.6),380px));
  --s:max(236px,min(40vw,calc((100*var(--vh) - 130px)/1.6),470px))}}
'''+s[j:]
# ---------- CSS ----------
i=s.index("/* ---------- sân thiệp ---------- */");j=s.index("@media(prefers-reduced-motion:reduce)",i)
s=s[:i]+'''/* ---------- màn chọn: thiệp xòe như quạt, tấm giữa là tâm điểm ---------- */
#canh.nen{opacity:.26}
#san{position:fixed;inset:0;z-index:2;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:clamp(12px,2.6*var(--vh),30px) 0 clamp(6px,1.4*var(--vh),16px);overflow:hidden;transition:opacity .45s}
#san.nhuong{opacity:0}
.dau-trang{display:flex;align-items:center;justify-content:center;gap:16px;padding:0 16px}
.dau-trang .lich{flex:none;font-size:2.7px}
.dau-trang .bia-lich{box-shadow:0 5px 12px -4px #120206b3}
.dau-trang .am{visibility:hidden}
h1{margin:0;font:500 clamp(24px,min(4.8*var(--vh),7.3vw),44px)/1.1 var(--khac);letter-spacing:-.01em;color:var(--trung)}
.dau-trang p{margin:3px 0 0;color:#e9c794;font-size:15px;line-height:1.4}
#luoi{list-style:none;margin:0;padding:0;position:relative;flex:1;width:100%;touch-action:pan-y;cursor:grab;user-select:none;-webkit-user-select:none}
#luoi.keo{cursor:grabbing}
#luoi li{position:absolute;left:50%;top:50%;width:var(--g);height:calc(var(--g)*1.6);margin:calc(var(--g)*-.8) 0 0 calc(var(--g)*-.5);will-change:transform;perspective:1300px}
.the{display:block;position:relative;width:100%;height:100%;transform-style:preserve-3d;transition:transform .5s var(--em);border-radius:calc(var(--g)*.035);cursor:inherit}
#luoi .giua .the{cursor:pointer}
#luoi.bay-ra .the{transition:none}
#luoi .the:focus-visible{outline-offset:7px}
/* một tấm thiệp: mặt bìa sơn mài, lớp vàng bắt sáng, mặt lưng */
.mat,.mat>*,.lung{position:absolute;inset:0;border-radius:inherit}
.mat,.lung{overflow:hidden;backface-visibility:hidden;-webkit-backface-visibility:hidden;background:radial-gradient(120% 80% at 25% 0,#a3161a,#7a0d13 55%,#4d070d);box-shadow:0 0 0 .5px #ffcf8a30,0 2px 3px #0a010366,0 26px 44px -14px #050001d9,0 8px 16px -6px #050001a6}
.mat>b{inset:auto 9% 9%;font:500 calc(var(--c,var(--g))*.2)/1 var(--khac);color:var(--vang)} /* chỉ thấy khi ảnh bìa không tải được */
.mat>img,.lung>img{position:absolute;inset:0;width:100%;height:100%;display:block;object-fit:cover}
.kim{background:linear-gradient(104deg,#fff0 34%,#ffe9b0a6 45%,#fffdf2 50%,#ffe9b0a6 55%,#fff0 66%) var(--sx,130%) 0/260% 100% no-repeat;-webkit-mask:var(--kim) 0 0/100% 100%;mask:var(--kim) 0 0/100% 100%}
.mat>.vien{box-shadow:inset 0 0 0 1px #ffdca11f,inset 1px 1px 1px #ffe6c040;background:linear-gradient(150deg,#fff3dd17,#fff0 30%)}
.mat>.toi{background:#0b0103;opacity:var(--toi,0)}
.giua .kim{animation:lap-lanh 7s 1.2s ease-in-out infinite}
.giua.re .kim{animation:none}
@keyframes lap-lanh{0%{background-position:130% 0}34%,to{background-position:-32% 0}}
.lung{transform:rotateY(180deg)}
.chan{display:flex;flex-direction:column;align-items:center;gap:0;min-height:86px}
.cham{display:flex;align-items:center}
.cham button{width:30px;height:40px;display:grid;place-items:center}
.cham button::before{content:"";width:7px;height:7px;border-radius:50%;border:1px solid #efb040;transition:width .35s,background .35s}
.cham .xem::before{background:#efb040}
.cham .day::before{width:24px;border-radius:4px;background:#ffe0a0;border-color:#ffe0a0}
.cham .mui{width:44px;font:500 26px/1 var(--khac);color:#efb040}
.cham .mui::before{content:none}
.chan>button{min-height:44px;padding:0 14px;font-size:14px;color:#e9c794;text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px;text-decoration-color:#e9c79466}

/* ---------- thiệp đang mở: bìa mở như cánh cửa, cảnh dựng đứng lên ---------- */
#doc{position:fixed;inset:0;z-index:10;overflow:hidden;display:grid;place-content:center;justify-items:center;gap:14px;padding-top:calc(var(--s)*.1)}
.bay{position:relative;width:var(--s);height:calc(var(--s)*1.6)}
.sach{--c:var(--s);position:absolute;inset:0;perspective:calc(var(--s)*4.6);perspective-origin:50% 45%;transition:transform 1.3s cubic-bezier(.5,.05,.2,1)}
.trang{position:absolute;inset:0;border-radius:3px calc(var(--s)*.03) calc(var(--s)*.03) 3px;background:linear-gradient(90deg,#8a5a2a40,#8a5a2a00 6%),#f7ead2 url(anh/giay.webp) 0 0/320px;color:#3a1512;box-shadow:0 2px 3px #0a010366,0 30px 50px -18px #050001e6;visibility:hidden;transition:visibility 0s 1.3s}
.mo .trang{visibility:visible;transition:none}
.khung{position:absolute;left:0;right:0;top:0;aspect-ratio:1.6;overflow:hidden;border-radius:3px calc(var(--s)*.03) 0 0;background:linear-gradient(#12030a,#5c1214)}
.khung>*{position:absolute;inset:0;width:100%;height:100%;display:block}
.khung>i{background:#090103;opacity:.8;transition:opacity 1.6s ease .5s}
.mo .khung>i{opacity:0}
.khung>img{transform:scale(1.03) translate(var(--px,0),var(--py,0))}
/* hình chính: cắt rời, gập nằm trên mặt giấy rồi dựng đứng lên, nhô khỏi mép tranh */
.dung{position:absolute;left:0;right:0;top:0;aspect-ratio:1.6;perspective:calc(var(--s)*2.4);perspective-origin:50% 0;pointer-events:none}
.dung img{position:absolute;left:0;bottom:0;width:100%;height:auto;display:block;transform-origin:50% 100%;transform:rotateX(-92deg);opacity:0;filter:drop-shadow(0 0 7px #0a0103b3);transition:transform .7s cubic-bezier(.6,0,.8,.4),opacity .2s .5s}
.mo .dung img{transform:translate(var(--qx,0),var(--qy,0)) rotateX(0);opacity:1;transition:transform 1.25s cubic-bezier(.25,1.45,.4,1) .75s,opacity .15s .75s}
.bay.xong .dung img{transition:none}
.trang::after{content:"";position:absolute;left:0;right:0;top:calc(var(--s)*.625);height:calc(var(--s)*.05);background:linear-gradient(#5a2a1259,#5a2a1200);pointer-events:none}
.loi{position:absolute;left:0;right:0;top:calc(var(--s)*.625);bottom:0;padding:calc(var(--s)*.062) calc(var(--s)*.075) calc(var(--s)*.05);display:flex;flex-direction:column;gap:calc(var(--s)*.03);overflow:auto;scrollbar-width:none;outline:0;font-size:clamp(14px,calc(var(--s)*.0425),19px);line-height:1.56}
.loi>*{opacity:0;transform:translateY(9px);transition:opacity .3s}
.mo .loi>*{opacity:1;transform:none;transition:opacity .9s ease,transform 1s var(--em);transition-delay:calc(1.5s + var(--i)*.45s)}
.loi p{margin:0;text-wrap:pretty}
.loi .dau-loi{font:500 clamp(19px,calc(var(--s)*.0635),29px)/1.26 var(--khac);letter-spacing:-.008em;color:#8f1218;text-wrap:balance}
.ket{margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:12px;font:italic 500 1.12em/1.3 var(--khac);color:#8f1218}
.ket small{display:block;font:500 .84em/1.4 var(--chu);color:#3a1512}
.trien{flex:none;width:2.5em;height:2.5em;transform:rotate(-3deg)}
.bia{position:absolute;inset:0;border-radius:3px calc(var(--s)*.035) calc(var(--s)*.035) 3px;transform-origin:0 50%;transform-style:preserve-3d;transition:transform 1.3s cubic-bezier(.5,.05,.2,1)}
.mo .bia{transform:rotateY(-179.5deg)}
.bia .lung{border-radius:calc(var(--s)*.035) 3px 3px calc(var(--s)*.035)}
.bia .lung::after{content:"";position:absolute;inset:0;background:linear-gradient(270deg,#0a010399,#0a010300 14%)}
@media(min-aspect-ratio:1/1){.mo .sach{transform:translateX(50%)}}
#lai{min-height:48px;padding:0 26px;border-radius:24px;border:1px solid #efb04099;background:#3b0b13cc;color:var(--nhat);font-weight:500;font-size:16px;opacity:0;transition:opacity .4s}
.mo #lai{opacity:1;transition:opacity .6s 1.4s}
/* điện thoại xoay ngang: trang thiệp nằm ngang, cảnh bên trái, chữ bên phải */
@media(min-aspect-ratio:1/1) and (max-height:520px){
  .dau-trang p{display:none}
  .chan{flex-direction:row;min-height:44px}
  :root{--g:max(96px,calc((100*var(--vh) - 128px)/1.6))}
  .bay{width:min(92vw,640px);height:calc(100*var(--vh) - 74px)}
  #doc{gap:8px;padding-top:0;--s:min(46vw,320px)}
  .mo .sach{transform:none}
  .mo .bia{opacity:0;transition:transform 1.3s cubic-bezier(.5,.05,.2,1),opacity .3s .9s}
  .khung,.dung{right:auto;width:var(--s);top:auto;bottom:0}
  .khung{border-radius:0 0 0 3px;aspect-ratio:auto;top:0;height:100%}
  .khung>img{object-fit:cover}
  .trang::after{content:none}
  .loi{left:var(--s);top:0;padding:14px 18px;gap:8px;font-size:14px;line-height:1.45}
  .loi .dau-loi{font-size:18px}
  .trien{display:none}
}

'''+s[j:]
# ---------- HTML ----------
i=s.index('<main id="san" hidden>');j=s.index('<script>',i)
s=s[:i]+'''<main id="san" hidden>
  <header class="dau-trang">
    <div id="lich-nho" class="lich" aria-hidden="true"><div class="bia-lich"></div><div class="xap"></div><div class="to"></div><div class="nep"></div></div>
    <div><h1>Chào năm mới 2027</h1><p id="moi">Vuốt để xem, chạm một tấm để mở</p></div>
  </header>
  <ul id="luoi"></ul>
  <div class="chan"><div class="cham" id="cham"></div><button id="tuadau" type="button">Xem lại từ đầu</button></div>
</main>

<section id="doc" role="dialog" aria-modal="true" aria-label="Thiệp" hidden>
  <div class="bay"><div class="sach">
    <div class="trang"></div>
    <div class="bia" aria-hidden="true"></div>
  </div></div>
  <button id="lai" type="button">Chọn thiệp khác</button>
</section>

'''+s[j:]
rp("""   - ten: chữ trên bìa, đọc liền sau "Một đêm"
""","""   - ten: tên nơi, dùng cho trình đọc màn hình (chữ vàng trên bìa nằm sẵn trong ảnh bìa)
""")
rp("là một đoạn, nên giữ 3 đoạn ngắn","là một đoạn, đoạn đầu in lớn, nên giữ 3 đoạn ngắn")
# ---------- JS ----------
i=s.index("  /* ---------- 4. thiệp bay ra ---------- */");j=s.index("  const batDau = async () => {",i)
s=s[:i]+r'''  /* ---------- 4. thiệp xòe ra như quạt ----------
     vt: thiệp đang ở giữa (số lẻ khi đang kéo). Mỗi tấm đứng trên một vòng tròn lớn có tâm ở rất xa phía dưới. */
  const N = THIEP.length, GIUA = Math.min(3, N - 1), daMo = new Set();
  const matBia = t => `<span class="mat" style="--kim:url(anh/bia-${t.tranh}-kim.webp)"><b>${tron(t.ten)}</b><img alt="" draggable="false" fetchpriority="low" src="anh/bia-${t.tranh}.webp" onerror="this.remove()"><i class="kim"></i><i class="vien"></i><i class="toi"></i></span>`;
  const matLung = '<span class="lung"><img alt="" draggable="false" src="anh/bia-lung.webp" onerror="this.remove()"></span>';
  luoi.innerHTML = THIEP.map((t, i) => `<li><button type="button" class="the" id="the-${i}" aria-label="Một đêm ${tron(t.ten)}, mở thiệp">${matBia(t)}${matLung}</button></li>`).join('');
  $('cham').innerHTML = `<button type="button" class="mui" aria-label="Thiệp trước">‹</button>${THIEP.map(t => `<button type="button" class="nut" aria-label="Xem thiệp ${tron(t.ten)}"></button>`).join('')}<button type="button" class="mui" aria-label="Thiệp sau">›</button>`;
  document.querySelector('#lich-nho .to').innerHTML = matTo(NAM_MOI);
  const cacThe = [...luoi.children], nut = [...document.querySelectorAll('.nut')];
  let vt = GIUA, chuyen = 0;
  const cho6 = i => { // chỗ của tấm thứ i trên quạt
    const g = cacThe[0].offsetWidth || 240, d = i - vt, a = Math.abs(d), R = g * 5.2;
    const buoc = innerWidth > innerHeight ? Math.min(g * .66, (innerWidth - g) / 5.1) : g * .9, r = Math.asin(kep(buoc / R)) * d;
    return { x: Math.sin(r) * R, y: (1 - Math.cos(r)) * R, r: r * 57.3, s: 1.04 - .15 * muot(a) - .03 * Math.max(0, a - 1), t: .42 * muot(a) + .10 * kep(a - 1), z: 50 - Math.round(a * 8), d };
  };
  const datThe = (li, q, lat = 0) => {
    li.style.transform = `translate3d(${q.x.toFixed(1)}px,${q.y.toFixed(1)}px,0) rotate(${q.r.toFixed(2)}deg) scale(${q.s.toFixed(3)})`;
    li.style.zIndex = q.z;
    li.style.setProperty('--toi', q.t.toFixed(3));
    li.firstChild.style.transform = lat ? `rotateY(${lat.toFixed(1)}deg)` : '';
  };
  const xep = () => {
    const giua = kep(Math.round(vt), 0, N - 1);
    cacThe.forEach((li, i) => { const q = cho6(i); datThe(li, q); li.classList.toggle('giua', i === giua); li.style.setProperty('--sx', `${(50 - q.d * 90).toFixed(0)}%`); });
    nut.forEach((b, i) => { b.classList.toggle('day', i === giua); b.classList.toggle('xem', daMo.has(i)); });
  };
  const den = i => new Promise(ok => { // đưa tấm i vào giữa
    i = kep(i, 0, N - 1);
    const ma = ++chuyen, v0 = vt, ms = it.matches ? 0 : 260 + 200 * Math.min(2, Math.abs(i - v0)), t0 = performance.now();
    taiTrong(i);
    if (!ms || Math.abs(i - v0) < .002) { vt = i; xep(); return ok(true); }
    const f = now => { if (ma !== chuyen) return ok(false); const p = kep((now - t0) / ms); vt = v0 + (i - v0) * (1 - (1 - p) ** 3); xep(); p < 1 ? requestAnimationFrame(f) : ok(true); };
    requestAnimationFrame(f);
  });
  const daTai = new Set();
  const taiTrong = i => { const k = THIEP[i]?.tranh; if (!k || daTai.has(k)) return; daTai.add(k); for (const l of ['nen', 'chinh']) new Image().src = `anh/trong-${k}-${l}.webp`; };
  { // vuốt, kéo, bánh xe chuột, nghiêng theo con trỏ
    let k = null, vua = 0;
    luoi.addEventListener('pointerdown', e => { if (e.button) return; chuyen++; k = { x: e.clientX, v: vt, t: e.timeStamp, xt: e.clientX, tt: e.timeStamp, toc: 0, di: false, id: e.pointerId }; });
    addEventListener('pointermove', e => {
      if (k && e.pointerId === k.id) {
        const dx = e.clientX - k.x;
        if (!k.di && Math.abs(dx) > 7) { k.di = true; luoi.classList.add('keo'); }
        if (k.di) {
          k.toc = .7 * k.toc + .3 * (e.clientX - k.xt) / Math.max(1, e.timeStamp - k.tt); k.xt = e.clientX; k.tt = e.timeStamp;
          const g = cacThe[0].offsetWidth || 240, b = innerWidth > innerHeight ? Math.min(g * .66, (innerWidth - g) / 5.1) : g * .9;
          vt = k.v - dx / b; if (vt < 0) vt *= .3; if (vt > N - 1) vt = N - 1 + (vt - N + 1) * .3;
          xep();
        }
      }
      if (e.pointerType === 'mouse' && !san.hidden && dang < 0) nghieng(e.clientX / innerWidth - .5, e.clientY / innerHeight - .5);
      if (dang >= 0) thiSai(e.clientX / innerWidth - .5, e.clientY / innerHeight - .5);
    });
    const tha = e => { if (!k || e.pointerId !== k.id) return; const q = k; k = null; luoi.classList.remove('keo'); if (q.di) { vua = performance.now(); den(Math.round(vt - kep(q.toc * .55, -1.2, 1.2))); } else if (Math.abs(vt - Math.round(vt)) > .01) den(Math.round(vt)); };
    addEventListener('pointerup', tha); addEventListener('pointercancel', tha);
    let banh = 0;
    luoi.addEventListener('wheel', e => { const d = Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY; if (Math.abs(d) < 8 || performance.now() - banh < 260) return; banh = performance.now(); den(Math.round(vt) + Math.sign(d)); }, { passive: true });
    cacThe.forEach((li, i) => {
      li.firstChild.onclick = async () => { if (performance.now() - vua < 250 || ban || dang >= 0) return; if (await den(i)) moThiep(i); };
      li.firstChild.addEventListener('focus', () => { if (li.firstChild.matches(':focus-visible')) den(i); });
    });
    nut.forEach((b, i) => b.onclick = () => den(i));
    const [truoc, sau] = document.querySelectorAll('.mui');
    truoc.onclick = () => den(Math.round(vt) - 1); sau.onclick = () => den(Math.round(vt) + 1);
    addEventListener('deviceorientation', e => { if (e.gamma == null) return; const x = kep(e.gamma / 50, -.5, .5), y = kep((e.beta - 45) / 60, -.5, .5); if (dang >= 0) thiSai(x, y); else if (!san.hidden) nghieng(x, y); });
  }
  let nghiengHen = 0;
  const nghieng = (x, y) => { // tấm giữa nghiêng nhẹ theo con trỏ hoặc điện thoại, vệt sáng chạy trên vàng
    const li = cacThe[kep(Math.round(vt), 0, N - 1)];
    if (it.matches || !li || !li.classList.contains('giua')) return;
    li.classList.add('re');
    li.style.setProperty('--sx', `${(50 - x * 170 - y * 40).toFixed(0)}%`);
    li.firstChild.style.transform = `rotateY(${(x * 20).toFixed(1)}deg) rotateX(${(-y * 14).toFixed(1)}deg)`;
    clearTimeout(nghiengHen); nghiengHen = setTimeout(() => { cacThe.forEach(e => e.classList.remove('re')); if (dang < 0) li.firstChild.style.transform = ''; }, 1600);
  };
  const thiSai = (x, y) => { // trong thiệp mở: nền và hình chính lệch nhau, thấy được chiều sâu
    if (it.matches) return;
    const g = trang.style; g.setProperty('--px', `${(x * 1.6).toFixed(2)}%`); g.setProperty('--py', `${(y * 1.2).toFixed(2)}%`); g.setProperty('--qx', `${(-x * 2.4).toFixed(2)}%`); g.setProperty('--qy', `${(-Math.abs(y) * .4).toFixed(2)}%`);
  };
  addEventListener('resize', () => { if (!san.hidden) xep(); });

  const raSan = async (id, dong) => {
    datNen();
    san.hidden = false;
    $('boqua').hidden = true;
    noi('');
    vt = GIUA; taiTrong(GIUA);
    if (dong) {
      const a = lich.getBoundingClientRect(), b = $('lich-nho').getBoundingClientRect(), k = b.width / lich.offsetWidth, m = luoi.getBoundingClientRect();
      const x0 = a.left + a.width / 2 - m.left - m.width / 2, y0 = a.top + a.height / 2 - m.top - m.height / 2, s0 = kep(a.width / (cacThe[0].offsetWidth || 240), .1, .6);
      $('lich-nho').style.visibility = 'hidden';
      const chuDau = document.querySelector('.dau-trang>div:last-child'), chan = document.querySelector('.chan');
      for (const e of [chuDau, chan]) e.animate([{ opacity: 0, transform: 'translateY(12px)' }, { opacity: 1, transform: 'none' }], { duration: 800, delay: e === chan ? 2300 : 650, easing: 'cubic-bezier(.22,.8,.24,1)', fill: 'backwards' });
      const veCho = lich.animate([{ transform: lich.style.transform || 'none' }, { transform: `translate(${b.left + b.width / 2 - lich.offsetLeft - lich.offsetWidth / 2}px,${b.top + b.height / 2 - lich.offsetTop - lich.offsetHeight / 2}px) scale(${k})` }], { duration: 950, delay: 420, easing: 'cubic-bezier(.6,0,.2,1)', fill: 'forwards' }).finished;
      cacThe.forEach(li => li.classList.remove('giua'));
      luoi.classList.add('bay-ra');
      await chay(2700, id, p => cacThe.forEach((li, i) => { // bay ra từ cuốn lịch, úp lưng, chụm thành xấp rồi xòe quạt và lật mặt
        const q = cho6(i), ra = muot((p - i * .035) / .36), xoe = muot((p - .36 - Math.abs(i - GIUA) * .02) / .42), lat = muot((p - .42 - i * .035) / .32);
        const X = x0 * (1 - ra) + (i - GIUA) * 3 * ra, Y = y0 * (1 - ra) - Math.sin(ra * Math.PI) * innerHeight * .10 - (i - GIUA) * 2 * ra, S = s0 + (.86 - s0) * ra;
        datThe(li, { x: X + (q.x - X) * xoe, y: Y + (q.y - Y) * xoe, r: (1 - ra) * -24 + ((i - GIUA) * 1.6 * ra) * (1 - xoe) + q.r * xoe, s: S + (q.s - S) * xoe, t: q.t * xoe, z: lat > .5 ? q.z : 40 + i }, 180 * (1 - lat));
        li.style.opacity = kep((p - i * .035) * 14);
      }));
      cacThe.forEach(li => { li.style.opacity = ''; });
      await veCho;
      kiem(id);
      $('lich-nho').style.visibility = '';
    }
    luoi.classList.remove('bay-ra');
    cacThe.forEach(li => { li.style.opacity = ''; });
    $('lich-nho').style.visibility = '';
    xep();
    lich.hidden = true;
    lich.style.transform = '';
    lich.getAnimations().forEach(x => x.cancel());
  };

'''+s[j:]
rp("    $('the-0').focus({ preventScroll: true });","    $('the-' + GIUA).focus({ preventScroll: true });")
i=s.index("  /* ---------- 5. mở một tấm thiệp ---------- */");j=s.index("  addEventListener('keydown', e => {",i)
s=s[:i]+r'''  /* ---------- 5. mở một tấm thiệp ---------- */
  // chỗ trời trống để pháo nở trong tranh thiệp: [x1, y1, x2, y2, cỡ], và miệng rồng, tính theo khung tranh
  const TRONG = {
    halong: [.84, .30, .10, .24, 1], hanoi: [.15, .30, .86, .26, 1], hue: [.13, .26, .87, .24, .9],
    danang: [.33, .24, .12, .36, 1, .872, .165], hoian: [.22, .20, .76, .19, .9], saigon: [.17, .28, .90, .22, 1]
  };
  const doc = $('doc'), bay = doc.querySelector('.bay'), sach = doc.querySelector('.sach'), trang = doc.querySelector('.trang'), bia = doc.querySelector('.bia');
  let dang = -1, ban = false, troiThiep = null, nhip = 0;
  const dotPhao = () => { // pháo hoa thật, nở sau lưng hình chính
    const c = trang.querySelector('canvas'), kh = trang.querySelector('.khung'), t = THIEP[dang], K = KICH[t.tranh], h = TRONG[t.tranh], w = kh.clientWidth || 300, cao = kh.clientHeight || w / 1.6;
    troiThiep = taoTroi(c, () => [w, cao]);
    troiThiep.dat = cao * .82;
    if (it.matches) return troiThiep.chup([[taoChum(w * h[0], cao * h[1], w * .15 * h[4], { kieu: K[0][3], mau: K[0][4], mau2: K[0][5] }), .8]]);
    let i = 0;
    const phat = () => { const k = K[i % K.length], j = i % 2 * 2; troiThiep.ban(w * (h[j] + ngau(-.03, .03)), cao * (h[j + 1] + ngau(-.04, .04)), w * h[4] * (i ? ngau(.10, .15) : .17), { kieu: k[3], mau: k[4], mau2: k[5], len: i ? .8 : .5 }); i++; };
    phat();
    nhip = setInterval(phat, 2000);
    if (h[5]) setTimeout(() => troiThiep?.phunLua(w * h[5], cao * h[6], w * .22, -.42, 1700), 1000);
  };
  const tatPhao = () => { clearInterval(nhip); troiThiep?.xoa(); troiThiep = null; };
  const nghi = ms => new Promise(ok => setTimeout(ok, it.matches ? 0 : ms));
  const tuThe = () => { // đường bay giữa chỗ trên quạt và giữa màn hình
    const a = $('the-' + dang).getBoundingClientRect(), c = bay.getBoundingClientRect();
    return `translate(${a.left + a.width / 2 - c.left - c.width / 2}px,${a.top + a.height / 2 - c.top - c.height / 2}px) scale(${a.width / (bay.offsetWidth || 1)})`;
  };
  const TRIEN = '<svg class="trien" viewBox="0 0 40 40" aria-hidden="true"><path d="M3.2 2.6 20 2l17 .9.8 16.7-.7 17.6-17 .8-17.4-.9L2 20z" fill="#b3161c"/><g fill="none" stroke="#fbeed6" stroke-width="2.5" stroke-linecap="square"><path d="M8 8.5h9v5.5H8v5.500h9M23 8.500h9v11h-9z"/><path d="M8 24h9v3.500H8v5h9M23 24h9l-5 9"/></g></svg>';
  async function moThiep(i) {
    if (ban || dang >= 0) return;
    ban = true;
    dang = i;
    const t = THIEP[i], the = $('the-' + i);
    the.style.transform = '';
    bia.innerHTML = matBia(t) + matLung;
    trang.removeAttribute('style');
    trang.innerHTML = `<div class="khung"><img alt="" src="anh/trong-${t.tranh}-nen.webp" onerror="this.remove()"><canvas></canvas><i></i></div><div class="dung"><img alt="" src="anh/trong-${t.tranh}-chinh.webp" onerror="this.remove()"></div>
      <div class="loi" tabindex="-1">${t.loi.map((l, j) => `<p${j ? '' : ' class="dau-loi"'}>${tron(l)}</p>`).join('')}<div class="ket"><span>${tron(LOI_KET)}${NGUOI_GUI ? `<small>${tron(NGUOI_GUI)}</small>` : ''}</span>${TRIEN}</div></div>`;
    const loi = trang.querySelector('.loi');
    [...loi.children].forEach((p, j) => p.style.setProperty('--i', j));
    doc.setAttribute('aria-label', `Một đêm ${t.ten}`);
    doc.hidden = false;
    const tu = tuThe();
    the.style.visibility = 'hidden';
    san.classList.add('nhuong');
    san.inert = true;
    loi.focus({ preventScroll: true });
    if (!it.matches) await bay.animate([{ transform: tu }, { transform: 'none' }], { duration: 620, easing: 'cubic-bezier(.3,.1,.15,1)' }).finished;
    doc.classList.add('mo');
    await nghi(1250);
    dotPhao();
    daMo.add(i);
    ban = false;
    await nghi(1100);
    if (dang === i && doc.classList.contains('mo')) bay.classList.add('xong');
  }
  async function dongThiep() {
    if (ban || dang < 0) return;
    ban = true;
    const the = $('the-' + dang);
    the.setAttribute('aria-label', `Một đêm ${THIEP[dang].ten}, đã đọc, mở lại`);
    if (daMo.size === N) $('moi').textContent = 'Bạn đã mở đủ sáu tấm, chúc 2027 đi được cả sáu nơi';
    bay.classList.remove('xong');
    doc.classList.remove('mo');
    await nghi(1250);
    tatPhao();
    san.classList.remove('nhuong');
    xep();
    if (!it.matches) await bay.animate([{ transform: 'none' }, { transform: tuThe() }], { duration: 480, easing: 'cubic-bezier(.5,0,.2,1)', fill: 'forwards' }).finished;
    the.style.visibility = '';
    doc.hidden = true;
    bay.getAnimations().forEach(a => a.cancel());
    san.inert = false;
    the.focus({ preventScroll: true });
    dang = -1;
    ban = false;
  }
  $('lai').onclick = dongThiep;
  doc.onclick = e => { if (e.target === doc) dongThiep(); };
'''+s[j:]
rp("    if (e.key === 'Tab' && dang >= 0)","    if (!san.hidden && dang < 0 && (e.key === 'ArrowLeft' || e.key === 'ArrowRight')) { const i = kep(Math.round(vt) + (e.key === 'ArrowLeft' ? -1 : 1), 0, N - 1); den(i); if (document.activeElement?.classList.contains('the')) $('the-' + i).focus({ preventScroll: true }); }\n    if (e.key === 'Tab' && dang >= 0)")
rp("""'500 16px "Be Vietnam Pro"']""","""'500 16px "Be Vietnam Pro"', '500 24px "Noto Serif Display"']""")
rp("  const matBia = t =>","  const matBia = t =>")
rp('--kim:url(anh/bia-${t.tranh}-kim.webp)','--kim:url(${KIM[t.tranh]})')
rp(", nho-*: hình trong lưới thiệp.",".\n     bia-*: bìa sơn mài của từng thiệp, trong-*: nền và hình chính dựng đứng trong thiệp.")
i=s.rindex('<script>\n{')
s=s[:i]+'<script>\n/* khuôn phần thếp vàng trên bìa, để vệt sáng chỉ chạy trên vàng */\nconst KIM = '+open('/tmp/v4/kim.json').read()+';\n</script>\n'+s[i:]
for w in ['NGHIENG','biaNgoai','chupPhao','veTranh','.the[','.tranh.','nho-']:
    if w in s: k=s.index(w);print('CÒN SÓT',w,s[max(0,k-60):k+60].replace('\n',' '))
open(OUT,'w').write(s);print(len(s))
