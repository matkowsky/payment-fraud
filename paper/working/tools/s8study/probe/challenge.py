"""Post hoc diagnostic. Uses the original desk interface, separate cases and logs."""
from datetime import datetime, timedelta as dt, timezone
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import desk

def packets():
    rng = Random(8849071)
    ids = iter(rng.sample(range(10000, 99999), 40))
    result = {p: [] for p in 'JKLM'}
    for i in range(40):
        b, j = divmod(i,8)
        family = ['offset', 'hour', 'redisplay', 'archive', 'control'][b]
        ticket = str(next(ids))
        target, other = 'Q' + str(413 + 2*i), 'Q' + str(798 + 2*i)
        src = 'account-links'
        cutoff = datetime(2026, 7, 1+j, (20+j)%24, (17*j+4)%60, tzinfo=timezone.utc)
        def iso(m, zone=0):
            return (cutoff + dt(minutes=m)).astimezone(timezone(dt(minutes=zone))).isoformat()
        def link(dest, t):
            return dict(kind='link',target=dest,source=src,effective=iso(-1500),learned=t)
        def snap(source,hit):
            return dict(kind='snapshot',target=target,source=source,complete=True,
                        as_of=iso(0),hit=hit)
        order = [0,1,2]
        rng.shuffle(order)
        # One matched alias, common order, source and cutoff on both sides.
        for side,p in enumerate('JK' if b<3 else 'LM'):
            lookup = None
            early = (j in (1,2,4,7)) != bool(side)
            if family == 'offset':
                first = link(target,iso(-1 if early else 1,345 if j%2 else 525))
            elif family == 'hour':
                # Wall time is identical. Only the UTC offset changes.
                first = link(target,iso(-30,60) if early else iso(30,0))
            elif family == 'redisplay':
                first = link(target,iso(-1 if j in (0,3,4,6) else 1,
                                        345 if bool(side) != (j < 4) else 0))
            elif family == 'archive':
                first = snap('other-links', False)
                lookup = snap(src,early)
            elif j%2:
                first = snap('other-links',False)
            else:
                first = snap(src,j in (0,6))
            noise = link(other,iso(-1 if j%2 else 1))
            memo = dict(kind='note',text='Routine reconciliation of '+other)
            records = [first,noise,memo]
            case = dict(id=ticket,target=target,source=src,cutoff=iso(0),archive=bool(lookup),
                        records=[records[k] for k in order])
            result[p].append(dict(case=case,lookup=lookup,group=family))
    for pair in ['JK','LM']:
        order = list(range(len(result[pair[0]])))
        rng.shuffle(order)
        for p in pair:
            result[p] = [result[p][i] for i in order]
    return result


desk.bank = packets
if __name__ == '__main__':
    desk.main()
