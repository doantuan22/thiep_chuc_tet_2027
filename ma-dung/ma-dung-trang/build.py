import re,json
s=open('/mnt/project-files/thiep-tet-duong-2027/ban-2-dem-do-vang.html').read()
phao=open('/tmp/v3/phao.js').read(); vt=json.load(open('/tmp/v3/vitri.json'))
def rp(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
rp('tông sơn mài đỏ vàng. Cuốn lịch bloc của năm 2026 bay hết từng tờ','tông đỏ vàng, cảnh dựng 3D. Cuốn lịch bloc của năm 2026 treo trên bức tường đỏ có đèn lồng và mai vàng, bay hết từng tờ')
rp('người xem xé tờ cuối cùng, pháo hoa nở trên','người xem xé tờ cuối cùng, pháo hoa nở trên')
# ---- CSS nền
cut('/* ---------- bầu trời','/* ---------- cuốn lịch bloc','''/* ---------- nền: bức tường treo lịch, rồi trời đêm và các thành phố ---------- */
.troi,.troi>i,#phao,#canh{position:fixed;inset:0}
.troi{overflow:hidden;z-index:-2}
.dem{background:radial-gradient(130% 62% at 50% 106%,#6a1716 0,#33090f 42%,#12030800 100%),#0b0204}
.tuong{background:#5a0f12 radial-gradient(circle at 42% 40%,#a81d1c 0,#5f0d10 45%,#22050a 100%) 50% 50%/cover;transition:opacity 1.3s ease}
body.sang .tuong{opacity:0}
#phao{z-index:-1;width:100%;height:100%;pointer-events:none}
#canh{z-index:-1;overflow:hidden;pointer-events:none;transition:opacity 1.2s}
#canh.nen{opacity:.34}
.noi{position:absolute;inset:0;transform-origin:50% 100%;will-change:opacity,transform}
.noi img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--x) 100%}
.sang-len{opacity:0;transition:opacity 1s ease}
.ro .sang-len{opacity:1}
.doc .noi img{inset:auto auto 0 50%;width:112%;height:auto;transform:translateX(var(--dx,-50%));-webkit-mask-image:linear-gradient(#0000,#000 26%);mask-image:linear-gradient(#0000,#000 26%)}
/* cánh mai rơi chậm trước bức tường */
#hoa{position:fixed;inset:0;z-index:4;overflow:hidden;pointer-events:none;transition:opacity 1s}
body.sang #hoa{opacity:0;visibility:hidden;transition:opacity 1s,visibility 0s 1s}
#hoa i{position:absolute;top:-6vh;left:var(--l);width:var(--w);height:var(--w);animation:roi var(--t) linear var(--d) infinite}
#hoa i::before{content:"";display:block;width:100%;height:100%;border-radius:78% 8% 70% 62%;background:radial-gradient(circle at 78% 18%,#e08a16,#ffc93f 45%,#ffdf7a);box-shadow:0 1px 2px #1a030655;animation:lat calc(var(--t)/4) ease-in-out infinite alternate}
@keyframes roi{25%{translate:4vw 26vh}50%{translate:-1vw 54vh}75%{translate:5vw 82vh}to{translate:1vw 114vh}}
@keyframes lat{from{transform:rotate3d(1,.4,.2,-70deg)}to{transform:rotate3d(1,.2,.9,120deg)}}

''')
# ---- lịch: ánh đèn từ góc trái trên
rp('background:linear-gradient(#bb2430,#8f1822);box-shadow:0 1.6em 3em -.8em #120206b3,inset 0 0 0 .14em #efb04099}','background:radial-gradient(120% 90% at 22% 0,#cf3330,#9c1a22 48%,#6d0f18);box-shadow:1.3em 1.9em 2.6em -.6em #080102d9,.35em .55em .7em #08010280,inset 0 0 0 .14em #efb04099,inset .1em .1em .5em #ffb07a55}')
rp('.mat-to{position:absolute;left:0;top:0;width:18em;height:20em;padding:1.35em 1.2em 0;text-align:center;font-family:var(--tua);background:var(--giay);overflow:hidden}','.mat-to{position:absolute;left:0;top:0;width:18em;height:20em;padding:1.35em 1.2em 0;text-align:center;font-family:var(--tua);background:linear-gradient(118deg,#fffaf0,#fdeed2 52%,#f3d9ae);overflow:hidden}')
rp('#nhac{position:fixed;z-index:4;','#nhac{text-shadow:0 1px 3px #14030699,0 0 18px #14030699;position:fixed;z-index:4;')
rp('#boqua{position:fixed;','#nhac.ten-noi{top:auto!important;bottom:max(7vh,64px);font:800 clamp(34px,min(10vw,9vh),64px)/1.1 var(--tua);color:var(--trung);text-shadow:0 2px 5px #14030699,0 0 30px #140306cc}\n#boqua{text-shadow:0 1px 3px #140306;position:fixed;')
# ---- thiệp
rp('.tranh svg{position:absolute;inset:0;width:100%;height:100%;display:block}','.tranh img,.tranh canvas{position:absolute;inset:0;width:100%;height:100%;display:block}\n.tranh img{object-fit:cover;object-position:var(--x,50%) 100%}\n.tranh::after{content:"";position:absolute;inset:55% 0 0;background:linear-gradient(#0b020400,#0b0204c7)}')
rp('background:#23060c;box-shadow:0 1px 2px #12020680','background:linear-gradient(#14040a,#6a1716);box-shadow:0 1px 2px #12020680')
rp('.ten{position:absolute;color:var(--trung);left:7%;top:8%;','.ten{position:absolute;z-index:1;color:var(--trung);left:7%;bottom:6%;text-shadow:0 1px 3px #0b0204;')
cut('/* tranh động','/* ---------- tấm thiệp đang đọc','''.tranh.ro .sang-len{opacity:1;transition-duration:1.5s}

''')
# ---- HTML
cut('<div class="troi"','<div id="lich"','''<div class="troi" aria-hidden="true"><i class="dem"></i><i class="tuong"></i></div>
<div id="canh" aria-hidden="true" hidden></div>
<canvas id="phao" aria-hidden="true"></canvas>
<div id="hoa" aria-hidden="true"></div>

''')
# ---- JS: bỏ hình vẽ cũ
cut('  /* =====================================================================\n     Sáu cảnh đêm','  /* ---------- tờ lịch ---------- */','''  /* =====================================================================
     Sáu cảnh đêm là ảnh dựng 3D trong thư mục anh/.
     ngang-*: cho màn hình ngang, doc-*: cho điện thoại, nho-*: hình trong lưới thiệp.
     toi: lúc chưa lên đèn, sang: lúc đèn sáng.
     x: phần ảnh giữ lại khi phải cắt hai bên (%), nuoc: mép nước, dat: chân trời (tỉ lệ chiều cao ảnh, 0 là không có),
     mieng: miệng rồng và hướng phun lửa.
     ===================================================================== */
  const NOI = '''+json.dumps(vt,ensure_ascii=False).replace('"','')+''';
  const DOC = innerWidth < innerHeight, BO = DOC ? 'doc' : 'ngang';
  const lap = (n, f) => Array.from({ length: n }, (_, i) => f(i)).join('');

''')
cut('  /* ---------- pháo hoa ----------','  /* ---------- 3. đêm hội',phao+'''
  const troi = taoTroi($('phao'), () => [innerWidth, innerHeight]);
  addEventListener('resize', troi.co);

  /* ---------- ảnh: tải lần lượt theo thứ tự sẽ hiện ---------- */
  const canh = $('canh');
  canh.classList.toggle('doc', DOC);
  canh.innerHTML = THIEP.map(t => `<div class="noi" hidden style="--x:${NOI[t.tranh].x}%${NOI[t.tranh].mieng ? ';--dx:-55.2%' : ''}"><img alt=""><img class="sang-len" alt=""></div>`).join('');
  const noiCanh = [...canh.children];
  const taiAnh = (e, src) => new Promise(ok => { e.onload = () => (e.decode ? e.decode().catch(() => {}) : Promise.resolve()).then(() => ok(true)); e.onerror = () => { e.style.visibility = 'hidden'; ok(false); }; e.src = src; });
  const sanAnh = THIEP.map(() => { let ok; const p = new Promise(o => ok = o); p.ok = ok; return p; });
  const tuongAnh = taiAnh(new Image(), `anh/lich-${BO}.webp`).then(co => { if (co) document.querySelector('.tuong').style.backgroundImage = `url(anh/lich-${BO}.webp)`; });
  const taiCanh = async () => {
    await tuongAnh;
    for (const i of it.matches ? [5] : THIEP.keys()) { const [a, b] = noiCanh[i].children, k = THIEP[i].tranh; const r = await Promise.all([taiAnh(a, `anh/${BO}-${k}-toi.webp`), taiAnh(b, `anh/${BO}-${k}-sang.webp`)]); sanAnh[i].ok(r[0] && r[1]); }
  };
  taiCanh();
  $('hoa').innerHTML = it.matches ? '' : lap(9, i => `<i style="--l:${(i * 37 + 6) % 96}%;--w:${9 + i * 5 % 8}px;--t:${(11 + i * 3.7 % 7).toFixed(1)}s;--d:${(-i * 2.3).toFixed(1)}s"></i>`);

  // điểm (u, v) trên ảnh rơi vào đâu trên màn hình
  const diem = (img, u, v, xp = 50) => {
    const r = img.getBoundingClientRect(), W = img.naturalWidth || 1, H = img.naturalHeight || 1, k = Math.max(r.width / W, r.height / H);
    return [r.left + (r.width - W * k) * xp / 100 + u * W * k, r.top + (r.height - H * k) + v * H * k, W * k];
  };

''')
cut('  /* ---------- 3. đêm hội','  // lúc đang chọn thiệp',r'''  /* ---------- 3. đêm hội: pháo hoa từ Bắc vào Nam ----------
     Mỗi nơi một điểm nhấn: [x, y theo màn hình, cỡ, loại, màu, màu lõi, trễ ms] */
  const KICH = DOC ? {
    halong: [[.60, .25, 1.05, 'cuc', 'vang', '', 0], [.22, .17, .55, 'mau', 'do', '', 620]],
    hanoi: [[.62, .24, 1.0, 'mau', 'do', 'vang', 0], [.24, .30, .5, 'cuc', 'vang', '', 700]],
    hue: [[.50, .25, 1.15, 'lieu', 'vang', '', 0], [.18, .33, .45, 'vong', 'nga', '', 520], [.82, .33, .45, 'vong', 'nga', '', 660]],
    danang: [[.34, .27, 1.0, 'dua', 'vang', '', 60], [.72, .17, .55, 'cuc', 'do', '', 620]],
    hoian: [[.34, .24, .85, 'cuc', 'do', '', 0], [.70, .31, .8, 'mau', 'vang', 'do', 420]],
    saigon: [[.30, .30, .7, 'dua', 'vang', '', 0], [.72, .27, .75, 'mau', 'do', 'vang', 380], [.50, .17, .8, 'cuc', 'vang', '', 860], [.18, .22, .55, 'lap', 'do', '', 1300], [.84, .19, .55, 'lap', 'vang', '', 1550], [.50, .27, 1.45, 'lieu', 'vang', '', 2150], [.26, .25, .9, 'lieu', 'vang', '', 2450], [.76, .25, .9, 'lieu', 'vang', '', 2600]]
  } : { // màn ngang: pháo nở ở khoảng trời trống giữa các công trình
    halong: [[.645, .25, 1.05, 'cuc', 'vang', '', 0], [.17, .15, .5, 'mau', 'do', '', 620]],
    hanoi: [[.665, .27, 1.1, 'mau', 'do', 'vang', 0], [.16, .25, .6, 'cuc', 'vang', '', 700]],
    hue: [[.50, .14, .78, 'cuc', 'vang', '', 0], [.27, .20, .5, 'mau', 'do', '', 520], [.735, .20, .5, 'mau', 'do', '', 700]],
    danang: [[.34, .22, .95, 'dua', 'vang', '', 60], [.13, .30, .55, 'cuc', 'do', '', 620]],
    hoian: [[.36, .18, .78, 'cuc', 'do', '', 0], [.67, .19, .68, 'mau', 'vang', 'do', 420]],
    saigon: [[.29, .26, .7, 'dua', 'vang', '', 0], [.80, .27, .8, 'mau', 'do', 'vang', 380], [.41, .14, .6, 'cuc', 'vang', '', 860], [.93, .20, .5, 'lap', 'do', '', 1300], [.27, .20, .55, 'lap', 'do', '', 1550], [.78, .24, 1.35, 'lieu', 'vang', '', 2150], [.305, .22, 1.0, 'lieu', 'vang', '', 2450], [.05, .17, .7, 'lieu', 'vang', '', 2600]]
  };
  const coPhao = () => Math.min(innerWidth * .40, innerHeight * .25);
  const datTroi = i => { // cho pháo biết mặt nước và chân trời của cảnh đang hiện
    const n = NOI[THIEP[i].tranh], img = noiCanh[i].children[0], q = n[BO];
    troi.dat = diem(img, 0, q[0])[1]; troi.nuoc = q[1] ? diem(img, 0, q[1])[1] : 0;
  };
  const datNen = async () => { // cảnh cuối lùi về làm nền mờ sau các tấm thiệp
    const id = luot, i = THIEP.length - 1;
    canh.hidden = false; canh.classList.add('nen');
    noiCanh.forEach((e, j) => { e.hidden = j !== i; e.classList.toggle('ro', j === i); });
    if (await sanAnh[i] && id === luot && !noiCanh[i].hidden) datTroi(i);
  };
  const noHoa = async id => { // tờ số 1 hiện ra, bức tường mở thành trời đêm, chùm pháo đầu tiên nở ngay sau cuốn lịch
    const w = innerWidth, c = innerHeight, y = c * .44, r = Math.min(c * .56, w * .95);
    document.body.classList.add('sang');
    troi.dat = troi.nuoc = 0;
    troi.ban(w / 2, y, r, { len: .02, tre: 120 });
    troi.ban(w / 2, y, r * .66, { len: .02, tre: 320, kieu: 'mau', mau: 'do', mau2: 'vang' });
    await cho(1000, id);
    noi('Chào năm mới 2027', true);
    troi.ban(w * .2, c * .19, r * .36, { mau: 'do', kieu: 'mau', tre: 100 });
    troi.ban(w * .8, c * .17, r * .4, { mau: 'vang', tre: 700 });
    await cho(2400, id);
  };
  const quaPho = async id => {
    noi('');
    canh.hidden = false; canh.classList.remove('nen');
    noiCanh.forEach(e => { e.hidden = true; e.classList.remove('ro'); });
    // cuốn lịch thu nhỏ về góc như con dấu ngày tháng
    const k = kep(innerWidth / 5200 + .17, .2, .36), a = lich.offsetWidth * k, b = lich.offsetHeight * k;
    lich.style.transform = `translate(${16 + a / 2 - lich.offsetLeft - lich.offsetWidth / 2}px,${16 + b / 2 - lich.offsetTop - lich.offsetHeight / 2}px) scale(${k})`;
    lich.animate([{ transform: 'none' }, { transform: lich.style.transform }], { duration: 1200, easing: 'cubic-bezier(.5,0,.2,1)' });
    let truoc = null;
    for (let i = 0; i < THIEP.length; i++) {
      const cuoi = i === THIEP.length - 1, e = noiCanh[i], n = NOI[THIEP[i].tranh], w = innerWidth, c = innerHeight, R = coPhao();
      if (!await Promise.race([sanAnh[i], cho(cuoi ? 3000 : 1400, id).then(() => false)])) continue; // mạng chậm thì bỏ qua cảnh này
      kiem(id);
      e.hidden = false; canh.append(e); // cảnh mới nằm trên cảnh cũ
      datTroi(i);
      const lau = cuoi ? 6200 : 3400, h = i % 2 ? -1 : 1;
      e.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 800, easing: 'ease-in-out' });
      e.animate([{ transform: `scale(1.09) translateX(${h * 1.6}%)` }, { transform: 'none' }], { duration: lau, easing: 'cubic-bezier(.2,.6,.4,1)' });
      setTimeout(() => { if (id === luot) nhac.textContent !== THIEP[i].ten && (noi(THIEP[i].ten), nhac.className = 'ten-noi'); }, 260);
      setTimeout(() => { if (id === luot) e.classList.add('ro'); }, 760);
      for (const [x, y, r, kieu, mau, mau2, tre] of KICH[THIEP[i].tranh] || []) troi.ban(w * x, c * y, R * r, { kieu, mau, mau2, tre, len: .82 });
      if (n.mieng) setTimeout(() => { if (id === luot) phun(troi, e.children[1], n); }, 1250);
      const cu = truoc; truoc = e;
      await cho(850, id);
      if (cu) cu.hidden = true;
      await cho(cuoi ? 5000 : 1750, id);
    }
  };
  const phun = (T, img, n) => { // lửa phun từ miệng rồng, bám đúng vị trí trên ảnh
    const [u, v] = n.mieng[BO], [x, y, W] = diem(img, u, v, n.x);
    T.phunLua(x, y, W * (DOC ? .32 : .21), DOC ? -.98 : -.62, 1500);
  };
''')
rp("if (!san.hidden && dang < 0 && lich.hidden) banPhao(innerWidth * ngau(.08, .92), innerHeight * ngau(.1, .4), Math.min(innerWidth * .2, 120), { mo: .4, mau: Math.random() < .5 ? VANG : TUOI }); }, 5200)","if (!san.hidden && dang < 0 && lich.hidden) troi.ban(innerWidth * ngau(.08, .92), innerHeight * ngau(.1, .36), Math.min(innerWidth * .24, 150), { mo: .5, mau: Math.random() < .6 ? 'vang' : 'do', kieu: Math.random() < .6 ? 'cuc' : 'mau' }); }, 4600)")
cut('  function veTranh(g, on)',"  const NGHIENG",'''  const veTranh = (g, on) => g.classList.toggle('ro', on); // tắt đèn hoặc lên đèn
  const tenTranh = (t, id = '') => `<span class="ten"${id}>Một đêm <b>${tron(t.ten)}</b></span>`;
  const biaNgoai = t => `<span class="tranh"><img alt="" src="anh/nho-${t.tranh}.webp" onerror="this.remove()"><canvas></canvas>${tenTranh(t)}</span>`;
  const biaTrong = t => `<span class="tranh trong" style="--x:${NOI[t.tranh].x}%"><img alt="" src="anh/${BO}-${t.tranh}-toi.webp" onerror="this.remove()"><img class="sang-len" alt="" src="anh/${BO}-${t.tranh}-sang.webp" onerror="this.remove()"><canvas></canvas>${tenTranh(t, ' id="ten-doc"')}</span>`;
  const chupPhao = (g, i) => { // thiệp đã đọc thì giữ lại một chùm pháo trên trời
    const c = g.querySelector('canvas'), s = c.offsetWidth || 160, k = KICH[THIEP[i].tranh][0], T = taoTroi(c, () => [s, s]), v = NOI[THIEP[i].tranh].the;
    T.chup([[taoChum(s * v[0], s * v[1], s * .22 * v[4], { kieu: k[3], mau: k[4], mau2: k[5] }), .85], [taoChum(s * v[2], s * v[3], s * .12, { kieu: 'mau', mau: k[4] === 'do' ? 'vang' : 'do' }), .6]]);
  };
''')
rp("${tranh(t)}</button></li>`","${biaNgoai(t)}</button></li>`")
rp("veTranh(li, false); li.firstChild.onclick","li.firstChild.onclick")
rp("    dongPho();\n    san.hidden = false;","    datNen();\n    san.hidden = false;")
rp("    chum = [];\n    pho.hidden = true;","    troi.xoa();\n    canh.hidden = true;")
rp("    chum = [];\n    document.body.classList.add('sang');","    troi.xoa();\n    document.body.classList.add('sang');")
rp("  let dang = -1, ban = false;","  let dang = -1, ban = false, troiThiep = null, nhip = 0;\n  const dotPhao = () => { // pháo hoa thật trên bức tranh của thiệp đang mở\n    const g = bia.children[1], c = g.querySelector('canvas'), s = g.clientWidth, t = THIEP[dang], n = NOI[t.tranh], q = n[BO], ti = DOC ? 1500 / 960 : 1, y = v => (1 - (1 - v) * ti) * s, K = KICH[t.tranh];\n    troiThiep = taoTroi(c, () => [s, s]);\n    troiThiep.dat = y(q[0]); troiThiep.nuoc = q[1] ? y(q[1]) : 0;\n    if (it.matches) return troiThiep.chup([[taoChum(s * n.the[0], s * n.the[1], s * .23 * n.the[4], { kieu: K[0][3], mau: K[0][4], mau2: K[0][5] }), .8]]);\n    let i = 0;\n    const phat = () => { const k = K[i % K.length], h = n.the, j = i % 2 * 2; troiThiep.ban(s * (h[j] + ngau(-.04, .04)), s * (h[j + 1] + ngau(-.03, .03)), s * h[4] * (i ? ngau(.15, .22) : .25), { kieu: k[3], mau: k[4], mau2: k[5], len: i ? .8 : .45 }); i++; };\n    phat();\n    nhip = setInterval(phat, 1900);\n    if (n.mieng) setTimeout(() => { if (troiThiep) { const [u, v] = n.mieng[BO], W = DOC ? s : s * 1800 / 1012; troiThiep.phunLua(DOC ? u * s : u * W - (W - s) * n.x / 100, y(v), s * .32, DOC ? -1 : -.62, 1700); } }, 900);\n  };\n  const tatPhao = () => { clearInterval(nhip); troiThiep?.xoa(); troiThiep = null; };")
rp("""    const t = THIEP[i], daXem = daMo.has(i);
    bia.innerHTML = tranh(t) + tranh(t, 'trong lap', ' id="ten-doc"');
    veTranh(bia.children[0], daXem);
    veTranh(bia.children[1], false);
""","""    const t = THIEP[i];
    bia.innerHTML = biaNgoai(t) + biaTrong(t);
    if (daMo.has(i)) chupPhao(bia.children[0], i);
""")
rp("    veTranh(bia.children[1], true);\n    daMo.add(i);","    veTranh(bia.children[1], true);\n    dotPhao();\n    daMo.add(i);")
rp("    veTranh(bia.children[0], true);\n    veTranh(the, true);\n","    chupPhao(bia.children[0], dang);\n    chupPhao(the, dang);\n")
rp("    doc.classList.remove('mo');\n    await nghi(1050);","    doc.classList.remove('mo');\n    await nghi(1050);\n    tatPhao();")
rp("  phong.then(() => {","  Promise.all([phong, Promise.race([tuongAnh, new Promise(ok => setTimeout(ok, 2500))])]).then(() => {")
rp("/* Đợi phông chữ tối đa 1,8 giây rồi chạy","/* Đợi phông chữ tối đa 1,8 giây và ảnh bức tường tối đa 2,5 giây rồi chạy")
for w in ['pho.','VANG','TUOI','NHAT','banPhao','dongPho','DAI_PHO','TRANH[',"$('trong')",'data-a','THAN']:
    for m in re.finditer(re.escape(w),s): print('CÒN SÓT',w,s[max(0,m.start()-40):m.start()+60].replace('\n',' '))
open('/tmp/v3/index.html','w').write(s);print(len(s))
