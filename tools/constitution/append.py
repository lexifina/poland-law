"""Add the text of the Constitutional Act of 17 October 1992 (Mała Konstytucja, Dz.U. 1992 nr 84 poz. 426).

Run from the repository root (Python 3.10+, lxml, as tools/parse.py):

    python -X utf8 tools/constitution/append.py --src DIR            # fetch, write, check
    python -X utf8 tools/constitution/append.py --src DIR --commit   # ... and commit

The Constitution of 1997 repeals this Act (art. 242) and refers to it in its transitional provisions. The Sejm's ELI
service has no unified text of it, so this writes the Act as published in the Journal of Laws:

1. Fetches the official HTML text (https://eli.gov.pl/api/acts/DU/1992/426/text.html) and the ELI metadata into DIR
   (unless already there).
2. Reads it with tools/parse.py (`read_html`), as the repository's other acts, and writes ustawa/1992/426/
   preambula.md (the enacting words), art-NNN.md (chapter headings at the top of the article they open) and README.md; metadata.json is kept.
3. Checks that the article numbers run 1 to 78 without a gap and that the files hold every word of the HTML's text,
   in order (letters and digits), and prints "N/N match" (words).
4. --commit: one commit authored by the act (`Dz.U. 1992 nr 84 poz. 426 <du-1992-426@sejm.invalid>`), dated noon
   Warsaw time on its entry into force (ELI entryIntoForce), committer Lexifina dated now (never earlier than HEAD's
   committer date); trailers In-force, Source, Kind.
"""
import argparse
import datetime as dt
import difflib
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import parse  # noqa: E402  (tools/parse.py)

ELI = 'https://eli.gov.pl/api/acts/DU/1992/426'
OUT = Path('ustawa/1992/426')


def get(url, f):
    if not f.exists():
        f.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}),
                                             timeout=90).read())
    return f.read_bytes()


def words(s):
    return re.findall(r'\w+', s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    src = Path(a.src); src.mkdir(parents=True, exist_ok=True)
    raw = get(ELI + '/text.html', src / '1992_426.html')
    meta = json.loads(get(ELI, src / '1992_426.json'))
    r = parse.read_html(raw)
    nums = [int(n) for n in r['order']]
    if nums != list(range(1, 79)):
        sys.exit('articles: %s' % nums)
    OUT.mkdir(parents=True, exist_ok=True)
    body = []
    doc = parse.lhtml.fromstring(raw.decode('utf-8'))
    # the enacting words before Chapter 1 (outside the units): preambula.md, as the repository's other acts
    pre = [re.sub(r'\s+', ' ', parse.sup_text(e)).strip().replace(' ,', ',')
           for e in doc.xpath('//div[@class="part"]/div[@class="block"]/div[@data-template="xText"]')]
    if pre:
        (OUT / 'preambula.md').write_text('\n\n'.join(pre) + '\n', encoding='utf-8', newline='\n')
        body += pre
    for n in r['order']:
        lines = [t for _, t, *_ in r['files'][n]['lines']]
        (OUT / ('art-%03d.md' % int(n))).write_text('\n\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
        body += lines
    # the HTML's text: the enacting words and the units, outermost first
    page = words(' '.join(pre) + ' ' + ' '.join(
        parse.sup_text(e) for e in doc.xpath('//div[contains(@class,"unit_arti") or contains(@class,"unit_chpt")]')
        if not e.xpath('ancestor::div[contains(@class,"unit_arti") or contains(@class,"unit_chpt")]')))
    held = words(' '.join(re.sub(r'^#+ ', '', x) for x in body))
    sm = difflib.SequenceMatcher(None, page, held, autojunk=False)
    same = sum(b.size for b in sm.get_matching_blocks())
    print('%d/%d match (words; %d articles)' % (same, len(page), len(nums)))
    if same != len(page) or len(held) != len(page):
        sys.exit('mismatch: %s' % [op for op in sm.get_opcodes() if op[0] != 'equal'][:3])
    start = meta['entryIntoForce']
    title = re.sub(r'\s+', ' ', meta['title']).strip()
    (OUT / 'README.md').write_text(
        '# %s\n\n%s · <%s>\n\nThe act as published in the Journal of Laws (the ELI service holds no unified text); '
        'in force from %s, repealed by the Constitution of 2 April 1997 (art. 242) from 1997-10-17. One file per '
        'article; chapter headings at the top of the article they open.\n'
        % (title.rstrip('.'), meta['displayAddress'], ELI, start), encoding='utf-8', newline='\n')
    if not a.commit:
        return
    head_cd = int(subprocess.check_output(['git', 'log', '-1', '--format=%ct'], text=True).strip())
    now = max(int(dt.datetime.now(dt.timezone.utc).timestamp()), head_cd)
    msg = ('Ustawa Konstytucyjna z dnia 17 października 1992 r. (Mała Konstytucja): text as published\n\n'
           '%s\n\nThe Constitutional Act repealed by art. 242 of the Constitution of 1997, as published in the\n'
           'Journal of Laws: 78 articles, one file each, read from the official HTML text; every word\n'
           'checked against it (%d/%d).\n\n'
           'In-force: %s\nIn-force-basis: entryIntoForce of the official ELI metadata\nSource: %s\n'
           'Kind: constitution\n' % (title, same, len(page), start, ELI))
    env = dict(os.environ, GIT_AUTHOR_NAME='Dz.U. 1992 nr 84 poz. 426', GIT_AUTHOR_EMAIL='du-1992-426@sejm.invalid',
               GIT_AUTHOR_DATE='%sT12:00:00+01:00' % start, GIT_COMMITTER_NAME='Lexifina',
               GIT_COMMITTER_EMAIL='poland-law@lexifina.com', GIT_COMMITTER_DATE='@%d +0000' % now)
    subprocess.run(['git', 'add', str(OUT).replace(os.sep, '/'), 'tools/constitution/append.py'], check=True)
    subprocess.run(['git', '-c', 'user.name=Lexifina', '-c', 'user.email=poland-law@lexifina.com',
                    '-c', 'core.autocrlf=false', 'commit', '-q', '-F', '-'], input=msg, text=True, env=env, check=True)
    print(subprocess.check_output(['git', 'log', '-1', '--format=%H %an|%ad|%cd'], text=True).strip())


if __name__ == '__main__':
    main()
