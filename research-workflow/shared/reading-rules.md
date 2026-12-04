# Reading rules: how deep, and what to distrust

Each rule here cost a wrong entry once. Stages 02, 04 and 07 load this file.

## Depth

- **Paper with public code = half-read until you read the README.** It states operating
  conditions the evaluation omits (unrestricted network, sandbox disabled, public rubrics
  reachable). Repo health (last commit vs stars) is itself a finding.
- **For vendor behaviour, read the docs page; the vendor blog is history.** Docs and blog can
  disagree, and one docs table can contradict itself: quote the number, not the reassurance.
- **When a lab publishes a short page and a long write-up, read both and quote the longer.**
  Short pages round up ("just over 2,000" vs "about 2,400").
- **Check that the part you want to cite is the part you can read.** If the evidence sits in
  the instalment that will not load, file it as unreachable.
- **Units drift at the source too** ("percentage points" in a caption, "%" in the body).
- **Paywalled preamble names no mechanism?** Treat the title as the research question. If it
  asks about documented behaviour, the vendor's docs are the entry and the post is only the
  surfacing source. If it asks about an experiment, log a near miss and move on.
- **Scope every "not documented" to the pages actually read**, and list the unread ones.

## Versions and dates

- **Check the arXiv version** (Submission history) and write from the current one; put the
  version and date in the Source cell.
- **Work out which source is LATER** before reconciling a paper with a blog. Either can be
  stale; file from the later one and say which.
- **Check a linked article's date** before using its numbers. A recirculated old piece can
  still be worth an entry when re-checking it today is the finding.

## How a surfacing post distorts a true-looking claim

1. **Misread its own source**: the author's own paper, with the governing condition omitted.
2. **Repeated the marketing**: headline kept, caveats page dropped.
3. **Described the literature, named a product**: right mechanism, wrong system.
4. **Reassigned the speaker**: every fact accurate, attributed to the wrong party. Check who is
   claimed to be speaking.
5. **Conflated real numbers**: look for the per-item table behind any corpus headline.
6. **Right measure, wrong comparison structure**.
7. **Organisation misreads its own article**: the social copy and the engineers differ.

## Claims that look like evidence and are not

- **"#1" badges** are images. Read the leaderboard: the margin may be 0.1 points on a borrowed
  model.
- **"Final specification"** describes a process, not working implementations. Check what the
  interop tests run against, and whether a later revision exists.
- **Committee neutrality**: check who wrote the standard before repeating a neutrality claim.
- **A pointer can be accurate and still be worth following**; accuracy of a post and value of
  its pointer are different questions.
