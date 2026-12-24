#!/usr/bin/env python3
"""Draws the pictures of the home-page project cards into images/cards/.

Six lead cards: framed iPhones on a transparent ground, cut by the card's lower edge (the colour of
the card comes from theme.css). Small cards: a 4:3 picture each, flush with the card's top.

    python3 scripts/build-card-art.py SRC_DIR

SRC_DIR holds the sources: ph/*.webp (screens framed with epris-studio/scripts/frame-phones.py),
site/*.png (the sites at 1200x900, 1.5x), icon/*.png (app icons). Needs Pillow with AVIF.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFilter

SRC = sys.argv[1]
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "images", "cards")
WORKS = os.path.join(ROOT, "images", "works")
os.makedirs(OUT, exist_ok=True)


def load(path):
    return Image.open(os.path.join(SRC, path)).convert("RGBA")


def save(img, name, widths, jpg=False):
    for w in widths:
        im = img if img.width == w else img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)
        stem = os.path.join(OUT, f"{name}-{w}")
        im.save(stem + ".webp", quality=84, method=6)
        im.save(stem + ".avif", quality=66, speed=4)
    print(name, img.size)


def place(canvas, pic, x, y, w, shadow=110):
    """One phone (or cut-out) with a soft shadow under it."""
    pic = pic.resize((w, round(pic.height * w / pic.width)), Image.LANCZOS)
    if shadow:
        dark = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        flat = Image.new("RGBA", pic.size, (10, 12, 20, 0))
        flat.putalpha(pic.split()[3].point(lambda a: a * shadow // 255))
        dark.alpha_composite(flat, (x, y + 26))
        canvas.alpha_composite(dark.filter(ImageFilter.GaussianBlur(30)))
    canvas.alpha_composite(pic, (x, y))


def phones(name, back, front, flip=False, size=(1400, 1000)):
    c = Image.new("RGBA", size, (0, 0, 0, 0))
    bx, fx = (170, 660) if not flip else (670, 180)
    place(c, load(back), bx, 150, 540)
    place(c, load(front), fx, 40, 580)
    save(c, name, (800, 1400))


phones("cassiopeia", "ph/cass-map.webp", "ph/cass.webp")
# teleepris has its own picture with the web app: scripts/build-card-teleepris.py
# taxtech has its own picture with Lupo: scripts/build-card-taxtech.py
phones("architectura", "ph/arch-siena.webp", "ph/arch-home.webp", flip=True)

c = Image.new("RGBA", (1400, 1000), (0, 0, 0, 0))
place(c, load("ph/teached.webp"), 200, 40, 580)
place(c, load("teach.webp"), 670, 440, 640, shadow=60)
save(c, "teached", (800, 1400))

m = load("mist.jpg").convert("RGB")
save(m.resize((1400, round(m.height * 1400 / m.width)), Image.LANCZOS), "mist", (800, 1400))

for n in ("cassiopeia", "teached", "teleepris", "taxtech", "mist", "architectura"):
    save(load(f"icon/{n}.png").resize((168, 168), Image.LANCZOS), f"icon-{n}", (168,))


# ── small cards, 4:3 ──
S = (1200, 900)


def crop(name, img, box):
    save(img.convert("RGB").crop(box).resize(S, Image.LANCZOS), name, (600, 1200))


crop("sm-journal", load("site/journal.png"), (0, 0, 1710, 1282))
crop("sm-daily", load("site/daily.png"), (0, 0, 1710, 1282))
crop("sm-museum", load("site/museum.png"), (330, 110, 1470, 965))
crop("sm-go", load("site/go.png"), (0, 70, 1600, 1270))
crop("sm-publishing", load("site/publishing.png"), (663, 490, 1800, 1343))
crop("sm-studio", load("site/studio.png"), (0, 0, 1240, 930))


def solo(name, phone, ground, glow):
    c = Image.new("RGBA", S, ground + (255,))
    g = Image.new("RGBA", S, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([250, 120, 950, 820], fill=glow + (150,))
    c.alpha_composite(g.filter(ImageFilter.GaussianBlur(150)))
    place(c, load(phone), 350, 90, 500)
    save(c.convert("RGB"), name, (600, 1200))


solo("sm-journal-ios", "ph/epris.webp", (226, 221, 212), (244, 241, 235))
solo("sm-mist-ios", "ph/mist.webp", (126, 128, 108), (176, 178, 156))
solo("sm-am-ios", "ph/am1.webp", (74, 92, 122), (124, 144, 178))


def work(name, file, box=None, ground=None, pad=0):
    im = Image.open(os.path.join(WORKS, file)).convert("RGB")
    if ground:  # the whole picture on its own colour
        c = Image.new("RGB", S, im.getpixel((6, 6)))
        w = S[0] - 2 * pad
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        c.paste(im, (pad, (S[1] - im.height) // 2))
        save(c, name, (600, 1200))
    else:
        crop(name, im, box)


work("sm-cifra", "cifra.jpg", (60, 0, 1260, 900))
work("sm-book", "book-2400.jpg", ground=True)
work("sm-risk", "fuzzy-risk-2400.jpg", (300, 0, 2100, 1350))
