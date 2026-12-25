// Чапля на краю телефона: повертає голову за вказівником, зрідка моргає, а на дотик дивиться на вас.
(() => {
  const heron = document.querySelector('.heron');
  if (!heron) return;
  const body = heron.querySelector('.body');
  const heads = {};
  const first = heron.querySelector('.head');
  heads.y0 = first;
  const base = first.src.replace('y0.webp', '');
  let look = 'y0', shown = 'y0', busy = false;

  const show = (k) => {
    if (!heads[k] || k === shown) return;
    heads[shown].classList.remove('on');
    heads[k].classList.add('on');
    shown = k;
  };
  const load = () => {
    for (const k of ['y1', 'y2', 'y3', 'y4', 'b0h', 'b0c', 'b4h', 'b4c']) {
      const i = new Image(650, 395);
      i.className = 'head'; i.alt = ''; i.decoding = 'async'; i.src = base + k + '.webp';
      heads[k] = i;
      heron.insertBefore(i, body.nextSibling);
    }
  };
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (calm) return;
  addEventListener('load', () => setTimeout(load, 600), { once: true });

  // поворот іде кадр за кадром: 0 - профіль, 4 - обличчям до глядача
  let to = 0;
  const turn = () => {
    if (busy) return;
    const at = +look[1];
    if (at === to) return;
    look = 'y' + (at + Math.sign(to - at));
    show(look);
    setTimeout(turn, 70);
  };
  addEventListener('pointermove', (e) => {
    const r = heron.getBoundingClientRect();
    if (r.bottom < 0) return;
    const d = Math.hypot(e.clientX - (r.left + r.width / 2), e.clientY - (r.top + r.height * 0.15));
    const next = Math.max(0, 4 - Math.floor(d / 150));
    if (next !== to) { to = next; turn(); }
  }, { passive: true });
  heron.addEventListener('click', () => { to = 4; turn(); setTimeout(() => { to = 0; turn(); }, 2600); });

  const blink = () => {
    const at = look[1];
    if ((at === '0' || at === '4') && heads.b0c && shown === look) {
      busy = true;
      show('b' + at + 'h');
      setTimeout(() => show('b' + at + 'c'), 50);
      setTimeout(() => show('b' + at + 'h'), 150);
      setTimeout(() => { show(look); busy = false; turn(); }, 200);
    }
    setTimeout(blink, 3800 + Math.random() * 4200);
  };
  setTimeout(blink, 3000);
})();
