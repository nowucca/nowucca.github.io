"""Build research/search-index.json, the keyword index behind /research/search/.

Called by build.py on every publish, so the index always matches the pages that were
just written. It reads only what those pages show: entry metadata from entries.json
(never the `artifact` link), the cleaned entry bodies in entries/, the approved guide
bodies in guides/ (listed in guides.json), and the credited authors. Those bodies are
already redacted by import_doc.py / import_guide.py, so nothing private reaches the index.

Format (kept compact; the browser loads it on first use):
  docs: [{k: "entry"|"guide"|"author", id, title, url, meta, summary, tags, by}]
  secs: [[doc index, heading, anchor, text]]   text blocks joined by "\n"
"""
import json, re
from html.parser import HTMLParser

BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "td", "th", "blockquote",
         "figcaption", "pre", "div", "section", "dt", "dd", "br", "table"}
SKIP = {"svg", "script", "style", "button"}


class Sections(HTMLParser):
    """Split an article body into sections at each <h2>, keeping its id as the anchor."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.secs = [["", "", []]]  # heading, anchor, text parts
        self.skip = 0
        self.head = None  # (anchor, parts) while inside an h2

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag == "h2":
            self.head = (dict(attrs).get("id") or "", [])
        elif tag in BLOCK:
            self.secs[-1][2].append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag == "h2" and self.head is not None:
            anchor, parts = self.head
            self.secs.append([norm_space("".join(parts)), anchor, []])
            self.head = None
        elif tag in BLOCK:
            self.secs[-1][2].append("\n")

    def handle_data(self, data):
        if self.skip:
            return
        (self.head[1] if self.head is not None else self.secs[-1][2]).append(data)


def norm_space(s):
    return re.sub(r"\s+", " ", s).strip()


def sections(body):
    p = Sections()
    p.feed(body)
    out = []
    for head, anchor, parts in p.secs:
        lines = [norm_space(x) for x in "".join(parts).split("\n")]
        text = "\n".join(x for x in lines if x)
        if text or head:
            out.append((head, anchor, text))
    return out


def build(src, out, entries, theme_of, sub_of, guides, authors):
    docs, secs = [], []

    def add(doc, body=None):
        i = len(docs)
        docs.append(doc)
        if body is not None:
            for head, anchor, text in sections(body):
                secs.append([i, head, anchor, text])

    for g in guides:
        add({"k": "guide", "id": "", "title": g["title"], "url": f'/research/guides/{g["slug"]}/',
             "meta": f'Field guide · {len(g["entries"])} sources · updated {g["updated"]}',
             "summary": g["summary"], "tags": [], "by": ""},
            (src / "guides" / f'{g["slug"]}.html').read_text())
    for rid in sorted(entries, key=lambda r: int(r[1:]), reverse=True):
        x = entries[rid]
        add({"k": "entry", "id": rid, "title": x["title"], "url": f'/research/{x["slug"]}/',
             "meta": f'{theme_of[rid]["title"]} › {sub_of[rid]["title"]} · added {x["added"]}',
             "summary": x["summary"], "tags": list(x["tags"]), "by": x["by"]},
            (src / x["file"]).read_text())
    for a in authors:
        n = len(a["entries"])
        add({"k": "author", "id": "", "title": a["name"], "url": f'/research/authors/{a["slug"]}/',
             "meta": f'Author · {n} entr{"y" if n == 1 else "ies"}' + (" · trusted" if a["trusted"] else ""),
             "summary": a["specialty"] or "", "tags": list(a["top_tags"]), "by": ""})

    data = {"docs": docs, "secs": secs}
    path = out / "search-index.json"
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    return len(docs), path.stat().st_size
