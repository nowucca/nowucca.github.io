# Answering a question from the corpus

## Optional derived layer

Once the index passes a few hundred entries, build a derived corpus (rebuildable at any time
from the index and the public summaries; never edited by hand):

| Layer | What |
| --- | --- |
| Entry cards | One per public entry: title, dates, source kind, read depth, evidence grade, subtopics, concepts, one-liner, related |
| Concepts | A small controlled vocabulary; every index tag maps to one |
| Typed edges | Cross-links relabelled: contrasts, measures, applies, extends, same_idea, related |
| Claims | One line per claim: `entry|type|text|metric|value|conditions|concepts[|section]`, numbers checked against the body |
| Database | SQLite with full-text search over claims and bodies, public entries only |
| Debates | Standing questions with sides, each linking its claims |

Measure before trusting it: write 20–25 questions with gold entries and compare retrieval
against plain full-text search. In practice the fused retrieval beat full-text search only
modestly; full-text search over bodies is a strong baseline.

Private material lives in a separate `private/` area and is never loaded by public builds.

## Steps

1. Route the question: lookup, aggregate, contradiction, comparison, global, temporal, gap.
2. Check coverage. Fewer than ~5 entries on the concept means the answer says so.
3. Read the top entries and their claims; prefer claims with numbers and conditions.
4. Descend to the summary (and the source) for anything you will quote.
5. Write the answer citing claim ids.
6. Fresh-reader check.
7. File it in `output/questions/`. If it settles or moves a standing debate, update the debate.
8. If the reading shows an entry is wrong, fix the entry at the source.
