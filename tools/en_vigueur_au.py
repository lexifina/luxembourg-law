"""Prints an act, or one article of it, as it stood on a given day, from this repository's history.

    python tools/en_vigueur_au.py 2021-06-01 constitution art_32     # Art. 32 of the Constitution on 1 June 2021
    python tools/en_vigueur_au.py 1950-01-01 constitution            # the whole Constitution on 1 January 1950
    python tools/en_vigueur_au.py 2021-03-01 covid art_3bis          # the Covid-19 law

The act can be named by its folder (constitution/1868/10/17/n1, loi/2020/07/17/a624), by a folder above it that holds
only that act ("loi"), or by "constitution" / "covid".
Every commit carries the day its text applies from in its "In-force:" trailer. Commits before 1970 are dated
1970-01-01 because git cannot store older dates, so the day is read from the trailer, never from the commit date.
Correction commits are read as tools/on.py reads them (tools/corrections_reader.py): one that names the days it
corrects (Corrects: <path> <from>..<to>) changes the files it names on those days only, and Lexifina's Redates: lines
date the commits they name.
"""
import datetime as dt
import subprocess
import sys

import corrections_reader as cr

ALIASES = {'constitution': 'constitution/1868/10/17/n1', 'covid': 'loi/2020/07/17/a624', 'loi-covid-19': 'loi/2020/07/17/a624'}


def git(*args: str, cwd=None) -> str:
    return subprocess.run(['git', *args], capture_output=True, text=True, encoding='utf-8', check=True, cwd=cwd).stdout


def commit_on(day: str, path: str, cwd=None, branch: str = 'main') -> str | None:
    """The last commit touching `path` whose In-force day is on or before `day` (history is linear and in order)."""
    out = git('log', '--format=%H%x00%(trailers:key=In-force,valueonly,separator=)%x01', branch, '--', path, cwd=cwd)
    cr.REF = branch
    skip = cr.skip()
    for rec in out.split('\x01'):
        rec = rec.strip()
        if not rec:
            continue
        h, d = rec.split('\x00')
        d = cr.day_of(h, d.strip())
        if h not in skip and d and d <= day:
            return h
    return None


def files_on(day: str, act: str, commit: str | None) -> dict[str, str]:
    """{path: blob id} of the act's own files on the day: the commit's, with the corrections holding the day applied."""
    files = {}
    if commit:
        for entry in git('-c', 'core.quotePath=false', 'ls-tree', commit, f'{act}/').splitlines():
            meta, _, path = entry.partition('\t')
            if meta.split()[1] == 'blob':
                files[path] = meta.split()[2]
    return {p: b for p, b in cr.corrected(day, act, files).items() if '/' not in p[len(act) + 1:]}


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    day, act = sys.argv[1], ALIASES.get(sys.argv[2], sys.argv[2]).strip('/')
    dt.date.fromisoformat(day)
    branch = 'futur' if day > dt.date.today().isoformat() and git('branch', '--list', 'futur').strip() else 'main'
    commit = commit_on(day, act, branch=branch)
    if not commit:
        sys.exit(f'{act} is not in the record on {day}.')
    # A folder above one act ("loi") names that act.
    acts = [f[:-len('/README.md')] for f in git('ls-tree', '-r', '--name-only', branch, f'{act}/').split()
            if f.endswith('/README.md')]
    if act not in acts and len(acts) == 1:
        act = acts[0]
    blobs = files_on(day, act, commit)
    if len(sys.argv) > 3:
        path = f'{act}/{sys.argv[3]}.md'
        if path not in blobs:
            sys.exit(f'{sys.argv[3]} was not in force on {day}.')
        print(git('cat-file', 'blob', blobs[path]), end='')
        return
    for f in sorted(blobs):
        if f.endswith('.md') and not f.endswith('README.md'):
            print(git('cat-file', 'blob', blobs[f]))


if __name__ == '__main__':
    main()
