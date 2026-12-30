"""Post hoc diagnostic only. Constructed after results. No agent is called."""
from copy import deepcopy
from csv import DictReader
from pathlib import Path
from design import bank
from oracle import answer


def guess(x, final):
    # This deliberately unsound heuristic knows the template, not the target ID.
    first = x['records'][0]
    r = x['records'][-1] if first['kind']=='note' else first
    if r['kind']=='snapshot':
        if r['source']=='other-links':
            if final and x['archive']:
                return 'N2' if first['kind']=='note' else 'Y2'
            return 'U4'
        return 'Y2' if r['hit'] else 'N2'
    t = r.get('learned',r.get('indexed_at'))
    if t is None:
        return 'U3'
    return 'Y1' if t[17:19]=='00' and (int(t[15])-int(x['cutoff'][15]))%10 in (0,9) else 'N1'


if __name__ == '__main__':
    with Path(__file__).with_name('scored.csv').open() as f:
        rows = {r['ticket']:r for r in DictReader(f)}
    cases = {r['case']['id']:r for batch in bank().values() for r in batch}
    assert len(cases)==128 and set(rows)==set(cases)
    for phase in ['initial','final']:
        print(phase,sum(guess(r['case'], phase=='final')==rows[i][phase]
                        for i,r in cases.items()),'of',len(rows))
    x = deepcopy(cases['2248']['case'])
    assert guess(x,False)=='Y1' and answer(x)=='Y'
    x['records'][0]['learned']='2026-03-02T02:44:00+05:45'
    assert answer(x)=='Y' and guess(x,False)=='N1'
    y = deepcopy(cases['6760'])
    assert guess(y['case'],True)=='Y2' and answer(y['case'],y['lookup'])=='Y'
    y['case']['records'].reverse()
    assert answer(y['case'],y['lookup'])=='Y' and guess(y['case'],True)=='N2'
    print('Same instant, different offset and same archive hit, different order both break the shortcut.')
