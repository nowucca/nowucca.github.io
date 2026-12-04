# DESIGN.md · Retro Web

Rulebook for the Brainrot Antidote watch lists in the "Retro Web" look. Hand this file to a coding agent and tell it to follow it when building or rebuilding a page under nowucca.com/watch/.

Preview: https://nowucca.com/watch/lab/retro/

## Mood
Late-90s personal homepage. Pure fun, and on theme: an old-web page as the opposite of the algorithmic feed. A working webring links every list.

## Colour tokens
| Token | Value |
|---|---|
| starfield | `#000018` |
| window | `#c0c0c0` |
| title bar | `#000080 → #1084d0` |
| link | `#00ffff` |
| visited | `#ff00ff` |
| headline | `#ffff00` |

## Type
Times New Roman italic headline with stacked red and blue drop shadows; Verdana 14px body; Tahoma bold for buttons; Courier New for marquee and counters.

## Components
- Windows-98 style panes with title bars and bevelled buttons.
- Marquee banner (static when reduced motion is on).
- Video table with 120×90 thumbnails.
- Webring bar with real previous, next and random list links; 88×31 badges; an honest visit counter (your own visits, stored on your device).

## Shared rules for every look
- Page order: label, title, lede, Play all, Share, then the videos in reel order, then the source reel credit.
- Play all opens `youtube.com/watch_videos?video_ids=…` in a new tab.
- Thumbnails load the YouTube player only on tap (youtube-nocookie embed).
- Every video has an anchor `#vN`; opening that link scrolls to it and highlights it.
- Share button: Web Share API on phones, copy link on desktop.
- Open Graph and Twitter card tags with a 1200×630 image on every page.
- Layout works at 360px wide with a 16px gutter and no sideways scroll.

## Anti-patterns
- No fake numbers: the counter only counts the viewer's own visits.
- Blink and marquee must stop under prefers-reduced-motion.
- Keep contrast readable despite the starfield.
