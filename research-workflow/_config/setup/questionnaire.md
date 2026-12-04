# Setup questionnaire

Run this once, with the owner, before the first job. Ask the questions in order, write each
answer into `../config.md`, and create the files listed at the end. Do not guess an answer:
a blank key disables the feature that needs it.

1. **Who is this for, and who reads the summaries?** → `OWNER_NAME`, `AUDIENCE`, `TIMEZONE`.
2. **Where should the index and its working files live?** A folder every job can reach; on a
   network mount is fine (the lock handles races). → `RESEARCH_DIR`.
3. **Where do summary documents go?** A docs tool with shareable links, or Markdown files in a
   folder. → `SUMMARY_STORE`.
4. **Which feeds should be scanned?** Which social feed, signed in how, and which authors get a
   lower bar? → `FEED_SOURCE`, `_config/trusted-sources.md`.
5. **Which newsletters?** Which mailbox (read-only), which senders are core (Tier A) and which
   only count with a clear technical angle (Tier B)? → `EMAIL_SOURCE`, the sender table.
6. **What is out of scope?** Default: anything that is not AI or software engineering practice.
7. **What must never be published?** Your own products, private projects, client work, verbatim
   posts. → `_config/privacy.md`, `PRIVATE_IDS`, `REDACTIONS_FILE`.
8. **Is there a public site?** URL, repo, how it is built. Blank means the index stays private
   and stage 08 is skipped. → `SITE_URL`, `SITE_REPO`.
9. **Do you have your own framework to compare against?** If yes, its name, one private doc for
   all comparison sections, and optionally its component list. → `COMPARE_*`.
10. **Which machines can the agent use for blocked sites?** A browser, an always-on machine,
    its working folder. → `BROWSER`, `REMOTE_MACHINE`, `REMOTE_WORKDIR`.
11. **How often should each job run, and when do you want to hear from it?** Default: only when
    something was filed, fixed or held. → schedules.

## Create on first run

- `{{RESEARCH_DIR}}/INDEX.md` from `templates/INDEX.template.md`, with the owner's first
  themes and tag vocabulary (start small: 3 themes, 2 subtopics each; new subtopics are cheap).
- Empty `{{RESEARCH_DIR}}/feed-seen.txt`, `email-seen.txt`, `corrections.md`.
- `{{REDACTIONS_FILE}}` as `{"remove": []}` if there is a site.
- Copy `tools/` somewhere the agent can run Python 3, and export `RESEARCH_DIR`.
- Run `python3 -I tools/rlock.py status` (expect `FREE`, `next=R1`) and
  `python3 -I tools/check_index.py` (expect all `ok`).
