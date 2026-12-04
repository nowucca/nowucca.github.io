#!/usr/bin/env python3
"""Post-filing checks for the research INDEX.md. Run after every filing, before
you release the number lock if you can, and always before you report success.

  RESEARCH_DIR=<folder with INDEX.md> python3 -I check_index.py [--grandfather R0414,R0415]

Exit 0 when every check passes, 1 otherwise. Each check exists because its
failure once shipped silently (see shared/index-format.md):

  dup-ids        the same entry ID on two registry rows (number collision)
  one-header     exactly one '| ID | Date added' header (inserts once stranded
                 half the registry above a second, headerless table)
  descending     registry rows strictly descending by number
  nine-cells     every registry row has exactly 9 cells (a literal '|' in a
                 title, or a dropped column, breaks every downstream parser)
  source-url     the Source cell carries at least one http(s) link to a primary
                 source (the publisher renders 'Read the original' from it)
  arrow-glyph    Cross-links use the unicode arrow; '<->' lines parse to nothing
  entry-placed   every registry ID appears as an entry line in the semantic index
"""
import argparse, os, re, sys

PREFIX = os.environ.get('ID_PREFIX', 'R')
ROW = re.compile(r'^\|\s*' + re.escape(PREFIX) + r'(\d+)\s*\|')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--index', default=os.path.join(
        os.environ.get('RESEARCH_DIR', os.getcwd()), 'INDEX.md'))
    ap.add_argument('--grandfather', default='',
                    help='comma-separated IDs exempt from source-url')
    a = ap.parse_args()
    lines = open(a.index, encoding='utf-8').read().split('\n')
    grand = {g.strip() for g in a.grandfather.split(',') if g.strip()}
    fails = {}

    def fail(check, msg):
        fails.setdefault(check, []).append(msg)

    rows = [(i, l) for i, l in enumerate(lines) if ROW.match(l)]
    nums = [int(ROW.match(l).group(1)) for _, l in rows]

    seen = set()
    for n in nums:
        if n in seen:
            fail('dup-ids', '%s%d' % (PREFIX, n))
        seen.add(n)

    headers = [i + 1 for i, l in enumerate(lines) if l.startswith('| ID | Date added')]
    if len(headers) != 1:
        fail('one-header', 'found %d header lines at %s' % (len(headers), headers))

    for k in range(len(nums) - 1):
        if nums[k] <= nums[k + 1]:
            fail('descending', 'line %d: %s%d then %s%d'
                 % (rows[k + 1][0] + 1, PREFIX, nums[k], PREFIX, nums[k + 1]))

    for i, l in rows:
        cells = l.strip().strip('|').split('|')
        rid = cells[0].strip()
        if len(cells) != 9:
            fail('nine-cells', 'line %d %s has %d cells' % (i + 1, rid, len(cells)))
            continue
        if rid not in grand and not re.search(r'\]\(https?://', cells[3]):
            fail('source-url', '%s (line %d)' % (rid, i + 1))

    in_links = False
    for i, l in enumerate(lines):
        if l.startswith('## '):
            in_links = l.strip() == '## Cross-links'
        elif in_links and l.startswith('- **') and '<->' in l.split(':**')[0]:
            fail('arrow-glyph', 'line %d' % (i + 1))

    body = '\n'.join(lines[:rows[0][0]]) if rows else ''
    for n in nums:
        rid = '%s%03d' % (PREFIX, n)
        if not re.search(r'^\s*- \*\*' + rid + r'\*\*', body, re.M):
            fail('entry-placed', rid)

    print('rows %d, highest %s%d' % (len(nums), PREFIX, max(nums) if nums else 0))
    for check in ['dup-ids', 'one-header', 'descending', 'nine-cells',
                  'source-url', 'arrow-glyph', 'entry-placed']:
        got = fails.get(check, [])
        print('%-12s %s' % (check, 'ok' if not got else
                            'FAIL %d: %s' % (len(got), ', '.join(got[:8]) + (' ...' if len(got) > 8 else ''))))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
