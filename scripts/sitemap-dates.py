#!/usr/bin/env python3
"""Puts into sitemap.xml the day each page last changed, from git (today for a page with edits not committed yet).

    python3 scripts/sitemap-dates.py
"""
import datetime
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://munister.com/"


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def changed(url):
    page = url[len(SITE):]
    path = page + "index.html" if page == "" or page.endswith("/") else page
    if not os.path.exists(os.path.join(ROOT, path)):
        raise SystemExit(f"sitemap-dates: {url} is in the sitemap, but there is no {path}")
    if git("status", "--porcelain", "--", path):
        return datetime.date.today().isoformat()
    return git("log", "-1", "--format=%cs", "--", path)


def main():
    name = os.path.join(ROOT, "sitemap.xml")
    with open(name, encoding="utf-8", newline="") as f:
        xml = f.read()

    def entry(m):
        block = m.group(0)
        day = changed(re.search(r"<loc>([^<]*)</loc>", block).group(1))
        if "<lastmod>" in block:
            return re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{day}</lastmod>", block)
        return block.replace("</loc>", f"</loc><lastmod>{day}</lastmod>", 1)

    new = re.sub(r"<url>.*?</url>", entry, xml, flags=re.S)
    if new != xml:
        with open(name, "w", encoding="utf-8", newline="") as f:
            f.write(new)
    print(len(re.findall(r"<lastmod>", new)), "dates in sitemap.xml")


if __name__ == "__main__":
    main()
