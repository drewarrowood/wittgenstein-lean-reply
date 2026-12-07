#!/usr/bin/env python3
"""Build the static GitHub Pages site for the seven replies (adapted from russell-essays/site/build.py)."""

from __future__ import annotations

import shutil
import re
import runpy
from pathlib import Path

import markdown
import html as html_lib

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name
from pygments.style import Style
from pygments.token import (
    Comment,
    Error,
    Generic,
    Keyword,
    Literal,
    Name,
    Number,
    Operator,
    Other,
    Punctuation,
    String,
    Text,
    Token,
    Whitespace,
)
from pygments.util import ClassNotFound

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"
STYLE_SRC = Path(__file__).resolve().parent / "style.css"

SITE_TITLE = "Replies on Logic and Lean"
SITE_AUTHOR = "Ludwig Wittgenstein"
SITE_DATE = "4 December 2026"
BASE_URL = "https://drewarrowood.github.io/wittgenstein-lean-reply"
REPO_BLOB = "https://github.com/drewarrowood/wittgenstein-lean-reply/blob/main"
GITHUB_REPO = "https://github.com/drewarrowood/wittgenstein-lean-reply"

FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&"
    "family=IBM+Plex+Mono:ital,wght@0,400;0,500;1,400&"
    "family=Source+Sans+3:ital,wght@0,400;0,500;0,600;1,400&"
    "family=Source+Serif+4:ital,opsz,wght@"
    "0,8..60,400;0,8..60,500;0,8..60,600;1,8..60,400;1,8..60,500"
    "&display=swap"
)

KATEX_CSS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"
KATEX_JS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"
KATEX_AUTO = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"

FENCE_RE = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)

MD = markdown.Markdown(
    extensions=["sane_lists", "smarty", "tables", "attr_list"],
    output_format="html5",
)

# Example highlighting uses only these four text colours, plus bold.
INK_BLACK = "#000000"
INK_GREEN = "#008000"
INK_RED = "#CC0000"
INK_BLUE = "#0000CC"
CODE_BG = "#ffffff"
CODE_INLINE_BG = "#f6f6f6"

# Lean identifiers the lexer classes as Name, recolored after highlighting.
TYPE_NAMES = {
    "Bool",
    "Cat",
    "Decidable",
    "Empty",
    "EuclideanGeometry",
    "EuclideanSpace",
    "False",
    "Fin",
    "Formula",
    "Grp",
    "Int",
    "KModel",
    "List",
    "MForm",
    "Model",
    "Nat",
    "Option",
    "Prime",
    "Prop",
    "Rat",
    "Real",
    "Sort",
    "String",
    "True",
    "Type",
    "Unit",
    "ValidAr",
    "ZMod",
    "ℕ",
    "ℤ",
    "ℚ",
    "ℝ",
}
TACTIC_NAMES = {
    "apply",
    "by_cases",
    "by_contra",
    "cases",
    "check",
    "constructor",
    "decide",
    "exact",
    "ext",
    "have",
    "induction",
    "intro",
    "left",
    "linarith",
    "norm_num",
    "omega",
    "refine",
    "rfl",
    "ring",
    "rintro",
    "rw",
    "set",
    "show",
    "simp",
    "suffices",
}
ERROR_NAMES = {"sorry", "admit"}
ERROR_COMMENT_RE = re.compile(r"error|unsolved goals|sorry", re.I)


class FourColorStyle(Style):
    """Black, green, red and blue only; bold for emphasis; no italics."""

    name = "fourcolor"
    background_color = CODE_BG
    highlight_color = "#f5f5f5"
    line_number_color = INK_BLACK
    line_number_background_color = CODE_BG
    styles = {
        Token: INK_BLACK,
        Text: INK_BLACK,
        Whitespace: INK_BLACK,
        Error: INK_RED,
        Other: INK_BLACK,
        Comment: INK_GREEN,
        Keyword: f"bold {INK_BLUE}",
        Keyword.Type: f"noinherit {INK_BLUE}",
        Operator: f"bold {INK_BLACK}",
        Operator.Word: f"bold {INK_BLUE}",
        Punctuation: f"bold {INK_BLACK}",
        Name: INK_BLACK,
        Name.Builtin: INK_BLUE,
        Name.Builtin.Pseudo: f"bold {INK_BLACK}",  # Lean's +, =, ∀, etc.
        Name.Class: INK_BLUE,
        Name.Constant: INK_BLUE,
        Name.Decorator: INK_BLUE,
        Name.Exception: INK_RED,
        Name.Namespace: INK_BLUE,
        Name.Tag: f"bold {INK_BLUE}",
        Literal: INK_GREEN,
        String: INK_GREEN,
        Number: INK_GREEN,
        Generic: INK_BLACK,
        Generic.Deleted: INK_RED,
        Generic.Emph: f"bold {INK_BLACK}",
        Generic.EmphStrong: f"bold {INK_BLACK}",
        Generic.Error: INK_RED,
        Generic.Heading: f"bold {INK_BLUE}",
        Generic.Inserted: INK_GREEN,
        Generic.Output: INK_BLACK,
        Generic.Prompt: f"bold {INK_BLACK}",
        Generic.Strong: f"bold {INK_BLACK}",
        Generic.Subheading: f"bold {INK_BLUE}",
        Generic.Traceback: INK_RED,
    }


FORMATTER = HtmlFormatter(
    cssclass="highlight",
    wrapcode=True,
    nowrap=False,
    style=FourColorStyle,
)


def colorize_names(html: str, fails: bool = False) -> str:
    """Recolor Lean names the lexer does not distinguish (types, tactics, sorry).

    In a failing block every comment is the compiler's message, so all of it is red.
    """

    def repl(m: re.Match[str]) -> str:
        raw = m.group(1)
        text = html_lib.unescape(raw)
        if text in ERROR_NAMES:
            return f'<span class="n err-tok">{raw}</span>'
        if text in TYPE_NAMES:
            return f'<span class="n typ-tok">{raw}</span>'
        if text in TACTIC_NAMES:
            return f'<span class="n tac-tok">{raw}</span>'
        return m.group(0)

    html = re.sub(r'<span class="n">([^<]*)</span>', repl, html)

    def comment_repl(m: re.Match[str]) -> str:
        cls, raw = m.group(1), m.group(2)
        if fails or ERROR_COMMENT_RE.search(html_lib.unescape(raw)):
            return f'<span class="{cls} err-tok">{raw}</span>'
        return m.group(0)

    return re.sub(r'<span class="(c|c1|cm|ch|cpf|cs|cp)">([^<]*)</span>', comment_repl, html)


def colorize_inline_code(html: str) -> str:
    """Inline code stays black except error words such as sorry."""

    def repl(m: re.Match[str]) -> str:
        inner = m.group(1)
        text = html_lib.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        if text in ERROR_NAMES:
            return f'<code class="err-tok">{inner}</code>'
        return m.group(0)

    return re.sub(r"<code>(.*?)</code>", repl, html, flags=re.S)

LECTURES = [
    {
        "slug": "before-the-replies",
        "file": "2026-12-04-before-the-replies.md",
        "kind": "intro",
        "subtitle": "What this book is, how to read its examples, and what you can fail at",
        "note": "Before the replies",
        "description": (
            "What this book is (a reply to Russell's Lectures on Logic and Lean, written in "
            "Drew Arrowood's house), how to read the four-colour examples, which Lean files "
            "were compiled, and where the reader can catch the book out."
        ),
    },
    {
        "slug": "what-barbara-shows",
        "file": "2026-12-04-what-barbara-shows.md",
        "subtitle": "Aristotle's moods, and what the tautology already said",
        "reply_to": "Barbara in the Machine",
        "description": (
            "A reply to Russell's first lecture. The perfect moods are the ones a "
            "notation lets you see; the reductions extend what is visible; and "
            "existential import is the setting of the language, which Lean can move "
            "inside only by changing what kind of thing it is."
        ),
    },
    {
        "slug": "one-value-too-many",
        "file": "2026-12-04-one-value-too-many.md",
        "subtitle": "Truth-tables, Frege's stroke, and what decide decides",
        "reply_to": "Two Values and a Universe",
        "description": (
            "Bool is the Tractatus realized: truth read off the symbol by running it. "
            "Prop is where the Tractatus broke, and Lean marks the place with one word, "
            "noncomputable. And the kernel's acceptance is not Frege's stroke surviving; "
            "it shows the stroke was never part of the proposition."
        ),
    },
    {
        "slug": "logic-cannot-be-put-in-a-box",
        "file": "2026-12-04-logic-cannot-be-put-in-a-box.md",
        "subtitle": "The deep embedding, and where saying stops",
        "reply_to": "The Logic Inside the Logic",
        "description": (
            "The deep embedding does not put logic in a box; it puts a logic in a box "
            "made of another logic. De Bruijn indices, soundness, Henkin models and "
            "Löwenheim–Skolem, read against Tractatus 4.12 and 4.1273."
        ),
    },
    {
        "slug": "only-logical-necessity",
        "file": "2026-12-04-only-logical-necessity.md",
        "subtitle": "Kripke frames, and why the box is not a quantifier",
        "reply_to": "Possible Worlds on a Finite Machine",
        "description": (
            "The Kripke box is a restricted generality, and to be general is only to be "
            "accidentally valid for all things. Necessity appears in Russell's Lean only "
            "as validity and in the proof terms that show it. With a concession: there "
            "is more than one logical space."
        ),
    },
    {
        "slug": "what-the-kernel-accepts",
        "file": "2026-12-04-what-the-kernel-accepts.md",
        "subtitle": "Acceptance, proof, and the calculating machine that nods",
        "reply_to": "What Lean Cannot Do",
        "description": (
            "Lean can tell you that its kernel accepted a term. That the statement "
            "follows is what we make of the acceptance, in a practice of checking, "
            "replaying, and building on results. Surveyability, hidden contradiction, "
            "and On Certainty's hinges."
        ),
    },
    {
        "slug": "tell-me-how-you-search",
        "file": "2026-12-04-tell-me-how-you-search.md",
        "subtitle": "The mathematical expedition and the polar expedition",
        "reply_to": "Two Ways to Look for a Proof",
        "description": (
            "Searching inside a system, where you can describe what you will find, and "
            "the mathematical expedition, where you cannot. Euclid's n! + 1, "
            "generalizing q, learned provers as opaque machines, and the tunnel no "
            "daylight falls into."
        ),
    },
    {
        "slug": "what-the-sign-shows",
        "file": "2026-12-04-what-the-sign-shows.md",
        "subtitle": "Equality, rewriting, and the elaborator: a lecture with Pythagoras",
        "reply_to": "Russell's rewriting and elaborator lecture",
        "description": (
            "Definitional equality is shown; propositional equality is said. One "
            "Pythagorean equation on ℕ closes by rfl; the same ink on ℝ needs a proof. "
            "The elaborator chooses the type, and so chooses which kind of proof you owe. "
            "rw, calc and simp as the method of substitution (Tractatus 6.24)."
        ),
    },
    {
        "slug": "the-rule-under-the-types",
        "file": "2026-12-04-the-rule-under-the-types.md",
        "subtitle": "Recursors, the etc., and the hard rock",
        "reply_to": "The Types Under the Proofs",
        "description": (
            "Under the types is a rule, and under the rule a practice. Definitional "
            "and propositional equality, Nat as the general form of number, the recursor "
            "as the 'etc.', large elimination and existence proofs, and choosing the motive."
        ),
    },
    {
        "slug": "what-stands-when-the-name-is-struck",
        "file": "2026-12-04-what-stands-when-the-name-is-struck.md",
        "kind": "coda",
        "subtitle": "A last chapter: Gödel's 17 Gen r, the concessions on both sides, and what the book keeps",
        "note": "After the replies, with Gödel's interlude on 17 Gen r",
        "description": (
            "Strike the word 'true' from Gödel's 17 Gen r and something stands; I lost the "
            "test I set. What of my Appendix III remarks goes, what stays, what is left of "
            "the quarrel (a defect of P, or a feature of it), and a ledger of what Russell "
            "and I have each conceded."
        ),
    },
]

INTRO = (
    "An introduction, eight replies to Bertrand Russell's Lectures on Logic and Lean, "
    "following his order (with the equality and elaborator lecture before induction), and "
    "a last chapter on Gödel's 17 Gen r, written on the 3rd and 4th of December 2026. "
    "They answer from the Tractatus and from the later work: proof as picture and paradigm, "
    "surveyability, rule-following, contradiction, On Certainty, and shown versus said. "
    "Quotations are from the Nachlass texts at wittgensteinnachlass.com, cited by Tractatus "
    "number or Bergen siglum; English renderings of the later German are my own."
)

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def title_from(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("no title")


def word_count(text: str) -> int:
    return len(text.split())


def lexer_for(lang: str):
    key = {"lean": "lean4", "lean-fails": "lean4", "text": "text"}.get(lang, lang)
    if not key:
        return TextLexer()
    try:
        return get_lexer_by_name(key)
    except ClassNotFound:
        return TextLexer()


def render_code(lang: str, code: str) -> str:
    code = code.replace("\r\n", "\n")
    if code.startswith("\n"):
        code = code[1:]
    code = code.rstrip("\n") + "\n"
    html = colorize_names(highlight(code, lexer_for(lang), FORMATTER), fails=(lang == "lean-fails"))
    classes = ["code-block"]
    label = None
    if lang == "lean-fails":
        classes.append("is-fails")
        label = "Does not compile"
    elif lang == "text":
        classes.append("is-output")
        label = "Output"
    label_html = f'<div class="code-label">{esc(label)}</div>' if label else ""
    return f'<div class="{" ".join(classes)}">{label_html}{html}</div>\n'


def render_markdown(text: str) -> str:
    MD.reset()
    return colorize_inline_code(MD.convert(text))


def md_to_html(text: str) -> str:
    pieces: list[str] = []
    pos = 0
    for m in FENCE_RE.finditer(text):
        if m.start() > pos:
            pieces.append(render_markdown(text[pos : m.start()]))
        info = m.group(1).strip()
        lang = info.split()[0] if info else ""
        pieces.append(render_code(lang, m.group(2)))
        pos = m.end()
    if pos < len(text):
        pieces.append(render_markdown(text[pos:]))
    return "\n".join(pieces)


def page_shell(*, title, description, canonical, css_prefix, body_class, body, article=False):
    ogtype = "article" if article else "website"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(SITE_AUTHOR)}">
  <link rel="canonical" href="{esc(canonical)}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="{ogtype}">
  <meta property="og:url" content="{esc(canonical)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{FONTS}">
  <link rel="stylesheet" href="{css_prefix}assets/style.css">
  <link rel="stylesheet" href="{css_prefix}assets/pygments.css">
  <link rel="stylesheet" href="{KATEX_CSS}">
</head>
<body class="{body_class}">
  <a class="skip" href="#main">Skip to content</a>
  {body}
  <script defer src="{KATEX_JS}"></script>
  <script defer src="{KATEX_AUTO}"></script>
  <script>
    document.addEventListener("DOMContentLoaded", function () {{
      if (window.renderMathInElement) {{
        renderMathInElement(document.body, {{
          delimiters: [
            {{left: "$$", right: "$$", display: true}},
            {{left: "\\\\[", right: "\\\\]", display: true}},
            {{left: "$", right: "$", display: false}},
            {{left: "\\\\(", right: "\\\\)", display: false}}
          ],
          throwOnError: false,
          ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
        }});
      }}
    }});
  </script>
</body>
</html>
"""


def site_bar(home_href: str) -> str:
    return f"""<header class="site-bar">
    <a class="brand" href="{home_href}">{esc(SITE_TITLE)}</a>
    <span>{esc(SITE_AUTHOR)}</span>
  </header>"""


def site_footer() -> str:
    src = f'<a href="{GITHUB_REPO}">Source on GitHub</a>'
    return f"""<footer class="site-footer">
    <p>{esc(SITE_AUTHOR)} \u00b7 {esc(SITE_DATE)} \u00b7 Written for Drew Arrowood \u00b7 {src}</p>
  </footer>"""


def pager(lectures, i: int) -> str:
    prev = lectures[i - 1] if i > 0 else None
    nxt = lectures[i + 1] if i < len(lectures) - 1 else None
    prev_html = (
        f'<a class="prev" href="../{prev["slug"]}/"><span class="dir">Previous</span><span class="title">{esc(prev["title"])}</span></a>'
        if prev
        else '<span class="prev disabled"></span>'
    )
    next_html = (
        f'<a class="next" href="../{nxt["slug"]}/"><span class="dir">Next</span><span class="title">{esc(nxt["title"])}</span></a>'
        if nxt
        else '<span class="next disabled"></span>'
    )
    return f"""<nav class="pager" aria-label="Lecture">
    {prev_html}
    <a class="home" href="../">Contents</a>
    {next_html}
  </nav>"""


def build_index(lectures) -> str:
    items = []
    for i, lec in enumerate(lectures):
        if lec.get("note"):
            reply_line = f'<p class="reply-to"><em>{esc(lec["note"])}</em></p>'
        else:
            reply_line = f'<p class="reply-to">Reply to <em>{esc(lec.get("reply_to",""))}</em></p>'
        items.append(
            f"""<li>
      <a href="{lec['slug']}/">
        <span class="num">{lec['num']}</span>
        <div>
          <h2>{esc(lec['title'])}</h2>
          <p class="sub">{esc(lec['subtitle'])}</p>
          {reply_line}
          <p class="desc">{esc(lec['description'])}</p>
          <p class="meta">{lec['words']:,} words</p>
        </div>
      </a>
          </li>"""
        )
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">{esc(SITE_AUTHOR)}</p>
      <h1>{esc(SITE_TITLE)}</h1>
      <p class="dateline">{esc(SITE_DATE)}</p>
    </header>
    <p class="intro">{esc(INTRO)}</p>
    <ol class="lectures">
      {''.join(items)}
    </ol>
    <p class="further-kicker">A further series</p>
    <ol class="lectures">
      <li>
      <a href="looking-inside/">
        <span class="num">A</span>
        <div>
          <h2>What the Experiments Can Show</h2>
          <p class="sub">Six lectures on the grammar of looking inside a language model</p>
          <p class="reply-to">On the experiments in <em>Looking Inside, in Seven Lectures</em></p>
          <p class="desc">These lectures take the same experiments and ask a narrower question: what kind of sentence each result licenses. Some are findings, some are rules for the use of a word, and one kind is neither, which is why it is so tempting to say.</p>
        </div>
      </a>
      </li>
    </ol>
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"{SITE_TITLE} \u00b7 {SITE_AUTHOR}",
        description=INTRO,
        canonical=f"{BASE_URL}/",
        css_prefix="",
        body_class="home",
        body=body,
        article=False,
    )


def build_lecture(lectures, i: int) -> str:
    lec = lectures[i]
    article = md_to_html(lec["text"])
    if lec["kind"] == "intro":
        foot = f"Introduction \u00b7 {lec['words']:,} words \u00b7 {esc(lec['note'])}"
    elif lec["kind"] == "coda":
        foot = f"Last chapter ({lec['num']}) \u00b7 {lec['words']:,} words \u00b7 {esc(lec['note'])}"
    else:
        foot = f"Reply {lec['num']} of {ROMAN[-1]} \u00b7 {lec['words']:,} words \u00b7 reply to {esc(lec.get('reply_to',''))}"
    body = f"""{site_bar("../")}
  {pager(lectures, i)}
  <main id="main" class="lecture-wrap">
    <article class="lecture">
      {article}
    </article>
  </main>
  {pager(lectures, i)}
  <p class="lecture-foot">{foot} \u00b7 <a href="{REPO_BLOB}/{lec['file']}">{esc(lec['file'])}</a></p>
  {site_footer()}
"""
    return page_shell(
        title=f"{lec['title']} \u00b7 {SITE_TITLE}",
        description=lec["description"],
        canonical=f"{BASE_URL}/{lec['slug']}/",
        css_prefix="../",
        body_class="lecture-page",
        body=body,
        article=True,
    )


def build_404() -> str:
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">Not found</p>
      <h1>This page is not here</h1>
      <p class="dateline"><a href="./">Return to the replies</a></p>
    </header>
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"Not found \u00b7 {SITE_TITLE}",
        description="This page is not in the reply series.",
        canonical=f"{BASE_URL}/404.html",
        css_prefix="",
        body_class="home",
        body=body,
    )


def main() -> None:
    lectures = []
    reply_i = 0
    for spec in LECTURES:
        text = (ROOT / spec["file"]).read_text(encoding="utf-8")
        item = dict(spec)
        item.setdefault("kind", "reply")
        if item["kind"] == "intro":
            item["num"] = "0"
        elif item["kind"] == "coda":
            item["num"] = "IX"
        else:
            item["num"] = ROMAN[reply_i]
            reply_i += 1
        item["text"] = text
        item["title"] = title_from(text)
        item["words"] = word_count(text)
        lectures.append(item)

    if DOCS.exists():
        shutil.rmtree(DOCS)
    ASSETS.mkdir(parents=True)
    shutil.copyfile(STYLE_SRC, ASSETS / "style.css")
    pygments_css = FORMATTER.get_style_defs(".highlight")
    # Pygments still emits a yellow special-linenos background; keep it neutral.
    pygments_css = pygments_css.replace("#ffffc0", "#f5f5f5").replace("#ffffcc", "#f5f5f5")
    (ASSETS / "pygments.css").write_text(pygments_css, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / "index.html").write_text(build_index(lectures), encoding="utf-8")
    (DOCS / "404.html").write_text(build_404(), encoding="utf-8")
    for i, lec in enumerate(lectures):
        d = DOCS / lec["slug"]
        d.mkdir()
        (d / "index.html").write_text(build_lecture(lectures, i), encoding="utf-8")
        print(f"wrote {lec['slug']} ({lec['words']} words, title={lec['title']})")
    runpy.run_path(str(Path(__file__).with_name("build_looking_inside.py")), run_name="__main__")
    SLIDES_SRC = Path("/workspace/wittgenstein-lean-reply-slides")
    if SLIDES_SRC.exists():
        for sub in SLIDES_SRC.iterdir():
            if sub.is_dir() and (sub.name == "assets" or sub.name[:2].isdigit()):
                shutil.copytree(sub, DOCS / "slides" / sub.name)
    print(f"built {len(lectures)} pieces into {DOCS}")


if __name__ == "__main__":
    main()
