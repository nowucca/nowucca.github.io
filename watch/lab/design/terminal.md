# DESIGN.md · Terminal

Rulebook for the Brainrot Antidote watch lists in the "Terminal" look. Hand this file to a coding agent and tell it to follow it when building or rebuilding a page under nowucca.com/watch/.

Preview: https://nowucca.com/watch/lab/terminal/

## Mood
Terminal-first monochrome. Keyboard-driven and playful: j/k to move, Enter to play, y to copy a video link. A good fit for the engineering side of nowucca.com.

## Colour tokens
| Token | Value |
|---|---|
| bg | `#0b0c0b` |
| fg | `#d6d8d4` |
| dim | `#6f736d` |
| accent (phosphor) | `#8ff0a4` |
| selection | `#1b241d` |

## Type
JetBrains Mono everywhere, 15/1.6; headings are the same size, bold, prefixed with #.

## Components
- Prompt lines (user:~/watch$) introduce each block.
- ls -l listing: index, length, channel slug, title; second line is an ASCII length bar plus the why as a comment.
- Selected row: accent left border and > cursor.
- Fixed key bar at the bottom doubles as touch buttons.

## Shared rules for every look
- Page order: label, title, lede, Play all, Share, then the videos in reel order, then the source reel credit.
- Play all opens `youtube.com/watch_videos?video_ids=…` in a new tab.
- Thumbnails load the YouTube player only on tap (youtube-nocookie embed).
- Every video has an anchor `#vN`; opening that link scrolls to it and highlights it.
- Share button: Web Share API on phones, copy link on desktop.
- Open Graph and Twitter card tags with a 1200×630 image on every page.
- Layout works at 360px wide with a 16px gutter and no sideways scroll.

## Anti-patterns
- One accent colour only.
- No images except inside an opened player.
- Every key command must also be a visible, tappable button.
