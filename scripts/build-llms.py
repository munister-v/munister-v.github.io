#!/usr/bin/env python3
"""Writes /llms.txt (https://llmstxt.org) from the pages themselves: the work and
competencies on the home page, the papers on /research/ and the pieces on
/writing/. Run from the repo root after either page changes:

    python3 scripts/build-llms.py

The sync-writing workflow runs it, so new articles show up on their own.
"""
import html
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = "https://munister.com"


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def text(fragment):
    out = re.sub(r"<[^>]+>", " ", fragment.replace("<wbr>", ""))
    out = html.unescape(out).replace(" ", " ").replace("⁠", "")
    return re.sub(r"\s+", " ", out).strip()


def section(page, ident):
    start = page.index(f'id="{ident}"')
    return page[start:page.index("</section>", start)]


def absolute(url):
    # Store badges carry tracking parameters that mean nothing outside the page.
    url = html.unescape(url).split("?itscg=")[0]
    return url if url.startswith("http") else f"{SITE}/{url.lstrip('/')}"


def link(label, url):
    return f"[{label.replace('[', '(').replace(']', ')')}]({url})"


def structured(page, kind):
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
        data = json.loads(block)
        if data.get("@type") == kind:
            return data
    raise SystemExit(f"build-llms: no {kind} data found")


def main():
    home = read("index.html")
    summary = text(re.search(r'<meta name="description" content="([^"]*)"', home).group(1))

    work = []
    for href, card in re.findall(r'<a class="(?:lead|tile|feat)\b[^"]*" href="([^"]+)"[^>]*>(.*?)</a>', section(home, "work"), re.S):
        name = text(re.search(r"<h3[^>]*>(.*?)</h3>", card, re.S).group(1))
        about = text(re.search(r"<p>(.*?)</p>", card, re.S).group(1))
        work.append(f"- {link(name, absolute(href))}: {about}")

    skills = [
        f"- {text(name)}: {text(about)}"
        for name, about in re.findall(r'<div class="competency">\s*<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>', section(home, "competencies"), re.S)
    ]

    certificates = [
        f"- {link(text(name), href)} ({text(by)}): {text(about)}"
        for href, by, name, about in re.findall(
            r'<a class="cert-tile" href="([^"]+)".*?<span class="mono eyebrow">(.*?)</span><h3>(.*?)</h3><p>(.*?)</p>', home, re.S)
    ]

    papers = [
        f"- {link(p['headline'], p['url'])} ({p.get('datePublished', '')}, {p.get('isPartOf', {}).get('name', '')})"
        .replace(", )", ")")
        for p in structured(read("research/index.html"), "CollectionPage")["hasPart"]
    ]

    pieces = [
        f"- {link(p['headline'], p['url'])} ({p['@type']}, {p.get('datePublished', '')})"
        for p in structured(read("writing/index.html"), "CollectionPage")["hasPart"]
    ]

    if not (work and skills and certificates and papers and pieces):
        raise SystemExit("build-llms: a section came out empty, llms.txt left as it was")

    parts = [
        "# Viacheslav Munister",
        f"> {summary}",
        "Also written as Вʼячеслав Муністер (Ukrainian) and Вячеслав Мунистер (Russian). "
        "Contact: munister@outlook.com",
        "## Work\n\n" + "\n".join(work),
        "## Competencies\n\n" + "\n".join(skills),
        "## Certificates\n\n" + "\n".join(certificates),
        f"## Research papers ({len(papers)})\n\n" + "\n".join(papers),
        f"## Writing in EPRIS Journal ({len(pieces)})\n\n" + "\n".join(pieces),
        "## Pages\n\n" + "\n".join([
            f"- {link('Portfolio', SITE + '/')}: also in "
            f"{link('Ukrainian', SITE + '/uk/')}, {link('Italian', SITE + '/it/')}, "
            f"{link('French', SITE + '/fr/')} and {link('German', SITE + '/de/')}",
            f"- {link('CV', SITE + '/cv.html')}: also as {link('PDF', SITE + '/Viacheslav-Munister-CV.pdf')}",
            f"- {link('Research', SITE + '/research/')}",
            f"- {link('Writing', SITE + '/writing/')}",
            f"- {link('Databases and Data Warehousing', SITE + '/course/databases/')}: a university course in Ukrainian, "
            f"with a {link('reference sheet', SITE + '/course/databases/reference/')} on modelling and Oracle SQL",
            f"- {link('Irpin City', SITE + '/irpin/')}: a free app for the town of Irpin, also in {link('Ukrainian', SITE + '/irpin/uk/')}",
        ]),
        "## Usage\n\nQuote with the author's name and a link to the page. "
        "Training models on this site is not permitted.",
    ]
    out = "\n\n".join(parts) + "\n"
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(out)
    print(f"llms.txt: {len(work)} works, {len(skills)} competencies, {len(certificates)} certificates, {len(papers)} papers, {len(pieces)} pieces")


if __name__ == "__main__":
    main()
