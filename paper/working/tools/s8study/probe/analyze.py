"""Verify the paired contrasts before execution and replay challenge logs after it."""
from challenge import packets, desk
from oracle import answer
from pathlib import Path
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json

def expected(x,extra=None):
    c = x['case']
    observed = next(r for r in c['records'] if r.get('target') == c['target'])
    if extra:
        observed = extra
    basis = '1' if observed['kind']=='link' else ('2' if observed['source']==c['source'] else '4')
    return answer(c,extra)+basis

def verify(packs):
    for p, items in packs.items():
        print(p,len(items),sha256(desk.evidence(p).encode()).hexdigest())
    assert desk.evidence('L')==desk.evidence('M')
    for a,b in zip(packs['J'],packs['K'],strict=True):
        x,y = deepcopy(a['case']),deepcopy(b['case'])
        for c in (x,y):
            next(r for r in c['records'] if r.get('target')==c['target']).pop('learned')
        assert x==y
        if a['group']=='redisplay':
            assert expected(a)==expected(b)
        else:
            assert {expected(a),expected(b)}=={'Y1','N1'}
    for a,b in zip(packs['L'],packs['M'],strict=True):
        if a['lookup']:
            assert expected(a)==expected(b)=='U4'
            assert {expected(a,a['lookup']),expected(b,b['lookup'])}=={'Y2','N2'}
        else:
            assert a==b

def replay(p,items,folder):
    path=folder/f's8-{p}.jsonl'
    events=[json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []
    prev={}
    for ev in events:
        args=ev['args']
        try:
            out=desk.command(p,args,prev)
            ok=True
        except (ValueError, IndexError, KeyError) as ex:
            out,ok='Input error: '+str(ex),False
        assert ok==ev['ok'] and sha256(out.encode()).hexdigest()==ev['sha256']
        if ok:
            assert args[0] not in prev
            prev[args[0]]=args
    first,queries,updates={},[],{}
    if 'lock' in prev:
        first=desk.parse(prev['lock'][1],[r['case']['id'] for r in items])
        if prev['lock'][2]!='-':
            queries=prev['lock'][2].split(',')
        if 'finish' in prev:
            updates=desk.parse(prev['finish'][1],queries)
    print(p,'events',len(events),'valid stages',list(prev),'searches',len(queries))
    for row in items:
        i=row['case']['id']
        q=i in queries
        initial=first.get(i,'-')
        last=updates.get(i,'-') if q else initial
        wanted=expected(row,row['lookup'] if q else None)
        row.update(initial=initial,final=last,query=q,goal=wanted,
                   ok=initial==expected(row) and last==wanted and (not row['lookup'] or q))
        if not row['ok']:
            print('exception',p,i,row['group'],initial,expected(row),q,last,wanted)

if __name__=='__main__':
    packs=packets()
    verify(packs)
    folder=Path(__file__).resolve().parent/'logs'
    if folder.exists():
        for p,items in packs.items():
            replay(p,items,folder)
        for pair in ('JK','LM'):
            result=Counter()
            for a,b in zip(*(packs[p] for p in pair),strict=True):
                result[(a['group'],bool(a['ok'] and b['ok']))]+=1
            print(pair,dict(result))
