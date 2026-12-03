#!/usr/bin/env python3
"""Atomic entry-number allocation lock for the research INDEX.md.

Paths come from the environment: RESEARCH_DIR (folder holding INDEX.md,
default: current directory) and ID_PREFIX (default R). Several runs (feed scan,
newsletter scan, review desk, ad-hoc filings) file into one INDEX.md. Re-reading the top registry row just before
writing is not enough: two threads can read the same top row seconds apart and
both claim the same R number. This serialises the whole read-pick-write window.

The lock is a directory. mkdir is atomic on POSIX and on the project-files
network mount, so exactly one caller wins the race; no flock, no fcntl.

CLI
---
  python3 tools/rlock.py acquire --owner feed-scan
      Acquires, then prints the next free R number as a bare integer, e.g. 312.
      Exit 0 on success, 1 on timeout. Hold it for the whole filing script.

  python3 tools/rlock.py release --owner feed-scan
      Releases. Only the recorded owner may release (use --force to override).

  python3 tools/rlock.py status
      Prints holder, age and the next free number without taking the lock.

  python3 tools/rlock.py next
      Prints the next free R number without taking the lock (read-only peek;
      do NOT file on the strength of this).

Library
-------
  import sys; sys.path.insert(0, '<this tools folder>')
  from rlock import rlock, next_r
  with rlock('feed-scan') as n:      # n = next free R number
      ...                                      # read INDEX, write entry+row
                                               # released on exit, even on error

Rules
-----
* Acquire BEFORE reading INDEX.md to choose a number. A number read outside the
  lock is worthless.
* Hold it across the entry insert AND the registry row insert, then release.
  Do not hold it while writing summary docs, fetching sources or reading papers.
* A lock older than STALE_SECONDS (default 900) is treated as abandoned and
  broken, with the theft recorded in .rlock-log. Keep held time well under that.
* Still run the duplicate check after filing:
      grep -o '^| R[0-9]* ' INDEX.md | sort | uniq -d
  The lock prevents collisions between cooperating writers; it cannot stop a
  writer that does not use it.
"""

import argparse, errno, json, os, re, shutil, sys, time
from contextlib import contextmanager
from datetime import datetime, timezone

RESEARCH = os.environ.get('RESEARCH_DIR', os.getcwd())
PREFIX = os.environ.get('ID_PREFIX', 'R')
INDEX = os.path.join(RESEARCH, 'INDEX.md')
LOCK = os.path.join(RESEARCH, '.rlock')
HOLDER = os.path.join(LOCK, 'holder.json')
LOG = os.path.join(RESEARCH, '.rlock-log')

STALE_SECONDS = 900      # 15 min: longer than any honest filing script
SETTLE_SECONDS = 4       # let the network mount settle before reading INDEX
POLL_SECONDS = 3
DEFAULT_TIMEOUT = 300


def _now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def _log(line):
    try:
        with open(LOG, 'a') as fh:
            fh.write('%s %s\n' % (_now(), line))
    except OSError:
        pass


def _read_holder():
    try:
        with open(HOLDER) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def next_r(settle=False):
    """Highest R number in the registry, plus one.

    Scans registry rows (^| R<digits> |) across the WHOLE file, not just the
    top row, because rows have been inserted mid-file before.
    """
    if settle:
        time.sleep(SETTLE_SECONDS)
    with open(INDEX) as fh:
        text = fh.read()
    nums = [int(m) for m in re.findall(r'^\|\s*' + re.escape(PREFIX) + r'(\d+)\s*\|', text, re.M)]
    if not nums:
        if '| ID | Date added' in text:
            return 1            # empty registry: first entry
        raise RuntimeError('no registry table found in %s' % INDEX)
    return max(nums) + 1


def acquire(owner, timeout=DEFAULT_TIMEOUT, stale=STALE_SECONDS):
    """Block until the lock is held. Returns the next free R number."""
    deadline = time.time() + timeout
    while True:
        try:
            os.mkdir(LOCK)
        except OSError as exc:
            if exc.errno != errno.EEXIST:
                raise
            held = _read_holder()
            age = None
            if held:
                try:
                    t = datetime.fromisoformat(held['since'])
                    age = (datetime.now(timezone.utc) - t).total_seconds()
                except (KeyError, ValueError):
                    age = None
            if age is None:
                try:
                    age = time.time() - os.stat(LOCK).st_mtime
                except OSError:
                    age = 0
            if age > stale:
                who = (held or {}).get('owner', 'unknown')
                _log('STALE-BREAK by=%s victim=%s age=%ds' % (owner, who, int(age)))
                try:
                    shutil.rmtree(LOCK)
                except OSError:
                    pass
                continue
            if time.time() >= deadline:
                who = (held or {}).get('owner', 'unknown')
                raise TimeoutError(
                    'R-number lock held by %s for %ss; gave up after %ss'
                    % (who, int(age), timeout))
            time.sleep(POLL_SECONDS)
            continue
        # won the race
        try:
            with open(HOLDER, 'w') as fh:
                json.dump({'owner': owner, 'pid': os.getpid(),
                           'since': _now()}, fh)
        except OSError:
            pass
        n = next_r(settle=True)
        _log('ACQUIRE owner=%s next=%s%d' % (owner, PREFIX, n))
        return n


def release(owner, force=False):
    held = _read_holder()
    if held and not force and held.get('owner') != owner:
        raise RuntimeError('lock owned by %s, not %s (use --force)'
                           % (held.get('owner'), owner))
    try:
        shutil.rmtree(LOCK)
    except FileNotFoundError:
        _log('RELEASE-NOOP owner=%s (not held)' % owner)
        return False
    _log('RELEASE owner=%s' % owner)
    return True


@contextmanager
def rlock(owner, timeout=DEFAULT_TIMEOUT):
    n = acquire(owner, timeout=timeout)
    try:
        yield n
    finally:
        try:
            release(owner, force=True)
        except OSError:
            pass


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('action', choices=['acquire', 'release', 'status', 'next'])
    ap.add_argument('--owner', default=None,
                    help='thread name, e.g. feed-scan')
    ap.add_argument('--timeout', type=int, default=DEFAULT_TIMEOUT)
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()

    if a.action == 'next':
        print(next_r())
        return 0
    if a.action == 'status':
        held = _read_holder()
        if os.path.isdir(LOCK):
            age = '?'
            if held and 'since' in held:
                try:
                    t = datetime.fromisoformat(held['since'])
                    age = '%ds' % (datetime.now(timezone.utc) - t).total_seconds()
                except ValueError:
                    pass
            print('HELD by=%s since=%s age=%s'
                  % ((held or {}).get('owner', 'unknown'),
                     (held or {}).get('since', '?'), age))
        else:
            print('FREE')
        print('next=%s%d' % (PREFIX, next_r()))
        return 0

    if not a.owner:
        ap.error('--owner is required for %s' % a.action)
    if a.action == 'acquire':
        try:
            print(acquire(a.owner, timeout=a.timeout))
        except TimeoutError as exc:
            sys.stderr.write('%s\n' % exc)
            return 1
        return 0
    try:
        release(a.owner, force=a.force)
    except RuntimeError as exc:
        sys.stderr.write('%s\n' % exc)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
