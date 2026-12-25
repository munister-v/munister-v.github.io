#!/usr/bin/env python3
"""Лендинг «Ірпінь Сіті» (/irpin/ і /irpin/uk/) та спільна шапка решти сторінок розділу.

    python3 scripts/build-irpin.py

Тексти - нижче, оформлення - irpin/look.css, знімки - irpin/img/look/{en,uk}/. Тексти політики, умов, підтримки
й «Як це працює» скрипт не чіпає: міняє там лише шапку й підключає look.css. Повторний запуск нічого не дублює.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "irpin"
BASE = "https://munister.com"
V = 1  # підняти, коли змінюються look.css чи знімки
MAIL = "munister@outlook.com"

APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.7c0-2.4 2-3.6 2.1-3.7-1.2-1.7-3-1.9-3.6-2-1.5-.2-3 .9-3.8.9-.8 0-2-.9-3.3-.9-1.7 0-3.3 1-4.1 2.5-1.8 3.1-.5 7.6 1.3 10.1.8 1.2 1.8 2.6 3.1 2.5 1.3 0 1.7-.8 3.2-.8s1.9.8 3.2.8c1.4 0 2.2-1.2 3-2.4 1-1.4 1.4-2.7 1.4-2.8-.1 0-2.5-1-2.5-4.2ZM14 5.4c.7-.8 1.1-1.9 1-3.1-1 0-2.2.7-2.9 1.5-.6.7-1.2 1.9-1 3 1.1.1 2.2-.6 2.9-1.4Z"/></svg>'

T = {
    "uk": dict(
        path="/irpin/uk/", other="/irpin/", other_name="English", locale="uk_UA", skip="До вмісту",
        store="https://apps.apple.com/ua/app/%D1%96%D1%80%D0%BF%D1%96%D0%BD%D1%8C-%D1%81%D1%96%D1%82%D1%96/id6818606012?l=uk",
        name="Ірпінь Сіті",
        title="Ірпінь Сіті: електрички, світло, укриття й послуги міста",
        desc="Застосунок для Ірпеня: електрички й маршрутки, графік світла для вашої черги, найближче укриття, ЦНАП, комуналка й мапа міста. Безкоштовно, без реклами й реєстрації.",
        nav=[("#transport", "Транспорт"), ("#power", "Світло"), ("#map", "Мапа"), ("#services", "Послуги"), ("#wallet", "Гаманець")],
        get="Завантажити", ios="Завантажити в App Store",
        h1=["Коли електричка?", "Чи буде світло?", "Де укриття?"],
        say="Ірпінь Сіті відповідає на це з першого екрана. Застосунок безкоштовний, без реклами й реєстрації.",
        heron="Чапля",
        transport=("Видно, де зараз електричка", "Лінія від Клавдієвого до Києва з усіма поїздами, що в дорозі за розкладом. Найближчі до Києва й назад видно відразу під нею."),
        stops=[("Клавдієве", "32 хв"), ("Буча", "9 хв"), ("Ірпінь", ""), ("Святошин", "14 хв"), ("Київ", "44 хв")],
        buses=("Маршрутки до вашої станції метро", "Номери, ціна й інтервал для кожної станції окремо, а найшвидший виїзд – першим."),
        power=("Графік світла для вашої черги", "Оголошені відключення ДТЕК на сьогодні й завтра. За пів години до вимкнення прийде нагадування."),
        alarm=("Найближче укриття й дорога до нього", "Адреса, час пішки й стрілка в потрібний бік, що працює й без мережі. Про тривогу й відбій приходить сповіщення, але орієнтуйтеся на сирени.", "Кожен вогник на цьому знімку – справжнє укриття Ірпеня."),
        map=("Кожен будинок із поверхами", "451", "місце на мапі: кав’ярні, аптеки, банкомати, парки.", "Одним дотиком лишається тільки те, що відчинено цієї хвилини."),
        services=("ЦНАП без зайвого походу", "Видно, чи він відчинений і до котрої. Для дванадцяти ситуацій, від прописки до пенсії, вказано кабінет, телефон і документи, які взяти. Заявку на запис можна надіслати просто із застосунку."),
        wallet=("Комуналка рахується сама", "Впишіть показники лічильників, і застосунок порахує суму за місяць за тарифами Ірпеня. Рахунки й документи зі строками дії лежать поруч, під Face ID."),
        walks=("50", "Прогулянки й веломаршрути", "Містом, уздовж річки й у ліс, з профілем висот і підказками на поворотах. Маршрут можна забрати на годинник у GPX."),
        lit=("Тут писали Рильський, Тичина й Довженко", "П’ятнадцять письменників, які жили й працювали в Ірпені: портрети, життєписи з джерелами та прогулянка їхніми адресами."),
        quiet=("Гаманець і документи не покидають телефон",
               [("Акаунта немає", "Застосунок працює одразу після встановлення, входити нікуди не треба."),
                ("Що надсилається", "Лише те, що ви самі вписали: заявка до ЦНАП або звернення про проблему в місті. Заявка видаляється через 30 днів після дати візиту."),
                ("Реклами й стеження немає", "Жодної аналітики, рекламних ідентифікаторів і сторонніх трекерів.")]),
        last="Встановіть, поки чекаєте на електричку",
        note="Ірпінь Сіті – незалежний застосунок. Він не належить міській раді, ДТЕК, Укрзалізниці чи «Дії» й не замінює сирен та офіційних сповіщень. Розклади, тарифи й години роботи взято з відкритих джерел.",
        links=[("how/", "Як це працює"), ("support/", "Підтримка")],
        legal=[("privacy/", "Політика конфіденційності"), ("terms/", "Умови використання"), ("licenses/", "Ліцензії")],
        author=("/uk/", "Вячеслав Муністер"), app="Застосунок",
        alt=dict(home="Головний екран: електричка до Києва, світло, укриття й відчинені заклади", modes="Транспорт: способи дороги й найближчі виїзди до метро", power="Графік відключень світла",
                 alarm="Тривога: найближче укриття", map="Мапа Ірпеня з будинками за поверховістю", services="Послуги: ЦНАП відчинено до 16:00", wallet="Гаманець", utilities="Комуналка: сума за місяць"),
        faces=[("rylsky", "Максим Рильський"), ("tychyna", "Павло Тичина"), ("dovzhenko", "Олександр Довженко")],
    ),
    "en": dict(
        path="/irpin/", other="/irpin/uk/", other_name="Українською", locale="en_GB", skip="Skip to content",
        store="https://apps.apple.com/ua/app/irpin-city/id6818606012",
        name="Irpin City",
        title="Irpin City: trains, power, shelters and services in Irpin",
        desc="An app for the town of Irpin: trains and minibuses, the power schedule for your queue, the nearest shelter, the service centre, utility bills and a map of the town. Free, with no ads and no sign-up.",
        nav=[("#transport", "Transport"), ("#power", "Power"), ("#map", "Map"), ("#services", "Services"), ("#wallet", "Wallet")],
        get="Download", ios="Download on the App Store",
        h1=["When is the train?", "Will there be power?", "Where is the shelter?"],
        say="Irpin City answers all three on its first screen. The app is free, with no ads and no sign-up.",
        heron="Heron",
        transport=("See where the train is now", "The line from Klavdiieve to Kyiv with every train that is on its way by the timetable. The next ones to Kyiv and back are right below it."),
        stops=[("Klavdiieve", "32 min"), ("Bucha", "9 min"), ("Irpin", ""), ("Sviatoshyn", "14 min"), ("Kyiv", "44 min")],
        buses=("Minibuses to your metro station", "Route numbers, the fare and how often they run, station by station, with the quickest way out first."),
        power=("The power schedule for your queue", "Outages announced by DTEK for today and tomorrow. A reminder comes half an hour before the power goes off."),
        alarm=("The nearest shelter and the way to it", "Its address, the walking time and an arrow pointing the right way, which works without a connection too. Alerts and all-clears arrive as notifications, but go by the sirens.", "Every light in this picture is a real shelter in Irpin."),
        map=("Every building, floor by floor", "451", "places on the map: cafés, pharmacies, cash machines, parks.", "One tap leaves only what is open this minute."),
        services=("Fewer trips to the service centre", "See whether it is open and until when. For twelve situations, from registering an address to a pension, the app lists the room, the phone number and the papers to bring. You can send a booking request from the app."),
        wallet=("Utility bills that add themselves up", "Enter your meter readings and the app works out the month at Irpin’s tariffs. Accounts and documents with their expiry dates sit next to it, behind Face ID."),
        walks=("50", "Walks and cycle routes", "Through the town, along the river and into the forest, with the climb shown and a prompt at every turn. A route can go to your watch as GPX."),
        lit=("Rylsky, Tychyna and Dovzhenko wrote here", "Fifteen writers who lived and worked in Irpin: portraits, lives told with sources, and a walk past their addresses."),
        quiet=("Your wallet and documents stay on the phone",
               [("No account", "The app works as soon as it is installed. There is nothing to sign in to."),
                ("What is sent", "Only what you type in yourself: a service centre booking or a report about a problem in town. A booking is deleted 30 days after the date of the visit."),
                ("No ads, no tracking", "No analytics, no advertising identifiers and no third-party trackers.")]),
        last="Install it while you wait for the train",
        note="Irpin City is an independent app. It does not belong to the city council, DTEK, Ukrzaliznytsia or Diia, and it does not replace sirens or official warnings. Timetables, tariffs and opening hours come from open sources.",
        links=[("how/", "How it works"), ("support/", "Support")],
        legal=[("privacy/", "Privacy Policy"), ("terms/", "Terms of Use"), ("licenses/", "Licences")],
        author=("/", "Viacheslav Munister"), app="App",
        alt=dict(home="Home: the train to Kyiv, power, shelter and open venues", modes="Transport: ways to travel and the next departures to the metro", power="Power outage schedule",
                 alarm="Air raid alert: the nearest shelter", map="Map of Irpin with buildings coloured by floors", services="Services: the service centre is open until 16:00", wallet="Wallet", utilities="Utilities: the total for the month"),
        faces=[("rylsky", "Maksym Rylsky"), ("tychyna", "Pavlo Tychyna"), ("dovzhenko", "Oleksandr Dovzhenko")],
    ),
}

e = lambda s: html.escape(s, quote=True)
# коротке слово не лишається в кінці рядка
tie = lambda s: re.sub(r"(?<![\w’])(\w{1,2}) (?=\S)", "\\1\u00a0", e(s)).replace(" – ", "\u00a0– ")
IMG = "/irpin/img/look/"


def shot(l, name, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="phone" src="{IMG}{l}/{name}.webp?v={V}" alt="{e(T[l]["alt"][name])}" width="780" height="1696" {load}>'


def pic(name, w, h, eager=False, small=True):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    src = f'<source media="(max-width:700px)" srcset="{IMG}{name}-s.webp?v={V}">' if small else ""
    return f'<picture>{src}<img src="{IMG}{name}.webp?v={V}" alt="" width="{w}" height="{h}" {load}></picture>'


def stores(t):
    return f'<div class="stores"><a class="pill main" href="{t["store"]}" rel="noopener">{APPLE}{e(t["ios"])}</a></div>'


def head(t, home=True):
    """Шапка: на лендингу - розділи сторінки, на решті - та сама марка, мова й кнопка."""
    nav = "".join(f'<a href="{a if home else t["path"] + a}">{e(n)}</a>' for a, n in t["nav"])
    return (f'<header class="top"><div class="wrap"><a class="brand" href="{t["path"]}"><img src="/irpin/img/icon-180.png" alt="" width="38" height="38">{e(t["name"])}</a>'
            f'<nav aria-label="{e(t["name"])}">{nav}</nav><a class="lang" href="@OTHER@" hreflang="{"en" if t["path"].endswith("uk/") else "uk"}">{e(t["other_name"])}</a>'
            f'<a class="pill main small" href="{t["store"]}" rel="noopener">{e(t["get"])}</a></div></header>')


def words(l, key):
    h, p = T[l][key][:2]
    return f'<div class="txt"><h2>{tie(h)}</h2><p>{tie(p)}</p></div>'


def cut(l, name):
    """Картка застосунку, вирізана зі знімка в повному розмірі."""
    from PIL import Image  # висота картки різна в двох мовах
    w, h = Image.open(OUT / f"img/look/{l}/card-{name}.webp").size
    return f'<img class="cut" src="{IMG}{l}/card-{name}.webp?v={V}" alt="{e(T[l]["alt"][name])}" width="{w}" height="{h}" loading="lazy" decoding="async">'


# хвилини дороги від Клавдієвого: за ними стоять станції; потяги - номери з розкладу, їдуть зі своїм зсувом у часі
MINUTES, TRAINS = (0, 23, 32, 46, 76), (("6612", 6, ""), ("6676", 38, ""), ("6605", 14, " back"), ("855", 47, " back"))


def rail(l):
    st = "".join(f'<div class="stop{" here" if i == 2 else " fin" if i == 4 else ""}" style="--p:{m / 76 * 100:.1f}"><b>{e(n)}{f"<i>{e(t)}</i>" if t else ""}</b></div>'
                 for i, ((n, t), m) in enumerate(zip(T[l]["stops"], MINUTES)))
    tr = "".join(f'<div class="train{c}" style="--d:{d}" aria-hidden="true"><span>{n}<svg viewBox="0 0 8 12"><path d="M2 2l4 4-4 4"/></svg></span></div>' for n, d, c in TRAINS)
    return f'<div class="rail">{st}{tr}</div>'


art = lambda name: (ROOT / "scripts/irpin" / f"{name}.svg").read_text(encoding="utf-8")


def page(l):
    t = T[l]
    url = BASE + t["path"]
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": t["name"], "operatingSystem": "iOS 17", "applicationCategory": "TravelApplication", "url": url,
          "image": BASE + "/irpin/img/icon-512.png", "description": t["desc"], "inLanguage": ["uk", "en"], "installUrl": t["store"],
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "UAH"}, "author": {"@type": "Person", "name": "Viacheslav Munister", "url": BASE + "/"}}
    og = f"{BASE}/irpin/img/look/{l}/og.jpg?v={V}"
    n, wt, wp = t["walks"]
    faces = "".join(f'<img src="{IMG}{f}.webp?v={V}" alt="{e(a)}" width="480" height="600" loading="lazy" decoding="async">' for f, a in t["faces"])
    qh, qs = t["quiet"]
    li = lambda xs: "".join(f'<li><a href="{t["path"]}{a}">{e(b)}</a></li>' for a, b in xs)
    return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{BASE}/irpin/">
<link rel="alternate" hreflang="uk" href="{BASE}/irpin/uk/">
<link rel="alternate" hreflang="x-default" href="{BASE}/irpin/">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="icon" href="/irpin/img/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" href="/irpin/img/favicon.svg?v=3" type="image/svg+xml">
<link rel="icon" href="/irpin/img/favicon-192.png?v=3" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/irpin/img/icon-180.png" sizes="180x180">
<meta name="theme-color" content="#0b0a09">
<meta name="color-scheme" content="dark">
<meta name="apple-itunes-app" content="app-id=6818606012, app-argument={url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{e(t["name"])}">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t["title"])}">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og}">
<link rel="preload" href="/irpin/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/irpin/look.css?v={V}">
</head>
<body class="look">
<a class="skip-link" href="#main">{e(t["skip"])}</a>
{head(t).replace("@OTHER@", t["other"])}
<main id="main">
<section class="sky">
  <div class="city">{pic("city", 2400, 1500, eager=True)}</div>
  <div class="wrap">
    <div>
      <h1>{"".join(f"<span>{e(x)}</span>" for x in t["h1"])}</h1>
      <p class="say">{tie(t["say"])}</p>
      {stores(t)}
    </div>
    <div class="device">
      <button class="heron" type="button" aria-label="{e(t["heron"])}"><img class="body" src="{IMG}heron-body.webp" alt="" width="650" height="609"><img class="head on" data-h="y0" src="{IMG}heron-y0.webp" alt="" width="650" height="395"></button>
      <div class="crop">{shot(l, "home", eager=True)}</div>
    </div>
  </div>
</section>
<div class="wrap plates">
  <section class="plate dusk board" id="transport">{words(l, "transport")}{rail(l)}</section>
  <section class="plate five pine">{words(l, "buses")}<div class="view">{shot(l, "modes")}</div></section>
  <section class="plate seven amber power" id="power">{words(l, "power")}<div class="in">{cut(l, "power")}</div></section>
</div>
<section class="siren" id="shelter">
  <div class="city">{pic("dark", 2400, 1500)}</div>{art("shelters")}
  <div class="wrap"><div><h2>{tie(t["alarm"][0])}</h2><p>{tie(t["alarm"][1])}</p><p>{tie(t["alarm"][2])}</p></div><div class="view">{shot(l, "alarm")}</div></div>
</section>
<div class="wrap plates">
  <section class="plate river map" id="map"><h2>{tie(t["map"][0])}</h2><p><b>{t["map"][1]}</b>{tie(t["map"][2])}</p><div class="view">{shot(l, "map")}</div><p>{tie(t["map"][3])}</p></section>
  <section class="plate scene" id="services"><div class="bg">{pic("cnap", 1206, 1530, small=False)}</div>{words(l, "services")}<div class="view">{shot(l, "services")}</div></section>
  <section class="plate ivory bill" id="wallet">{words(l, "wallet")}<div class="in">{cut(l, "utilities")}</div></section>
  <section class="plate half moss count">{art("route")}<b>{n}</b><div class="txt"><h2>{tie(wt)}</h2><p>{tie(wp)}</p></div></section>
  <section class="plate half lit"><div class="faces">{faces}</div><div class="txt"><h2>{tie(t["lit"][0])}</h2><p>{tie(t["lit"][1])}</p></div></section>
</div>
<section class="wrap quiet">
  <h2>{tie(qh)}</h2>
  <div class="cols">{"".join(f"<p><strong>{tie(a)}</strong>{tie(b)}</p>" for a, b in qs)}</div>
</section>
<section class="last">
  <div class="bg">{pic("station", 1520, 900)}</div>
  <div class="wrap"><h2>{tie(t["last"])}</h2>{stores(t)}</div>
</section>
</main>
<footer class="end"><div class="wrap">
  <div><p>{tie(t["note"])}</p><p>© 2026 <a href="{t["author"][0]}">{e(t["author"][1])}</a></p></div>
  <ul>{li(t["links"])}<li><a href="mailto:{MAIL}">{MAIL}</a></li></ul>
  <ul>{li(t["legal"])}</ul>
</div></footer>
<script src="/irpin/look.js?v={V}" defer></script>
</body>
</html>
'''


LOOK = f'<link rel="stylesheet" href="/irpin/look.css?v={V}">'


def dress(path, l):
    """Стара сторінка розділу: нова шапка, look.css після irpin.css, клас `sub`."""
    s = path.read_text(encoding="utf-8")
    t = T[l]
    alt = re.search(r'hreflang="%s" href="https://munister\.com([^"]+)"' % ("en" if l == "uk" else "uk"), s)
    top = head(t, home=False).replace("@OTHER@", alt[1] if alt else t["other"])
    s = re.sub(r'\n?<link rel="stylesheet" href="/irpin/look\.css[^>]*>', "", s)
    s = re.sub(r'(<link rel="stylesheet" href="/irpin/irpin\.css[^>]*>)', r"\1\n" + LOOK, s, count=1)
    s = re.sub(r"<body[^>]*>", '<body class="look sub">', s, count=1)
    s = re.sub(r'<header class="(?:site-head|top)">.*?</header>', lambda _: top, s, count=1, flags=re.S)
    s = s.replace('name="theme-color" content="#0c0f0e"', 'name="theme-color" content="#0b0a09"')
    path.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    for l in T:
        d = OUT / ("uk" if l == "uk" else "")
        (d / "index.html").write_text(page(l), encoding="utf-8")
        for sub in ("how", "screens", "privacy", "terms", "licenses", "support", "android"):
            dress(d / sub / "index.html", l)
        print(l, "готово")
