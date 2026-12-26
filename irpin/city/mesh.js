// Робітник: із контурів міста робить сітку будинків, вулиць, дерев і ліхтарів та карту світла на землі. Окремий потік, щоб сторінка не завмирала.
const U = .5;                                                  // одиниця в city.json - пів метра
let seed = 7; const rnd = () => ((seed = Math.imul(seed ^ seed >>> 15, 0x2c1b3c6d), seed ^= seed >>> 12, seed = Math.imul(seed, 0x297a2d39), (seed ^ seed >>> 15) >>> 0) / 4294967296);
const line = (c) => { const p = []; let x = 0, y = 0; for (let i = 0; i < c.length; i += 2) p.push([(x += c[i]) * U, (y += c[i + 1]) * U]); return p; };
const signed = (r) => { let s = 0; for (let i = 0, j = r.length - 1; i < r.length; j = i++) s += r[j][0] * r[i][1] - r[i][0] * r[j][1]; return s / 2; };

function ears(p) {                                             // трикутники многокутника (обхід проти годинника)
  const v = p.map((_, i) => i), out = []; let guard = v.length * v.length;
  const cr = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  for (let i = 0; v.length > 3 && guard--;) {
    const n = v.length, a = v[(i + n - 1) % n], b = v[i % n], c = v[(i + 1) % n], A = p[a], B = p[b], C = p[c];
    let ok = cr(A, B, C) > 0;
    for (let k = 0; ok && k < n; k++) { const q = v[k]; if (q !== a && q !== b && q !== c && cr(A, B, p[q]) >= 0 && cr(B, C, p[q]) >= 0 && cr(C, A, p[q]) >= 0) ok = false; }
    if (ok) { out.push(a, b, c); v.splice(i % n, 1); i = i % n; } else i = (i + 1) % n;
  }
  if (v.length > 2) for (let i = 1; i < v.length - 1; i++) out.push(v[0], v[i], v[i + 1]);
  return out;
}

onmessage = ({ data: { D, G, E, trees } }) => {
  const [X0, Y0, X1, Y1] = E, W = Math.round((X1 - X0) / G), H = Math.round((Y1 - Y0) / G), gx = (x) => (x - X0) / G, gy = (y) => (y - Y0) / G;
  const wood = new Uint8Array(W * H), busy = new Uint8Array(W * H), town = new Uint8Array(W * H), water = new Uint8Array(W * H), paved = new Uint8Array(W * H);
  const fill = (g, r) => {                                      // заливка многокутника по рядках
    let a = 1e9, b = -1e9; for (const p of r) { a = Math.min(a, gy(p[1])); b = Math.max(b, gy(p[1])); }
    for (let y = Math.max(0, Math.ceil(a - .5)); y <= Math.min(H - 1, b - .5); y++) {
      const xs = []; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const u = gy(r[j][1]) - .5, w = gy(r[i][1]) - .5; if ((u > y) !== (w > y)) xs.push(gx(r[j][0]) + (y - u) / (w - u) * (gx(r[i][0]) - gx(r[j][0]))); }
      xs.sort((m, n) => m - n); for (let i = 0; i + 1 < xs.length; i += 2) for (let x = Math.max(0, Math.round(xs[i])); x < Math.min(W, Math.round(xs[i + 1])); x++) g[y * W + x] = 255;
    }
  };
  const stamp = (g, x, y, r) => { const cx = Math.round(gx(x)), cy = Math.round(gy(y)), n = Math.max(0, Math.round(r / G)); for (let j = -n; j <= n; j++) for (let i = -n; i <= n; i++) if (i * i + j * j <= n * n + .5) { const u = cx + i, w = cy + j; if (u >= 0 && w >= 0 && u < W && w < H) g[w * W + u] = 255; } };
  const along = (p, st, f, o = 0) => { let d = o; for (let i = 0; i < p.length - 1; i++) { const dx = p[i + 1][0] - p[i][0], dy = p[i + 1][1] - p[i][1], L = Math.hypot(dx, dy); if (L < .01) continue; for (; d < L; d += st) f(p[i][0] + dx * d / L, p[i][1] + dy * d / L, dx / L, dy / L); d -= L; } };

  // ── будинки ──
  const N = D.b.length, order = [], S = 700, cellOf = (x, y) => Math.floor((y + 8000) / S) * 64 + Math.floor((x + 8000) / S);
  for (let i = 0; i < N; i++) { let r = line(D.b[i][1]); if (signed(r) < 0) r = r.reverse(); let cx = 0, cy = 0; for (const p of r) cx += p[0], cy += p[1]; order.push({ i, r, h: D.b[i][0], x: cx / r.length, y: cy / r.length, a: signed(r), c: cellOf(cx / r.length, cy / r.length) }); }
  order.sort((a, b) => a.c - b.c);
  let nv = 0, ni = 0, V = new ArrayBuffer(16 * 1400000), I = new Uint32Array(2400000); const i16 = new Int16Array(V), u16 = new Uint16Array(V), i8 = new Int8Array(V), u8 = new Uint8Array(V);
  const vert = (x, y, z, u, id, nx, ny, nz, kind, top, tone) => { const o = nv * 8, b = nv * 16; i16[o] = x * 4; i16[o + 1] = y * 4; i16[o + 2] = z * 4; u16[o + 3] = u * 16; u16[o + 4] = id; i8[b + 10] = nx * 127; i8[b + 11] = ny * 127; i8[b + 12] = nz * 127; u8[b + 13] = kind; u8[b + 14] = Math.min(255, top * 4); u8[b + 15] = tone; return nv++; };
  const cells = []; let cur = null, homes = [];
  for (const b of order) {
    const { r, a } = b, n = r.length; let h = b.h; const tall = h > 12; if (h <= 9) h = 3.2 + (a > 70 ? 2.6 : 0) + rnd() * 1.2;
    if (!cur || cur.c !== b.c) cells.push(cur = { c: b.c, i: ni, n: 0, b: [1e9, 1e9, -1e9, -1e9], z: 0 });
    const id = 1 + Math.floor(rnd() * 65000), tone = Math.floor(rnd() * 255); homes.push(b.x, b.y, h, id); b.id = id;
    let u = 0;
    for (let k = 0; k < n; k++) {
      const p = r[k], q = r[(k + 1) % n], dx = q[0] - p[0], dy = q[1] - p[1], w = Math.hypot(dx, dy) || 1, off = (w % 3.1) / 2, u0 = Math.ceil(u / 3.1) * 3.1 + 3.1 - off, nx = dy / w, ny = -dx / w;
      const v0 = vert(p[0], p[1], 0, u0, id, nx, ny, 0, tall ? 1 : 0, h, tone); vert(q[0], q[1], 0, u0 + w, id, nx, ny, 0, tall ? 1 : 0, h, tone); vert(q[0], q[1], h, u0 + w, id, nx, ny, 0, tall ? 1 : 0, h, tone); vert(p[0], p[1], h, u0, id, nx, ny, 0, tall ? 1 : 0, h, tone);
      I[ni++] = v0; I[ni++] = v0 + 1; I[ni++] = v0 + 2; I[ni++] = v0; I[ni++] = v0 + 2; I[ni++] = v0 + 3; u = u0 + w;
      cur.b[0] = Math.min(cur.b[0], p[0]); cur.b[1] = Math.min(cur.b[1], p[1]); cur.b[2] = Math.max(cur.b[2], p[0]); cur.b[3] = Math.max(cur.b[3], p[1]);
    }
    cur.z = Math.max(cur.z, h + 5);
    const face = (P) => {                                      // грань даху зі своєю нормаллю
      const [A, B, C] = P, ux = B[0] - A[0], uy = B[1] - A[1], uz = B[2] - A[2], wx = C[0] - A[0], wy = C[1] - A[1], wz = C[2] - A[2]; let x = uy * wz - uz * wy, y = uz * wx - ux * wz, z = ux * wy - uy * wx; const L = Math.hypot(x, y, z) || 1;
      const s = P.map((p) => vert(p[0], p[1], p[2], 0, id, x / L, y / L, z / L, 2, h, tone)); for (let k = 1; k < s.length - 1; k++) { I[ni++] = s[0]; I[ni++] = s[k]; I[ni++] = s[k + 1]; }
    };
    if (!tall && n === 4 && a < 420) {                          // приватний дім: вальмовий дах
      const e = r.map((p, k) => Math.hypot(r[(k + 1) % 4][0] - p[0], r[(k + 1) % 4][1] - p[1])), s = e[0] + e[2] >= e[1] + e[3] ? 0 : 1, o = [0, 1, 2, 3].map((k) => r[(k + s) % 4]), m0 = [(o[3][0] + o[0][0]) / 2, (o[3][1] + o[0][1]) / 2], m1 = [(o[1][0] + o[2][0]) / 2, (o[1][1] + o[2][1]) / 2], dx = m1[0] - m0[0], dy = m1[1] - m0[1], L = Math.hypot(dx, dy) || 1, me = Math.min(...e), sh = Math.min(.5 * me, .42 * L) / Math.max(1, L), zz = h + .34 * me;
      const f = o.map((p) => [b.x + (p[0] - b.x) * 1.07, b.y + (p[1] - b.y) * 1.07, h - .1]), g0 = [m0[0] + dx * sh, m0[1] + dy * sh, zz], g1 = [m1[0] - dx * sh, m1[1] - dy * sh, zz];
      face([f[0], f[1], g1, g0]); face([f[2], f[3], g0, g1]); face([f[1], f[2], g1]); face([f[3], f[0], g0]);
    } else if (!tall && a < 600) {                              // складніший дім: дах піднімається до середини
      const k = .5, z = h + Math.min(3, Math.sqrt(a) * .16), t = r.map((p) => [b.x + (p[0] - b.x) * k, b.y + (p[1] - b.y) * k, z]);
      for (let j = 0; j < n; j++) face([[...r[j], h], [...r[(j + 1) % n], h], t[(j + 1) % n], t[j]]);
      const s = t.map((p) => vert(p[0], p[1], p[2], 0, id, 0, 0, 1, 2, h, tone)); for (const q of ears(t)) I[ni++] = s[q];
    } else { const s = r.map((p) => vert(p[0], p[1], h, 0, id, 0, 0, 1, 3, h, tone)); for (const q of ears(r)) I[ni++] = s[q]; }
    cur.n = ni - cur.i; fill(busy, r); stamp(town, b.x, b.y, 24);
  }

  // ── вулиці, вода, колія: стрічки й многокутники на землі ──
  const flat = [], perron = []; const range = {};
  const ribbon = (p, w, cls) => { let s = 0; const o = p.map((q, i) => { const a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)], L = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [-(b[1] - a[1]) / L * w / 2, (b[0] - a[0]) / L * w / 2]; }); for (let i = 0; i < p.length - 1; i++) { const a = p[i], b = p[i + 1], u = o[i], v = o[i + 1], L = Math.hypot(b[0] - a[0], b[1] - a[1]), s1 = s + L; const q = [[a[0] + u[0], a[1] + u[1], cls, 1, s], [a[0] - u[0], a[1] - u[1], cls, -1, s], [b[0] - v[0], b[1] - v[1], cls, -1, s1], [b[0] + v[0], b[1] + v[1], cls, 1, s1]]; flat.push(...q[0], ...q[1], ...q[2], ...q[0], ...q[2], ...q[3]); s = s1; } };
  const WD = [15, 11, 9, 6.4, 4.2, 2.4], roads = D.r.map(([c, p]) => [c, line(p)]).sort((a, b) => b[0] - a[0]);
  const mark = (k, f) => { const s = flat.length / 5; f(); range[k] = [s, flat.length / 5 - s]; };
  const smooth = (q, n = 2) => { for (; n--;) { const o = [q[0]]; for (let i = 0; i < q.length - 1; i++) { const a = q[i], b = q[i + 1]; o.push([a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25], [a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75]); } o.push(q.at(-1)); q = o; } return q; };
  mark('water', () => { for (const [c, p] of D.riv) { const q = smooth(line(p)); ribbon(q, c ? 27 : 2.4, 9); along(q, 3, (x, y) => { stamp(water, x, y, c ? 14 : 2); stamp(busy, x, y, c ? 14 : 2); }); } for (const c of D.wat) { let r = line(c); if (r.length < 3) continue; if (signed(r) < 0) r.reverse(); for (const k of ears(r)) flat.push(...r[k], 9, 0, 0); fill(water, r); fill(busy, r); } });
  mark('roads', () => { { const q = [[-222, 74], [-128, 94]]; ribbon(q, 26, 3); along(q, 3, (x, y) => stamp(busy, x, y, 13)); } for (const [c, p] of roads) { ribbon(p, WD[c], c); if (c < 5) along(p, G, (x, y) => { stamp(busy, x, y, WD[c] / 2); if (c < 4) stamp(paved, x, y, WD[c] / 2 + 3); }); } });
  const rail = D.rail.map((c) => smooth(line(c), 1)); mark('rail', () => { for (const p of rail) { ribbon(p, 7.5, 6); along(p, 3, (x, y) => stamp(busy, x, y, 5)); } });
  { const near = (X, Y) => rail.reduce((a, p) => { const d = Math.min(...p.map((q) => Math.hypot(q[0] - X, q[1] - Y))); return d < a[0] ? [d, p] : a; }, [1e9])[1], at = (p, y) => { for (let i = 1; i < p.length; i++) { const a = p[i - 1], b = p[i]; if ((a[1] - y) * (b[1] - y) <= 0 && a[1] !== b[1]) return a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]); } return 0; }, A = near(38, 214), B = near(75, 77), s = []; for (let y = 35, k = 0; y <= 285; y += 10, k++) { const x = (at(A, y) + at(B, y)) / 2; s.push([x, y]); if (k % 3 === 1) perron.push(x, y); } ribbon(s, 6.6, 7); range.rail[1] = flat.length / 5 - range.rail[0]; }
  const walk = smooth(line(D.walk), 3), loop = line(D.loop); mark('walk', () => ribbon(walk, 14, 10)); mark('loop', () => ribbon(loop, 16, 10));
  along(walk, 3, (x, y) => { stamp(busy, x, y, 11); stamp(paved, x, y, 4); });
  for (const c of D.wood) { const r = line(c); if (r.length > 2) fill(wood, r); }

  // ── ліхтарі й світло від них на землі ──
  const lamps = [], used = new Set(), glow = [new Float32Array(W * H), new Float32Array(W * H)];
  const lamp = (x, y, big) => { const k = Math.round(x / 17) * 4096 + Math.round(y / 17); if (used.has(k) || x < X0 || y < Y0 || x > X1 || y > Y1) return; if (!big && !town[Math.floor(gy(y)) * W + Math.floor(gx(x))]) return; used.add(k); lamps.push(x, y, big ? 8.6 : 6.6, big ? 1 : 0); };
  for (const [c, p] of roads.slice().reverse()) if (c < 4) { const st = c < 3 ? 38 : 56, off = c < 3 ? 5 : 3.5; along(p, st, (x, y, dx, dy) => { if (c < 3 || rnd() < .84) lamp(x - dy * off, y + dx * off, c < 3); }, rnd() * st); }
  for (let i = 0; i < perron.length; i += 2) lamps.push(perron[i], perron[i + 1], 6, 1);
  for (let i = 0; i < lamps.length; i += 4) { const big = lamps[i + 3], g = glow[big ? 0 : 1], R = big ? 64 : 46, h = lamps[i + 2], cx = gx(lamps[i]) - .5, cy = gy(lamps[i + 1]) - .5, n = Math.ceil(R / G), pw = big ? 1 : .5; for (let y = Math.max(0, Math.floor(cy - n)); y <= Math.min(H - 1, cy + n); y++) for (let x = Math.max(0, Math.floor(cx - n)); x <= Math.min(W - 1, cx + n); x++) { const d2 = ((x - cx) ** 2 + (y - cy) ** 2) * G * G, e = 1 - d2 / (R * R); if (e > 0) g[y * W + x] += pw * h * h * h / Math.pow(h * h + d2, 1.5) * e; } }
  const blur = (src, r) => { let a = Float32Array.from(src), b = new Float32Array(W * H); for (let k = 0; k < 2; k++) { for (let y = 0; y < H; y++) { let s = 0; for (let x = -r; x < W; x++) { if (x + r < W) s += a[y * W + x + r]; if (x - r - 1 >= 0) s -= a[y * W + x - r - 1]; if (x >= 0) b[y * W + x] = s / (2 * r + 1); } } for (let x = 0; x < W; x++) { let s = 0; for (let y = -r; y < H; y++) { if (y + r < H) s += b[(y + r) * W + x]; if (y - r - 1 >= 0) s -= b[(y - r - 1) * W + x]; if (y >= 0) a[y * W + x] = s / (2 * r + 1); } } } return a; };
  const shade = blur(order.length ? busyHomes() : busy, Math.max(1, Math.round(6 / G))), wd = blur(wood, 1), tex = new Uint8Array(W * H * 4);
  function busyHomes() { const g = new Uint8Array(W * H); for (const b of order) fill(g, b.r); return g; }
  for (let i = 0; i < W * H; i++) { tex[i * 4] = Math.min(255, Math.sqrt(glow[0][i] / 2.2) * 255); tex[i * 4 + 1] = Math.min(255, Math.sqrt(glow[1][i] / 2.2) * 255); tex[i * 4 + 2] = shade[i]; tex[i * 4 + 3] = wd[i]; }

  // ── дерева: ліс, двори, береги ──
  const T = []; const tree = (x, y, s, k) => T.push([cellOf(x, y), x, y, s, k]);
  let count = 0; for (let i = 0; i < W * H; i++) if (wood[i] && !busy[i]) count++; const step = Math.max(19, Math.sqrt(count * G * G / (trees * .42)));   // ліс - шматками по десятку дерев
  for (let y = Y0; y < Y1; y += step) for (let x = X0; x < X1; x += step) { const px = x + rnd() * step, py = y + rnd() * step, i = Math.floor(gy(py)) * W + Math.floor(gx(px)); if (i >= 0 && wood[i] && !busy[i]) { if (shadeHit(i, 40) || edge(px, py)) for (let q = 0; q < 3; q++) single(px + (rnd() - .5) * step, py + (rnd() - .5) * step); else tree(px, py, 17 + rnd() * 6, 4 + Math.floor(rnd() * 2)); } }
  function single(x, y) { const i = Math.floor(gy(y)) * W + Math.floor(gx(x)); if (!busy[i]) tree(x, y, 14 + rnd() * 9, rnd() < .8 ? Math.floor(rnd() * 2) : 2); }
  function edge(x, y) { for (const [a, b] of [[17, 0], [-17, 0], [0, 17], [0, -17]]) if (busy[Math.floor(gy(y + b)) * W + Math.floor(gx(x + a))]) return true; return false; }
  const st2 = Math.max(12, Math.sqrt(3.2e7 / (trees * 1.25))); for (let y = Y0; y < Y1; y += st2) for (let x = X0; x < X1; x += st2) { const px = x + rnd() * st2, py = y + rnd() * st2, i = Math.floor(gy(py)) * W + Math.floor(gx(px)); if (!wood[i] && !busy[i] && !shadeHit(i, 150) && (town[i] ? rnd() < .7 : rnd() < (nearWater(px, py) ? .85 : Math.max(.012, (Math.sin(px / 97 + Math.sin(py / 61) * 2) * Math.sin(py / 83 + 1.7 * Math.sin(px / 140)) - .35) * .9)))) { const pine = town[i] && rnd() < .28; tree(px, py, town[i] ? (pine ? 14 + rnd() * 8 : 5 + rnd() * 6) : 3 + rnd() * rnd() * 8, pine ? Math.floor(rnd() * 3) : 7); } }
  // очерет і верби вздовж річки
  for (const [c, p] of D.riv) if (c) { const r = smooth(line(p)), free = (x, y) => { const i = Math.floor(gy(y)) * W + Math.floor(gx(x)); return i >= 0 && i < W * H && x > X0 && x < X1 && !paved[i] && !water[i]; }; for (const e of [-1, 1]) { along(r, trees > 40000 ? 2.6 : 4.4, (x, y, dx, dy) => { const o = e * (13.8 + rnd() * 3.2), thick = Math.sin((x + y) / 31) + Math.sin(x / 13 + e) * .6; if (rnd() < .62 + thick * .3) { const px = x - dy * o, py = y + dx * o; if (!paved[Math.floor(gy(py)) * W + Math.floor(gx(px))]) tree(px, py, 1.5 + rnd() * 1.3 + (thick > 0 ? .5 : 0), 6); } }); along(r, 17, (x, y, dx, dy) => { const o = e * (18 + rnd() * 20), px = x - dy * o, py = y + dx * o; if (rnd() < .55 && free(px, py)) tree(px, py, 3 + rnd() * rnd() * 7, 7); }, rnd() * 17); } }
  function shadeHit(i, v) { return shade[i] > v; }
  function nearWater(x, y) { for (const [a, b] of [[24, 0], [-24, 0], [0, 24], [0, -24]]) { const i = Math.floor(gy(y + b)) * W + Math.floor(gx(x + a)); if (water[i]) return true; } return false; }
  T.sort((a, b) => a[0] - b[0]); const tv = new Float32Array(T.length * 4), groves = []; let gc = null; T.forEach((t, i) => { if (!gc || gc.c !== t[0]) groves.push(gc = { c: t[0], i, n: 0, b: [1e9, 1e9, -1e9, -1e9], z: 26 }); gc.n++; gc.b = [Math.min(gc.b[0], t[1]), Math.min(gc.b[1], t[2]), Math.max(gc.b[2], t[1]), Math.max(gc.b[3], t[2])]; tv.set([t[1], t[2], t[3], t[4] + rnd() * .98], i * 4); });

  // ── машини: головні вулиці одним списком відрізків ──
  const lanes = roads.filter(([c, p]) => c < 3 && p.length > 1).map(([c, p]) => { const s = [0]; for (let i = 1; i < p.length; i++) s.push(s[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1])); return { p, s }; }).filter((l) => l.s.at(-1) > 160);
  let hall = 0, best = 1e9; for (const b of order) { const d = Math.hypot(b.x + 187.6, b.y - 128); if (d < best) best = d, hall = b.id; }
  const out = { v: V.slice(0, nv * 16), i: I.slice(0, ni), cells, flat: new Float32Array(flat), range, lamps: new Float32Array(lamps), tex, W, H, trees: tv, groves, lanes, rail, walk, loop, hall, homes: new Float32Array(homes) };
  postMessage(out, [out.v, out.i.buffer, out.flat.buffer, out.lamps.buffer, out.tex.buffer, out.trees.buffer]);
};
