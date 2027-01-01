#!/usr/bin/env python3
"""Check outcome records against the field-level schema and rules OR-01 to OR-14 (Supplement S4.2).

Usage:
  python3 tools/outcome_conformance.py              run the conformance cases
  python3 tools/outcome_conformance.py FILE.json    check a file of the form {"records": [...]}

Standard library only. The schema validator supports the JSON Schema keywords the schema uses:
$ref, oneOf, const, enum, type, required, properties, additionalProperties, items, minItems,
minLength, pattern, minimum and format date-time. A schema and passing synthetic cases do not
establish operational effectiveness.
"""
import copy
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / 'SUPPLEMENT' / 'S4_OUTCOME_RECORDS'
SCHEMA = HERE / 'outcome_records.schema.json'
VALID = HERE / 'conformance_valid.json'
INVALID = HERE / 'conformance_invalid.json'
DATE_TIME = re.compile(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2})$')
OPEN_STATES = {'open', 'reopened_or_extended'}


def ts(value):
    """A datetime, for arithmetic outside the rules. It drops digits past microseconds, so no rule compares with it."""
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def exact_instant(value):
    """UTC sort key for validated aware timestamps; retain all fractional digits. Every rule compares times with it.

    The normalized fractional digit string sorts in chronological order.
    """
    match = re.search(r'\.(\d+)', value)
    fraction = match.group(1).rstrip('0') if match else ''
    whole = value[:match.start()] + value[match.end():] if match else value
    parsed = datetime.fromisoformat(whole.replace('Z', '+00:00'))
    offset = parsed.utcoffset()
    if offset is None:
        raise ValueError('timestamp must include a UTC offset')
    seconds = ((parsed.toordinal() - 719163) * 86400
               + parsed.hour * 3600 + parsed.minute * 60 + parsed.second
               - (offset.days * 86400 + offset.seconds))
    return seconds, fraction


def json_type(value):
    if isinstance(value, bool): return 'boolean'
    if isinstance(value, int): return 'integer'
    if isinstance(value, float): return 'number'
    if isinstance(value, str): return 'string'
    if isinstance(value, list): return 'array'
    if isinstance(value, dict): return 'object'
    return 'null'


def validate(inst, schema, root, path='$'):
    """Return schema errors for inst; empty when valid."""
    if '$ref' in schema:
        name = schema['$ref'].split('/')[-1]
        return validate(inst, root['$defs'][name], root, path)
    errors = []
    if 'oneOf' in schema:
        matches = sum(1 for s in schema['oneOf'] if not validate(inst, s, root, path))
        if matches != 1:
            errors.append(f'{path}: matches {matches} alternatives, expected exactly one')
        return errors
    if 'const' in schema and inst != schema['const']:
        return [f'{path}: expected {schema["const"]!r}']
    if 'enum' in schema and inst not in schema['enum']:
        return [f'{path}: {inst!r} not in {schema["enum"]}']
    if 'type' in schema:
        actual = json_type(inst)
        if actual != schema['type'] and not (schema['type'] == 'number' and actual == 'integer'):
            return [f'{path}: expected {schema["type"]}, found {actual}']
    if isinstance(inst, dict):
        for key in schema.get('required', []):
            if key not in inst:
                errors.append(f'{path}: missing {key}')
        props = schema.get('properties', {})
        for key, value in inst.items():
            if key in props:
                errors += validate(value, props[key], root, f'{path}.{key}')
            elif schema.get('additionalProperties') is False:
                errors.append(f'{path}: unexpected field {key}')
    if isinstance(inst, list):
        if len(inst) < schema.get('minItems', 0):
            errors.append(f'{path}: fewer than {schema["minItems"]} items')
        if 'items' in schema:
            for i, value in enumerate(inst):
                errors += validate(value, schema['items'], root, f'{path}[{i}]')
    if isinstance(inst, str):
        if len(inst) < schema.get('minLength', 0):
            errors.append(f'{path}: empty')
        if 'pattern' in schema and not re.search(schema['pattern'], inst):
            errors.append(f'{path}: does not match {schema["pattern"]}')
        if schema.get('format') == 'date-time':
            try:
                if not DATE_TIME.match(inst):
                    raise ValueError('invalid date-time format')
                ts(inst)
            except Exception:
                errors.append(f'{path}: not an RFC 3339 date-time')
    if isinstance(inst, int) and not isinstance(inst, bool) and inst < schema.get('minimum', inst):
        errors.append(f'{path}: below minimum')
    return errors


def bounds(estimate):
    """(earliest, latest) exact instants of a time estimate, or (None, None) when unknown."""
    if estimate['status'] == 'exact':
        t = exact_instant(estimate['value']); return t, t
    if estimate['status'] == 'interval':
        return exact_instant(estimate['earliest']), exact_instant(estimate['latest'])
    return None, None


def key(item):
    return (item['item_type'], item['item_id'])


def known_at(records, record_type, at):
    """Records of one type the system knew at an instant: learned by then, and not corrected by a record learned by
    then. A later correction does not change what was known earlier, and file order plays no part."""
    superseded = {r['corrects'] for r in records if 'corrects' in r and 'learned_at' in r
                  and exact_instant(r['learned_at']) <= at}
    return [r for r in records if r['record_type'] == record_type and r['record_id'] not in superseded
            and exact_instant(r['learned_at']) <= at]


def known_transitions(records, transitions, item, channel, at, time_key=exact_instant):
    """Return the item's channel transitions known at the reading, before later corrections."""
    superseded = {r['corrects'] for r in records if 'corrects' in r and time_key(r['learned_at']) <= at}
    return [t for t in transitions if t['record_id'] not in superseded and key(t['item']) == item
            and t['channel_id'] == channel and time_key(t['learned_at']) <= at]


NO_END = (float('inf'), '')   # later than every instant


def effective_window_end(start, days, transitions):
    """Apply all known extensions without shortening the nominal reporting window. Exact instants in and out.
    A reopening or extension that gives no end leaves the window open: the result is NO_END."""
    end = (start[0] + 86400 * days, start[1])
    for t in transitions:
        if t['state'] == 'reopened_or_extended':
            end = max(end, exact_instant(t['effective_to']) if 'effective_to' in t else NO_END)
    return end


def open_throughout(transitions, start, end):
    """Open throughout: every transition that touches the window is open, and together they cover it from the
    clock start to its end with no gap. A gap is a period of unknown state."""
    covering = [t for t in transitions if exact_instant(t['effective_from']) < end
                and ('effective_to' not in t or exact_instant(t['effective_to']) > start)]
    reach = start
    for t in sorted(covering, key=lambda t: exact_instant(t['effective_from'])):
        if exact_instant(t['effective_from']) > reach:
            break
        reach = max(reach, exact_instant(t['effective_to'])) if 'effective_to' in t else end
    return reach >= end and all(t['state'] in OPEN_STATES for t in covering)



def latest_effects(rows, effect):
    if not rows:
        return (), ()
    timed = [(exact_instant(t['effective_from']), t) for t in rows]
    newest = max(when for when, _ in timed)
    group = [t for when, t in timed if when == newest]
    return tuple(sorted({effect(t) for t in group})), tuple(sorted(t['record_id'] for t in group))

def changed_meaning(records, item, channel, at):
    """Decisions made and known by an instant that changed a channel's meaning for an item."""
    return {d['decision_id'] for d in known_at(records, 'ControlAction', at)
            if item in {key(x) for x in d['targets']} and exact_instant(d['decided_at']) <= at
            and any(e['channel_id'] == channel and e['effect'] == 'changed_meaning' for e in d['channel_effects'])}


def check(records, schema):
    """Return a sorted list of (rule, record_id, message) findings. Rules compare exact instants."""
    findings = []
    add = lambda rule, rid, msg: findings.append((rule, rid, msg))
    for r in records:
        for e in validate(r, schema, schema):
            add('SCHEMA', r.get('record_id', '?'), e)
    if findings:
        return sorted(findings)

    by_type = {}
    for r in records:
        by_type.setdefault(r['record_type'], []).append(r)
    seen = {}
    for r in records:  # OR-01 an identifier is used once (an edit under the same identifier is not detectable here)
        if r['record_id'] in seen:
            add('OR-01', r['record_id'], 'record identifier used twice; a change must be a new record')
        seen[r['record_id']] = r
    corrected = {r['corrects'] for r in records if 'corrects' in r}
    channels = {c['channel_id'] for c in by_type.get('OutcomeChannel', [])}
    decisions = {}
    for d in sorted(by_type.get('ControlAction', []), key=lambda r: r['record_id']):  # OR-06 a decision has one live record
        if d['record_id'] in corrected:
            continue
        if d['decision_id'] in decisions:   # the later rules read the first by identifier, whatever the file order
            add('OR-06', d['record_id'], 'a decision has more than one live record')
        decisions.setdefault(d['decision_id'], d)
    labels = by_type.get('LabelEvent', [])
    reports = {}
    for le in labels:
        reports.setdefault(le['report_id'], []).append(le)
    learned = lambda r: exact_instant(r['learned_at']) if 'learned_at' in r else exact_instant(r['read_time'])

    for r in records:  # OR-02 corrections and revisions point back to an earlier record
        ref = r.get('corrects') or r.get('revision_of')
        if r['record_type'] == 'LabelEvent' and (r['revision_kind'] == 'initial') == ('revision_of' in r):
            add('OR-02', r['record_id'], 'an initial report has no revision_of; every revision has one')
        if ref:
            prior = seen.get(ref)
            if (prior is None or prior['record_type'] != r['record_type'] or learned(prior) >= learned(r)
                    or (r['record_type'] == 'LabelEvent' and prior.get('report_id') != r['report_id'])
                    or (r['record_type'] == 'OutcomeChannel' and prior.get('channel_id') != r['channel_id'])):
                add('OR-02', r['record_id'], f'{ref} is not an earlier record of the same type, report and channel')
    for rid, les in reports.items():  # OR-02 one report, one initial record, one item (a report spanning payments is not yet specified)
        if len({le['record_id'] for le in les if le['revision_kind'] == 'initial'}) > 1 or len({json.dumps(le['item'], sort_keys=True) for le in les}) > 1:
            add('OR-02', rid, 'a report has more than one initial record or names more than one item')

    for r in records:  # OR-03 references resolve
        if 'channel_id' in r and r['record_type'] != 'OutcomeChannel' and r['channel_id'] not in channels:
            add('OR-03', r['record_id'], f'unknown channel {r["channel_id"]}')
        for eff in r.get('channel_effects', []):
            if eff['channel_id'] not in channels:
                add('OR-03', r['record_id'], f'unknown channel {eff["channel_id"]}')
        cause = r.get('cause') or r.get('read_under_change') or {}
        if cause.get('kind') == 'decision' and cause['decision_id'] not in decisions:
            add('OR-03', r['record_id'], f'unknown decision {cause["decision_id"]}')
        if r['record_type'] == 'LabelEventDecisionLink':
            if r['decision_id'] not in decisions:
                add('OR-03', r['record_id'], f'unknown decision {r["decision_id"]}')
            if r['report_id'] not in reports:
                add('OR-03', r['record_id'], f'unknown report {r["report_id"]}')

    for le in labels:  # OR-04 occurred <= reported <= arrived <= learned, where known
        occ_lo, _ = bounds(le['occurred_at'])
        rep_lo, rep_hi = bounds(le['reported_at'])
        arr, lrn = exact_instant(le['arrived_at']), exact_instant(le['learned_at'])
        if (occ_lo and rep_hi and occ_lo > rep_hi) or (rep_lo and rep_lo > arr) or arr > lrn:
            add('OR-04', le['record_id'], 'report times out of order')
        if le['status'] in ('won', 'lost') and le['adjudicated'] == 'not_applicable':  # OR-05
            add('OR-05', le['record_id'], 'a won or lost status must state whether it followed adjudication')

    transitions = by_type.get('ChannelStateTransition', [])
    live = [t for t in transitions if t['record_id'] not in corrected]
    for d in decisions.values():  # OR-06 channel effects are complete
        chans = [e['channel_id'] for e in d['channel_effects']]
        if len(chans) != len(set(chans)):
            add('OR-06', d['record_id'], 'a channel appears more than once')
        for e in d['channel_effects']:
            if e['effect'] == 'delayed' and 'expected_clock_start' not in e:
                add('OR-06', d['record_id'], 'a delayed effect needs expected_clock_start')
            if e['effect'] == 'changed_meaning' and 'meaning_change' not in e:
                add('OR-06', d['record_id'], 'a changed-meaning effect needs meaning_change')
            # A closure or delay the decision records shows in each target's channel state from the decision on.
            # OR-07 holds the transition to its cause.
            need = {'closed': 'closed', 'delayed': 'delayed_or_not_opened'}.get(e['effect'])
            for x in d['targets'] if need else []:
                if not any(key(t['item']) == key(x) and t['channel_id'] == e['channel_id'] and t['state'] == need
                           and exact_instant(t['effective_from']) >= exact_instant(d['decided_at']) for t in live):
                    add('OR-06', d['record_id'], f'records the effect {e["effect"]} on {e["channel_id"]}, but no live '
                                                 f'transition puts {x["item_id"]} in that state from the decision on')

    for t in transitions:  # OR-07 the cause matches the state
        c = t['cause']
        if 'effective_to' in t and exact_instant(t['effective_to']) <= exact_instant(t['effective_from']):
            add('OR-07', t['record_id'], 'effective interval ends before it starts')
        if t['state'] == 'closed' and c['kind'] != 'decision':
            add('OR-07', t['record_id'], 'a permanent closure must cite the decision that caused it')
        if t['state'] == 'reopened_or_extended' and c['kind'] != 'rule_event':
            add('OR-07', t['record_id'], 'a reopening or extension must cite the rule event that caused it')
        if c['kind'] == 'decision' and c['decision_id'] in decisions:
            d = decisions[c['decision_id']]
            effect = {e['channel_id']: e['effect'] for e in d['channel_effects']}.get(t['channel_id'])
            need = {'closed': 'closed', 'delayed_or_not_opened': 'delayed'}.get(t['state'])
            if key(t['item']) not in {key(x) for x in d['targets']}:
                add('OR-07', t['record_id'], 'the item is not a target of the cited decision')
            if need and effect != need:
                add('OR-07', t['record_id'], f'cited decision records effect {effect!r} on this channel')
            if exact_instant(t['effective_from']) < exact_instant(d['decided_at']):
                add('OR-07', t['record_id'], 'transition takes effect before the decision')

    states, first_arrival = {}, {}
    for t in live:
        states.setdefault((key(t['item']), t['channel_id']), []).append(t)
    for le in labels:
        a = exact_instant(le['arrived_at'])
        first_arrival[le['report_id']] = min(a, first_arrival.get(le['report_id'], a))
    for le in labels:  # OR-08 no report arrives while a closure of its channel for that item is in force
        arr = first_arrival[le['report_id']]  # a revision is judged by when its report first arrived
        prior = [t for t in states.get((key(le['item']), le['channel_id']), []) if exact_instant(t['effective_from']) <= arr]
        effects, ids = latest_effects(prior, lambda t: 'closed' if t['state'] == 'closed'
                                     and ('effective_to' not in t or arr < exact_instant(t['effective_to'])) else 'not closed')
        if len(effects) > 1:
            add('OR-08', le['record_id'], 'ambiguous simultaneous transitions: ' + ', '.join(ids))
        elif effects == ('closed',):
            latest = [t for t in prior if t['record_id'] in ids]
            causes = ', '.join(sorted({t['cause'].get('decision_id', 'a closure without a decision') for t in latest}))
            add('OR-08', le['record_id'], f'channel closed for this item by {causes} before the report arrived; '
                'correct the item link or the closure')

    # A report's one item. OR-02 reports a report that names several, and the checks on its item are then skipped.
    report_item = {rid: key(les[0]['item']) for rid, les in reports.items() if len({key(le['item']) for le in les}) == 1}
    pairs = set()
    for k in by_type.get('LabelEventDecisionLink', []):  # OR-09 link roles are consistent
        if (k['report_id'], k['decision_id']) in pairs:
            add('OR-09', k['record_id'], 'duplicate link for the same report and decision')
        pairs.add((k['report_id'], k['decision_id']))
        d, item = decisions.get(k['decision_id']), report_item.get(k['report_id'])
        if not d or not item:
            continue
        targets = {key(x) for x in d['targets']}
        if k['role'] == 'decision_on_reported_item' and item not in targets:
            add('OR-09', k['record_id'], 'the reported item is not a target of the decision')
        if k['role'] == 'decision_on_earlier_related_attempt' and (
                item in targets or not any(x['item_type'] == 'payment_attempt' for x in d['targets'])):
            add('OR-09', k['record_id'], 'the decision must concern a different payment attempt')
        if k['role'] == 'decision_on_containing_entity' and not any(
                x['item_type'] in ('account', 'payout') for x in d['targets']):
            add('OR-09', k['record_id'], 'the decision must concern an account or payout')
        if k['role'] == 'other' and 'role_note' not in k:
            add('OR-09', k['record_id'], 'role other needs role_note')
    for rid, item in report_item.items():  # OR-09 every decision on the reported item made before the report arrived is linked
        for d in decisions.values():
            if item in {key(x) for x in d['targets']} and exact_instant(d['decided_at']) <= first_arrival[rid] \
                    and (rid, d['decision_id']) not in pairs:
                add('OR-09', d['record_id'], f'a decision on the reported item, made before report {rid} arrived, has no link to it')

    attributions = {}
    for ia in by_type.get('ItemAttribution', []):  # OR-13 each item is attributed once
        if ia['record_id'] not in corrected:
            attributions.setdefault(key(ia['item']), []).append(ia)
    for item, live_ia in attributions.items():
        for ia in sorted(live_ia, key=lambda r: r['record_id'])[1:]:
            add('OR-13', ia['record_id'], 'an item has more than one live attribution')
    for le in labels:
        if key(le['item']) not in attributions:
            add('OR-13', le['record_id'], 'a reported item has no attribution to its accounts')

    closed_accounts = {x['item_id']: d for d in decisions.values() if d['decision_kind'] == 'close_account'
                       for x in d['targets'] if x['item_type'] == 'account'}
    for el in by_type.get('EntityLink', []):  # OR-14 entity links do not overstate their basis
        if el['basis_kind'] == 'shared_attribute' and (el['verified'] or el['confidence'] == 'high'):
            add('OR-14', el['record_id'], 'a shared attribute alone cannot verify a link or give it high confidence')
        if 'effective_to' in el and exact_instant(el['effective_to']) <= exact_instant(el['effective_from']):
            add('OR-14', el['record_id'], 'effective interval ends before it starts')
        if el['link_type'] == 'suspected_successor_account':
            closure = closed_accounts.get(el['from']['entity_id'])
            if el['from']['entity_type'] != 'account' or closure is None or \
                    exact_instant(closure['learned_at']) > exact_instant(el['learned_at']):
                add('OR-14', el['record_id'], 'a successor link starts from an account with a recorded closure')

    def state_at(ts_list, when):
        active = [t for t in ts_list if exact_instant(t['effective_from']) <= when
                  and ('effective_to' not in t or when < exact_instant(t['effective_to']))]
        return latest_effects(active, lambda t: t['state'])

    for rd in by_type.get('ChannelStatusReading', []):
        item, ch = key(rd['item']), rd['channel_id']
        exact_read = exact_instant(rd['read_time'])
        known = known_transitions(records, transitions, item, ch, exact_read, exact_instant)
        effects, ids = state_at(known, exact_read)
        if len(effects) > 1:
            add('OR-10', rd['record_id'], 'ambiguous simultaneous transitions: ' + ', '.join(ids))
        elif rd['channel_state'] != (effects or ('unknown',))[0]:
            add('OR-10', rd['record_id'], f"state as of read time is {(effects or ('unknown',))[0]!r}")
        arrived = any(key(le['item']) == item and le['channel_id'] == ch
                      and exact_instant(le['learned_at']) <= exact_read
                      for le in labels)
        presence = rd['report_presence']  # OR-11 report presence and query access
        if presence == 'unavailable' and rd['query_access'] not in ('denied', 'unavailable'):
            add('OR-11', rd['record_id'], 'unavailable presence requires denied or unavailable access')
        if presence != 'unavailable' and (presence == 'present') != arrived:
            add('OR-11', rd['record_id'], 'presence does not match reports learned by read time')
        if ch not in channels:  # OR-12 no-report status
            continue
        # The channel version the system knew at the read. A correction learned later does not change this reading.
        versions = [c for c in known_at(records, 'OutcomeChannel', exact_read) if c['channel_id'] == ch]
        if len(versions) != 1:
            add('OR-12', rd['record_id'], f'{len(versions)} versions of channel {ch} were known at the read time; one is needed')
            continue
        window = versions[0]['reporting_window']
        cs_lo, cs_hi = bounds(rd['clock_start'])
        if presence == 'present':
            expected = 'not_applicable'
        elif presence == 'unavailable' or rd['query_access'] != 'full' and rd['channel_state'] != 'closed':
            expected = {'pending', 'unknown'}
        elif rd['channel_state'] == 'closed':
            expected = 'channel_closed'
        elif window['status'] == 'none_defined':
            expected = 'no_defined_window'
        elif window['status'] == 'unknown' or cs_lo is None or cs_lo != cs_hi:
            expected = 'unknown'
        else:
            end = effective_window_end(cs_lo, window['days'], known)
            if exact_read < end:
                expected = 'pending'
            else:
                open_all = open_throughout(known, cs_lo, end)
                expected = 'matured_absent' if open_all else 'unknown'
                if open_all and rd.get('matured_under_rule_version') != window['rule_version']:
                    add('OR-12', rd['record_id'], 'a matured absence records the rule version it matured under')
        ok = rd['no_report_status'] in expected if isinstance(expected, set) else rd['no_report_status'] == expected
        if not ok:
            add('OR-12', rd['record_id'], f'no-report status should be {expected!r}')
        changed = changed_meaning(records, item, ch, exact_read)
        if rd['no_report_status'] == 'matured_absent' and changed and \
                rd.get('read_under_change', {}).get('decision_id') not in changed:
            add('OR-12', rd['record_id'], 'a matured absence on a channel whose meaning a decision changed cites it')
        if rd['no_report_status'] != 'matured_absent' and 'matured_under_rule_version' in rd:
            add('OR-12', rd['record_id'], 'only a matured absence records a maturity rule version')
    return sorted(set(findings))


def apply_patch(records, case):
    out = copy.deepcopy(records)
    by_id = {r['record_id']: r for r in out}
    for rid, fields in case.get('remove_fields', {}).items():
        for f in fields:
            by_id[rid].pop(f)
    for rid, fields in case.get('set_fields', {}).items():
        by_id[rid].update(copy.deepcopy(fields))
    out = [r for r in out if r['record_id'] not in set(case.get('remove_records', []))]
    return out + copy.deepcopy(case.get('add_records', []))


def closure_after_report(valid):
    """A decision closing a reported item's channel after the report arrived, its transition, and a later revision."""
    le = next(r for r in valid if r['record_type'] == 'LabelEvent' and r['revision_kind'] == 'initial')
    last = max(ts(r[f]) for r in valid for f in ('learned_at', 'read_time') if f in r)
    when = (last + timedelta(days=1)).strftime('%Y-%m-%dT%H:%M:%SZ')
    after = (last + timedelta(days=2)).strftime('%Y-%m-%dT%H:%M:%SZ')
    rev = next(r for r in valid if r['record_type'] == 'LabelEvent' and r['report_id'] == le['report_id']
               and r['record_id'] != le['record_id'] and not any(x.get('revision_of') == r['record_id'] for x in valid))
    update = dict(copy.deepcopy(rev), record_id='LE-LATE', revision_of=rev['record_id'], arrived_at=after, learned_at=after,
                  reported_at={'status': 'exact', 'value': after})
    effects = [{'channel_id': le['channel_id'], 'effect': 'closed'}]
    return [update, {'record_type': 'ControlAction', 'record_id': 'CA-LATE', 'decision_id': 'D-LATE', 'decision_kind': 'other',
             'targets': [copy.deepcopy(le['item'])], 'decided_at': when, 'learned_at': when,
             'authority': 'business accepts the dispute (synthetic)', 'rule_or_model_version': 'SYN-1',
             'channel_effects': effects},
            {'record_type': 'ChannelStateTransition', 'record_id': 'T-LATE', 'item': copy.deepcopy(le['item']),
             'channel_id': le['channel_id'], 'state': 'closed', 'effective_from': when,
             'cause': {'kind': 'decision', 'decision_id': 'D-LATE'}, 'learned_at': when}]


def run_conformance():
    schema = json.loads(SCHEMA.read_text(encoding='utf-8'))
    valid = json.loads(VALID.read_text(encoding='utf-8'))['records']
    cases = json.loads(INVALID.read_text(encoding='utf-8'))['cases']
    base = check(valid, schema)
    assert not base, ('valid case fails', base)
    estimated = copy.deepcopy(valid)
    next(r for r in estimated if r['record_type'] == 'LabelEvent')['amount'] = {
        'status': 'estimated', 'value_minor': 4999, 'currency': 'USD', 'basis': 'order total; the report states no amount (synthetic)'}
    assert not check(estimated, schema), 'an estimated amount that names its basis is valid'
    rules = set()
    for case in cases:
        got = {f[0] for f in check(apply_patch(valid, case), schema)}
        assert got == {case['rule']}, (case['case_id'], case['rule'], sorted(got))
        assert check(apply_patch(valid, case)[::-1], schema) == check(apply_patch(valid, case), schema), ('record order matters', case['case_id'])
        rules.add(case['rule'])
    late = closure_after_report(valid)  # a closure after a report arrived leaves that report and its revisions valid
    assert not check(valid + late, schema), ('closure after a report fails', check(valid + late, schema))
    undecided = late[:2] + [dict(late[2], cause={'kind': 'rule_event', 'source': 'synthetic', 'rule_version': 'SYN-1'})]
    got = {f[0] for f in check(valid + undecided, schema)}
    assert got == {'OR-07'}, ('closure without a decision', sorted(got))
    early = min(r['arrived_at'] for r in valid if r['record_type'] == 'LabelEvent')
    before = (ts(early) - timedelta(days=1)).strftime('%Y-%m-%dT%H:%M:%SZ')
    undecided_early = [dict(late[2], cause=undecided[2]['cause'], effective_from=before, learned_at=before)]
    assert 'OR-08' in {f[0] for f in check(valid + undecided_early, schema)}, 'closure without a decision before a report'
    # A correction learned after every reading changes none of them, wherever it sits in the file.
    rule = next(r for r in valid if r['record_id'] == 'CH-CB-FRAUD-v1')
    later = dict(copy.deepcopy(rule), record_id='CH-CB-FRAUD-v2', corrects=rule['record_id'], learned_at='2026-08-07T00:00:00Z',
                 reporting_window=dict(rule['reporting_window'], days=180, rule_version='SYN-CB-2'))
    hold = next(r for r in valid if r['record_id'] == 'D-3-rec')
    restated = dict(copy.deepcopy(hold), record_id='D-3-rec-v2', corrects=hold['record_id'], learned_at='2026-08-07T00:00:00Z')
    for extra in ([later], [restated]):
        assert not check(valid + extra, schema) and not check(extra + valid, schema), ('order or a later correction matters', extra[0]['record_id'])
    expected_rules = {'SCHEMA'} | {f'OR-{n:02d}' for n in range(1, 15)}
    assert rules == expected_rules, ('rules without a failing case', sorted(expected_rules - rules))
    return {'valid_records': len(valid), 'invalid_cases': len(cases), 'rules_exercised': len(rules)}


if __name__ == '__main__':
    if len(sys.argv) > 1:
        schema = json.loads(SCHEMA.read_text(encoding='utf-8'))
        found = check(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))['records'], schema)
        for f in found:
            print(*f, sep='\t')
        sys.exit(1 if found else 0)
    print(json.dumps(run_conformance()))
