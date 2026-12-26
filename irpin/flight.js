// Політ над Ірпенем: прокрутка веде камеру від сцени до сцени, табло рахує справжній розклад, тривога показує найближче укриття.
import { city, clamp, mix } from './city/city.js?v=1';
const $ = (s, r = document) => r.querySelector(s), uk = document.documentElement.lang === 'uk', root = document.documentElement;
const step = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };

// ── табло: розклад з Ірпеня за київським часом ──
const board = $('.board');
if (board) fetch('/irpin/city/trains.json?v=1').then((r) => r.json()).then(({ t }) => {
  const kyiv = () => { const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Kyiv', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', weekday: 'short', hourCycle: 'h23' }).formatToParts(new Date()).map((x) => [x.type, x.value])); return { day: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].indexOf(p.weekday), min: +p.hour * 60 + +p.minute, date: `${p.year}-${p.month}-${p.day}` }; };
  const paint = () => {
    const n = kyiv(); board.hidden = n.date > '2027-12-11'; if (board.hidden) return;
    [1, 0].forEach((way, k) => {
      const next = []; for (let d = 0; d < 3 && next.length < 3; d++) for (const [num, at, w, days, to, toEn] of t) { const left = at + d * 1440 - n.min; if (w === way && days[(n.day + d) % 7] === '1' && left >= 0 && next.length < 3) next.push({ num, at, to: uk ? to : toEn, left }); }
      board.querySelectorAll('ol')[k].innerHTML = next.map(({ at, to, left }) => { const h = Math.floor(left / 60), m = left % 60, say = left === 0 ? board.dataset.now : h ? board.dataset.far.replace('{h}', h).replace('{m}', m) : board.dataset.in.replace('{m}', m), c = `${String(Math.floor(at / 60)).padStart(2, '0')}:${String(at % 60).padStart(2, '0')}`; return `<li><time datetime="${c}">${c}</time><span><i>${say}</i>${to}</span></li>`; }).join('');
    });
  };
  paint(); setInterval(paint, 15000);
}).catch(() => {});

// ── шапка: ховається вниз, вертається вгору ──
{ const top = $('.top'); let was = scrollY; addEventListener('scroll', () => { const d = scrollY - was; if (Math.abs(d) < 6) return; top.classList.toggle('away', d > 0 && scrollY > innerHeight * .25); was = scrollY; }, { passive: true }); top.addEventListener('focusin', () => top.classList.remove('away')); }

// ── місто ──
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.connection?.saveData, canvas = $('#town');
const start = async () => {
  const api = await city(canvas).catch((e) => (console.warn(e), null)); if (!api) return;
  const scenes = [...document.querySelectorAll('[data-shot]')].map((el) => ({ el, name: el.dataset.shot, flow: el.classList.contains('flow'), say: el.querySelector('.pin .say') })); let vh = 0, narrow = false;
  const measure = () => { vh = innerHeight; narrow = innerWidth < innerHeight * .9; for (const s of scenes) { const r = s.el.getBoundingClientRect(); s.a = r.top + scrollY; s.b = Math.max(s.a, s.a + r.height - vh); if (s.flow) s.a += vh * .1; } };
  measure(); addEventListener('resize', measure); new ResizeObserver(measure).observe(document.body);

  let time = 0, y = scrollY, px = 0, py = 0, gx = 0, gy = 0, fresh = true;
  addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { gx = e.clientX / innerWidth * 2 - 1; gy = e.clientY / innerHeight * 2 - 1; aim = [e.clientX, e.clientY]; } }, { passive: true });
  let aim = null; addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse' && !e.target.closest('a')) aim = [e.clientX, e.clientY]; }, { passive: true });

  const frame = (i, p) => {
    const s = scenes[i], o = api.shot(s.name, narrow, p);
    if (s.name === 'dusk') Object.assign(o, api.flight(time, narrow));
    if (s.name === 'power') { o.power = 1 - step(.12, .62, p); o.late = step(.1, .5, p); }
    if (s.name === 'map') o.cut = 1 + 95 * step(0, .72, p) ** 1.7;
    if (s.name === 'walk') Object.assign(o, api.follow(p, narrow));
    if (s.name === 'dawn') { const k = step(0, .62, p), n = api.shot('over', narrow); o.sune = mix(-.035, .115, step(.1, .72, p)); return api.blend({ ...n, sun: o.sun, sune: o.sune, ex: mix(n.ex * .42, n.ex, step(0, .16, p)), blur: 1 - step(0, .16, p) }, { ...o, blur: 0 }, step(.08, .7, p)); }
    if (s.flow) { o.ex *= .42; o.blur = 1; } return o;
  };
  const tags = $('#tags'), wire = $('path', tags), near = $('.near', tags), hall = $('.tag.hall', tags);
  const put = (el, at, dx = 0, dy = 0) => { const w = el.offsetWidth, x = clamp(at[0] + dx, 16, innerWidth - w - 16); el.style.transform = `translate(${x}px,${at[1] + dy}px)`; };

  let last = performance.now(), slow = 0, seen = 0, prev = '';
  const loop = (now) => {
    requestAnimationFrame(loop); const raw = (now - last) / 1000, dt = Math.min(.05, raw); last = now; time += dt;
    y = fresh ? scrollY : mix(y, scrollY, 1 - Math.exp(-dt * 7)); fresh = false; px = mix(px, gx, 1 - Math.exp(-dt * 2.5)); py = mix(py, gy, 1 - Math.exp(-dt * 2.5));
    let i = 0; while (i < scenes.length - 1 && y >= scenes[i + 1].a) i++; const s = scenes[i], n = scenes[i + 1]; let c, name = s.name, hold = 1;
    if (!n || y <= s.b) c = frame(i, s.b > s.a ? clamp((y - s.a) / (s.b - s.a)) : 0);
    else {
      const t = clamp((y - s.b) / (n.a - s.b)), k = t * t * t * (t * (t * 6 - 15) + 10), A = frame(i, 1), B = frame(i + 1, 0), far = Math.hypot(A.at[0] - B.at[0], A.at[1] - B.at[1]); c = api.blend(A, B, k); hold = Math.abs(1 - 2 * t); name = t < .5 ? s.name : n.name;
      const up = Math.sin(Math.PI * k) ** .62, dir = (q) => { const v = q.to.map((x, j) => x - q.at[j]), l = Math.hypot(...v); return [v.map((x) => x / l), l]; }, [da, la] = dir(A), [db, lb] = dir(B), far2 = mix(la, lb, k); c.at = [c.at[0], c.at[1], c.at[2] + Math.min(330, far * .15) * up]; if (far > 200) { const d = da.map((v, j) => mix(v, db[j], k)); d[2] -= Math.min(.22, far * .0004) * up; const l = Math.hypot(...d); c.to = c.at.map((v, j) => v + d[j] / l * far2); } c.ap *= 1 - .97 * up; c.wet *= 1 - up; if (A.seen && B.seen && far > 200) c.lead = Math.max(c.lead, step(.1, .5, up));
    }
    if (name === 'train' && prev === 'dusk') api.arrive(27); prev = name;
    // камера дихає й ледь слухається вказівника
    const w = 1 - (name === 'dusk' ? hold : 0), a = (.028 * Math.sin(time * .09) + px * .022) * w, dx = c.at[0] - c.to[0], dy = c.at[1] - c.to[1]; c.at = [c.to[0] + dx * Math.cos(a) - dy * Math.sin(a), c.to[1] + dx * Math.sin(a) + dy * Math.cos(a), c.at[2] * (1 - py * .035 * w)]; if (name === 'dusk') c.to = [c.to[0] - dy * px * .05, c.to[1] + dx * px * .05, c.to[2] - py * 3];
    scenes.forEach((q, j) => { if (!q.say) return; const t = n && y > s.b ? clamp((y - s.b) / (n.a - s.b)) : 0, v = j === i ? 1 - step(.04, .30, t) : j === i + 1 && t ? step(.62, .95, t) : 0, k = v.toFixed(2); if (q.v !== k) { q.v = k; q.say.style.opacity = k; } });
    api.draw(c, dt);

    // підписи в місті
    const al = name === 'alarm' && hold > .7 && y > (scenes.find((q) => q.name === 'alarm').a - vh * .12);
    if (al) {
      const def = narrow ? [innerWidth * .5, innerHeight * .34] : [innerWidth * .6, innerHeight * .62], m = aim || def, g = api.ray(...m); let best = null, bd = 1e9; if (g) for (const q of api.shelters) { const d = Math.hypot(q[0] - g[0], q[1] - g[1]); if (d < bd) bd = d, best = q; }
      const A = g && api.project(g[0], g[1], 0), B = best && api.project(best[0], best[1], 4); const ok = A && B && bd < 1800; api.picked = ok ? best : null;
      if (ok) { wire.setAttribute('d', `M${A[0].toFixed(1)} ${A[1].toFixed(1)}L${B[0].toFixed(1)} ${B[1].toFixed(1)}`); $('b', near).textContent = `${Math.max(10, Math.round(bd / 10) * 10)} ${near.dataset.m}`; $('span', near).textContent = best[uk ? 2 : 3]; put(near, B, 14, 8); }
      near.classList.toggle('on', !!ok); wire.parentNode.classList.toggle('on', !!ok);
    } else { near.classList.remove('on'); wire.parentNode.classList.remove('on'); api.picked = null; aim = null; }
    const hl = name === 'hall' && hold > .75; hall.classList.toggle('on', hl); if (hl) { const p = api.project(-178, 103, 0); if (p) put(hall, p, -hall.offsetWidth / 2, 10); }

    // слабша карта - дрібніший кадр
    if (++seen === 3) { root.classList.add('live'); setTimeout(() => api.prepare(), 1800); }
    if (seen > 30 && raw < .4) { slow = mix(slow, raw, .05); if (slow > .0225 && seen % 45 === 0 && api.slower()) slow = .016; }
  };
  slow = .016; canvas.addEventListener('webglcontextlost', () => { root.classList.remove('live'); }); requestAnimationFrame(loop); window.__town = api;
};
if (!calm && 'Worker' in window) (document.readyState === 'complete' ? start() : addEventListener('load', start, { once: true }));
