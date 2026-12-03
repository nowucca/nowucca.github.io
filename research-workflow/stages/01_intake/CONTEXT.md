# Stage 01: Intake

Find candidate sources and decide, cheaply, which are worth a full read.

## Inputs

- Layer 3: `references/triage-rules.md` (always), and `references/feed-scan.md` or
  `references/newsletter-scan.md` for the job you are on
- Layer 3: `../../_config/trusted-sources.md`
- Layer 4: `{{RESEARCH_DIR}}/feed-seen.txt` or `email-seen.txt` (already evaluated)
- Layer 4: `{{RESEARCH_DIR}}/INDEX.md`, Registry Source cells only (cheap duplicate check)

## Process

1. Collect items from the window (feed: last hour, trusted authors up to ~2 hours; email:
   last day; a pasted link skips this stage).
2. Drop anything already in the seen log, or whose canonical URL is already in the Registry.
3. Triage each item on its first ~300 characters and its link target, using
   `triage-rules.md`. Decide: keep, near miss (claim worth checking, nothing to check it
   against), or skip (with a reason).
4. Rank keeps best first and take at most `MAX_ITEMS_PER_RUN`; mark the rest `deferred` so the
   next run takes them first (while under ~7 days old).
5. For each keep: save the post or blurb verbatim to `{{CAPTURE_DIR}}/YYYY-MM-DD-author-topic.md`
   (private), with the originator's name and affiliation and every outbound link, unwrapped.
   Grab the post's image URL in the same pass (stage 02 saves it).
6. Write a queue item per keep from `../../templates/queue-item.json`, state `candidate`.
7. Log every evaluated item, including skips, in the seen log.

## Outputs

- `output/<YYYY-MM-DD>-<slug>.json` → stage 02 (one per keep)
- Captures in `{{CAPTURE_DIR}}` (private)
- Seen-log lines: `<UTC time> | <id or URL> | <author/newsletter> | <title> | <URL> | KEPT / DUP Rxxx / skip: why / near-miss: why / deferred`
- Feed runs: updated `{{RESEARCH_DIR}}/author-candidates.md` counts

## Checks

- No item without a seen-log line. No keep without a capture.
- Never type a password, file a number, or write `INDEX.md` in this stage.

## GATE

Adding a trusted author. Propose candidates in the daily report; only the owner adds them.
