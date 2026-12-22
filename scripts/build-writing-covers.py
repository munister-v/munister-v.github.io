#!/usr/bin/env python3
"""Light local copies of the article covers.

The journal serves covers at full size (up to 12 MB each), while the home page
shows them at 56 px and /writing/ in a column. This step runs right after
sync-writing.mjs, which always writes the journal's own addresses: it fetches
each cover once, saves a small WebP under images/writing/ and points the page
at it. A cover that cannot be fetched keeps its original address.

    python3 -m pip install pillow && python3 scripts/build-writing-covers.py
"""
import hashlib
import html
import io
import os
import re
import urllib.request

from PIL import Image, ImageOps

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = "images/writing"
Image.MAX_IMAGE_PIXELS = 200_000_000


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (munister.com covers)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return ImageOps.exif_transpose(Image.open(io.BytesIO(r.read()))).convert("RGB")


def local(url, kind):
    """Path and size of the small copy, made on the first call."""
    stem = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(os.path.basename(url.split("?")[0]))[0].lower()).strip("-")[:40]
    name = f"{OUT}/{kind}/{stem}-{hashlib.sha1(url.encode()).hexdigest()[:8]}.webp"
    path = os.path.join(ROOT, name)
    if not os.path.exists(path):
        im = fetch(url)
        if kind == "thumbs":
            im = ImageOps.fit(im, (168, 168), Image.LANCZOS)
        else:
            im.thumbnail((800, 1100), Image.LANCZOS)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        im.save(path, "WEBP", quality=74, method=6)
    with Image.open(path) as im:
        return "/" + name, im.size


def rewrite(page, pattern, kind, used):
    file = os.path.join(ROOT, page)
    with open(file, encoding="utf-8") as f:
        s = f.read()

    def one(m):
        url = html.unescape(m.group(2))
        try:
            src, (w, h) = local(url, kind)
        except Exception as e:  # noqa: BLE001 - one bad cover must not stop the sync
            print(f"covers: {url} kept as is ({e})")
            return m.group(0)
        size = "" if " width=" in m.group(3) else f' width="{w}" height="{h}"'
        return f'{m.group(1)}"{src}"{size}{m.group(3)}>'

    out = re.sub(pattern, one, s)
    if out != s:
        with open(file, "w", encoding="utf-8") as f:
            f.write(out)
    used.update(re.findall(rf"/{OUT}/(?:thumbs|covers)/[^\"' ]+", out))


def main():
    used = set()
    thumb = r'(<span class="thumb"><img src=)"(https?://[^"]+)"([^>]*)>'
    rewrite("index.html", thumb, "thumbs", used)
    rewrite("uk/index.html", thumb, "thumbs", used)
    rewrite("writing/index.html", r'(<figure>\s*<img src=)"(https?://[^"]+)"([^>]*)>', "covers", used)

    for kind in ("thumbs", "covers"):  # covers nobody shows any more
        folder = os.path.join(ROOT, OUT, kind)
        for f in os.listdir(folder) if os.path.isdir(folder) else []:
            if f"/{OUT}/{kind}/{f}" not in used:
                os.remove(os.path.join(folder, f))
    print(f"covers: {len(used)} local pictures in use")


if __name__ == "__main__":
    main()
