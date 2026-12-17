# Research section sources

Builds https://nowucca.com/research/ from the AI research summaries. Jekyll skips
this `_src` folder, so only the generated pages are served.

| File | What it is |
| --- | --- |
| `entries.json` | Themes and subtopics, entry metadata, and cross-links (edges with the reason two entries connect) |
| `entries/<slug>.html` | Entry bodies, cleaned by `import_doc.py` |
| `diagrams/<node id>.jsx` | Diagram code exported from the summary doc |
| `diagrams/<node id>.svg` | Static SVG rendered by `render_diagrams.js` |
| `authors.py` | Credits each entry to its authors from the `by` line and scores reputation; `build.py` calls it |
| `authors.json` | Author display names, aliases, short public specialties, per-entry overrides and ignored names |
| `search.py` | Writes `research/search-index.json` for `/research/search/` and the box on `/research/`; `build.py` calls it, so every publish refreshes it |
| `quality.json` | Generated snapshot of Reviewer verdicts (public entries only) and trusted-author names; refreshed by `build.py` when /mnt/project-files/research is present |

## Adding or updating an entry

1. The source is the entry's private doc, `research/summaries/rxxx-<slug>` in the
   private repo `nowucca/docs` (private.nowucca.com/docs; the slug is the entry's `doc`
   field in `entries.json`). Clone that repo and pass it as `--docs` (or set
   `DOCS_CHECKOUT`), then name the source `docs:research/summaries/rxxx-<slug>`.
   Its links to other private docs are mapped by `privdocs.py`: a summary to its entry
   page (or unlinked when not public), a guide to its guide page, anything else unlinked;
   `https://nowucca.com/research/img/<file>` images are served from `research/img/`.
   Field guides work the same way (`import_guide.py docs:research/guides/<slug> <slug>`).
   Before 2026-12-17 the source was the entry's Markdown summary, `research/summaries/Rxxx-<slug>.md`
   in the project files (every summary since 2026-12-17; the older Claude Docs were
   converted to these files). Images in it are `![alt](/research/img/<file>)`:
   copy each file from the staging folder (`research/site/img/`) into
   `research/img/` after looking at it, or `import_doc.py` drops the image with a
   warning. Diagrams are `<figure data-embed="node/<id>">` and render from
   `diagrams/<id>.svg`; a new one needs `diagrams/<id>.jsx`. Rendering Markdown
   needs `pip install markdown-it-py`.
   An entry that still has only a Claude Doc works the old way: export the doc's
   tab as HTML (Claude Docs `export`, format `html`) and import that instead.
2. Add the entry to `entries.json`: metadata in `entries`, its id under a
   subtopic's `primary` (and `also`, with the reason), and its cross-links in
   `edges`. Only entries listed here are public.
3. `python3 import_doc.py <summary.md> <id>`. The summary is the public half
   of the entry: private material (how a source was read, fetch details,
   private paths) lives in a parallel file, `research/notes/Rxxx-<slug>.md`,
   that is never imported. If the summary still carries such a note, move it
   to the notes file rather than writing a redaction rule. `--rules
   <redactions.json>` (kept outside this repo) is only for Claude Docs exports.
   Read the result before publishing: it is public.
4. `node render_diagrams.js` (needs the TypeScript compiler: `npm i -g typescript`).
5. `python3 build.py`, then check `/research/`, `/research/map/` and the entry
   page with `python3 -m http.server` from the repo root, at desktop and phone width.

## Authors (/research/authors/)

`build.py` builds an Authors page ranked by reputation and a page per author,
and adds an Authors line to each entry page. Credits are parsed from each
entry's `by` line (see the docstring in `authors.py`). The build prints the
entries it could not credit; paper author lists ("Zhang, Gao et al.") are left
uncredited on purpose. When a new poster or organization shows up, it is
credited automatically; add it to `authors.json` `people` only to give it a
specialty, merge aliases, or fix a wrong parse (`overrides`, `ignore`).
Specialties must be public facts; leave them blank rather than guess.

Reputation is the sum of entry quality over an author's public entries
(1 per entry, +0.25 for a first-round Reviewer pass, -0.25 if the Reviewer
asked for a revision, +0.5 if a published field guide cites it), times 1.25
for authors on the trusted-author list. Weights live in `authors.py` `QUALITY`.
Only guides listed in `guides.json` (approved) count, so private guides never
show up as tags.

## Found via (discovery channels)

Entry pages show a "Found via" line: the LinkedIn posts and newsletter issues (TLDR AI, TLDR Dev, The Download, Substack newsletters) that pointed to the source. `via.py` reads them from the Registry "Sources" column of the research INDEX.md when the project folder is mounted and snapshots them into `via.json`; builds elsewhere use the snapshot. The original article is never repeated there, and claude.ai, Google redirect and file links are dropped. Nothing to add per entry: list the channel in the INDEX Sources cell (e.g. `[TLDR Dev 2026-11-24](https://tldr.tech/dev/2026-11-24)`) and rebuild.

## Search (/research/search/)

`build.py` calls `search.py`, which writes `research/search-index.json`: one record per
entry, field guide and author, with each page body split into sections at its `<h2>`s.
It reads only what the built pages show (entries.json metadata without the `artifact`
link, the cleaned entry bodies, the approved guides in `guides.json`, the credited
authors), so it is exactly as public as the site. Commit it with the rest of the build
output. `research/search.js` loads it on first use and ranks results in the browser;
each result links to the matching section with a `#:~:text=` fragment that highlights
the words.
