# DESIGN.md · Cinema

Rulebook for the Brainrot Antidote watch lists in the "Cinema" look. Hand this file to a coding agent and tell it to follow it when building or rebuilding a page under nowucca.com/watch/.

Preview: https://nowucca.com/watch/lab/cinema/

## Mood
Dark cinematic interface with waveform accents. Feels like a streaming app. Big thumbnails sell each video; runtime shown as a colour waveform you can tap.

## Colour tokens
| Token | Value |
|---|---|
| bg | `#08080b` |
| surface | `#121218` |
| fg | `#f4f1ea` |
| muted | `#9b97a3` |
| line | `#272630` |
| amber (primary) | `#ffa53d` |
| cyan | `#69e3f5` |
| violet | `#b18cff` |
| rose | `#ff6f91` |
| lime | `#b6f36a` |

## Type
Inter Tight 800 for display (clamp 38–76px, -0.035em), 700 for H2 (24–34px); JetBrains Mono 500 12px uppercase +0.12em for labels; body 16/1.55.

## Components
- Hero: blurred first thumbnail behind a gradient to bg; title, lede, pill buttons (primary amber, secondary glass).
- Waveform strip: one segment per video, flex-grow = seconds, bars seeded from the video id; tap jumps to #vN.
- Item: 16:9 thumbnail (radius 14, deep shadow) beside number 01/05 in the video's accent colour, title, channel · time, mini waveform, why, links.
- Each video owns one accent colour, used for number, waveform and play hover.

## Shared rules for every look
- Page order: label, title, lede, Play all, Share, then the videos in reel order, then the source reel credit.
- Play all opens `youtube.com/watch_videos?video_ids=…` in a new tab.
- Thumbnails load the YouTube player only on tap (youtube-nocookie embed).
- Every video has an anchor `#vN`; opening that link scrolls to it and highlights it.
- Share button: Web Share API on phones, copy link on desktop.
- Open Graph and Twitter card tags with a 1200×630 image on every page.
- Layout works at 360px wide with a 16px gutter and no sideways scroll.

## Anti-patterns
- No light mode: the look is dark by design.
- No more than five accent colours on a page; reuse in order.
- Don't put text over thumbnails except the play disc.
