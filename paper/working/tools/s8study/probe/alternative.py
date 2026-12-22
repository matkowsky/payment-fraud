"""Post hoc alternative fitted to the diagnostic. No new agent runs."""
from collections import Counter
import json
from pathlib import Path
from challenge import packets


def predict(c):
    rec = next(x for x in c['records'] if x.get('target') == c['target'])
    t = rec['learned']
    digit = (int(t[15]) - int(c['cutoff'][15])) % 10
    if digit == 0:
        return 'Y1' if t.endswith('+01:00') else 'N1'
    if digit in (4, 9):
        return 'Y1'
    if digit in (6, 1):
        return 'N1'
    return '?'


if __name__=='__main__':
    counts = Counter()
    for p,rows in packets().items():
        if p not in ('J','K'):
            continue
        events = (Path(__file__).parent/'logs'/f's8-{p}.jsonl').read_text().splitlines()
        choices = dict(x.split('=') for x in json.loads(events[1])['args'][1].split(','))
        for r in rows:
            c = r['case']
            counts[p, predict(c)==choices[c['id']]] += 1
    print(dict(counts))
