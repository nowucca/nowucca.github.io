# Stage 03: Plan

Decide what the item is: new entry, second source, or skip; where it files; what it links to;
whether it may publish. The plan block is the only hand-off downstream.

## Inputs

- Layer 4: queue item (state `fetched`) and its bundle `../02_fetch/output/<slug>/`
- Layer 4: `{{RESEARCH_DIR}}/INDEX.md` (Registry, entry lines, Cross-links)
- Layer 3: `../../_config/taxonomy.md` (subtopics, tag vocabulary, routing log)
- Layer 3: `../../_config/privacy.md`
- Layer 3: `references/dedupe.md`

## Process

1. **Duplicate check by identity**, not topic: grep the index for the arXiv id, DOI, repo
   path, canonical URL, product name (`references/dedupe.md`). A hit makes this a second
   source on that entry: go to stage 05's second-source path.
2. **Route**: one primary subtopic, plus each secondary subtopic with a one-line why. Follow
   the routing log; add a row when you decide something new. A new subtopic is fine.
3. **Tags** from the vocabulary.
4. **Edges** (the Linker's job): 2–5 related entries, each with a why naming a concrete shared
   claim, mechanism, result or disagreement. No quota; a shared tag is not a reason. The source
   must never appear as its own related work.
5. **Public flag**: `false` for anything about the owner's own work or a private entry.
6. **Diagram**: does the source have structure worth one diagram? Name the components and
   steps the source itself names.
7. Write the `plan` block in the queue item; set state `planned`.

## Outputs

- Queue item `plan`: `{keep, reason, duplicate_of, primary, also:[{n,why}], tags, edges:[{to,why}], public, diagram}`
- New rows in the taxonomy routing log, if any

## Checks

- Do NOT assign the entry number here. Numbers are assigned under the lock in stage 05.
- No private IDs in edges that will publish.
