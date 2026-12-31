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
    """The exact instant as a sortable key, so every comparison keeps all the digits the schema accepts."""
    return exact_instant(value)


def moment(value):
    """A datetime, for the helpers that build whole-second fixture times."""
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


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
    """(earliest, latest) of a time estimate, or (None, None) when unknown."""
    if estimate['status'] == 'exact':
        t = ts(estimate['value']); return t, t
    if estimate['status'] == 'interval':
        return ts(estimate['earliest']), ts(estimate['latest'])
    return None, None


def key(item):
    return (item['item_type'], item['item_id'])


def known_versions(records, rows, at, time_key=ts):
    """Return the rows learned by a time and not corrected by a record learned by then, whatever the file order."""
    superseded = {r['corrects'] for r in records if 'corrects' in r and time_key(r['learned_at']) <= at}
    return [r for r in rows if r['record_id'] not in superseded and time_key(r['learned_at']) <= at]


def known_transitions(records, transitions, item, channel, at, time_key=ts):
    """Return the item's channel transitions known at the reading, before later corrections."""
    return [t for t in known_versions(records, transitions, at, time_key)
            if key(t['item']) == item and t['channel_id'] == channel]


def effective_window_end(start, days, transitions):
    """Apply all known extensions without shortening the nominal reporting window."""
    end = (start[0] + 86400 * days, start[1])
    for t in transitions:
        if t['state'] == 'reopened_or_extended' and 'effective_to' in t:
            end = max(end, ts(t['effective_to']))
    return end



def exact_instant(value):
    """UTC sort key for validated aware timestamps; retain all fractional digits.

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


def latest_effects(rows, effect):
    if not rows:
        return (), ()
    timed = [(exact_instant(t['effective_from']), t) for t in rows]
    newest = max(when for when, _ in timed)
    group = [t for when, t in timed if when == newest]
    return tuple(sorted({effect(t) for t in group})), tuple(sorted(t['record_id'] for t in group))

def check(records, schema):
    """Return a sorted list of (rule, record_id, message) findings."""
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
    superseded_now = {r['corrects'] for r in records if 'corrects' in r}
    channel_rows = by_type.get('OutcomeChannel', [])
    decision_rows = by_type.get('ControlAction', [])
    channels = {c['channel_id'] for c in channel_rows}
    decisions = {}  # the current view: each decision's uncorrected record, whatever the file order
    for d in decision_rows:
        if d['record_id'] in superseded_now:
            continue
        if d['decision_id'] in decisions:
            add('OR-01', d['decision_id'], 'a decision identifier has more than one uncorrected record')
        decisions[d['decision_id']] = d
    labels = by_type.get('LabelEvent', [])
    reports = {}
    for le in labels:
        reports.setdefault(le['report_id'], []).append(le)
    learned = lambda r: ts(r['learned_at']) if 'learned_at' in r else ts(r['read_time'])

    for r in records:  # OR-02 corrections and revisions point back to an earlier record
        ref = r.get('corrects') or r.get('revision_of')
        if r['record_type'] == 'LabelEvent' and (r['revision_kind'] == 'initial') == ('revision_of' in r):
            add('OR-02', r['record_id'], 'an initial report has no revision_of; every revision has one')
        if ref:
            prior = seen.get(ref)
            if (prior is None or prior['record_type'] != r['record_type'] or learned(prior) >= learned(r)
                    or (r['record_type'] == 'LabelEvent' and prior.get('report_id') != r['report_id'])):
                add('OR-02', r['record_id'], f'{ref} is not an earlier record of the same type and report')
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
        arr, lrn = ts(le['arrived_at']), ts(le['learned_at'])
        if (occ_lo and rep_hi and occ_lo > rep_hi) or (rep_lo and rep_lo > arr) or arr > lrn:
            add('OR-04', le['record_id'], 'report times out of order')
        if le['status'] in ('won', 'lost') and le['adjudicated'] == 'not_applicable':  # OR-05
            add('OR-05', le['record_id'], 'a won or lost status must state whether it followed adjudication')

    for d in decisions.values():  # OR-06 channel effects are complete
        chans = [e['channel_id'] for e in d['channel_effects']]
        if len(chans) != len(set(chans)):
            add('OR-06', d['record_id'], 'a channel appears more than once')
        for e in d['channel_effects']:
            if e['effect'] == 'delayed' and 'expected_clock_start' not in e:
                add('OR-06', d['record_id'], 'a delayed effect needs expected_clock_start')
            if e['effect'] == 'changed_meaning' and 'meaning_change' not in e:
                add('OR-06', d['record_id'], 'a changed-meaning effect needs meaning_change')

    transitions = by_type.get('ChannelStateTransition', [])
    for t in transitions:  # OR-07 the cause matches the state
        c = t['cause']
        if 'effective_to' in t and ts(t['effective_to']) <= ts(t['effective_from']):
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
            if ts(t['effective_from']) < ts(d['decided_at']):
                add('OR-07', t['record_id'], 'transition takes effect before the decision')

    corrected = {r['corrects'] for r in records if 'corrects' in r}
    live = [t for t in transitions if t['record_id'] not in corrected]
    states, first_arrival = {}, {}
    for t in live:
        states.setdefault((key(t['item']), t['channel_id']), []).append(t)
    for le in labels:
        a = exact_instant(le['arrived_at'])
        first_arrival[le['report_id']] = min(a, first_arrival.get(le['report_id'], a))
    closing = {(key(t['item']), t['channel_id'], t['cause'].get('decision_id')) for t in live if t['state'] == 'closed'}
    for d in decisions.values():  # OR-07 a closure a decision records has its transition, for each target
        for e in d['channel_effects']:
            for x in d['targets'] if e['effect'] == 'closed' else []:
                if (key(x), e['channel_id'], d['decision_id']) not in closing:
                    add('OR-07', d['record_id'], f"records a closure of {e['channel_id']} for {x['item_id']} "
                        'that no closing transition cites')
    for group in states.values():  # OR-07 after a permanent closure only a recorded reopening changes the state
        closures = [c for c in group if c['state'] == 'closed' and 'effective_to' not in c]
        for t in group if closures else []:
            for c in closures if t['state'] in ('open', 'delayed_or_not_opened') else []:
                if exact_instant(c['effective_from']) <= exact_instant(t['effective_from']):
                    add('OR-07', t['record_id'], f"takes effect at or after the closure {c['record_id']}; "
                        'only a reopening that cites its rule event follows a closure')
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

    pairs = set()
    for k in by_type.get('LabelEventDecisionLink', []):  # OR-09 link roles are consistent
        if (k['report_id'], k['decision_id']) in pairs:
            add('OR-09', k['record_id'], 'duplicate link for the same report and decision')
        pairs.add((k['report_id'], k['decision_id']))
        d, rep = decisions.get(k['decision_id']), reports.get(k['report_id'])
        if not d or not rep:
            continue
        item = key(rep[0]['item'])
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

    on_item = {}
    for d in decisions.values():
        for x in d['targets']:
            on_item.setdefault(key(x), []).append(d)
    broken = {k['report_id'] for k in by_type.get('LabelEventDecisionLink', []) if k['decision_id'] not in decisions}
    for rid, les in reports.items():  # OR-09 a recorded decision on the reported item before the report arrived is linked
        if rid in broken:
            continue  # OR-03 has flagged a link of this report; its coverage cannot be judged until that is fixed
        for d in on_item.get(key(les[0]['item']), []):
            if exact_instant(d['decided_at']) <= first_arrival[rid] and (rid, d['decision_id']) not in pairs:
                add('OR-09', rid, f"decision {d['decision_id']} on the reported item precedes the report and has no link to it")

    corrected_ids = {r['corrects'] for r in records if 'corrects' in r}
    attributions = {}
    for ia in by_type.get('ItemAttribution', []):  # OR-13 each item is attributed once
        if ia['record_id'] not in corrected_ids:
            attributions.setdefault(key(ia['item']), []).append(ia)
    for item, live_ia in attributions.items():
        if len(live_ia) > 1:
            add('OR-13', live_ia[1]['record_id'], 'an item has more than one live attribution')
    for le in labels:
        if key(le['item']) not in attributions:
            add('OR-13', le['record_id'], 'a reported item has no attribution to its accounts')

    closed_accounts = {x['item_id']: d for d in decisions.values() if d['decision_kind'] == 'close_account'
                       for x in d['targets'] if x['item_type'] == 'account'}
    for el in by_type.get('EntityLink', []):  # OR-14 entity links do not overstate their basis
        if el['basis_kind'] == 'shared_attribute' and (el['verified'] or el['confidence'] == 'high'):
            add('OR-14', el['record_id'], 'a shared attribute alone cannot verify a link or give it high confidence')
        if 'effective_to' in el and ts(el['effective_to']) <= ts(el['effective_from']):
            add('OR-14', el['record_id'], 'effective interval ends before it starts')
        if el['link_type'] == 'suspected_successor_account':
            closure = closed_accounts.get(el['from']['entity_id'])
            if el['from']['entity_type'] != 'account' or closure is None or \
                    ts(closure['learned_at']) > ts(el['learned_at']):
                add('OR-14', el['record_id'], 'a successor link starts from an account with a recorded closure')

    def state_at(ts_list, when):
        active = [t for t in ts_list if exact_instant(t['effective_from']) <= when
                  and ('effective_to' not in t or when < exact_instant(t['effective_to']))]
        return latest_effects(active, lambda t: t['state'])

    fixes = [(exact_instant(r['learned_at']), r['corrects']) for r in records if 'corrects' in r]
    transitions_of, channel_versions, decisions_on = {}, {}, {}
    for t in transitions:
        transitions_of.setdefault((key(t['item']), t['channel_id']), []).append(t)
    for c in channel_rows:
        channel_versions.setdefault(c['channel_id'], []).append(c)
    for d in decision_rows:
        for x in d['targets']:
            decisions_on.setdefault(key(x), []).append(d)

    def known_at(rows, when):   # learned by the read time and not corrected by a record learned by then
        superseded = {target for learned, target in fixes if learned <= when}
        return [r for r in rows if r['record_id'] not in superseded and exact_instant(r['learned_at']) <= when]

    for rd in by_type.get('ChannelStatusReading', []):
        at, item, ch = ts(rd['read_time']), key(rd['item']), rd['channel_id']
        exact_read = exact_instant(rd['read_time'])
        known = known_at(transitions_of.get((item, ch), []), exact_read)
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
        # The channel record as known at the read time: a later correction does not rewrite an earlier reading.
        versions = sorted(known_at(channel_versions.get(ch, []), exact_read), key=lambda c: c['record_id'])
        if len(versions) > 1:
            add('OR-12', rd['record_id'], 'more than one uncorrected record of the channel was known at the read time: '
                + ', '.join(c['record_id'] for c in versions))
            continue
        window = versions[0]['reporting_window'] if versions else {'status': 'unknown'}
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
            if at < end:
                expected = 'pending'
            else:
                covering = [t for t in known if ts(t['effective_from']) < end
                            and ('effective_to' not in t or ts(t['effective_to']) > cs_lo)]
                # Open throughout: every known transition in the window is open, and together they cover the window
                # from the clock start to its end with no gap. A gap is a period of unknown state.
                reach = cs_lo
                for t in sorted(covering, key=lambda t: ts(t['effective_from'])):
                    if ts(t['effective_from']) > reach:
                        break
                    reach = max(reach, ts(t['effective_to'])) if 'effective_to' in t else end
                open_all = reach >= end and all(t['state'] in OPEN_STATES for t in covering)
                expected = 'matured_absent' if open_all else 'unknown'
                if open_all and rd.get('matured_under_rule_version') != window['rule_version']:
                    add('OR-12', rd['record_id'], 'a matured absence records the rule version it matured under')
        ok = rd['no_report_status'] in expected if isinstance(expected, set) else rd['no_report_status'] == expected
        if not ok:
            add('OR-12', rd['record_id'], f'no-report status should be {expected!r}')
        changed = {d['decision_id'] for d in known_at(decisions_on.get(item, []), exact_read)
                   if ts(d['decided_at']) <= at and any(e['channel_id'] == ch and e['effect'] == 'changed_meaning'
                                                        for e in d['channel_effects'])}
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
    last = max(moment(r[f]) for r in valid for f in ('learned_at', 'read_time') if f in r)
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


def check_review_histories(valid, schema):
    """Histories from the review of 31 December 2026 that the earlier checker accepted or read by file order."""
    rules = lambda records: {f[0] for f in check(records, schema)}

    def changed(rid, **fields):
        out = copy.deepcopy(valid)
        next(r for r in out if r['record_id'] == rid).update(copy.deepcopy(fields))
        return out

    # A later correction of the channel record does not rewrite an earlier reading, in either file order.
    channel = next(r for r in valid if r['record_id'] == 'CH-CB-FRAUD-v1')
    longer = dict(copy.deepcopy(channel), record_id='CH-CB-FRAUD-v2', corrects='CH-CB-FRAUD-v1', learned_at='2026-08-07T00:00:00Z',
                  reporting_window=dict(channel['reporting_window'], days=180, rule_version='SYN-CB-2'))
    assert not check(valid + [longer], schema) and not check([longer] + valid, schema), 'a later channel correction'
    reading = next(r for r in valid if r['record_id'] == 'RD-3')
    after = dict(copy.deepcopy(reading), record_id='RD-8', read_time='2026-08-10T00:00:00Z')
    for history in (valid + [longer, after], [after, longer] + valid):   # read after the correction: the corrected rule applies
        assert rules(history) == {'OR-12'}, ('reading after a channel correction', sorted(rules(history)))
    for history in (valid + [longer, dict(after, matured_under_rule_version='SYN-CB-2')],
                    [dict(after, matured_under_rule_version='SYN-CB-2'), longer] + valid):
        assert not check(history, schema), 'reading under the corrected rule'
    rival = {k: v for k, v in longer.items() if k != 'corrects'}   # two uncorrected records of one channel
    assert rules(valid + [rival, after]) == rules([after, rival] + valid) == {'OR-12'}, 'two live channel records'
    # A recorded decision on the reported item must be linked. Links to related attempts and accounts rest on upstream judgment.
    without = lambda ids: [r for r in valid if r['record_id'] not in ids]
    assert rules(without({'K-1'})) == {'OR-09'} and not check(without({'K-2', 'K-3'}), schema), 'decision links'
    # A decision that records a closure needs its transition, and an open state cannot follow a closure.
    block = changed('D-4-rec', decision_kind='block', channel_effects=[{'channel_id': 'CH-CB-FRAUD', 'effect': 'closed'},
                                                                        {'channel_id': 'CH-EFW', 'effect': 'none'}])
    assert rules(block) == {'OR-07'}, ('closure without a transition', sorted(rules(block)))
    closing = {'record_type': 'ChannelStateTransition', 'record_id': 'T-8', 'item': copy.deepcopy(reading['item']),
               'channel_id': 'CH-CB-FRAUD', 'state': 'closed', 'effective_from': '2026-02-03T09:00:01Z',
               'cause': {'kind': 'decision', 'decision_id': 'D-4'}, 'learned_at': '2026-02-03T09:00:01Z'}
    # With the closing transition added, the open state that follows it fails OR-07, and the matured reading OR-12.
    assert rules(block + [closing]) == {'OR-07', 'OR-12'}, ('open state after a closure', sorted(rules(block + [closing])))
    twice = dict(copy.deepcopy(next(r for r in valid if r['record_id'] == 'D-4-rec')), record_id='D-4-again')
    assert rules(valid + [twice]) == rules([twice] + valid) == {'OR-01'}, 'two uncorrected records of one decision'
    # Times compare exactly at every accepted precision.
    for fraction in ('0000001', '000001'):
        late = changed('T-4', effective_from='2026-02-04T00:00:00.' + fraction + 'Z')
        assert rules(late) == {'OR-12'}, ('a gap of 0.' + fraction + ' s at the clock start', sorted(rules(late)))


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
        rules.add(case['rule'])
    late = closure_after_report(valid)  # a closure after a report arrived leaves that report and its revisions valid
    assert not check(valid + late, schema), ('closure after a report fails', check(valid + late, schema))
    undecided = late[:2] + [dict(late[2], cause={'kind': 'rule_event', 'source': 'synthetic', 'rule_version': 'SYN-1'})]
    got = {f[0] for f in check(valid + undecided, schema)}
    assert got == {'OR-07'}, ('closure without a decision', sorted(got))
    early = min(r['arrived_at'] for r in valid if r['record_type'] == 'LabelEvent')
    before = (moment(early) - timedelta(days=1)).strftime('%Y-%m-%dT%H:%M:%SZ')
    undecided_early = [dict(late[2], cause=undecided[2]['cause'], effective_from=before, learned_at=before)]
    assert 'OR-08' in {f[0] for f in check(valid + undecided_early, schema)}, 'closure without a decision before a report'
    check_review_histories(valid, schema)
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
