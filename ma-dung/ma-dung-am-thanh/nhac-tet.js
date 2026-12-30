/* Nhạc nền Tết cho trang thiệp: giai điệu tự viết, mọi nhạc cụ đều do mã này tính ra, không dùng bản ghi nào.
   Chạy: node nhac-tet.js ra.wav   rồi   ffmpeg -i ra.wav -c:a libmp3lame -b:a 96k nhac-tet.mp3
   Thang âm: Sol La Si Rê Mi. Đàn tranh dẫn, đàn đệm trầm, sáo trúc đáp lời, trống con, mõ, sênh tiền, cồng nhỏ.
   Mỗi ô nhạc: [nốt, độ dài tính bằng nửa phách, cách đàn]. Cách đàn: n nhấn từ dưới lên, r rung, v vỗ, o đánh song thanh, a chạy ngón Á trước nốt. */
const fs = require('fs'), SR = 44100, BPM = 104, NUA = 30 / BPM, O = 8 * NUA, SO_O = 24, DAU = .75, DUOI = 3.2, VONG = SO_O * O, TONG = Math.ceil((DAU + VONG + DUOI) * SR);
const G4 = 67, A4 = 69, B4 = 71, D5 = 74, E5 = 76, G5 = 79, A5 = 81, B5 = 83, E4 = 64, D4 = 62, _ = 0;
const LOI = [
  // câu 1: hỏi
  [[D5,3,'aor'],[E5,1],[G5,2,'n'],[E5,1],[D5,1]], [[B4,2,'v'],[D5,1],[B4,1],[A4,4,'nr']], [[G4,1],[A4,1],[B4,2,'v'],[D5,1],[E5,1],[D5,2,'r']], [[B4,1],[D5,1],[A4,1],[B4,1],[A4,4,'or']],
  // câu 2: đáp
  [[D5,3,'or'],[E5,1],[G5,2,'n'],[E5,1],[D5,1]], [[B4,2,'v'],[D5,1],[E5,1],[D5,4,'nr']], [[E5,1],[G5,1],[E5,1],[D5,1],[B4,2,'v'],[A4,1],[B4,1]], [[A4,1],[E4,1],[A4,1],[B4,1],[G4,4,'or']],
  // câu 3: bay lên, sáo đáp
  [[E5,1,'a'],[E5,1],[G5,2,'n'],[A5,1],[G5,1],[E5,2,'v']], [[D5,1],[E5,1],[G5,1],[E5,1],[D5,4,'or']], [[B4,1],[D5,1],[E5,2,'n'],[D5,1],[B4,1],[A4,2,'v']], [[G4,1],[B4,1],[A4,1],[G4,1],[E4,4,'nr']],
  // câu 4: cao nhất rồi về
  [[E5,1],[E5,1],[G5,2,'n'],[A5,1],[B5,1],[A5,2,'v']], [[G5,1],[A5,1],[G5,1],[E5,1],[D5,4,'or']], [[E5,1],[D5,1],[B4,1],[D5,1],[A4,2,'n'],[B4,1],[D5,1]], [[A4,1],[B4,1],[D5,1],[E5,1],[D5,4,'nr']],
  // câu 5: nhắc câu đầu, tay phải rộn hơn
  [[D5,1.5,'ao'],[D5,.5],[D5,.5],[E5,.5],[D5,.5],[E5,.5],[G5,2,'n'],[E5,1],[D5,1]], [[B4,1,'v'],[B4,.5],[D5,.5],[E5,.5],[D5,.5],[B4,1],[A4,4,'nr']], [[G4,.5],[A4,.5],[B4,.5],[D5,.5],[B4,2,'v'],[D5,1],[E5,1],[D5,2,'r']], [[B4,.5],[D5,.5],[B4,1],[A4,1],[B4,1],[A4,4,'or']],
  // câu 6: kết, thưa dần để nối về đầu
  [[D5,2,'or'],[E5,.5],[G5,.5],[E5,1],[G5,2,'n'],[A5,1],[G5,1]], [[E5,1,'v'],[G5,1],[E5,1],[D5,1],[B4,4,'nr']], [[A4,1],[B4,1],[D5,2,'n'],[B4,1],[A4,1],[E4,2,'v']], [[A4,1],[B4,1],[G4,6,'or']]
];
const GOC = [55,52,55,50, 55,55,52,55, 52,55,52,52, 52,55,57,50, 55,52,55,50, 55,52,50,55]; // nốt trầm từng ô
const NAM = { 55: [55,62,67,62], 52: [52,59,64,59], 50: [50,57,62,57], 57: [57,64,69,64] };
const SAO = { 9: [[4,G5+12-12,2],[6,E5,1],[7,G5,1]], 11: [[4,B4+12,2],[6,A5,1],[7,G5,1]], 13: [[4,D5+12,2],[6,B5,1],[7,A5,1]], 15: [[4,A5,1],[5,B5,1],[6,D5+12,2]] }; // [vào từ nửa phách thứ mấy, nốt, dài]
const SAO_THEO = [16, 17, 18, 19, 20, 21]; // các ô sáo thổi theo đàn, cao hơn một quãng tám
/* ---------- đồ nghề ---------- */
let hat = 271101; const rd = () => { hat ^= hat << 13; hat ^= hat >>> 17; hat ^= hat << 5; return (hat >>> 0) / 4294967296; }, on = () => 2 * rd() - 1;
const hz = m => 440 * 2 ** ((m - 69) / 12), kep = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), muot = x => (x = kep(x), x * x * (3 - 2 * x)), PI2 = 2 * Math.PI;
const thap = f => { let y = 0; const k = 1 - Math.exp(-PI2 * f / SR); return x => y += k * (x - y); };
const cong = (f, q) => { const w = PI2 * f / SR, al = Math.sin(w) / 2 / q, a0 = 1 + al, b = al / a0, a1 = -2 * Math.cos(w) / a0, a2 = (1 - al) / a0; let x1 = 0, x2 = 0, y1 = 0, y2 = 0; return x => { const y = b * x - b * x2 - a1 * y1 - a2 * y2; x2 = x1; x1 = x; y2 = y1; y1 = y; return y; }; };
const kenh = () => new Float32Array(TONG), day = { tranh: kenh(), dem: kenh(), sao: kenh(), trong: kenh(), mo: kenh(), senh: kenh(), cong: kenh() };
/* Dây gảy: sóng chạy vòng trong một đoạn trễ, độ cao uốn được liên tục như khi tay trái nhấn dây. Hai lớp dây lệch nhau rất nhẹ cho tiếng ngân. */
function gay(ra, t0, m, v, { ngan = 3, sang = .5, uon = () => 0, tat = 99, vi = .13 } = {}) {
  const f0 = hz(m), n0 = Math.round(t0 * SR), dai = Math.min(Math.round(Math.min(ngan * 1.25, tat + .35) * SR), TONG - n0);
  for (const [lech, song, g] of [[1, 1, .72], [1.00045, .38, .42]]) {
    const N = 4096, d = new Float32Array(N), P = SR / (f0 * lech), kt = Math.round(P), l1 = thap(1500 + 9500 * sang * v), l2 = thap(3000 + 12000 * sang * v), s = kep(.40 - .46 * sang + (f0 - 300) * .00005, .05, .5), gv = 10 ** (-3 / (f0 * ngan * song));
    const kich = new Float32Array(kt + 4); for (let i = 0; i < kt; i++) { const u = i / kt; kich[i] = l2(l1((u < vi ? u / vi : (1 - u) / (1 - vi)) * 1.5 - .75 + on() * .55)); } // hình dây lúc vừa bật khỏi móng
    let tb = 0; for (const x of kich) tb += x / kt; let w = 0, x1 = 0; const br = Math.round(vi * P), kc = SR * .0018;
    for (let i = 0; i < dai; i++) {
      const t = i / SR, D = P * 2 ** (-uon(t) / 1200) - s, vao = i < kt ? kich[i] - tb : 0, rp = w - D, ri = Math.floor(rp), fr = rp - ri, q = k => d[(ri + k + N * 4) & (N - 1)], y0 = q(-1), y1 = q(0), y2 = q(1), y3 = q(2);
      const c1 = .5 * (y2 - y0), c2 = y0 - 2.5 * y1 + 2 * y2 - .5 * y3, c3 = .5 * (y3 - y0) + 1.5 * (y1 - y2), y = i > D ? ((c3 * fr + c2) * fr + c1) * fr + y1 : 0;
      const z = gv * ((1 - s) * y + s * x1); x1 = y; d[w & (N - 1)] = vao + z; const ph = d[(w - br + N) & (N - 1)]; w++;
      const mt = t > tat ? Math.exp(-(t - tat) / .09) : 1, moc = i < kc ? on() * .22 * v * (1 - i / kc) : 0; // tiếng móng chạm dây
      ra[n0 + i] += v * g * mt * (d[(w - 1) & (N - 1)] - .55 * (i > br ? ph : 0) + moc) * (i > dai - 800 ? (dai - i) / 800 : 1);
    }
  }
}
const uonTheo = (k, dai) => t => { let c = 0; if (k.includes('n')) c += -200 * (1 - muot((t - .035) / .12)); if (k.includes('v')) c += 95 * Math.sin(Math.PI * kep((t - .11) / .20)) ** 2; if (k.includes('r')) c += muot((t - .22) / .30) * (1 - .55 * kep(t / 1.6)) * 26 * (1 - Math.cos(PI2 * 5.4 * (t - .22))) * .8; return c; };
/* ---------- đàn tranh và sáo ---------- */
const NGU = []; for (let q = 3; q < 8; q++) for (const x of [2, 4, 7, 9, 11]) NGU.push(12 * q + x);
const chayA = (t, m, v, n = 11) => { const j = NGU.indexOf(m); n = Math.min(n, NGU.length - 1 - j); for (let i = 0; i < n; i++) gay(day.tranh, t - .50 * (1 - (i / n) ** 1.15), NGU[Math.min(NGU.length - 1, j + n - i)], v * (.34 + .30 * i / n), { ngan: 1.9, sang: .7 }); }; // vuốt một dải dây từ cao xuống
const saoNot = []; global.NOT = [];
LOI.forEach((o, i) => { let p = 0; const nhan = i < 4 ? .86 : i > 21 ? .82 : 1;
  o.forEach(([m, d, k = '']) => { const t = DAU + i * O + p * NUA + on() * .005, v = nhan * (.62 + (p % 4 === 0 ? .20 : p % 2 === 0 ? .08 : 0) + (d >= 2 ? .08 : 0) + on() * .04);
    if (k.includes('a')) chayA(t, m, v); if (k.includes('o')) gay(day.tranh, t - .016, m - 12, v * .55, { ngan: 3.6, sang: .45 });
    gay(day.tranh, t, m, v, { ngan: m > 78 ? 2.2 : 3.1, sang: .62, uon: uonTheo(k, d * NUA), tat: d * NUA + .55 }); NOT.push([t, d * NUA, m, k]);
    if (SAO_THEO.includes(i)) { const c = saoNot.at(-1); if (d < 1 && c && c.lien) c.d += d * NUA; else saoNot.push({ t, d: d * NUA, m: m < 72 ? m + 12 : m, v: .62, lien: d < 1 }); } p += d; });
  if (Math.abs(p - 8) > 1e-6) throw Error('ô ' + (i + 1) + ' dài ' + p);
  (SAO[i] || []).forEach(([a, m, d]) => saoNot.push({ t: DAU + i * O + a * NUA, d: d * NUA, m, v: .85 })); });
saoNot.forEach((q, i) => { const tr = saoNot[i - 1], lien = tr && q.t - (tr.t + tr.d) < .06, n0 = Math.round((q.t - .02) * SR), dai = Math.round((q.d + .09) * SR), b = cong(hz(q.m), 5), b2 = cong(hz(q.m) * 2, 4), l = thap(7000); let f = 0;
  for (let j = 0; j < dai && n0 + j < TONG; j++) { const t = j / SR, bao = muot(t / (lien ? .035 : .075)) * muot((q.d + .09 - t) / .085) * (.86 + .14 * Math.sin(Math.PI * kep(t / q.d))), rung = muot((t - .26) / .3) * 17 * Math.sin(PI2 * 5.1 * t), luon = lien ? kep((tr.m - q.m), -3, 3) * 100 * Math.exp(-t / .018) : -70 * Math.exp(-t / .03); f += hz(q.m) * 2 ** ((rung + luon) / 1200) / SR; const h = PI2 * f, x = on(), run = 1 + .10 * Math.sin(PI2 * 5.1 * t) * muot((t - .26) / .3);
    day.sao[n0 + j] += q.v * bao * run * (Math.sin(h) + .30 * Math.sin(2 * h + .4) + .17 * Math.sin(3 * h) + .05 * Math.sin(4 * h) + b(x) * 1.3 + b2(x) * .5 + (l(x) * .05)) * .5; } });
/* ---------- đàn đệm và bộ gõ ---------- */
const them = (ra, t0, dai, f) => { const a = Math.round(t0 * SR); for (let i = 0; i < dai * SR && a + i < TONG; i++) if (a + i >= 0) ra[a + i] += f(i / SR); };
const trong = (t0, v, cao = 1) => { let f = 0; const l = thap(900), k = v * (.95 + .1 * rd()); them(day.trong, t0, .5, t => { f += cao * (104 + 88 * Math.exp(-t / .022)) / SR; return k * (Math.sin(PI2 * f) * Math.exp(-t / .13) + .32 * Math.sin(PI2 * f * 1.59) * Math.exp(-t / .06) + .75 * l(on()) * Math.exp(-t / .018)) * muot(t / .0025); }); };
const cac = (t0, v) => { const b = cong(1750, 3), c = cong(820, 5); them(day.trong, t0, .09, t => { const x = on() * Math.exp(-t / .004); return v * (b(x) * 1.6 + c(x) * 1.5) * muot(t / .0008); }); };
const mo = (t0, v, c = 1) => them(day.mo, t0, .16, t => v * (Math.sin(PI2 * 905 * c * t) * Math.exp(-t / .026) + .45 * Math.sin(PI2 * 1510 * c * t) * Math.exp(-t / .014)) * muot(t / .001));
const senh = (t0, v) => { for (let j = 0; j < 5; j++) { const t1 = t0 + j * .013 + rd() * .008, a = v * (.4 + .6 * rd()), F = [4300, 5600, 7100].map(x => x * (.94 + .12 * rd())); them(day.senh, t1, .13, t => a * F.reduce((s, f, k) => s + Math.sin(PI2 * f * t + k) * Math.exp(-t / (.030 - k * .006)), 0) * .33 * muot(t / .001)); } };
const cong1 = (t0, v) => { const P = [[1, 1, 2.6], [1.483, .55, 1.9], [2.02, .42, 1.5], [2.71, .30, 1.1], [3.44, .18, .7], [4.6, .10, .4]]; them(day.cong, t0, 4, t => v * P.reduce((s, [k, a, d]) => s + a * Math.sin(PI2 * 196 * k * (t + .0022 * Math.exp(-t / .12)) + k) * Math.exp(-t / d) * muot(t / (.004 + .02 / k)), 0) * (1 + .12 * Math.sin(PI2 * 3.1 * t))); };
for (let i = 0; i < SO_O; i++) { const T = p => DAU + i * O + p * NUA + on() * .004, N = NAM[GOC[i]], cuoi = i === SO_O - 1, day2 = i >= 4 && i < 22;
  [[0, 0, .80], [2, 1, .42], [3, 2, .48], [4, 0, .62], [5, 2, .42], [6, 1, .50], [7, 2, .36]].forEach(([p, k, v]) => { if (cuoi && p > 4) return; gay(day.dem, T(p), N[k], v * (.92 + .16 * rd()), { ngan: 2.6, sang: .30, tat: p ? .7 : 1.1, vi: .22 }); });
  if (i > 1) { senh(T(2), .55); senh(T(6), .62); if (i % 2) senh(T(7), .34); }
  mo(T(3), .42, 1.1); if (i % 4 !== 3) mo(T(7), .36); else { mo(T(5), .36, 1.1); mo(T(6), .42, 1.1); mo(T(7), .46); }
  if (day2) { trong(T(0), .80); cac(T(3), .42); trong(T(4), .52, 1.12); cac(T(6), .36); if (i % 4 === 3) { trong(T(6.5), .34, 1.2); trong(T(7), .46, 1.2); trong(T(7.5), .56, 1.1); } } else if (i < 4) trong(T(0), .42);
  if (i % 4 === 0) cong1(T(0), i % 8 ? .55 : .8); }
/* ---------- thùng đàn, phòng vang, trộn ---------- */
const than = (x, ds) => { const b = ds.map(([f, q, g]) => [cong(f, q), g]), o = new Float32Array(TONG); for (let i = 0; i < TONG; i++) { let y = x[i]; for (const [c, g] of b) y += g * c(x[i]); o[i] = y; } return o; };
const chuan = x => { let e = 0, n = 0; for (const v of x) { if (Math.abs(v) > 1e-4) { e += v * v; n++; } } const k = 1 / Math.sqrt(e / Math.max(1, n)); return x.map(v => v * k); };
const TR = [ // [kênh, to, lệch trái phải, vào phòng vang]
  [chuan(than(((l) => day.tranh.map((v, i, a) => l(v + 5 * (v - (a[i - 1] || 0)))))(thap(6500)), [[240, 5, .9], [430, 7, .8], [690, 7, .5], [2600, 1.2, .35]])), .100, -.08, .30], [chuan(than(day.dem, [[170, 4, .9], [310, 6, .7]])), .050, .30, .22], [chuan(day.sao), .034, -.34, .55], [chuan(day.trong), .040, .10, .22], [chuan(day.mo), .010, .42, .30], [chuan(day.senh), .0062, -.45, .30], [chuan(day.cong), .017, 0, .50]];
const L = kenh(), R = kenh(), W = kenh();
for (const [x, g, p, w] of TR) { const a = Math.cos((p + 1) * Math.PI / 4) * 1.414, b = Math.sin((p + 1) * Math.PI / 4) * 1.414; for (let i = 0; i < TONG; i++) { L[i] += g * a * x[i]; R[i] += g * b * x[i]; W[i] += g * w * x[i]; } }
{ // phòng vang nhỏ, 8 đường trễ trộn chéo
  const D = [1129, 1327, 1559, 1801, 2063, 2333, 2621, 2903], b = D.map(n => new Float32Array(n)), l = D.map(() => thap(4600)), g = D.map(n => 10 ** (-3 * n / SR / 1.45)), tre = new Float32Array(882); const hp = thap(180);
  for (let i = 0; i < TONG; i++) { const vao0 = tre[i % 882]; tre[i % 882] = W[i]; const vao = vao0 - hp(vao0), r = D.map((n, k) => l[k](b[k][i % n]) * g[k]), s = r.reduce((a, x) => a + x, 0) / 4; D.forEach((n, k) => { b[k][i % n] = vao * (k % 2 ? .5 : -.5) + r[k] - s; }); L[i] += .55 * (r[0] - r[2] + r[4] - r[6]); R[i] += .55 * (r[1] - r[3] + r[5] - r[7]); }
}
let dinh = 0; for (let i = 0; i < TONG; i++) { const k = (i < 600 ? i / 600 : 1) * (i > TONG - 9000 ? (TONG - i) / 9000 : 1); L[i] = Math.tanh(L[i] * 1.15 * k); R[i] = Math.tanh(R[i] * 1.15 * k); dinh = Math.max(dinh, Math.abs(L[i]), Math.abs(R[i])); }
const DAIV = Math.round(VONG * SR); for (let i = DAIV; i < TONG; i++) { L[i - DAIV] += L[i]; R[i - DAIV] += R[i]; } // cuộn tiếng ngân cuối bài lên đầu, phát lặp là liền
const buf = Buffer.alloc(44 + DAIV * 4), kd = .84 / dinh; buf.write('RIFF', 0); buf.writeUInt32LE(36 + DAIV * 4, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22); buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(DAIV * 4, 40);
for (let i = 0; i < DAIV; i++) { buf.writeInt16LE(Math.round(L[i] * kd * 32767), 44 + i * 4); buf.writeInt16LE(Math.round(R[i] * kd * 32767), 46 + i * 4); } fs.writeFileSync(process.argv[2] || 'nhac.wav', buf);
console.log('vòng lặp', VONG.toFixed(6), 's, đầu', DAU, 's, cả tệp', (TONG / SR).toFixed(2), 's, đỉnh trước khi chuẩn', dinh.toFixed(2));
if (process.argv[3]) for (const k in day) { let m = 0; for (const v of day[k]) m = Math.max(m, Math.abs(v)); const b = Buffer.alloc(TONG * 2); for (let i = 0; i < TONG; i++) b.writeInt16LE(day[k][i] / m * 30000, i * 2); fs.writeFileSync(`${k}.raw`, b); }
