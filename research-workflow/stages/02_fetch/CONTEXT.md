# Stage 02: Fetch

Read the primary source, not just the post, and save what you read so later stages quote text,
not memory.

## Inputs

- Layer 4: the queue item in `../01_intake/output/` (state `candidate`), or a pasted link
  (create the queue item first from `../../templates/queue-item.json`)
- Layer 4: its capture in `{{CAPTURE_DIR}}`
- Layer 3: `../../shared/fetching.md`, `../../shared/reading-rules.md`
- Layer 3: `references/site-playbooks.md` (only the section for the host you are reading),
  `references/images.md`

## Process

1. Identify every primary source the item points at: paper (and its current version), repo,
   docs page, engineering post, dataset. Follow pointers one hop when the post's "source" is
   itself a summary.
2. Read each with the fetching ladder. Save the verbatim text to
   `output/<slug>/<n>-<host>.txt`. Long sources: read in slices and record which sections you
   covered.
3. For papers with code, read the README too. For vendor features, read the docs page as well
   as the announcement.
4. Save the post's image or GIF (see `references/images.md`). For a GIF, also save its last
   frame as a PNG to read the full diagram.
5. Write `output/<slug>/read.json`:
   `{"sources":[{"url":"…","version":"v3 (16 Nov)","how":"fetch|helper|browser|remote","sections_full":[],"sections_partial":[],"not_retrieved":[]}]}`
6. Set the queue item to `fetched` and point its `bundle` at `output/<slug>/`.

## Outputs

- `output/<slug>/` bundle (source text, images, `read.json`) → stages 03, 04, 07
- Queue item state `fetched`, or `blocked` with the reason

## Checks

- At least one primary source read beyond the post, or the item is `blocked` (or filed with
  an explicit "from secondary sources" caveat if the owner asked for it).
- Every number you will want later is in a saved file, not only in a helper's summary.
- How you fetched stays in `read.json` and the Notes line, never in public text.
