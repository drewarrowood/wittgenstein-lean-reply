#!/usr/bin/env python3
"""Publish the finished looking-inside HTML into docs/looking-inside/.

The lecture text is copied from looking-inside/site/. Wording is not
re-rendered. Pages are wrapped in the shared site chrome and stylesheet.

KaTeX is left off these pages. Lecture III quotes a model reply that
writes dollar signs around the letters K and f; auto-render would treat
those as mathematics and drop the signs.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "looking-inside" / "site"
MD = ROOT / "looking-inside"
DOCS = ROOT / "docs" / "looking-inside"
BASE = "https://drewarrowood.github.io/wittgenstein-lean-reply"
REPO_BLOB = "https://github.com/drewarrowood/wittgenstein-lean-reply/blob/main/looking-inside"
GITHUB = "https://github.com/drewarrowood/wittgenstein-lean-reply"

FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&"
    "family=IBM+Plex+Mono:ital,wght@0,400;0,500;1,400&"
    "family=Source+Sans+3:ital,wght@0,400;0,500;0,600;1,400&"
    "family=Source+Serif+4:ital,opsz,wght@"
    "0,8..60,400;0,8..60,500;0,8..60,600;1,8..60,400;1,8..60,500"
    "&display=swap"
)

LECTURES = [
    "01-inner-in-quotation-marks",
    "02-the-wheel-that-turns-nothing",
    "03-describes-right-judges-wrong",
    "04-same-proposition-same-verdict",
    "05-the-kernel-as-a-criterion",
    "06-what-i-would-do-next",
]
ROMAN = ["I", "II", "III", "IV", "V", "VI"]

HREF_RE = re.compile(r'href="(0[1-6]-[a-z0-9-]+)\.html"')
TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def plain(fragment: str) -> str:
    text = TAG_RE.sub("", fragment)
    return WS_RE.sub(" ", text).strip()


def extract_body(html: str) -> str:
    match = re.search(r"<body>(.*)</body>", html, re.S)
    if not match:
        raise ValueError("no body")
    body = match.group(1)
    body = re.sub(r'\s*<nav class="top">.*?</nav>\s*', "", body, count=1, flags=re.S)
    body = re.sub(r'\s*<nav class="series">.*?</nav>\s*', "", body, count=1, flags=re.S)
    return body.strip()


def wrap_tables(html: str) -> str:
    return re.sub(
        r"(<table\b.*?</table>)",
        r'<div class="table-scroll">\1</div>',
        html,
        flags=re.S,
    )


def rewrite_links(html: str, prefix: str) -> str:
    """Point sibling .html lecture links at directory URLs."""

    def repl(match: re.Match[str]) -> str:
        return f'href="{prefix}{match.group(1)}/"'

    return HREF_RE.sub(repl, html)


def heading(html: str) -> str:
    match = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    if not match:
        raise ValueError("no h1")
    return plain(match.group(1))


def subtitle(html: str) -> str:
    match = re.search(r"<p><em>(.*?)</em></p>", html, re.S)
    if not match:
        return heading(html)
    return plain(match.group(1))


def word_count(slug: str) -> int:
    text = (MD / f"{slug}.md").read_text(encoding="utf-8")
    if text.startswith("---"):
        text = text.split("---", 2)[2]
    return len(text.split())


def page(*, title: str, description: str, canonical: str, css_prefix: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="Ludwig Wittgenstein">
  <link rel="canonical" href="{esc(canonical)}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{esc(canonical)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{FONTS}">
  <link rel="stylesheet" href="{css_prefix}assets/style.css">
  <link rel="stylesheet" href="{css_prefix}assets/pygments.css">
</head>
<body class="lecture-page">
  <a class="skip" href="#main">Skip to content</a>
  {body}
</body>
</html>
"""


def site_bar(home_href: str) -> str:
    return f"""<header class="site-bar">
    <a class="brand" href="{home_href}">Replies on Logic and Lean</a>
    <span>Ludwig Wittgenstein</span>
  </header>"""


def site_footer() -> str:
    return f"""<footer class="site-footer">
    <p>Ludwig Wittgenstein · 7 December 2026 · Written for Drew Arrowood · <a href="{GITHUB}">Source on GitHub</a></p>
  </footer>"""


def lecture_pager(prev: tuple[str, str] | None, nxt: tuple[str, str] | None) -> str:
    def side(item: tuple[str, str] | None, klass: str, label: str) -> str:
        if item is None:
            return f'<span class="{klass} disabled"></span>'
        href, title = item
        return (
            f'<a class="{klass}" href="{href}">'
            f'<span class="dir">{label}</span>'
            f'<span class="title">{esc(title)}</span></a>'
        )

    return f"""<nav class="pager" aria-label="Lecture">
    {side(prev, "prev", "Previous")}
    <a class="home" href="../">Contents</a>
    {side(nxt, "next", "Next")}
  </nav>"""


def series_pager() -> str:
    return """<nav class="pager" aria-label="Series">
    <span class="prev disabled"></span>
    <a class="home" href="../">All replies</a>
    <span class="next disabled"></span>
  </nav>"""


def foot(label: str, slug: str, words: int) -> str:
    href = f"{REPO_BLOB}/{slug}.md"
    return (
        f'<p class="lecture-foot">{esc(label)} · {words:,} words · '
        f'<a href="{href}">{esc(slug)}.md</a></p>'
    )


def article(body: str) -> str:
    return f"""<main id="main" class="lecture-wrap">
    <article class="lecture">
      {body}
    </article>
  </main>"""


def build() -> None:
    if not (SRC / "index.html").is_file():
        raise SystemExit(f"missing finished HTML in {SRC}")

    titles: dict[str, str] = {}
    bodies: dict[str, str] = {}
    originals: dict[str, str] = {}
    for slug in ["index", *LECTURES]:
        raw = (SRC / f"{slug}.html").read_text(encoding="utf-8")
        extracted = extract_body(raw)
        originals[slug] = plain(extracted)
        prefix = "" if slug == "index" else "../"
        bodies[slug] = wrap_tables(rewrite_links(extracted, prefix))
        titles[slug] = heading(bodies[slug])
        if plain(bodies[slug]) != originals[slug]:
            raise SystemExit(f"wording changed while adapting {slug}")

    if DOCS.exists():
        shutil.rmtree(DOCS)
    DOCS.mkdir(parents=True)

    index_words = word_count("index")
    index_body = "\n".join(
        [
            site_bar("../"),
            series_pager(),
            article(bodies["index"]),
            foot("Six lectures", "index", index_words),
            site_footer(),
        ]
    )
    index_title = f"{titles['index']} · Replies on Logic and Lean"
    (DOCS / "index.html").write_text(
        page(
            title=index_title,
            description=subtitle(bodies["index"]),
            canonical=f"{BASE}/looking-inside/",
            css_prefix="../",
            body=index_body,
        ),
        encoding="utf-8",
    )
    print(f"wrote looking-inside ({index_words} words)")

    for i, slug in enumerate(LECTURES):
        prev = (f"../{LECTURES[i - 1]}/", titles[LECTURES[i - 1]]) if i else None
        nxt = (f"../{LECTURES[i + 1]}/", titles[LECTURES[i + 1]]) if i < len(LECTURES) - 1 else None
        words = word_count(slug)
        body = "\n".join(
            [
                site_bar("../../"),
                lecture_pager(prev, nxt),
                article(bodies[slug]),
                lecture_pager(prev, nxt),
                foot(f"Lecture {ROMAN[i]} of {ROMAN[-1]}", slug, words),
                site_footer(),
            ]
        )
        out = DOCS / slug
        out.mkdir()
        (out / "index.html").write_text(
            page(
                title=f"{titles[slug]} · Replies on Logic and Lean",
                description=subtitle(bodies[slug]),
                canonical=f"{BASE}/looking-inside/{slug}/",
                css_prefix="../../",
                body=body,
            ),
            encoding="utf-8",
        )
        print(f"wrote looking-inside/{slug} ({words} words)")


if __name__ == "__main__":
    build()
