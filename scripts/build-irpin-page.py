#!/usr/bin/env python3
"""Лендинг «Ірпінь Сіті»: ніч над містом. /irpin/ і /irpin/uk/.

    python3 scripts/build-irpin-page.py

Тексти - тут, вигляд - irpin/flight.css, політ - irpin/flight.js, місто - irpin/city/ (дані: scripts/build-irpin-city.py,
знімки сцен для першого кадру й браузерів без WebGL2 - irpin/img/flight/). <head> береться з готової сторінки.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "irpin"
V = 1  # підняти, коли змінюються flight.css, flight.js, місто чи знімки
P = 1  # підняти, коли перезнято сцени
APPLE = re.search(r"APPLE = '(.*?)'\n", (ROOT / "scripts/build-irpin.py").read_text(encoding="utf-8"))[1]
e = html.escape
tie = lambda s: re.sub(r"(?<![\w’'])([\w’']{1,3}) (?=\S)", "\\1\u00a0", e(s, quote=False)).replace(" –", "\u00a0–")

T = {
    "en": dict(
        path="/irpin/", other="/irpin/uk/", lang="Українською", code="uk", skip="Skip to content", name="Irpin City",
        store="https://apps.apple.com/ua/app/irpin-city/id6818606012", ios="Download on the App Store", get="Download",
        nav=[("#transport", "Transport"), ("#power", "Power"), ("#map", "Map"), ("#services", "Services"), ("#wallet", "Wallet")],
        h1=["When is the train?", "Will there be power?", "Where is the shelter?"],
        say="Irpin City answers all three on its first screen. The app is free, with no ads and no sign-up.",
        train=("See where the train is now", "The line from Klavdiieve to Kyiv with every train that is on its way by the timetable."),
        board=("To Kyiv", "From Kyiv", "in {m} min", "in {h} h {m} min", "now", "Departures from Irpin"),
        power=("The power schedule for your queue", "Outages announced by DTEK for today and tomorrow. A reminder comes half an hour before the power goes off."),
        alarm=("The nearest shelter and the way to it", "Its address, the walking time and an arrow pointing the right way, which works without a connection too. Alerts and all-clears arrive as notifications, but go by the sirens.",
               "Every light is a real shelter in Irpin.", "Point anywhere to see the nearest one.", "Tap anywhere to see the nearest one.", "m"),
        map=("Every building, floor by floor", "451 places on the map: cafés, pharmacies, cash machines, parks. One tap leaves only what is open this minute."),
        hall=("Fewer trips to the service centre", "See whether it is open and until when. For twelve situations, from registering an address to a pension, the app lists the room, the phone number and the papers to bring.", "Service centre", "2-A Shevchenka St", "Mon–Fri 8:00–16:00"),
        walk=("50 walks and cycle routes", "Through the town, along the river and into the forest, with the climb shown and a prompt at every turn. A route can go to your watch as GPX."),
        app=[("home", "On the first screen", "The train to Kyiv, power, shelter and open venues."), ("modes", "Minibuses to your metro station", "Route numbers, the fare and how often they run, with the quickest way out first."),
             ("map", "Open this minute", "Cafés, pharmacies and cash machines, and only those that are open."), ("services", "A booking from the app", "Pick what you need and send a request to the service centre.")],
        bill=("Utility bills that add themselves up", "Enter your meter readings and the app works out the month at Irpin’s tariffs.", "Utilities: the total for the month", "Power outage schedule"),
        lit=("Rylsky, Tychyna and Dovzhenko wrote here", "Fifteen writers who lived and worked in Irpin: portraits, lives told with sources, and a walk past their addresses.", ["Maksym Rylsky", "Pavlo Tychyna", "Oleksandr Dovzhenko"]),
        quiet=("Your wallet and documents stay on the phone", [("No account", "The app works as soon as it is installed. There is nothing to sign in to."), ("What is sent", "Only what you type in yourself: a service centre booking or a report about a problem in town. A booking is deleted 30 days after the date of the visit."), ("No ads, no tracking", "No analytics, no advertising identifiers and no third-party trackers.")]),
        last="Install it while you wait for the train",
        author=("/", "Viacheslav Munister"), links=[("/irpin/how/", "How it works"), ("/irpin/support/", "Support")], legal=[("/irpin/privacy/", "Privacy Policy"), ("/irpin/terms/", "Terms of Use"), ("/irpin/licenses/", "Licences")],
        osm="Town outlines © OpenStreetMap contributors"),
    "uk": dict(
        path="/irpin/uk/", other="/irpin/", lang="English", code="en", skip="До вмісту", name="Ірпінь Сіті",
        store="https://apps.apple.com/ua/app/%D1%96%D1%80%D0%BF%D1%96%D0%BD%D1%8C-%D1%81%D1%96%D1%82%D1%96/id6818606012?l=uk", ios="Завантажити в App Store", get="Завантажити",
        nav=[("#transport", "Транспорт"), ("#power", "Світло"), ("#map", "Мапа"), ("#services", "Послуги"), ("#wallet", "Гаманець")],
        h1=["Коли електричка?", "Чи буде світло?", "Де укриття?"],
        say="Ірпінь Сіті відповідає на це з першого екрана. Застосунок безкоштовний, без реклами й реєстрації.",
        train=("Видно, де зараз електричка", "Лінія від Клавдієвого до Києва з усіма поїздами, що в дорозі за розкладом."),
        board=("До Києва", "З Києва", "за {m} хв", "за {h} год {m} хв", "зараз", "Відправлення з Ірпеня"),
        power=("Графік світла для вашої черги", "Оголошені відключення ДТЕК на сьогодні й завтра. За пів години до вимкнення прийде нагадування."),
        alarm=("Найближче укриття й дорога до нього", "Адреса, час пішки й стрілка в потрібний бік, що працює й без мережі. Про тривогу й відбій приходить сповіщення, але орієнтуйтеся на сирени.",
               "Кожен вогник – справжнє укриття Ірпеня.", "Наведіть будь-куди, щоб побачити найближче.", "Торкніться будь-де, щоб побачити найближче.", "м"),
        map=("Кожен будинок із поверхами", "451 місце на мапі: кав’ярні, аптеки, банкомати, парки. Одним дотиком лишається тільки те, що відчинено цієї хвилини."),
        hall=("ЦНАП без зайвого походу", "Видно, чи він відчинений і до котрої. Для дванадцяти ситуацій, від прописки до пенсії, вказано кабінет, телефон і документи, які взяти.", "ЦНАП", "вул. Шевченка, 2-А", "Пн–Пт 8:00–16:00"),
        walk=("50 прогулянок і веломаршрутів", "Містом, уздовж річки й у ліс, з профілем висот і підказками на поворотах. Маршрут можна забрати на годинник у GPX."),
        app=[("home", "На першому екрані", "Електричка до Києва, світло, укриття й відчинені заклади."), ("modes", "Маршрутки до вашої станції метро", "Номери, ціна й інтервал, а найшвидший виїзд – першим."),
             ("map", "Відчинено цієї хвилини", "Кав’ярні, аптеки й банкомати, і тільки ті, що працюють."), ("services", "Запис просто із застосунку", "Оберіть, що потрібно, і надішліть заявку до ЦНАП.")],
        bill=("Комуналка рахується сама", "Впишіть показники лічильників, і застосунок порахує суму за місяць за тарифами Ірпеня.", "Комуналка: сума за місяць", "Графік відключень світла"),
        lit=("Тут писали Рильський, Тичина й Довженко", "П’ятнадцять письменників, які жили й працювали в Ірпені: портрети, життєписи з джерелами та прогулянка їхніми адресами.", ["Максим Рильський", "Павло Тичина", "Олександр Довженко"]),
        quiet=("Гаманець і документи не покидають телефон", [("Акаунта немає", "Застосунок працює одразу після встановлення, входити нікуди не треба."), ("Що надсилається", "Лише те, що ви самі вписали: заявка до ЦНАП або звернення про проблему в місті. Заявка видаляється через 30 днів після дати візиту."), ("Реклами й стеження немає", "Жодної аналітики, рекламних ідентифікаторів і сторонніх трекерів.")]),
        last="Встановіть, поки чекаєте на електричку",
        author=("/uk/", "Вʼячеслав Муністер"), links=[("/irpin/uk/how/", "Як це працює"), ("/irpin/uk/support/", "Підтримка")], legal=[("/irpin/uk/privacy/", "Політика конфіденційності"), ("/irpin/uk/terms/", "Умови використання"), ("/irpin/uk/licenses/", "Ліцензії")],
        osm="Контури міста © учасники OpenStreetMap"),
}


def still(name, first=False):
    load = 'fetchpriority="high"' if first else 'loading="lazy" decoding="async"'
    return (f'<picture class="still"><source media="(max-aspect-ratio:9/10)" srcset="/irpin/img/flight/{name}-s.webp?v={P}">'
            f'<img src="/irpin/img/flight/{name}.webp?v={P}" alt="" width="1920" height="1200" {load}></picture>')


def scene(shot, ident, inner, first=False, dim=False, long=False):
    cls = "scene" + (" long" if long else "") + (" veil" if dim else "")
    return f'<section class="{cls}" data-shot="{shot}"{f" id={chr(34)}{ident}{chr(34)}" if ident else ""}><div class="pin">{still(shot, first)}{inner}</div></section>'


def body(l):
    t = T[l]
    pill = f'<a class="pill" href="{t["store"]}" rel="noopener">{APPLE}{e(t["ios"])}</a>'
    say = lambda k, extra="": f'<div class="say"><h2>{tie(t[k][0])}</h2><p>{tie(t[k][1])}</p>{extra}</div>'
    cards = lambda n, alt: f'<img class="card" src="/irpin/img/look/{l}/card-{n}.webp?v=2" alt="{e(alt)}" loading="lazy" decoding="async">'
    phones = "".join(f'<figure><img src="/irpin/img/look/{l}/{n}.webp?v=2" alt="{e(h)}" width="780" height="1696" loading="lazy" decoding="async"><figcaption><b>{tie(h)}</b>{tie(p)}</figcaption></figure>' for n, h, p in t["app"])
    li = lambda xs: "".join(f'<li><a href="{a}">{e(n)}</a></li>' for a, n in xs)
    b = t["board"]
    return f'''<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
<canvas id="town" aria-hidden="true"></canvas>
<header class="top"><a class="brand" href="{t["path"]}"><img src="/irpin/img/icon-180.png" alt="" width="36" height="36">{e(t["name"])}</a><nav aria-label="{e(t["name"])}">{"".join(f'<a href="{a}">{e(n)}</a>' for a, n in t["nav"])}</nav><a class="lang" href="{t["other"]}" hreflang="{t["code"]}">{e(t["lang"])}</a><a class="pill small" href="{t["store"]}" rel="noopener">{e(t["get"])}</a></header>
<main id="main">
{scene("dusk", "", f'<div class="say"><h1>{"".join(f"<span>{tie(x)}</span>" for x in t["h1"])}</h1><p>{tie(t["say"])}</p>{pill}</div>', first=True)}
{scene("train", "transport", say("train", f'<div class="board" hidden aria-label="{e(b[5])}" data-in="{e(b[2])}" data-far="{e(b[3])}" data-now="{e(b[4])}"><div><h3>{e(b[0])}</h3><ol></ol></div><div><h3>{e(b[1])}</h3><ol></ol></div></div>'))}
{scene("power", "power", say("power"), long=True)}
{scene("alarm", "shelter", say("alarm", f'<p class="hint">{tie(t["alarm"][2])} <span class="do"><span class="mouse">{tie(t["alarm"][3])}</span><span class="touch">{tie(t["alarm"][4])}</span></span></p>'), long=True)}
{scene("map", "map", say("map"))}
{scene("hall", "services", say("hall"))}
{scene("walk", "walks", say("walk"), long=True)}
<section class="scene veil flow" data-shot="over" id="wallet"><div class="app">{phones}<figure class="pair"><div>{cards("power", t["bill"][3])}{cards("utilities", t["bill"][2])}</div><figcaption><b>{tie(t["bill"][0])}</b>{tie(t["bill"][1])}</figcaption></figure></div>
<div class="lit"><div class="faces">{"".join(f'<img src="/irpin/img/look/{n}.webp?v=2" alt="{e(a)}" width="480" height="600" loading="lazy" decoding="async">' for n, a in zip(("rylsky", "tychyna", "dovzhenko"), t["lit"][2]))}</div><div><h2>{tie(t["lit"][0])}</h2><p>{tie(t["lit"][1])}</p></div></div>
<div class="quiet"><h2>{tie(t["quiet"][0])}</h2><div>{"".join(f"<p><b>{tie(a)}</b>{tie(p)}</p>" for a, p in t["quiet"][1])}</div></div></section>
{scene("dawn", "", f'<div class="say"><h2>{tie(t["last"])}</h2>{pill}</div>', long=True)}
</main>
<footer><p>© 2026 <a href="{t["author"][0]}">{e(t["author"][1])}</a></p><ul>{li(t["links"])}<li><a href="mailto:munister@outlook.com">munister@outlook.com</a></li></ul><ul>{li(t["legal"])}</ul><p class="osm"><a href="https://www.openstreetmap.org/copyright" rel="noopener">{e(t["osm"])}</a></p></footer>
<div id="tags" aria-hidden="true"><svg><path/></svg><p class="tag near" data-m="{e(t["alarm"][5])}"><b></b><span></span></p><p class="tag hall"><b>{e(t["hall"][2])}</b><span>{e(t["hall"][3])}<br>{e(t["hall"][4])}</span></p></div>
<script src="/irpin/flight.js?v={V}" type="module"></script>
</body>
</html>
'''


for l in T:
    f = OUT / ("uk" if l == "uk" else "") / "index.html"
    s = f.read_text(encoding="utf-8")
    h = s[:s.index("</head>")]
    h = re.sub(r'\n<link rel="(?:stylesheet|preload)"[^>]*>', "", h).rstrip()
    h = re.sub(r'(name="theme-color" content=")[^"]+', r"\g<1>#0a1020", h)
    h += (f'\n<link rel="preload" href="/irpin/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="/irpin/flight.css?v={V}">\n</head>\n')
    f.write_text(h + body(l), encoding="utf-8")
    print(l, len(h + body(l)))
