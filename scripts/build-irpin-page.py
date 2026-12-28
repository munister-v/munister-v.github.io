#!/usr/bin/env python3
"""Лендинг «Ірпінь Сіті»: місто-макет, знятий як кіно. /irpin/ і /irpin/uk/.

    python3 scripts/build-irpin-page.py

Тексти - тут, вигляд - irpin/film.css, плівка - irpin/film.js, кадри - irpin/film/ (рахує Blender: ~/dev/irpin/tools/maquette,
пакує pack.py; перший кадр кожної сцени лежить у irpin/film/still/ - для старту й для браузерів без WebGL2). <head> береться з готової сторінки.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "irpin"
V = 3  # підняти, коли змінюються film.css, film.js чи кадри
APPLE = re.search(r"APPLE = '(.*?)'\n", (ROOT / "scripts/build-irpin.py").read_text(encoding="utf-8"))[1]
e = html.escape
tie = lambda s: re.sub(r"(?<![\w’'])([\w’']{1,3}) (?=\S)", "\\1\u00a0", e(s, quote=False)).replace(" –", "\u00a0–")

T = {
    "en": dict(
        path="/irpin/", other="/irpin/uk/", lang="Українською", code="uk", skip="Skip to content", name="Irpin City",
        store="https://apps.apple.com/ua/app/irpin-city/id6818606012", ios="Download on the App Store", get="Download",
        nav=[("#transport", "Transport"), ("#power", "Power"), ("#map", "Map"), ("#services", "Services"), ("#wallet", "Wallet")],
        h1=["When’s the train?", "Is the power on?", "Shelter nearby?"],
        say="Irpin City answers on its first screen. Free, with no ads and no sign-up.",
        train=("See where the train is now", "Every train between Klavdiieve and Kyiv, on the map by the timetable."),
        board=("To Kyiv", "From Kyiv", "in {m} min", "in {h} h {m} min", "now", "Departures from Irpin"),
        power=("The power schedule for your queue", "The DTEK schedule for Irpin. A reminder comes half an hour before the power goes off."),
        alarm=("The nearest shelter and the way to it", "An address, the walking time and an arrow that works offline. Alerts arrive as notifications, but go by the sirens.",
               "Every light is a real shelter.", "Point at the town.", "Tap the town.", "m"),
        map=("Every building, floor by floor", "451 places on the map: cafés, pharmacies, cash machines. One tap leaves only what is open."),
        hall=("Fewer trips to the service centre", "The room, the phone number and the papers to bring for twelve situations, from registering an address to a pension.", "Service centre", "2-A Shevchenka St", "Mon–Fri 8:00–16:00"),
        walk=("50 walks and cycle routes", "Through the town, along the river, into the forest. A prompt at every turn, GPX for your watch."),
        app=[("home", "All on the first screen", "The train, power, shelter, open venues."), ("modes", "The minibus to the metro", "Numbers, fares, how often they run. The quickest one first."),
             ("map", "Open this minute", "Cafés, pharmacies and cash machines you can walk into now."), ("services", "A service centre booking", "Pick a service and send the request.")],
        bill=("Utility bills that add themselves up", "Enter the meter readings, get the month at Irpin’s tariffs.", "Utilities: the total for the month", "Power outage schedule"),
        lit=("Rylsky, Tychyna and Dovzhenko wrote here", "Fifteen writers of Irpin: their lives, with sources, and a walk past their addresses.", ["Maksym Rylsky", "Pavlo Tychyna", "Oleksandr Dovzhenko"]),
        quiet=("Your wallet and documents stay on the phone", [("No account", "The app works as soon as it is installed. There is nothing to sign in to."), ("What is sent", "Only what you type in yourself: a service centre booking or a report about a problem in town. A booking is deleted 30 days after the date of the visit."), ("No ads, no tracking", "No analytics, no advertising identifiers and no third-party trackers.")]),
        last="Install it while you wait for the train",
        live=dict(min="{m} min", hour="{h} h {m} min", train="The train to Kyiv leaves in {x}", here="The train to Kyiv is leaving now", on="Power is on until {x}", off="No power until {x}", dark="No power for the rest of today", clear="No outages before midnight", may="An outage is possible at {x}", maynow="An outage is possible now", next="tomorrow", queue="Your queue", day="Power by the hour, queue {q}",
                  shelter="{x} to the shelter", metre="m", open="451 places on the map. At least {x} are open right now.", hall="The service centre is open until {x}", hallnext="The service centre opens {x}", days=["on Monday at 8:00", "tomorrow at 8:00", "today at 8:00"], last="The train leaves in {x}.\nTime to install."),
        author=("/", "Viacheslav Munister"), links=[("/irpin/how/", "How it works"), ("/irpin/support/", "Support")], legal=[("/irpin/privacy/", "Privacy Policy"), ("/irpin/terms/", "Terms of Use"), ("/irpin/licenses/", "Licences")],
        osm="Town outlines © OpenStreetMap contributors"),
    "uk": dict(
        path="/irpin/uk/", other="/irpin/", lang="English", code="en", skip="До вмісту", name="Ірпінь Сіті",
        store="https://apps.apple.com/ua/app/%D1%96%D1%80%D0%BF%D1%96%D0%BD%D1%8C-%D1%81%D1%96%D1%82%D1%96/id6818606012?l=uk", ios="Завантажити в App Store", get="Завантажити",
        nav=[("#transport", "Транспорт"), ("#power", "Світло"), ("#map", "Мапа"), ("#services", "Послуги"), ("#wallet", "Гаманець")],
        h1=["Коли електричка?", "Чи буде світло?", "Де укриття?"],
        say="Ірпінь Сіті відповідає з першого екрана. Безкоштовно, без реклами й реєстрації.",
        train=("Видно, де зараз електричка", "Усі поїзди від Клавдієвого до Києва на мапі за розкладом."),
        board=("До Києва", "З Києва", "за {m} хв", "за {h} год {m} хв", "зараз", "Відправлення з Ірпеня"),
        power=("Графік світла для вашої черги", "Графік ДТЕК для Ірпеня. За пів години до вимкнення прийде нагадування."),
        alarm=("Найближче укриття й дорога до нього", "Адреса, час пішки й стрілка, що працює без мережі. Про тривогу приходить сповіщення, але орієнтуйтеся на сирени.",
               "Кожен вогник – справжнє укриття.", "Наведіть на місто.", "Торкніться міста.", "м"),
        map=("Кожен будинок із поверхами", "451 місце на мапі: кав’ярні, аптеки, банкомати. Одним дотиком лишаються тільки відчинені."),
        hall=("ЦНАП без зайвого походу", "Кабінет, телефон і потрібні документи для дванадцяти ситуацій, від прописки до пенсії.", "ЦНАП", "вул. Шевченка, 2-А", "Пн–Пт 8:00–16:00"),
        walk=("50 прогулянок і веломаршрутів", "Містом, уздовж річки, у ліс. Підказка на кожному повороті, GPX для годинника."),
        app=[("home", "Усе на першому екрані", "Електричка, світло, укриття, відчинені заклади."), ("modes", "Маршрутка до метро", "Номери, ціна, інтервал. Найшвидша – перша."),
             ("map", "Відчинено цієї хвилини", "Кав’ярні, аптеки й банкомати, куди можна зайти зараз."), ("services", "Запис до ЦНАП", "Оберіть послугу й надішліть заявку.")],
        bill=("Комуналка рахується сама", "Впишіть показники – і сума за місяць готова, за тарифами Ірпеня.", "Комуналка: сума за місяць", "Графік відключень світла"),
        lit=("Тут писали Рильський, Тичина й Довженко", "П’ятнадцять письменників Ірпеня: життєписи з джерелами й прогулянка їхніми адресами.", ["Максим Рильський", "Павло Тичина", "Олександр Довженко"]),
        quiet=("Гаманець і документи не покидають телефон", [("Акаунта немає", "Застосунок працює одразу після встановлення, входити нікуди не треба."), ("Що надсилається", "Лише те, що ви самі вписали: заявка до ЦНАП або звернення про проблему в місті. Заявка видаляється через 30 днів після дати візиту."), ("Реклами й стеження немає", "Жодної аналітики, рекламних ідентифікаторів і сторонніх трекерів.")]),
        last="Встановіть, поки чекаєте на електричку",
        live=dict(min="{m} хв", hour="{h} год {m} хв", train="Електричка до Києва через {x}", here="Електричка до Києва рушає", on="Світло є до {x}", off="Світла немає до {x}", dark="Сьогодні світла вже не буде", clear="До півночі без відключень", may="Можливе відключення о {x}", maynow="Зараз можливе відключення", next="завтра", queue="Ваша черга", day="Світло по годинах, черга {q}",
                  shelter="До укриття {x}", metre="м", open="451 місце на мапі. Зараз відчинено щонайменше {x}.", hall="ЦНАП відчинено до {x}", hallnext="ЦНАП відчинять {x}", days=["у понеділок о 8:00", "завтра о 8:00", "сьогодні о 8:00"], last="Електричка через {x}.\nВстигнете."),
        author=("/uk/", "Вʼячеслав Муністер"), links=[("/irpin/uk/how/", "Як це працює"), ("/irpin/uk/support/", "Підтримка")], legal=[("/irpin/uk/privacy/", "Політика конфіденційності"), ("/irpin/uk/terms/", "Умови використання"), ("/irpin/uk/licenses/", "Ліцензії")],
        osm="Контури міста © учасники OpenStreetMap"),
}


def still(name, first=False):
    load = 'fetchpriority="high"' if first else 'loading="lazy" decoding="async"'
    return (f'<picture class="still"><source media="(max-aspect-ratio:68/100)" srcset="/irpin/film/still/{name}-s.webp?v={V}">'
            f'<img src="/irpin/film/still/{name}.webp?v={V}" alt="" width="1600" height="900" {load}></picture>')


def scene(shot, ident, inner, first=False, size="", span=(0, 1)):
    cls = "scene" + (f" {size}" if size else "")
    return f'<section class="{cls}" data-shot="{shot}" data-from="{span[0]}" data-to="{span[1]}"{f" id={chr(34)}{ident}{chr(34)}" if ident else ""}><div class="pin">{still(shot + LANG if shot in ('phone', 'room') else shot, first)}{inner}</div></section>'


def body(l):
    global LANG
    t, LANG = T[l], f'-{l}'
    pill = f'<a class="pill" href="{t["store"]}" rel="noopener">{APPLE}{e(t["ios"])}</a>'
    say = lambda k, extra="": f'<div class="say"><h2>{tie(t[k][0])}</h2><p>{tie(t[k][1])}</p>{extra}</div>'
    tabs = "".join(f'<li><img src="/irpin/img/look/{l}/{n}.webp?v=3" alt="" width="780" height="1696" loading="lazy" decoding="async"><h2>{tie(h)}</h2><p>{tie(p)}</p></li>' for n, h, p in (*t["app"], ("bill", *t["bill"][:2])))
    li = lambda xs: "".join(f'<li><a href="{a}">{e(n)}</a></li>' for a, n in xs)
    b = t["board"]
    return f'''<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
<canvas id="town" aria-hidden="true"></canvas><div id="shade"></div>
<header class="top"><a class="brand" href="{t["path"]}"><img src="/irpin/img/icon-180.png" alt="" width="36" height="36">{e(t["name"])}</a><nav aria-label="{e(t["name"])}">{"".join(f'<a href="{a}">{e(n)}</a>' for a, n in t["nav"])}</nav><a class="lang" href="{t["other"]}" hreflang="{t["code"]}">{e(t["lang"])}</a><a class="pill small" href="{t["store"]}" rel="noopener">{e(t["get"])}</a></header>
<main id="main">
{scene("river", "", f'<div class="say open"><h1>{"".join(f"<span>{tie(x)}</span>" for x in t["h1"])}</h1><p>{tie(t["say"])}</p>{pill}</div>', first=True)}
{scene("bridge", "transport", say("train", f'<div class="board" hidden aria-label="{e(b[5])}" data-in="{e(b[2])}" data-far="{e(b[3])}" data-now="{e(b[4])}"><div><h3>{e(b[0])}</h3><ol></ol></div><div><h3>{e(b[1])}</h3><ol></ol></div></div>'), size="long")}
{scene("power", "power", say("power", f'<div class="queue" hidden><div class="day" role="img"></div><div class="pick"><span id="q">{e(t["live"]["queue"])}</span><div role="group" aria-labelledby="q"></div></div></div>'), size="long")}
{scene("shelter", "shelter", say("alarm", f'<p class="hint">{tie(t["alarm"][2])} <span class="do"><span class="mouse">{tie(t["alarm"][3])}</span><span class="touch">{tie(t["alarm"][4])}</span></span></p>'))}
{scene("floors", "map", say("map"), size="long")}
{scene("hall", "services", say("hall", f'<p class="hint">{e(t["hall"][3])}<br>{e(t["hall"][4])}</p>'))}
{scene("walk", "walks", say("walk"), size="long")}
<section class="scene flow" data-shot="walk" data-from="1" data-to="1"><div class="lit"><div class="faces">{"".join(f'<img src="/irpin/img/look/{n}.webp?v=2" alt="{e(a)}" width="480" height="600" loading="lazy" decoding="async">' for n, a in zip(("rylsky", "tychyna", "dovzhenko"), t["lit"][2]))}</div><div><h2>{tie(t["lit"][0])}</h2><p>{tie(t["lit"][1])}</p></div></div></section>
{scene("phone", "wallet", f'<div class="say"><ol class="tabs">{tabs}</ol></div>', size="tour")}
<section class="scene flow" data-shot="phone" data-from="1" data-to="1"><div class="quiet"><h2>{tie(t["quiet"][0])}</h2><div>{"".join(f"<p><b>{tie(a)}</b>{tie(p)}</p>" for a, p in t["quiet"][1])}</div></div></section>
{scene("room", "", f'<div class="say"><h2>{tie(t["last"])}</h2>{pill}</div>', size="long")}
</main>
<footer><p>© 2026 <a href="{t["author"][0]}">{e(t["author"][1])}</a></p><ul>{li(t["links"])}<li><a href="mailto:munister@outlook.com">munister@outlook.com</a></li></ul><ul>{li(t["legal"])}</ul><p class="osm"><a href="https://www.openstreetmap.org/copyright" rel="noopener">{e(t["osm"])}</a></p></footer>
<div id="tags" aria-hidden="true"><svg><path/></svg><p class="tag near" data-m="{e(t["alarm"][5])}"><b></b><span></span></p></div>
<script type="application/json" id="live">{json.dumps(t["live"], ensure_ascii=False)}</script>
<script src="/irpin/film.js?v={V}" type="module"></script>
</body>
</html>
'''


for l in T:
    f = OUT / ("uk" if l == "uk" else "") / "index.html"
    s = f.read_text(encoding="utf-8")
    h = s[:s.index("</head>")]
    h = re.sub(r'\n<link rel="(?:stylesheet|preload)"[^>]*>', "", h).rstrip()
    h = re.sub(r'(name="theme-color" content=")[^"]+', r"\g<1>#07100f", h)
    h += (f'\n<link rel="preload" href="/irpin/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="/irpin/film.css?v={V}">\n</head>\n')
    f.write_text(h + body(l), encoding="utf-8")
    print(l, len(h + body(l)))
