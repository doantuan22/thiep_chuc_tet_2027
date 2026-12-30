/* =====================================================================
   ÂM THANH

   MUỐN ĐỔI NHẠC NỀN: chép đè tệp mp3 bạn thích lên am/nhac-tet.mp3 (giữ nguyên tên), xong.
   Dài ngắn, to nhỏ thế nào cũng được: trang tự cân độ to và tự phát lại từ đầu khi hết bài.

   NHAC_LUONG: to nhỏ nhạc nền (0 tới 1), 0 là không có nhạc.
   AM_LUONG: to nhỏ tiếng động (pháo hoa, giấy, rồng phun lửa, thiệp).
   TAT_SAN: muốn mở trang là im sẵn thì đổi thành true.
   Trình duyệt chỉ cho phát tiếng sau lần chạm đầu tiên, nên chạm vào đâu cũng bật. Bị chặn thì trang vẫn chạy, chỉ là im lặng.

   Tiếng pháo hoa lấy từ bản thu thật (CC0, từ Freesound), làm cho xa và êm lại, nằm sẵn trong mã ở khối PHAO phía trên.
   Tiếng giấy, thiệp và lửa do máy tự tạo.
   ===================================================================== */
const AM_LUONG = .8, NHAC_LUONG = .7, TAT_SAN = false, TEP_NHAC = 'am/nhac-tet.mp3';
window.TIENG = (() => {
  const SR = 32000, LAC = window.AudioContext || window.webkitAudioContext;
  /* ---------- xưởng tạo tiếng: chạy ở luồng phụ để hình không khựng, không được thì chạy ngay tại trang ---------- */
  const XUONG = (SR, NHUONG) => {
  const PI2 = Math.PI * 2, kep = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), muot = x => (x = kep(x), x * x * (3 - 2 * x));
  let hat = 20270101;
  const rd = () => { hat ^= hat << 13; hat ^= hat >>> 17; hat ^= hat << 5; return (hat >>> 0) / 4294967296; }, on = () => rd() * 2 - 1;
  /* Bộ lọc một cực (thông thấp) và bộ cộng hưởng hai cực, nhỏ mà đủ dùng */
  const thap = () => { let y = 0, k = 0, d = 0; return (x, f) => { if (!(d++ & 31)) k = 1 - Math.exp(-PI2 * f / SR); return y += k * (x - y); }; };
  const cao = () => { const t = thap(); return (x, f) => x - t(x, f); };
  const vang = (q = 1) => { let a = 0, b = 0, k = 0, d = 0; return (x, f) => { if (!(d++ & 31)) k = 2 * Math.sin(Math.PI * Math.min(f, SR / 6.2) / SR); a += k * b; b += k * (x - a - b / q); return b; }; };
  // tính từng khúc ngắn rồi nhường máy, để hình không bị khựng trong lúc tạo tiếng
  let moc = 0;
  const nhuong = async () => { if (NHUONG && performance.now() - moc > 5) { await new Promise(ok => setTimeout(ok, 4)); moc = performance.now(); } };
  const ve = async (giay, f) => { const n = Math.round(giay * SR), o = new Float32Array(n); for (let i = 0; i < n; i++) { o[i] = f(i / SR); if (!(i & 511)) await nhuong(); } return o; };
  // đưa về đỉnh 1, vuốt hai đầu cho khỏi lụp bụp
  const gon = (o, dinh = 1) => { let m = 1e-6; for (const v of o) m = Math.max(m, Math.abs(v)); const n = o.length, d = Math.min(n >> 2, SR * .03 | 0); for (let i = 0; i < n; i++) o[i] *= dinh / m * (i < 24 ? i / 24 : 1) * (i > n - d ? (n - i) / d : 1); return o; };
  const tieng1 = (o, t0, dai, f) => { const a = Math.round(t0 * SR), n = Math.min(Math.round(dai * SR), o.length - a); for (let i = 0; i < n; i++) o[a + i] += f(i / SR); return o; };
  // một cái "tách" của bìa cứng: đầu rất ngắn, thân gỗ nhẹ
  const tach = (o, t0, a, cao1 = 1) => { const l = vang(1.6), h = 420 * cao1 * (.9 + .2 * rd()); return tieng1(o, t0, .07, t => a * (l(on() * Math.exp(-t / .004), 2600 * cao1) * 1.5 + .5 * Math.sin(PI2 * h * t) * Math.exp(-t / .010))); };

  /* ---------- công thức từng tiếng ---------- */
  const CT = {};
  const to = giay => async () => { // tờ lịch lật bay: gió giấy và vài tiếng sột
    const b = vang(.9), c = cao(), m = thap(), g = thap();
    return gon(await ve(giay, t => { const u = t / giay, s = Math.max(0, m(on(), 90) * 9), bao = muot(u * 9) * (1 - u) ** 2.2; return bao * (c(b(on(), 3600 - 1500 * u), 900) * (.45 + s) + g(on(), 700) * .55); }));
  };
  CT.to1 = to(.20); CT.to2 = to(.24); CT.to3 = to(.17);
  CT.xe = async () => { // xé tờ cuối: từng thớ giấy đứt, dày dần rồi bung ra
    const a = vang(2.2), b = vang(2.6), c = vang(1.2), h = cao(); let x = 0;
    return gon(await ve(.6, t => { const u = kep(t / .40), bao = t < .40 ? .22 + .78 * u ** 1.6 : Math.exp(-(t - .40) / .045), day = (240 + 1500 * u * u) / SR; x = rd() < day ? on() * (.35 + .65 * rd() ** 2) * 9 : x * .3; const n = x + on() * .30; return bao * Math.tanh(1.1 * (a(n, 1700 + 900 * u) + .8 * b(n, 3700 + 900 * u) + .4 * c(h(n, 3000), 5000))); }));
  };
  CT.roi = async () => { const b = vang(.8), g = thap(), m = thap(); return gon(await ve(2.1, t => { const lac = Math.abs(Math.sin(t * 3.3 + .4)) ** 1.5, s = Math.max(0, m(on(), 40) * 11); return (1 - t / 2.1) ** 1.2 * muot(t * 6) * lac * (b(on(), 2100) * (.3 + s) + g(on(), 420)); })); }; // tờ giấy chao liệng
  CT.len1 = async () => { const b = vang(1.1), g = thap(), l = thap(); return gon(await ve(.8, t => { const u = t / .8; return muot(u * 3.2) * (1 - u) ** 1.3 * l(b(on(), 420 + 620 * u) * .6 + g(on(), 420) * .5, 1500); })); }; // tia pháo vút lên, chỉ là một làn gió
  CT.lua = async () => { const a = thap(), b = thap(), c = thap(), m = thap(), n = vang(.8); return gon(await ve(2.3, t => { const bao = muot(t / .22) * (t < 1.45 ? 1 : Math.exp(-(t - 1.45) / .22)), run = .62 + 5 * m(on(), 13), x = on(); return bao * Math.tanh(run * (b(a(x, 620), 900) * 2.6 + c(x, 130) * 3.4 + n(x, 1300) * .22) + (rd() < 26 / SR ? on() * .8 : 0)); })); }; // rồng phun lửa
  CT.vut = async () => { const b = vang(1.1), g = thap(); return gon(await ve(.36, t => { const u = t / .36; return Math.sin(Math.PI * u ** .75) ** 2 * (b(on(), 650 + 900 * Math.sin(Math.PI * u)) + g(on(), 350) * .5); })); }; // tấm thiệp lướt qua
  CT.tach = async () => { const b = vang(1), o = await ve(.16, t => .16 * muot(t * 50) * Math.exp(-t / .035) * b(on(), 3300)); return gon(tach(o, .012, 1)); }; // thiệp khớp vào giữa
  CT.xoe = async () => { // xòe quạt: các tấm trượt lên nhau, nhanh ở giữa
    const D = 1.25, b = vang(.9), m = thap(), o = await ve(D, t => { const v = Math.sin(Math.PI * kep(t / 1.13)) ** 1.6; return .17 * v * b(on(), 2300 + 1500 * v) * (.6 + Math.max(0, m(on(), 70) * 7)); });
    for (let j = 0; j < 17; j++) { let u = (j + .5) / 17, x = .5; for (let k = 0; k < 9; k++) x -= (muot(x) - u) / Math.max(.4, 6 * x * (1 - x)); tach(o, kep(x) * 1.13, .30 + .35 * Math.sin(Math.PI * u) + .12 * rd(), 1 + .35 * u); }
    return gon(o);
  };
  const bia = dong => async () => { // bìa cứng mở ra, hoặc khép lại rồi áp xuống
    const b = vang(1.3), c = vang(.9), m = thap(), o = await ve(1.4, t => { const v = Math.sin(Math.PI * kep(t / 1.25) ** .62) ** 2; return v * (.55 * b(on(), 900 + 700 * v) * (.7 + Math.max(0, m(on(), 45) * 8)) + .30 * c(on(), 2900) * (.3 + v)); });
    const g = thap(), A = dong ? 1 : .42, T0 = dong ? 1.06 : .98; tieng1(o, T0, .16, t => A * (1.7 * g(on(), 520) * Math.exp(-t / .030) + .6 * Math.sin(PI2 * (150 * t - .5 * Math.exp(-t / .02))) * Math.exp(-t / .028))); if (!dong) { tach(o, .05, .30, .8); tach(o, .62, .22, .7); }
    return gon(o);
  };
  CT.mo = bia(false); CT.dong = bia(true);

  return CT;
  };

  /* ---------- phát ---------- */
  const mau = {}; let ctx = null, ra = null, tat = TAT_SAN, bao = () => {}, dangPhat = [], gocMo = 0, treo = 0;
  const kep = (x, a, b) => Math.min(b, Math.max(a, x));
  const tuLam = async () => { const CT = XUONG(SR, true); for (const k in CT) try { mau[k] ??= [].concat(await CT[k]()); } catch {} };
  const lam = () => {
    let tho = null, hen = 0; const bo = () => { clearTimeout(hen); if (tho) { tho.terminate(); tho = null; tuLam(); } };
    try {
      tho = new Worker(URL.createObjectURL(new Blob([`(async()=>{const CT=(${XUONG})(${SR},false);for(const k in CT)postMessage([k,[].concat(await CT[k]())]);postMessage(0)})()`], { type: 'text/javascript' })));
      tho.onmessage = e => { clearTimeout(hen); if (e.data) mau[e.data[0]] = e.data[1]; else { tho.terminate(); tho = null; } };
      tho.onerror = e => { e.preventDefault?.(); bo(); }; hen = setTimeout(bo, 3000);
    } catch { tho = null; tuLam(); }
  };
  const chay = () => !!ctx && ctx.state === 'running';
  const phat = (ten, { nhom = 'giay', to = 1, tre = 0, nhanh = 1, lech = 0 } = {}) => {
    try {
      if (Array.isArray(ten)) { const co = ten.filter(k => mau[k]); ten = co[Math.random() * co.length | 0]; }
      if (!ctx || tat || !mau[ten] || document.hidden || (!chay() && performance.now() - gocMo > 600)) return;
      if (!chay()) treo ||= performance.now();
      dangPhat = dangPhat.filter(q => q.het > ctx.currentTime);
      if (dangPhat.filter(q => q.nhom === nhom).length >= 34) return; // không để quá nhiều tiếng chồng nhau
      const m = mau[ten]; if (!m.dem) { m.dem = ctx.createBuffer(m.length, m[0].length, SR); m.forEach((d, i) => m.dem.getChannelData(i).set(d)); }
      const s = ctx.createBufferSource(), g = ctx.createGain(), p = ctx.createStereoPanner?.(), t = ctx.currentTime + Math.max(0, tre);
      s.buffer = m.dem; s.playbackRate.value = nhanh; g.gain.value = to; s.connect(g);
      if (p) { p.pan.value = kep(lech, -1, 1); g.connect(p); p.connect(ra); } else g.connect(ra);
      s.start(t); dangPhat.push({ s, g, nhom, het: t + m.dem.duration / nhanh });
    } catch {}
  };
  const im = nhom => { // cảnh bị bỏ qua thì tiếng của cảnh đó cũng tắt êm
    try { for (const q of dangPhat) if (q.nhom === nhom) { const t = ctx.currentTime; q.g.gain.setTargetAtTime(0, t, .04); q.s.stop(t + .25); q.het = 0; } } catch {}
  };
  /* ---------- nhạc nền ---------- */
  const giaiMa = (c, b) => new Promise((ok, no) => { const p = c.decodeAudioData(b, ok, no); p && p.catch && p.catch(no); });
  const giaiPhao = () => { for (const k in window.PHAO || {}) (async () => { try { mau[k] = { dem: await giaiMa(ctx, Uint8Array.from(atob(PHAO[k]), c => c.charCodeAt(0)).buffer) }; } catch {} })(); };
  let hoi = null, cong = null, muc = null, ne0 = null, the = null, theChay = false, noiMach = false, canh = 1, can = 1;
  const layNhac = () => hoi ||= (async () => { // tải trước; mở thẳng tệp trên máy thì trình duyệt không cho tải kiểu này, khi đó thẻ audio tự đọc tệp
    let src = TEP_NHAC;
    try {
      const r = await fetch(TEP_NHAC); if (!r.ok) throw 0; const b = await r.arrayBuffer(); src = URL.createObjectURL(new Blob([b], { type: 'audio/mpeg' })); noiMach = true;
      try { // đo độ to của bài để bài nào cũng vừa tai
        const O = window.OfflineAudioContext || window.webkitOfflineAudioContext, d = (await giaiMa(new O(1, 1, 8000), b)).getChannelData(0); let e = 0, n = 0; for (let i = 0; i < d.length; i += 3) if (Math.abs(d[i]) > .004) { e += d[i] * d[i]; n++; }
        if (n) can = kep(.125 / Math.sqrt(e / n), .3, 2.2);
      } catch {}
    } catch {}
    try { the = new Audio(); the.loop = true; the.preload = 'auto'; the.src = src; } catch { the = null; }
    if (chay()) batNhac();
  })();
  const batNhac = () => {
    if (!NHAC_LUONG || !ctx || !the || theChay) return;
    try {
      if (noiMach && !the.noi) { the.noi = ctx.createMediaElementSource(the); the.noi.connect(muc); muc.gain.value = 0; }
      if (noiMach) muc.gain.setTargetAtTime(NHAC_LUONG * canh * can, ctx.currentTime + .05, .4); else { the.volume = kep(NHAC_LUONG * canh, 0, 1); the.muted = tat; }
      theChay = true; const p = the.play(); p && p.catch(() => { theChay = false; }); // chưa được phép thì lần chạm sau thử lại
    } catch { theChay = false; }
  };
  const nhac = (to, cham = .6) => { canh = to; try { if (muc && theChay && noiMach) muc.gain.setTargetAtTime(NHAC_LUONG * to * can, ctx.currentTime, cham); if (the && !noiMach) the.volume = kep(NHAC_LUONG * to, 0, 1); } catch {} }; // to nhỏ theo từng màn
  const ne = (tre, sau) => { try { if (!chay()) return; const t = ctx.currentTime + Math.max(0, tre); ne0.gain.setTargetAtTime(sau, t, .12); ne0.gain.setTargetAtTime(1, t + .5, .5); } catch {} }; // pháo nổ thì nhạc lùi xuống một chút rồi trở lại
  const thoiNe = () => { try { const t = ctx.currentTime; ne0.gain.cancelScheduledValues(t); ne0.gain.setTargetAtTime(1, t, .3); } catch {} };
  const dat = () => { try { const t = ctx.currentTime; ra.gain.setTargetAtTime(tat ? 0 : AM_LUONG, t, .05); cong.gain.setTargetAtTime(tat ? 0 : 1, t, .08); } catch {} if (the && !noiMach) the.muted = tat; bao(); };
  const mo = () => { // gọi ngay trong lúc người xem chạm
    if (!LAC) return;
    try {
      if (!ctx) {
        ctx = new LAC(); ra = ctx.createGain(); ra.gain.value = tat ? 0 : AM_LUONG;
        const h = ctx.createGain(); h.gain.value = .8; ra.connect(h); // không nén tiếng nổ: bộ nén phản ứng trễ vài phần nghìn giây, chính nó tạo ra tiếng "tạch" ở đầu
        muc = ctx.createGain(); muc.gain.value = 0; ne0 = ctx.createGain(); cong = ctx.createGain(); cong.gain.value = tat ? 0 : 1; muc.connect(ne0); ne0.connect(cong);
        const c = ctx.createDynamicsCompressor(); c.threshold.value = -9; c.knee.value = 9; c.ratio.value = 5; c.attack.value = .02; c.release.value = .35; const cu = ctx.createGain(); cu.gain.value = .72; // nhạc và tiếng động gặp nhau, chặn đỉnh lần cuối
        h.connect(c); cong.connect(c); giaiPhao(); c.connect(cu); cu.connect(ctx.destination);
        ctx.onstatechange = () => { if (chay()) { batNhac(); if (treo && performance.now() - treo > 700) { im('giay'); im('troi'); im('thiep'); } treo = 0; } bao(); }; // tiếng đã cũ thì bỏ, không dồn lại phát một lượt
      }
      layNhac(); batNhac();
      if (ctx.state !== 'running' && !document.hidden) { gocMo = performance.now(); const r = ctx.resume(); r && r.catch && r.catch(() => {}); }
    } catch { ctx = null; }
    bao();
  };
  document.addEventListener('visibilitychange', () => { try { if (!ctx) return; const r = document.hidden ? ctx.suspend() : ctx.resume(); r && r.catch && r.catch(() => {}); if (the && theChay) document.hidden ? the.pause() : the.play().catch(() => {}); } catch {} });
  if (LAC) { lam(); if (NHAC_LUONG) setTimeout(layNhac, 1200); }
  return { co: !!LAC, mo, phat, im, chay, nhac, ne, thoiNe, thieuNhac: () => !!NHAC_LUONG && !!the && !theChay, tat: () => tat, doi: () => { tat = !tat; if (!tat) mo(); dat(); }, khi: f => { bao = f; f(); }, tre: () => Math.min(.12, ctx?.outputLatency || 0), XUONG, SR, mau };
})();
