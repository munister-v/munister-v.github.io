#!/usr/bin/env python3
"""Draws the picture of the Teleepris card: the web app with its painting by Vermeer and, in front of it, the iPhone app.

    python3 scripts/build-card-teleepris.py WINDOW.png PHONE.webp

WINDOW is the web app with no chat open, 1100x1160 at 2x. PHONE is a screen of the app framed with
epris-studio/scripts/frame-phones.py. After a new picture raise ?v= of cards/teleepris in the five home pages.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "images", "cards")
SIZE = (1400, 1000)


def rounded(pic, r):
    mask = Image.new("L", (pic.width * 4, pic.height * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, mask.width - 1, mask.height - 1), r * 4, fill=255)
    pic.putalpha(mask.resize(pic.size, Image.LANCZOS))
    return pic


def place(canvas, pic, x, y, shadow):
    """The picture with a soft shadow under it, cut by the card's lower edge."""
    dark = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    flat = Image.new("RGBA", pic.size, (10, 12, 20, 0))
    flat.putalpha(pic.split()[3].point(lambda a: a * shadow // 255))
    dark.alpha_composite(flat.crop((0, 0, pic.width, SIZE[1] - y - 26)), (x, y + 26))
    canvas.alpha_composite(dark.filter(ImageFilter.GaussianBlur(32)))
    canvas.alpha_composite(pic.crop((0, 0, pic.width, SIZE[1] - y)), (x, y))


def load(path, w):
    pic = Image.open(path).convert("RGBA")
    return pic.resize((w, round(pic.height * w / pic.width)), Image.LANCZOS)


card = Image.new("RGBA", SIZE, (0, 0, 0, 0))
place(card, rounded(load(sys.argv[1], 1060), 26), 70, 40, 120)
place(card, load(sys.argv[2], 450), 880, 150, 150)

for w in (800, 1400):
    im = card if w == card.width else card.resize((w, round(card.height * w / card.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, f"teleepris-{w}.webp"), quality=84, method=6)
    im.save(os.path.join(OUT, f"teleepris-{w}.avif"), quality=66, speed=4)
