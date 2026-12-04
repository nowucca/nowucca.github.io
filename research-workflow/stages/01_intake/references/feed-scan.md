# Feed scan (social feed)

Written against a LinkedIn feed read in a browser; the shape carries to any infinite-scroll
feed. Selectors change often: keep the current ones in a dated section at the bottom, and keep
superseded ones only long enough to recognise an old symptom.

## Each run

1. Open `{{FEED_SOURCE}}` in `{{BROWSER}}`. If it shows a sign-in page, stop and tell the
   owner once; never sign in yourself.
2. Switch the feed to **most recent** order. Some feeds ignore a plain click on the sort
   control and need the full pointer-event sequence (pointerdown, mousedown, pointerup,
   mouseup, click).
3. Scroll the feed's own scroll container (often `main`, not the window) and read posts in
   batches. **Read each card's outbound links in the same call that triages it**: virtualised
   feeds recycle DOM nodes, so a card is gone by the time you scroll back.
4. Count only organic posts toward coverage health (exclude ads and suggestions); record the
   count so a silent selector break shows up as a falling number.
5. Stop at the time window's edge. Reloading mid-run does not surface missed posts.

## Things that cannot be recovered

- **Post permalinks** are usually not in the feed DOM. Cite the primary source and write
  "post URL not recovered" rather than constructing one.
- **Short links** (`lnkd.in` and similar) often resolve only in a browser. Some redirect to a
  sign-up page when logged out; take the post id from the redirect and read it signed in.

## After an outage

The feed only reaches back so far. Catch up through the author activity pages of trusted
authors and a content search for the outage window, then resume the normal scan.

## Recall

Expect to miss posts: a once-an-hour scan saw about three quarters of what a denser sampler
saw. Dedupe keys must be stable (author + first words, not DOM ids) or recall numbers lie.
A weekly papers roundup from a trusted curator is a cheap recall check: count how many of its
items are already indexed.

## Current selectors

(Date each entry. Replace, don't accumulate.)
