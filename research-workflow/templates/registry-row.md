# Registry row

Exactly nine cells. Build it from the header, not from a neighbouring row. No literal `|`
inside any cell (write " - ").

```
| ID | Date added | Title | Source | Published | Filed under | Tags | Summary | Related |
| R124 | 2026-01-15 | Title that states the finding | [Paper, arXiv 2601.01234v2 (12 Jan)](https://arxiv.org/abs/2601.01234); [repo](https://github.com/org/name); LinkedIn, A. Author (post URL not recovered) | 2026-01-10 | 6.2 (also 4.1) | agent-workflows, evals | [Doc](<summary link>) | R087, R101, R110 |
```

Insert two lines below the header line (`top = index of '| ID | Date added'; insert at top+2`).
