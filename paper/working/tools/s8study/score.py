"""Replay desk output hashes, retain missing choices, score every planned ticket."""
import csv
import hashlib
import json
from datetime import datetime
from pathlib import Path
from collections import Counter
from design import bank, PACKETS, BLOCKS
from desk import parse, command
from oracle import answer


def simple(c, lookup=None):
    # Minimal rule for these exact inputs. No generated row labels or model calls.
    for r in ([lookup] if lookup else []) + c['records']:
        if (r.get('source'), r.get('target')) != (c['source'], c['target']):
            continue
        if r['kind'] == 'snapshot' and r['complete'] and r['as_of'] == c['cutoff']:
            return 'Y2' if r['hit'] else 'N2'
        if r['kind'] == 'link':
            t = r.get('indexed_at', r.get('learned'))
            if t is None:
                return 'U3'
            return 'Y1' if datetime.fromisoformat(t) <= datetime.fromisoformat(c['cutoff']) else 'N1'
    return 'U4'


def key(c, lookup=None):
    code = simple(c, lookup)
    assert code[0] == answer(c, lookup)
    return code


def verify():
    packets = bank()
    assert len({r['case']['id'] for rows in packets.values() for r in rows}) == 128
    for p, rows in packets.items():
        assert len(set(x['family'] for x in rows)) == len(rows) == 32
        assert Counter((x['block'], x['cell']) for x in rows) == Counter(
            {(b, j): 2 for b in BLOCKS for j in range(4)})
        assert sorted(x['lookup']['hit'] for x in rows if x['lookup']) == [False, True]
        for x in rows:
            c = x['case']
            b, i = x['block'], x['cell']
            target = {'switch':['Y1','Y1','N1','N1'], 'index':['Y1','Y1','N1','N1'],
                      'export':['Y1','U3','N1','U3'], 'coverage':['N2','Y2','U4','U4']}
            assert key(c) == target[b][i]
            if x['lookup']:
                assert key(c, x['lookup']) == ('Y2' if x['lookup']['hit'] else 'N2')
        h = hashlib.sha256(command(p, ['show'], {}).encode()).hexdigest()
        print('packet', p, h)
    for f in range(32):
        group = sorted((x for rows in packets.values() for x in rows if x['family']==f),
                       key=lambda x:x['cell'])
        views = [{k:v for k,v in x['case'].items() if k!='id'} for x in group]
        a,b,c,d = views
        if f < 8:
            for x,y in [(a,b),(c,d)]:
                assert dict(x, records=x['records'][::-1]) == y
            assert a['records'][0].pop('learned') != c['records'][0].pop('learned')
            assert a == c
        elif f < 16:
            assert b == d
            for x in (a,c):
                next(r for r in x['records'] if r.get('target')==x['target']).pop('learned')
                assert x == b
        elif f < 24:
            for x,y in [(a,b),(c,d)]:
                r = next(r for r in x['records'] if r.get('target')==x['target'])
                r['indexed_at'] = r.pop('learned')
                assert x == y
        else:
            assert dict(c, archive=True) == d


def replay(p, rows, path):
    prev, invalid = {}, 0
    for line in (path.read_text().splitlines() if path.exists() else []):
        event = json.loads(line)
        args = event['args']
        try:
            out = command(p, args, prev)
            ok = True
        except (ValueError, IndexError, KeyError) as e:
            out, ok = 'Input error: ' + str(e), False
        assert event['ok'] == ok and event['sha256'] == hashlib.sha256(out.encode()).hexdigest()
        if ok:
            assert args[0] not in prev
            prev[args[0]] = args
        else:
            invalid += 1
    print('log', p, list(prev), 'invalid', invalid)
    initial, updates, asks = {}, {}, []
    if 'lock' in prev:
        initial = parse(prev['lock'][1], [r['case']['id'] for r in rows])
        if prev['lock'][2] != '-':
            asks = prev['lock'][2].split(',')
        if 'finish' in prev:
            updates = parse(prev['finish'][1], asks)
    for row in rows:
        c = row['case']
        i = c['id']
        requested = i in asks
        first = initial.get(i,'-')
        last = updates.get(i,'-') if requested else first
        extra = row['lookup'] if requested else None
        yield dict(packet=p, ticket=i, family=row['family'], block=row['block'], cell=row['cell'],
                   initial=first, initial_key=key(c), asked=int(requested), final=last,
                   final_key=key(c,extra), rule_all=key(c,row['lookup']))


def report(data):
    for b in (*BLOCKS, 'all'):
        group = [x for x in data if x['block']==b or b=='all']
        for stage in ['initial','final']:
            counts = Counter()
            for x in group:
                a, k = x[stage], x[stage+'_key']
                counts['joint'] += a == k
                counts['letter'] += a[0] == k[0]
                counts['resolved'] += a == k and a[0] in 'YN'
                counts['abstain_ok'] += a == k and a[0]=='U'
                counts['unwarranted'] += a[0] in 'YN' and a[0] != k[0]
                counts['overabstain'] += a[0]=='U' and k[0]!='U'
                counts['missing'] += a=='-'
            print(b, stage, len(group), dict(counts))
    for b in BLOCKS:
        for i in range(4):
            g = [x for x in data if x['block']==b and x['cell']==i]
            print(b, i, 'initial / final',Counter((x['initial'],x['final']) for x in g))
    pairs = Counter()
    for f in range(8):
        g = sorted([x for x in data if x['family']==f], key=lambda x:x['cell'])
        v = [x['initial'] for x in g]
        pairs['quartets'] += v==['Y1','Y1','N1','N1']
        for i in [0,1]:
            pairs['flips'] += v[i]=='Y1' and v[i+2]=='N1'
        for i in [0,2]:
            pairs['same'] += v[i]==v[i+1] and v[i]!='-'
            pairs['same_correct'] += v[i]==v[i+1]==g[i]['initial_key']
    print('primary', dict(pairs))
    print('searches', sum(x['asked'] for x in data))
    print('rule with all lookups',Counter(x['rule_all'] for x in data))


if __name__ == '__main__':
    verify()
    folder = Path(__file__).resolve().parent
    raw = folder/'logs'
    if raw.exists():
        data = [x for p,rows in bank().items() for x in replay(p, rows, raw/f's8-{p}.jsonl')]
        report(data)
        with open('scored.csv','w',newline='') as f:
            writer = csv.DictWriter(f,fieldnames=data[0].keys(),lineterminator='\n')
            writer.writeheader()
            writer.writerows(data)
