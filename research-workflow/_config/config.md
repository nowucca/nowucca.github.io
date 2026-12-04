# Configuration

Every `{{PLACEHOLDER}}` used anywhere in this folder is defined here. Fill it once per install
(`setup/questionnaire.md` walks you through it). Secrets never go in this file: name where a
secret lives (a keychain entry, an environment variable), never its value.

## Identity

| Key | Value | Notes |
| --- | --- | --- |
| `OWNER_NAME` | | Who the desk works for; the only person who passes gates |
| `AUDIENCE` | staff-level software engineer | Who the summaries are written for |
| `TIMEZONE` | | All times shown to the owner use this zone; logs use UTC |

## Storage

| Key | Value | Notes |
| --- | --- | --- |
| `RESEARCH_DIR` | | Folder holding `INDEX.md`, seen logs, captures, `corrections.md`. Shared by every job |
| `ID_PREFIX` | R | Entry IDs are `R001`, `R002`… Export it for `tools/` scripts |
| `SUMMARY_STORE` | | Where summary documents live: a docs tool, a folder of `.md` files, a wiki. Each entry links one |
| `CAPTURE_DIR` | `{{RESEARCH_DIR}}/captures` | Verbatim copies of posts and newsletter blurbs. Private, never published |
| `IMAGE_DIR` | `{{RESEARCH_DIR}}/img` | Saved images from posts (see `stages/02_fetch/references/images.md`) |

## Intake

| Key | Value | Notes |
| --- | --- | --- |
| `FEED_SOURCE` | | e.g. a LinkedIn feed read in a signed-in browser. Blank disables the feed scan |
| `EMAIL_SOURCE` | | Mail account read **read-only**. Blank disables the newsletter scan |
| `NEWSLETTER_SENDERS` | see `../stages/01_intake/references/newsletter-scan.md` | Tier A and Tier B senders |
| `MAX_ITEMS_PER_RUN` | 5 feed, 6 email | Best first; the rest are logged as deferred |

## Schedules (in `TIMEZONE`)

| Key | Suggested | Job |
| --- | --- | --- |
| `FEED_SCHEDULE` | hourly at :15 | Feed scan |
| `EMAIL_SCHEDULE` | every 3 hours | Newsletter scan |
| `DESK_SCHEDULE` | hourly at :55 | Review desk |
| `PUBLISH_SCHEDULE` | hourly at :47 | Publish |
| `GUIDE_SCHEDULE` | twice weekly | Refresh field guides |

Stagger them so a publish follows a scan by about half an hour.

## Reaching sources

| Key | Value | Notes |
| --- | --- | --- |
| `BROWSER` | | A browser the agent can drive, signed in where the owner chose to sign in |
| `REMOTE_MACHINE` | | Optional: an always-on machine on a home network for hosts the cloud cannot reach |
| `REMOTE_WORKDIR` | | The folder on that machine the agent may use. Name it; never use a folder from another project |

## Publishing

| Key | Value | Notes |
| --- | --- | --- |
| `SITE_URL` | | e.g. `https://example.com/research/` |
| `SITE_REPO` | | Repo and branch the publisher pushes to |
| `REDACTIONS_FILE` | `{{RESEARCH_DIR}}/site/redactions.json` | Exact strings to strip at publish. Keep it OUT of the public repo |
| `PRIVATE_IDS` | | Entry IDs that never publish (see `privacy.md`) |

## Optional comparison stage

| Key | Value | Notes |
| --- | --- | --- |
| `COMPARE_FRAMEWORK` | | Name of your own method or product to compare each entry against. Blank skips stage 06 |
| `COMPARE_DOC` | | The ONE private document that holds every comparison section |
| `COMPARE_COMPONENTS` | | Optional list of component ids for tagging sections (see stage 06) |

## Model tiers

Use the cheapest model that does each step reliably. Escalate one tier when a step fails the
same check twice on an entry; drop back for the next one.

| Step | Tier | Why |
| --- | --- | --- |
| Feed triage, link unwrapping, fetch helpers | small/fast | High volume, mechanical |
| Lock, checks, publish build, ledgers | none (scripts) | Deterministic |
| Dedupe, routing, filing, fix-in-place, linking | mid | Needs index context, little judgment |
| Summary writing, reviewing, comparison | strong | Main quality lever; must catch subtle number errors |
| Dense papers, multi-entry synthesis | strongest | Reasoning across many sources at once |
