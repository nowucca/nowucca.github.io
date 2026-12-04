# Stage 06: Compare against your own framework (optional)

Runs only when `COMPARE_FRAMEWORK` is set in `_config/config.md`. Turns each entry into private
lessons for the owner's own method or product. Never public; never gates publishing.

## Inputs

- Layer 4: the filed entry and its summary
- Layer 4: `{{COMPARE_DOC}}` (the ONE private document holding every comparison)
- Layer 3: `../../_config/config.md` (`COMPARE_FRAMEWORK`, `COMPARE_COMPONENTS`)
- Layer 3: a short description of the framework, kept in `references/framework.md`

## Process

1. Append one section to `COMPARE_DOC`, in entry-number order, using
   `../../templates/comparison-section.md`:
   - first line links the entry's summary;
   - optional `**Components:** <1-3 ids>` line naming which parts of the framework the
     lessons land on;
   - what the framework can borrow, what it can learn, where it does not apply, risks.
2. Add the entry to the document's list of covered entries.
3. In the index Notes line, add one comparison sentence and a link to the section.
4. Set `compare_section: true` on the queue item.

## Outputs

- A section in `COMPARE_DOC`; the Notes line updated

## Checks

- Never a separate document per entry. Never anything from this stage in the public summary.
- Entries that are themselves about the framework get no section.
- Write it as feedback to the framework's author: concrete, borrowable, honest about misfit.
