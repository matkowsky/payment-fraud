"""After-collection check of the diagnostic archive. Run under CPython 3.12."""
import json
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from challenge import packets, desk
from score import simple

base = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Run without optimization')
for filename in ['SHA256SUMS','RESULTS.sha256']:
    for row in (base/filename).read_text().splitlines():
        digest,path=row.split('  ',1)
        assert sha256((base/path).read_bytes()).hexdigest()==digest, path
result=subprocess.check_output([sys.executable,'-B',str(base/'analyze.py')])
assert result==(base/'replay.txt').read_bytes()
assert result.startswith((base/'PACKETS.txt').read_bytes())
d=packets()
assert set(d)==set('JKLM')
assert {p.name for p in (base/'logs').glob('*.jsonl')}=={f's8-{p}.jsonl' for p in d}
for p,rows in d.items():
    events=[json.loads(line) for line in (base/'logs'/f's8-{p}.jsonl').read_text().splitlines()]
    assert [e['args'][0] for e in events]==['show','lock','finish']
    assert all(e['ok'] is True for e in events)
    _,lock,finish=[e['args'] for e in events]
    ids=[r['case']['id'] for r in rows]
    initial=desk.parse(lock[1],ids)
    asks=[] if lock[2]=='-' else lock[2].split(',')
    final=initial | desk.parse(finish[1],asks)
    assert set(asks)=={r['case']['id'] for r in rows if r['lookup']}
    for r in rows:
        x=r['case']
        assert initial[x['id']]==simple(x)
        assert final[x['id']]==simple(x,r['lookup'])
print('Reproduced 4 diagnostic packets and 12 events. Simple rule matches on 80 views at both stages.')
