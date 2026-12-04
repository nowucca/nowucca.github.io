# Taxonomy: themes, subtopics, tags

The index has two levels: **themes** (`### 1. Agent architecture`) and numbered **subtopics**
(`1.1 Memory and context`). Each entry is filed once, under its primary subtopic; every other
subtopic it informs gets an `Also:` line pointing at it, with the reason.

## Starting set

Replace with your own. This is the shape that worked for an AI-engineering index of 500+
entries; it grew from three themes.

1. Agent architecture (memory and context, self-improvement, multi-agent coordination,
   context economics)
2. Infrastructure for agents at scale (serving, storage, session hosting, model releases,
   incidents)
3. AI-built software and its verification (formal methods, delivery workflows, test oracles,
   code review, security scanning)
4. Knowledge for agents (docs-as-code, retrieval, code knowledge graphs)
5. Harness tips (practical configuration)
6. Agent principles and patterns (framework-neutral concepts: building blocks, workflows over
   agents, evals, protocols, durable execution)
7. AI's effect on people (verification by humans, comprehension debt, work and skills)
8. AI education (curricula, learning paths, teaching materials and glossaries)

## Rules

- **New subtopics are cheap.** Add one when three entries would otherwise be forced into a bad
  fit. Record it in the routing log below, and tell the publisher (a site build fails on an
  entry filed under a subtopic it does not know).
- **Reuse the tag vocabulary** at the top of `INDEX.md`. Add a tag only when no existing one
  fits; the corpus maps every tag to a concept.
- **Framework-neutral concepts** go to principles; **practical configuration** goes to tips.
- **Curated lists** ("15 tools every engineer should know"): count the rows yourself and note
  the stale ones.
- **Several entries from one survey** may share one summary document with a section each.

## Routing log

Keep one line per decision that a later run might make differently, so routing stays
consistent. Split this into a separate file when it passes a screen.

| Topic | Goes to | Decided | Example entry |
| --- | --- | --- | --- |
| | | | |
