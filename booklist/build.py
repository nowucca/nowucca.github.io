#!/usr/bin/env python3
"""Build /booklist/: book picks gathered from brainrot-antidote reels that recommend books
rather than videos. Sits alongside /sayings/ and /watch/ and shares the /sayings/ look.

Inputs:  booklist/collections/<slug>.json
    {"slug", "title", "reel_title", "creator", "reel" (url), "added" (YYYY-MM-DD), "order"?,
     "books": [{"title", "author", "why"}, ...]}
    Optional: "kind" (label, default "Books"); "own_notes": true when the notes are ours, not the reel's.
    Series lists: "sources": [{"title", "url"}] instead of reel_title/creator/reel (notes are ours), and
    each book is a series with "first" (its first book, used for the link) and "year" (first published).
Outputs: booklist/index.html, plus _library.json + library/index.html (via speeches/build.py)

Usage: python3 booklist/build.py   (stdlib only)
"""
import html
import json
import pathlib
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "speeches"))
import build as speeches  # noqa: E402

BEACON = ("<!-- nwc-beacon --><script defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" "
          "data-cf-beacon='{\"token\": \"7590a3c77fd64bf39b24297269d054e6\"}'></script><!-- nwc-beacon -->")

SECTION_TITLE = "Booklist"
SECTION_LEDE = ("Books worth reading instead of scrolling, picked from the same kind of short videos "
                "that feed the Watch lists and Sayings, plus a few reader polls.")
e = lambda s: html.escape(str(s), quote=True)


def load():
    cs = [json.loads(p.read_text()) for p in sorted((HERE / "collections").glob("*.json"))]
    cs.sort(key=lambda c: (c["added"], -c.get("order", 0)), reverse=True)
    return cs


def book_url(b):
    q = urllib.parse.urlencode({"title": b.get("first", b["title"]), "author": b["author"]})
    return f"https://openlibrary.org/search?{q}"


def byline(b):
    first = f' · starts with <i>{e(b["first"])}</i> ({e(b["year"])})' if b.get("first") else ""
    return e(b["author"]) + first


def source(c):
    if c.get("sources"):
        links = "; ".join(f'<a href="{e(s["url"])}" rel="noopener">{e(s["title"])}</a>' for s in c["sources"])
        return f"Chosen with help from {links} · notes are ours"
    note = " · notes are ours" if c.get("own_notes") else ""
    return (f'From <a href="{e(c["reel"])}" rel="noopener">“{e(c["reel_title"])}”</a> '
            f'by {e(c["creator"])}{note}')


def collection(c):
    items = "\n".join(
        f'<li><span class="bt"><a href="{e(book_url(b))}" rel="noopener">{e(b["title"])}</a></span>'
        f'<span class="by">{byline(b)}</span><span class="why">{e(b["why"])}</span></li>'
        for b in c["books"])
    return f"""<section class="coll" id="{e(c['slug'])}">
  <span class="label">{e(c.get("kind", "Books"))} · {len(c['books'])}</span>
  <h2><a href="#{e(c['slug'])}">{e(c['title'])}</a></h2>
  <ol class="books">
{items}
  </ol>
  <p class="src label">{source(c)} · added {e(c['added'])}</p>
</section>"""


def page(cs):
    total = sum(len(c["books"]) for c in cs)
    latest = max((c["added"] for c in cs), default="")
    jump = " ".join(f'<a href="#{e(c["slug"])}">{e(c["title"])}</a>' for c in cs)
    extra = ('<link rel="stylesheet" href="/sayings/style.css">\n'
             '<link rel="stylesheet" href="/booklist/style.css">\n')
    return speeches.head(SECTION_TITLE, extra) + f"""<main class="wrap">
<nav class="crumbs label"><a href="/library/">&larr; All pages</a><a href="/watch/">Watch lists</a><a href="/sayings/">Sayings</a></nav>
<header class="masthead">
  <span class="label">nowucca.com · Booklist</span>
  <h1>{e(SECTION_TITLE)}</h1>
  <p class="lede">{e(SECTION_LEDE)}</p>
  <div class="meta label"><span>{len(cs)} list{"s" if len(cs) != 1 else ""}</span><span>{total} picks</span><span>Updated {latest}</span></div>
</header>
{'<nav class="jump label">' + jump + '</nav>' if len(cs) > 1 else ''}
{chr(10).join(collection(c) for c in cs)}
<footer class="foot">
  <p>Unless a list says otherwise, each note is how the source video sums up the book. Titles link to Open Library, and each list links back to where it came from.</p>
  <p><a href="/watch/">Browse the Watch lists &rarr;</a></p>
</footer>
</main>
{BEACON}
</body>
</html>
"""


def main():
    cs = load()
    (HERE / "index.html").write_text(page(cs))
    lib = json.loads((ROOT / "_library.json").read_text())
    lib["sections"]["booklist"] = {**lib["sections"].get("booklist", {}), "title": SECTION_TITLE,
                                   "lede": SECTION_LEDE, "items": [], "external": True,
                                   "href": "/booklist/", "updated": max(c["added"] for c in cs)}
    (ROOT / "_library.json").write_text(json.dumps(lib, indent=2, ensure_ascii=False) + "\n")
    eds = speeches.load()
    speeches.rebuild_library(eds[-1]["date"])
    print(f"built /booklist/: {len(cs)} lists, {sum(len(c['books']) for c in cs)} books")


if __name__ == "__main__":
    main()
