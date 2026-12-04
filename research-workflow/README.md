# Research workflow: a folder an agent can run

A research desk packaged as plain Markdown files and two small scripts. Point any agent that
can read and write files at this folder (Claude Code, Codex, Cursor, a plain API loop) and it
can scan feeds and newsletters, file sources into a numbered and cross-linked index, check
its own work, publish a public site and keep field guides current.

It was extracted from a working system that filed 500+ entries in its first month, with a
review desk, a public site and a dozen field guides. Everything specific to that install
(names, machines, paths, accounts, schedules, private documents) has been replaced with
`{{PLACEHOLDERS}}` defined in `_config/config.md`.

## Shape

The layout follows Jake Van Clief's Interpretable Context Methodology (ICM): the folder is the
program, the model is the runner, and context is loaded in layers so each step sees only what
it needs.

```
research-workflow/
├── CLAUDE.md              Layer 0: identity and rules for every job (AGENTS.md points here)
├── CONTEXT.md             Layer 1: routing table, job → stages, what to load and skip; gates
├── _config/               Layer 3: config (placeholders), privacy, voice, taxonomy, trusted sources
│   └── setup/questionnaire.md   first-run interview that fills the config
├── shared/                Layer 3: index format, fetching ladder, reading rules
├── stages/
│   ├── 01_intake/         feed and newsletter scans, triage
│   ├── 02_fetch/          read the primary source; save text, images, read.json
│   ├── 03_plan/           dedupe by identity, route, tag, link, public flag
│   ├── 04_write/          the summary: verdict first, every number traceable
│   ├── 05_file/           number lock, index write, post-filing checks
│   ├── 06_compare/        OPTIONAL: lessons for your own framework, private
│   ├── 07_review/         checklist gate; fix in place, hold only real problems
│   ├── 08_publish/        build the public site; privacy enforced in code
│   └── 09_synthesize/     answer questions; refresh field guides
│       each stage: CONTEXT.md (Layer 2 contract), references/ (Layer 3), output/ (Layer 4)
├── templates/             queue item, entry line, registry row, summary, comparison, INDEX skeleton
└── tools/
    ├── rlock.py           atomic entry-number lock for concurrent runs
    └── check_index.py     post-filing checks; every line must say ok
```

Every stage contract has the same four parts: **Inputs** (which files, by layer), **Process**,
**Outputs** (which file the next stage reads), and **Checks**, plus a **GATE** where a human
decides. Stages hand off only through files; nothing is passed in chat.

## Adopting it

1. Copy the folder. Open it in your agent and say "run setup". The agent reads
   `_config/setup/questionnaire.md`, asks you eleven questions and fills `_config/config.md`.
2. Start with the **File one link** job: paste a link, watch stages 02–07 run, read the entry.
3. Add schedules for the scans, the review desk and publishing once single filings look right.
4. Turn on stage 06 only if you have your own framework to learn for.

Requires Python 3 for `tools/`. Everything else is prose.

## What was learned the hard way

Most rules here carry a one-line reason because each cost a wrong entry or a silent failure:
two runs claiming the same number seconds apart (hence the lock), a registry split in two by
inserts anchored on the wrong line, a literal `|` in a title breaking every parser downstream,
cross-links written with `<->` that produced no edges, a paper filed twice because the index
was searched by topic instead of arXiv id, a "correction" made from a stale preprint version,
and trusted authors whose posts misdescribed what they pointed at. `tools/check_index.py`
catches the mechanical ones; the rest live in `shared/reading-rules.md` and the stage
`references/`.

## Where this departs from plain ICM

- **Concurrency.** ICM assumes one runner. Here several scheduled jobs share one index, so the
  index write is serialised by a lock and checked by a script.
- **A review gate that fixes instead of blocking.** Human review at every stage boundary does
  not scale to hourly scans; the desk fixes small errors in place and holds only headline
  changes and privacy hits for the owner.
- **Verify sections.** The ICM paper lists a per-stage Verify section as future work; each
  contract here has a Checks section, and the mechanical checks are scripts.

## Credits

Folder conventions: J. Van Clief and D. McDermott, "Interpretable Context Methodology: Folder
Structure as Agent Architecture", arXiv:2603.16021 (v2, March 2026). The role split in stages
03–07 borrows from PaperOrchestra's (Song et al., Google Cloud AI Research, arXiv:2604.05018) division of a writing pipeline into planning, literature,
plotting, writing and refinement agents, with a pass/fail checklist in place of an LLM score.
