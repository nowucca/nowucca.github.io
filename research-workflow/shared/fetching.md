# Fetching ladder

How to read a source the cloud cannot reach. Try each rung in order; record which one worked
in the queue item's `read.json`, and in the private Notes line, never in public text.

1. **Plain fetch from where the agent runs** (curl, a web-fetch tool). Cheapest. Many hosts
   work; some egress proxies block specific domains.
2. **A web-fetch helper agent** on a small model. It reaches some hosts curl cannot. But its
   *summary* of a page is not evidence: summaries have merged two figures from one page. Ask
   for verbatim text, re-fetch from the cut-off offset, and write only from what came back.
3. **A browser the agent drives** (`{{BROWSER}}`), signed in where the owner chose. Reads
   JavaScript-rendered pages, social posts and sites that refuse bots. Never type a password;
   if signed out, ask the owner and stop.
4. **The always-on machine** (`{{REMOTE_MACHINE}}`, folder `{{REMOTE_WORKDIR}}` only), for
   hosts that block cloud networks. It may be asleep; it usually picks up within minutes of
   waking.
5. **Secondary sources**, and say so in the entry.

## Rules on every rung

- **Read the primary source, not the post.** A post, newsletter or roundup only points.
- **"Not retrieved" is a verdict.** When a page's own table of contents shows a section exists
  but you could not read it, write "not retrieved", not "not supported".
- **Check the source's status banner** before repeating its number: studies get withdrawn or
  marked historical.
- **Browser tools truncate.** Some return about 1,000 characters per call however much you ask
  for. Stash page text in a variable, read it in slices, count your coverage. Strip URLs from
  script output if the tool filters query strings.
- **Unwrap every link** before storing it: drop `utm_*`, `ref`, `mc_*`, `_hs*` parameters;
  resolve click-trackers and URL shorteners to their target; never store a webmail or redirect
  URL.
- **Never guess a slug or repo URL** from an author's name or title. Find it from the site's
  index page or a repository search.
- **Repositories:** the raw-content host often serves a README when the web UI refuses bots.
  Read the README even when you have the paper: it states operating conditions the paper
  omits.

Per-site recipes (arXiv, video captions, social reels, paywalls, gated pages):
`stages/02_fetch/references/site-playbooks.md`.
