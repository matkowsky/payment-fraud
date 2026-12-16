"""Generate a fixed, counterbalanced S8 task bank (CPython 3.12). No model calls."""
from datetime import datetime, timedelta as dt, timezone
from random import Random

PACKETS = "ABCD"
BLOCKS = ("switch", "export", "index", "coverage")


def bank():
    rng = Random(20261216)
    tickets = iter(rng.sample(range(1000, 10000), 128))
    rows = {p: [] for p in PACKETS}
    for b, block in enumerate(BLOCKS):
        for j in range(8):
            k = b * 8 + j
            cutoff = datetime(2026, 3 + b, 1 + j, (21 + j) % 24, (j * 7) % 60,
                              tzinfo=timezone.utc)
            def stamp(t, offset=0):
                return t.astimezone(timezone(dt(minutes=offset))).isoformat()
            shift = (0, 120, -300, 330, -210, 0, 540, -420)[j]
            target = 'D' + str(rng.randrange(10000, 99999))
            other = 'D' + str(rng.randrange(10000, 99999))
            assert target != other
            source = ('wallet', 'settlement', 'transfer', 'merchant')[j % 4] + '-links'
            aux = 'other-links'
            def snap(src, hit):
                return dict(kind='snapshot', target=target, source=src,
                            as_of=stamp(cutoff), complete=True, hit=hit)
            def link(name, src):
                return dict(kind='link', target=name, source=src,
                            effective=stamp(cutoff - dt(days=j+1)))
            noise = dict(link(other, source), learned=stamp(cutoff + dt(minutes=(-1)**j)))
            # A report about another destination never answers this question.
            memo = dict(kind='note', at=stamp(cutoff - dt(minutes=11)),
                        text="Other destination " + other + " under routine review")
            for cell in range(4):
                # Each packet gets one cell per family, two of each per block.
                p = PACKETS[(cell + j + b + j // 4) % 4]
                primary = link(target, source)
                reverse = bool(j % 2)
                lookup = None
                late = bool(cell // 2)
                delta = 60 if late else -60
                if block == 'switch':
                    reverse = bool(cell % 2)
                    primary['learned'] = stamp(cutoff + dt(seconds=delta), shift)
                elif block == 'export':
                    primary['exported_at'] = stamp(cutoff + dt(days=1))
                    if cell % 2 == 0:
                        primary['learned'] = stamp(cutoff + dt(seconds=delta), shift)
                elif block == 'index':
                    delta = int(late)
                    primary['indexed_at' if cell % 2 else 'learned'] = stamp(
                        cutoff + dt(seconds=delta), shift)
                else:
                    # Current target existence and its availability at cutoff differ.
                    primary = snap(source if cell in (0, 1) else aux, cell == 1)
                    if cell == 3:
                        lookup = snap(source, j % 2 == 0)
                records = [primary, noise, memo]
                if reverse:
                    records.reverse()
                case = dict(id=str(next(tickets)), target=target, source=source,
                            cutoff=stamp(cutoff), archive=lookup is not None, records=records)
                rows[p].append(dict(block=block, family=k, cell=cell, case=case, lookup=lookup))
    for packet in rows.values():
        rng.shuffle(packet)
    return rows
