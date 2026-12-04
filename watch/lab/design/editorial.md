# DESIGN.md · Editorial

Rulebook for the Brainrot Antidote watch lists in the "Editorial" look. Hand this file to a coding agent and tell it to follow it when building or rebuilding a page under nowucca.com/watch/.

Preview: https://nowucca.com/watch/lab/editorial/

## Mood
Warm cream canvas with editorial serif headlines. Reads like a magazine feature. Closest to today's site, but with a table of contents, a standfirst and big italic numerals.

## Colour tokens
| Token | Value |
|---|---|
| paper | `#f5efe4` |
| card | `#fbf7ef` |
| ink | `#1d1915` |
| muted | `#6e6458` |
| rule | `#d9cfbe` |
| accent | `#9e2a1c` |
| dark paper | `#1a1714` |
| dark accent | `#e2836b` |

## Type
Fraunces 600 headlines (40–68px), Fraunces italic for standfirst and numerals; Newsreader 19/1.62 body; Inter 600 11px uppercase +0.16em for masthead, meta and kicker.

## Components
- Masthead: double rule top, thin rule bottom, three small-caps items.
- Byline row between hairlines with a text-style Share link.
- Contents box: numbered, dotted leaders, tabular runtimes.
- Article: floated italic numeral, H2, meta line, full-width thumbnail with square corners and a paper-coloured 'Watch here' tab.

## Shared rules for every look
- Page order: label, title, lede, Play all, Share, then the videos in reel order, then the source reel credit.
- Play all opens `youtube.com/watch_videos?video_ids=…` in a new tab.
- Thumbnails load the YouTube player only on tap (youtube-nocookie embed).
- Every video has an anchor `#vN`; opening that link scrolls to it and highlights it.
- Share button: Web Share API on phones, copy link on desktop.
- Open Graph and Twitter card tags with a 1200×630 image on every page.
- Layout works at 360px wide with a 16px gutter and no sideways scroll.

## Anti-patterns
- No rounded corners or pill buttons.
- No more than one accent colour.
- Never centre body text.
