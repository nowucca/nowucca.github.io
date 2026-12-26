#!/usr/bin/env python3
"""Build /sayings/: quotes, proverbs, parables and rules-to-live-by lists gathered from
brainrot-antidote reels that recommend words rather than videos. Sits alongside /speeches/
(the weekly pep talk) and shares its look.

Inputs:  sayings/collections/<slug>.json
    {"slug", "title", "kind" (quotes|proverbs|parables|rules|habits|advice), "reel_title",
     "creator", "reel" (url), "added" (YYYY-MM-DD), "order"?, "intro"?, "close"?,
     "items": [{"text", "attribution"?}, ...]}
Outputs: sayings/index.html (every collection on one page, with a jump list)
         _library.json + library/index.html (via speeches/build.py's rebuild_library)

Usage: python3 sayings/build.py   (stdlib only)
"""
import html
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "speeches"))
import build as speeches  # noqa: E402  (reuses head(), FONTS and the library rebuild)

# Cloudflare Web Analytics beacon (public token), same tag nowucca-publish adds. Feeds the Crux ops map.
BEACON = ("<!-- nwc-beacon --><script defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" "
          "data-cf-beacon='{\"token\": \"7590a3c77fd64bf39b24297269d054e6\"}'></script><!-- nwc-beacon -->")

SECTION_TITLE = "Sayings worth keeping"
SECTION_LEDE = ("Quotes, proverbs, parables and rules to live by, gathered from the short videos "
                "that also feed the Watch lists. A companion to the weekly pep talk.")
KIND = {"quotes": "Quotes", "proverbs": "Proverbs", "parables": "Parables",
        "rules": "Rules to live by", "habits": "Habits", "advice": "Advice"}
e = lambda s: html.escape(str(s), quote=True)


def load():
    cs = [json.loads(p.read_text()) for p in sorted((HERE / "collections").glob("*.json"))]
    cs.sort(key=lambda c: (c["added"], -c.get("order", 0)), reverse=True)
    return cs


def collection(c):
    items = "\n".join(
        f'<li><span class="say">{e(i["text"])}</span>'
        + (f' <span class="who">{e(i["attribution"])}</span>' if i.get("attribution") else "")
        + "</li>" for i in c["items"])
    intro = f'<p class="intro">{e(c["intro"])}</p>' if c.get("intro") else ""
    close = f'<p class="intro">{e(c["close"])}</p>' if c.get("close") else ""
    return f"""<section class="coll" id="{e(c['slug'])}">
  <span class="label">{e(KIND.get(c['kind'], c['kind']))} · {len(c['items'])}</span>
  <h2><a href="#{e(c['slug'])}">{e(c['title'])}</a></h2>
  {intro}
  <ol class="sayings">
{items}
  </ol>
  {close}
  <p class="src label">From <a href="{e(c['reel'])}" rel="noopener">“{e(c['reel_title'])}”</a> by {e(c['creator'])} · added {e(c['added'])}</p>
</section>"""


def page(cs):
    total = sum(len(c["items"]) for c in cs)
    latest = max((c["added"] for c in cs), default="")
    jump = " ".join(f'<a href="#{e(c["slug"])}">{e(c["title"])}</a>' for c in cs)
    return speeches.head(SECTION_TITLE, '<link rel="stylesheet" href="/sayings/style.css">\n') + f"""<main class="wrap">
<nav class="crumbs label"><a href="/library/">&larr; All pages</a><a href="/speeches/">Weekly pep talk</a><a href="/watch/">Watch lists</a><a href="/booklist/">Booklist</a></nav>
<header class="masthead">
  <span class="label">nowucca.com · Sayings</span>
  <h1>{e(SECTION_TITLE)}</h1>
  <p class="lede">{e(SECTION_LEDE)}</p>
  <div class="meta label"><span>{len(cs)} lists</span><span>{total} sayings</span><span>Updated {latest}</span></div>
</header>
<nav class="jump label">{jump}</nav>
{chr(10).join(collection(c) for c in cs)}
<footer class="foot">
  <p>Proverbs and quotes are as they appeared on screen in each source video, with the speaker named where the quote is widely known. Each list links back to the video it came from.</p>
  <p><a href="/speeches/">Read this week's pep talk &rarr;</a></p>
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
    lib["sections"]["sayings"] = {**lib["sections"].get("sayings", {}), "title": SECTION_TITLE,
                                  "lede": SECTION_LEDE, "items": [], "external": True,
                                  "href": "/sayings/", "updated": max(c["added"] for c in cs)}
    (ROOT / "_library.json").write_text(json.dumps(lib, indent=2, ensure_ascii=False) + "\n")
    eds = speeches.load()
    speeches.rebuild_library(eds[-1]["date"])
    print(f"built /sayings/: {len(cs)} lists, {sum(len(c['items']) for c in cs)} sayings")


if __name__ == "__main__":
    main()
