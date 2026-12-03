# Newsletter scan (email)

## Senders

| Sender | Tier | Split rule |
| --- | --- | --- |
| (e.g. a daily AI link digest) | A | one item per headline with its footnote link; drop sponsor items |
| (e.g. an essay newsletter) | A | the post itself is the item; canonical URL is its "view on the web" link |
| (general tech newsletter) | B | only items with a clear AI or engineering angle |

## Each run

1. **Read-only.** Never reply, label, archive, mark read, unsubscribe or click any
   manage/unsubscribe link.
2. Search the last day for all Tier A and B senders in one query (after an outage, the last
   three days). Drop messages whose id is already in `email-seen.txt`. Take deferred items
   first.
3. Split each newsletter into items (table above). Drop sponsor, referral, advertise, jobs and
   community links.
4. **Unwrap every link** (see `shared/fetching.md`). Click-trackers: ask a fetch helper for the
   redirect target *without following it* (it returns the Location header); fallback, open it
   in the browser and read the final location. Use the newsletter's public web archive URL as
   its source, never the mail web-version link.
5. A blurb is never the source: triage on the linked article (`triage-rules.md`). Cap 6 keeps.
6. Captures: `{{CAPTURE_DIR}}/YYYY-MM-DD-<newsletter>-<topic>.md`, blurb verbatim.
7. Registry Source cell for a keep: `[<Newsletter> <YYYY-MM-DD>](<public archive URL>); [<primary source>](<unwrapped URL>)`.
8. Log each item, then `<message id> | DONE` once every item in it is decided.
