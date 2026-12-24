#!/usr/bin/env python3
"""Draws the home page's pictures of TeachEd and of the EPRIS family: the TeachEd card, the wide EPRIS card and
the tiles Journal, Journal for iPhone, Daily, Publishing and Studio.

    python3 scripts/build-card-screens.py SRC_DIR [teached hero sm-journal sm-daily sm-journal-ios sm-publishing sm-studio]

Without names it draws them all. SRC_DIR holds the sources. Phones, framed, on a transparent ground:
teached-iphone.png, journal-ios.webp, teleepris.webp, cassiopeia-hayez.webp, cassiopeia-map.webp,
journal-explore.webp (epris-studio/scripts/frame-phones.py). Pages at 1440x1080, 1.5x: journal.png,
journal-wide.png, daily.png. teach.png is Teach alone; covers/*.webp are the issues of EPRIS Publishing.
After a new picture raise its ?v= in the five home pages.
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


def hero():
    """The wide EPRIS card: an article in the browser, the app and the messenger."""
    w, h, bar = 1600, 1040, 48
    page = load("journal-wide.png")
    top = 194  # below the page's "Back" button
    page = page.crop((0, top, page.width, top + round(page.width * (h - bar) / w))).resize((w, h - bar), Image.LANCZOS)
    win = Image.new("RGBA", (w, h), (255, 255, 255, 255))
    d = ImageDraw.Draw(win)
    d.rectangle((0, 0, w, bar), fill=(233, 233, 235))
    for k, colour in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        d.ellipse((18 + k * 23, 16, 33 + k * 23, 31), fill=colour)
    d.rounded_rectangle((w / 2 - 212, 10, w / 2 + 212, 38), 8, fill=(255, 255, 255))
    font = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 16)
    d.text((w / 2, 24), "eprisjournal.com", font=font, fill=(90, 90, 94), anchor="mm")
    win.paste(page, (0, bar))
    mask = Image.new("L", (w * 3, h * 3), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), 54, fill=255)
    win.putalpha(mask.resize((w, h), Image.LANCZOS))
    ImageDraw.Draw(win).rounded_rectangle((0, 0, w - 1, h - 1), 18, outline=(0, 0, 0, 46), width=1)
    c = Image.new("RGBA", (2000, 1184), (0, 0, 0, 0))
    # the shadows end inside the picture: a cut one shows on the card
    place(c, win, 200, 20, w, shadow=60, blur=18, drop=14)
    for name, x in (("journal-ios", 44), ("teleepris", 1564)):
        phone = cut(load(name + ".webp"))
        place(c, phone, x, 1142 - round(phone.height * 392 / phone.width), 392, shadow=85, blur=14, drop=8)
    c.save(os.path.join(ROOT, "epris", "img", "hero.webp"), quality=86, method=6)


def article(name, x):
    """The article's picture flush with the tile's top, its title below."""
    page = load(name + ".png").convert("RGB").crop((x, 218, x + 1868, 1619))
    save(page.resize(TILE, Image.LANCZOS), "sm-" + name, (600, 1200))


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
    place(c, load("journal-explore.webp"), 690, 210, 420)
    place(c, load("cassiopeia-hayez.webp"), 365, 90, 470)
    save(c.convert("RGB"), "sm-studio", (600, 1200))


DRAW = {"teached": teached, "hero": hero, "sm-journal": lambda: article("journal", 130), "sm-daily": lambda: article("daily", 250),
        "sm-journal-ios": journal_ios, "sm-publishing": publishing, "sm-studio": studio}
for name in sys.argv[2:] or DRAW:
    DRAW[name]()
    print(name)
