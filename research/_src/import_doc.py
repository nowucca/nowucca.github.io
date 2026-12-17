#!/usr/bin/env python3
"""Turn an entry summary into an entry body for the Research section.

    python3 import_doc.py <summary.md | docs:<slug> | private doc URL | export.html> <entry id>
                          [--docs <nowucca/docs clone>] [--terms private-terms.json] [--rules rules.json]

The normal source (since 2026-12-17, later the same day) is the entry's private doc,
research/summaries/rxxx-<slug> in nowucca/docs (private.nowucca.com/docs), named as
docs:research/summaries/rxxx-<slug> or by its URL and read from a clone given by --docs or
$DOCS_CHECKOUT. It is Markdown like the project-folder summary, plus optional front matter
(dropped), and its links differ:
  - https://private.nowucca.com/docs/research/summaries/rxxx-... points at that entry's page when
    it is public and is unlinked when not; research/guides/<slug> points at a listed guide; any
    other private-doc link (notes, KDD) is unlinked
  - https://nowucca.com/research/img/<file> is served as /research/img/<file> (the file must be
    committed in research/img/, as before); a media: image (private R2 bucket) is dropped
--terms (the private-terms list, kept outside this repo) fails the import when a term is in the
page; a private-site link or media: image left in the page always fails it.

The source is normally the entry's Markdown summary, research/summaries/Rxxx-<slug>.md
in the project files (since 2026-12-17); a Claude Docs HTML export still works.
That file is the PUBLIC half of the entry and is published as it stands: reading
notes, fetch details and other private material live in the parallel file
research/notes/Rxxx-<slug>.md, which this script never reads. Markdown is
rendered as CommonMark plus tables (markdown-it-py), and then gets the same
clean-up. In a Markdown summary:
  - an "As of <date>. Source: ..." lede under the title is kept, as on the
    entries first filed as Markdown (R119, R901 on)
  - links to another summary (Rxxx-<slug>.md) point at that entry's page when it
    is public, and are unlinked when it is not
  - images are written ![alt](/research/img/<file>) and diagrams as
    <figure data-embed="node/<id>"></figure>, as in an export

Writes entries/<slug>.html (slug from entries.json). Generic clean-up:
  - drops the doc's byline paragraph (date chip and @mention)
  - points claude.ai artifact links at the entry's page here when that entry is
    public, and unlinks them (keeping the words) when it is not
  - drops list items that are about an entry that is not public
  - turns <figure data-embed="node/<id>"> (and mermaid code blocks, saved as
    diagrams/mmd-<hash>.mmd) into a placeholder the build fills
    with diagrams/<id>.svg
  - points <img src="blob/<id>"> (an image uploaded into the doc) at
    /research/img/<id>.<ext> when that file is committed, and drops the image
    with a warning when it is not, so a page never shows a broken image

--rules names a JSON file of exact replacements per entry id, kept OUTSIDE this
repo because the text it removes is what shouldn't be published. It is only
needed for Claude Docs exports; a split Markdown summary needs no rules:
  {"R005": [["old text", "new text"], ...]}
Each old text must occur exactly once in the cleaned HTML.
"""
import hashlib, json, re, sys, argparse
from pathlib import Path
from bs4 import BeautifulSoup
sys.path.insert(0, str(Path(__file__).resolve().parent))
import privdocs

HERE = Path(__file__).resolve().parent


BLOCKS = {"p", "ul", "ol", "pre", "blockquote", "table", "figure", "h1", "h2", "h3", "h4", "h5", "h6", "hr"}


def docs_shape(soup):
    """Give Markdown-rendered HTML the shape of a Claude Docs export (heading ids,
    <li><p>, no whitespace between list and table tags, one block per line), so the
    redaction rules written against exports still match."""
    from bs4 import NavigableString
    for h in soup.find_all(re.compile(r"^h[1-6]$")):
        t = re.sub(r"[^\w\s-]|_", "", h.get_text().lower())
        h["id"] = re.sub(r"[\s-]+", "-", t).strip("-")
    for el in soup.find_all(["ul", "ol", "li", "table", "thead", "tbody", "tr"]):
        for c in list(el.children):
            if isinstance(c, NavigableString) and not c.strip():
                c.extract()
    for li in soup.find_all("li"):
        run = []
        for c in list(li.children) + [None]:
            if c is not None and not (getattr(c, "name", None) in BLOCKS):
                run.append(c)
                continue
            if run and any(str(x).strip() for x in run):
                p = soup.new_tag("p")
                run[0].insert_before(p)
                for x in run:
                    p.append(x.extract())
                if isinstance(p.contents[-1], NavigableString):
                    p.contents[-1].replace_with(p.contents[-1].rstrip())
            run = []
    for li in soup.find_all("li"):
        p = li.find("p", recursive=False)
        first = p.contents[0] if p and p.contents else None
        m = re.match(r"\[([ xX])\] ", first) if isinstance(first, NavigableString) else None
        if m:
            li["data-checked"] = "true" if m.group(1) != " " else "false"
            first.replace_with(first[m.end():])
            box = soup.new_tag("input", attrs={"disabled": "", "type": "checkbox"})
            if m.group(1) != " ":
                box["checked"] = ""
            p.insert(0, box)
            box.insert_after(" ")
    for c in list(soup.children):
        if isinstance(c, NavigableString) and not c.strip():
            c.extract()
    for c in list(soup.children)[1:]:
        c.insert_before("\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("export")
    ap.add_argument("entry_id")
    ap.add_argument("--rules")
    ap.add_argument("--docs", help="clone of nowucca/docs for docs:<slug> sources (else $DOCS_CHECKOUT)")
    ap.add_argument("--terms", help="JSON list of private terms, kept outside the repo")
    a = ap.parse_args()
    src_path, doc_slug = privdocs.resolve(a.export, a.docs)
    guide_slugs = {g["slug"] for g in json.loads((HERE / "guides.json").read_text())["guides"]}

    cfg = json.loads((HERE / "entries.json").read_text())
    by_id = {e["id"]: e for e in cfg["entries"]}
    by_artifact = {e["artifact"].rsplit("/", 1)[-1]: e for e in cfg["entries"]}
    entry = by_id[a.entry_id]
    public = set(by_id)

    src_text = src_path.read_text()
    is_md = src_path.suffix == ".md"
    if is_md:
        src_text = privdocs.strip_front_matter(src_text)
        from markdown_it import MarkdownIt
        src_text = MarkdownIt("commonmark", {"html": True}).enable("table").render(src_text)
    soup = BeautifulSoup(src_text, "html.parser")
    if is_md:
        docs_shape(soup)

    h1 = soup.find("h1")
    if h1:
        h1.decompose()  # the page template prints the title
    for p in soup.find_all("p"):
        if is_md:
            break
        if p.find(attrs={"data-atom": "mention"}) or (p.find("time") and len(p.get_text(strip=True)) < 60):
            p.decompose()
            break

    for link in soup.find_all("a", href=True):
        mapped = privdocs.map_link(link["href"], by_id, guide_slugs)
        if mapped is not None:
            if mapped:
                link["href"] = mapped
            else:
                link.unwrap()
            continue
        m = re.match(r"(?:\.\./)?(R\d{3})-[a-z0-9][a-z0-9-]*\.md$", link["href"])
        if m:
            target = by_id.get(m.group(1))
            if target:
                link["href"] = f"/research/{target['slug']}/"
            else:
                link.unwrap()
            continue
        if re.match(r"[^:/]+\.md$|\.\./|private/", link["href"]):
            link.unwrap()  # another summary that is not an entry page
            continue
        m = re.match(r"https://claude\.ai/(?:code/)?artifact/([A-Za-z0-9_-]+)", link["href"])
        if not m:
            continue
        target = by_artifact.get(m.group(1))
        if target:
            link["href"] = f"/research/{target['slug']}/"
        else:
            link.unwrap()

    def hidden_lead(text):
        m = re.match(r"\s*(R\d{3})\b", text)
        return bool(m and m.group(1) not in public)

    for li in soup.find_all("li"):
        if hidden_lead(li.get_text()):
            li.decompose()
    for ul in soup.find_all(["ul", "ol"]):
        if not ul.find("li"):
            ul.decompose()

    for fig in soup.find_all("figure", attrs={"data-embed": True}):
        node = fig["data-embed"].split("/", 1)[-1]
        cap = fig.find("figcaption")
        new = soup.new_tag("figure", attrs={"class": "diagram", "data-diagram": node})
        if cap:
            c = soup.new_tag("figcaption")
            c.string = cap.get_text()
            new.append(c)
        fig.replace_with(new)

    # Images uploaded into the doc export as <img src="blob/<id>">, which only
    # resolves inside claude.ai. Serve a committed copy from research/img/.
    img_dir = HERE.parent / "img"
    for img in soup.find_all("img", src=True):
        if img["src"].startswith("media:"):
            print(f"warning: {a.entry_id}: dropped a private media: image ({img['src']}); stage a copy in research/img to publish it", file=sys.stderr)
            parent = img.parent
            img.decompose()
            if parent.name == "p" and not parent.get_text(strip=True) and not parent.find(True):
                parent.decompose()
            continue
        img["src"] = privdocs.public_img(img["src"]) or img["src"]
        m = re.match(r"blob/([A-Za-z0-9_-]+)$", img["src"])
        f = re.match(r"/research/img/([^/]+)$", img["src"])
        if m:
            hits = sorted(img_dir.glob(m.group(1) + ".*")) if img_dir.is_dir() else []
        elif f:
            hits = [img_dir / f.group(1)] if (img_dir / f.group(1)).is_file() else []
        else:
            continue
        if hits:
            img["src"] = f"/research/img/{hits[0].name}"
            img["loading"] = "lazy"
            img["style"] = "max-width:100%;height:auto"
        else:
            print(f"warning: {a.entry_id}: no research/img/{(m or f).group(1)}{'.*' if m else ''} for an image; dropped it", file=sys.stderr)
            parent = img.parent
            img.decompose()
            if parent.name == "p" and not parent.get_text(strip=True) and not parent.find(True):
                parent.decompose()

    # Mermaid code blocks become diagrams too: the source goes to
    # diagrams/mmd-<hash>.mmd and render_mermaid.js draws the SVG.
    for code in soup.select("pre > code.language-mermaid"):
        src = code.get_text().strip() + "\n"
        node = "mmd-" + hashlib.sha1(src.encode()).hexdigest()[:12]
        (HERE / "diagrams" / f"{node}.mmd").write_text(src)
        code.parent.replace_with(soup.new_tag("figure", attrs={"class": "diagram", "data-diagram": node}))

    html = str(soup).strip()

    if a.rules:
        rules = json.loads(Path(a.rules).read_text()).get(a.entry_id, [])
        for old, new in rules:
            n = html.count(old)
            if n == 0 and is_md:
                print(f"warning: {a.entry_id}: rule matched 0 times: {old[:80]!r}", file=sys.stderr)
                continue
            if n != 1:
                sys.exit(f"{a.entry_id}: rule matched {n} times: {old[:80]!r}")
            html = html.replace(old, new)

    bad = privdocs.privacy_check(html, BeautifulSoup(html, "html.parser").get_text(" "),
                                 json.loads(Path(a.terms).read_text()) if a.terms else None)
    if bad:
        sys.exit(f"{a.entry_id}: not written, private material in the page: {bad}")

    leftovers = sorted({r for r in re.findall(r"\bR\d{3}\b", html) if r not in public})
    if leftovers:
        print(f"warning: {a.entry_id} still mentions non-public entries: {', '.join(leftovers)}", file=sys.stderr)

    out = HERE / entry["file"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html + "\n")
    print(f"wrote {out.relative_to(HERE)}")


if __name__ == "__main__":
    main()
