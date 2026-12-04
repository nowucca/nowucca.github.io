# Duplicate checks

Grep the index for the source's **identifier**, not its topic. A paper once got a second entry
because the index was grepped for its mechanism, while the first entry (filed from the lab's
blog weeks earlier) never used that word.

| Source kind | Grep for |
| --- | --- |
| Paper | arXiv id without version (`2611.09822`), DOI, exact title fragment |
| Repo | `owner/name`, and the project name alone |
| Product or release | product name, version string, docs URL path |
| Article | host + path, without query string |

Highest risk: a paper reaching you through an aggregator weeks after publication. Its original
announcement is almost certainly already filed.

Also check both seen logs for the same URL kept earlier.

## When it is a duplicate

It becomes a second (or third) source on the existing entry, not a new entry. See
`shared/index-format.md`, "Second source instead of a new entry".

## When two sources disagree

Work out which is later before treating either as wrong: a preprint's current version can be
newer than the coverage, or the vendor's blog newer than the preprint. File from the later one
and say which.
