#!/usr/bin/env python3
"""Turn a field guide's Claude Docs HTML export into a guide body for /research/guides/.

    python3 import_guide.py <guide.md | docs:research/guides/<slug> | private doc URL | export.html> <slug>
                            --terms private-terms.json [--rules rules.json] [--docs <nowucca/docs clone>]

Since 2026-12-17 a guide's full private version is a private doc, research/guides/<slug> in
nowucca/docs (private.nowucca.com/docs), read from a clone given by --docs or $DOCS_CHECKOUT.
Markdown is rendered as CommonMark plus tables (markdown-it-py); front matter and the
"<date> · @name" byline line are dropped. Links to private docs: a summary points at its entry page
when public (a claim id such as R147-f1 as the link text picks the entry), a listed guide at its
guide page, anything else (notes, KDD) is unlinked. The private doc keeps how each source was read;
strip those notes from the result as before (a --rules entry "guide:<slug>" or by hand).

Writes guides/<slug>.html. The guide must already be listed in guides.json (which happens only
after the site owner approves it). Stricter than import_doc.py, because a guide cites many entries:
  - claude.ai artifact links to public entries point at the entry page here; any other
    claude.ai link is unlinked
  - claim ids such as R147-f1 keep their text and link to the entry page
  - it FAILS (writes nothing) if the cleaned text mentions an entry that is not public, or a
    private term from --terms (a JSON list kept OUTSIDE this repo, like the rules file)
--rules uses the same file as import_doc.py, keyed by "guide:<slug>".
"""
import json, re, sys, argparse
from pathlib import Path
from bs4 import BeautifulSoup
sys.path.insert(0, str(Path(__file__).resolve().parent))
import privdocs

HERE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("export")
    ap.add_argument("slug")
    ap.add_argument("--rules")
    ap.add_argument("--terms", required=True, help="JSON list of private terms, kept outside the repo")
    ap.add_argument("--docs", help="clone of nowucca/docs for docs:<slug> sources (else $DOCS_CHECKOUT)")
    a = ap.parse_args()
    src_path, _ = privdocs.resolve(a.export, a.docs)
    PRIVATE = re.compile(r"\b(" + "|".join(map(re.escape, json.loads(Path(a.terms).read_text()))) + r")\b", re.I)
    cfg = json.loads((HERE / "entries.json").read_text())
    guides = {g["slug"]: g for g in json.loads((HERE / "guides.json").read_text())["guides"]}
    if a.slug not in guides:
        sys.exit(f"{a.slug} is not in guides.json; add it only after it is approved")
    by_artifact = {e["artifact"].rsplit("/", 1)[-1]: e for e in cfg["entries"]}
    public = {e["id"] for e in cfg["entries"]}
    by_id = {e["id"]: e for e in cfg["entries"]}

    src_text = src_path.read_text()
    is_md = src_path.suffix == ".md"
    if is_md:
        from markdown_it import MarkdownIt
        src_text = MarkdownIt("commonmark", {"html": True}).enable("table").render(privdocs.strip_front_matter(src_text))
    soup = BeautifulSoup(src_text, "html.parser")
    if is_md:  # the exported byline: "Dec 14, 2026 · @Steven Atkinson"
        for p in soup.find_all("p", limit=3):
            if re.match(r"^\w{3} \d{1,2}, \d{4}( · @.*)?$", p.get_text(strip=True)):
                p.decompose()
                break
    guide_slugs = set(guides)
    h1 = soup.find("h1")
    if h1:
        h1.decompose()
    for p in soup.find_all("p"):
        if p.find(attrs={"data-atom": "mention"}) or (p.find("time") and len(p.get_text(strip=True)) < 60):
            p.decompose()
            break
    for link in soup.find_all("a", href=True):
        mapped = privdocs.map_link(link["href"], by_id, guide_slugs)
        if mapped is not None:
            cid = re.match(r"\s*(R\d{3})-[fc]\d+\s*$", link.get_text())
            if cid and cid.group(1) in by_id and mapped != "" and not mapped.startswith("/research/guides/"):
                mapped = f"/research/{by_id[cid.group(1)]['slug']}/"
            if mapped:
                link["href"] = mapped
            else:
                link.unwrap()
            continue
        m = re.match(r"https://claude\.ai/(?:code/)?artifact/([A-Za-z0-9_-]+)", link["href"])
        if not m:
            continue
        t = by_artifact.get(m.group(1))
        cid = re.match(r"\s*(R\d{3})-[fc]\d+\s*$", link.get_text())
        if cid and cid.group(1) in by_id:
            t = by_id[cid.group(1)]  # one doc can hold several entries; the claim id names the right one
        if t:
            link["href"] = f"/research/{t['slug']}/"
        else:
            link.unwrap()
    for img in soup.find_all("img", src=True):
        img["src"] = privdocs.public_img(img["src"]) or img["src"]
        if not img["src"].startswith("/research/img/"):
            print(f"warning: dropped an image that is not on the public site: {img['src'][:80]}", file=sys.stderr)
            img.decompose()
    html = str(soup).strip()
    if a.rules:
        for old, new in json.loads(Path(a.rules).read_text()).get(f"guide:{a.slug}", []):
            if html.count(old) != 1:
                sys.exit(f"rule matched {html.count(old)} times: {old[:80]!r}")
            html = html.replace(old, new)
    text = BeautifulSoup(html, "html.parser").get_text(" ")
    bad = sorted({r for r in re.findall(r"\bR\d{3}\b", text) if r not in public})
    terms = sorted({m.group(0) for m in PRIVATE.finditer(text)})
    traces = privdocs.privacy_check(html, "", None)
    if bad or terms or traces:
        sys.exit(f"not written: non-public entries {bad} private terms {terms} private links {traces}")
    out = HERE / "guides" / f"{a.slug}.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html + "\n")
    print(f"wrote {out.relative_to(HERE)}")


if __name__ == "__main__":
    main()
