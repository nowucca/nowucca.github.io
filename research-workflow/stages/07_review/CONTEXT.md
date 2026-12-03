# Stage 07: Review (the desk)

The hard gate between filing and publishing: a pass/fail checklist, not a score. Small errors
are fixed in place; only real problems are held for the owner. Nothing is dropped.

## Inputs

- Layer 4: entries filed but not yet reviewed (queue items in state `filed`, or index entries
  with no review file), oldest first, up to 4 per run
- Layer 4: the summary (the exact revision), the bundle and `read.json`, the index lines
- Layer 3: `references/checklist.md`, `../../shared/reading-rules.md`,
  `../../_config/privacy.md`, `{{REDACTIONS_FILE}}`

## Process

1. Re-read the primary source where you can (not the post). Score every checklist row
   pass / fail / n/a, one line of note per fail.
2. **Fix in place** every small fail: numbers, dates, quotes, attributions, links, read-depth
   wording, private IDs in Related lists, version notes. Apply the fix to BOTH the summary and
   the index (taking the lock only around the index write) and log one row per fix in
   `{{RESEARCH_DIR}}/corrections.md`: `date | id | where | old → new | evidence`.
3. **Hold** (verdict `revise`, change proposed, not applied) anything that changes the
   entry's headline: its title, its lead claim, or the registry summary's first sentence.
4. **Block** a privacy hit. If the entry is already public, tell the owner at once.
5. Write `output/<id>.json`:
   `{"id","doc_rev","round","verdict":"pass|revise|block","checks":{},"fixes":[],"notes":[],"at"}`.
6. At most 2 revise rounds; a third failure goes to the owner. A soft hold (not privacy)
   publishes without the disputed sentence after 24 hours unless the owner objects.

## Outputs

- `output/<id>.json` verdicts → stage 08 publishes only `pass` for the exact revision reviewed
- Fixes in the summary and index; rows in `corrections.md`
- A short daily report, only if something was fixed or held

## GATE

Headline changes, privacy hits on public entries, third failed round.
