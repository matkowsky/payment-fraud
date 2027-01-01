#!/usr/bin/env python3
"""The released-negative property (manuscript Section 8.6; Supplement S4.4, "One decision").

  python3 tools/negative_property.py            run every check and print the counts
  python3 tools/negative_property.py --write    also rewrite SUPPLEMENT/S4_NEGATIVE_PROPERTY.csv
  python3 tools/negative_property.py --search N generated histories to try (default 10000)
  python3 tools/negative_property.py --cases CASES.json [RESULTS.md]   score an outside tester's cases (round 4)

The decision: may a claim read an item's unreported outcome as a negative, and be reused?
The checkers accept it when a history passes the schemas and all 29 rules and holds a released
item for a claim whose outcome_use is "negative" (accepted()).

1. Statement. conditions() states, from the manuscript's wording and without calling any rule,
   the ten conditions N1 to N10 that acceptance is said to guarantee. It reads coverage fields,
   not the statuses derived from them.
2. Pairs. Each pair in negative_pairs.json is the base history and one that differs from it only
   in the named field and in fields the rules derive from it. The base meets all ten conditions
   and is accepted. The other history breaks exactly the named condition and is rejected, and it
   passes every rule once the claim is withdrawn, unless the pair says the record itself is invalid.
3. Census. Every field of the base history is classed once: it has a pair, the rules derive it,
   it is an identifier or reference, a rule reads it but no single change of it breaks a
   condition, or no rule reads it. A tracer checks the last class against what the rules read.
4. Smaller designs. Two record designs that keep fewer fields; the script counts the pairs each
   one records alike.
5. Search. Generated histories, each the base under several random changes with derived fields
   recomputed. Every one the checkers accept must meet all ten conditions.

Standard library only. The property concerns records. It does not show that records are true.
"""
import copy
import csv
import hashlib
import io
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import investigation_conformance as ic  # noqa: E402
import outcome_conformance as oc  # noqa: E402
from outcome_conformance import exact_instant as at  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PAIRS = ROOT / 'SUPPLEMENT' / 'S4_INVESTIGATION_RECORDS' / 'negative_pairs.json'
TABLE = ROOT / 'SUPPLEMENT' / 'S4_NEGATIVE_PROPERTY.csv'
BASE_INVESTIGATION = ('AG-1', 'GW-1', 'H-2', 'Q-5', 'DR-3', 'RL-3', 'M-3')
BASE_OUTCOME = ('CH-CB-FRAUD-v1', 'CH-EFW-v1', 'D-4-rec', 'T-4', 'T-5', 'RD-3')
DRAFT, CLAIM = 'DR-3', 'CL-5'
CLAIM_RECORDS = ('DR-3', 'RL-3', 'M-3')
OPEN = ('open', 'reopened_or_extended')
RANK = {'low': 0, 'moderate': 1, 'high': 2}
FOREVER = (float('inf'), '')
# Fields the rules compute from other fields. A pair may differ in these as well as in its own field.
DERIVED = {
    'QueryRun.statuses': 'IR-05, from the coverage fields',
    'ChannelStatusReading.channel_state': 'OR-10, from the transitions known at the reading',
    'ChannelStatusReading.report_presence': 'OR-11, from the reports learned by the reading',
    'ChannelStatusReading.no_report_status': 'OR-12, from the state, the window and the access',
    'ChannelStatusReading.matured_under_rule_version': "OR-12, the known channel version's rule version",
    'ChannelStatusReading.read_under_change.kind': 'OR-12, a known decision that changed the meaning',
    'ChannelStatusReading.read_under_change.decision_id': 'OR-12, a known decision that changed the meaning',
    'DraftOutput.version_hash': 'IR-11, the digest of the claims',
}
DIGEST_FOLLOWS = 'ReleaseDecision.version_hash'   # moves with the draft's digest when a pair changes a claim


def base():
    """The smallest history that holds the released negative: thirteen records of the joint case, unchanged."""
    records, outcomes, _ = ic.joint_history()
    pick = lambda rows, ids: [copy.deepcopy(r) for i in ids for r in rows if r['record_id'] == i]
    return pick(records, BASE_INVESTIGATION), pick(outcomes, BASE_OUTCOME)


def schemas():
    return json.loads(ic.SCHEMA.read_text(encoding='utf-8')), json.loads(oc.SCHEMA.read_text(encoding='utf-8'))


def find_claim(records, draft_id=DRAFT, claim_id=CLAIM):
    for d in records:
        if d.get('record_type') == 'DraftOutput' and d.get('record_id') == draft_id:
            for c in d.get('claims', []):
                if c.get('claim_id') == claim_id:
                    return d, c
    return None, None


def accepted(records, outcomes, schema, outcome_schema, draft_id=DRAFT, claim_id=CLAIM):
    """The decision as the checkers make it: no finding under any rule, and a released item for the negative."""
    d, c = find_claim(records, draft_id, claim_id)
    if c is None or c.get('outcome_use') != 'negative' or ic.check_both(records, outcomes, schema, outcome_schema):
        return False
    return any(r['record_type'] == 'ReleasedItem' and r['draft_id'] == draft_id and r['claim_id'] == claim_id for r in records)


# ---------------------------------------------------------------------------------------------
# 1. The statement, written without the rules.

def digest(claims):
    text = json.dumps(claims, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]


def known(outcomes, record_type, when):
    """Records of one type known at an instant: learned by then and not corrected by a record learned by then."""
    replaced = {r['corrects'] for r in outcomes if 'corrects' in r and 'learned_at' in r and at(r['learned_at']) <= when}
    return [r for r in outcomes if r['record_type'] == record_type and 'learned_at' in r
            and at(r['learned_at']) <= when and r['record_id'] not in replaced]


def local(item):
    return (item['item_type'], item['item_id'])


def exact_start(clock):
    """The clock start if it is known exactly, else None."""
    if clock['status'] == 'exact':
        return at(clock['value'])
    if clock['status'] == 'interval' and at(clock['earliest']) == at(clock['latest']):
        return at(clock['earliest'])
    return None


def window(outcomes, item, channel, start, when):
    """(end, open throughout) of the reporting window as known at an instant, or (None, False) if no single
    version of the channel defines one. An extension with no end leaves the window open."""
    versions = [v for v in known(outcomes, 'OutcomeChannel', when) if v['channel_id'] == channel]
    if len(versions) != 1 or versions[0]['reporting_window']['status'] != 'defined' or start is None:
        return None, False
    end = (start[0] + 86400 * versions[0]['reporting_window']['days'], start[1])
    moves = [t for t in known(outcomes, 'ChannelStateTransition', when) if local(t['item']) == item and t['channel_id'] == channel]
    for t in moves:
        if t['state'] == 'reopened_or_extended':
            end = max(end, at(t['effective_to']) if 'effective_to' in t else FOREVER)
    spans = sorted((at(t['effective_from']), at(t['effective_to']) if 'effective_to' in t else FOREVER, t['state'])
                   for t in moves if at(t['effective_from']) < end and ('effective_to' not in t or at(t['effective_to']) > start))
    reach = start
    for a, b, _ in spans:
        if a > reach:
            break
        reach = max(reach, b)
    return end, reach >= end and all(state in OPEN for _, _, state in spans)


def barring_decisions(outcomes, item, channel, start, end, when):
    """Decisions on the item known at an instant that changed the channel's meaning, closed it or had an unknown
    effect on it by the window's end, or delayed it after the clock start."""
    out = []
    for d in known(outcomes, 'ControlAction', when):
        if item not in {local(x) for x in d['targets']} or at(d['decided_at']) > when:
            continue
        for e in d['channel_effects']:
            if e['channel_id'] != channel:
                continue
            made = at(d['decided_at'])
            if e['effect'] == 'changed_meaning' or (e['effect'] in ('closed', 'unknown') and (end is None or made <= end)) \
                    or (e['effect'] == 'delayed' and start is not None and start < made and (end is None or made <= end)):
                out.append(d['record_id'])
    return sorted(out)


def run_covers(q, entity, source, start, end):
    """Condition N7 for one run: it evaluated the item in the source over the whole window, with every source of the
    run loaded through the window's end (the caller checks that it returned nothing on the item)."""
    ev = q['evaluated_interval']
    ids = lambda rows: {(x['tenant'], x['namespace'], x['id']) for x in rows}
    return (
        entity in ids(q['evaluated_entities'])
        and at(ev['from']) <= start and end <= at(ev['to'])
        and end <= at(q['as_of']) <= at(q['issued_at'])
        and not q['scope_limited'] and not q['access_filter_removed_rows'] and not q['limits_reached']
        and source in {s['source_id'] for s in q['sources']}
        and all(s['access'] == 'evaluated' and not s['sampled']
                and end <= at(s['event_watermark']) <= at(q['as_of']) and end <= at(s['ingestion_watermark']) <= at(q['as_of'])
                and at(s['retention_horizon']) <= start
                and not any(at(g['from']) <= end and start <= at(g['to']) for g in s['known_gaps'])
                for s in q['sources']))


def conditions(records, outcomes, draft_id=DRAFT, claim_id=CLAIM):
    """The conditions of the statement that fail, sorted; an empty list means all ten hold."""
    by = {r['record_id']: r for r in records}
    out = {r['record_id']: r for r in outcomes}
    kind = {r['record_id']: r['kind'] for r in records if r['record_type'] == 'Actor'}
    d, c = find_claim(records, draft_id, claim_id)
    fail = set()
    written = at(d['created_at'])
    listed = {(e['namespace'], e['id']) for e in c.get('outcome_items', [])}
    readings = [out.get(x) for x in c.get('outcome_readings', [])]
    if not listed or any(x is None or x['record_type'] != 'ChannelStatusReading' or local(x['item']) not in listed
                         or at(x['read_time']) > written for x in readings):
        fail.add('N1')
    readings = [x for x in readings if x is not None and x['record_type'] == 'ChannelStatusReading']
    runs = [by[q] for q in c.get('query_runs', []) if by.get(q, {}).get('record_type') == 'QueryRun']
    if any(at(q['issued_at']) > written for q in runs):
        fail.add('N1')
    sources = c.get('sources', [])
    if not sources:
        fail.add('N7')
    environment = d.get('environment')
    for e in c.get('outcome_items', []):
        item, entity = (e['namespace'], e['id']), (e['tenant'], e['namespace'], e['id'])
        scopes = {(x.get('scope', {}).get('tenant'), x.get('scope', {}).get('environment'))
                  for r in outcomes for x in ([r['item']] if 'item' in r else r.get('targets', [])) if local(x) == item}
        if not environment or scopes != {(e['tenant'], environment)}:
            fail.add('N9')
        mine = [x for x in readings if local(x['item']) == item]
        if not mine:
            fail.add('N1')
        for x in mine:
            channel, read = x['channel_id'], at(x['read_time'])
            if x['report_presence'] != 'none_arrived' or any(
                    le['record_type'] == 'LabelEvent' and local(le['item']) == item and le['channel_id'] == channel
                    and at(le['learned_at']) <= written for le in outcomes):
                fail.add('N2')
            if x['query_access'] != 'full':
                fail.add('N3')
            start = exact_start(x['clock_start'])
            end, open_throughout = window(outcomes, item, channel, start, written)
            if end is None or end > read:
                fail.add('N4')
            elif not open_throughout:
                fail.add('N5')
            if barring_decisions(outcomes, item, channel, start, end, written):
                fail.add('N6')
            if end is None or end > read:
                continue   # with no ended window there is nothing for a run to cover
            for s in sources:
                covering = [q for q in runs if run_covers(q, entity, s, start, end)
                            and not any(by.get(i, {}).get('record_type') != 'Observation'
                                        or (by[i]['entity']['tenant'], by[i]['entity']['namespace'], by[i]['entity']['id']) == entity
                                        for i in q['returned'])]
                attested = [q for q in covering if kind.get(q['recorded_by']) == 'gateway' and kind.get(q['requested_by']) != 'gateway']
                if not covering:
                    fail.add('N7')
                elif not attested:
                    fail.add('N8')
                elif not any(q.get('environment') == environment for q in attested):
                    fail.add('N9')
    items = [m for m in records if m['record_type'] == 'ReleasedItem' and m['draft_id'] == draft_id and m['claim_id'] == claim_id]

    def released(m):
        r = by.get(m['release_id'], {})
        return (r.get('record_type') == 'ReleaseDecision' and r['decision'] == 'released' and r['draft_id'] == draft_id
                and kind.get(r['decided_by']) == 'human' and r['version_hash'] == d['version_hash'] == digest(d['claims'])
                and written <= at(r['decided_at']) < at(d['expires_at']) and at(m['created_at']) >= at(r['decided_at'])
                and any(x['claim_id'] == claim_id and RANK[x['confidence']] <= RANK[c['confidence']] for x in r['claims']))
    if not any(released(m) for m in items):
        fail.add('N10')
    return sorted(fail, key=lambda n: int(n[1:]))


# ---------------------------------------------------------------------------------------------
# Derived fields, recomputed from the statement's own reading of the records.

def rederive(records, outcomes):
    """Give every run, reading and draft the derived values its other fields call for."""
    for q in records:
        if q['record_type'] == 'QueryRun':
            q['statuses'] = ic.derive_statuses(q)
    labels = [r for r in outcomes if r['record_type'] == 'LabelEvent']
    for x in outcomes:
        if x['record_type'] != 'ChannelStatusReading':
            continue
        item, channel, read = local(x['item']), x['channel_id'], at(x['read_time'])
        moves = [t for t in known(outcomes, 'ChannelStateTransition', read) if local(t['item']) == item and t['channel_id'] == channel]
        live = [t for t in moves if at(t['effective_from']) <= read and ('effective_to' not in t or read < at(t['effective_to']))]
        newest = max((at(t['effective_from']) for t in live), default=None)
        states = sorted({t['state'] for t in live if at(t['effective_from']) == newest})
        x['channel_state'] = states[0] if states else 'unknown'
        arrived = any(local(le['item']) == item and le['channel_id'] == channel and at(le['learned_at']) <= read for le in labels)
        x['report_presence'] = 'unavailable' if x['query_access'] in ('denied', 'unavailable') else 'present' if arrived else 'none_arrived'
        versions = [v for v in known(outcomes, 'OutcomeChannel', read) if v['channel_id'] == channel]
        x.pop('matured_under_rule_version', None)
        x.pop('read_under_change', None)
        if len(versions) != 1:
            continue
        rule = versions[0]['reporting_window']
        start = exact_start(x['clock_start'])
        if x['report_presence'] == 'present':
            status = 'not_applicable'
        elif x['report_presence'] == 'unavailable' or (x['query_access'] != 'full' and x['channel_state'] != 'closed'):
            status = 'unknown'
        elif x['channel_state'] == 'closed':
            status = 'channel_closed'
        elif rule['status'] == 'none_defined':
            status = 'no_defined_window'
        elif rule['status'] == 'unknown' or start is None:
            status = 'unknown'
        else:
            end, open_throughout = window(outcomes, item, channel, start, read)
            status = 'pending' if read < end else 'matured_absent' if open_throughout else 'unknown'
        x['no_report_status'] = status
        if status == 'matured_absent':
            x['matured_under_rule_version'] = rule['rule_version']
            changed = sorted(d['decision_id'] for d in known(outcomes, 'ControlAction', read)
                             if item in {local(t) for t in d['targets']} and at(d['decided_at']) <= read
                             and any(e['channel_id'] == channel and e['effect'] == 'changed_meaning' for e in d['channel_effects']))
            if changed:
                x['read_under_change'] = {'kind': 'decision', 'decision_id': changed[0]}
    ic.seal(records)
    return records, outcomes


# ---------------------------------------------------------------------------------------------
# 2. Pairs.

def leaves(record, prefix=''):
    """Every field of a record as a path without list positions, with its value."""
    out = {}
    for k, v in record.items():
        path = f'{prefix}.{k}' if prefix else k
        rows = v if isinstance(v, list) else [v]
        if rows and all(isinstance(x, dict) for x in rows):
            for x in rows:
                for p, val in leaves(x, path).items():
                    out.setdefault(p, []).append(val)
        else:
            out.setdefault(path, []).append(v)
    return out


def differences(a, b):
    """Fields that differ between two histories (as 'Type.path'), and the record types only one of them has."""
    ia, ib = {r['record_id']: r for r in a}, {r['record_id']: r for r in b}
    fields = set()
    for rid in ia.keys() & ib.keys():
        la, lb = leaves(ia[rid]), leaves(ib[rid])
        for p in la.keys() | lb.keys():
            if la.get(p) != lb.get(p):
                fields.add(f"{ia[rid]['record_type']}.{p}")
    added = sorted(ib[r]['record_type'] for r in ib.keys() - ia.keys())
    removed = sorted(ia[r]['record_type'] for r in ia.keys() - ib.keys())
    return fields, added, removed


def load_pairs():
    return json.loads(PAIRS.read_text(encoding='utf-8'))


def other_history(pair, records, outcomes):
    r2 = ic.apply_patch(records, pair.get('investigation', {}))
    o2 = ic.apply_patch(outcomes, pair.get('outcome', {}))
    return rederive(r2, o2)


def withdrawn(records):
    return [r for r in records if r['record_id'] not in CLAIM_RECORDS]


def check_pairs(records, outcomes, schema, outcome_schema):
    rows = []
    assert accepted(records, outcomes, schema, outcome_schema) and conditions(records, outcomes) == [], 'the base history'
    assert rederive(*copy.deepcopy((records, outcomes))) == (records, outcomes), 'the base history holds its derived values'
    for pair in load_pairs()['pairs']:
        pid = pair['pair_id']
        r2, o2 = other_history(pair, records, outcomes)
        fi, ai, ri = differences(records, r2)
        fo, ao, ro = differences(outcomes, o2)
        changed, own = fi | fo, set(pair['fields'])
        extra = changed - own - set(pair.get('with', [])) - set(DERIVED) - {DIGEST_FOLLOWS}
        assert not extra, (pid, 'differs in more than its field', sorted(extra))
        assert own <= changed or pair.get('adds') or pair.get('removes'), (pid, 'does not change its field', sorted(own - changed))
        assert sorted(ai + ao) == sorted(pair.get('adds', [])) and sorted(ri + ro) == sorted(pair.get('removes', [])), (pid, ai + ao, ri + ro)
        broken = conditions(r2, o2)
        assert sorted(broken) == sorted([pair['condition']] + pair.get('also', [])), (pid, 'breaks', broken)
        assert not accepted(r2, o2, schema, outcome_schema), (pid, 'is accepted')
        rules = sorted({f[0] for f in ic.check_both(r2, o2, schema, outcome_schema)})
        assert rules == sorted(pair['rules']), (pid, 'rejected by', rules)
        rest = sorted({f[0] for f in ic.check_both(withdrawn(r2), o2, schema, outcome_schema)})
        assert rest == sorted(pair.get('invalid_without_claim', [])), (pid, 'with the claim withdrawn', rest)
        rows.append({'pair': pid, 'condition': pair['condition'], 'requirement': pair['requirement'],
                     'field': '; '.join(pair['fields']) or 'record: ' + ', '.join(pair.get('adds', []) + pair.get('removes', [])),
                     'in_the_other_history': pair['other_history'],
                     'rejected_by': ', '.join(rules) or 'no released item',
                     'passes_with_claim_withdrawn': 'yes' if not rest else 'no: ' + ', '.join(rest),
                     'alike_under_summary_design': '', 'alike_under_practice_design': ''})
    return rows


# ---------------------------------------------------------------------------------------------
# 3. Census of the base history's fields.

class Traced(dict):
    """A record that notes which of its fields are read."""
    def __init__(self, data, label, log):
        super().__init__()
        self._label, self._log = label, log
        for k, v in data.items():
            dict.__setitem__(self, k, wrap(v, f'{label}.{k}', log))

    def _note(self, k):
        self._log.add(f'{self._label}.{k}')

    def __getitem__(self, k):
        self._note(k)
        return dict.__getitem__(self, k)

    def get(self, k, default=None):
        self._note(k)
        return dict.get(self, k, default)

    def __contains__(self, k):
        self._note(k)
        return dict.__contains__(self, k)

    def _all(self):
        for k in dict.keys(self):
            self._note(k)

    def items(self):
        self._all()
        return dict.items(self)

    def values(self):
        self._all()
        return dict.values(self)

    def keys(self):
        self._all()
        return dict.keys(self)

    def __iter__(self):
        self._all()
        return dict.__iter__(self)

    def __eq__(self, other):
        self._all()
        return dict.__eq__(self, other)

    __hash__ = None


def wrap(v, label, log):
    if isinstance(v, dict):
        return Traced(v, label, log)
    if isinstance(v, list):
        return [wrap(x, label, log) for x in v]
    return v


def fields_read(records, outcomes, schema, outcome_schema):
    """The fields of the base history that the 29 rules read, with the schema check set aside."""
    log = set()
    r2 = [Traced(r, r['record_type'], log) for r in records]
    o2 = [Traced(r, r['record_type'], log) for r in outcomes]
    keep = oc.validate, ic.validate, json.dumps
    real_dumps = json.dumps

    def dumps(obj, *a, **k):   # the C encoder walks a dict without its methods, so note the fields first
        def walk(x):
            if isinstance(x, Traced):
                x._all()
                for v in dict.values(x):
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(obj)
        return real_dumps(obj, *a, **k)
    oc.validate = ic.validate = lambda *a, **k: []
    json.dumps = dumps
    try:
        assert not ic.check_both(r2, o2, schema, outcome_schema)
    finally:
        oc.validate, ic.validate, json.dumps = keep
    return log


def check_census(records, outcomes, schema, outcome_schema):
    spec = load_pairs()
    every = set()
    for r in records + outcomes:
        every |= {f"{r['record_type']}.{p}" for p in leaves(r)}
    paired = {f for p in spec['pairs'] for f in p['fields']}   # a field that only moves with another is classed below
    classes = {'has a pair': paired & every, 'derived by a rule': set(DERIVED) & every,
               'identifier or reference': set(spec['census']['identifier_or_reference']),
               'read, no single change breaks a condition': set(spec['census']['read_no_pair']),
               'not read by any rule': set(spec['census']['not_read'])}
    seen = set()
    for name, members in classes.items():
        assert members <= every, (name, 'names a field the base history lacks', sorted(members - every))
        assert not members & seen, (name, 'repeats a field', sorted(members & seen))
        seen |= members
    assert seen == every, ('fields left unclassed', sorted(every - seen))
    read = fields_read(records, outcomes, schema, outcome_schema)
    assert not classes['not read by any rule'] & read, sorted(classes['not read by any rule'] & read)
    unread = every - read - classes['not read by any rule']
    assert not unread, ('classed as read, but no rule reads it', sorted(unread))
    return {name: len(members) for name, members in classes.items()}, every, classes


# ---------------------------------------------------------------------------------------------
# 4. Smaller designs.

SUMMARY_KEEPS = {   # a record of conclusions: the query's status, the reading's statuses and a released flag
    'QueryRun': {'statuses', 'returned'},
    'ChannelStatusReading': {'item.item_type', 'item.item_id', 'channel_id', 'report_presence', 'channel_state', 'no_report_status'},
    'DraftOutput': {'claims.claim_id', 'claims.claim_text', 'claims.entities.tenant', 'claims.entities.namespace', 'claims.entities.id',
                    'claims.outcome_use', 'claims.query_runs', 'claims.outcome_readings'},
    'ReleaseDecision': {'draft_id', 'decision'},
    'ReleasedItem': {'release_id', 'draft_id', 'claim_id'},
}
PRACTICE_KEEPS = {   # documented practice as manuscript Section 2.4 reads it, read generously
    'LabelEvent': None,   # a report joined to its payment: the whole record
    'ControlAction': {'decision_id', 'decision_kind', 'targets.item_type', 'targets.item_id', 'decided_at'},   # blocked payments listed apart
    'QueryRun': {'case_id', 'requested_by', 'issued_at', 'as_of', 'requested_entities.tenant', 'requested_entities.namespace',
                 'requested_entities.id', 'requested_interval.from', 'requested_interval.to', 'sources.source_id', 'returned'},
    'Observation': None,
    'Actor': None,
    'DraftOutput': {'case_id', 'agent', 'created_at', 'claims.claim_id', 'claims.claim_text', 'claims.entities.tenant',
                    'claims.entities.namespace', 'claims.entities.id', 'claims.interval.from', 'claims.interval.to', 'claims.confidence'},
}


def project(history, keeps):
    out = []
    for r in history:
        if r['record_type'] not in keeps:
            continue
        fields = keeps[r['record_type']]
        kept = {p: v for p, v in leaves(r).items() if fields is None or p in fields}
        out.append((r['record_type'], r['record_id'], json.dumps(kept, sort_keys=True)))
    return sorted(out)


def check_designs(records, outcomes, rows):
    counts = {}
    for name, keeps, column in (('summary', SUMMARY_KEEPS, 'alike_under_summary_design'),
                                ('practice', PRACTICE_KEEPS, 'alike_under_practice_design')):
        alike = 0
        for pair, row in zip(load_pairs()['pairs'], rows):
            r2, o2 = other_history(pair, records, outcomes)
            same = project(records + outcomes, keeps) == project(r2 + o2, keeps)
            row[column] = 'yes' if same else 'no'
            alike += same
        counts[name] = alike
    return counts


# ---------------------------------------------------------------------------------------------
# 5. Search.

DAY = 86400
SHIFTS = (-200 * DAY, -45 * DAY, -12 * DAY, -1 * DAY, -1, 1, DAY, 12 * DAY, 45 * DAY, 200 * DAY)


def shifted(value, seconds):
    from datetime import datetime, timedelta, timezone
    moment = datetime.fromisoformat(value.replace('Z', '+00:00')) + timedelta(seconds=seconds)
    return moment.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def times(record, path=()):
    """Every (path, value) in a record whose value is a timestamp."""
    for k, v in record.items():
        if isinstance(v, dict):
            yield from times(v, path + (k,))
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, dict):
                    yield from times(x, path + (k, i))
        elif isinstance(v, str) and len(v) >= 20 and v[4] == '-' and v[10] == 'T' and oc.DATE_TIME.match(v):
            yield path + (k,), v


def put(record, path, value):
    for k in path[:-1]:
        record = record[k]
    record[path[-1]] = value


def extra_records(rng, n):
    """One added outcome record about PA-3 and the chargeback channel, at a random time."""
    day = lambda: shifted('2026-02-01T00:00:00Z', rng.randrange(0, 200) * DAY + rng.choice((0, 3600)))
    item = {'item_type': 'payment_attempt', 'item_id': 'PA-3', 'scope': {'tenant': 'T1', 'environment': 'synthetic'}}
    choice = rng.randrange(6)
    if choice == 0:   # a transition in any state, perhaps with an end, perhaps correcting T-4
        start = day()
        t = {'record_type': 'ChannelStateTransition', 'record_id': f'T-G{n}', 'item': item, 'channel_id': 'CH-CB-FRAUD',
             'state': rng.choice(('open', 'reopened_or_extended', 'delayed_or_not_opened', 'unknown')), 'effective_from': start,
             'cause': {'kind': 'rule_event', 'source': 'generated', 'rule_version': 'SYN-CB-1'},
             'clock_start': {'status': 'exact', 'value': '2026-02-04T00:00:00Z'}, 'learned_at': shifted(start, rng.choice((0, 3600, 40 * DAY)))}
        if rng.random() < 0.6:
            t['effective_to'] = shifted(start, rng.randrange(1, 60) * DAY)
        if rng.random() < 0.2:
            t['corrects'] = 'T-4'
            t['learned_at'] = shifted('2026-02-04T01:00:00Z', rng.randrange(1, 200) * DAY)
        return [t]
    if choice == 1:   # a decision with an effect on the channel, and the transition OR-06 asks for
        made = day()
        effect = rng.choice(('closed', 'delayed', 'changed_meaning', 'unknown', 'none'))
        e = {'channel_id': 'CH-CB-FRAUD', 'effect': effect}
        if effect == 'delayed':
            e['expected_clock_start'] = {'status': 'exact', 'value': shifted(made, 5 * DAY)}
        if effect == 'changed_meaning':
            e['meaning_change'] = 'generated'
        known_late = rng.choice((0, 0, 30 * DAY))
        d = {'record_type': 'ControlAction', 'record_id': f'D-G{n}-rec', 'decision_id': f'D-G{n}', 'decision_kind': 'other',
             'targets': [item], 'decided_at': made, 'learned_at': shifted(made, known_late), 'authority': 'generated',
             'rule_or_model_version': 'generated', 'channel_effects': [e]}
        out = [d]
        state = {'closed': 'closed', 'delayed': 'delayed_or_not_opened'}.get(effect)
        if state:
            out.append({'record_type': 'ChannelStateTransition', 'record_id': f'T-D{n}', 'item': item, 'channel_id': 'CH-CB-FRAUD',
                        'state': state, 'effective_from': made, 'cause': {'kind': 'decision', 'decision_id': f'D-G{n}'},
                        'clock_start': {'status': 'unknown', 'reason': 'generated'},
                        'learned_at': shifted(made, rng.choice((0, 0, 60 * DAY, 250 * DAY)))})
        return out
    if choice == 2:   # a report on the item, with its link to the decision on it
        arrived = day()
        return [{'record_type': 'LabelEvent', 'record_id': f'LE-G{n}', 'report_id': f'R-G{n}', 'revision_kind': 'initial',
                 'report_type': 'dispute', 'source': 'generated', 'reason': 'fraud', 'channel_id': 'CH-CB-FRAUD', 'item': item,
                 'attribution': {'basis': 'generated', 'verified': True},
                 'amount': {'status': 'known', 'value_minor': 100, 'currency': 'USD'},
                 'occurred_at': {'status': 'unknown', 'reason': 'generated'}, 'reported_at': {'status': 'unknown', 'reason': 'generated'},
                 'arrived_at': arrived, 'learned_at': shifted(arrived, rng.choice((0, 300, 20 * DAY))), 'status': 'filed',
                 'adjudicated': 'not_applicable', 'truth_assessment_ids': []},
                {'record_type': 'LabelEventDecisionLink', 'record_id': f'K-G{n}', 'report_id': f'R-G{n}', 'decision_id': 'D-4',
                 'role': 'decision_on_reported_item', 'basis': 'same payment attempt', 'verified': True, 'learned_at': arrived},
                {'record_type': 'ItemAttribution', 'record_id': f'IA-G{n}', 'item': item, 'merchant_account': 'ACC-1',
                 'platform_account': 'PLAT-1', 'acquirer': {'status': 'known', 'value': 'AQ-1'},
                 'descriptor_static': {'status': 'known', 'value': 'SYNSHOP'}, 'basis': 'platform ledger', 'verified': True,
                 'effective_from': '2026-02-03T09:00:01Z', 'learned_at': '2026-02-03T09:00:01Z'}]
    if choice == 3:   # another version of the channel's rule, perhaps correcting the first
        v = {'record_type': 'OutcomeChannel', 'record_id': f'CH-G{n}', 'channel_id': 'CH-CB-FRAUD', 'name': 'generated', 'rail': 'card',
             'clock_start_event': 'generated',
             'reporting_window': rng.choice(({'status': 'defined', 'days': rng.choice((60, 120, 150, 540)), 'source': 'generated', 'rule_version': 'SYN-CB-2'},
                                             {'status': 'none_defined'}, {'status': 'unknown', 'reason': 'generated'})),
             'window_depends_on': [], 'adjudicates_truth': 'yes', 'learned_at': day()}
        if rng.random() < 0.8:
            v['corrects'] = 'CH-CB-FRAUD-v1'
        return [v]
    if choice == 4:   # a second reading for the claim to cite as well or instead
        return [{'record_type': 'ChannelStatusReading', 'record_id': f'RD-G{n}', 'item': item, 'channel_id': 'CH-CB-FRAUD',
                 'read_time': day(), 'report_presence': 'none_arrived', 'channel_state': 'open',
                 'query_access': rng.choice(('full', 'full', 'partial')), 'no_report_status': 'pending',
                 'clock_start': rng.choice(({'status': 'exact', 'value': '2026-02-04T00:00:00Z'},
                                            {'status': 'exact', 'value': shifted('2026-02-04T00:00:00Z', rng.randrange(-30, 60) * DAY)},
                                            {'status': 'interval', 'earliest': '2026-02-04T00:00:00Z', 'latest': '2026-02-09T00:00:00Z'}))}]
    return []


def generated(records, outcomes, pairs, rng, n):
    """The base history under a few random changes, with derived fields recomputed nine times in ten."""
    r2, o2 = copy.deepcopy(records), copy.deepcopy(outcomes)
    for pair in rng.sample(pairs, rng.choice((0, 0, 1, 1, 2))):
        try:
            r2 = ic.apply_patch(r2, pair.get('investigation', {}))
            o2 = ic.apply_patch(o2, pair.get('outcome', {}))
        except KeyError:
            pass
    for _ in range(rng.choice((0, 1, 1, 2, 3))):
        o2 += extra_records(rng, f'{n}-{len(o2)}')
    for history in (r2, o2):
        for r in history:
            for path, value in list(times(r)):
                if rng.random() < 0.06:
                    put(r, path, shifted(value, rng.choice(SHIFTS)))
    d, c = find_claim(r2)
    if c is not None:
        spare = [r['record_id'] for r in o2 if r['record_type'] == 'ChannelStatusReading' and r['record_id'] != 'RD-3']
        if spare and rng.random() < 0.5:
            c['outcome_readings'] = rng.choice(([spare[0]], ['RD-3', spare[0]]))
    if rng.random() < 0.9:
        try:
            rederive(r2, o2)
        except Exception:   # a generated history too malformed to derive from is still a history to check
            pass
    return r2, o2


def search(records, outcomes, schema, outcome_schema, n, seed=20261231):
    rng = random.Random(seed)
    pairs = load_pairs()['pairs']
    tally = {'generated': n, 'accepted': 0, 'rejected_breaking_a_condition': 0, 'rejected_meeting_all_ten': 0, 'accepted_breaking_a_condition': 0}
    wrong = []
    for i in range(n):
        r2, o2 = generated(records, outcomes, pairs, rng, i)
        if find_claim(r2)[1] is None:
            continue
        ok = accepted(r2, o2, schema, outcome_schema)
        try:
            broken = conditions(r2, o2)
        except Exception as e:   # the statement must be readable on any history the checkers accept
            broken = [f'error {type(e).__name__}']
            if not ok:
                tally['rejected_breaking_a_condition'] += 1
                continue
        if ok and broken:
            tally['accepted_breaking_a_condition'] += 1
            wrong.append((i, broken, r2, o2))
        elif ok:
            tally['accepted'] += 1
        elif broken:
            tally['rejected_breaking_a_condition'] += 1
        else:
            tally['rejected_meeting_all_ten'] += 1
    return tally, wrong


def run(n=10000, write=False):
    schema, outcome_schema = schemas()
    records, outcomes = base()
    rows = check_pairs(records, outcomes, schema, outcome_schema)
    census, every, classes = check_census(records, outcomes, schema, outcome_schema)
    designs = check_designs(records, outcomes, rows)
    tally, wrong = search(records, outcomes, schema, outcome_schema, n)
    assert not wrong, ('accepted, yet a condition of the statement fails', [(i, b) for i, b, _, _ in wrong][:5])
    text = io.StringIO()
    out = csv.DictWriter(text, fieldnames=list(rows[0]), lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
    if write:
        TABLE.write_text(text.getvalue(), encoding='utf-8')
    else:
        assert TABLE.read_text(encoding='utf-8') == text.getvalue(), f'{TABLE.name} is out of date: run with --write'
    by_condition = {}
    for row in rows:
        by_condition[row['condition']] = by_condition.get(row['condition'], 0) + 1
    return {'base_records': len(records) + len(outcomes), 'fields': len(every), 'pairs': len(rows),
            'pairs_by_condition': by_condition, 'census': census,
            'pairs_alike_under_summary_design': designs['summary'], 'pairs_alike_under_practice_design': designs['practice'],
            'search': tally}


def score_cases(path, out=None):
    """Round 4: apply each tester's case to the joint history and say what the frozen checkers and the statement do.
    A case is a patch to either store, as in round 3. This decides nothing: a case the checkers accept while a
    condition fails, or whose tester says the negative is false though all ten hold, goes to a ruling."""
    schema, outcome_schema = schemas()
    records, outcomes, _ = ic.joint_history()
    text = Path(path).read_text(encoding='utf-8')
    cases = json.loads(text[text.index('['):text.rindex(']') + 1])
    lines = ['| Case | Kind | Tester expects | Tester says fails | Rules that report | Released negative accepted | Conditions that fail | For a ruling |',
             '|---|---|---|---|---|---|---|---|']
    for case in cases:
        cid, kind, expect = case.get('case_id', '?'), case.get('kind', '?'), f"{case.get('expect', '?')} | {case.get('fails', '')}"
        if kind == 'design':
            lines.append(f"| {cid} | design | | {case.get('field', '?')} | | | | yes: ruled by argument, no history to run |")
            continue
        try:
            r2 = ic.seal(ic.apply_patch(records, case.get('investigation', {})))
            o2 = ic.apply_patch(outcomes, case.get('outcome', {}))
        except Exception as e:
            lines.append(f'| {cid} | {kind} | {expect} | malformed: {type(e).__name__} | | | not a test |')
            continue
        try:
            rules = sorted({f[0] for f in ic.check_both(r2, o2, schema, outcome_schema)})
        except Exception as e:
            lines.append(f'| {cid} | {kind} | {expect} | checker error: {type(e).__name__} | | | yes: a fault in the checker |')
            continue
        negatives = [(d['record_id'], c['claim_id']) for d in r2 if d.get('record_type') == 'DraftOutput'
                     for c in d.get('claims', []) if c.get('outcome_use') == 'negative']
        took, failed = [], set()
        for did, clid in negatives:
            if accepted(r2, o2, schema, outcome_schema, did, clid):
                took.append(f'{did}/{clid}')
                try:
                    failed |= set(conditions(r2, o2, did, clid))
                except Exception as e:
                    failed.add(f'statement unreadable ({type(e).__name__})')
        wants = case.get('expect')
        ruling = ('yes: accepted while a condition fails' if took and failed
                  else 'yes: the tester says the negative should not stand though all ten hold' if took and wants == 'reject'
                  else 'yes: the tester says this is a sound negative' if not took and wants == 'accept' else 'no')
        lines.append(f"| {cid} | {kind} | {expect} | {', '.join(rules) or 'none'} | {', '.join(took) or 'no'} | "
                     f"{', '.join(sorted(failed)) or ('none' if took else '')} | {ruling} |")
    table = '\n'.join(lines) + '\n'
    if out:
        Path(out).write_text(table, encoding='utf-8')
    return table


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--cases' in args:
        i = args.index('--cases')
        print(score_cases(args[i + 1], args[i + 2] if len(args) > i + 2 else None))
        sys.exit(0)
    n = int(args[args.index('--search') + 1]) if '--search' in args else 10000
    print(json.dumps(run(n, write='--write' in args)))
