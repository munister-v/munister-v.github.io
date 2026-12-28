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
let lit = null; const light = (n) => {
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

// ── плівка: стиснуті кадри в пам'яті, розпаковані - лише ті, що поруч ──
const V = new URL(import.meta.url).searchParams.get('v') || 1, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, thrift = navigator.connection?.saveData;
class Reel {
  constructor(dir, n, name) { Object.assign(this, { dir, n, name, blob: Array(n), bmp: Array(n), busy: new Set(), got: 0 }); }
  url(i) { return `/irpin/film/${this.dir}/${this.name}/${String(i).padStart(3, '0')}.avif?v=${V}`; }
  async load(i) { if (this.blob[i] || this.busy.has(i)) return; this.busy.add(i); try { const r = await fetch(this.url(i)); if (r.ok) { this.blob[i] = await r.blob(); this.got++; } } catch { await new Promise((k) => setTimeout(k, 900)); } this.busy.delete(i); }
  // спершу кожен восьмий кадр, потім четвертий - прокрутка плавна ще до кінця завантаження
  order() { const o = [], s = new Set(), add = (i) => { if (!s.has(i)) { s.add(i); o.push(i); } }; add(0); add(this.n - 1); for (const k of [8, 4, 2, 1]) for (let i = 0; i < this.n; i += k) add(i); return o; }
  near(i) { for (let d = 0; d < this.n; d++) { if (this.bmp[i - d]) return i - d; if (this.bmp[i + d]) return i + d; } return -1; }
}
const SCREENS = ['modes', 'services', 'bill', 'map'];
const VS = `#version 300 es
in vec2 p;out vec2 q;void main(){q=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
const FS = `#version 300 es
precision highp float;precision highp sampler2DArray;in vec2 q;out vec4 o;
uniform sampler2DArray T;uniform sampler2D S0,S1;uniform vec4 A,B;uniform vec2 fA,fB,R,P;uniform float twA,twB,mA,mB,cut,t,dim,soft,scr,scrA,scrB,live;uniform mat3 hA,hB;uniform vec2 wA,wB;uniform sampler2D X;uniform vec4 xr;uniform float ink;float mt=0.;
float letter(vec2 s){vec2 v=(vec2(s.x,1.-s.y)-xr.xy)/xr.zw;return v.x<0.||v.y<0.||v.x>1.||v.y>1.?0.:texture(X,v).a;}
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
vec3 tex(vec2 u,float l){return textureLod(T,vec3(clamp(u,.001,.999),l),soft).rgb;}
vec3 phone(vec3 c,vec2 u,mat3 H,float k){if(k<.003)return c;vec3 s=H*vec3(u,1.);vec2 v=s.xy/s.z;vec2 d=abs(v-.5)-vec2(.5,.5);float asp=2.174;vec2 e=vec2(d.x,d.y*asp)+.115;float r=length(max(e,0.))+min(max(e.x,e.y),0.)-.115;float w=fwidth(r)+1e-4,m=smoothstep(w,-w,r+.004);if(m<=0.)return c;vec3 a=mix(texture(S0,v).rgb,texture(S1,v).rgb,scr);return mix(c,a*a*1.02*(k-1.)+c*.22,m);}
vec3 film(vec4 M,vec2 f,float m,vec2 wat,mat3 H,float k,float zoom,float tw){
 vec2 u=(q-.5)/zoom*M.xy+M.zw+P*.006;
 if(wat.x>0.){float y=wat.x-(1.-u.y);y=(1.-u.y)-wat.x;if(y>0.){float d=y/(1.-wat.x),a=wat.y*live*(.25+d);u.x+=(vn(vec2(u.x*26.,u.y*mix(420.,90.,d)+t*.9))-.5)*a;u.y+=(vn(vec2(u.x*14.+9.,u.y*mix(300.,60.,d)-t*.7))-.5)*a*.8;}}
 vec3 c=mix(tex(u,f.x),tex(u,f.y),m);c*=c;if(ink>0.)mt=2.-2.*mix(textureLod(T,vec3(u,f.x),0.).a,textureLod(T,vec3(u,f.y),0.).a,m);
 float l=dot(c,vec3(.3,.6,.1));c*=1.+live*smoothstep(.48,.8,l)*tw*(vn(u*vec2(170.,100.)+vec2(0.,t*.35))-.5);
 return phone(c,vec2(u.x,1.-u.y),H,k);}
void main(){float Z=1.02+.05*cut;vec3 c=film(A,fA,mA,wA,hA,scrA,Z,twA);
 if(ink>0.){float a=letter(q)*clamp(1.-mt,0.,1.);float w=(1.-wA.x-A.w-P.y*.006)/A.y*Z+.5,d=w-q.y;if(d>0.&&wA.x>0.){vec2 e=vec2((vn(vec2(q.x*30.,q.y*160.+t*.9))-.5)*.02,(vn(vec2(q.x*12.,q.y*120.-t*.7))-.5)*.03);c+=vec3(.93,.80,.60)*letter(vec2(q.x,2.*w-q.y)+e*(.3+d*4.))*.05*exp(-d*3.)*clamp(1.-mt,0.,1.)*ink;}c=mix(c,vec3(.925,.880,.795),a*ink);}
 if(cut>0.){vec3 b=film(B,fB,mB,wB,hB,scrB,1.07-.05*cut,twB);float l=pow(dot(b,vec3(.33)),.4),n=vn(q*3.+t*.05)*.25;float k=smoothstep(0.,.45,cut*1.45-(1.-l)*.62-n*.6+ .0);k=mix(k,1.,smoothstep(.86,1.,cut))*smoothstep(0.,.08,cut);c=mix(c*(1.-.35*sin(cut*3.1416)),b,k);}
 vec2 v=q-.5;c*=1.-dot(v,v)*.30;c*=1.-dim;
 float g=h21(gl_FragCoord.xy+fract(t*7.13)*731.)+h21(gl_FragCoord.yx+fract(t*5.71)*517.)-1.;c=sqrt(max(c,0.));c+=g*(.010+.016*(1.-c.g));o=vec4(c,1.);}`;

const start = async () => {
  const cv = $('#town'), gl = cv.getContext('webgl2', { alpha: false, antialias: false, powerPreference: 'high-performance' }); if (!gl) return root.classList.remove('reel');
  const film = await fetch(`/irpin/film/film.json?v=${V}`).then((r) => r.json()).catch(() => null); if (!film) return root.classList.remove('reel');
  const sh = (k, s) => { const x = gl.createShader(k); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(x)); return x; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); gl.useProgram(pr); const U = new Proxy({}, { get: (o, k) => (k in o ? o[k] : (o[k] = gl.getUniformLocation(pr, k))) });
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(pr, 0, 'p'); gl.vertexAttribPointer(gl.getAttribLocation(pr, 'p'), 2, gl.FLOAT, false, 0, 0); gl.enableVertexAttribArray(gl.getAttribLocation(pr, 'p'));

  let set, dir, reels, slots, clock = 0; const SLOTS = 8, DEEP = matchMedia('(max-width:900px)').matches ? 5 : 7;
  const tex = gl.createTexture(), shot = [gl.createTexture(), gl.createTexture()]; gl.uniform1i(U.T, 0); gl.uniform1i(U.S0, 1); gl.uniform1i(U.S1, 2); gl.uniform1i(U.X, 3);
  const mount = (name) => {
    if (dir === name) return; dir = name; set = film[name]; reels = Object.fromEntries(Object.entries(set.reels).map(([k, r]) => [k, Object.assign(new Reel(name, r.n, k), r)])); slots = Array.from({ length: SLOTS }, () => ({ key: '', used: 0 }));
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D_ARRAY, tex); const levels = 6; gl.deleteTexture(tex.live); const x = gl.createTexture(); tex.live = x; gl.bindTexture(gl.TEXTURE_2D_ARRAY, x); gl.texStorage3D(gl.TEXTURE_2D_ARRAY, levels, gl.RGBA8, set.w, set.h, SLOTS); for (const [a, b] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D_ARRAY, a, b);
  };
  // кадр → шар текстури
  const layer = (r, i) => {
    const key = `${r.name}:${i}`; let s = slots.findIndex((x) => x.key === key); if (s < 0) { s = slots.reduce((m, x, j) => (x.used < slots[m].used ? j : m), 0); gl.activeTexture(gl.TEXTURE0); gl.texSubImage3D(gl.TEXTURE_2D_ARRAY, 0, 0, 0, s, set.w, set.h, 1, gl.RGBA, gl.UNSIGNED_BYTE, r.bmp[i]); slots[s].key = key; stale = true; } slots[s].used = ++clock; return s;
  }; let stale = true;
  gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);

  // ── сцени й завантаження ──
  const scenes = [...document.querySelectorAll('[data-shot]')].map((el) => ({ el, name: el.dataset.shot, from: +(el.dataset.from ?? 0), to: +(el.dataset.to ?? 1), flow: el.classList.contains('flow'), say: el.querySelector('.pin .say'), tabs: [...el.querySelectorAll('.tabs li')] })); let vh = 0, narrow = false, end = 1e9, lift = -1, ease = 1, heavy = 0, skip = false, rest = 0, glide = 0, from = 0; const foot = $('footer');
  const h1 = $('h1'), ink = { a: 1, tex: gl.createTexture(), ok: false }; const write = () => {
    if (!h1.getClientRects().length) return; const b = h1.getBoundingClientRect(), top = h1.closest('.pin').getBoundingClientRect().top, k = cv.width / innerWidth, pad = 14, W = Math.ceil((b.width + pad * 2) * k), H = Math.ceil((b.height + pad * 2) * k), c = document.createElement('canvas'), s = getComputedStyle(h1); c.width = W; c.height = H; const g = c.getContext('2d', { willReadFrequently: true }); g.scale(k, k); g.font = `${s.fontWeight} ${s.fontSize} ${s.fontFamily}`; g.fillStyle = '#fff'; g.textBaseline = 'alphabetic';
    const up = g.measureText('x').fontBoundingBoxAscent, walk = document.createTreeWalker(h1, NodeFilter.SHOW_TEXT), r = document.createRange(); while (walk.nextNode()) { const n = walk.currentNode; for (let i = 0; i < n.length; i++) { r.setStart(n, i); r.setEnd(n, i + 1); const q = r.getClientRects()[0]; if (q && n.data[i].trim()) g.fillText(n.data[i], q.left - b.left + pad, q.top - b.top + pad + up); } }
    gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D, ink.tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, W, H, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(g.getImageData(0, 0, W, H).data.buffer)); for (const [a, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, a, v);
    gl.uniform4f(U.xr, (b.left - pad) / innerWidth, (b.top - top - pad) / cv.clientHeight, W / k / innerWidth, H / k / cv.clientHeight); ink.ok = true;
  }; document.fonts.load(`500 40px Manrope`, 'Кa').then(() => { ink.go = true; write(); });
  const measure = () => { vh = scenes[0].el.firstElementChild.offsetHeight || innerHeight; narrow = innerWidth < innerHeight * .68; mount(narrow ? 'tall' : 'wide'); const k = Math.min(devicePixelRatio || 1, narrow ? 2 : 1.5, Math.max(.9, Math.sqrt(3e6 / (innerWidth * cv.clientHeight)))) * ease, w = Math.round(innerWidth * k), h = Math.round(cv.clientHeight * k); const size = cv.width !== w || cv.height !== h; if (size) { cv.width = w; cv.height = h; } for (const s of scenes) { const r = s.el.getBoundingClientRect(); s.a = r.top + scrollY; s.b = Math.max(s.a, s.a + r.height - vh); if (s.flow) s.a += vh * .1; } scenes.forEach((s, i) => { const n = scenes[i + 1]; if (n && n.a < s.b) [s.b, n.a] = [n.a, s.b]; }); end = foot ? foot.getBoundingClientRect().top + scrollY - innerHeight : 1e9; if (ink.go) { const b = h1.getBoundingClientRect(), key = `${w} ${h} ${b.width} ${b.height}`; if (ink.key !== key) { ink.key = key; write(); } } };
  measure(); addEventListener('resize', measure); new ResizeObserver(measure).observe(document.body);
  let here = 0, flying = 0; const LANES = 6;
  const feed = () => {
    if (flying >= LANES) return; const names = [...new Set([here, here + 1, here - 1, here + 2, here + 3, here + 4, here + 5, here + 6, here + 7, here + 8, here + 9].map((i) => scenes[i]?.name).filter(Boolean))], q = [];
    for (const n of names.slice(0, thrift ? 2 : 3)) q.push([reels[n], 0], [reels[n], reels[n].n - 1]); for (const n of names.slice(0, thrift ? 2 : 99)) for (const i of reels[n].order()) q.push([reels[n], i]);
    for (const [r, i] of q) { if (flying >= LANES) return; if (r.blob[i] || r.busy.has(i) || r.dead?.has(i)) continue; flying++; r.load(i).then(() => { flying--; if (!r.blob[i]) (r.dead ??= new Set()).add(i); feed(); }); }
  };
  const wait = new Map(); let ticket = 0, crew = []; const plain = (blob) => createImageBitmap(blob, { imageOrientation: 'flipY', premultiplyAlpha: 'none', colorSpaceConversion: 'none' });
  if (self.OffscreenCanvas) try { crew = Array.from({ length: navigator.hardwareConcurrency > 7 ? 3 : 2 }, () => { const w = new Worker(`/irpin/film-decode.js?v=${V}`); w.onmessage = ({ data: { id, d, size } }) => { wait.get(id)?.(size ? { d, size } : d); wait.delete(id); }; w.onerror = () => { crew = []; for (const f of wait.values()) f(); wait.clear(); }; return w; }); } catch { crew = []; }
  const decode = async (blob) => { if (crew.length) { const d = await new Promise((ok) => { const id = ++ticket; wait.set(id, ok); crew[id % crew.length].postMessage({ id, blob, w: set.w, h: set.h }); }); if (d) return d; crew = []; } return plain(blob); };
  let opening = 0; const unpack = (r, i) => { if (i < 0 || i >= r.n || r.bmp[i] || !r.blob[i] || r.open?.has(i) || opening > 4) return; (r.open ??= new Set()).add(i); opening++; decode(r.blob[i]).then((b) => { if (reels[r.name] === r) r.bmp[i] = b; }).catch(() => {}).finally(() => { r.open.delete(i); opening--; }); };
  const want = (r, x, lead, pace) => { const c = Math.round(x), k = clamp(Math.round(pace / 24), 1, 5), far = (DEEP + 1) * k; unpack(r, c); for (let d = 1; d <= DEEP; d++) { unpack(r, Math.round(c / k) * k + d * k * lead); if (d < DEEP / 2 && k === 1) unpack(r, c - d); } r.bmp.forEach((b, i) => { if (b && i && Math.abs(i - c) > far) { b.close?.(); r.bmp[i] = undefined; } }); };

  // ── екран телефона в кадрі ──
  const pics = {}, blank = new Uint8Array([4, 6, 8, 255]); shot.forEach((x, k) => { gl.activeTexture(gl.TEXTURE1 + k); gl.bindTexture(gl.TEXTURE_2D, x); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, blank); });
  const showing = ['', '']; const picture = (n) => { if (!pics[n]) { pics[n] = { ok: false }; const src = `/irpin/img/look/${uk ? 'uk' : 'en'}/${n}.webp?v=3`, old = () => { const im = new Image(); im.onload = () => { pics[n].im = im; pics[n].ok = true; }; im.src = src; }; if (crew.length) fetch(src).then((r) => r.blob()).then((blob) => new Promise((ok) => { const id = ++ticket; wait.set(id, ok); crew[id % crew.length].postMessage({ id, blob, up: 1 }); })).then((x) => { if (!x?.size) return old(); pics[n].raw = x; pics[n].ok = true; }).catch(old); else old(); } return pics[n]; };
  const hang = (k, n) => { const p = picture(n); if (showing[k] === n || !p.ok) return showing[k] === n; gl.activeTexture(gl.TEXTURE1 + k); gl.bindTexture(gl.TEXTURE_2D, shot[k]); if (p.raw) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, ...p.raw.size, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(p.raw.d.buffer)); else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, p.im); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); for (const w of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, w, gl.CLAMP_TO_EDGE); showing[k] = n; return true; };
  // чотири кути екрана → обернена гомографія (кадр 0..1 → екран 0..1)
  const homo = (c) => { const [[x0, y0], [x1, y1], [x2, y2], [x3, y3]] = c, dx1 = x1 - x2, dx2 = x3 - x2, dx3 = x0 - x1 + x2 - x3, dy1 = y1 - y2, dy2 = y3 - y2, dy3 = y0 - y1 + y2 - y3, D = dx1 * dy2 - dx2 * dy1, g = (dx3 * dy2 - dx2 * dy3) / D, h = (dx1 * dy3 - dx3 * dy1) / D, a = x1 - x0 + g * x1, b = x3 - x0 + h * x3, d = y1 - y0 + g * y1, e = y3 - y0 + h * y3, M = [a, b, x0, d, e, y0, g, h, 1], I = [M[4] * M[8] - M[5] * M[7], M[2] * M[7] - M[1] * M[8], M[1] * M[5] - M[2] * M[4], M[5] * M[6] - M[3] * M[8], M[0] * M[8] - M[2] * M[6], M[2] * M[3] - M[0] * M[5], M[3] * M[7] - M[4] * M[6], M[1] * M[6] - M[0] * M[7], M[0] * M[4] - M[1] * M[3]]; return [I[0], I[3], I[6], I[1], I[4], I[7], I[2], I[5], I[8]]; };

  // ── камера укриттів: з кадру в місто й назад ──
  const cam = (r, x) => { const i = Math.floor(clamp(x, 0, r.n - 1)), f = x - i, a = r.cam[i], b = r.cam[Math.min(r.n - 1, i + 1)]; return a.map((v, k) => mix(v, b[k], f)); };
  const view = (c) => { const n = (v) => { const l = Math.hypot(...v); return v.map((x) => x / l); }, X = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], f = n([c[3] - c[0], c[4] - c[1], c[5] - c[2]]), r = n(X(f, [0, 0, 1])), u = X(r, f), as = set.w / set.h, k = 36 / c[6] / 2, tx = as > 1 ? k : k * as, ty = as > 1 ? k / as : k; return { e: c, f, r, u, tx, ty }; };
  const cover = (r) => { const as = set.w / set.h, W = cv.clientWidth / cv.clientHeight, m = W > as ? [1, as / W] : [W / as, 1], fx = r.fx ?? .5, fy = r.fy ?? .5; return [m[0], m[1], m[0] / 2 + (1 - m[0]) * fx, 1 - (m[1] / 2 + (1 - m[1]) * fy) + (r.dy || 0)]; };
  const toScreen = (M, u, v) => [((u - M[2]) / M[0] * 1.02 + .5) * cv.clientWidth, (1 - ((1 - v - M[3]) / M[1] * 1.02 + .5)) * cv.clientHeight], toFrame = (M, x, y) => [(x / cv.clientWidth - .5) / 1.02 * M[0] + M[2], 1 - ((.5 - y / cv.clientHeight) / 1.02 * M[1] + M[3])];

  let y = scrollY, px = 0, py = 0, gx = 0, gy = 0, time = 0, last = performance.now(), aim = null, lead = 1, shown = 0, scr = 0, tab = 0, fresh = true; const pos = {};
  addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { gx = e.clientX / innerWidth * 2 - 1; gy = e.clientY / innerHeight * 2 - 1; aim = [e.clientX, e.clientY]; } }, { passive: true });
  addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse' && !e.target.closest('a,button')) aim = [e.clientX, e.clientY]; }, { passive: true });
  const shade = $('#shade'), tags = $('#tags'), wire = $('path', tags), near = $('.near', tags), put = (el, at, dx = 0, dy = 0) => { const w = el.offsetWidth, x = clamp(at[0] + dx, 16, innerWidth - w - 16); el.style.transform = `translate(${x}px,${at[1] + dy}px)`; };

  // сцена → два сусідні кадри, частка між ними
  let glow = null; const pick = (s, p) => {
    if (s.name === 'power' && lit !== null) { const g = glow ?? lit; p = mix(.50 + .06 * p, .93 + .07 * p, g * g * (3 - 2 * g)); }
    const r = reels[s.name], x = clamp(mix(s.from, s.to, p) * (r.n - 1) + (r.idle || 0) * (1 - Math.cos(time * .19)) * (p < .5 ? 1 : -1) * Math.min(1, Math.abs(p - .5) * 6 + .0), 0, r.n - 1), was = pos[s.name] ?? x; pos[s.name] = x; if (Math.abs(x - was) > .001) lead = x > was ? 1 : -1; const el = time - (r.at ?? time); r.at = time; r.pace = mix(r.pace || 0, el ? Math.abs(x - was) / el : 0, .3); want(r, x, lead, r.pace); r.calm = clamp((r.calm || 0) + el * (Math.abs(x - was) < .0008 ? 1.8 : -6), 0, 1); const y = r.calm === 1 ? Math.round(x) : mix(x, Math.round(x), step(0, 1, r.calm)), i = Math.floor(y), f = y - i, a = r.near(i); if (a < 0) return null; const b = r.bmp[i + 1] && a === i ? i + 1 : a, m = b === a ? 0 : step(.2, .8, f), H = r.quad && r.quad[a].map((c, k) => c.map((v, l) => mix(v, r.quad[b][k][l], m)));
    return { r, x: y, f: [layer(r, a), layer(r, Math.min(b, r.n - 1))], m, M: cover(r), H: H ? homo(H) : null, tw: r.tw || 0, w: [r.water ? mix(r.water[0], r.water[1], x / (r.n - 1)) : 0, r.wave ?? .012] };
  };
  const bind = (k, o, lit) => { gl.uniform4f(U[k], ...o.M); gl.uniform2f(U['f' + k], ...o.f); gl.uniform1f(U['m' + k], o.m); gl.uniform1f(U['tw' + k], o.tw); gl.uniform2f(U['w' + k], ...o.w); gl.uniform1f(U['scr' + k], o.H && showing[0] ? 1 + lit : 0); gl.uniformMatrix3fv(U['h' + k], false, o.H || [1, 0, 0, 0, 1, 0, 0, 0, 1]); };

  const loop = (now) => {
    requestAnimationFrame(loop); const still = narrow && rest > .9 && Math.abs(scrollY - y) < .5 && !scr && (lit === null || glow === lit); skip = still && !skip; if (skip) return; const raw = (now - last) / 1000, dt = Math.min(.05, raw); last = now; time += dt;
    if (!still && shown > 90 && raw < .2) { heavy = mix(heavy, raw, .02); if (heavy > .024 && ease > .75) { ease *= .85; heavy = 0; measure(); } }
    if (lit !== null) glow = glow === null ? lit : clamp(glow + Math.sign(lit - glow) * Math.min(dt / 1.5, Math.abs(lit - glow))); y = fresh ? scrollY : mix(y, scrollY, 1 - Math.exp(-dt * (narrow ? 16 : 14))); fresh = false; px = mix(px, gx, 1 - Math.exp(-dt * 2.5)); py = mix(py, gy, 1 - Math.exp(-dt * 2.5));
    let i = 0; while (i < scenes.length - 1 && y >= scenes[i + 1].a) i++; const s = scenes[i], n = scenes[i + 1]; if (i !== here) { here = i; feed(); }
    const up = Math.round(clamp(scrollY - end, 0, vh)); if (up !== lift) { lift = up; cv.style.transform = shade.style.transform = up ? `translateY(${-up}px)` : ''; }
    if (shade.dataset.shot !== s.name) shade.dataset.shot = s.name;
    const p = s.b > s.a ? clamp((y - s.a) / (s.b - s.a)) : 1, cut = n && y > s.b ? clamp((y - s.b) / (n.a - s.b)) : 0, same = n && n.name === s.name && Math.abs(n.from - s.to) < .01;
    const near2 = scenes[i + 1]; if (near2 && near2.name !== s.name) unpack(reels[near2.name], near2.name === 'power' && lit !== null ? Math.round((lit ? .93 : .5) * (reels.power.n - 1)) : 0);
    // телефон: який знімок на екрані
    const ph = scenes.find((q) => q.tabs.length); if (ph) { const k = y < ph.a ? 0 : Math.min(ph.tabs.length - 1, Math.floor(clamp((y - ph.a) / (ph.b - ph.a + 1)) * ph.tabs.length)); if (k !== tab) { tab = k; } ph.tabs.forEach((el, j) => el.classList.toggle('on', j === k)); if (Math.abs(i - scenes.indexOf(ph)) < 4 || showing[0]) { const w = SCREENS[tab]; if (!showing[0]) { hang(0, w) && hang(1, w); } else if (showing[1] !== w && scr === 0) { if (hang(1, w)) scr = .001; } if (scr > 0) { scr = Math.min(1, scr + dt * 3.2); if (scr === 1) { const old = showing[1]; hang(0, old); scr = 0; } } SCREENS.forEach(picture); } }
    const A = pick(s, p); if (!A) return; rest = Math.abs(scrollY - y) < .5 ? rest + dt : 0; const calmed = rest > .12, goal = calmed ? +(cut > .5) : step(.14, .86, cut);
    if (i !== from) { glide = i > from ? 0 : 1; from = i; } glide = mix(glide, goal, 1 - Math.exp(-dt * (calmed ? 7 : 26))); const X = glide, B = cut && !same ? pick(n, 0) : null;     const veil = s.flow ? 1 : n && n.flow ? step(.3, 1, clamp((y - s.b) / (n.a - s.b || 1))) : 0, out = s.flow && n && !n.flow ? 1 - step(.2, .9, cut) : veil; if (out > .001 && stale) { gl.activeTexture(gl.TEXTURE0); gl.generateMipmap(gl.TEXTURE_2D_ARRAY); stale = false; }
    bind('A', A, 1 - out); if (B) bind('B', B, 1 - out); gl.viewport(0, 0, cv.width, cv.height); gl.uniform1f(U.cut, B ? X : 0); gl.uniform1f(U.t, time % 900); gl.uniform2f(U.P, px, -py); gl.uniform1f(U.dim, out * .74); gl.uniform1f(U.soft, out * 4.2); gl.uniform1f(U.scr, scr); gl.uniform1f(U.ink, ink.on && s === scenes[0] && ink.a > .004 ? ink.a : 0); gl.uniform1f(U.live, calm ? 0 : 1); gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (++shown === 2) root.classList.add('live');
    let dusk = 0; scenes.forEach((q, j) => { if (!q.say) return; const on = j === i ? cut <= (calmed ? .5 : .36) : j === i + 1 && cut > (calmed ? .5 : .56); if (q.on !== on) { q.on = on; q.say.classList.toggle('on', on); } if (on) dusk = 1; }); shade.k = mix(shade.k ?? 1, dusk, 1 - Math.exp(-dt * 6)); { const k = shade.k.toFixed(2); if (shade.v !== k) { shade.v = k; shade.style.opacity = k; } }
    ink.a = mix(ink.a, +!!scenes[0].on, 1 - Math.exp(-dt * 9)); if (shown > 2 && ink.ok && !ink.on) { ink.on = true; root.classList.add('inked'); }

    // найближче укриття
    const C = B && X > .9 ? B : A, spot = C === B ? n.name : s.name, r = C.r, on = spot === 'shelter' && (C === B || X < .1) && r.cam;
    if (on) {
      const c = view(cam(r, C.x)), proj = (X, Y, Z) => { const d = [X - c.e[0], Y - c.e[1], Z - c.e[2]], z = d[0] * c.f[0] + d[1] * c.f[1] + d[2] * c.f[2]; if (z < 1) return null; return toScreen(C.M, .5 + (d[0] * c.r[0] + d[1] * c.r[1] + d[2] * c.r[2]) / z / c.tx / 2, .5 - (d[0] * c.u[0] + d[1] * c.u[1] + d[2] * c.u[2]) / z / c.ty / 2); };
      const m = aim || (narrow ? [innerWidth * .56, innerHeight * .34] : [innerWidth * .62, innerHeight * .58]), [u, v] = toFrame(C.M, ...m), a = (u - .5) * 2 * c.tx, b = (.5 - v) * 2 * c.ty, d = [0, 1, 2].map((k) => c.f[k] + c.r[k] * a + c.u[k] * b), g = d[2] < -.02 ? [c.e[0] - d[0] * c.e[2] / d[2], c.e[1] - d[1] * c.e[2] / d[2]] : null; let best = null, bd = 1e9; if (g) for (const q of film.shelters) { const l = Math.hypot(q[0] - g[0], q[1] - g[1]); if (l < bd) bd = l, best = q; }
      const F = g && m, G = best && proj(best[0], best[1], 66), ok = F && G && bd < 1800;
      if (ok) { wire.setAttribute('d', `M${F[0].toFixed(1)} ${F[1].toFixed(1)}L${G[0].toFixed(1)} ${G[1].toFixed(1)}`); title(head('shelter'), L.shelter.replace('{x}', val(`${Math.max(10, Math.round(bd / 10) * 10)} ${L.metre}`))); $('b', near).textContent = best[uk ? 2 : 3]; const w = near.offsetWidth; if (narrow || (G[0] + w + 32 > innerWidth && !(F[0] > G[0] && G[0] - w > 32))) put(near, G, -w / 2, F[1] > G[1] ? -near.offsetHeight - 14 : 14); else { const left = F[0] > G[0] && G[0] - near.offsetWidth > 32; near.style.textAlign = left ? 'right' : ''; put(near, G, left ? -near.offsetWidth - 16 : 16, F[1] > G[1] ? 6 - near.offsetHeight : -6); } } near.classList.toggle('on', !!ok); wire.parentNode.classList.toggle('on', !!ok);
    } else { near.classList.remove('on'); wire.parentNode.classList.remove('on'); if (s.name !== 'shelter' && spot !== 'shelter') aim = null; }
  };
  cv.addEventListener('webglcontextlost', () => root.classList.remove('live', 'inked')); feed(); requestAnimationFrame(loop); window.__film = { reels: () => reels, scenes };
};
if (!calm) root.classList.add('reel');
if (!calm) (document.readyState === 'complete' ? start() : addEventListener('load', start, { once: true }));
