# Stage 04: Write

Write the public summary: what the source is, whether its claim holds, and what an engineer
should do with it.

## Inputs

- Layer 4: queue item (state `planned`), its bundle and `read.json`
- Layer 4: on a `revise` round, the review notes from `../07_review/output/<id>.json`
- Layer 3: `../../_config/voice.md`, `../../shared/reading-rules.md`
- Layer 3: `../../templates/summary.md`

## Process

1. Draft the summary in `{{SUMMARY_STORE}}` from `templates/summary.md`, verdict first.
2. Every number and every comparative word comes from the bundle. Use the source's own
   strength of wording. Note conditions and baselines beside each number.
3. Coverage: claim no more than `read.json` shows was read. Name unread or partial sections.
4. Diagram (the Illustrator's job), if the plan asks for one: only components, steps and numbers
   the source names. No invented boxes or loops. None is better than a decorative one.
5. Embed the post's image if one was saved, with credit.
6. Related section from the plan's edges. Sources section lists only what was read.
7. Record the summary link in the queue item; set state `drafted`.

## Outputs

- Summary document in `{{SUMMARY_STORE}}` → stages 05, 07, 08
- Queue item `summary` link, state `drafted`

## Checks

- Third-party only: nothing about the owner's own work, no private IDs, no fetch notes.
- Short quotes only (under ~15 words), attributed.
- The verdict does not repeat the post's framing uncritically.
