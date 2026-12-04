# Stage 05: File

Give the item its number and write it into the index, under the lock, in seconds.

## Inputs

- Layer 4: queue item (state `drafted`), its plan and summary link
- Layer 4: `{{RESEARCH_DIR}}/INDEX.md`
- Layer 3: `../../shared/index-format.md`, `../../templates/entry-line.md`,
  `../../templates/registry-row.md`

## Process

1. Prepare everything first, outside the lock: entry line, Also lines, registry row, Related
   backlinks, 2–3 cross-links, Notes line. Use `NEW` as a placeholder ID.
2. Take the lock and get the number in one step, then read the index **inside** the lock:
   ```python
   import sys; sys.path.insert(0, '<path to tools>')
   from rlock import rlock
   with rlock('<owner>') as n:          # n = next free number
       L = open(INDEX).read().split('\n')
       # replace NEW with R%03d % n; insert entry, Also lines, registry row,
       # backlinks, cross-links, Notes line; assert the registry is still descending
       open(INDEX, 'w').write('\n'.join(L))
   ```
   From a shell: `N=$(python3 -I tools/rlock.py acquire --owner <owner>)`, then
   `python3 -I tools/rlock.py release --owner <owner>` in a trap so it always runs.
3. Run `tools/check_index.py`. Fix anything that is not `ok` before reporting.
4. Put the number into the summary's title or header and the queue item; set state `filed`.

## Second-source path

No lock needed unless you add a row. Add the new source to the Source cell, the entry line and
the summary's Sources; add a Notes line. If the new channel points at a primary source the
entry never read, read it and append "From the primary source" to the summary.

## Outputs

- `INDEX.md`: entry line, Also lines, registry row, Related both ways, cross-links, Notes line
- Queue item: `id`, state `filed`

## Checks

- Never reserve a number early; a number read outside the lock is worthless.
- Never hold the lock while fetching or writing documents. Stale locks break after 15 minutes.
- If a collision happens anyway: back up the index; the newer write renumbers; find your
  occurrences by your title, not the bare ID (the other entry's backlinks look identical).
