# Stage 08: Publish

Put reviewed, public entries (and refreshed guides) on `{{SITE_URL}}`. Mostly scripts; the
model's job is to check the output before it ships. Skip this stage if there is no site.

## Inputs

- Layer 4: entries with a `pass` verdict for their current summary revision and `public: true`
- Layer 4: `{{RESEARCH_DIR}}/INDEX.md` (themes, subtopics, Cross-links)
- Layer 3: `../../_config/privacy.md`, `{{REDACTIONS_FILE}}` (outside the public repo)
- Layer 3: `references/site-build.md`

## Process

1. Update the site repo from its remote first; other runs push to it.
2. For each entry to publish: export its summary as HTML, save any diagrams and images, add
   its metadata to the site's entry list, import it through the redaction rules.
3. Sync edges: copy every Cross-links line whose two IDs are both public into the site's edge
   list (strength from `(weak)` / `(medium)` markers, strong by default), skipping ones already
   there and any whose why matches a private term.
4. Add any subtopic the index has and the site does not, or the build fails.
5. Build. Strip reading narration from the output (see `privacy.md`).
6. **Privacy grep** the built output for the owner's private terms and `PRIVATE_IDS`. Any hit
   blocks the push.
7. Check the index page, the map and one new entry page at desktop and phone width.
8. Commit and push. Mark the queue items `published`.

## Outputs

- Built pages in `{{SITE_REPO}}`; queue items `published`
- Report: only what went live, or why something was held

## Checks

- Publish only `pass` verdicts covering the exact revision being exported.
- The never-publish list is enforced by code (public flag + redactions + grep), not by this
  prompt.

## GATE

A new kind of content (a profile, anything previously private) needs the owner's say-so,
recorded in `privacy.md`.
