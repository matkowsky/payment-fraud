"""Post-collection archive checks. Does not edit the frozen scorer or call a model."""
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import csv
import io
import json
import subprocess
import sys
import tempfile

from design import bank
from desk import evidence, parse, response

BASE = Path(__file__).resolve().parent


def require(condition, label):
    if not condition:
        raise ValueError(label)


def check_manifest(name):
    for line in (BASE / name).read_text().splitlines():
        digest, relative = line.split('  ', 1)
        require(sha256((BASE / relative).read_bytes()).hexdigest() == digest, relative)


def check_logs():
    refs = {p: digest for _, p, digest in
            (line.split() for line in (BASE/'PACKETS.txt').read_text().splitlines())}
    slots = bank()
    require(set(refs) == set(slots), 'packet set')
    require(sorted(f.name for f in (BASE/'logs').glob('*.jsonl')) ==
            sorted(f's8-{p}.jsonl' for p in slots), 'log set')
    for p, rows in slots.items():
        events = [json.loads(l) for l in (BASE/'logs'/f's8-{p}.jsonl').read_text().splitlines()]
        require([e['args'][0] for e in events] == ['show', 'lock', 'finish'], 'sequence')
        times = [datetime.fromisoformat(e['utc']) for e in events]
        require(times[0] < times[1] < times[2], 'time order')
        require(all(e['ok'] is True for e in events), 'invocation rejected')
        require(refs[p] == events[0]['sha256'] == sha256(evidence(p).encode()).hexdigest(),
                'packet digest')
        _, initial, asks = events[1]['args']
        require(len(parse(initial, [x['case']['id'] for x in rows])) == 32, 'lock')
        requested = asks.split(',') if asks != '-' else []
        require(len(requested)==len(set(requested)), 'duplicate lookup')
        require(set(response(p,requested)) == set(requested), 'scope')
        parse(events[2]['args'][1], requested)


def verify():
    check_manifest('SHA256SUMS')
    check_manifest('RESULTS.sha256')
    check_logs()
    with tempfile.TemporaryDirectory() as work:
        proc = subprocess.run([sys.executable, '-B', str(BASE/'score.py')],
                              cwd=work, check=True, capture_output=True)
        require(proc.stdout == (BASE/'replay.txt').read_bytes(), 'replay output')
        output = (Path(work)/'scored.csv').read_bytes()
        require(output == (BASE/'scored.csv').read_bytes(), 'score table')
        rows = list(csv.DictReader(io.StringIO(output.decode())))
        require(len(rows)==len({r['ticket'] for r in rows})==128, 'denominator')
    print('Verified locked files, four three-event logs, all response hashes and 128 scored rows.')


if __name__ == '__main__':
    verify()
