# Field guides

A field guide answers one question a staff engineer would ask ("how should agent memory be
built?") from 15+ entries, citing claims. It is a synthesis, not a list: no paragraph per
entry.

## Refresh run (scheduled)

1. **Scan, no model.** Rebuild the corpus; list entries changed since each guide's
   `last_checked` (corrected entries, plus 5+ new public entries sharing one of its concepts).
   A guide with either is due.
2. **Refresh at most 4 due guides per run**, flagged ones first.
   - Read the guide. For each corrected entry, fix every sentence that relied on the old
     version. For new entries, add only those that change or sharpen a recommendation, number
     or trade-off.
   - Keep shape, title and voice. Third-party only.
   - Fresh-reader check on changed passages.
   - Update the guide in place; never fork a new document.
3. **Publish** changed guides through stage 08. Public guides carry no reading narration.
   Re-importing a whole guide can bring stripped notes back: splice only the changed passages
   into the published page and check the diff holds nothing else.
4. **Bookkeeping**: set each guide's cited entries and `last_checked`; clear a corrected
   entry's stale flag once every artifact built on it is re-checked.

## Proposing a new guide (at most 2 per run)

- Candidates: a concept with 15+ public entries carrying real claims, a question someone would
  actually ask, not a near-synonym of an existing guide. Broad bucket concepts rarely work;
  narrow to a question or skip.
- Write a short proposal only: the question, entry count, 4–6 planned sections with anchor
  entries, evidence base, overlap with existing guides. The full guide costs a full synthesis;
  write it after approval.
- Log every proposed, declined or skipped concept in `output/guide-proposals.md` so it is not
  offered twice.

**GATE**: never list a new guide on the site until the owner approves it.

## Report

Only when a guide changed or was proposed: each refreshed guide with one line on what changed,
each proposal with the question it answers.
