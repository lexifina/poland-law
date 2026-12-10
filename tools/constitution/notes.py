"""Write konstytucja/1997/483/notes.json: spent transitional provisions and the 2001 correction notice.

    python -X utf8 tools/constitution/notes.py        # stdlib only

1. Status: the transitional provisions of Chapter XIII that run for a fixed period from the day the Constitution
   entered into force ("W okresie 2 lat od dnia wejścia w życie Konstytucji ..."). The day it entered into force is
   read from the official ELI metadata (entryIntoForce of DU/1997/483); each period's end is that day plus the
   period the provision states, and the script quotes the provision's own words from konstytucja/1997/483/art-*.md.
   Only provisions whose whole effect is tied to such a period are recorded.
2. Notes: the Prime Minister's notice of 26 March 2001 correcting two errors (Dz.U. 2001 nr 28 poz. 319), word for
   word from the official HTML text of the notice (DU/2001/319), one note per corrected provision.
"""
import html
import json
import re
import urllib.request
from pathlib import Path

D = Path('konstytucja/1997/483')
ELI = 'https://eli.gov.pl/api/acts/DU/'

# provision, file, words that set the period (as in the article), years
PERIODS = [
    ('Art. 236 ust. 1', 'art-236.md', 'W okresie 2 lat od dnia wejścia w życie Konstytucji', 2),
    ('Art. 236 ust. 2 zdanie pierwsze', 'art-236.md', 'przed upływem 5 lat od dnia wejścia w życie Konstytucji', 5),
    ('Art. 237', 'art-237.md', 'W okresie 4 lat od dnia wejścia w życie Konstytucji', 4),
    ('Art. 239 ust. 1', 'art-239.md', 'W okresie 2 lat od dnia wejścia w życie Konstytucji', 2),
    ('Art. 240', 'art-240.md', 'W okresie roku od dnia wejścia w życie Konstytucji', 1),
    ('Art. 241 ust. 2', 'art-241.md', 'w ciągu 2 lat od wejścia w życie Konstytucji', 2),
]


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read()


def main():
    meta = json.loads(get(ELI + '1997/483'))
    start = meta['entryIntoForce']
    y, m, d = map(int, start.split('-'))
    status = []
    for prov, f, words, years in PERIODS:
        text = (D / f).read_text(encoding='utf-8')
        if words not in text:
            raise SystemExit('words not found in %s: %s' % (f, words))
        end = '%04d-%02d-%02d' % (y + years, m, d)
        status.append({"provision": prov, "state": "spent", "by": "end of the period it states (%s)" % words,
                       "date": end, "source": ELI + '1997/483',
                       "basis": "own terms (%s); date passed: the Constitution entered into force on %s "
                                "(entryIntoForce, official ELI metadata), so the period ended on %s" % (words, start, end)})
    page = get(ELI + '2001/319/text.html').decode('utf-8')
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', '', page))))
    t = re.sub(r'\s+([;:,.])', r'\1', t)
    notes = []
    for m_ in re.finditer(r'\d\) (w art\. (\d+) w ust\. (\d+) zamiast wyrazu „[^”]+” powinien być wyraz „[^”]+”)', t):
        notes.append({"provision": "Art. %s ust. %s" % (m_.group(2), m_.group(3)),
                      "note": "Obwieszczenie Prezesa Rady Ministrów z dnia 26 marca 2001 r. o sprostowaniu błędów "
                              "(Dz.U. 2001 nr 28 poz. 319): " + m_.group(1),
                      "source": ELI + '2001/319'})
    if len(notes) != 2:
        raise SystemExit('expected 2 corrections, found %d' % len(notes))
    out = D / 'notes.json'
    out.write_text(json.dumps({"status": status, "notes": notes}, ensure_ascii=False, indent=2) + '\n',
                   encoding='utf-8', newline='\n')
    print(out, len(status), 'status,', len(notes), 'notes')


if __name__ == '__main__':
    main()
