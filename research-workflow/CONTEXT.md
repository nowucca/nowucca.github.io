# Routing: pick your job

Find the row that matches why you were started. Run its stages in order, loading each stage's
`CONTEXT.md` when you reach it. "Load" means read before starting; "Skip" means do not open,
even if it looks relevant.

| Job | Started by | Stages | Load first | Skip |
| --- | --- | --- | --- | --- |
| **File one link** the owner pasted | owner message | 02 → 03 → 04 → 05 → 06* → 07 | `_config/config.md`, `_config/privacy.md` | `01_intake`, `08_publish`, `09_synthesize` |
| **Feed scan** (social feed, e.g. LinkedIn) | schedule `{{FEED_SCHEDULE}}` | 01 → then per kept item 02 → 07 | `stages/01_intake/references/feed-scan.md`, `_config/trusted-sources.md` | `09_synthesize` |
| **Newsletter scan** (email) | schedule `{{EMAIL_SCHEDULE}}` | 01 → then per kept item 02 → 07 | `stages/01_intake/references/newsletter-scan.md` | `09_synthesize` |
| **Review desk** | schedule `{{DESK_SCHEDULE}}` | 07 only, over entries not yet reviewed | `stages/07_review/references/checklist.md` | `01`–`06` |
| **Publish** | schedule `{{PUBLISH_SCHEDULE}}` | 08 only | `_config/privacy.md`, `stages/08_publish/references/site-build.md` | `01`–`07` |
| **Refresh field guides** | schedule `{{GUIDE_SCHEDULE}}` | 09 (guides), then 08 for changed guides | `stages/09_synthesize/references/field-guides.md` | `01`–`06` |
| **Answer a question** from the corpus | owner message | 09 (ask) | `stages/09_synthesize/references/ask-the-corpus.md` | `01`–`08` |
| **Second source** (item already indexed) | any stage 03 finding | 03 → 05 (second-source path) | `shared/index-format.md` | `04`, `06` |

\* Stage 06 runs only when `COMPARE_FRAMEWORK` is set in `_config/config.md`.

## Hand-offs

Stages hand work to each other only through files: a queue item in
`stages/01_intake/output/<date>-<slug>.json` (shape: `templates/queue-item.json`) moves through
states and each stage writes its part of it. Nothing is passed in chat.

States: `candidate` → `fetched` → `planned` → `drafted` → `filed` → `approved` | `revise` |
`held` → `published`. Terminal: `skipped`, `duplicate` (with `duplicate_of`), `private` (filed,
never published), `blocked` (needs the owner).

## Gates (human decisions)

| Gate | Stage | Who decides |
| --- | --- | --- |
| Signing in anywhere, or typing a password | any | owner, always |
| Adding a name to the trusted-sources list | 01 | owner |
| A review would change an entry's headline claim or title | 07 | owner |
| Privacy hit on anything already public | 07, 08 | owner, reported at once |
| A third failed review round | 07 | owner |
| A new field guide (refreshes of approved ones do not need it) | 09 | owner |
| Publishing a new kind of content (profiles, private material) | 08 | owner |

## Concurrency

Several jobs can run at once against the same `{{RESEARCH_DIR}}`. Only the index write needs
the lock (`tools/rlock.py`, owner names: `feed-scan`, `email-scan`, `desk`, `adhoc`). If the
folder is on a network mount, re-read a shared file about ten seconds after writing it; last
write wins.
