// рисунки складає окремий потік: десятки тисяч штрихів стають готовою картинкою, а прокрутка цього не помічає
const TAG = /<(\/?)(g|path|circle|rect)\b([^>]*?)\/?>/g, ATTR = /([\w-]+)="([^"]*)"/g;
const art = (text, [x, y, w, h], k, part) => {
  const W = Math.max(1, Math.round(w * k)), H = Math.max(1, Math.round(h * k)), sheet = () => { const c = new OffscreenCanvas(W, H), g = c.getContext('2d', { willReadFrequently: true }); g.setTransform(W / w, 0, 0, H / h, -x * W / w, -y * H / h); g.miterLimit = 4; return g; }, up = []; let g = sheet(), skip = 0, begun = false;
  for (const [, end, tag, raw] of text.matchAll(TAG)) {
    // вогні вмикаються хвилею: шар ділиться на частини за чергою --d; поверх - на стіни, зачинені кімнати й усе решту
    if (part && !up.length) { if (skip) { skip += end ? -1 : tag === 'g' ? 1 : 0; continue; } if (tag === 'g') begun = true; const d = +(raw.match(/--d:([\d.]+)/)?.[1] || 0), own = !part[2] ? Math.min(part[1] - 1, Math.floor(d * part[1])) : /class="shut"/.test(raw) ? 1 : begun ? 2 : 0; if (!end && own !== part[0]) { if (tag === 'g') skip = 1; continue; } }
    if (end) { const u = up.pop(); if (u.g) { const top = g; g = u.g; g.save(); g.resetTransform(); g.globalAlpha = u.o; g.drawImage(top.canvas, 0, 0); g.restore(); } else if (u.t) g.restore(); continue; }
    const a = {}; for (const [, n, v] of raw.matchAll(ATTR)) a[n] = v;
    if (tag === 'g') {
      const u = {}, t = a.transform?.match(/-?[\d.]+/g)?.map(Number), turn = () => { if (t) { g.translate(t[0], t[1]); g.scale(t[2] ?? 1, t[3] ?? 1); } };
      if (a.opacity) { u.g = g; u.o = +a.opacity; g = sheet(); turn(); } else if (t) { u.t = 1; g.save(); turn(); } up.push(u); continue;
    }
    let p; if (tag === 'path') p = new Path2D(a.d); else { p = new Path2D(); if (tag === 'rect') p.rect(+a.x || 0, +a.y || 0, +a.width, +a.height); else p.arc(+a.cx, +a.cy, +a.r, 0, 7); }
    g.globalAlpha = a.opacity ? +a.opacity : 1; if (a.fill !== 'none') { g.fillStyle = a.fill || '#000'; g.fill(p); } if (a.stroke) { g.strokeStyle = a.stroke; g.lineWidth = +a['stroke-width'] || 1; g.lineCap = a['stroke-linecap'] || 'butt'; g.stroke(p); }
  }
  return g.canvas.transferToImageBitmap();
};
// файл читаємо раз на всі його частини; сцена, що вже не потрібна, черги не тримає
let line = Promise.resolve(); const off = new Set(), text = new Map(), load = (url) => { if (!text.has(url)) { text.set(url, fetch(url).then((r) => (r.ok ? r.text() : Promise.reject()))); setTimeout(() => text.delete(url), 4000); } return text.get(url); };
onmessage = ({ data: { id, drop, url, box, k, part } }) => { if (drop) return off.add(drop); const t = load(url); t.catch(() => {}); line = line.then(async () => { await new Promise((r) => setTimeout(r)); if (off.delete(id)) return postMessage({ id, gone: true }); try { const pic = art(await t, box, k, part); postMessage({ id, pic }, [pic]); } catch { text.delete(url); postMessage({ id }); } }); };
