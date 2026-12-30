  /* ---------- pháo hoa ----------
     Vị trí từng hạt tính thẳng từ thời gian (lực cản không khí + trọng lực), không cộng dồn,
     nên máy chậm vẫn đúng nhịp. Mỗi chùm vẽ gộp theo từng nấc sáng của vệt đuôi để nhẹ cho điện thoại. */
  const MAU = { vang: [255, 178, 70], do: [255, 58, 38], nga: [255, 226, 176], cam: [255, 116, 40] };
  const TRANGV = [255, 244, 216];
  const tronMau = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  const rgb = (m, a = 1) => `rgba(${m[0]},${m[1]},${m[2]},${a})`;
  const tam = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
  const kho = {};
  const nho = (ten, f) => kho[ten] || (kho[ten] = f());
  const domSang = m => nho('s' + m, () => { // đốm sáng tròn, lõi trắng
    const [c, g] = tam(64, 64), d = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    d.addColorStop(0, rgb(TRANGV)); d.addColorStop(.12, rgb(tronMau(MAU[m], TRANGV, .55), .9)); d.addColorStop(.34, rgb(MAU[m], .30)); d.addColorStop(.65, rgb(MAU[m], .07)); d.addColorStop(1, rgb(MAU[m], 0));
    g.fillStyle = d; g.fillRect(0, 0, 64, 64); return c;
  });
  const quang = m => nho('q' + m, () => { // quầng rộng, mềm
    const [c, g] = tam(128, 128), d = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    [[0, .85], [.18, .42], [.42, .15], [.7, .04], [1, 0]].forEach(([p, a]) => d.addColorStop(p, rgb(MAU[m], a)));
    g.fillStyle = d; g.fillRect(0, 0, 128, 128); return c;
  });
  const khoi = m => nho('k' + m, () => { // cụm khói mềm
    const [c, g] = tam(160, 160);
    for (let i = 0; i < 26; i++) {
      const a = i * 2.4, k = 52 * Math.sqrt((i + .5) / 26), x = 80 + Math.cos(a) * k, y = 80 + Math.sin(a) * k, r = 16 + 14 * Math.abs(Math.sin(i * 7.3)), d = g.createRadialGradient(x, y, 0, x, y, r);
      d.addColorStop(0, rgb(MAU[m], .10)); d.addColorStop(1, rgb(MAU[m], 0)); g.fillStyle = d; g.fillRect(x - r, y - r, 2 * r, 2 * r);
    }
    return c;
  });
  const gon = m => nho('g' + m, () => { // vệt sáng vỡ ra trên mặt nước
    const [c, g] = tam(96, 256);
    for (let i = 0; i < 74; i++) {
      const u = i / 74, y = 256 * u ** .9, w = (14 + 30 * u) * (.35 + .65 * Math.abs(Math.sin(i * 12.9))), x = 48 + Math.sin(i * 4.7) * (4 + 14 * u), a = .5 * (1 - u) ** 1.3 * (.4 + .6 * Math.abs(Math.sin(i * 3.3)));
      const d = g.createLinearGradient(x - w, 0, x + w, 0); d.addColorStop(0, rgb(MAU[m], 0)); d.addColorStop(.5, rgb(tronMau(MAU[m], TRANGV, .25), a)); d.addColorStop(1, rgb(MAU[m], 0));
      g.fillStyle = d; g.fillRect(x - w, y, 2 * w, 1.2 + 2.6 * u);
    }
    return c;
  });

  /* Các loại pháo: k lực cản, g sức rơi, doi thời gian sống, duoi độ dài vệt đuôi (giây) */
  const LOAI = {
    cuc:  { n: 132, k: 1.9, g: .15, doi: 2.8, duoi: .80, day: 1.15, dau: 7 },          // cúc: tia dài mảnh
    mau:  { n: 140, k: 2.5, g: .13, doi: 2.2, duoi: .30, day: 1.7, dau: 14 },          // mẫu đơn: hạt tròn sáng
    lieu: { n: 92, k: 1.45, g: .30, doi: 4.2, duoi: 1.6, day: 1.2, dau: 6, bui: 1 }, // liễu rủ, bụi vàng
    dua:  { n: 13, k: 1.7, g: .24, doi: 2.7, duoi: .85, day: 3.6, dau: 20, bui: 1 },   // tán dừa: ít tia, to
    vong: { n: 46, k: 2.4, g: .13, doi: 1.9, duoi: .24, day: 1.9, dau: 13 },           // vòng tròn nghiêng
    lap:  { n: 110, k: 2.1, g: .15, doi: 2.5, duoi: .5, day: 1.15, dau: 6, lap: 1 }     // cuối đời nổ lách tách
  };
  const rac = n => { const x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
  const taoChum = (x, y, r, { kieu = 'cuc', mau = 'vang', mau2 = '', mo = 1, len = .9, nen = 0, chat = 1 } = {}) => {
    const L = LOAI[kieu], n = Math.round(L.n * (kieu === 'dua' ? 1 : kep(r / 150, .5, 1.15) * chat)), seed = Math.random() * 999, ng = ngau(-.5, .5), hat = [];
    for (let i = 0; i < n; i++) {
      let a, b;
      if (kieu === 'vong') { const t = i / n * 6.2832; a = Math.cos(t); b = Math.sin(t) * .36; [a, b] = [a * Math.cos(ng) - b * Math.sin(ng), a * Math.sin(ng) + b * Math.cos(ng)]; }
      else if (kieu === 'dua') { const t = i / n * 6.2832 + rac(i + seed) * .25; a = Math.cos(t) * (.72 + .28 * rac(i * 3 + seed)); b = Math.sin(t) * .86 - .16; }
      else { const z = 1 - 2 * (i + .5) / n, t = i * 2.39996 + seed, q = Math.sqrt(1 - z * z), d = kieu === 'mau' ? .97 + .06 * rac(i + seed) : .80 + .26 * rac(i + seed); a = Math.cos(t) * q * d; b = (z * d) - (kieu === 'lieu' ? .16 : 0); }
      hat.push([a, b, rac(i * 1.7 + seed)]);
    }
    return { x, y, r, L, kieu, mau, mau2, mo, len, nen, hat, seed, dx: ngau(-.16, .16) * r };
  };
  // quãng đường sau s giây: có lực cản nên bung nhanh rồi khựng, càng về sau càng rơi
  const di = (L, s) => (1 - Math.exp(-L.k * s));
  const roi = (L, s) => L.g / L.k * 2.1 * (s - (1 - Math.exp(-L.k * s)) / L.k);
  const NAC = [[.10, .5], [.22, .75], [.42, 1], [.72, 1.3], [1, 1.7]]; // độ mờ, độ dày từ cuối đuôi tới đầu tia

  function veNo(g, c, t, nhe) { // một chùm ở giây thứ t sau khi nổ
    const { L, r, x, y } = c, u = t / L.doi;
    if (u >= 1) return 0;
    const toa = Math.min(1, 1.9 * Math.exp(-2.6 * t) + .98 * (1 - u) ** 1.15) * c.mo, co = kep(r / 165, .55, 1.5);
    // khói ở lại, hắt màu của chùm pháo
    const tk = kep(t * 3) * (1 - u) ** 1.5;
    g.globalAlpha = c.mo * .5 * tk; let R = r * (.75 + .5 * u);
    g.drawImage(khoi(c.mau), x - R + t * 9, y - R + r * .1, 2 * R, 2 * R);
    g.globalAlpha = c.mo * (.75 * Math.exp(-3.4 * t) + .13 * (1 - u)); R = r * (1.15 + .5 * di(L, t));
    g.drawImage(quang(c.mau), x - R, y - R, 2 * R, 2 * R);
    if (t < .16) { g.globalAlpha = c.mo * (1 - t / .16); R = r * .42; g.drawImage(domSang('nga'), x - R, y - R, 2 * R, 2 * R); }
    // vệt đuôi: 5 nấc sáng
    const P = (a, b, s) => { s = Math.max(0, s); const d = di(L, s); return [x + a * r * d, y + (b * d + roi(L, s)) * r]; };
    const duoi = Math.min(L.duoi, t * .96), lop = NAC.map(() => new Path2D()), lop2 = c.mau2 ? NAC.map(() => new Path2D()) : lop, dau = [];
    c.hat.forEach(([a, b, k], i) => {
      const chet = .62 + .38 * k; // mỗi hạt tắt vào một lúc riêng
      if (u > chet) return;
      const hai = c.mau2 && i % 5 < 2, o = hai ? lop2 : lop, w = hai ? .56 : 1;
      let q = P(a * w, b * w, t - duoi);
      for (let j = 0; j < 5; j++) { const p = P(a * w, b * w, t - duoi * (1 - (j + 1) / 5)); o[j].moveTo(q[0], q[1]); o[j].lineTo(p[0], p[1]); q = p; }
      if (u > .5 && rac(i + Math.floor(t * 22)) < (u - .5) * 1.5) return; // lấp lánh trước khi tắt
      dau.push([q[0], q[1], hai, u > chet - .16 ? .5 : 1]);
    });
    const nong = Math.exp(-5 * t), nguoi = kep((u - .45) * 1.5);
    const mauNac = (m, j) => rgb(tronMau(tronMau(tronMau(MAU.do, MAU[m], .35 + .16 * j), TRANGV, nong * .8 + (j === 4 ? .35 * (1 - u) : 0)), [150, 44, 16], nguoi * .55));
    for (const [o, m] of c.mau2 ? [[lop, c.mau], [lop2, c.mau2]] : [[lop, c.mau]]) o.forEach((p, j) => {
      g.globalAlpha = kep(NAC[j][0] * toa * 1.15); g.strokeStyle = mauNac(m, j); g.lineWidth = L.day * NAC[j][1] * co; g.stroke(p);
    });
    // đầu tia phát sáng
    const cd = L.dau * co * (1.15 - .5 * u);
    if (!nhe || L.dau > 9) for (const [px, py, hai, m] of dau) { g.globalAlpha = kep(toa * m * .95); g.drawImage(domSang(hai ? c.mau2 : c.mau), px - cd, py - cd, 2 * cd, 2 * cd); }
    if (L.bui && !nhe) { // bụi vàng rơi lả tả dọc theo tia
      const p = new Path2D();
      c.hat.forEach(([a, b, k], i) => { for (let j = 0; j < (c.kieu === 'dua' ? 9 : 2); j++) { const te = t * (.25 + .75 * rac(i * 9 + j + c.seed)), tuoi = t - te; if (tuoi > .9 || rac(i * 5 + j + Math.floor(t * 18)) < .45) continue; const q = P(a, b, te), bx = q[0] + (rac(i + j * 3) - .5) * 16 * tuoi * co, by = q[1] + 26 * tuoi * tuoi * co; p.moveTo(bx, by); p.lineTo(bx + .1, by + 1.4); } });
      g.globalAlpha = kep(toa * .9); g.strokeStyle = rgb(MAU.nga); g.lineWidth = 1.5 * co; g.stroke(p);
    }
    if (L.lap && u > .42) { // nổ lách tách
      c.hat.forEach(([a, b, k], i) => { const tn = L.doi * (.44 + .4 * k), q = t - tn; if (q < 0 || q > .13) return; const p = P(a, b, tn), s = 11 * co * (1 - q / .13); g.globalAlpha = c.mo; g.drawImage(domSang('nga'), p[0] - s, p[1] - s, 2 * s, 2 * s); });
    }
    return toa * (.35 + .65 * Math.exp(-1.6 * t));
  }
  function veLen(g, c, t) { // tia lửa bay lên, tàn lửa rơi lại phía sau
    const Y = u => c.nen + (c.y - c.nen) * (1 - (1 - u) ** 2.1), X = u => c.x + c.dx * (1 - u) + Math.sin(u * 9 + c.seed) * 1.6 * (1 - u), u = t / c.len, co = kep(c.r / 165, .6, 1.3);
    let q = Math.max(0, u - .26);
    for (let j = 0; j < 5; j++) { const p = Math.max(0, u - .26 * (1 - (j + 1) / 5)); g.beginPath(); g.moveTo(X(q), Y(q)); g.lineTo(X(p), Y(p)); g.globalAlpha = kep(NAC[j][0] * c.mo * (1.15 - .75 * u) * kep(u * 6)); g.strokeStyle = rgb(tronMau(MAU.cam, MAU.nga, j / 4)); g.lineWidth = NAC[j][1] * 1.5 * co; g.stroke(); q = p; }
    const s = 9 * co * (1.1 - .6 * u); g.globalAlpha = c.mo * (1 - .6 * u); g.drawImage(domSang('nga'), X(u) - s, Y(u) - s, 2 * s, 2 * s);
    const p = new Path2D();
    for (let j = 0; j < 16; j++) { const te = u - rac(j + Math.floor(t * 9) * .0 + c.seed) * .5; if (te < 0) continue; const tuoi = (u - te) * c.len; if (tuoi > .5) continue; const bx = X(te) + (rac(j * 3 + c.seed) - .5) * 30 * tuoi, by = Y(te) + 60 * tuoi * tuoi; p.moveTo(bx, by); p.lineTo(bx, by + 1.6); }
    g.globalAlpha = c.mo * .55 * (1 - .5 * u); g.strokeStyle = rgb(MAU.vang); g.lineWidth = 1.3 * co; g.stroke(p);
  }

  /* Một "bầu trời" gắn với một canvas: bắn, vẽ, tự nghỉ khi hết pháo. */
  const taoTroi = (cv, coPhu) => {
    const g = cv.getContext && cv.getContext('2d');
    let chum = [], lua = null, chay = false, w = 1, c = 1, tl = 1, truoc = 0, cham = 0, nhe = false;
    const T = { nuoc: 0, dat: 0 }; // nuoc: đường mép nước (px), 0 là không có nước; dat: chân trời nơi pháo bắt đầu bay
    T.co = () => { [w, c] = coPhu(); tl = Math.min(devicePixelRatio || 1, nhe ? 1 : 1.6, Math.sqrt(2.2e6 / (w * c))); cv.width = Math.max(1, Math.round(w * tl)); cv.height = Math.max(1, Math.round(c * tl)); };
    const goi = () => { if (!chay) { chay = true; truoc = 0; requestAnimationFrame(khung); } };
    T.ban = (x, y, r, o = {}) => { if (!g || it.matches || document.hidden) return; const q = taoChum(x, y, r, { nen: T.dat || c, ...o, chat: nhe ? .6 : 1 }); q.t0 = performance.now() + (o.tre || 0); chum.push(q); goi(); };
    T.phunLua = (x, y, dai, goc, ms) => { if (!g || it.matches) return; lua = { x, y, dai, goc, ms, t0: performance.now() }; goi(); };
    T.xoa = () => { chum = []; lua = null; if (g) { g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, cv.width, cv.height); } };
    T.chup = ds => { if (!g) return; T.co(); g.setTransform(tl, 0, 0, tl, 0, 0); g.globalCompositeOperation = 'lighter'; g.lineCap = 'round'; for (const [q, t] of ds) veNo(g, q, t, false); };
    const veLua = now => { // lửa từ miệng rồng
      const s = (now - lua.t0) / 1000, tong = lua.ms / 1000; if (s > tong + .9) { lua = null; return; }
      const cx = Math.cos(lua.goc), cy = Math.sin(lua.goc), D = lua.dai, k = 1;
      const N = nhe ? 110 : 210;
      for (let i = 0; i < N; i++) {
        const sinh = i / N * tong, q = (s - sinh) / (.55 + .35 * rac(i)); if (q < 0 || q > 1) continue;
        const d = D * (1 - (1 - q) ** 1.6) * (.78 + .36 * rac(i * 3)), xoay = Math.sin(s * 9 + i * .7) * D * .05 * q, lech = (rac(i * 7) + rac(i * 11) - 1) * D * .34 * q ** .8 + xoay, bay = -D * .20 * q * q;
        const m = q < .16 ? 'nga' : q < .46 ? 'vang' : q < .76 ? 'cam' : 'do', R = D * (.045 + .25 * q ** .9) * (.7 + .5 * rac(i * 5));
        g.globalAlpha = (q < .16 ? .85 : .62) * kep(q * 12) * (1 - q) ** .7;
        g.drawImage(quang(m), lua.x + cx * d - cy * lech - R, lua.y + cy * d + cx * lech + bay - R, 2 * R, 2 * R);
        if (i % 6 === 0 && q > .3) { const r = D * .022, d2 = d * (1.05 + .2 * rac(i)); g.globalAlpha = .8 * (1 - q); g.drawImage(domSang('vang'), lua.x + cx * d2 - cy * lech * 1.5 - r, lua.y + cy * d2 + cx * lech * 1.5 + bay * 1.7 - r, 2 * r, 2 * r); } // tàn lửa
      }
      const a = kep(s * 5) * kep((tong + .5 - s) * 2), R = D * 1.7 * (1 + .05 * Math.sin(s * 31)); g.globalAlpha = .34 * a; g.drawImage(quang('cam'), lua.x + cx * D * .5 - R, lua.y + cy * D * .5 - R, 2 * R, 2 * R);
      if (T.nuoc) { g.globalAlpha = .5 * a; g.drawImage(gon('cam'), lua.x + cx * D * .5 - D * .5, T.nuoc, D, (c - T.nuoc)); }
    };
    function khung(now) {
      if (truoc) { cham = cham * .92 + (now - truoc) * .08; if (cham > 30 && !nhe && chum.length) { nhe = true; T.co(); } } // máy yếu thì tự vẽ nhẹ đi
      truoc = now;
      g.setTransform(tl, 0, 0, tl, 0, 0);
      g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.clearRect(0, 0, w, c);
      g.globalCompositeOperation = 'lighter'; g.lineCap = 'round';
      chum = chum.filter(q => now - q.t0 < (q.len + q.L.doi) * 1000);
      for (const q of chum) {
        const t = (now - q.t0) / 1000; if (t < 0) continue;
        if (t < q.len) { veLen(g, q, t); continue; }
        const s = veNo(g, q, t - q.len, nhe);
        if (T.dat && s > .03) { // ánh pháo hắt xuống cảnh, và bóng trong nước
          const R = q.r * 2.3; g.globalAlpha = .20 * s; g.drawImage(quang(q.mau), q.x - R, T.dat - R * .62, 2 * R, 1.35 * R);
          if (T.nuoc) { const W = q.r * 1.5; g.globalAlpha = kep(.85 * s) * (.9 + .1 * Math.sin(now / 90)); g.drawImage(gon(q.mau2 || q.mau), q.x - W / 2, T.nuoc, W, Math.min(c - T.nuoc, q.r * 2.2)); }
        }
      }
      if (lua) veLua(now);
      g.globalAlpha = 1;
      if (chum.length || lua) requestAnimationFrame(khung); else { chay = false; g.clearRect(0, 0, w, c); }
    }
    T.co();
    return T;
  };
