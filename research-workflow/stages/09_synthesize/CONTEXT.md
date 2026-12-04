# Stage 09: Synthesize

Turn many entries into something a reader can act on: answers to questions, and field guides
that stay current as entries are corrected. Derived from the index; never writes back to it
except through the corrections path.

## Inputs

- Layer 4: `{{RESEARCH_DIR}}/INDEX.md`, the public summaries, `corrections.md`
- Layer 4: `{{RESEARCH_DIR}}/corpus/` (cards, claims, edges, database), if built
- Layer 3: `references/ask-the-corpus.md` (answering a question) or
  `references/field-guides.md` (guides)

## Process

Follow the reference for your job. Common to both:

1. Prefer claims read from the full source over claims from summaries. If a claim you need
   exists only in a summary, re-read the source for it.
2. Cite claim ids or entry ids for every statement.
3. Fresh-reader check: a separate strong-model pass confirms every cited claim says what the
   synthesis says it does. Fix what it rejects.
4. **When a full read shows an entry is wrong, fix the entry first** (summary + index line,
   log in `corrections.md`), then finish the synthesis. A synthesis that names an error the
   entry still carries fails review.

## Outputs

- Answers in `output/questions/`; guides in `{{SUMMARY_STORE}}` and, once approved, on the site
- Corrections logged; anything built on a corrected entry marked stale for re-check

## GATE

A new field guide is a proposal until the owner approves it. Refreshing an approved guide is
not gated.
