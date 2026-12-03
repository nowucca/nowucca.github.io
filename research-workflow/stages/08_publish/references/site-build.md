# Site build notes

A shape that works for a static site (any generator):

| File | What |
| --- | --- |
| `_src/entries.json` | Themes and subtopics, entry metadata (only listed entries are public), edges with their why |
| `_src/entries/<slug>.html` | Entry bodies, cleaned by an import script |
| `_src/diagrams/` | Diagram source and rendered SVG |
| `_src/import_doc.py` | Export → clean HTML: drops the byline, rewrites links to unpublished entries, applies redaction rules |
| `_src/build.py` | Index page, map (graph of entries and edges), entry pages, author pages, guide pages |
| `img/` | Images saved from posts, referenced by entry pages |

## Failures that recur

- **New subtopic in the index, missing from `entries.json`**: build fails with "not filed
  under any subtopic". Append it, rebuild.
- **Edges fall behind the index** when the sync step is skipped: pages lose their Connections
  section silently. Sync on every publish.
- **A redaction rule matches 0 times** because it targets text the importer already removed
  (the byline) or rewrote (internal doc links). Target the remaining text instead.
- **A stale local clone**: fetch before reading or patching; several runs push.

## Optional views

- **Authors**: credit each entry to the people or organisations in its by-line; rank by a
  reputation score (e.g. 1 per public entry, +0.25 first-round review pass, -0.25 revise,
  +0.5 cited by a published guide, x1.25 for trusted sources). Public facts only; leave a
  specialty blank rather than guess. Do not credit paper author lists.
- **Found via**: the discovery channel (post, newsletter issue) from the Source cell.
- **Field guides**: see stage 09.

Run the build only when something is being published if it stamps a build time.
