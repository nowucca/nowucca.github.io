# DESIGN.md · Ledger

Rulebook for the Brainrot Antidote watch lists in the "Ledger" look. Hand this file to a coding agent and tell it to follow it when building or rebuilding a page under nowucca.com/watch/.

Preview: https://nowucca.com/watch/lab/ledger/

## Mood
Stark black and white with tight, dense type. Fastest to scan. One screen shows the whole list as a table; thumbnails appear only when you play.

## Colour tokens
| Token | Value |
|---|---|
| bg | `#ffffff` |
| fg | `#000000` |
| muted | `#5c5c5c` |
| soft rule | `#e6e6e6` |
| highlight | `#fff200` |
| dark: invert bg/fg | `#000000` |

## Type
Inter 14/1.45 with tabular numbers; H1 700 24–32px -0.03em; labels 600 11px uppercase +0.06em.

## Components
- Header: title left, segmented action bar right (first segment inverted).
- Stats strip: four definition cells.
- Table: # · title + why + 2px length bar · channel · topic · time · ▶; row click opens an inline player row.
- Total row in the footer with a 2px rule.

## Shared rules for every look
- Page order: label, title, lede, Play all, Share, then the videos in reel order, then the source reel credit.
- Play all opens `youtube.com/watch_videos?video_ids=…` in a new tab.
- Thumbnails load the YouTube player only on tap (youtube-nocookie embed).
- Every video has an anchor `#vN`; opening that link scrolls to it and highlights it.
- Share button: Web Share API on phones, copy link on desktop.
- Open Graph and Twitter card tags with a 1200×630 image on every page.
- Layout works at 360px wide with a 16px gutter and no sideways scroll.

## Anti-patterns
- No colour except the yellow highlight.
- No radius, no shadows.
- No images until the user asks to play.
