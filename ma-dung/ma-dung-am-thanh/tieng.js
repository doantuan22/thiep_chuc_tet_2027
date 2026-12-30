/* =====================================================================
   ÂM THANH

   MUỐN ĐỔI NHẠC NỀN: chép đè tệp mp3 bạn thích lên am/nhac-tet.mp3 (giữ nguyên tên), xong.
   Dài ngắn, to nhỏ thế nào cũng được: trang tự cân độ to và tự phát lại từ đầu khi hết bài.

   NHAC_LUONG: to nhỏ nhạc nền (0 tới 1), 0 là không có nhạc.
   AM_LUONG: to nhỏ tiếng động (pháo hoa, giấy, rồng phun lửa, thiệp).
   TAT_SAN: muốn mở trang là im sẵn thì đổi thành true.
   Trình duyệt chỉ cho phát tiếng sau lần chạm đầu tiên, nên chạm vào đâu cũng bật. Bị chặn thì trang vẫn chạy, chỉ là im lặng.

   Tiếng pháo hoa ghép từ bản thu thật (CC0, từ Freesound) với âm trầm ngực, tiếng phóng, rít, lách tách, xì vàng và độ vang bầu trời.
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
  const thap = () => { let y = 0, k = 0, d = 0; return (x, f) => { if (!(d++ & 31)) k = 1 - Math.exp(-PI2 * Math.min(f, SR * .45) / SR); return y += k * (x - y); }; };
  const cao = () => { const t = thap(); return (x, f) => x - t(x, f); };
  const vang = (q = 1) => { let a = 0, b = 0, k = 0, d = 0; return (x, f) => { if (!(d++ & 31)) k = 2 * Math.sin(Math.PI * Math.min(f, SR / 6.2) / SR); a += k * b; b += k * (x - a - b / q); return b; }; };
  // tính từng khúc ngắn rồi nhường máy, để hình không bị khựng trong lúc tạo tiếng
  let moc = 0;
  const nhuong = async () => { if (NHUONG && performance.now() - moc > 5) { await new Promise(ok => setTimeout(ok, 4)); moc = performance.now(); } };
  const ve = async (giay, f) => { const n = Math.round(giay * SR), o = new Float32Array(n); for (let i = 0; i < n; i++) { o[i] = f(i / SR); if (!(i & 511)) await nhuong(); } return o; };
  const ve2 = async (giay, f) => { const n = Math.round(giay * SR), L = new Float32Array(n), R = new Float32Array(n); for (let i = 0; i < n; i++) { const v = f(i / SR); L[i] = v[0]; R[i] = v[1]; if (!(i & 511)) await nhuong(); } return [L, R]; };
  // đưa về đỉnh gọn, vuốt hai đầu cho khỏi lụp bụp
  const gon = (o, dinh = 1) => {
    const ds = Array.isArray(o) ? o : [o];
    let m = 1e-6; for (const a of ds) for (const v of a) m = Math.max(m, Math.abs(v));
    const n = ds[0].length, d = Math.min(n >> 2, SR * .03 | 0), k = dinh / m;
    for (const a of ds) for (let i = 0; i < n; i++) a[i] *= k * (i < 24 ? i / 24 : 1) * (i > n - d ? (n - i) / d : 1);
    return o;
  };
  const tieng1 = (o, t0, dai, f) => { const a = Math.round(t0 * SR), n = Math.min(Math.round(dai * SR), o.length - a); for (let i = 0; i < n; i++) o[a + i] += f(i / SR); return o; };
  const tieng2 = (ds, t0, dai, lech, f) => {
    const a = Math.max(0, Math.round(t0 * SR)), n = Math.min(Math.round(dai * SR), ds[0].length - a), p = kep((lech + 1) * .5), gl = Math.cos(p * Math.PI * .5), gr = Math.sin(p * Math.PI * .5);
    for (let i = 0; i < n; i++) { const v = f(i / SR); ds[0][a + i] += v * gl; ds[1][a + i] += v * gr; }
    return ds;
  };
  // một cái "tách" của bìa cứng: đầu rất ngắn, thân gỗ nhẹ
  const tach = (o, t0, a, cao1 = 1) => { const l = vang(1.6), h = 420 * cao1 * (.9 + .2 * rd()); return tieng1(o, t0, .07, t => a * (l(on() * Math.exp(-t / .004), 2600 * cao1) * 1.5 + .5 * Math.sin(PI2 * h * t) * Math.exp(-t / .010))); };
  // âm vang bầu trời ngoài trời (FDN 8 nhánh + phản xạ sớm trái phải)
  const vangTroi = (vaoL, vaoR, duoi = 1.65, sang = 1800) => {
    const n = vaoL.length, oL = new Float32Array(n), oR = new Float32Array(n);
    const ms = [31.3, 43.7, 59.1, 79.3, 103.7, 131.9, 167.3, 211.1];
    const D = ms.map(x => Math.max(16, Math.round(x * SR / 1000)));
    const buf = D.map(d => new Float32Array(d)), idx = new Int32Array(8), lp = new Float32Array(8);
    const g = D.map(d => Math.pow(.001, d / (duoi * SR))), lpK = D.map((_, k) => 1 - Math.exp(-PI2 * (sang * (.95 - .07 * k)) / SR));
    const tap = [[.046, .24, -.72], [.074, .21, .66], [.114, .17, -.48], [.160, .14, .56], [.216, .10, -.6], [.280, .07, .42]];
    const tN = tap.map(t => Math.round(t[0] * SR)), y = new Float32Array(8);
    for (let i = 0; i < n; i++) {
      const inL = vaoL[i], inR = vaoR[i], x = (inL + inR) * .5;
      let sum = 0;
      for (let k = 0; k < 8; k++) { const v = buf[k][idx[k]]; lp[k] += lpK[k] * (v - lp[k]); y[k] = lp[k] * g[k]; sum += y[k]; }
      const fb = sum * .25;
      for (let k = 0; k < 8; k++) { buf[k][idx[k]] = x * .20 * (k & 1 ? -1 : 1) + (y[k] - fb); if (++idx[k] >= D[k]) idx[k] = 0; }
      let rL = (y[0] + y[2] + y[4] + y[6]) * .22, rR = (y[1] + y[3] + y[5] + y[7]) * .22;
      for (let k = 0; k < tap.length; k++) { const ti = i - tN[k]; if (ti >= 0) { const s = (vaoL[ti] + vaoR[ti]) * .5 * tap[k][1], p = (tap[k][2] + 1) * .5; rL += s * Math.cos(p * Math.PI * .5); rR += s * Math.sin(p * Math.PI * .5); } }
      oL[i] = inL * .85 + rL * .50; oR[i] = inR * .85 + rR * .50;
    }
    return [oL, oR];
  };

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

  /* ---------- công thức pháo hoa ---------- */
  // tiếng phóng "bụp" từ ống pháo mặt đất
  const phong = (f0, f1, gai) => async () => {
    const b1 = vang(1.2), b2 = thap(), l1 = thap(); let ph = 0, ph2 = 0;
    return gon(await ve(.28, t => {
      const f = f1 + (f0 - f1) * Math.exp(-t / .028);
      ph += PI2 * f / SR; ph2 += PI2 * (f * 1.85) / SR;
      const than = (Math.sin(ph) * .85 + Math.sin(ph2) * .22) * Math.exp(-t / .042);
      const khi = b1(on(), 340 * gai) * Math.exp(-t / .048) * 1.3 + b2(on(), 150) * Math.exp(-t / .065) * 1.1;
      return muot(t / .005) * (1 - kep(t / .28)) * Math.tanh(1.2 * (than + khi + l1(on(), 650) * Math.exp(-t / .11) * .35));
    }), .90);
  };
  CT.phong1 = phong(132, 46, 1); CT.phong2 = phong(116, 41, .9); CT.phong3 = phong(148, 52, 1.12);
  // tia pháo vút lên (gió đẩy và tàn lửa nhẹ)
  const len = (f0, f1) => async () => {
    const b = vang(1.1), g = thap(), l = thap();
    return gon(await ve(.85, t => { const u = t / .85, x = on(), xit = rd() < 65 / SR ? on() * 1.8 : 0; return muot(u * 4) * (1 - u) ** 1.15 * l(b(x + xit, f0 + f1 * u) * .7 + g(x, 380) * .45, 2200); }), .85);
  };
  CT.len1 = len(440, 820); CT.len2 = len(520, 960);
  // tiếng rít huýt sáo bay lên trời (đôi khi có)
  const rit = (f0, f1, run) => async () => {
    const b = vang(3.5), g = thap(); let ph = 0;
    return gon(await ve(.76, t => {
      const u = t / .76, f = (f0 + (f1 - f0) * (u ** .78)) * (1 + .022 * Math.sin(PI2 * run * t) + .012 * g(on(), 45));
      ph += PI2 * f / SR;
      return muot(u * 6) * (1 - u) ** .85 * Math.tanh(1.15 * ((Math.sin(ph) + .24 * Math.sin(ph * 2.02)) * .65 + b(on(), f) * .6));
    }), .82);
  };
  CT.rit1 = rit(1050, 2550, 34); CT.rit2 = rit(1280, 3050, 41);
  // pháo ong bay xoáy vo ve (hai kênh)
  const ong = hat0 => async () => {
    hat = hat0; const n = Math.round(1.35 * SR), L = new Float32Array(n), R = new Float32Array(n);
    for (let j = 0; j < 4; j++) {
      const t0 = .04 + j * .07 + rd() * .05, dai = .75 + rd() * .42, fBase = 680 + rd() * 520, spin = 22 + rd() * 14, pan0 = on() * .7, panV = on() * .8, b = vang(2.4);
      let ph = 0; const a = Math.round(t0 * SR), m = Math.min(Math.round(dai * SR), n - a);
      for (let i = 0; i < m; i++) {
        const t = i / SR, u = t / dai, whir = .55 + .45 * Math.sin(PI2 * spin * t);
        ph += PI2 * (fBase * (1.15 - .35 * u + .18 * Math.sin(PI2 * spin * t + j))) / SR;
        const sig = muot(u * 8) * (1 - u) ** .9 * whir * Math.tanh(1.4 * (Math.sin(ph) * .55 + .3 * Math.sin(ph * 2) + b(on(), fBase * 1.4) * .65));
        const p = kep((pan0 + panV * u + 1) * .5); L[a + i] += sig * Math.cos(p * Math.PI * .5) * .45; R[a + i] += sig * Math.sin(p * Math.PI * .5) * .45;
        if (!(i & 511)) await nhuong();
      }
      if (a + m < n - 400) {
        const p = kep((pan0 + panV + 1) * .5), bp = vang(1.8);
        for (let i = 0; i < Math.min(Math.round(.04 * SR), n - a - m); i++) { const v = bp(on() * Math.exp(-(i / SR) / .005), 2400) * .55; L[a + m + i] += v * Math.cos(p * Math.PI * .5); R[a + m + i] += v * Math.sin(p * Math.PI * .5); }
      }
    }
    return gon([L, R], .88);
  };
  CT.ong1 = ong(202703); CT.ong2 = ong(202707);
  // pháo lách tách (crackle hai kênh - được trộn thêm lách tách thật sau khi giải mã PHAO)
  const lap = (hat0, soHat = 64) => async () => {
    hat = hat0; const o = [new Float32Array(Math.round(1.65 * SR)), new Float32Array(Math.round(1.65 * SR))];
    for (let j = 0; j < soHat; j++) {
      const u = j / soHat, t0 = .02 + (u ** 1.15) * 1.32 + rd() * .04, f = 1900 + rd() * 3900, fLow = 170 + rd() * 190, A = (.35 + .65 * rd()) * (1 - .45 * u), b = vang(2.1), l = thap();
      tieng2(o, t0, .035, on() * .85, t => A * (b(on() * Math.exp(-t / .0028), f) * 1.8 + l(on(), fLow) * Math.exp(-t / .007) * .5));
      if (!(j & 7)) await nhuong();
    }
    return gon(vangTroi(o[0], o[1], .65, 2200), .90);
  };
  CT.lap1 = lap(202711, 66); CT.lap2 = lap(202719, 60); CT.lap3 = lap(202729, 70);
  // pháo chéo (crossette: các tia tách nổ nối tiếp trái/phải)
  const cheo = hat0 => async () => {
    hat = hat0; const o = [new Float32Array(Math.round(1.2 * SR)), new Float32Array(Math.round(1.2 * SR))], nPop = 4 + (rd() * 2 | 0);
    for (let j = 0; j < nPop; j++) {
      const t0 = .04 + j * (.11 + rd() * .05), f = 1500 + rd() * 2100, A = .65 + .35 * rd(), b = vang(1.7), l = thap();
      tieng2(o, t0, .085, (j % 2 ? 1 : -1) * (.3 + .6 * rd()), t => A * (b(on() * Math.exp(-t / .005), f) * 1.8 + Math.sin(PI2 * (140 * Math.exp(-t / .02)) * t) * Math.exp(-t / .018) * .55 + l(on(), 350) * Math.exp(-t / .025) * .6));
      await nhuong();
    }
    return gon(vangTroi(o[0], o[1], .95, 2000), .90);
  };
  CT.cheo1 = cheo(202737); CT.cheo2 = cheo(202743);
  // pháo chớp (strobe/glitter lấp lánh dải cao)
  const chop = hat0 => async () => {
    hat = hat0; const o = [new Float32Array(Math.round(1.55 * SR)), new Float32Array(Math.round(1.55 * SR))];
    for (let j = 0; j < 44; j++) {
      const u = j / 44, t0 = .03 + u * 1.28 + rd() * .03, f = 3000 + rd() * 4400, A = (.35 + .65 * rd()) * Math.sin(Math.PI * kep(u * .85 + .1)), b = vang(2.6);
      tieng2(o, t0, .022, on() * .9, t => A * b(on() * Math.exp(-t / .0022), f) * 2.1);
      if (!(j & 7)) await nhuong();
    }
    return gon(vangTroi(o[0], o[1], .75, 2600), .88);
  };
  CT.chop1 = chop(202753); CT.chop2 = chop(202761);
  // xì rào rào dài cho liễu rủ & thác vàng
  const xi = (dai, hat0) => async () => {
    hat = hat0; const bL = vang(1.1), bR = vang(1.1), hL = cao(), hR = cao(), mL = thap(), mR = thap(), wL = thap(), wR = thap();
    return gon(await ve2(dai, t => {
      const u = t / dai, env = muot(t / .10) * (1 - u) ** 1.45, x1 = on(), x2 = on();
      const s1 = .65 + Math.max(0, mL(on(), 16) * 4.5), s2 = .65 + Math.max(0, mR(on(), 16) * 4.5);
      const sp1 = rd() < 180 * (1 - .6 * u) / SR ? on() * 2.8 : 0, sp2 = rd() < 180 * (1 - .6 * u) / SR ? on() * 2.8 : 0;
      return [env * (hL(bL(x1 + sp1, 3100 - 1100 * u), 900) * s1 * .85 + wL(x1, 750) * .35), env * (hR(bR(x2 + sp2, 3000 - 1000 * u), 900) * s2 * .85 + wR(x2, 750) * .35)];
    }), .86);
  };
  CT.xi1 = xi(2.75, 202771); CT.xi2 = xi(2.90, 202783);
  // tiếng nổ dự phòng trước khi bản thu CC0 giải mã xong
  const noMau = (fSub, fCrack, hat0) => async () => {
    hat = hat0; const lSub = thap(), bCr = vang(1.2), bMid = vang(.9); let ph = 0;
    const mono = await ve(2.5, t => {
      ph += PI2 * (38 + fSub * Math.exp(-t / .055)) / SR;
      return Math.tanh(1.35 * (Math.sin(ph) * Math.exp(-t / .19) * .80 + lSub(on(), 130) * Math.exp(-t / .14) * .72 + bCr(on() * Math.exp(-t / .012), fCrack) * 2.3 + on() * Math.exp(-t / .006) * .9 + bMid(on() * Math.exp(-t / .068), 460) * 1.9));
    });
    return gon(vangTroi(mono, mono.slice(), 1.75, 1950), .92);
  };
  CT.no1 = noMau(76, 2600, 202791); CT.no2 = noMau(64, 3100, 202799); CT.no3 = noMau(85, 2200, 202803);

  return CT;
  };

  /* ---------- phát ---------- */
  const mau = {}; let ctx = null, ra = null, tat = TAT_SAN, bao = () => {}, dangPhat = [], gocMo = 0, treo = 0;
  const kep = (x, a, b) => Math.min(b, Math.max(a, x));
  const tuLam = async () => { const CT = XUONG(SR, true); for (const k in CT) try { if (!mau[k]?.that) mau[k] ??= [].concat(await CT[k]()); } catch {} };
  const lam = () => {
    let tho = null, hen = 0; const bo = () => { clearTimeout(hen); if (tho) { tho.terminate(); tho = null; tuLam(); } };
    try {
      tho = new Worker(URL.createObjectURL(new Blob([`(async()=>{const CT=(${XUONG})(${SR},false);for(const k in CT)postMessage([k,[].concat(await CT[k]())]);postMessage(0)})()`], { type: 'text/javascript' })));
      tho.onmessage = e => { clearTimeout(hen); if (e.data) { if (!mau[e.data[0]]?.that) mau[e.data[0]] = e.data[1]; } else { tho.terminate(); tho = null; } };
      tho.onerror = e => { e.preventDefault?.(); bo(); }; hen = setTimeout(bo, 3000);
    } catch { tho = null; tuLam(); }
  };
  const chay = () => !!ctx && ctx.state === 'running';
  const phat = (ten, { nhom = 'giay', to = 1, tre = 0, nhanh = 1, lech = 0, loc = 0 } = {}) => {
    try {
      if (Array.isArray(ten)) { const co = ten.filter(k => mau[k]); ten = co[Math.random() * co.length | 0]; }
      if (!ctx || tat || !mau[ten] || document.hidden || (!chay() && performance.now() - gocMo > 600)) return;
      if (!chay()) treo ||= performance.now();
      const now = ctx.currentTime;
      dangPhat = dangPhat.filter(q => q.het > now);
      const m = mau[ten];
      if (!m.dem) { m.dem = ctx.createBuffer(m.length, m[0].length, SR); m.forEach((d, i) => m.dem.getChannelData(i).set(d)); }
      const rate = kep(Number.isFinite(nhanh) ? nhanh : 1, .4, 2.5), gain = kep(Number.isFinite(to) ? to : 1, 0, 1.5);
      const s = ctx.createBufferSource(), g = ctx.createGain(), p = ctx.createStereoPanner?.(), t = now + Math.max(0, Number.isFinite(tre) ? tre : 0), het = t + m.dem.duration / rate;
      // chỉ đếm những tiếng thật sự đang kêu cùng lúc: tiếng hẹn sau vài giây chưa chiếm chỗ
      const cung = dangPhat.filter(q => q.nhom === nhom && q.tu <= t && q.het > t);
      if (cung.length >= (nhom === 'troi' ? 26 : 34)) { // không để quá nhiều tiếng chồng nhau
        if (nhom !== 'troi') return;
        const cu = cung.reduce((x, y) => y.tu < x.tu ? y : x); cu.g.gain.setTargetAtTime(0, t, .03); cu.s.stop(t + .12); cu.het = t;
      }
      s.buffer = m.dem; s.playbackRate.value = rate; g.gain.value = gain;
      if (loc > 0 && loc < 15000 && ctx.createBiquadFilter) {
        const f = ctx.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = kep(loc, 400, 18000); f.Q.value = .65;
        s.connect(f); f.connect(g);
      } else s.connect(g);
      if (p) { p.pan.value = kep(Number.isFinite(lech) ? lech : 0, -1, 1); g.connect(p); p.connect(ra); } else g.connect(ra);
      s.start(t); dangPhat.push({ s, g, nhom, tu: t, het });
    } catch {}
  };
  const im = nhom => { // cảnh bị bỏ qua thì tiếng của cảnh đó cũng tắt êm
    try { for (const q of dangPhat) if (q.nhom === nhom) { const t = ctx.currentTime; q.g.gain.setTargetAtTime(0, t, .04); q.s.stop(t + .25); q.het = 0; } } catch {}
  };
  /* ---------- giải mã và dựng tiếng pháo thật từ PHAO ---------- */
  const giaiMa = (c, b) => new Promise((ok, no) => { const p = c.decodeAudioData(b, ok, no); p && p.catch && p.catch(no); });
  const giaiPhao = async () => {
    const P = window.PHAO || {};
    if (!P.goc2 && !P.goc3 && !P.goc4) { // dự phòng nếu vẫn giữ khóa cũ
      for (const k in P) try { mau[k] = { dem: await giaiMa(ctx, Uint8Array.from(atob(P[k]), c => c.charCodeAt(0)).buffer), that: 1 }; } catch {}
      return;
    }
    try {
      const dec = async k => P[k] ? giaiMa(ctx, Uint8Array.from(atob(P[k]), c => c.charCodeAt(0)).buffer) : null;
      const [g2, g3, g4] = await Promise.all([dec('goc2'), dec('goc3'), dec('goc4')]);
      const sr = ctx.sampleRate || 44100, PI2 = Math.PI * 2, nhip = () => new Promise(ok => setTimeout(ok, 0));
      let hat = 202705;
      const rd = () => { hat ^= hat << 13; hat ^= hat >>> 17; hat ^= hat << 5; return (hat >>> 0) / 4294967296; }, on = () => rd() * 2 - 1;
      const hp35 = x => { let y = 0, xp = 0; const r = Math.exp(-PI2 * 35 / sr), o = new Float32Array(x.length); for (let i = 0; i < x.length; i++) { y = r * (y + x[i] - xp); xp = x[i]; o[i] = y; } return o; };
      const cat = (buf, t0, t1, rate = 1, fiMs = 1.5, foMs = 130) => {
        if (!buf) return new Float32Array(Math.round(.5 * sr));
        const raw = buf.getChannelData(0), s0 = Math.max(0, Math.round(t0 * buf.sampleRate)), s1 = Math.min(raw.length, Math.round(t1 * buf.sampleRate));
        const step = buf.sampleRate / sr * rate, outLen = Math.max(1, Math.floor((s1 - s0 - 1) / step)), o = new Float32Array(outLen);
        for (let i = 0; i < outLen; i++) { const p = s0 + i * step, i0 = p | 0, f = p - i0; o[i] = raw[i0] * (1 - f) + raw[Math.min(s1 - 1, i0 + 1)] * f; }
        const clean = hp35(o), fi = Math.min(outLen >> 2, Math.round(fiMs * sr / 1000)), fo = Math.min(outLen >> 1, Math.round(foMs * sr / 1000));
        for (let i = 0; i < fi; i++) clean[i] *= .5 - .5 * Math.cos(Math.PI * i / fi);
        for (let i = 0; i < fo; i++) clean[outLen - 1 - i] *= .5 - .5 * Math.cos(Math.PI * i / fo);
        let pk = 1e-6; for (let i = 0; i < outLen; i++) pk = Math.max(pk, Math.abs(clean[i]));
        const sc = 1 / pk; for (let i = 0; i < outLen; i++) clean[i] *= sc;
        return clean;
      };
      const vang = (mono, dur, rt60, sangHz, subAmt, subHz, crAmt, spread) => {
        const n = Math.round(dur * sr), dry = new Float32Array(n);
        let ph = 0, lpS = 0, lpK = 1 - Math.exp(-PI2 * 125 / sr), b1a = 0, b1b = 0, k1 = 2 * Math.sin(Math.PI * Math.min(2900, sr / 6.2) / sr), b2a = 0, b2b = 0, k2 = 2 * Math.sin(Math.PI * Math.min(5600, sr / 6.2) / sr);
        for (let i = 0; i < n; i++) {
          const t = i / sr, d = i < mono.length ? mono[i] : 0;
          ph += PI2 * (subHz * (.45 + .55 * Math.exp(-t / .045))) / sr;
          lpS += lpK * (on() - lpS);
          const sub = (Math.sin(ph) * Math.exp(-t / .17) * .82 + lpS * Math.exp(-t / .13) * 1.05) * subAmt;
          let cr = 0;
          if (t < .032) {
            const x = on() * Math.exp(-t / .0065);
            b1a += k1 * b1b; b1b += k1 * (x - b1a - b1b / 1.1);
            b2a += k2 * b2b; b2b += k2 * (x * Math.exp(-t / .003) - b2a - b2b / 1.2);
            cr = (b1b * 1.45 + b2b * 1.15 + x * .45) * crAmt;
          }
          dry[i] = Math.tanh(1.15 * (d * .95 + sub + cr));
        }
        const ms = [33.1, 47.3, 61.7, 83.9, 107.3, 137.1, 173.9, 219.7], D = ms.map(m => Math.round(m * sr / 1000));
        const buf = D.map(d => new Float32Array(d)), idx = new Int32Array(8), lp = new Float32Array(8), g = D.map(d => Math.pow(.001, d / (rt60 * sr))), lpK2 = D.map((_, k) => 1 - Math.exp(-PI2 * (sangHz * (.95 - .07 * k)) / sr));
        const taps = [[.046, .24, -.75], [.074, .21, .68], [.115, .17, -.50], [.162, .14, .58], [.218, .10, -.62], [.285, .07, .42]], tN = taps.map(t => Math.round(t[0] * sr));
        const oL = new Float32Array(n), oR = new Float32Array(n), y = new Float32Array(8);
        for (let i = 0; i < n; i++) {
          const v0 = dry[i]; let sum = 0;
          for (let k = 0; k < 8; k++) { const v = buf[k][idx[k]]; lp[k] += lpK2[k] * (v - lp[k]); y[k] = lp[k] * g[k]; sum += y[k]; }
          const fb = sum * .25;
          for (let k = 0; k < 8; k++) { buf[k][idx[k]] = v0 * .20 * (k & 1 ? -1 : 1) + (y[k] - fb); if (++idx[k] >= D[k]) idx[k] = 0; }
          let rL = (y[0] + y[2] + y[4] + y[6]) * .22, rR = (y[1] + y[3] + y[5] + y[7]) * .22;
          for (let k = 0; k < taps.length; k++) { const ti = i - tN[k]; if (ti >= 0) { const s = dry[ti] * taps[k][1], p = (taps[k][2] * spread + 1) * .5; rL += s * Math.cos(p * Math.PI * .5); rR += s * Math.sin(p * Math.PI * .5); } }
          oL[i] = v0 * .82 + rL * .50; oR[i] = v0 * .82 + rR * .50;
        }
        const fo = Math.round(.35 * sr), fi = Math.min(32, n >> 3); let pk = 1e-6;
        for (let i = 0; i < n; i++) pk = Math.max(pk, Math.abs(oL[i]), Math.abs(oR[i]));
        const sc = .92 / pk;
        for (let i = 0; i < n; i++) { const e = (i < fi ? i / fi : 1) * (i > n - fo ? .5 - .5 * Math.cos(Math.PI * (n - 1 - i) / fo) : 1); oL[i] *= sc * e; oR[i] *= sc * e; }
        const dem = ctx.createBuffer(2, n, sr); dem.getChannelData(0).set(oL); dem.getChannelData(1).set(oR);
        return { dem, that: 1 };
      };
      const congThuc = [
        ['no1', g3, .455, 2.35, 1, 2.65, 1.75, 2300, .48, 78, .44, 1],
        ['no2', g2, .005, 1.60, 1, 2.55, 1.65, 2600, .45, 86, .38, -.9],
        ['no3', g4, 1.535, 2.95, 1, 2.50, 1.70, 2200, .46, 74, .42, .85],
        ['no4', g2, 1.950, 3.00, .96, 2.35, 1.55, 2500, .42, 92, .34, -1],
        ['no5', g3, .005, .43, 1, 2.45, 1.60, 2050, .48, 80, .38, .95],
        ['no6', g3, .455, 2.40, .85, 2.85, 1.95, 1850, .62, 64, .36, 1]
      ];
      for (const [ten, g, a, b, tl, dur, rt, sang, subA, subHz, crA, sp] of congThuc) {
        if (!g) continue;
        mau[ten] = vang(cat(g, a, b, tl), dur, rt, sang, subA, subHz, crA, sp);
        await nhip();
      }
      // ghép lách tách thật từ firework-2.mp3 (3.16..4.86s) vào các biến thể lap1..3
      if (g2) {
        const crA = cat(g2, 3.16, 4.86, 1, 8, 120), crB = cat(g2, 3.42, 4.86, 1.07, 8, 120), crC = cat(g2, 3.22, 4.75, .93, 8, 120);
        const tronLap = (a, b, doA, doB) => {
          const n = Math.round(1.68 * sr), L = new Float32Array(n), R = new Float32Array(n);
          for (let i = 0; i < n; i++) {
            const x1 = i < a.length ? a[i] : 0, x2 = i < b.length ? b[i] : 0;
            const t = i / sr, u = t / 1.68, pan = .5 + .35 * Math.sin(t * 7.5 + doA);
            L[i] = x1 * (.75 * pan + .25) + x2 * (.45 * (1 - pan));
            R[i] = x2 * (.75 * (1 - pan) + .25) + x1 * (.45 * pan);
            if (u > .75) { const e = (1 - u) / .25; L[i] *= e; R[i] *= e; }
          }
          let pk = 1e-6; for (let i = 0; i < n; i++) pk = Math.max(pk, Math.abs(L[i]), Math.abs(R[i]));
          const sc = .90 / pk; for (let i = 0; i < n; i++) { L[i] *= sc; R[i] *= sc; }
          const dem = ctx.createBuffer(2, n, sr); dem.getChannelData(0).set(L); dem.getChannelData(1).set(R);
          return { dem, that: 1 };
        };
        mau.lap1 = tronLap(crA, crB, 0, 1); await nhip();
        mau.lap2 = tronLap(crB, crC, 1.4, .5); await nhip();
        mau.lap3 = tronLap(crC, crA, 2.7, 1.2);
      }
    } catch {}
  };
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
