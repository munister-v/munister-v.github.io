// розпаковка кадру поза головним потоком: Safari віддає картинку на екран 18 мс, готові пікселі - менш як 1 мс
let c, g; onmessage = async ({ data: { id, blob, w, h, up } }) => {
  try {
    const b = await createImageBitmap(blob); if (up) { const k = new OffscreenCanvas(b.width, b.height), q = k.getContext('2d', { willReadFrequently: true }), size = [b.width, b.height]; q.drawImage(b, 0, 0); b.close(); const d = q.getImageData(0, 0, ...size).data; postMessage({ id, d, size }, [d.buffer]); return; }
    if (!c || c.width !== w || c.height !== h) { c = new OffscreenCanvas(w, h); g = c.getContext('2d', { willReadFrequently: true }); g.setTransform(1, 0, 0, -1, 0, h); g.globalCompositeOperation = 'copy'; }
    g.drawImage(b, 0, 0, w, h); b.close(); const d = g.getImageData(0, 0, w, h).data; postMessage({ id, d }, [d.buffer]);
  } catch { postMessage({ id }); }
};
