#!/usr/bin/env python3
"""Draws the picture of the TaxTech card: night Rome, the app on an iPhone and Lupo, the bank's wolf cub, leaning out from behind it.

    python3 scripts/build-card-taxtech.py PHONE.webp LUPO_DIR

PHONE.webp is the app's home screen framed with epris-studio/scripts/frame-phones.py. LUPO_DIR is
web/src/landing/lupo of the bank's repository (github.com/munister-v/taxtech); his boxes are read from
lupoBoxes.ts next to it. After a new picture raise ?v= of cards/taxtech in the five home pages.
"""
import os
import re
import sys
from PIL import Image, ImageFilter

PHONE, LUPO = sys.argv[1], sys.argv[2]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "images", "cards")
SIZE = (1400, 1000)
# left, top, width, height of each layer in Lupo's square frame, percent: they come with the layers
with open(os.path.join(LUPO, "..", "lupoBoxes.ts")) as f:
    BOX = {k: tuple(float(x) for x in v.split(",")) for k, v in re.findall(r"^  (\w+): \[([^\]]+)\]", f.read(), re.M)}


def load(path):
    return Image.open(path).convert("RGBA")


def place(canvas, pic, x, y, w, shadow):
    pic = pic.resize((w, round(pic.height * w / pic.width)), Image.LANCZOS)
    dark = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    flat = Image.new("RGBA", pic.size, (10, 12, 20, 0))
    flat.putalpha(pic.split()[3].point(lambda a: a * shadow // 255))
    dark.alpha_composite(flat, (x, y + 26))
    canvas.alpha_composite(dark.filter(ImageFilter.GaussianBlur(30)))
    canvas.alpha_composite(pic, (x, y))


def lupo(size):
    frame = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    for name in ("tail", "body", "laugh"):
        left, top, w, h = (round(v * size / 100) for v in BOX[name])
        layer = Image.new("RGBA", frame.size, (0, 0, 0, 0))
        layer.paste(load(os.path.join(LUPO, name + ".webp")).resize((w, h), Image.LANCZOS), (left, top))
        if name == "laugh":  # the head leans towards the phone
            layer = layer.rotate(-4, Image.BICUBIC, center=(size * .465, size * .62))
        frame.alpha_composite(layer)
    return frame


def rome():
    """Night Rome, the sky the app opens on: mirrored so the dome stands clear of the phone and Lupo, its top fading
    into the card's own ground (theme.css, .lead--taxtech)."""
    pic = load(os.path.join(LUPO, "..", "..", "..", "..", "ios", "Kopiyka", "Resources", "rome-night.webp"))
    pic = pic.transpose(Image.FLIP_LEFT_RIGHT).resize((2100, 2100), Image.LANCZOS).crop((76, 339, 76 + SIZE[0], 339 + SIZE[1]))
    fade = Image.linear_gradient("L").resize((SIZE[0], 260))
    alpha = Image.new("L", SIZE, 255)
    alpha.paste(fade, (0, 0))
    pic.putalpha(alpha)
    return pic


card = rome()
card.alpha_composite(lupo(930).crop((0, 0, 930, SIZE[1] - 95)), (440, 95))
place(card, load(PHONE), 90, 40, 580, 110)
place(card, load(os.path.join(LUPO, "grip.webp")).rotate(-90, expand=True), 612, 812, 118, 90)  # his paw on the edge

for w in (800, 1400):
    im = card if w == card.width else card.resize((w, round(card.height * w / card.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, f"taxtech-{w}.webp"), quality=84, method=6)
    im.save(os.path.join(OUT, f"taxtech-{w}.avif"), quality=66, speed=4)
