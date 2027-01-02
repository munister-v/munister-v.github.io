// Ірпінь як плівка: прокрутка веде камеру, вода й вогні живуть самі. Кадри пораховані з тривимірного міста (irpin/tools/maquette).
const $ = (s, r = document) => r.querySelector(s), uk = document.documentElement.lang === 'uk', root = document.documentElement;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t, step = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };

// ── заголовки відповідають самі: електричка, світло, ЦНАП і відчинені місця на цю хвилину за київським часом ──
const L = JSON.parse($('#live').textContent), A0 = '\u0001', Z0 = '\u0002', val = (x) => A0 + x + Z0, clock = (m) => `${String(Math.floor(m / 60) % 24).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`;
const tie = (x) => x.replace(/(^|[^\p{L}\d’'])([\p{L}\d’']{1,3}) (?=\S)/gu, '$1$2\u00a0'), whole = (t, m) => (m % 60 ? t : t.replace(/ \{m\}.*$/, '')).replace('{h}', Math.floor(m / 60)).replace('{m}', m % 60), long = (m) => (m < 60 ? L.min.replace('{m}', m) : whole(L.hour, m)), safe = (x) => x.replace(/[&<]/g, (c) => (c === '&' ? '&amp;' : '&lt;'));
const mark = (x) => safe(x).replaceAll(A0, '<em>').replaceAll(Z0, '</em>');
const lines = (x) => x.split('\n').flatMap((l, i) => (i ? ['\n', ...l.split(' ')] : l.split(' ')));
// слова заголовка піднімаються по одному, живе число - золотом
const title = (el, text) => { if (!el || el.said === text) return; el.said = text; let on = false; el.innerHTML = lines(tie(text)).map((w, i) => { if (w === '\n') return '<br>'; const a = on; for (const c of w) { if (c === A0) on = true; if (c === Z0) on = false; } return `<span class="w"><span style="--i:${i}">${a ? '<em>' : ''}${mark(w)}${on ? '</em>' : ''}</span></span>`; }).join(' '); };
const head = (n) => $(`[data-shot=${n}] .say h2`), data = (u) => fetch(u).then((r) => r.json()).catch(() => null);
document.querySelectorAll('.say>h2').forEach((h) => { h.plain = h.textContent; title(h, h.plain); });
const kyiv = () => { const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Kyiv', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', weekday: 'short', hourCycle: 'h23' }).formatToParts(new Date()).map((x) => [x.type, x.value])); return { day: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].indexOf(p.weekday), min: +p.hour * 60 + +p.minute, date: `${p.year}-${p.month}-${p.day}` }; };
const board = $('.board'); let trains = null, places = null, power = null;
const depart = (n) => {
  board.hidden = !trains || n.date > '2027-12-11'; if (board.hidden) { title(head('bridge'), head('bridge').plain); title(head('room'), head('room').plain); return; }
  [1, 0].forEach((way, k) => {
    const next = []; for (let d = 0; d < 3 && next.length < 3; d++) for (const [num, at, w, days, to, toEn] of trains) { const left = at + d * 1440 - n.min; if (w === way && days[(n.day + d) % 7] === '1' && left >= 0 && next.length < 3) next.push({ at, to: uk ? to : toEn, left }); }
    board.querySelectorAll('ol')[k].innerHTML = next.map(({ at, to, left }) => { const h = Math.floor(left / 60), m = left % 60, say = left === 0 ? board.dataset.now : h ? whole(board.dataset.far, left) : board.dataset.in.replace('{m}', m), c = clock(at); return `<li><time datetime="${c}">${c}</time><span><i>${say}</i>${to}</span></li>`; }).join('');
    if (way === 1 && next[0]) { const x = next[0].left; title(head('bridge'), x ? L.train.replace('{x}', val(long(x))) : L.here); title(head('room'), x > 3 ? L.last.replace('{x}', val(long(x))) : head('room').plain); }
  });
};
// графік відключень: по дві половини на годину; чергу обирає людина
const HALF = { no: 'ff', maybe: 'mm', first: 'fo', second: 'of', mfirst: 'mo', msecond: 'om' }, box = $('.queue'), pick = $('.pick div', box); let mine = null; try { mine = localStorage.getItem('irpin-queue'); } catch {}
let lit = null; const light = (n) => { shine(n); root.classList.toggle('dark', lit === 0); }, shine = (n) => {
  const f = power?.fact, keys = Object.keys(f?.data || {}).map(Number), today = keys.find((k) => Date.now() / 1000 >= k && Date.now() / 1000 < k + 86400), fresh = Date.now() - Date.parse(power?.lastUpdated || 0) < 864e5, names = today ? Object.keys(f.data[today]).map((k) => k.slice(3)).sort() : [];
  box.hidden = !today || !fresh || !names.length; if (box.hidden) { lit = null; return title(head('power'), head('power').plain); }
  if (!names.includes(mine)) mine = null;
  if (pick.children.length !== names.length) { pick.innerHTML = names.map((q) => `<button type="button">${safe(q)}</button>`).join(''); [...pick.children].forEach((b) => b.addEventListener('click', () => { mine = b.textContent; try { localStorage.setItem('irpin-queue', mine); } catch {} light(kyiv()); })); }
  [...pick.children].forEach((b) => b.setAttribute('aria-pressed', b.textContent === mine)); $('.day', box).hidden = !mine; if (!mine) { lit = 1; return title(head('power'), head('power').plain); }
  const half = (k) => { const g = f.data[k]?.[`GPV${mine}`]; return g ? Array.from({ length: 24 }, (_, h) => HALF[g[h + 1]] || 'oo').join('') : ''; }, day = half(today), i = Math.floor(n.min / 30), rest = [...(day + half(today + 86400))].slice(i + 1), at = (k) => clock((i + 1 + k) * 30);
  const off = rest.findIndex((c) => c !== 'o'), back = rest.findIndex((c) => c !== 'f'), text = day[i] === 'f' ? (back < 0 ? L.dark : L.off.replace('{x}', val(at(back)))) : day[i] === 'm' ? L.maynow : off < 0 ? L.clear : (rest[off] === 'f' ? L.on : L.may).replace('{x}', val(at(off)));
  lit = day[i] === 'f' ? 0 : 1; title(head('power'), text); const d = $('.day', box); d.setAttribute('aria-label', `${L.day.replace('{q}', mine)}: ${text.replace(/[\u0001\u0002]/g, '')}`); const sig = mine + day + i; if (d.sig !== sig) { d.sig = sig; d.innerHTML = [...day].map((c, k) => `<i class="${c}${k === i ? ' now' : ''}"></i>`).join('') + [0, 6, 12, 18, 24].map((h) => `<b style="--h:${h}">${h}</b>`).join(''); }
};
const alive = () => {
  const n = kyiv(), w = n.day * 1440 + n.min; depart(n); light(n);
  title(head('hall'), n.day < 5 && n.min >= 480 && n.min < 960 ? L.hall.replace('{x}', val('16:00')) : L.hallnext.replace('{x}', val(L.days[n.day < 5 && n.min < 480 ? 2 : n.day === 4 || n.day === 5 ? 0 : 1])));
  if (places) $('[data-shot=floors] .say p').innerHTML = mark(tie(L.open.replace('{x}', val(places.open.filter((p) => p.some(([a, b]) => (a <= w && w < b) || (a <= w + 10080 && w + 10080 < b))).length))));
};
alive(); setInterval(alive, 15000); document.addEventListener('visibilitychange', () => document.hidden || alive());
data('/irpin/city/trains.json?v=1').then((x) => { trains = x?.t; alive(); }); data('/irpin/city/open.json?v=1').then((x) => { places = x; alive(); });
const grid = () => data('https://raw.githubusercontent.com/Baskerville42/outage-data-ua/main/data/kyiv-region.json').then((x) => { power = x || power; alive(); }); grid(); setInterval(grid, 6e5);

// ── шапка: ховається вниз, вертається вгору ──
{ const top = $('.top'); let was = scrollY; addEventListener('scroll', () => { const d = scrollY - was; if (Math.abs(d) < 6) return; top.classList.toggle('away', d > 0 && scrollY > innerHeight * .25); top.classList.toggle('past', scrollY > innerHeight * .4); was = scrollY; }, { passive: true }); top.addEventListener('focusin', () => top.classList.remove('away')); }

// ── перша сцена - знята плівка: один стиснутий потік у пам'яті, розпаковані лише кадри поруч ──
const V = new URL(import.meta.url).searchParams.get('v') || 1, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, thrift = navigator.connection?.saveData, tall = matchMedia('(max-aspect-ratio:4/5)'), slim = matchMedia('(max-aspect-ratio:68/100)');
const bytes = (s) => Uint8Array.from(atob(s), (x) => x.charCodeAt(0)), film = data(`/irpin/film/film.json?v=${V}`), quit = () => root.classList.remove('live', 'inked');
// браузер бере те, що розпаковує сам: AV1 (найлегший) або HEVC (iPhone і Mac без AV1); без обох лишається спокійний знімок
const CODECS = [['av1', 'av01.0.08M.10'], ['hevc', 'hvc1.2.4.L120.B0']];
const speaks = async () => { if (self.VideoDecoder && self.OffscreenCanvas) for (const [k, codec] of CODECS) try { if ((await VideoDecoder.isConfigSupported({ codec, codedWidth: 1920, codedHeight: 1080 })).supported) return k; } catch {} return null; };
class Reel {
  constructor(dir, r, kind, G, w, h) {
    Object.assign(this, r, { dir, kind, G, w, h, bmp: Array(r.n), open: new Set(), got: 0, groups: [] }); const t = r[kind], m = t.m; let at = 0; this.desc = t.d && bytes(t.d); this.veil = m && m.d && bytes(m.d); this.codec = t.c; this.mc = m?.c;
    for (let i = 0; i < r.n; i += G) { const take = (q) => q.z.slice(i, i + G).map((z, k) => { const c = [at, z, q.o[i + k], k === 0]; at += z; return c; }), from = at, film = take(t), matte = m && take(m), rel = (q) => q && q.map(([a, ...x]) => [a - from, ...x]); this.groups.push({ from, to: at, film: rel(film), matte: rel(matte) }); } this.size = at;
  }
  // байти приходять підряд: група готова до розпаковки, щойно дійшла її межа
  async load() { while (this.got !== this.size && (this.fails || 0) < 3) try { const r = await fetch(`/irpin/film/${this.dir}/river.${this.kind}?v=${V}`); if (!r.ok) throw 0; const b = new Uint8Array(this.size); this.buf = b; let n = 0; const s = r.body.getReader(); for (;;) { const { done, value } = await s.read(); if (done) break; b.set(value, n); n += value.length; this.got = Math.max(this.got, n); wake(); } if (n !== this.size) throw 0; } catch { this.got = 0; this.fails = (this.fails || 0) + 1; await new Promise((k) => setTimeout(k, 900)); } }
  near(i) { for (let d = 0; d < this.n; d++) { if (this.bmp[i - d]) return i - d; if (this.bmp[i + d]) return i + d; } return -1; }
}
const VS = `#version 300 es
in vec2 p;out vec2 q;void main(){q=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
const FS = `#version 300 es
precision highp float;precision highp sampler2DArray;in vec2 q;out vec4 o;
uniform sampler2DArray T;uniform vec4 A;uniform vec2 fA,P,wA;uniform float twA,mA,t;uniform sampler2D X;uniform vec4 xr;uniform float ink;float mt=0.;
float letter(vec2 s){vec2 v=(vec2(s.x,1.-s.y)-xr.xy)/xr.zw;return v.x<0.||v.y<0.||v.x>1.||v.y>1.?0.:texture(X,v).a;}
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
// збільшений кадр береться бікубічно (Катмулл-Ром), а не розмитою білінійною
vec3 tex(vec2 u,float l){u=clamp(u,.001,.999);vec2 z=vec2(textureSize(T,0).xy),p=u*z,c=floor(p-.5)+.5,f=p-c,a=f*(-.5+f*(1.-.5*f)),b=1.+f*f*(-2.5+1.5*f),d=f*(.5+f*(2.-1.5*f)),e=f*f*(-.5+.5*f),m=b+d,x0=(c-1.)/z,x1=(c+d/m)/z,x2=(c+2.)/z;
 vec3 r=textureLod(T,vec3(x1.x,x0.y,l),0.).rgb*m.x*a.y+textureLod(T,vec3(x0.x,x1.y,l),0.).rgb*a.x*m.y+textureLod(T,vec3(x1,l),0.).rgb*m.x*m.y+textureLod(T,vec3(x2.x,x1.y,l),0.).rgb*e.x*m.y+textureLod(T,vec3(x1.x,x2.y,l),0.).rgb*m.x*e.y;return max(r/(m.x*a.y+a.x*m.y+m.x*m.y+e.x*m.y+m.x*e.y),0.);}
vec3 film(float Z){
 vec2 u=(q-.5)/Z*A.xy+A.zw+P*.006;
 if(wA.x>0.){float y=(1.-u.y)-wA.x;if(y>0.){float d=y/(1.-wA.x),a=wA.y*(.25+d);u.x+=(vn(vec2(u.x*26.,u.y*mix(420.,90.,d)+t*.9))-.5)*a;u.y+=(vn(vec2(u.x*14.+9.,u.y*mix(300.,60.,d)-t*.7))-.5)*a*.8;}}
 vec3 c=mix(tex(u,fA.x),tex(u,fA.y),mA);c*=c;if(ink>0.)mt=2.-2.*mix(textureLod(T,vec3(u,fA.x),0.).a,textureLod(T,vec3(u,fA.y),0.).a,mA);
 float l=dot(c,vec3(.3,.6,.1));return c*(1.+smoothstep(.48,.8,l)*twA*(vn(u*vec2(170.,100.)+vec2(0.,t*.35))-.5));}
void main(){float Z=1.02;vec3 c=film(Z);
 if(ink>0.){float a=letter(q)*clamp(1.-mt,0.,1.);float w=(1.-wA.x-A.w-P.y*.006)/A.y*Z+.5,d=w-q.y;if(d>0.&&wA.x>0.){vec2 e=vec2((vn(vec2(q.x*30.,q.y*160.+t*.9))-.5)*.02,(vn(vec2(q.x*12.,q.y*120.-t*.7))-.5)*.03);c+=vec3(.93,.80,.60)*letter(vec2(q.x,2.*w-q.y)+e*(.3+d*4.))*.05*exp(-d*3.)*clamp(1.-mt,0.,1.)*ink;}c=mix(c,vec3(.925,.880,.795),a*ink);}
 vec2 v=q-.5;c*=1.-dot(v,v)*.30;
 float g=h21(gl_FragCoord.xy+fract(t*7.13)*731.)+h21(gl_FragCoord.yx+fract(t*5.71)*517.)-1.;c=sqrt(max(c,0.));c+=g*(.010+.016*(1.-c.g));o=vec4(c,1.);}`;

const river = async () => {
  const cv = $('#town'), gl = cv.getContext('webgl2', { alpha: false, antialias: false, powerPreference: 'high-performance' }), [all, kind] = await Promise.all([film, speaks()]); if (!gl || !all || !kind) return null;
  const sh = (k, s) => { const x = gl.createShader(k); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(x)); return x; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); gl.useProgram(pr); const U = new Proxy({}, { get: (o, k) => (k in o ? o[k] : (o[k] = gl.getUniformLocation(pr, k))) });
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(pr, 0, 'p'); gl.vertexAttribPointer(gl.getAttribLocation(pr, 'p'), 2, gl.FLOAT, false, 0, 0); gl.enableVertexAttribArray(gl.getAttribLocation(pr, 'p')); gl.uniform1i(U.T, 0); gl.uniform1i(U.X, 3); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
  let r = null, slots, tex, clock = 0; const SLOTS = 8;
  const mount = (name) => {
    if (r?.dir === name) return; const set = all[name]; r = new Reel(name, set.reels.river, kind, all.g, set.w, set.h); slots = Array.from({ length: SLOTS }, () => ({ i: -1, used: 0 })); r.load();
    gl.activeTexture(gl.TEXTURE0); gl.deleteTexture(tex); tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D_ARRAY, tex); gl.texStorage3D(gl.TEXTURE_2D_ARRAY, 1, gl.RGBA8, r.w, r.h, SLOTS); for (const [a, b] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D_ARRAY, a, b);
  };
  // кадр → шар текстури
  const layer = (i) => { let s = slots.findIndex((x) => x.i === i); if (s < 0) { s = slots.reduce((m, x, j) => (x.used < slots[m].used ? j : m), 0); gl.activeTexture(gl.TEXTURE0); gl.texSubImage3D(gl.TEXTURE_2D_ARRAY, 0, 0, 0, s, r.w, r.h, 1, gl.RGBA, gl.UNSIGNED_BYTE, r.bmp[i]); slots[s].i = i; } slots[s].used = ++clock; return s; };

  // ── назва міста стоїть за чаплею: літери малює шейдер ──
  const h1 = $('h1'), ink = { a: 1, tex: gl.createTexture(), ok: false }; const write = () => {
    if (!h1.getClientRects().length) return; const b = h1.getBoundingClientRect(), top = h1.closest('.pin').getBoundingClientRect().top, k = cv.width / cv.clientWidth, pad = 14, W = Math.ceil((b.width + pad * 2) * k), H = Math.ceil((b.height + pad * 2) * k), c = document.createElement('canvas'), s = getComputedStyle(h1); c.width = W; c.height = H; const g = c.getContext('2d', { willReadFrequently: true }); g.scale(k, k); g.font = `${s.fontWeight} ${s.fontSize} ${s.fontFamily}`; g.fillStyle = '#fff'; g.textBaseline = 'alphabetic';
    const up = g.measureText('x').fontBoundingBoxAscent, walk = document.createTreeWalker(h1, NodeFilter.SHOW_TEXT), e = document.createRange(); while (walk.nextNode()) { const n = walk.currentNode; for (let i = 0; i < n.length; i++) { e.setStart(n, i); e.setEnd(n, i + 1); const q = e.getClientRects()[0]; if (q && n.data[i].trim()) g.fillText(n.data[i], q.left - b.left + pad, q.top - b.top + pad + up); } }
    gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D, ink.tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, W, H, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(g.getImageData(0, 0, W, H).data.buffer)); for (const [a, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, a, v);
    gl.uniform4f(U.xr, (b.left - pad) / cv.clientWidth, (b.top - top - pad) / cv.clientHeight, W / k / cv.clientWidth, H / k / cv.clientHeight); ink.ok = true; wake();
  }; document.fonts.load('500 40px Manrope', 'Кa').then(() => { ink.go = true; write(); });
  let ease = 1, heavy = 0; const fit = () => { mount(slim.matches ? 'tall' : 'wide'); const k = Math.min(devicePixelRatio || 1, 2, Math.max(.9, Math.sqrt(4e6 / (cv.clientWidth * cv.clientHeight)))) * ease, w = Math.round(cv.clientWidth * k), h = Math.round(cv.clientHeight * k); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } if (ink.go) { const b = h1.getBoundingClientRect(), key = `${w} ${h} ${b.width} ${b.height}`; if (ink.key !== key) { ink.key = key; write(); } } };

  const wait = new Map(); let ticket = 0; const crew = Array.from({ length: 2 }, () => { const w = new Worker(`/irpin/film-decode.js?v=${V}`); w.load = 0; w.onmessage = ({ data: x }) => { const f = wait.get(x.id); if (x.i === undefined) { wait.delete(x.id); w.load--; } f?.(x); wake(); }; w.onerror = () => { dead = true; quit(); }; return w; }); let dead = false;
  const send = (m, hear) => { const id = ++ticket, w = crew.reduce((a, b) => (b.load < a.load ? b : a)); w.load++; wait.set(id, hear); w.postMessage({ ...m, id }, [m.film.buf.buffer]); };
  // група кадрів: розпаковуються всі, віддаються лише потрібні
  const unpack = (g, ok = () => true) => {
    const q = r.groups[g], own = r; if (!q || r.open.has(g) || r.got < q.to || crew.every((w) => w.load)) return; const want = []; for (let i = g * r.G; i < Math.min(r.n, (g + 1) * r.G); i++) if (!r.bmp[i] && ok(i)) want.push(i); if (!want.length) return;
    r.open.add(g); const buf = r.buf.slice(q.from, q.to), v = (chunks, desc, codec, name) => ({ chunks, desc, codec, name, key: r.dir, buf, w: r.w, h: r.h });
    send({ film: v(q.film, r.desc, r.codec, 'f'), matte: q.matte && v(q.matte, r.veil, r.mc, 'm'), want, w: r.w, h: r.h }, (x) => { if (x.i !== undefined) own.bmp[x.i] = x.d; else { own.open.delete(g); if (!x.done && (own.bad = (own.bad || 0) + 1) > 4) { dead = true; quit(); } } });
  };
  const want = (x, lead, pace) => {
    const c = Math.round(x), at = (i) => Math.floor(clamp(i, 0, r.n - 1) / r.G), k = clamp(Math.round(pace / 40), 1, 4), far = clamp(Math.round(pace * .35), 4, r.G * 2), ok = (i) => i === c || i % k === 0 || i === r.n - 1;
    unpack(at(c), ok); for (let d = Math.min(far, r.G); d <= far; d += r.G) unpack(at(c + d * lead), ok); unpack(at(c + far * lead), ok); unpack(at(c - 2 * lead), ok);
    r.bmp.forEach((b, i) => { if (b && i && (i < at(c - far) * r.G || i >= (at(c + far) + 1) * r.G)) r.bmp[i] = undefined; });
  };
  let was = 0, lead = 1, pace = 0, still = 0, shown = 0, px = 0, py = 0;
  cv.addEventListener('webglcontextlost', () => { dead = true; quit(); });
  const draw = (p, dt, raw, time, on) => {
    if (dead) return; if (shown > 90 && raw < .2) { heavy = mix(heavy, raw, .02); if (heavy > .024 && ease > .75) { ease *= .85; heavy = 0; fit(); } }
    const x = p * (r.n - 1); if (Math.abs(x - was) > .001) lead = x > was ? 1 : -1; pace = mix(pace, dt ? Math.abs(x - was) / dt : 0, .3); still = clamp(still + dt * (Math.abs(x - was) < .0008 ? 1.8 : -6), 0, 1); was = x; want(x, lead, pace);
    const y = still === 1 ? Math.round(x) : mix(x, Math.round(x), step(0, 1, still)), i = Math.floor(y), a = r.near(i); if (a < 0) return; const b = r.bmp[i + 1] && a === i ? i + 1 : a;
    const as = r.w / r.h, W = cv.clientWidth / cv.clientHeight, m = W > as ? [1, as / W] : [W / as, 1]; px = mix(px, gaze[0], 1 - Math.exp(-dt * 2.5)); py = mix(py, gaze[1], 1 - Math.exp(-dt * 2.5));
    gl.uniform4f(U.A, m[0], m[1], m[0] / 2 + (1 - m[0]) * (r.fx ?? .5), .5 + (r.dy || 0)); gl.uniform2f(U.fA, layer(a), layer(b)); gl.uniform1f(U.mA, b === a ? 0 : step(.2, .8, y - i)); gl.uniform1f(U.twA, r.tw || 0); gl.uniform2f(U.wA, r.water ? mix(r.water[0], r.water[1], y / (r.n - 1)) : 0, r.wave ?? .012); gl.uniform1f(U.t, time % 900); gl.uniform2f(U.P, px, -py);
    ink.a = mix(ink.a, +on, 1 - Math.exp(-dt * 9)); gl.uniform1f(U.ink, ink.on && ink.a > .004 ? ink.a : 0); gl.viewport(0, 0, cv.width, cv.height); gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (++shown === 2) root.classList.add('live'); if (shown > 2 && ink.ok && !ink.on) { ink.on = true; root.classList.add('inked'); }
  };
  // зі сцени пішли - лишається перший кадр
  return { fit, draw, rest: () => { if (r) r.bmp.forEach((b, i) => { if (b && i) r.bmp[i] = undefined; }); }, get off() { return dead; } };
};

// ── решта сцен - рисунки: шари SVG, які рухає прокрутка, а світло вмикається саме ──
root.classList.add('reel', 'cold');
const scenes = [...document.querySelectorAll('[data-shot]')].map((el) => { const art = $('.art', el); return { el, name: el.dataset.shot, say: $('.say', el), tabs: [...el.querySelectorAll('.tabs li,.facts li')], art, sheet: art && $('.sheet', art), L: art ? Object.fromEntries([...art.querySelectorAll('[data-l]')].map((x) => [x.dataset.l, x])) : {}, g: 0 }; });
scenes.forEach((s, i) => { s.prev = scenes[i - 1]; s.next = scenes[i + 1]; s.meets = !!s.prev; s.g = s.meets ? 0 : 1; });
// шари складає draw.js; якщо браузер такого не вміє, лишаються звичайні картинки
let pen = null; try { if (self.OffscreenCanvas && new OffscreenCanvas(1, 1).getContext('2d')?.fill && self.Path2D) pen = new Worker(`/irpin/draw.js?v=${V}`); } catch {}
const plain = () => { pen = null; root.classList.add('plain'); for (const s of scenes) for (const q of s.ink) { if (q.part?.[0]) q.el.remove(); else { q.el.replaceWith(q.pic); if (!q.rooms) s.L[q.k] = q.pic; } s.P = null; s.ready = 0; } wake(); };
// вогні (data-in) діляться за чергою, поверхи (data-in=open) - на стіни, зачинене й відчинене
for (const s of scenes) { s.ink = []; if (pen && s.art) for (const [k, p] of Object.entries(s.L)) if (p.tagName === 'PICTURE') { const rooms = p.dataset.in === 'open', n = p.hasAttribute('data-in') ? 3 : 1, E = Array.from({ length: n }, (_, i) => { const el = document.createElement('canvas'); el.className = rooms ? `l drawn${i === 1 ? ' shut' : ''}` : `${p.className} drawn`; if (n > 1 && !rooms) el.style.setProperty('--i', i); s.ink.push({ k, el, pic: p, rooms, part: n > 1 && [i, n, rooms] }); return el; }); if (rooms) { const d = document.createElement('div'); d.className = p.className; d.append(...E); p.replaceWith(d); s.L[k] = d; } else { p.replaceWith(...E); s.L[k] = E[0]; } } }
const jobs = new Map(), done = []; let job = 0; if (pen) {
  // готові шари стають на місце по одному за кадр: прокрутка цього не відчуває
  const next = () => { hang(done.shift()); if (done.length) requestAnimationFrame(next); };
  pen.onerror = plain; pen.onmessage = ({ data: x }) => { if (done.push(x) === 1) requestAnimationFrame(next); };
  const hang = (x) => {
    const { q, key, box, W, H } = jobs.get(x.id); jobs.delete(x.id); if (q.key !== key || x.gone) return x.pic?.close();
    if (!x.pic) { q.key = ''; if ((q.bad = (q.bad || 0) + 1) < 3) setTimeout(() => { scenes.forEach((s) => { if (s.ink.includes(q)) s.ready = 0; }); wake(); }, 900); return; }
    q.el.width = x.pic.width; q.el.height = x.pic.height; (q.cx ||= q.el.getContext('bitmaprenderer')).transferFromImageBitmap(x.pic); Object.assign(q.el.style, { left: `${box[0] / W * 100}%`, top: `${box[1] / H * 100}%`, width: `${box[2] / W * 100}%`, height: `${box[3] / H * 100}%` }); set(q.el, true, 'in');
  };
}
const paint = (s, kind) => { const [W, H] = kind === 'tall' ? [3600, 7400] : [9600, 5400], k = Math.min(s.w * Math.min(devicePixelRatio || 1, 3), kind === 'tall' ? (s.w > 600 ? 2048 : 1500) : 3840) / W; for (const q of s.ink) { const n = `${s.name}-${kind}-${q.k}`, key = `${n} ${k.toFixed(3)}`, box = boxes[n]; if (q.key === key || !box) continue; if (q.job && jobs.has(q.job)) pen.postMessage({ drop: q.job }); q.key = key; jobs.set(q.job = ++job, { q, key, box, W, H }); pen.postMessage({ id: job, url: `/irpin/art/${n}.svg?v=${V}`, box, k, part: q.part }); } };
// далекі сцени не тримають пам'яті
const clear = (s) => { s.ready = 0; for (const q of s.ink) if (q.key) { if (jobs.has(q.job)) pen.postMessage({ drop: q.job }); q.key = ''; set(q.el, false, 'in'); if (q.cx) q.el.width = q.el.height = 1; } };
const draft = (s) => { const kind = tall.matches ? 'tall' : 'wide'; if (s.art && pen) paint(s, kind); s.art?.querySelectorAll('img[loading]').forEach((x) => { x.removeAttribute('loading'); let n = 0; const again = () => { if (n++ < 3) setTimeout(() => { x.src = x.src; }, n * 900); }; x.addEventListener('error', again); if (x.complete && !x.naturalWidth && x.currentSrc) again(); }); };
// частки рисунка й градуси: хто куди їде, поки сцена на екрані
const FAN = { wide: [[-.205, -.05, -14], [.205, -.10, 12], [-.20, .16, 10], [.20, .13, -11]], tall: [[-.66, -.06, -17], [.68, -.05, 15], [-.68, .03, 13], [.66, .05, -16]] };
const MOVE = {
  bridge: (P) => ({ train: [mix(-.80, .24, P), 0] }),
  walk: (P) => ({ rider: [mix(-.11, .05, P), 0], front: [mix(.012, -.012, P), 0] }),
  // телефон веде камеру вздовж фасаду, від вікна до вікна
  writers: (P) => { const x = tall.matches ? 1.5556 - .7778 * (step(.33, .47, P) + step(.57, .71, P)) : 0; return tall.matches ? { wall: [x, 0], w0: [x, 0], w1: [x, 0], w2: [x, 0], front: [x * .12, 0] } : { front: [mix(.012, -.012, P), 0] }; },
  floors: (P) => { const k = step(.16, .62, P), h = tall.matches ? .6 : 1; return { two: [0, -.052 * k * h], top: [0, -.108 * k * h] }; },
  hall: (P) => ({ front: [mix(.014, -.014, P), 0] }),
  power: (P) => ({ front: [mix(.012, -.012, P), 0] }),
  // картки збираються в телефон по одній
  wallet: (P) => { const m = { ring: [0, 0, P * 16], gold: [0, 0, P * 16] }; FAN[tall.matches ? 'tall' : 'wide'].forEach(([a, b, t], i) => { const k = 1 - step(.13 + i * .15, .33 + i * .15, P); m[`c${i}`] = [a * k, b * k, t * k]; }); return m; },
  room: (P) => ({ train: [.62 * (1 - clamp(P / .62)) ** 2 + .02, 0], front: [mix(.01, -.01, P), 0] }),
};
// за мишею ближче зсувається більше за далеке
const DEPTH = { bridge: { front: 1 }, walk: { front: 1, rider: .25 }, writers: { front: 1 }, hall: { front: .5 }, power: { front: .7 }, phone: { base: -.9, light: -.9 }, wallet: { ring: -.7, gold: -.7, c0: .15, c1: .2, c2: .25, c3: .3 }, room: { front: 1 } };
const shift = (s, P) => { const m = MOVE[s.name]?.(P) || {}, d = DEPTH[s.name] || {}; for (const k in s.L) { if (!m[k] && !d[k]) continue; const [a, b, t] = m[k] || [0, 0], e = s.L[k], z = (d[k] || 0) * .0055; e.style.transform = `translate3d(${((a - look[0] * z) * s.w).toFixed(2)}px,${(b * s.h - look[1] * z * .6 * s.w).toFixed(2)}px,0)${t && e.tagName === 'CANVAS' ? ` rotate(${t.toFixed(2)}deg)` : ''}`; } };
// звідки в сцені починається світло: [x, y, сила] у частках рисунка
const SOURCE = {
  wide: { bridge: [[.69, .37, 1]], walk: [[.508, .375, 1], [.95, .235, .8], [.82, .46, .5]], writers: [[.455, .58, 1]], floors: [[.6, .86, 1], [.82, .78, .8]], hall: [[.66, .6, 1], [.17, .4, .5]], power: [[.195, .215, .8], [.7, .8, 1]], shelter: [[.79, .07, .8], [.6, .6, .7], [.18, .85, .6]], phone: [[.74, .5, 1], [.345, .18, .5]], wallet: [[.7, .474, 1]], room: [[.5, .77, 1], [.19, .5, .6], [.625, .57, .8]] },
  tall: { bridge: [[.6, .25, 1]], walk: [[.515, .38, 1]], writers: [[.5, .42, 1]], floors: [[.5, .48, 1]], hall: [[.5, .33, 1]], power: [[.18, .125, .7], [.5, .5, 1]], shelter: [[.78, .055, .8], [.5, .4, 1]], phone: [[.52, .3, 1]], wallet: [[.5, .305, 1]], room: [[.45, .5, 1], [.27, .07, .5]] },
};
// темрява відступає від джерела; полотно дрібне, його розтягує браузер
const dusk = (s) => {
  const on = s.meets && s.g > 0 && s.g < 1 && !calm; if (!on) { if (s.veil?.$on) set(s.veil, false); return; } const c = s.veil ||= s.art.appendChild(Object.assign(document.createElement('canvas'), { className: 'veil' })), W = s.art.clientWidth, H = s.art.clientHeight, k = 120 / Math.max(W, H), w = Math.round(W * k), h = Math.round(H * k); set(c, true); if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
  const g = s.vg ||= c.getContext('2d'), e = clamp((s.g - .16) / .84), R = Math.hypot(W, H) * k * (.08 * step(0, .12, e) + 1.75 * e ** 2); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.clearRect(0, 0, w, h); g.fillStyle = '#07100f'; g.fillRect(0, 0, w, h); if (e <= 0) return;
  for (const pass of ['destination-out', 'source-atop']) for (const [x, y, z] of SOURCE[tall.matches ? 'tall' : 'wide'][s.name]) { const X = (s.x + x * s.w) * k, Y = (s.y + y * s.h) * k, q = g.createRadialGradient(X, Y, 0, X, Y, R * z + .1); g.globalCompositeOperation = pass; for (const [a, b] of pass === 'destination-out' ? [[0, 1], [.28, .95], [.5, .7], [.74, .28], [1, 0]] : [[0, 0], [.42, .36], [1, 0]]) q.addColorStop(a, pass === 'destination-out' ? `rgba(0,0,0,${b})` : `rgba(168,98,34,${b})`); g.globalAlpha = pass === 'destination-out' ? 1 : 1 - e; g.fillStyle = q; g.fillRect(0, 0, w, h); }
  if (e > .8) { g.globalCompositeOperation = 'destination-out'; g.globalAlpha = step(.8, 1, e); g.fillStyle = '#000'; g.fillRect(0, 0, w, h); }
};
let boxes = null, vh = 0, y = scrollY, time = 0, last = 0, fresh = true, raf = 0, rest = 1, aim = null, reel = null, shelters = null, cams = null, rails = null, lamp = null; const gaze = [0, 0], look = [0, 0];
film.then((x) => { shelters = x?.shelters; cams = x?.cam; rails = x?.rail; boxes = x?.box; if (!boxes && pen) plain(); wake(); });
const measure = () => { fresh = true;
  vh = scenes[0].el.firstElementChild.offsetHeight || innerHeight; for (const s of scenes) { const r = s.el.getBoundingClientRect(); s.a = r.top + scrollY; s.end = s.a + r.height; s.b = Math.max(s.a, s.end - vh); if (s.sheet) { s.w = s.sheet.offsetWidth; s.h = s.sheet.offsetHeight; s.x = s.sheet.offsetLeft; s.y = s.sheet.offsetTop; } }
  // сусідні сцени накладаються: одна ще стоїть, друга вже проступає
  for (const s of scenes) if (s.meets && s.a < s.prev.b) [s.prev.b, s.a] = [s.a, s.prev.b]; for (const s of scenes) { s.in = s.meets ? s.prev.b : s.a; s.out = s.next ? s.next.a : s.b; } stake(); reel?.fit(); wake();
};
const wake = () => { if (!raf && vh) raf = requestAnimationFrame(loop); };

// ── зупинки: один рух колеса чи пальця - одна готова картина, а збоку видно, котра вона ──
// де сцена стоїть: частка її власного руху, на якій картина вже склалася
const STAND = { river: 0, bridge: .66, walk: .6, writers: .72, floors: .7, hall: .55, power: .55, shelter: .6, phone: .5, wallet: .82, room: .75 };
const fixed = (tag, props, label) => { const e = document.body.appendChild(Object.assign(document.createElement(tag), props)); if (label) e.setAttribute('aria-label', label); return e; };
const pegs = fixed('div', { className: 'stops' }), rail = fixed('nav', { className: 'rail' }, uk ? 'Розділи' : 'Chapters'), down = fixed('button', { type: 'button', className: 'down', innerHTML: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 9 7 7 7-7"/></svg>' }, uk ? 'Далі' : 'Next');
pegs.setAttribute('aria-hidden', 'true'); rail.innerHTML = scenes.map((s) => `<button type="button"><span>${s.el.dataset.name}</span><i></i></button>`).join('');
const touch = matchMedia('(pointer:coarse)').matches; let halts = [], here = -1, arrived = false, tween = 0, bound = 0, said = 0;
const first = (i) => halts.find((h) => h[1] === i)?.[0] ?? 0;
// до зупинки їдемо плавно: на телефоні це робить сам браузер, на комп'ютері - ми
const halt = () => { cancelAnimationFrame(tween); tween = 0; }, go = (to) => {
  halt(); const from = scrollY, d = to - from; if (calm || Math.abs(d) > innerHeight * 2.4) return scrollTo({ top: to, behavior: 'instant' }); if (touch) return scrollTo({ top: to, behavior: 'smooth' });
  const len = clamp(380 + Math.abs(d) * .36, 450, 900); let start = 0; bound = to;
  const run = (now) => { start ||= now; const t = clamp((now - start) / len); scrollTo({ top: from + d * (t < .5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2), behavior: 'instant' }); tween = t < 1 ? requestAnimationFrame(run) : 0; }; tween = requestAnimationFrame(run);
};
const move = (dir) => { const from = tween ? bound : scrollY, next = dir > 0 ? halts.find(([at]) => at > from + 8) : [...halts].reverse().find(([at]) => at < from - 8); if (next) go(next[0]); };
const spot = () => {
  const i = halts.reduce((k, [at, s]) => (at <= scrollY + innerHeight * .3 ? s : k), 0); down.hidden = i === scenes.length - 1 || (touch && i > 0); if (i === here) return; here = i;
  rail.classList.add('now'); clearTimeout(said); said = setTimeout(() => rail.classList.remove('now'), 1800);
  [...rail.children].forEach((b, k) => { b.classList.toggle('past', k < i); if (k === i) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); });
};
const stake = () => {
  const end = root.scrollHeight - innerHeight; halts = [];
  scenes.forEach((s, i) => {
    const along = (p) => s.in + p * (s.out - s.in), turns = s.tabs.length > 1 && s.tabs[0].offsetTop === s.tabs[1].offsetTop;
    // підписи, що змінюють один одного, і вікна письменників на телефоні - кожне своя зупинка
    const at = turns ? s.tabs.map((_, k) => s.a + (k + .5) / s.tabs.length * (s.b - s.a)) : s.name === 'writers' && tall.matches ? [.22, .52, .82].map(along) : [along(STAND[s.name] ?? .6)];
    for (const y of at) halts.push([i ? Math.round(clamp(clamp(y, s.a, s.b), 0, end)) : 0, i]);
  });
  if (end - halts[halts.length - 1][0] > 40) halts.push([Math.round(end), scenes.length - 1]);
  while (pegs.children.length < halts.length) pegs.append(document.createElement('i'));
  while (pegs.children.length > halts.length) pegs.lastChild.remove();
  halts.forEach(([at], i) => { const e = pegs.children[i]; if (e.style.top !== `${at}px`) e.style.top = `${at}px`; });
  if (touch && !calm) root.classList.add('snaps');
  if (!arrived) { arrived = true; const i = scenes.findIndex((s) => s.el.id && `#${s.el.id}` === location.hash); if (i > 0) { const jump = () => scrollTo({ top: first(i), behavior: 'instant' }); jump(); addEventListener('load', () => setTimeout(jump, 60), { once: true }); } }
  here = -1; spot();
};
[...rail.children].forEach((b, i) => b.addEventListener('click', () => go(first(i))));
down.addEventListener('click', () => move(1));
document.addEventListener('click', (e) => { const a = e.target.closest('a[href^="#"]'), i = a ? scenes.findIndex((s) => `#${s.el.id}` === a.getAttribute('href')) : -1; if (i > 0) { e.preventDefault(); go(first(i)); history.replaceState(null, '', a.getAttribute('href')); } });
addEventListener('scroll', spot, { passive: true }); addEventListener('pointerdown', halt, { passive: true });
// клавіші й колесо: один поштовх - одна зупинка
addEventListener('keydown', (e) => {
  if (e.altKey || e.ctrlKey || e.metaKey || e.target.closest?.('input,textarea,select') || (e.key === ' ' && e.target.closest?.('a,button'))) return;
  const dir = e.key === 'ArrowDown' || e.key === 'PageDown' || (e.key === ' ' && !e.shiftKey) ? 1 : e.key === 'ArrowUp' || e.key === 'PageUp' || e.key === ' ' ? -1 : 0; if (dir && !calm) { e.preventDefault(); move(dir); }
});
if (!touch && !calm) {
  let at = 0, armed = true, way = 0, pushed = 0, peak = 0, low = 0;
  addEventListener('wheel', (e) => {
    if (e.ctrlKey || e.shiftKey || !e.deltaY || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return; e.preventDefault();
    const now = e.timeStamp, size = Math.abs(e.deltaY) * (e.deltaMode ? 40 : 1), dir = Math.sign(e.deltaY); if (now - at > 180 || (way && dir !== way)) armed = true; at = now;
    // інерція тачпада - довгий спадний хвіст: новий поштовх - це коли після спаду рух знову росте, або колесо крутять далі
    if (!armed) { peak = Math.max(peak, size); if (size < peak * .4) low = Math.min(low, size); armed = now - pushed > 350 && (size > low * 2.5 + 8 || (now - pushed > 850 && size >= peak * .9)); }
    if (!armed || size < 4) return; armed = false; way = dir; pushed = now; peak = size; low = Infinity; move(dir);
  }, { passive: false });
}
addEventListener('scroll', () => wake(), { passive: true }); addEventListener('resize', measure);
addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { gaze[0] = e.clientX / innerWidth * 2 - 1; gaze[1] = e.clientY / innerHeight * 2 - 1; aim = [e.clientX, e.clientY]; wake(); } }, { passive: true });
addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse' && !e.target.closest('a,button')) { aim = [e.clientX, e.clientY]; wake(); } }, { passive: true });
const tags = $('#tags'), wire = $('path', tags), near = $('.near', tags), put = (el, at, dx = 0, dy = 0) => { const w = el.offsetWidth, x = clamp(at[0] + dx, 16, innerWidth - w - 16); el.style.transform = `translate(${x}px,${at[1] + dy}px)`; }, set = (el, on, k = 'on') => { if (el['$' + k] !== on) { el['$' + k] = on; el.classList.toggle(k, on); } };

// вікна письменників світяться по черзі, і кожне називає свого господаря
const names = (s, P) => { const at = tall.matches ? [.12, .42, .66] : [.12, .36, .58]; s.who ||= L.who.map((n) => { const w = [...head('writers').querySelectorAll('.w>span')].find((e) => e.textContent.includes(n)); if (!w) return null; w.innerHTML = w.innerHTML.replace(n, `<i>${n}</i>`); return $('i', w); }); at.forEach((a, i) => { const on = P > a; set(s.L[`w${i}`], on); if (s.who[i]) set(s.who[i], on); }); };
if (!calm && matchMedia('(hover:hover) and (pointer:fine)').matches) { lamp = document.createElement('div'); lamp.className = 'lamp'; }

// найближче укриття: точка на рисунку → місце в місті → найближчий вогник
const closest = (s) => {
  const c = cams?.[tall.matches ? 'tall' : 'wide'], on = c && shelters && s.g > .9 && y > s.a - vh * .15 && y < s.b + vh * .12; if (!on) { set(near, false); set(wire.parentNode, false); return; }
  const sig = `${aim} ${s.w} ${s.x}`; if (near.$on !== undefined && near.sig === sig && near.$on) return; near.sig = sig; const m = aim || (tall.matches ? [innerWidth * .56, innerHeight * .34] : [innerWidth * .62, innerHeight * .58]), u = ((m[0] - s.x) / s.w - c.cx) / c.k, v = (c.cy - (m[1] - s.y) / s.h) / (c.k * c.a), d = [0, 1, 2].map((k) => c.f[k] + c.r[k] * u + c.u[k] * v), g = d[2] < -.02 ? [c.e[0] - d[0] * c.e[2] / d[2], c.e[1] - d[1] * c.e[2] / d[2]] : null; let best = null, bd = 1e9; if (g) for (const q of shelters) { const l = Math.hypot(q[0] - g[0], q[1] - g[1]); if (l < bd) bd = l, best = q; }
  const ok = !!best && bd < 1800; if (ok) {
    const q = [best[0] - c.e[0], best[1] - c.e[1], 66 - c.e[2]], dot = (a) => q[0] * a[0] + q[1] * a[1] + q[2] * a[2], z = dot(c.f), G = [s.x + (c.cx + dot(c.r) / z * c.k) * s.w, s.y + (c.cy - dot(c.u) / z * c.k * c.a) * s.h];
    wire.setAttribute('d', `M${m[0].toFixed(1)} ${m[1].toFixed(1)}L${G[0].toFixed(1)} ${G[1].toFixed(1)}`); title(head('shelter'), L.shelter.replace('{x}', val(`${Math.max(10, Math.round(bd / 10) * 10)} ${L.metre}`))); const name = best[uk ? 2 : 3]; if (near.name !== name) $('b', near).textContent = near.name = name; const w = near.offsetWidth, left = m[0] > G[0] && G[0] - w > 32;
    if (tall.matches || (G[0] + w + 32 > innerWidth && !left)) put(near, G, -w / 2, m[1] > G[1] ? -near.offsetHeight - 18 : 18); else { near.style.textAlign = left ? 'right' : ''; put(near, G, left ? -w - 18 : 18, m[1] > G[1] ? 6 - near.offsetHeight : -6); }
  } set(near, ok); set(wire.parentNode, ok);
};

// містом їде електричка: сім вогників справжньою колією
const train = (s, dt) => {
  const way = rails?.[tall.matches ? 'tall' : 'wide']; if (!way) return; const box = s.cars ||= $('.sheet', s.art).appendChild(Object.assign(document.createElement('div'), { className: 'cars', innerHTML: '<i></i>'.repeat(7) })), n = way.length - 1; s.run = (s.run ?? way.length * .38) + dt * 4.2; if (s.run > n + 24) s.run = -4;
  [...box.children].forEach((e, i) => { const q = s.run - i * .75, a = Math.floor(q); if (q < 0 || q >= n) { set(e, false); return; } const [x0, y0, z0] = way[a], [x1, y1, z1] = way[a + 1], f = q - a; set(e, true); e.style.transform = `translate3d(${(mix(x0, x1, f) * s.w).toFixed(1)}px,${(mix(y0, y1, f) * s.h).toFixed(1)}px,0) scale(${(mix(z0, z1, f) * s.w / 1920 * (i ? .8 : 1.15)).toFixed(3)})`; });
};
// узимку за вікном і над станцією сніжить; плитка снігу рухається сама
const SNOW = ['writers', 'power', 'phone', 'room'], winter = !calm && !thrift && [11, 0, 1].includes(new Date().getMonth());
const flakes = (n, z) => `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" fill="#ede2cf">${Array.from({ length: n }, () => `<circle cx="${(6 + Math.random() * 468).toFixed(1)}" cy="${(6 + Math.random() * 468).toFixed(1)}" r="${(z * (.5 + Math.random() * .7)).toFixed(2)}" opacity="${(.35 + Math.random() * .6).toFixed(2)}"/>`).join('')}</svg>`)}")`, drift = winter && [[30, 1.1, 30], [13, 1.9, 19]].map(([n, z, t]) => `background-image:${flakes(n, z)};animation-duration:${t}s`);
const snow = (s) => { s.snow = document.createElement('div'); s.snow.className = 'snow'; for (const css of drift) { const e = document.createElement('i'); e.style.cssText = css; s.snow.append(e); } s.name === 'phone' ? s.sheet.insertBefore(s.snow, s.L.front) : s.art.insertBefore(s.snow, s.sheet.nextSibling); };

const loop = (now) => {
  raf = 0; const leap = fresh || calm || Math.abs(scrollY - y) > vh * 1.6, raw = last ? Math.max(0, (now - last) / 1000) : 1 / 60, dt = Math.min(.05, raw); last = now; time += dt; fresh = false; rest = y === scrollY ? rest + dt : 0;
  // далекий стрибок по меню показує сцену одразу, а не промотує всі дорогою
  y = leap ? scrollY : mix(y, scrollY, 1 - Math.exp(-dt * 15)); if (Math.abs(scrollY - y) < .3) y = scrollY; let busy = y !== scrollY || rest < .14; if (!calm) { const k = 1 - Math.exp(-dt * 4); look[0] = mix(look[0], gaze[0], k); look[1] = mix(look[1], gaze[1], k); if (Math.abs(look[0] - gaze[0]) + Math.abs(look[1] - gaze[1]) > .004) busy = true; }
  const calmed = rest > .12, cut = (s) => clamp((y - s.prev.b) / (s.a - s.prev.b || 1)); let now2 = 0;
  // зупинилися посеред переходу - він доходить до кінця сам
  for (const s of scenes) if (s.meets) { const c = cut(s), goal = calmed || leap ? +(c > .5) : step(.12, .88, c); s.g = leap || Math.abs(goal - s.g) < .003 ? goal : mix(s.g, goal, 1 - Math.exp(-dt * (calmed ? 5 : 26))); if (s.g !== goal) busy = true; }
  scenes.forEach((s, i) => {
    if (y >= s.in) now2 = i; const over = s.next?.meets ? s.next.g : 0, vis = y + vh * 2.4 > s.in && over < 1 && y < s.end; // заздалегідь: браузер домальовує сцену, поки вона ще під екраном
   
    if (s.say) set(s.say, y < s.end && (s.meets ? cut(s) > (calmed ? .5 : .56) : y > s.a - vh * .5) && (!s.next?.meets || cut(s.next) <= (calmed ? .5 : .36)));
    if (!s.art) return; set(s.art, vis, 'seen'); if (!vis) { set(s.art, false, 'lit'); if (s.name === 'shelter') { set(near, false); set(wire.parentNode, false); } return; } const o = s.g.toFixed(4); if (s.o !== o) { s.o = o; s.art.style.opacity = Math.max(.001, step(0, .4, s.g)).toFixed(3); s.sheet.style.opacity = Math.max(.001, step(.1, .45, s.g)).toFixed(3); dusk(s); } // стара сцена гасне, нова проступає від свого світла
    if (s.g > .34 && !s.art.$lit) { set(s.art, true, 'lit'); if (winter && !s.snow && SNOW.includes(s.name)) snow(s); }
    const P = calm ? .7 : clamp((y - s.in) / (s.out - s.in)), K = `${P} ${s.w} ${look[0].toFixed(3)} ${look[1].toFixed(3)}`; if (s.K !== K) { s.K = K; shift(s, P); if (s.name === 'floors') set(s.art, P > .6, 'only'); if (s.name === 'wallet') set(s.art, P > .74, 'shut'); if (s.name === 'writers') names(s, P); }
    if (s.tabs.length) { const k = y < s.a ? 0 : Math.min(s.tabs.length - 1, Math.floor(clamp((y - s.a) / (s.b - s.a + 1)) * s.tabs.length)); if (s.k !== k) { s.k = k; s.tabs.forEach((e, j) => set(e, j === k)); const q = $('.screen', s.art); if (q) [...q.children].forEach((e, j) => set(e, j === k)); } }
    if (s.name === 'shelter') { closest(s); if (rails && !calm && s.g > .5) { train(s, dt); busy = true; } }
  });
  // ліхтар під курсором живе в тій сцені, що на екрані
  if (lamp && aim) { const s = scenes[now2]; if (s.art && lamp.parentNode !== s.art) s.art.append(lamp); const k = `${look[0].toFixed(3)} ${look[1].toFixed(3)}`; if (lamp.k !== k) { lamp.k = k; lamp.style.transform = `translate3d(${((look[0] + 1) / 2 * innerWidth).toFixed(1)}px,${((look[1] + 1) / 2 * innerHeight).toFixed(1)}px,0)`; } set(lamp, true); }
  // першою малюється сцена на екрані, далі ті, що поруч
  scenes.map((q, k) => [q, k - now2]).sort((a, b) => Math.abs(a[1] - .1) - Math.abs(b[1] - .1)).forEach(([q, d]) => { if (d < -1 || d > 3) { if (q.ready && q.ink.length) clear(q); return; } const key = `${tall.matches} ${Math.round(q.w / 40)}`; if (d <= (thrift ? 1 : 2) && q.ready !== key && (boxes || !pen)) { q.ready = key; draft(q); } });
  const s = scenes[0], n = scenes[1]; if (reel && !reel.off) { if (n.g < 1) { reel.draw(clamp((y - s.a) / (s.b - s.a || 1)), dt, raw, time, !!s.say.$on); busy = true; reel.awake = true; } else if (reel.awake) { reel.awake = false; reel.rest(); } }
  if (busy) raf = requestAnimationFrame(loop); else last = 0;
};
measure(); loop(performance.now()); requestAnimationFrame(() => requestAnimationFrame(() => root.classList.remove('cold'))); new ResizeObserver(measure).observe(document.body); tall.addEventListener('change', measure);
if (!calm && !thrift) { const go = () => river().then((x) => { reel = x; x?.fit(); wake(); }).catch(quit); document.readyState === 'complete' ? go() : addEventListener('load', go, { once: true }); }
