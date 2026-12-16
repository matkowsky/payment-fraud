"""Read-only evidence tool with an append-only decision log per packet.
Run new sessions in an empty working directory, never over archived logs.
"""
import hashlib
import json
from pathlib import Path
import sys
from datetime import datetime, timezone
from design import bank


def compact(x):
    return json.dumps(x, separators=(',', ':'))


def evidence(p):
    return Path(__file__).with_name('TASK.txt').read_text() + '\n' + '\n'.join(
        compact(x['case']) for x in bank()[p])


def response(p, asks):
    data = {r['case']['id']: r['lookup'] for r in bank()[p] if r['lookup']}
    return {i: data[i] for i in asks}


def parse(s, ids):
    entries = s.split(',') if s != '-' else []
    d = {}
    for token in entries:
        k, v = token.split('=')
        if k in d or len(v) != 2 or v[0] not in 'YNU' or v[1] not in '1234567':
            raise ValueError('duplicate or invalid decision')
        d[k] = v
    if set(d) != set(ids):
        raise ValueError('missing or extra ticket: ' + repr(sorted(set(ids) ^ set(d))))
    return d


def command(p, args, prev):
    op = args[0]
    if op == 'show' and len(args) == 1:
        return evidence(p)
    if op == 'lock' and len(args) == 3 and 'show' in prev and 'lock' not in prev:
        parse(args[1], [r['case']['id'] for r in bank()[p]])
        asks = [] if args[2] == '-' else args[2].split(',')
        if len(set(asks)) != len(asks):
            raise ValueError('duplicate search')
        return compact(response(p, asks))
    if op == 'finish' and len(args) == 2 and 'lock' in prev and 'finish' not in prev:
        asks = prev['lock'][2]
        parse(args[1], [] if asks == '-' else asks.split(','))
        return 'Recorded.'
    raise ValueError('invalid operation, arguments or stage')


def main():
    p, *args = sys.argv[1:]
    path = Path('s8-' + p + '.jsonl')
    prev = {}
    if path.exists():
        for line in path.read_text().splitlines():
            event = json.loads(line)
            if event['ok']:
                prev[event['args'][0]] = event['args']
    try:
        output = command(p, args, prev)
        ok = True
    except (ValueError, KeyError, IndexError) as e:
        output, ok = 'Input error: ' + str(e), False
    event = dict(utc=datetime.now(timezone.utc).isoformat(), args=args, ok=ok,
                 sha256=hashlib.sha256(output.encode()).hexdigest())
    with path.open('a', encoding='utf8') as f:
        print(compact(event), file=f)
    print(output)
    if not ok:
        sys.exit(1)


if __name__ == '__main__':
    main()
