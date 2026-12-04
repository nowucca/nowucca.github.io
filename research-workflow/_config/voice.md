# Voice and shape of a summary

Audience: `{{AUDIENCE}}` (default: a staff-level software engineer who will act on it).

## Shape

1. **Title** that states the finding, not the topic. "Instruction files cost more and fix
   little" beats "A study of instruction files".
2. **By line**: who made the source, where, when; which version was read.
3. **Verdict first**: one paragraph saying what it is, whether the claim holds, and the
   biggest caveat (vendor benchmark, self-reported, unreleased data, one model family).
4. **Architecture / mechanism**: how it works, named components only.
5. **Evaluation**: the numbers, each with its conditions and baseline.
6. **Tradeoffs and failure modes**: where it breaks, what it costs.
7. **Review checklist**: 4–8 questions a reviewer would ask before adopting it.
8. **Related entries**: each with one line on the concrete shared claim.
9. **Sources**: only what was actually read.
10. One diagram when the source has structure worth drawing (stage 04).

## Rules

- Use the source's own strength of wording. Never upgrade "competitive with" to "beats".
- A number disagreeing with coverage is as likely to be a stale version as an error. Find
  which is later before "correcting" either.
- Quote the narrower like-for-like ratio over the headline one, and say why they differ.
- Label figures read from a live page or API as a snapshot with the read time.
- Hedges erode as a claim travels; record the original wording.
- Plain sentences. No marketing adjectives. Spell out a term on first use.
