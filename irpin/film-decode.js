// розпаковка плівки поза головним потоком: група кадрів (ключовий і похідні) → готові пікселі. Safari віддає картинку на екран 18 мс, пікселі - менш як 1 мс
let c, g, line = Promise.resolve(); const decs = {};
const pixels = (src, w, h) => { if (!c || c.width !== w || c.height !== h) { c = new OffscreenCanvas(w, h); g = c.getContext('2d', { willReadFrequently: true }); g.setTransform(1, 0, 0, -1, 0, h); g.globalCompositeOperation = 'copy'; } g.drawImage(src, 0, 0, w, h); return g.getImageData(0, 0, w, h).data; };
// у плівки й силуету по своєму розпаковувачу; нова сцена - нове налаштування
const run = async (v, got) => {
  let q = decs[v.name]; if (q?.dec.state !== 'configured' || q.key !== v.key) { if (q && q.dec.state !== 'closed') q.dec.close(); q = decs[v.name] = { key: v.key }; q.dec = new VideoDecoder({ output: (f) => { try { q.got?.(f); } finally { f.close(); } }, error: () => {} }); q.dec.configure({ codec: v.codec, ...(v.desc && { description: v.desc }), codedWidth: v.w, codedHeight: v.h, colorSpace: { primaries: 'bt709', transfer: 'iec61966-2-1', matrix: 'bt709', fullRange: false } }); }
  q.got = got; for (const [at, size, t, k] of v.chunks) q.dec.decode(new EncodedVideoChunk({ type: k ? 'key' : 'delta', timestamp: t * 1e4, duration: 1e4, data: v.buf.subarray(at, at + size) })); await q.dec.flush(); q.got = null;
};
const job = async ({ id, film, matte, want, w, h }) => {
  try {
    const veil = {}, need = new Set(want), at = (f) => Math.round(f.timestamp / 1e4); let n = 0;
    if (matte) await run(matte, (f) => { const i = at(f); if (need.has(i)) { const d = pixels(f, w, h), a = veil[i] = new Uint8Array(w * h); for (let p = 0, q = 0; p < a.length; p++, q += 4) a[p] = d[q]; } });
    // силует у прозорості: 255 - тло, 128 - чапля
    await run(film, (f) => { const i = at(f); if (!need.has(i)) return; const d = pixels(f, w, h), a = veil[i]; if (a) for (let p = 0, q = 3; p < a.length; p++, q += 4) d[q] = 255 - (a[p] >> 1); n++; postMessage({ id, i, d }, [d.buffer]); });
    postMessage({ id, done: n });
  } catch { postMessage({ id, done: 0 }); }
};
onmessage = ({ data }) => { line = line.then(() => job(data)); };
