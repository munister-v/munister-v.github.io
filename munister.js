(() => {
  const year = document.getElementById('y');
  if (year) year.textContent = String(new Date().getFullYear());
})();

/* Мобільне меню.
   Кнопка й панель самі по собі описані в CSS (.menu-btn, .site-head.nav-open
   nav); тут лишається тільки перемикання класу та закриття по посиланню,
   Escape і кліку поза шапкою. На сторінках без кнопки (cv.html) блок
   тихо нічого не робить. */
(() => {
  const head = document.querySelector('.site-head');
  const btn = head && head.querySelector('.menu-btn');
  const nav = head && head.querySelector('nav');
  if (!head || !btn || !nav) return;

  // Низ шторки: переключатель языка и почта. Языки берём из альтернатив,
  // которые страница и так объявляет поисковикам (link rel=alternate
  // hreflang), поэтому шторка сама знает про /uk/ и /irpin/uk/ и молчит
  // там, где перевода нет. Строится скриптом: без JS нет и шторки.
  if (!nav.querySelector('.nav-foot')) {
    const lang = (document.documentElement.lang || 'en').slice(0, 2);
    const uk = lang === 'uk';
    const names = { en: 'English', uk: 'Українська', it: 'Italiano', fr: 'Français', de: 'Deutsch' };
    const langWord = { en: 'Language', uk: 'Мова', it: 'Lingua', fr: 'Langue', de: 'Sprache' };
    const writeTo = { en: 'Write to me', uk: 'Напишіть мені', it: 'Scrivimi', fr: 'Écrivez-moi', de: 'Schreiben Sie mir' };
    const alts = [...document.querySelectorAll('link[rel="alternate"][hreflang]')]
      .map((l) => ({ code: l.hreflang.slice(0, 2), href: l.getAttribute('href') }))
      .filter((a) => names[a.code]);
    const foot = document.createElement('div');
    foot.className = 'nav-foot';
    if (alts.length > 1) {
      const box = document.createElement('div');
      box.className = 'nav-langs';
      box.setAttribute('role', 'group');
      box.setAttribute('aria-label', langWord[lang] || 'Language');
      alts.forEach((a) => {
        const el = document.createElement('a');
        el.href = a.href.replace(/^https?:\/\/munister\.com\.ua/, '');
        el.hreflang = a.code;
        el.lang = a.code;
        el.textContent = names[a.code];
        if (a.code === lang) el.setAttribute('aria-current', 'true');
        box.appendChild(el);
      });
      foot.appendChild(box);
    }
    const contact = document.createElement('div');
    contact.className = 'nav-contact';
    contact.innerHTML = `<span>${writeTo[lang] || 'Write to me'}</span><a href="mailto:munister@outlook.com">munister@outlook.com</a>`;
    foot.appendChild(contact);
    nav.appendChild(foot);
  }

  // Замок страницы: без него жест по затемнению прокручивает страницу под
  // панелью, и читатель закрывает меню не там, где открывал. Класс на html,
  // а не на body: прокручивает страницу корень, на body overflow не сработал
  // бы. Правило живёт только в мобильной медиазапросе.
  const close = () => {
    head.classList.remove('nav-open');
    document.documentElement.classList.remove('nav-locked');
    btn.setAttribute('aria-expanded', 'false');
  };
  const open = () => {
    head.classList.add('nav-open');
    document.documentElement.classList.add('nav-locked');
    btn.setAttribute('aria-expanded', 'true');
  };

  btn.addEventListener('click', () => {
    if (head.classList.contains('nav-open')) close(); else open();
  });
  nav.addEventListener('click', (e) => { if (e.target.closest('a')) close(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });
  document.addEventListener('click', (e) => {
    if (!head.classList.contains('nav-open') || head.contains(e.target)) return;
    close();
  });
  // Розширений в'юпорт (переворот, зміна розміру вікна) — панель мала лишитись
  // відкритою рівно на телефоні, а не поплисти на десктопній ширині.
  window.matchMedia('(min-width: 761px)').addEventListener('change', (e) => { if (e.matches) close(); });
})();

/* Схеми: тінь праворуч показує, що зображення ширше екрана, і зникає сама,
   коли домальовано до кінця. Ознаку «є ще» дізнаємось з реальних розмірів,
   а не гадаємо по ширині екрана — той самий контейнер на однаковому екрані
   буває і скрольовним, і ні, залежно від того, скільки вузлів у схемі. */
(() => {
  const boxes = [...document.querySelectorAll('.flow-scroll')];
  if (!boxes.length) return;
  const sync = (el) => {
    const can = el.scrollWidth > el.clientWidth + 2;
    el.classList.toggle('can-scroll', can);
    el.classList.toggle('at-end', el.scrollLeft + el.clientWidth >= el.scrollWidth - 2);
  };
  boxes.forEach((el) => {
    sync(el);
    el.addEventListener('scroll', () => sync(el), { passive: true });
  });
  window.addEventListener('resize', () => boxes.forEach(sync));
})();

/* Шапка: сжатие при прокрутке, бегущая черта под разделами и подсветка того
   раздела, который сейчас на экране. Черту двигаем трансформом одной
   полоски, а не подчёркиванием у каждой ссылки: так переход между
   разделами читается как движение и не дёргает раскладку текста. */
(() => {
  const head = document.querySelector('.site-head');
  const nav = head?.querySelector('nav');
  if (!head || !nav) return;
  const links = [...nav.querySelectorAll(':scope > a')];
  links.forEach((a, i) => a.style.setProperty('--i', String(i)));

  const onScroll = () => head.classList.toggle('is-scrolled', window.scrollY > 12);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  const phone = window.matchMedia('(max-width: 760px)');
  const mark = document.createElement('span');
  mark.className = 'nav-mark';
  nav.appendChild(mark);

  let current = null;
  const moveTo = (a) => {
    if (!a || phone.matches) { mark.classList.remove('is-on'); return; }
    const n = nav.getBoundingClientRect(), r = a.getBoundingClientRect();
    mark.style.width = r.width + 'px';
    mark.style.height = r.height + 'px';
    mark.style.setProperty('--x', (r.left - n.left) + 'px');
    mark.style.setProperty('--y', (r.top - n.top) + 'px');
    mark.classList.add('is-on');
  };
  const rest = () => moveTo(current);

  links.forEach((a) => {
    a.addEventListener('pointerenter', () => moveTo(a));
    a.addEventListener('focus', () => moveTo(a));
  });
  nav.addEventListener('pointerleave', rest);
  nav.addEventListener('focusout', rest);
  window.addEventListener('resize', rest);

  // Подсветка раздела: наблюдаем секции, на которые ссылается само меню, а
  // не заранее выписанный список - меню и разметка расходятся первыми.
  const targets = links
    .map((a) => {
      const href = a.getAttribute('href') || '';
      const id = href.startsWith('#') ? href.slice(1) : '';
      const el = id ? document.getElementById(id) : null;
      return el ? { a, el } : null;
    })
    .filter(Boolean);
  links.forEach((a) => {
    // Ссылки на отдельные страницы подсвечиваем по адресу, а не наблюдением.
    const href = a.getAttribute('href') || '';
    if (href.length > 1 && !href.startsWith('#') && location.pathname.startsWith(href)) {
      a.setAttribute('aria-current', 'true');
      current = a;
    }
  });
  if (targets.length && 'IntersectionObserver' in window) {
    const seen = new Map();
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => seen.set(e.target, e.intersectionRatio));
      let best = null, top = 0;
      targets.forEach(({ a, el }) => {
        const r = seen.get(el) || 0;
        if (r > top) { top = r; best = a; }
      });
      links.forEach((a) => a.removeAttribute('aria-current'));
      current = best;
      if (best) best.setAttribute('aria-current', 'true');
      rest();
    }, { threshold: [0, .25, .5, .75], rootMargin: '-20% 0px -45% 0px' });
    targets.forEach(({ el }) => io.observe(el));
  }
  rest();
})();

/* Появление блоков при прокрутке. Прятать элементы имеет право только
   скрипт: класс js-reveal ставится здесь, поэтому без JS и в поиске
   страница остаётся полностью видимой, чем бы ни кончилось наблюдение. */
(() => {
  if (!('IntersectionObserver' in window)) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const items = [...document.querySelectorAll('.feat, .lead, .tile, .ledger .row, .writing a, .sec-head')];
  if (!items.length) return;
  document.documentElement.classList.add('js-reveal');
  items.forEach((el) => el.classList.add('reveal'));
  // Порядок внутри одной группы даёт лесенку: соседи по родителю получают
  // растущую задержку, но не больше пяти шагов, иначе низ списка заметно
  // отстаёт от прокрутки.
  const seenParents = new Map();
  items.forEach((el) => {
    const k = el.parentElement;
    const n = (seenParents.get(k) || 0);
    seenParents.set(k, n + 1);
    el.style.setProperty('--i', String(Math.min(n, 5)));
  });
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      e.target.classList.add('is-in');
      io.unobserve(e.target);
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });
  items.forEach((el) => io.observe(el));
  // Страховка: то, что уже в кадре при загрузке, показываем сразу, не
  // дожидаясь первой прокрутки.
  requestAnimationFrame(() => {
    items.forEach((el) => {
      const r = el.getBoundingClientRect();
      if (r.top < window.innerHeight * 0.92) { el.classList.add('is-in'); io.unobserve(el); }
    });
  });
})();

// Language menu: close on outside click or Escape.
(() => {
  const d = document.querySelector('details.lang-switch');
  if (!d) return;
  document.addEventListener('click', (e) => { if (d.open && !d.contains(e.target)) d.open = false; });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && d.open) { d.open = false; d.querySelector('summary').focus(); } });
})();
