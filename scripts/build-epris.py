#!/usr/bin/env python3
"""Собирает /epris/ – каталог EPRIS в вёрстке спецвыпусков, только по-английски.

Меняется только <main>…</main> и подключение стилей; шапка страницы
(мета, JSON-LD, меню как на главной) остаётся как есть.
Запуск: python3 scripts/build-epris.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS_V = 8
IMG = "/epris/img"
EXT = 'target="_blank" rel="noopener"'
APP = "https://apps.apple.com/us/app/epris-journal/id6815797964"
TELE = "https://apps.apple.com/us/app/teleepris/id6835187288"
ARCH = "https://apps.apple.com/us/app/architectura-italy-drawn/id6816227873"

T = {
  "catalogue": "Catalogue · December 2026",
  "title": "One journal. Seven ways in.",
  "sub": "Journal · App · Daily · Museum · Publishing · teleepris · Studio",
  "by": ("Viacheslav Munister & Maria Ivanova", "Edited in Milan"),
  "cover_cap": "Jimmy Delatour, special issue, page 16",
  "cover_alt": "A full-page photograph from the EPRIS special issue on Jimmy Delatour",
  "contents": "Contents",
  "figures": "Inside",
  "dear": "Dear reader,",
  "letter": ["EPRIS began as a journal of art, architecture and design. Other rooms were added around it, one at a time: an app to carry it in the hand, a short page for the morning, a museum that keeps no hours, a press for printed issues, a messenger for the conversations that follow, and a studio in Milan.",
             "This catalogue walks through them in order, one spread for each."],
  "sign": ("Viacheslav Munister & Maria Ivanova", "Editors"),
  "s": {
   "journal": dict(kick="EPRIS Journal", h="Long reads, given room to breathe.",
     lede="Conversations with artists, architects and designers, essays and reviews.",
     body="Each piece is edited by hand and set with its photographs at full size, every credit in its place.",
     facts=[("Interviews", "Long conversations in question and answer, the work shown large beside the words."),
            ("Eight languages", "Much of the archive also reads in Ukrainian, Italian, German, French, Spanish, Turkish and Russian."),
            ("In brief", "At the end of each piece: who they are, what they made and why it stays with you."),
            ("Special issues", "The finest interviews go to print as issues of 24 to 28 pages.")],
     go=[("Read the journal", "https://eprisjournal.com/")],
     cap="The Meaning Behind the Matter. Interview with Jimmy Delatour, special issue, page 4",
     alt="The opening page of the interview with Jimmy Delatour"),
   "app": dict(kick="EPRIS for iPhone and iPad", h="The journal, made for the hand.",
     lede="A native app, its type set for the screen.",
     body="Photographs open edge to edge, and any piece can be kept for a journey without signal.",
     facts=[("Read", "The front page, today’s piece and the latest, each with its reading time."),
            ("Explore", "Search the whole archive, or wander by art, interview, architecture, culture and design."),
            ("Offline", "A saved piece stays on the phone, photographs and all."),
            ("Advent", "Twenty-four doors in December, from Cyprus to Milan to St Petersburg.")],
     go=[("Download on the App Store", APP)], small="For iPhone and iPad. Free, and reading asks for no account.",
     cap="Today, an interview and the advent journey", alts=["Today", "An interview", "Advent journey"]),
   "daily": dict(kick="EPRIS Daily", h="Something short, every morning.",
     lede="One show, one object or one building, written up before the day begins.",
     body="A separate edition with its own editor and its own archive.",
     facts=[("A few minutes", "One subject and a few pictures, read between two stops."),
            ("Its own address", "Kept apart from the journal, with a pace of its own.")],
     go=[("Read today’s piece", "https://daily.eprisjournal.com/")],
     cap="EPRIS Daily on a phone", alts=["EPRIS Daily on a phone"]),
   "museum": dict(kick="EPRIS Museum", h="A museum that never closes.",
     lede="Painting, sculpture and photography from open collections, hung hall by hall.",
     body="Beneath every work: the artist, the year, the licence and the museum that keeps the original.",
     facts=[("55 halls", "Walk the route from the first hall to the last, or step into any room."),
            ("The wall", "Every work at its true size, side by side."),
            ("399 artists", "From A to Z, each with their works in the collection."),
            ("Architectura", "The museum’s app for iPhone and iPad: 47 measured drawings of Italian architecture.")],
     go=[("Enter the museum", "https://museum.eprisjournal.com/"), ("Architectura on the App Store", ARCH)],
     cap="Paul Gauguin, In the Waves (Dans les Vagues), 1889. The Cleveland Museum of Art, public domain",
     alt="Paul Gauguin, In the Waves: a woman diving into green and red waves"),
   "publishing": dict(kick="EPRIS Publishing", h="From the conversation to the printed page.",
     lede="Books, exhibition catalogues and special issues, from manuscript to press.",
     facts=[("Print-ready", "A4 pages with bleed for the printer, and a lighter PDF for reading."),
            ("Leaf through", "Every issue opens like a book in the browser, on a phone as well.")],
     go=[("Browse the issues", "https://publishing.eprisjournal.com/"), ("Read the newest issue", "https://eprisjournal.com/delatour/")],
     cap="Jimmy Delatour, special issue, pages 20–21", alt="Pages 20 and 21 of the Jimmy Delatour special issue"),
   "tele": dict(kick="teleepris", h="Talk it over, privately.",
     lede="The EPRIS messenger, native on iPhone and open in any browser.",
     body="Every message is sealed on the device, so only those in the chat can read it.",
     facts=[("End-to-end", "Messages, voice notes and files are encrypted before they leave the phone."),
            ("Calls", "Voice calls, one to one or in a group, on the phone’s own call screen."),
            ("Plans", "Choose a show, suggest a few times and let the chat decide."),
            ("Channels", "The journal and other art news, in the same app.")],
     go=[("Download on the App Store", TELE), ("Open in the browser", "https://tele.eprisjournal.com/")],
     cap="A plan for a show and the chat list", alts=["A chat with a plan for a show", "The chat list"]),
   "studio": dict(kick="EPRIS Studio", h="A studio in Milan.",
     lede="An independent practice across art, architecture, design and culture.",
     body="Curatorial and exhibition concepts, art for interiors and editorial work, in Milan and beyond.",
     facts=[("Curating", "Concepts and exhibitions, from the first idea to the opening night."),
            ("Spaces", "Art chosen for a room and the light it gets."),
            ("Editorial", "Texts, catalogues and printed matter for art.")],
     go=[("Visit the studio", "https://studio.eprisjournal.com/")],
     cap="EPRIS Studio on a phone", alts=["EPRIS Studio on a phone"]),
  },
  "back": ["A piece is written once. The site, the app, the morning edition and the printed issue all read it from the same page.",
           "One black flower, one typeface and the same quiet margins, from the screen to the press."],
  "links": [("The journal", "https://eprisjournal.com/"), ("The app", APP), ("Daily", "https://daily.eprisjournal.com/"),
            ("The museum", "https://museum.eprisjournal.com/"), ("Publishing", "https://publishing.eprisjournal.com/"),
            ("teleepris", TELE), ("The studio", "https://studio.eprisjournal.com/")],
  "covers_names": ["Jimmy Delatour", "Ádám Dóra", "Miguel Ángel Romero", "Manuel Heywinkel", "Matteo Montani", "Yana Zatvarnytska"],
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
    """Кнопки: первая – сплошная, остальные – контурные."""
    return '<div class="go">' + "".join(
        f'<a class="bt {"bt--solid" if i == 0 else "bt--line"}" href="{u}" {EXT}>{esc(t)}</a>'
        for i, (t, u) in enumerate(links)) + "</div>"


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
    # экраны в корпусе iPhone (прозрачные углы), одной высоты во всех разделах
    imgs = "".join(f'<img src="{IMG}/{f}-phone.webp?v=1" alt="{esc(a)}" width="780" height="1611" loading="lazy" decoding="async">'
                   for f, a in zip(files, alts))
    light = cls in ("dark", "sky")
    return (f'<div class="pg plate {cls}"><figure><div class="screens {kind} rv">{imgs}</div>'
            f'<figcaption>{esc(cap)}</figcaption></figure>{pf(name, num, light)}</div>')


def image_plate(cls, src, w, h, alt, cap, name, num, light=False):
    return (f'<div class="pg plate {cls}"><figure><img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'
            f'<figcaption>{esc(cap)}</figcaption></figure>{pf(name, num, light)}</div>')


def build():
    t = T
    s = t["s"]
    order = ["journal", "app", "daily", "museum", "publishing", "tele", "studio"]
    first = {k: 4 + 2 * i for i, k in enumerate(order)}
    h = []
    h.append('<main class="site-main" id="main">\n<div class="cat">')
    # обложка
    h.append(f'<section class="spread cover" aria-labelledby="top-h">'
             f'<div class="pg tp"><div class="ctop"><span class="a">EPRIS</span><img src="{IMG}/flower-ink.svg" alt="" width="24" height="24">'
             f'<span class="c">{esc(t["catalogue"])}</span></div>'
             f'<h1 id="top-h">{esc(t["title"])}</h1><p class="sub">{esc(t["sub"])}</p>'
             f'<p class="by"><b>{esc(t["by"][0])}</b>{esc(t["by"][1])}</p></div>'
             + image_plate("dark", f"{IMG}/cat/page-16.webp?v=1", 1600, 2263, t["cover_alt"], t["cover_cap"], "Jimmy Delatour", 1, True).replace('loading="lazy"', 'fetchpriority="high"')
             + "</section>")
    # содержание: только на телефоне, на ПК страница листается сама
    toc = "".join(f'<li><a href="#{k}"><span class="n">{first[k]:02d}</span><span class="t">{esc(s[k]["kick"])}</span></a></li>' for k in order)
    h.append(f'<nav class="toc-sec" aria-labelledby="toc-h"><p class="kick" id="toc-h">{esc(t["contents"])}</p><ol class="toc">{toc}</ol></nav>')
    # письмо и цифры
    tiles = "".join(f'<li><a href="#{k}"><img src="{IMG}/inside/{k}.webp?v={2 if k == "publishing" else 1}" alt="" width="600" height="750" loading="lazy" decoding="async">'
                    f'<span><span class="n">{first[k]:02d}</span>{esc(s[k]["kick"].replace("EPRIS ", ""))}</span></a></li>'
                    for k in order[:6])
    letter = "".join(f'<p class="body">{esc(p)}</p>' for p in t["letter"])
    h.append(f'<section class="spread hello" aria-labelledby="dear-h">'
             f'<div class="pg txt letter"><div class="rv"><h2 class="dear" id="dear-h">{esc(t["dear"])}</h2>{letter}'
             f'<p class="sign"><b>{esc(t["sign"][0])}</b>{esc(t["sign"][1])}</p></div>{pf("EPRIS", 2)}</div>'
             f'<div class="pg txt figures"><div class="rv"><p class="kick">{esc(t["figures"])}</p><ul class="inside">{tiles}</ul></div>{pf(t["figures"], 3)}</div></section>')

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
    links = "".join(f'<li><a class="bt bt--line" href="{u}" {EXT}>{esc(x)}</a></li>' for x, u in t["links"])
    back = "".join(f'<p class="t">{esc(p)}</p>' for p in t["back"])
    h.append(f'<section class="back" aria-label="EPRIS"><div class="rv">{back}</div>'
             f'<div class="mid"><img src="{IMG}/flower.svg" alt="" width="46" height="46"><span>EPRIS</span></div>'
             f'<ul class="links">{links}</ul>'
             f'<div class="fo"><span>© <span id="y"></span> Viacheslav Munister</span><a class="bt bt--solid" href="mailto:munister@outlook.com">Write to us</a></div></section>')
    h.append("</div>\n</main>")
    return "\n".join(h)


REVEAL = """<script>
(function(){var d=document.documentElement;if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
d.classList.add('rv');var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
var y=document.getElementById('y');if(y)y.textContent=new Date().getFullYear();})();
</script>"""


def main():
    p = ROOT / "epris/index.html"
    src = p.read_text(encoding="utf-8")
    src, n = re.subn(r'<main class="site-main" id="main">.*?</main>', lambda m: build(), src, flags=re.S)
    assert n == 1
    src = re.sub(r"/epris/epris\.css\?v=\d+", f"/epris/epris.css?v={CSS_V}", src)
    src = re.sub(r"\n<script>\n\(function\(\)\{var d=document\.documentElement;.*?</script>", "", src, flags=re.S)
    src = src.replace("</main>", "</main>\n" + REVEAL, 1)
    p.write_text(src, encoding="utf-8")
    print("ok epris/index.html")


if __name__ == "__main__":
    main()
