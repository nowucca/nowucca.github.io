# Privacy: what never publishes

The public index is third-party commentary. Everything about the owner stays private. These
rules are enforced in code at publish time (stage 08) and checked again at review (stage 07);
this page says what the code enforces, so a human can audit it.

## Never publish

- **The owner's own work**: entries comparing a source to the owner's framework or product,
  and the whole comparison document (`COMPARE_DOC`). List those entry IDs in `PRIVATE_IDS`.
- **Private entry IDs anywhere in public text**, including "Related" lists and cross-links.
  Edges that touch a private entry stay in the index but are dropped from the site.
- **Verbatim captures** of posts and newsletters (`CAPTURE_DIR`). Short quotes (under ~15
  words, attributed) in a summary are fine.
- **Fetch notes**: machine names, browser names, "read signed in", local paths, which account
  was used. They belong in the index's Notes line, which is never published.
- **Reading narration** in published text: "read in full", "PDF not read", "not opened",
  "read signed in/out", "in the source read". Strip it at publish; keep it in the private
  summary. *Evidence caveats are different and stay*: "not verified", "self-reported", "only 10
  of 68 comments were visible".
- **Personal plans, contacts, calendars, credentials, mailbox links** (webmail view URLs,
  tracking or redirect links).

## Allowed when the owner has said so

Record each decision here with its date, so later runs do not re-ask.

| Decision | Date | Example |
| --- | --- | --- |
| Profiles of people and companies, public facts only, tagged `company-research` | | |
| Summaries of paywalled sources as commentary: paraphrase, short quotes only | | |
| A post's image shown inside its entry (saved locally, credited) | | |

## How it is enforced

1. Each queue item and each index entry carries `public: true|false`. Stage 03 sets it;
   anything about the owner's own work is `false`.
2. `REDACTIONS_FILE` (outside the public repo) lists exact strings to strip. A rule must never
   target text the importer already removes or rewrites (the byline, internal doc links), or
   it fails with "matched 0 times".
3. After every build, grep the public output for the owner's private terms (names of private
   products, machines, `PRIVATE_IDS`). Any hit blocks the push.
