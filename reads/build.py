#!/usr/bin/env python3
"""Build /reads/: articles gathered from brainrot-antidote reels that recommend things to read
online rather than videos or books. Sits alongside /booklist/, /sayings/ and /watch/ and shares the /booklist/ look.

Inputs:  reads/collections/<slug>.json
    {"slug", "title", "reel_title", "creator", "reel" (url), "added" (YYYY-MM-DD), "order"?,
     "articles": [{"title", "author", "url", "why"}, ...]}
Outputs: reads/index.html, plus _library.json + library/index.html (via speeches/build.py)

Usage: python3 reads/build.py   (stdlib only)
"""
import html
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "speeches"))
import build as speeches  # noqa: E402

BEACON = ("<!-- nwc-beacon --><script defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" "
          "data-cf-beacon='{\"token\": \"7590a3c77fd64bf39b24297269d054e6\"}'></script><!-- nwc-beacon -->")

SECTION_TITLE = "Reading list"
SECTION_LEDE = ("Articles worth reading instead of scrolling, picked from the same kind of short videos "
                "that feed the Watch lists and Booklist.")
e = lambda s: html.escape(str(s), quote=True)


def load():
    cs = [json.loads(p.read_text()) for p in sorted((HERE / "collections").glob("*.json"))]
    cs.sort(key=lambda c: (c["added"], -c.get("order", 0)), reverse=True)
    return cs


def collection(c):
    items = "\n".join(
        f'<li><span class="bt"><a href="{e(b["url"])}" rel="noopener">{e(b["title"])}</a></span>'
        f'<span class="by">{e(b["author"])}</span><span class="why">{e(b["why"])}</span></li>'
        for b in c["articles"])
    return f"""<section class="coll" id="{e(c['slug'])}">
  <span class="label">Articles · {len(c['articles'])}</span>
  <h2><a href="#{e(c['slug'])}">{e(c['title'])}</a></h2>
  <ol class="books">
{items}
  </ol>
  <p class="src label">From <a href="{e(c['reel'])}" rel="noopener">“{e(c['reel_title'])}”</a> by {e(c['creator'])} · added {e(c['added'])}</p>
</section>"""


def page(cs):
    total = sum(len(c["articles"]) for c in cs)
    latest = max((c["added"] for c in cs), default="")
    jump = " ".join(f'<a href="#{e(c["slug"])}">{e(c["title"])}</a>' for c in cs)
    extra = ('<link rel="stylesheet" href="/sayings/style.css">\n'
             '<link rel="stylesheet" href="/booklist/style.css">\n')
    return speeches.head(SECTION_TITLE, extra) + f"""<main class="wrap">
<nav class="crumbs label"><a href="/library/">&larr; All pages</a><a href="/watch/">Watch lists</a><a href="/booklist/">Booklist</a><a href="/sayings/">Sayings</a></nav>
<header class="masthead">
  <span class="label">nowucca.com · Reading list</span>
  <h1>{e(SECTION_TITLE)}</h1>
  <p class="lede">{e(SECTION_LEDE)}</p>
  <div class="meta label"><span>{len(cs)} list{"s" if len(cs) != 1 else ""}</span><span>{total} articles</span><span>Updated {latest}</span></div>
</header>
{'<nav class="jump label">' + jump + '</nav>' if len(cs) > 1 else ''}
{chr(10).join(collection(c) for c in cs)}
<footer class="foot">
  <p>Each note draws on the source video or the opening lines of the article. Titles link to the original post on X; each list links back to the video it came from.</p>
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
    lib["sections"]["reads"] = {**lib["sections"].get("reads", {}), "title": SECTION_TITLE,
                                   "lede": SECTION_LEDE, "items": [], "external": True,
                                   "href": "/reads/", "updated": max(c["added"] for c in cs)}
    (ROOT / "_library.json").write_text(json.dumps(lib, indent=2, ensure_ascii=False) + "\n")
    eds = speeches.load()
    speeches.rebuild_library(eds[-1]["date"])
    print(f"built /reads/: {len(cs)} lists, {sum(len(c['articles']) for c in cs)} articles")


if __name__ == "__main__":
    main()
