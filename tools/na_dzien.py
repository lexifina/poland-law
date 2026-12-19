"""Prints an act, or one article of it, as it stood on a given day, from this repository's history.

    python tools/na_dzien.py 2010-01-01 konstytucja 55        # art. 55 of the Constitution on 1 January 2010
    python tools/na_dzien.py 2020-01-01 obywatelstwo          # the whole citizenship act on 1 January 2020
    python tools/na_dzien.py 2020-01-01 konstytucja preambula
    python tools/na_dzien.py 2024-01-01 kodeks-spolek-handlowych 7^1   # art. 7¹ (also 7_1 or 7¹)
    python tools/na_dzien.py 2024-01-01 <regulation> §3       # § 3 of a regulation (par-003.md; also p3)

Each commit carries the day its change took effect in an `In-force:` trailer; the text in force on a day is the last
commit on or before it that touches the act. Correction commits are read as tools/on.py reads them
(tools/corrections_reader.py): one that names the days it corrects (Corrects: <act> <from>..<to>) changes the
files it names on those days only. Standard library only.
"""
import datetime as dt
import re
import subprocess
import sys

import corrections_reader as cr


def git(*args: str) -> str:
    return subprocess.run(['git', *args], capture_output=True, text=True, encoding='utf-8', check=True).stdout


def order(path: str) -> tuple:
    name = path.rsplit('/', 1)[1][:-3]
    if name == 'preambula':
        return (0, 0, '', 0, '')
    m = re.fullmatch(r'(?:art|par)-(\d+)([a-ząćęłńóśźż]*)(?:-(\d+)([a-ząćęłńóśźż]*))?(?:-do-.*)?', name)
    if not m:
        return (2, 0, name, 0, '')
    pl = str.maketrans({c: b + '~' for c, b in zip('ąćęłńóśź', 'acelnosz')} | {'ż': 'z~~'})  # Polish order: l, ł, m
    return (1, int(m.group(1)), m.group(2).translate(pl), int(m.group(3) or 0), (m.group(4) or '').translate(pl))


def file_for(key: str) -> str:
    """'55' -> art-055.md; art. 7 with superscript 1 (7¹, 7^1 or 7_1) -> art-007-1.md; '§3' or 'p3' (a regulation's
    paragraph) -> par-003.md."""
    par = re.fullmatch(r'(?:§\s*|p)(\d+)([a-ząćęłńóśźż]*)(?:[_^](\d+))?', key)
    if par:
        return f'par-{int(par.group(1)):03d}{par.group(2)}' + (f'-{par.group(3)}' if par.group(3) else '') + '.md'
    m = re.fullmatch(r'(\d+)([a-ząćęłńóśźż]*)(?:[_^](\d+))?', key)
    sup = re.fullmatch(r'(\d+[a-ząćęłńóśźż]*)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', key)
    if sup:
        m = re.fullmatch(r'(\d+)([a-ząćęłńóśźż]*)()', sup.group(1))
        return f'art-{int(m.group(1)):03d}{m.group(2)}-{sup.group(2).translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789"))}.md'
    if m:
        return f'art-{int(m.group(1)):03d}{m.group(2)}' + (f'-{m.group(3)}' if m.group(3) else '') + '.md'
    return key if key.endswith('.md') else f'{key}.md'


def names(act: str) -> list[str]:
    """The act's folders: as given, and the other name data/paths.json on main gives it (id <-> folder). On
    2026-11-10 every act moved from <id>/ to <kind>/<year>/<number>/; commits before that hold the old folder."""
    import json
    try:
        paths = json.loads(git('show', 'main:data/paths.json')).get('paths') or {}
    except (subprocess.CalledProcessError, ValueError):
        paths = {}
    other = paths.get(act) or {v: k for k, v in paths.items()}.get(act)
    return [act] + ([other] if other and other != act else [])


def commit_on(day: str, *acts: str) -> str:
    out = git('log', '--format=%H%x09%(trailers:key=In-force,valueonly,separator=)', 'main', '--', *acts)
    skip = cr.skip()
    for line in out.splitlines():
        h, _, d = line.partition('\t')
        d = cr.day_of(h, d.strip())
        if h not in skip and d and d <= day:
            return h
    return ''


def files_on(day: str, act: str, commit: str) -> dict[str, str]:
    """{path: blob id} of the act's files on the day: the commit's, with the corrections holding the day applied."""
    files = {}
    if commit:
        for entry in git('-c', 'core.quotePath=false', 'ls-tree', '-r', commit, f'{act}/').splitlines():
            meta, _, path = entry.partition('\t')
            files[path] = meta.split()[2]
    return cr.corrected(day, act, files)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    day, act = sys.argv[1], sys.argv[2].strip('/')
    dt.date.fromisoformat(day)
    folders = names(act)
    commit = commit_on(day, *folders)
    blobs = {}
    for folder in folders:  # the act's folder in that commit: its folder now, or its id before the move
        blobs = files_on(day, folder, commit)
        if blobs:
            act = folder
            break
    if not blobs:
        sys.exit(f'{act} is not in the record on {day}.')
    if len(sys.argv) > 3:
        name = file_for(sys.argv[3])
        if f'{act}/{name}' not in blobs:
            sys.exit(f'{act}/{name} was not in the text on {day}.')
        sys.stdout.write(git('cat-file', 'blob', blobs[f'{act}/{name}']))
        return
    files = [f for f in blobs if f.endswith('.md') and not f.endswith('/README.md')]
    # one `git cat-file --batch` for every file (one `git show` per file is slow for a code of a thousand articles)
    files = sorted(files, key=order)
    data = subprocess.run(['git', 'cat-file', '--batch'], input=''.join(f'{blobs[f]}\n' for f in files).encode(),
                          capture_output=True, check=True).stdout
    pos = 0
    for _ in files:
        nl = data.index(b'\n', pos)
        size = int(data[pos:nl].split()[2])
        sys.stdout.write(data[nl + 1:nl + 1 + size].decode('utf-8') + '\n')
        pos = nl + 1 + size + 1


if __name__ == '__main__':
    main()
