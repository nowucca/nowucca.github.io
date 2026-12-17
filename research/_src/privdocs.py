"""Private docs (private.nowucca.com/docs, repo nowucca/docs) as the source of entry and guide bodies.

Since 2026-12-17 the research pipeline writes to private docs:
  research/summaries/rxxx-<slug>   the PUBLIC half of an entry (imported here as it stands)
  research/notes/rxxx-<slug>       the private half (never read here)
  research/guides/<guide-slug>     a field guide (full private version)
  research/kdd/...                 private KDD lessons (never read here)

A source can be named three ways:
  a file path                                      (any .md, e.g. docs/research/summaries/r001-x.md)
  docs:<slug>                                      read from a nowucca/docs checkout
  https://private.nowucca.com/docs/<slug>          the same
The checkout is --docs or $DOCS_CHECKOUT (a clone of nowucca/docs).
"""
import os, re
from pathlib import Path

PRIVATE_URL = re.compile(r"^(?:https?://private\.nowucca\.com)?/docs/([a-z0-9][a-z0-9/-]*?)/?(?:[#?].*)?$")
SUMMARY = re.compile(r"^research/summaries/(r\d{3})-(?!r\d{3}-)[a-z0-9-]+$")  # r041-r045-... is a survey, not an entry
GUIDE = re.compile(r"^research/guides/([a-z0-9-]+)$")
PUBLIC_IMG = re.compile(r"^https://(?:www\.)?nowucca\.com(/research/img/[^/?#]+)$")


def resolve(arg, checkout=None):
    """Return (path, slug or None) for a source argument."""
    m = re.match(r"^docs:(.+)$", arg) or PRIVATE_URL.match(arg)
    if not m:
        return Path(arg), None
    slug = m.group(1).strip("/")
    root = checkout or os.environ.get("DOCS_CHECKOUT")
    if not root:
        raise SystemExit(f"{arg}: a private doc needs --docs <nowucca/docs clone> or DOCS_CHECKOUT")
    p = Path(root).expanduser() / "docs" / f"{slug}.md"
    if not p.is_file():
        raise SystemExit(f"{arg}: no {p} (pull the docs checkout?)")
    return p, slug


def strip_front_matter(text):
    m = re.match(r"^---\r?\n[\s\S]*?\r?\n---\r?\n?", text)
    return text[m.end():] if m else text


def map_link(href, by_id, guide_slugs):
    """For a private-doc link: the public href, or "" to unlink it. None if href is not a private-doc link.
    A summary maps to its entry page when the entry is public; a guide to its guide page when listed;
    anything else on the private site (notes, KDD, other docs) is unlinked."""
    pub = re.match(r"^https://(?:www\.)?nowucca\.com/research/([a-z0-9-]+)/?$", href)
    if pub:  # a public entry page linked absolutely: keep it only if that entry is still public
        slugs = {e["slug"] for e in by_id.values()}
        return f"/research/{pub.group(1)}/" if pub.group(1) in slugs or pub.group(1) in ("guides", "map", "authors") else ""
    m = PRIVATE_URL.match(href)
    if not m or not (href.startswith("http") or href.startswith("/docs/")):
        return None
    slug = m.group(1).strip("/")
    s = SUMMARY.match(slug)
    if s:
        e = by_id.get(s.group(1).upper())
        return f"/research/{e['slug']}/" if e else ""
    g = GUIDE.match(slug)
    if g and g.group(1) in guide_slugs:
        return f"/research/guides/{g.group(1)}/"
    return ""


def public_img(src):
    """https://nowucca.com/research/img/x -> /research/img/x; None otherwise."""
    m = PUBLIC_IMG.match(src)
    return m.group(1) if m else None


def privacy_check(html, text, terms):
    """Private terms in the page text (case-insensitive, whole word) and private-site traces in its
    HTML: what must not reach a public page. Returns the offending strings."""
    bad = []
    if terms:
        rx = re.compile(r"\b(" + "|".join(map(re.escape, terms)) + r")\b", re.I)
        bad += sorted({m.group(0) for m in rx.finditer(text)})
    for trace in ("private.nowucca.com", 'src="media:', 'href="media:', "research/notes/"):
        if trace in html:
            bad.append(trace)
    return bad
