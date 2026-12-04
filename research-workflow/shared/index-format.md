# INDEX.md format

One file, `{{RESEARCH_DIR}}/INDEX.md`, is the source of truth. Everything else (site, corpus,
guides) is rebuilt from it. Its shape is load-bearing: parsers split it by line pattern, so a
small formatting slip drops data silently. Skeleton: `templates/INDEX.template.md`.

## Sections, in order

1. **Header**: one paragraph on the two-level scheme, then the tag vocabulary.
2. **`## Semantic index`**: themes (`### N. Title` + one-line description), subtopics
   (`- **N.M Title**`), and under each subtopic its `Also:` lines then its entries.
3. **`## Registry`**: one table, newest first.
4. **`## Cross-links`**: one bullet per pair, blank line between.
5. **`## Notes on entries`**: one private line per entry. Never published.

## What one filing writes (all seven, every time)

1. **Entry line** at the END of its subtopic block, just before the next subtopic line or theme
   header (skipping blank lines). For a theme's *last* subtopic, "before the next subtopic" is
   the next theme's first subtopic, which is wrong: anchor on the next `### ` header. Shape:
   `templates/entry-line.md`.
2. **`Also:` lines** under each secondary subtopic: `  - Also: R123 (why it matters here).`
3. **Registry row**, inserted two lines below the header line (`| ID | Date added`), never
   above the topmost row (which once stranded half the table above a second header). Exactly
   nine cells:
   `| ID | Date added | Title | Source | Published | Filed under | Tags | Summary | Related |`
   - A literal `|` inside any cell splits the row; a backslash does not escape it. Rewrite it
     as " - ".
   - Build every row from the header, never by copying a neighbour's row.
   - **Source** must hold at least one markdown http(s) link to the PRIMARY source; the site
     renders "Read the original" from it. Add the surfacing post after it, or "post URL not
     recovered" when a feed permalink cannot be recovered. Never invent a URL.
   - Filing two entries in one run: insert the older row first, or both inserts reverse.
4. **Related, both ways**: add the new ID to each related entry's registry Related cell and
   its entry line's `Related:` tail. Some older entries end in prose ("Also R151.") so a regex
   helper can miss them: read its counts.
5. **Cross-links**: 2–3 lines, `- **R124 ↔ R087:** the concrete shared claim, mechanism or
   disagreement.` Use the unicode arrow `↔`; lines with `<->` parse to nothing. Append just
   before `## Notes on entries`. Mark weak links `(weak)`. Never link private entries in text
   that publishes.
6. **Notes line** at end of file: how it was read and from where (private), the capture path,
   and, when stage 06 runs, one comparison sentence plus a link to that section.
7. **Comparison section** in `COMPARE_DOC` (stage 06), when configured.

## Second source instead of a new entry

When the item's primary source is already indexed (same arXiv id, DOI, repo, canonical URL):
add the new channel to the registry Source cell, the entry line and the summary's Sources;
for link digests that add nothing, add only the Source cell and a Notes line. If the new
channel points at a primary source the entry never read, read it and append a short "From the
primary source" section to the summary. No new number.

## Withdrawing a duplicate filed by mistake

Do not reuse the number. Replace its Notes line with one explaining the merge, move its
sources onto the surviving entry, and remove its registry row so no publish picks up the
orphaned summary.

## After every filing

```sh
RESEARCH_DIR={{RESEARCH_DIR}} python3 -I tools/check_index.py
```

Every line must say `ok`. If you added cross-links, also confirm your graph or site edge count
rose by the number you added.
