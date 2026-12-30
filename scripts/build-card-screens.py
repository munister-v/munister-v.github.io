#!/usr/bin/env python3
"""Draws the home page's pictures of TeachEd and of the EPRIS family: the TeachEd card, the wide EPRIS card and
the tiles Journal, Journal for iPhone, Daily, Publishing and Studio, the wide cards of Bellapp and Saint Agnes; and for /epris/ its phones, the app in
the contents and the picture for links.

    python3 scripts/build-card-screens.py SRC_DIR [teached hero sm-journal sm-daily sm-journal-ios sm-publishing sm-studio
                                                   wide-bellapp wide-agnes epris-phones epris-inside epris-og]

Without names it draws them all. SRC_DIR holds the sources. Phones, framed, on a transparent ground:
teached-iphone.png, journal-ios.webp, journal-issue.webp, journal-articles.webp, teleepris.webp,
cassiopeia-hayez.webp, cassiopeia-map.webp (epris-studio/scripts/frame-phones.py). Pages at 1.5x: journal.png
(an article, 1200x1060), journal-wide.png (the home page, 1440x1000), daily.png (1200x900). Bare screens
1320x2868 for /epris/: app-home.png, app-article.png, app-issue.png, daily-screen.png. teach.png is Teach alone;
covers/*.webp are the issues of EPRIS Publishing. bellapp-wide.png (1440x892 at 1.5x) and bellapp-phone.webp
are for the wide Bellapp card, agnes-wide.png and agnes-phone.webp, of the same sizes, for Saint Agnes.
After a new picture raise its ?v= in the five home pages, those of /epris/ in build-epris.py.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC = sys.argv[1]
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CARDS = os.path.join(ROOT, "images", "cards")
TILE = (1200, 900)


def load(path):
    return Image.open(os.path.join(SRC, path)).convert("RGBA")


def cut(pic):
    """Without the empty margins."""
    return pic.crop(pic.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())


def place(canvas, pic, x, y, w, shadow=110, blur=30, drop=26):
    """The picture w wide with a soft shadow under it; whatever is outside the canvas is cut."""
    pic = pic.resize((w, round(pic.height * w / pic.width)), Image.LANCZOS)
    dark = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    flat = Image.new("RGBA", pic.size, (10, 12, 20, 0))
    flat.putalpha(pic.getchannel("A").point(lambda a: a * shadow // 255))
    dark.paste(flat, (x, y + drop), flat)
    canvas.alpha_composite(dark.filter(ImageFilter.GaussianBlur(blur)))
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    layer.paste(pic, (x, y), pic)
    canvas.alpha_composite(layer)


def save(img, name, widths):
    for w in widths:
        im = img if img.width == w else img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)
        stem = os.path.join(CARDS, f"{name}-{w}")
        im.save(stem + ".webp", quality=84, method=6)
        im.save(stem + ".avif", quality=66, speed=4)


def ground(colour, glow):
    c = Image.new("RGBA", TILE, colour + (255,))
    g = Image.new("RGBA", TILE, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([250, 120, 950, 820], fill=glow + (150,))
    c.alpha_composite(g.filter(ImageFilter.GaussianBlur(150)))
    return c


def teached():
    """A student's iPhone and Teach, who stands on the card's lower edge and waves."""
    c = Image.new("RGBA", (1400, 1000), (0, 0, 0, 0))
    place(c, cut(load("teached-iphone.png")), 130, 40, 580)
    place(c, cut(load("teach.png")), 640, 124, 730, shadow=70)
    save(c, "teached", (800, 1400))


def window(w, h, shot="journal-wide.png", address="eprisjournal.com"):
    """A home page in a browser window; without a name, the journal's."""
    bar = 48
    page = load(shot)
    page = page.crop((0, 0, page.width, round(page.width * (h - bar) / w))).resize((w, h - bar), Image.LANCZOS)
    win = Image.new("RGBA", (w, h), (255, 255, 255, 255))
    d = ImageDraw.Draw(win)
    d.rectangle((0, 0, w, bar), fill=(233, 233, 235))
    for k, colour in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        d.ellipse((18 + k * 23, 16, 33 + k * 23, 31), fill=colour)
    d.rounded_rectangle((w / 2 - 212, 10, w / 2 + 212, 38), 8, fill=(255, 255, 255))
    font = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 16)
    d.text((w / 2, 24), address, font=font, fill=(90, 90, 94), anchor="mm")
    win.paste(page, (0, bar))
    mask = Image.new("L", (w * 3, h * 3), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), 54, fill=255)
    win.putalpha(mask.resize((w, h), Image.LANCZOS))
    ImageDraw.Draw(win).rounded_rectangle((0, 0, w - 1, h - 1), 18, outline=(0, 0, 0, 46), width=1)
    return win


def hero():
    """The wide EPRIS card: the journal in the browser, its winter issue in the app and the messenger."""
    w = 1600
    win = window(w, 1040)
    c = Image.new("RGBA", (2000, 1184), (0, 0, 0, 0))
    # the shadows end inside the picture: a cut one shows on the card
    place(c, win, 200, 20, w, shadow=60, blur=18, drop=14)
    for name, x in (("journal-issue", 44), ("teleepris", 1592)):
        phone = cut(load(name + ".webp"))
        # small enough to leave the journal's name in the window uncovered
        place(c, phone, x, 1142 - round(phone.height * 364 / phone.width), 364, shadow=85, blur=14, drop=8)
    c.save(os.path.join(ROOT, "epris", "img", "hero.webp"), quality=86, method=6)


def bellapp():
    """The wide Bellapp card: its first screen in the browser and the automation scheme on a phone."""
    c = Image.new("RGBA", (2000, 1184), (0, 0, 0, 0))
    place(c, window(1640, 1064, "bellapp-wide.png", "bellapp.shop"), 40, 20, 1640, shadow=60, blur=18, drop=14)
    phone = cut(load("bellapp-phone.webp"))
    place(c, phone, 1530, 1142 - round(phone.height * 430 / phone.width), 430, shadow=85, blur=14, drop=8)
    save(c, "wide-bellapp", (1000, 2000))


def agnes():
    """The wide Saint Agnes card: the shop's cover in the browser and, larger, on a phone."""
    c = Image.new("RGBA", (2000, 1184), (0, 0, 0, 0))
    # the phone stands beside the window: the name on the cover is read whole
    place(c, window(1640, 1064, "agnes-wide.png", "shop.munister.com.ua"), 30, 92, 1460, shadow=60, blur=18, drop=14)
    phone = cut(load("agnes-phone.webp"))
    place(c, phone, 1464, 1124 - round(phone.height * 506 / phone.width), 506, shadow=95, blur=16, drop=10)
    save(c, "wide-agnes", (1000, 2000))


def page(name, side=0):
    """The top of the page, flush with the tile; side = how much to leave out left and right."""
    shot = load(name + ".png").convert("RGB")
    save(shot.crop((side, 0, shot.width - side, round((shot.width - 2 * side) * 3 / 4))).resize(TILE, Image.LANCZOS), "sm-" + name, (600, 1200))


def journal_ios():
    c = ground((104, 138, 136), (158, 186, 180))
    place(c, load("journal-ios.webp"), 350, 90, 500)
    save(c.convert("RGB"), "sm-journal-ios", (600, 1200))


def publishing():
    """The issues as a wall, a little turned, its columns out of step."""
    wall = Image.new("RGBA", (1800, 1800), (0, 0, 0, 0))
    columns = [("romero", "britain", "zatvarnytska"), ("heywinkel", "montani", "delatour"), ("dora", "ordonez", "winter"),
               ("france", "arushanian", "britain"), ("romero", "spartana", "montani")]
    for col, names in enumerate(columns):
        for row, name in enumerate(names):
            y = (20, 180, 70, 230, 120)[col] + row * 482
            place(wall, load(f"covers/{name}.webp"), 60 + col * 344, y, 312, shadow=90, blur=16, drop=12)
    c = ground((205, 92, 58), (222, 120, 82))
    c.alpha_composite(wall.rotate(9, Image.BICUBIC).crop((300, 440, 1500, 1340)))
    save(c.convert("RGB"), "sm-publishing", (600, 1200))


def studio():
    """What the studio designed: Cassiopeia and EPRIS Journal."""
    c = ground((52, 62, 92), (86, 98, 138))
    place(c, load("cassiopeia-map.webp"), 90, 210, 420)
    place(c, load("journal-articles.webp"), 690, 210, 420)
    place(c, load("cassiopeia-hayez.webp"), 365, 90, 470)
    save(c.convert("RGB"), "sm-studio", (600, 1200))


def epris_phones():
    """The phones of /epris/: the frame is taken from the picture in use, the screen in it is changed."""
    x, y, w, h = 32, 27, 716, 1557
    k = 3
    m = Image.new("L", (w * k, h * k), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * k - 1, h * k - 1), 110 * k, fill=255)
    m = m.resize((w, h), Image.LANCZOS)
    for name, src in (("app-home", "app-home"), ("app-article", "app-article"), ("app-issue", "app-issue"), ("daily", "daily-screen")):
        c = Image.open(os.path.join(ROOT, "epris", "img", "studio-phone.webp")).convert("RGBA")
        ImageDraw.Draw(c).rounded_rectangle((x - 2, y - 2, x + w + 1, y + h + 1), 112, fill=(10, 10, 12, 255))
        screen = load(src + ".png").resize((w, h), Image.LANCZOS)
        iw, ih, iy = (round(v * w / 440) for v in (126, 37, 11))
        ImageDraw.Draw(screen).rounded_rectangle(((w - iw) // 2, iy, (w + iw) // 2, iy + ih), ih // 2, fill=(0, 0, 0, 255))
        c.paste(screen, (x, y), m)
        c.save(os.path.join(ROOT, "epris", "img", name + "-phone.webp"), quality=86, method=6)


def epris_inside():
    """The app in the contents of /epris/."""
    c = Image.new("RGBA", (600, 750), (235, 232, 228, 255))
    place(c, cut(load("journal-articles.webp")), 88, 74, 424, shadow=70, blur=22, drop=14)
    c.convert("RGB").save(os.path.join(ROOT, "epris", "img", "inside", "app.webp"), quality=86, method=6)


def epris_og():
    """The picture for links to /epris/: the word stays, the window and the phone are new."""
    path = os.path.join(ROOT, "epris", "img", "og.jpg")
    old = Image.open(path).convert("RGBA")
    c = Image.new("RGBA", (1200, 630), old.getpixel((4, 4)))
    c.paste(old.crop((0, 0, 1200, 96)), (0, 0))
    place(c, window(1600, 1040), 150, 108, 840, shadow=90, blur=22, drop=12)
    place(c, cut(load("journal-ios.webp")), 826, 176, 262, shadow=110, blur=16, drop=8)
    c.convert("RGB").save(path, quality=90)


DRAW = {"teached": teached, "hero": hero, "sm-journal": lambda: page("journal", 32), "sm-daily": lambda: page("daily"),
        "sm-journal-ios": journal_ios, "wide-bellapp": bellapp, "wide-agnes": agnes, "sm-publishing": publishing, "sm-studio": studio,
        "epris-phones": epris_phones, "epris-inside": epris_inside, "epris-og": epris_og}
for name in sys.argv[2:] or DRAW:
    DRAW[name]()
    print(name)
