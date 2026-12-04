# Review checklist

| ID | Check | Fail when |
| --- | --- | --- |
| numbers | Every number in the summary appears in the bundle, or is a stated derivation | Any number not traceable |
| claim-strength | Comparative and superlative claims match the source's own strength | "beats", "matches", "first" where the source hedges, or its own table contradicts it |
| coverage | The summary claims no more than `read.json` shows was read | Describes unread or partial sections without saying so |
| version | The paper version read is the current one; live figures are labelled as snapshots with read time | Older version read silently; live numbers stated as fixed |
| self-cite | The source is not its own related work | Same identity in Related or edges |
| edges | Each edge's why names a concrete shared claim | Justified only by topic or tag |
| privacy | No owner's-own-work content, no private IDs in public text, no fetch notes, no long verbatim capture | Any hit, including strings in the redactions file |
| quotes | Quotes short and attributed | Long verbatim passages |
| verdict | Leads with a verdict and states caveats (vendor benchmark, self-reported, unreleased data) | Repeats the post's framing uncritically |
| index | `tools/check_index.py` passes; Source cell has a primary link | Any check fails |
| source-fix | (syntheses) every entry error the synthesis reports is fixed at the entry and logged | The synthesis names an error the entry still carries |
| compare | (if stage 06 is on) a comparison section exists and the Notes line links it | Missing. Logged only; never holds |

## Verdict

- Any fail in numbers, claim-strength, self-cite, source-fix: fix in place if the fix is
  exact; otherwise `revise`.
- privacy: `block` (and report at once if already public).
- edges, compare: log and fix when possible; never hold.
- A pass covers that summary revision only; any later edit needs a new review.

## Policy

1. **Fix in place.** Every fail comes with its exact correction: old text → new text, and
   where (summary, entry line, Also line, cross-link).
2. **Hold only for real problems**: privacy, or a headline claim the source does not support
   and that rewording cannot fix.
3. **Never drop.** Two rounds, then the owner.
4. **Always fix sources.** An error found anywhere later is written back to the entry and
   logged, so anything built on the entry can be re-checked.
