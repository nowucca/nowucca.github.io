# Site playbooks

Recipes per kind of host. Load only the section you need. Date each addition; delete a recipe
when the site changes rather than stacking workarounds.

## arXiv

1. Check `arxiv.org/abs/<id>` Submission history; write from the current version.
2. Read `arxiv.org/html/<id>` in a browser tab. Some versions have no HTML build.
3. Fallback: `ar5iv.labs.arxiv.org/html/<id>` (verbatim but may truncate or redirect back).
4. Fallback: the PDF through a fetch helper. Expect the first ~9 pages verbatim and a summary
   after: put the tables you need in the first third of your ask.
- In a busy hour arXiv rate-limits fetch helpers per target; a browser tab reads the same page
  without complaint.

## Code hosts

- READMEs and top-level files read from the raw-content host. Web-UI subdirectories are often
  refused to bots, so "the repo reproduces every number" is not checkable that way.
- Find a project's repo by repository search; organisation accounts are common.

## Vendor docs and blogs

- Many docs sites serve `.md` versions of pages; try that first.
- Chart numbers sometimes live only in `<img alt>` text: grep the page HTML for `alt=`.
- JavaScript-shell news sites: a web search for a headline phrase returns the article URL
  faster than browsing. Dated URL paths reveal re-shared old pieces.

## Paywalled and member-only posts

- The browser usually gets title, date, subtitle, captions and the preamble. Enough to know
  what is claimed and when; not enough for the argument. See the paywall rule in
  `shared/reading-rules.md`.
- Some authors publish the same material free as a video; check before giving up.
- Summaries of paywalled sources are commentary: paraphrase, short quotes only.

## Video captions

- Try the platform's caption track first. If the track URL returns an empty body, play the
  video muted at 2x and harvest the on-screen caption elements as they render.
- Captions mishear identifiers (a filename heard as something else). Check every identifier
  against documentation before using it.
- "Link in the comments" can be one hop further: a pinned comment pointing to another post.

## Short-form reels

- Look for an auto-generated caption file URL in the page data first.
- No captions: seek the video frame by frame, draw each frame to a fixed-size canvas, crop the
  caption band (its position varies per video), and read a grid of crops. Pause inside every
  seek and wait for the frame callback, or frames come from the wrong time.
- Owner name and publish time are usually in the page's embedded JSON.
- Private repos shown on screen cannot be checked: say "shown on screen, repo private".

## Gated pages and direct messages

- Email-gated lead magnets: ask the owner before submitting any form. Never fill hidden
  honeypot fields.
- Never sign in anywhere on the owner's behalf.
