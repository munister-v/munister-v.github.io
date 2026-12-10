#!/usr/bin/env python3
"""Собирает /epris/ и /epris/uk/ – каталог EPRIS в вёрстке спецвыпусков.

Меняется только <main>…</main> и подключение стилей; шапка страницы
(мета, hreflang, JSON-LD) остаётся как есть. Запуск: python3 scripts/build-epris.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS_V = 3
IMG = "/epris/img"
EXT = 'target="_blank" rel="noopener"'
APP = "https://apps.apple.com/us/app/epris-journal/id6815797964"
TELE = "https://apps.apple.com/us/app/teleepris/id6835187288"
ARCH = "https://apps.apple.com/us/app/architectura-italy-drawn/id6816227873"

T = {
 "en": {
  "home": "/epris/", "other": ("/epris/uk/", "uk", "Українською"),
  "catalogue": "Catalogue · December 2026",
  "title": "One journal. Seven ways in.",
  "sub": "Journal · App · Daily · Museum · Publishing · teleepris · Studio",
  "by": ("Viacheslav Munister & Maria Ivanova", "Edited in Milan"),
  "cover_cap": "Jimmy Delatour, special issue, page 16",
  "cover_alt": "A full-page photograph from the EPRIS special issue on Jimmy Delatour",
  "contents": "Contents",
  "nums": [("97", "essays and interviews"), ("8", "languages in the archive"), ("55", "halls in the museum"),
           ("760", "works by 399 artists"), ("11", "printed issues"), ("3", "apps on the App Store")],
  "dear": "Dear readers,",
  "letter": ["EPRIS is an independent journal of art, architecture and design, and everything that grew around it: an app for iPhone and iPad, a daily edition, a museum open at any hour, a publishing house, a messenger and a studio in Milan.",
             "This catalogue shows them one after another."],
  "sign": ("Viacheslav Munister & Maria Ivanova", "EPRIS"),
  "s": {
   "journal": dict(kick="EPRIS Journal", h="Long reads, set like a magazine.",
     lede="Interviews with artists, architects and designers, essays and reviews.",
     body="Every piece is edited by hand, with full-size photographs and their credits.",
     facts=[("Interviews", "Long conversations, question and answer, with the work shown large."),
            ("Eight languages", "Much of the archive also reads in Ukrainian, Italian, German, French, Spanish, Turkish and Russian."),
            ("In brief", "Who the person is, what they made and why it matters, at the end of a piece."),
            ("Special issues", "The best interviews become printed issues of 24 to 28 pages.")],
     go=[("eprisjournal.com", "https://eprisjournal.com/")],
     cap="The Meaning Behind the Matter. Interview with Jimmy Delatour, special issue, page 4",
     alt="The opening page of the interview with Jimmy Delatour"),
   "app": dict(kick="EPRIS for iPhone and iPad", h="The journal, made for the hand.",
     lede="A native app with type set for the screen.",
     body="Photographs open full screen and every piece can be kept for reading offline.",
     facts=[("Read", "The front page, today’s piece and the latest, with a reading time for each."),
            ("Explore", "Search the whole journal and browse by art, interview, architecture, culture or design."),
            ("Offline", "Save a piece and it stays on the phone with its photographs."),
            ("Advent", "Twenty-four doors in December, from Cyprus to Milan to St Petersburg.")],
     go=[("EPRIS on the App Store", APP)], small="For iPhone and iPad. Free. Reading needs no account.",
     cap="Today, an interview and the advent journey", alts=["Today", "An interview", "Advent journey"]),
   "daily": dict(kick="EPRIS Daily", h="Something short, every day.",
     lede="A short piece on a show, an object or a building, every morning.",
     body="A separate daily edition with its own editor and archive.",
     facts=[("A few minutes", "One subject, a few pictures, read on the way."),
            ("Its own site", "daily.eprisjournal.com, with its own editor and archive.")],
     go=[("daily.eprisjournal.com", "https://daily.eprisjournal.com/")],
     cap="daily.eprisjournal.com", alts=["EPRIS Daily on a phone"]),
   "museum": dict(kick="EPRIS Museum", h="A museum that never closes.",
     lede="Halls of painting, sculpture and photography from open collections, hung in order.",
     body="Under every work: the artist, the date, the licence and where the original lives.",
     facts=[("55 halls", "Walk the route from the first hall to the last, or open any room."),
            ("The wall", "Every work at its true size, side by side."),
            ("399 artists", "From A to Z, each with their works in the museum."),
            ("Architectura", "The museum’s app for iPhone and iPad: 47 measured drawings of Italian architecture.")],
     go=[("museum.eprisjournal.com", "https://museum.eprisjournal.com/"), ("Architectura on the App Store", ARCH)],
     cap="Paul Gauguin, In the Waves (Dans les Vagues), 1889. The Cleveland Museum of Art, public domain",
     alt="Paul Gauguin, In the Waves: a woman diving into green and red waves"),
   "publishing": dict(kick="EPRIS Publishing", h="From the interview to the printed issue.",
     lede="Books, exhibition catalogues and special issues, from the manuscript to the print shop.",
     facts=[("Print-ready", "A4 pages with bleed for the print shop, and a lighter PDF for reading."),
            ("Leaf through", "Every issue opens as a book in the browser, on a phone too.")],
     go=[("Every issue", "https://publishing.eprisjournal.com/"), ("The newest: Jimmy Delatour", "https://eprisjournal.com/delatour/")],
     cap="Jimmy Delatour, special issue, pages 20–21", alt="Pages 20 and 21 of the Jimmy Delatour special issue"),
   "tele": dict(kick="teleepris", h="Talk about it, privately.",
     lede="The EPRIS messenger, native on iPhone and also on the web.",
     body="Every message is encrypted on the device, so only the people in the chat can read it.",
     facts=[("End-to-end", "Messages, voice notes and files are encrypted before they leave the phone."),
            ("Calls", "Voice calls one to one and in groups, through the phone’s own call screen."),
            ("Plans", "Pick a show, offer a few times and let the chat choose."),
            ("Channels", "Follow the journal and other art news in the same app.")],
     go=[("teleepris on the App Store", TELE), ("tele.eprisjournal.com", "https://tele.eprisjournal.com/")],
     cap="A plan for a show and the chat list", alts=["A chat with a plan for a show", "The chat list"]),
   "studio": dict(kick="EPRIS Studio", h="A studio in Milan.",
     lede="An independent creative practice across art, architecture, design and culture.",
     body="Curatorial and exhibition concepts, art for spaces and editorial work, in Milan and abroad.",
     facts=[("Curating", "Concepts and exhibitions, from the idea to the opening."),
            ("Spaces", "Art chosen for a room and its light."),
            ("Editorial", "Texts, catalogues and printed matter for art.")],
     go=[("studio.eprisjournal.com", "https://studio.eprisjournal.com/")],
     cap="studio.eprisjournal.com", alts=["EPRIS Studio on a phone"]),
  },
  "back": ["A piece is written once. The site, the app, the daily edition and the printed issue all read it from the same place.",
           "The same black flower, the same type and the same quiet pages, from the browser to the print shop."],
  "links": [("eprisjournal.com", "https://eprisjournal.com/"), ("EPRIS on the App Store", APP),
            ("daily.eprisjournal.com", "https://daily.eprisjournal.com/"), ("museum.eprisjournal.com", "https://museum.eprisjournal.com/"),
            ("publishing.eprisjournal.com", "https://publishing.eprisjournal.com/"), ("teleepris on the App Store", TELE),
            ("tele.eprisjournal.com", "https://tele.eprisjournal.com/"), ("studio.eprisjournal.com", "https://studio.eprisjournal.com/")],
  "covers_names": ["Jimmy Delatour", "Ádám Dóra", "Miguel Ángel Romero", "Manuel Heywinkel", "Matteo Montani", "Yana Zatvarnytska"],
 },
 "uk": {
  "home": "/epris/uk/", "other": ("/epris/", "en", "English"),
  "catalogue": "Каталог · грудень 2026",
  "title": "Один журнал. Сім входів.",
  "sub": "Журнал · Застосунок · Daily · Музей · Видавництво · teleepris · Студія",
  "by": ("Viacheslav Munister & Maria Ivanova", "Редагується в Мілані"),
  "cover_cap": "Jimmy Delatour, спецвипуск, с. 16",
  "cover_alt": "Фотографія на всю сторінку зі спецвипуску EPRIS про Jimmy Delatour",
  "contents": "Зміст",
  "nums": [("97", "есеїв та інтерв’ю"), ("8", "мов в архіві"), ("55", "залів у музеї"),
           ("760", "робіт 399 художників"), ("11", "друкованих випусків"), ("3", "застосунки в App Store")],
  "dear": "Дорогі читачі,",
  "letter": ["EPRIS – незалежний журнал про мистецтво, архітектуру і дизайн і все, що виросло довкола нього: застосунок для iPhone і iPad, щоденний випуск, музей, відкритий будь-коли, видавництво, месенджер і студія в Мілані.",
             "У цьому каталозі вони йдуть один за одним."],
  "sign": ("Viacheslav Munister & Maria Ivanova", "EPRIS"),
  "s": {
   "journal": dict(kick="EPRIS Journal", h="Довгі тексти, зверстані як журнал.",
     lede="Інтерв’ю з художниками, архітекторами й дизайнерами, есеї та огляди.",
     body="Кожен текст редагують вручну, з великими фотографіями і їхніми авторами.",
     facts=[("Інтерв’ю", "Довгі розмови, питання й відповідь, роботи показані великими."),
            ("Вісім мов", "Багато текстів архіву є також українською, італійською, німецькою, французькою, іспанською, турецькою і російською."),
            ("Коротко", "Хто ця людина, що зробила і чому це важливо – наприкінці тексту."),
            ("Спецвипуски", "Найкращі інтерв’ю стають друкованими випусками на 24–28 сторінок.")],
     go=[("eprisjournal.com", "https://eprisjournal.com/")],
     cap="The Meaning Behind the Matter. Інтерв’ю з Jimmy Delatour, спецвипуск, с. 4",
     alt="Перша сторінка інтерв’ю з Jimmy Delatour"),
   "app": dict(kick="EPRIS для iPhone і iPad", h="Журнал, зроблений для руки.",
     lede="Нативний застосунок зі шрифтом, налаштованим для екрана.",
     body="Фотографії відкриваються на весь екран, і кожен текст можна читати без мережі.",
     facts=[("Читати", "Головна, текст дня і найновіше, з часом читання для кожного."),
            ("Огляд", "Пошук по всьому журналу і рубрики: мистецтво, інтерв’ю, архітектура, культура, дизайн."),
            ("Без мережі", "Збережений текст лишається на телефоні разом із фотографіями."),
            ("Адвент", "Двадцять чотири дверцята в грудні, від Кіпру до Мілана й Петербурга.")],
     go=[("EPRIS в App Store", APP)], small="Для iPhone і iPad. Безкоштовно. Для читання акаунт не потрібен.",
     cap="Головна, інтерв’ю і адвент", alts=["Головна", "Інтерв’ю", "Адвент"]),
   "daily": dict(kick="EPRIS Daily", h="Щось коротке, щодня.",
     lede="Короткий текст про виставку, річ або будівлю, щоранку.",
     body="Окремий щоденний випуск зі своєю редакцією і архівом.",
     facts=[("Кілька хвилин", "Одна тема, кілька фотографій, прочитати дорогою."),
            ("Свій сайт", "daily.eprisjournal.com зі своєю редакцією і архівом.")],
     go=[("daily.eprisjournal.com", "https://daily.eprisjournal.com/")],
     cap="daily.eprisjournal.com", alts=["EPRIS Daily на телефоні"]),
   "museum": dict(kick="EPRIS Museum", h="Музей, який ніколи не зачиняється.",
     lede="Зали живопису, скульптури і фотографії з відкритих колекцій, розвішані по порядку.",
     body="Під кожною роботою – автор, дата, ліцензія і де зберігається оригінал.",
     facts=[("55 залів", "Пройти маршрут від першого залу до останнього або відкрити будь-який."),
            ("Стіна", "Усі роботи в справжньому розмірі, поруч."),
            ("399 художників", "Від A до Z, у кожного – його роботи в музеї."),
            ("Architectura", "Застосунок музею для iPhone і iPad: 47 обмірних креслень італійської архітектури.")],
     go=[("museum.eprisjournal.com", "https://museum.eprisjournal.com/"), ("Architectura в App Store", ARCH)],
     cap="Поль Ґоґен, «У хвилях» (Dans les Vagues), 1889. Клівлендський музей мистецтв, суспільне надбання",
     alt="Поль Ґоґен, «У хвилях»: жінка пірнає в зелені й червоні хвилі"),
   "publishing": dict(kick="EPRIS Publishing", h="Від інтерв’ю до друкованого випуску.",
     lede="Книжки, каталоги виставок і спецвипуски, від рукопису до друкарні.",
     facts=[("Готове до друку", "Сторінки A4 з вильотами для друкарні і легший PDF для читання."),
            ("Погортати", "Кожен випуск відкривається книжкою в браузері, і на телефоні теж.")],
     go=[("Усі випуски", "https://publishing.eprisjournal.com/"), ("Найновіший: Jimmy Delatour", "https://eprisjournal.com/delatour/")],
     cap="Jimmy Delatour, спецвипуск, с. 20–21", alt="Сторінки 20 і 21 спецвипуску про Jimmy Delatour"),
   "tele": dict(kick="teleepris", h="Поговорити про це наодинці.",
     lede="Месенджер EPRIS: нативний на iPhone, а також у браузері.",
     body="Кожне повідомлення шифрується на пристрої, тож прочитати його можуть лише учасники чату.",
     facts=[("Наскрізне шифрування", "Повідомлення, голосові й файли шифруються ще на телефоні."),
            ("Дзвінки", "Голосові дзвінки вдвох і групою, через системний екран дзвінка."),
            ("Плани", "Обрати виставку, запропонувати кілька часів і дати чату вибрати."),
            ("Канали", "Журнал та інші новини мистецтва в тому самому застосунку.")],
     go=[("teleepris в App Store", TELE), ("tele.eprisjournal.com", "https://tele.eprisjournal.com/")],
     cap="План на виставку і список чатів", alts=["Чат із планом на виставку", "Список чатів"]),
   "studio": dict(kick="EPRIS Studio", h="Студія в Мілані.",
     lede="Незалежна творча практика в мистецтві, архітектурі, дизайні та культурі.",
     body="Кураторські й виставкові концепції, мистецтво для просторів і редакційна робота, у Мілані та за кордоном.",
     facts=[("Кураторство", "Концепції й виставки, від ідеї до відкриття."),
            ("Простори", "Мистецтво, дібране для кімнати та її світла."),
            ("Редакція", "Тексти, каталоги й друковані матеріали для мистецтва.")],
     go=[("studio.eprisjournal.com", "https://studio.eprisjournal.com/")],
     cap="studio.eprisjournal.com", alts=["EPRIS Studio на телефоні"]),
  },
  "back": ["Текст пишуть один раз. Сайт, застосунок, щоденний випуск і друкований номер беруть його з одного місця.",
           "Та сама чорна квітка, той самий шрифт і ті самі тихі сторінки, від браузера до друкарні."],
  "links": [("eprisjournal.com", "https://eprisjournal.com/"), ("EPRIS в App Store", APP),
            ("daily.eprisjournal.com", "https://daily.eprisjournal.com/"), ("museum.eprisjournal.com", "https://museum.eprisjournal.com/"),
            ("publishing.eprisjournal.com", "https://publishing.eprisjournal.com/"), ("teleepris в App Store", TELE),
            ("tele.eprisjournal.com", "https://tele.eprisjournal.com/"), ("studio.eprisjournal.com", "https://studio.eprisjournal.com/")],
  "covers_names": ["Jimmy Delatour", "Ádám Dóra", "Miguel Ángel Romero", "Manuel Heywinkel", "Matteo Montani", "Яна Затварницька"],
 },
}

COVERS = ["delatour", "dora", "romero", "heywinkel", "montani", "zatvarnytska"]
FLOWER = f'<img src="{IMG}/flower-ink.svg" alt="" width="13" height="13">'
FLOWER_W = f'<img src="{IMG}/flower.svg" alt="" width="13" height="13">'


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def pf(name, num, light=False):
    return (f'<div class="pf" aria-hidden="true"><span class="l">{FLOWER_W if light else FLOWER}EPRIS</span>'
            f'<span class="c">{esc(name)}</span><span class="r">{num:02d}</span></div>')


def go(links):
    return '<div class="go">' + "".join(f'<a href="{u}" {EXT}>{esc(t)} →</a>' for t, u in links) + "</div>"


def facts(rows):
    return '<dl class="facts">' + "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in rows) + "</dl>"


def text_page(sid, d, num):
    out = [f'<div class="pg txt"><div class="rv">',
           f'<p class="kick">{esc(d["kick"])}</p><h2 id="{sid}-h">{esc(d["h"])}</h2>',
           f'<p class="lede">{esc(d["lede"])}</p>']
    if d.get("body"):
        out.append(f'<p class="body">{esc(d["body"])}</p>')
    out.append(facts(d["facts"]))
    out.append(go(d["go"]))
    if d.get("small"):
        out.append(f'<p class="small">{esc(d["small"])}</p>')
    out.append(f'</div>{pf(d["kick"], num)}</div>')
    return "".join(out)


def screens_plate(cls, files, alts, cap, name, num, kind):
    imgs = "".join(f'<img src="{IMG}/cat/{f}-screen.webp?v=1" alt="{esc(a)}" width="720" height="{1290 if f in ("daily","museum","studio") else 1370}" loading="lazy" decoding="async">'
                   for f, a in zip(files, alts))
    light = cls in ("dark", "sky")
    return (f'<div class="pg plate {cls}"><figure><div class="screens {kind} rv">{imgs}</div>'
            f'<figcaption>{esc(cap)}</figcaption></figure>{pf(name, num, light)}</div>')


def image_plate(cls, src, w, h, alt, cap, name, num, light=False):
    return (f'<div class="pg plate {cls}"><figure><img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'
            f'<figcaption>{esc(cap)}</figcaption></figure>{pf(name, num, light)}</div>')


def build(lang):
    t = T[lang]
    s = t["s"]
    order = ["journal", "app", "daily", "museum", "publishing", "tele", "studio"]
    first = {k: 4 + 2 * i for i, k in enumerate(order)}
    oh, ol, on = t["other"]
    h = []
    h.append('<main class="site-main" id="main">\n<div class="cat">')
    # обложка
    h.append(f'<section class="spread cover" aria-labelledby="top-h">'
             f'<div class="pg tp"><div class="ctop"><span class="a">EPRIS</span><img src="{IMG}/flower-ink.svg" alt="" width="24" height="24">'
             f'<span class="c">{esc(t["catalogue"])}<br><a href="{oh}" hreflang="{ol}" lang="{ol}">{on}</a></span></div>'
             f'<h1 id="top-h">{esc(t["title"])}</h1><p class="sub">{esc(t["sub"])}</p>'
             f'<p class="by"><b>{esc(t["by"][0])}</b>{esc(t["by"][1])}</p></div>'
             + image_plate("dark", f"{IMG}/cat/page-16.webp?v=1", 1600, 2263, t["cover_alt"], t["cover_cap"], "Jimmy Delatour", 1, True).replace('loading="lazy"', 'fetchpriority="high"')
             + "</section>")
    # содержание и письмо
    toc = "".join(f'<li><a href="#{k}"><span class="n">{first[k]:02d}</span><span class="t">{esc(s[k]["kick"])}</span><span class="d">{esc(s[k]["h"])}</span></a></li>' for k in order)
    nums = "".join(f"<div><b>{n}</b>{esc(l)}</div>" for n, l in t["nums"])
    letter = "".join(f'<p class="body">{esc(p)}</p>' for p in t["letter"])
    h.append(f'<section class="spread" aria-labelledby="toc-h"><div class="pg txt"><div class="rv"><p class="kick">EPRIS</p>'
             f'<h2 id="toc-h">{esc(t["contents"])}</h2><ol class="toc">{toc}</ol></div>{pf(t["contents"], 2)}</div>'
             f'<div class="pg txt letter"><div class="rv"><p class="lede">{esc(t["dear"])}</p>{letter}'
             f'<p class="sign"><b>{esc(t["sign"][0])}</b>{esc(t["sign"][1])}</p><div class="nums">{nums}</div></div>{pf(t["contents"], 3)}</div></section>')

    def sec(k, left, right):
        h.append(f'<section class="spread" id="{k}" aria-labelledby="{k}-h">{left}{right}</section>')

    n = first
    d = s["journal"]
    sec("journal", text_page("journal", d, n["journal"]),
        image_plate("pale sheet", f"{IMG}/cat/page-04.webp?v=1", 1600, 2263, d["alt"], d["cap"], d["kick"], n["journal"] + 1))
    d = s["app"]
    sec("app", screens_plate("sky", ["app-home", "app-article", "app-xmas"], d["alts"], d["cap"], d["kick"], n["app"], "three"),
        text_page("app", d, n["app"] + 1))
    d = s["daily"]
    sec("daily", text_page("daily", d, n["daily"]),
        screens_plate("sand", ["daily"], d["alts"], d["cap"], d["kick"], n["daily"] + 1, "one"))
    d = s["museum"]
    sec("museum", image_plate("photo", f"{IMG}/cat/gauguin.webp?v=1", 1600, 2056, d["alt"], d["cap"], d["kick"], n["museum"]),
        text_page("museum", d, n["museum"] + 1))
    # издательство во всю ширину
    d = s["publishing"]
    covers = "".join(f'<li><a href="https://publishing.eprisjournal.com/" {EXT}><img src="{IMG}/covers/{c}.webp?v=1" alt="" width="420" height="594" loading="lazy" decoding="async"><span>{esc(nm)}</span></a></li>'
                     for c, nm in zip(COVERS, t["covers_names"]))
    h.append(f'<section class="spread" id="publishing" aria-labelledby="publishing-h"><div class="pg wide-pg">'
             f'<div class="head rv"><div><p class="kick">{esc(d["kick"])}</p><h2 id="publishing-h">{esc(d["h"])}</h2></div>'
             f'<div><p class="lede">{esc(d["lede"])}</p>{facts(d["facts"])}{go(d["go"])}</div></div>'
             f'<figure class="book rv"><div class="open"><img src="{IMG}/cat/page-20.webp?v=1" alt="{esc(d["alt"])}" width="1600" height="2263" loading="lazy" decoding="async">'
             f'<img src="{IMG}/cat/page-21.webp?v=1" alt="" width="1600" height="2263" loading="lazy" decoding="async"></div>'
             f'<figcaption>{esc(d["cap"])}</figcaption></figure>'
             f'<ul class="covers rv">{covers}</ul>{pf(d["kick"], n["publishing"])}</div></section>')
    d = s["tele"]
    sec("tele", text_page("tele", d, n["tele"]),
        screens_plate("dark", ["tele", "tele2"], d["alts"], d["cap"], d["kick"], n["tele"] + 1, "two"))
    d = s["studio"]
    sec("studio", screens_plate("pale", ["studio"], d["alts"], d["cap"], d["kick"], n["studio"], "one"),
        text_page("studio", d, n["studio"] + 1))
    # задняя обложка
    links = "".join(f'<li><a href="{u}" {EXT}>{esc(x)}</a></li>' for x, u in t["links"])
    back = "".join(f'<p class="t">{esc(p)}</p>' for p in t["back"])
    h.append(f'<section class="back" aria-label="EPRIS"><div class="rv">{back}</div>'
             f'<div class="mid"><img src="{IMG}/flower.svg" alt="" width="46" height="46"><span>EPRIS</span></div>'
             f'<ul class="links">{links}</ul>'
             f'<div class="fo"><span>© <span id="y"></span> Viacheslav Munister</span><a href="mailto:munister@outlook.com">munister@outlook.com</a></div></section>')
    h.append("</div>\n</main>")
    return "\n".join(h)


REVEAL = """<script>
(function(){var d=document.documentElement;if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
d.classList.add('rv');var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
var y=document.getElementById('y');if(y)y.textContent=new Date().getFullYear();})();
</script>"""


def main():
    for lang, rel in (("en", "epris/index.html"), ("uk", "epris/uk/index.html")):
        p = ROOT / rel
        src = p.read_text(encoding="utf-8")
        src, n = re.subn(r'<main class="site-main" id="main">.*?</main>', lambda m: build(lang), src, flags=re.S)
        assert n == 1, rel
        src = re.sub(r"/epris/epris\.css\?v=\d+", f"/epris/epris.css?v={CSS_V}", src)
        src = src.replace("family=Nunito:ital,wght@0,400;0,600;0,700;1,400", "family=Nunito:ital,wght@0,300;0,400;0,600;0,700;1,400")
        src = re.sub(r"\n<script>\n\(function\(\)\{var d=document\.documentElement;.*?</script>", "", src, flags=re.S)
        src = src.replace("</main>", "</main>\n" + REVEAL, 1)
        p.write_text(src, encoding="utf-8")
        print("ok", rel)


if __name__ == "__main__":
    main()
