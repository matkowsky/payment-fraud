#!/usr/bin/env python3
"""Check query-run and release records against their schema and rules IR-01 to IR-14 (Supplement S4.4),
and claims against outcome records under XR-01.

Usage:
  python3 tools/investigation_conformance.py                       run the conformance cases and necessity pairs
  python3 tools/investigation_conformance.py FILE.json [OUT.json]  check a file of the form {"records": [...]},
                                                                   with both stores' rules and XR-01 if OUT.json is given

For a joint export set DraftOutput.environment and put scope = {"tenant": ..., "environment": ...}
on every outcome item reference to each joined key, including decision targets. Each negative names one
or more sources. Each needs a qualifying run with QueryRun.environment and snapshot watermarks
between the effective end and the cutoff.
The bundled joint_history() applies the synthetic scope patch to the standalone example in memory.

Standard library only; the schema validator is the one in outcome_conformance.py. A schema and
passing synthetic cases do not establish operational effectiveness.
"""
import copy
import hashlib
import json
import re
from datetime import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import outcome_conformance as oc  # noqa: E402
from outcome_conformance import apply_patch, exact_instant, validate  # noqa: E402

HERE = Path(__file__).resolve().parent.parent / 'SUPPLEMENT' / 'S4_INVESTIGATION_RECORDS'
SCHEMA = HERE / 'investigation_records.schema.json'
VALID = HERE / 'conformance_valid.json'
INVALID = HERE / 'conformance_invalid.json'
ACCEPT = HERE / 'conformance_accept.json'
JOINT = HERE / 'joint_case.json'
# Every reference one record makes to another, and the record types its target may have (the reference table of Supplement S4.4).
REFERENCES = {
    ('QueryRun', 'requested_by'): {'Actor'}, ('QueryRun', 'recorded_by'): {'Actor'}, ('QueryRun', 'returned'): {'Observation'},
    ('Observation', 'producer'): {'Actor'}, ('Observation', 'inputs'): {'Observation'}, ('Observation', 'root_ids'): {'Observation'},
    ('Observation', 'agent_output_links'): {'DraftOutput'}, ('DraftOutput', 'agent'): {'Actor'},
    ('claim', 'supporting'): {'Observation'}, ('claim', 'contradicting'): {'Observation'}, ('claim', 'query_runs'): {'QueryRun'},
    ('claim', 'context'): {'Observation', 'ReleasedItem'},
    ('OutputExposure', 'output_id'): {'DraftOutput'}, ('OutputExposure', 'viewer'): {'Actor'},
    ('ReleaseDecision', 'draft_id'): {'DraftOutput'}, ('ReleaseDecision', 'decided_by'): {'Actor'},
    ('ReleasedItem', 'release_id'): {'ReleaseDecision'}, ('ReleasedItem', 'draft_id'): {'DraftOutput'},
    ('MemoryRead', 'reader'): {'Actor'}, ('MemoryRead', 'item_id'): {'ReleasedItem'},
}
# The one reference into the outcome store, which XR-01 checks; the generated test covers it in a joint history.
OUTCOME_REFERENCES = {('claim', 'outcome_readings'): {'ChannelStatusReading'}}
# The references whose target must be, or must not be, one kind of actor.
ACTOR_KINDS = {('QueryRun', 'requested_by'): ('not', 'gateway'), ('QueryRun', 'recorded_by'): ('is', 'gateway'),
               ('DraftOutput', 'agent'): ('is', 'agent'), ('OutputExposure', 'viewer'): ('is', 'human'),
               ('ReleaseDecision', 'decided_by'): ('is', 'human')}
C1_TYPES = ('ControlAction', 'ChannelStateTransition', 'ChannelStatusReading')
OBSERVED = {'source_observation', 'normalized_observation', 'derived_feature'}
RANK = {'low': 0, 'moderate': 1, 'high': 2}
COVERAGE_FIELDS = ('evaluated_entities', 'evaluated_interval', 'sources', 'access_filter_removed_rows',
                   'limits_reached', 'scope_limited', 'statuses', 'as_of')
DEPENDENCE_FIELDS = ('root_ids', 'inputs', 'agent_output_links', 'producer')


def ent(e):
    return (e['tenant'], e['namespace'], e['id'])


def within(inner, outer):
    return exact_instant(outer['from']) <= exact_instant(inner['from']) and exact_instant(inner['to']) <= exact_instant(outer['to'])


def overlaps(a, b):
    return exact_instant(a['from']) <= exact_instant(b['to']) and exact_instant(b['from']) <= exact_instant(a['to'])


def same_interval(left, right):
    return all(exact_instant(left[end]) == exact_instant(right[end]) for end in ('from', 'to'))


def derive_statuses(run):
    """The fixed rules of Section 6.2: statuses follow from the coverage fields alone. A run cut off before the end
    of the interval it was asked about cannot have seen that interval whole, whatever its watermarks say."""
    out = set()
    req = run['requested_interval']
    if {ent(e) for e in run['evaluated_entities']} != {ent(e) for e in run['requested_entities']} \
            or not same_interval(run['evaluated_interval'], req) or run['access_filter_removed_rows'] \
            or exact_instant(run['as_of']) < exact_instant(req['to']):
        out.add('partial')
    for s in run['sources']:
        if s['access'] == 'denied':
            out.add('denied')
        elif s['access'] == 'unavailable':
            out.add('unavailable')
        elif (exact_instant(req['to']) > exact_instant(s['event_watermark']) or exact_instant(req['to']) > exact_instant(s['ingestion_watermark'])
              or exact_instant(req['from']) < exact_instant(s['retention_horizon']) or s['sampled']
              or any(overlaps(g, req) for g in s['known_gaps'])):
            out.add('partial')
    if run['limits_reached']:
        out.add('truncated')
    return sorted(out) or ['complete']


def supports_absence(runs, claim):
    """Cited runs support an absence claim if the claim names its sources and, for each named entity in each named
    source, the runs that are complete, not scope-limited and empty and that evaluated that entity in that source
    cover the claim's interval between them."""
    if not claim.get('sources'):
        return False
    start, end = exact_instant(claim['interval']['from']), exact_instant(claim['interval']['to'])
    for e in claim['entities']:
        for s in claim['sources']:
            spans = sorted((exact_instant(q['evaluated_interval']['from']), exact_instant(q['evaluated_interval']['to'])) for q in runs
                           if q['statuses'] == ['complete'] and not q['scope_limited'] and not q['returned']
                           and ent(e) in {ent(v) for v in q['evaluated_entities']}
                           and s in {x['source_id'] for x in q['sources']})
            reach = None
            for a, b in spans:
                if a > (start if reach is None else reach):
                    break
                reach = b if reach is None else max(reach, b)
            if reach is None or reach < end:
                return False
    return True


def claims_digest(claims):
    """A draft's version identifier: the first 16 hex digits of SHA-256 over its claims in canonical JSON."""
    text = json.dumps(claims, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]


def seal(records):
    """Give each draft whose claims changed its new digest, and carry it to a release that named the old one.

    Used where a history is built on purpose with changed claims: the in-house invalid cases, so that a case
    meant to break one rule breaks only that rule, and the generated copies in investigation_cost.py.
    """
    for r in records:
        if r.get('record_type') != 'DraftOutput' or 'claims' not in r or 'version_hash' not in r:
            continue
        new = claims_digest(r['claims'])
        if new == r['version_hash']:
            continue
        for x in records:
            if x.get('record_type') == 'ReleaseDecision' and x.get('draft_id') == r['record_id'] \
                    and x.get('version_hash') == r['version_hash']:
                x['version_hash'] = new
        r['version_hash'] = new
    return records


def distinct_roots(ids, by):
    return {r for i in ids if i in by and by[i]['record_type'] == 'Observation' for r in by[i]['root_ids']}


def check(records, schema):
    """Return findings as (rule, record_id, message)."""
    found = []
    seen = set()
    for r in records:
        for e in validate(r, schema, schema):
            found.append(('SCHEMA', r.get('record_id', '?'), e))
        if r.get('record_id') in seen:
            found.append(('IR-01', r['record_id'], 'identifier used more than once'))
        seen.add(r.get('record_id'))
        # A release names claims by identifier, so one identifier must mean one claim, whatever the order.
        claim_ids = [c.get('claim_id') for c in r.get('claims', []) if isinstance(c, dict)] \
            if r.get('record_type') in ('DraftOutput', 'ReleaseDecision') and isinstance(r.get('claims'), list) else []
        if len(claim_ids) != len(set(claim_ids)):
            found.append(('IR-01', r.get('record_id', '?'), 'a claim identifier is used more than once in this record'))
    if found:
        return found
    by = {r['record_id']: r for r in records}
    kind = {r['record_id']: r['kind'] for r in records if r['record_type'] == 'Actor'}

    def agent_made(o):   # C3: what an agent produced is a record of what the agent did, not evidence of the activity
        return kind.get(o.get('producer')) == 'agent'

    def plain(o):   # names a producer that is not an agent, and carries no link to an agent output
        return 'producer' in o and not agent_made(o) and not o['agent_output_links']

    def refs(r):
        t = r['record_type']
        if t == 'QueryRun':
            return [r['requested_by'], r['recorded_by']] + r['returned']
        if t == 'Observation':
            return r['inputs'] + r['agent_output_links'] + r['root_ids'] + ([r['producer']] if 'producer' in r else [])
        if t == 'DraftOutput':
            out = [r['agent']]
            for c in r['claims']:
                out += c['supporting'] + c['contradicting'] + c['query_runs'] + c['context']
            return out
        if t == 'OutputExposure':
            return [r['output_id'], r['viewer']]
        if t == 'ReleaseDecision':
            return [r['draft_id'], r['decided_by']]
        if t == 'ReleasedItem':
            return [r['release_id'], r['draft_id']]
        if t == 'MemoryRead':
            return [r['reader'], r['item_id']]
        return []

    for r in records:
        for x in refs(r):
            if x not in by:
                found.append(('IR-02', r['record_id'], f'cites {x}, which does not exist'))
        for c in r.get('claims', []) if r['record_type'] == 'DraftOutput' else []:
            for q in c['query_runs']:
                if q in by and by[q]['record_type'] != 'QueryRun':
                    found.append(('IR-02', r['record_id'], f'cites {q} as a query run'))
        if r['record_type'] == 'Observation' and r.get('producer') in by and by[r['producer']]['record_type'] != 'Actor':
            found.append(('IR-02', r['record_id'], f'names {r["producer"]} as its producer'))
        # A reference whose target can be of one type only, or one kind of actor only, is checked here.
        t, rid = r['record_type'], r['record_id']
        if t == 'Observation':
            for x in r['agent_output_links']:
                if x in by and by[x]['record_type'] != 'DraftOutput':
                    found.append(('IR-02', rid, f'links to {x} as an agent output'))
        if t == 'DraftOutput' and r['agent'] in by and kind.get(r['agent']) != 'agent':
            found.append(('IR-02', rid, f'names {r["agent"]} as the agent that wrote it'))
        if t == 'OutputExposure':
            if r['output_id'] in by and by[r['output_id']]['record_type'] != 'DraftOutput':
                found.append(('IR-02', rid, f'names {r["output_id"]} as the agent output that was open'))
            if r['viewer'] in by and kind.get(r['viewer']) != 'human':
                found.append(('IR-02', rid, f'names {r["viewer"]} as the person who had the output open'))
        for f in {'QueryRun': ('requested_by', 'recorded_by'), 'MemoryRead': ('reader',)}.get(t, ()):
            if r[f] in by and r[f] not in kind:
                found.append(('IR-02', rid, f'names {r[f]} as an actor'))
    if found:
        return found

    def feeds_itself(rid):   # a record that is its own input, directly or through other records
        stack, seen = list(by[rid]['inputs']), set()
        while stack:
            x = stack.pop()
            if x == rid:
                return True
            if x not in seen and by[x]['record_type'] == 'Observation':
                seen.add(x)
                stack.extend(by[x]['inputs'])
        return False

    for r in records:
        t, rid = r['record_type'], r['record_id']
        if t == 'QueryRun':
            if kind.get(r['recorded_by']) != 'gateway' or kind.get(r['requested_by']) == 'gateway':
                found.append(('IR-03', rid, 'coverage must be recorded by a gateway that is not the requester'))
            if not ({ent(e) for e in r['evaluated_entities']} <= {ent(e) for e in r['requested_entities']}
                    and within(r['evaluated_interval'], r['requested_interval']) and exact_instant(r['as_of']) <= exact_instant(r['issued_at'])):
                found.append(('IR-04', rid, 'evaluated scope exceeds the request, or the cutoff is after the query'))
            elif r['statuses'] != derive_statuses(r):
                found.append(('IR-05', rid, f'statuses {r["statuses"]} do not follow from coverage: {derive_statuses(r)}'))
            for x in r['returned']:
                o = by[x]
                if o['record_type'] != 'Observation' or exact_instant(o['learned_at']) > exact_instant(r['as_of']) \
                        or not overlaps(o['event_interval'], r['evaluated_interval']) \
                        or ent(o['entity']) not in {ent(e) for e in r['evaluated_entities']}:
                    found.append(('IR-06', rid, f'{x} was not learned by the cutoff, lies outside the evaluated interval '
                                                'or concerns an entity the run did not evaluate'))
        if t == 'Observation':
            ins = [by[i] for i in r['inputs']]
            if any(i['record_type'] != 'Observation' for i in ins):
                found.append(('IR-07', rid, 'an input is not an observation record'))
                continue
            if feeds_itself(rid):   # the root rule below is a fixed point that a loop satisfies with any roots
                found.append(('IR-07', rid, 'a record is its own input, directly or through other records'))
                continue
            if r['record_class'] == 'source_observation':
                roots_ok = r['root_ids'] == [rid] and not ins
            elif ins:
                roots_ok = set(r['root_ids']) == {x for i in ins for x in i['root_ids']}
            else:
                roots_ok = r['root_ids'] == [rid] and r['record_class'] in ('score', 'control_decision')
            if not roots_ok or any(exact_instant(r['learned_at']) < exact_instant(i['learned_at']) for i in ins):
                found.append(('IR-07', rid, 'roots or learned time do not follow from the inputs'))
            elif r['record_class'] == 'source_observation' and exact_instant(r['learned_at']) < exact_instant(r['event_interval']['from']):
                found.append(('IR-07', rid, 'a source observation cannot be learned before its event began'))
            # Exposure is judged when the producer wrote the record, which can precede its learned time.
            written = r.get('written_at', r['learned_at'])
            if exact_instant(written) > exact_instant(r['learned_at']):
                found.append(('IR-14', rid, 'the record was written after it was learned'))
            owed = {x for i in ins for x in i['agent_output_links']}
            for x in records:   # whatever entity the record concerns (manuscript Section 4.2: the writer's session)
                if x['record_type'] == 'OutputExposure' and x['viewer'] == r.get('producer') \
                        and exact_instant(x['opened_at']) <= exact_instant(written) <= exact_instant(x['closed_at']):
                    owed.add(x['output_id'])
            if not owed <= set(r['agent_output_links']):
                found.append(('IR-14', rid, f'missing link to agent output {sorted(owed - set(r["agent_output_links"]))}'))
            elif any(exact_instant(by[x]['created_at']) > exact_instant(written) for x in r['agent_output_links']):
                found.append(('IR-14', rid, 'a linked agent output was written after the record was written'))
        if t == 'OutputExposure':
            if exact_instant(r['opened_at']) < exact_instant(by[r['output_id']]['created_at']) or exact_instant(r['closed_at']) < exact_instant(r['opened_at']):
                found.append(('IR-14', rid, 'an agent output is open only after it was written, and closes after it opens'))
        if t == 'DraftOutput':
            if r['version_hash'] != claims_digest(r['claims']):
                found.append(('IR-11', rid, "the draft's version identifier is not the digest of its claims"))
            for c in r['claims']:
                cid = f'{rid}/{c["claim_id"]}'
                named = {ent(e) for e in c['entities']}
                runs = [by[q] for q in c['query_runs']]

                def counter(x):   # an observation of a named entity inside the claim's interval
                    o = by[x]
                    return o['record_type'] == 'Observation' and ent(o['entity']) in named \
                        and overlaps(o['event_interval'], c['interval'])
                # A cited run over none of the claim's sources does not bear on it, for or against.
                bearing = [q for q in runs if set(c.get('sources', [])) & {s['source_id'] for s in q['sources']}]
                if c['claim_type'] == 'absence' and (
                        not supports_absence(runs, c) or any(counter(x) for q in bearing for x in q['returned'])
                        or any(counter(x) for x in c['supporting'] + c['contradicting'])):
                    found.append(('IR-08', cid, 'an absence claim names its sources and needs complete, empty runs that cover it '
                                                'in each, with no matching record returned by such a run or listed by the claim'))

                def existed(x):   # when a cited record came to exist
                    o = by[x]
                    return exact_instant(o.get('learned_at') or o.get('issued_at') or o.get('created_at') or r['created_at'])
                sup = [by[x] for x in c['supporting']]
                # A record is dependent if it is linked to an agent output, names no producer, or, unless it is a
                # source observation, names no inputs: it may be cited, but it adds no root. The restriction runs
                # through the inputs, so a derived record adds only the roots reachable through records that are
                # not dependent.
                def countable(o, seen=()):
                    if o['record_type'] != 'Observation' or not plain(o) or o['record_id'] in seen:
                        return set()
                    if o['record_class'] == 'source_observation':
                        return set(o['root_ids'])
                    return set().union(*(countable(by[i], seen + (o['record_id'],)) for i in o['inputs'] if i in by))
                free = [o for o in sup if countable(o)]
                cited = c['supporting'] + c['contradicting'] + c['context'] + c['query_runs']
                if any(o['record_type'] != 'Observation' or ent(o['entity']) not in named for o in sup) \
                        or any(by[x]['record_type'] != 'Observation' for x in c['contradicting']) \
                        or any(by[x]['record_type'] not in ('Observation', 'ReleasedItem') for x in c['context']) \
                        or any(existed(x) > exact_instant(r['created_at']) for x in cited) \
                        or c['distinct_roots'] != len(set().union(*(countable(o) for o in sup))) \
                        or (c['material'] and c['claim_type'] != 'absence' and not all(
                            any(ent(o['entity']) == e and overlaps(o['event_interval'], c['interval']) for o in free)
                            for e in named)):
                    found.append(('IR-09', cid, 'support and contradiction must be observations, support of the named entities; context an '
                                                'observation or a released item; all known by the draft; roots counted once among records that '
                                                'are not dependent, with one such record in the claim interval for each entity of a material claim'))
                elif c['claim_type'] == 'current_conduct':
                    def current(o):   # an observation of a named entity, within the current period
                        return o['record_class'] in OBSERVED and within(o['event_interval'], r['current_period']) \
                            and ent(o['entity']) in named
                    current_entities = set()
                    for s in (by[x] for x in c['supporting']):
                        if not current(s):
                            continue
                        # A record that is linked to an agent output, was produced by an agent or names no producer
                        # counts only if its inputs hold, for each named entity, a current-period observation of that
                        # entity that is none of these (manuscript Section 6.4).
                        if not plain(s) and not all(any(
                                current(by[i]) and plain(by[i]) and ent(by[i]['entity']) == e
                                for i in s['inputs'] if i in by) for e in named):
                            continue
                        current_entities.update({ent(s['entity'])} if plain(s) else named)
                    if not named <= current_entities:
                        found.append(('IR-10', cid, 'current-period observations do not support every named entity'))
                for x in c['context']:
                    if by[x]['record_type'] != 'ReleasedItem':
                        continue
                    release = by.get(by[x].get('release_id'), {})
                    if not any(m['record_type'] == 'MemoryRead' and m['item_id'] == x and m['case_id'] == r['case_id']
                               and exact_instant(m['read_at']) <= exact_instant(r['created_at']) for m in records) \
                            or exact_instant(r['created_at']) >= exact_instant(release.get('expires_at', r['created_at'])):
                        found.append(('IR-13', cid, f'cites released item {x} with no read of it in this case by the time of the draft, '
                                                    'or after its release expired'))
        if t == 'ReleaseDecision':
            d = by[r['draft_id']]
            claims = {c['claim_id']: c for c in d.get('claims', [])}
            if (d['record_type'] != 'DraftOutput' or kind.get(r['decided_by']) != 'human' or r['version_hash'] != d['version_hash']
                    or not exact_instant(d['created_at']) <= exact_instant(r['decided_at']) < exact_instant(d['expires_at'])
                    or any(c['claim_id'] not in claims or RANK[c['confidence']] > RANK[claims[c['claim_id']]['confidence']]
                           for c in r['claims'])):
                found.append(('IR-11', rid, 'release must be by a person, of the exact unexpired version, without raising confidence'))
        if t == 'ReleasedItem':
            rel = by[r['release_id']]
            if (rel['record_type'] != 'ReleaseDecision' or rel['decision'] != 'released' or rel['draft_id'] != r['draft_id']
                    or r['claim_id'] not in {c['claim_id'] for c in rel['claims']} or exact_instant(r['created_at']) < exact_instant(rel['decided_at'])):
                found.append(('IR-12', rid, 'a memory item needs a release decision that released its claim first'))
        if t == 'MemoryRead':
            item = by[r['item_id']]
            rel = by.get(item.get('release_id'), {})
            if item['record_type'] != 'ReleasedItem' or not (
                    exact_instant(item['created_at']) <= exact_instant(r['read_at']) < exact_instant(rel.get('expires_at', item['created_at']))):
                found.append(('IR-13', rid, 'memory may be read only from a released, unexpired item'))
    return found


def covered_snapshot(run, start, end, environment):
    """XR-01 checks gateway-supplied values, not the authenticity of the snapshot or its watermarks."""
    cutoff = exact_instant(run['as_of'])
    return (run.get('environment') == environment
            and exact_instant(run['evaluated_interval']['from']) <= start <= end
            and end <= exact_instant(run['evaluated_interval']['to'])
            and end <= cutoff
            and all(end <= exact_instant(source[field]) <= cutoff
                    for source in run['sources'] for field in ('event_watermark', 'ingestion_watermark')))


def reading_window(reading, window, known):
    """The nominal end or a later known extension, retaining sub-microsecond precision."""
    clock = reading['clock_start']
    if clock['status'] == 'unknown' or 'days' not in window:
        return None
    start = exact_instant(clock.get('value') or clock['earliest'])
    if 'latest' in clock and exact_instant(clock['latest']) != start:
        return None
    end = oc.effective_window_end(start, window['days'], known)   # no end while a reopening without one is known
    return (start, end) if end <= exact_instant(reading['read_time']) else None


def barring_decisions(outcomes, item, channel, start, end, at):
    """Decisions on an item, made and known by an instant, that bar reading its silence on a channel as a negative:
    one that changed the channel's meaning; one that closed the channel, or whose effect on it is unknown, by the
    window's end; one that delayed it after the clock start and by the window's end."""
    out = []
    for d in oc.known_at(outcomes, 'ControlAction', at):
        made = exact_instant(d['decided_at'])
        if item not in {oc.key(x) for x in d['targets']} or made > at:
            continue
        for e in d['channel_effects']:
            if e['channel_id'] == channel and (
                    e['effect'] == 'changed_meaning' or (e['effect'] in ('closed', 'unknown') and made <= end)
                    or (e['effect'] == 'delayed' and start < made <= end)):
                out.append(d['decision_id'])
    return sorted(set(out))


def check_joint(records, outcomes):
    """XR-01: a claim that states or relies on items' outcomes not being reported lists the items, says which of the
    two it does, and cites for each item a channel reading taken by the time of the draft. Every cited reading of a
    listed item was made with full access and shows that no report had arrived. Where the claim reads the absence as
    a negative, it names sources, and the negative is judged by what the outcome store knew when the draft was
    written: no report on the item had been learned, the window had ended by the reading and was open throughout,
    and no known decision bars the reading. For every matured reading, each source needs a complete run over the
    item from its clock start through the effective window end and returned nothing about it. Local outcome keys
    must bind unambiguously to the listed tenant and draft environment. Negative evidence needs snapshot coverage
    in that environment. Scope is an identity check only and does not confer permission."""
    found = []
    by = {r['record_id']: r for r in records}
    out = {r['record_id']: r for r in outcomes}
    # OR rules use local keys. A joined key must have one explicit binding throughout this export,
    # including the transitions, reports and decision targets behind a reading.
    bindings = {}
    for r in outcomes:
        for item in ([r['item']] if 'item' in r else r.get('targets', [])):
            scope = item.get('scope', {})
            bindings.setdefault(oc.key(item), set()).add((scope.get('tenant'), scope.get('environment')))
    transitions = [r for r in outcomes if r['record_type'] == 'ChannelStateTransition']
    for d in records:
        for c in d['claims'] if d['record_type'] == 'DraftOutput' else []:
            cid = f'{d["record_id"]}/{c["claim_id"]}'
            if not c.get('outcome_items'):
                if c.get('outcome_readings') or 'outcome_use' in c:
                    found.append(('XR-01', cid, 'cites readings or names a use but lists no outcome item'))
                continue
            if c.get('outcome_use') not in ('status', 'negative'):
                found.append(('XR-01', cid, 'does not say whether it states that no report arrived or reads that as a negative'))
                continue
            readings = [out.get(x) for x in c.get('outcome_readings', [])]
            if any(x is None or x['record_type'] != 'ChannelStatusReading' or exact_instant(x['read_time']) > exact_instant(d['created_at'])
                   for x in readings):
                found.append(('XR-01', cid, 'a cited reading does not exist or was taken after the draft'))
                continue
            environment = d.get('environment')
            listed = {(e['namespace'], e['id']) for e in c['outcome_items']}
            if not environment or any(oc.key(x['item']) not in listed for x in readings):
                found.append(('XR-01', cid, 'missing draft environment or reading of an unlisted item'))
                continue
            runs = [by[q] for q in c['query_runs'] if by.get(q, {}).get('record_type') == 'QueryRun']
            sources = set(c.get('sources', []))
            if c['outcome_use'] == 'negative' and not sources:
                found.append(('XR-01', cid, 'a negative must name at least one source'))
                continue
            for e in c['outcome_items']:
                local = (e['namespace'], e['id'])
                if bindings.get(local) != {(e['tenant'], environment)}:
                    found.append(('XR-01', cid, f'{local}: missing, conflicting or mismatched tenant/environment binding'))
                    continue
                mine = [x for x in readings if oc.key(x['item']) == local]
                if not mine or any(x['report_presence'] != 'none_arrived' or x['query_access'] != 'full' for x in mine):
                    found.append(('XR-01', cid, f'{e["id"]}: no cited reading, or one that does not show with full access that no report arrived'))
                    continue
                if c['outcome_use'] == 'status':   # the statement is true whatever the channel's state; no negative is read
                    continue
                if any(x['no_report_status'] != 'matured_absent' for x in mine):
                    found.append(('XR-01', cid, f'{e["id"]}: a cited reading is not a matured absence'))
                    continue
                # A matured absence read after the channel's meaning changed is not a negative for the original outcome.
                if any('read_under_change' in x for x in mine):
                    found.append(('XR-01', cid, f"{e['id']}: a cited reading was taken after the channel's meaning changed, "
                                                'so it supports a status, not a negative'))
                    continue
                written = exact_instant(d['created_at'])
                for x in mine:
                    # OR-12 judged the reading by what was known when it was taken. A negative is a claim made at
                    # the draft, so the same conditions are applied again to what the outcome store knew by then.
                    late = sorted(le['record_id'] for le in outcomes if le['record_type'] == 'LabelEvent'
                                  and oc.key(le['item']) == local and le['channel_id'] == x['channel_id']
                                  and exact_instant(le['learned_at']) <= written)
                    if late:
                        found.append(('XR-01', cid, f'{e["id"]}: a report on the item had been learned by the draft: {", ".join(late)}'))
                        continue
                    versions = [v for v in oc.known_at(outcomes, 'OutcomeChannel', written) if v['channel_id'] == x['channel_id']]
                    w = versions[0]['reporting_window'] if len(versions) == 1 else {}
                    known = oc.known_transitions(outcomes, transitions, local, x['channel_id'], written, exact_instant)
                    span = reading_window(x, w, known)
                    if not span:
                        found.append(('XR-01', cid, f'{e["id"]}: as known at the draft, no one version of the channel gives a window '
                                                    'with an exact start that had ended by the reading'))
                        continue
                    if not oc.open_throughout(known, *span):
                        found.append(('XR-01', cid, f'{e["id"]}: as known at the draft, the channel was not open throughout the window'))
                        continue
                    barred = barring_decisions(outcomes, local, x['channel_id'], *span, written)
                    if barred:
                        found.append(('XR-01', cid, f'{e["id"]}: a decision known at the draft changed, closed or delayed the channel, '
                                                    f'or has an unknown effect on it: {", ".join(barred)}'))
                        continue
                    # Bind the source and snapshot to the same run. Nothing here verifies that
                    # the named source actually carries reports for this channel.
                    covered = {s['source_id'] for q in runs
                               if q['statuses'] == ['complete'] and not q['scope_limited']
                               and ent(e) in {ent(v) for v in q['evaluated_entities']}
                               and covered_snapshot(q, *span, environment)
                               and not any(ent(by[i]['entity']) == ent(e) for i in q['returned']
                                           if by.get(i, {}).get('record_type') == 'Observation')
                               for s in q['sources'] if s['access'] == 'evaluated'}
                    if sources - covered:
                        found.append(('XR-01', cid, f'{e["id"]}: no qualifying reporting-window snapshot '
                                                    f'for sources {sorted(sources - covered)}'))
    return found


def check_both(records, outcomes, schema, outcome_schema):
    """Each store's own rules, then XR-01 across them."""
    errors = check(records, schema) + oc.check(outcomes, outcome_schema)
    if any(rule == 'SCHEMA' for rule, _, _ in errors):
        return errors  # Do not traverse malformed cross-store fields.
    return errors + check_joint(records, outcomes)


def joint_history():
    """The joint case: the valid investigation records plus case K-3, and the valid outcome records."""
    joint = json.loads(JOINT.read_text(encoding='utf-8'))
    records = json.loads(VALID.read_text(encoding='utf-8'))['records'] + joint['records']
    outcomes = json.loads(oc.VALID.read_text(encoding='utf-8'))['records']
    return records, apply_patch(outcomes, joint['outcome_patch']), joint['cases']


def strip(records, fields):
    return [{k: v for k, v in r.items() if k not in fields} for r in records]


def necessity_pairs(valid, schema):
    """For each requirement, two histories that differ in what may be concluded but are identical without its fields."""
    by = {r['record_id']: r for r in valid}
    out = {}
    # C2 coverage: the same empty result, once complete and once reaching past the source's event watermark.
    a = copy.deepcopy(by['Q-2'])
    b = copy.deepcopy(a)
    b['sources'][0]['event_watermark'] = '2026-04-15T00:00:00Z'
    b['statuses'] = derive_statuses(b)
    claim = next(c for c in by['DR-1']['claims'] if c['claim_type'] == 'absence')
    assert strip([a], COVERAGE_FIELDS) == strip([b], COVERAGE_FIELDS) and a['returned'] == b['returned'] == []
    assert supports_absence([a], claim) and not supports_absence([b], claim)
    out['C2 coverage'] = 'absence supported in one history only'
    # C2 learned time: the same observation, learned before the cutoff in one history and after it in the other.
    run = by['Q-1']
    early = copy.deepcopy(by['O-2'])
    late = dict(copy.deepcopy(early), learned_at='2026-05-09T00:00:00Z')
    assert strip([early], ('learned_at',)) == strip([late], ('learned_at',))
    assert exact_instant(early['learned_at']) <= exact_instant(run['as_of']) < exact_instant(late['learned_at'])
    out['C2 learned time'] = 'known at the cutoff in one history only'
    # C3 dependence: a second supporting record derived from a different observation, or derived from the first.
    base = dict(copy.deepcopy(by['O-3']), record_id='N-1', learned_at='2026-05-05T00:00:00Z')
    indep = dict(copy.deepcopy(base), inputs=['O-2'], root_ids=['O-2'])
    echo = dict(copy.deepcopy(base), inputs=['O-1'], root_ids=['O-1'], agent_output_links=[])
    assert strip([indep], DEPENDENCE_FIELDS) == strip([echo], DEPENDENCE_FIELDS)
    assert not check(valid + [indep], schema) and not check(valid + [echo], schema)
    roots_a = len(distinct_roots(['O-1', 'N-1'], dict(by, **{'N-1': indep})))
    roots_b = len(distinct_roots(['O-1', 'N-1'], dict(by, **{'N-1': echo})))
    assert (roots_a, roots_b) == (2, 1)
    out['C3 dependence'] = 'two root observations in one history, one in the other'
    # C3 release: the same stored conclusion, released by a person in one history and never released in the other.
    item = next(r for r in valid if r['record_type'] == 'ReleasedItem')
    orphan = dict(copy.deepcopy(item), release_id='RL-NONE')
    without = [orphan if r is item else r for r in valid if r['record_id'] != item['release_id']]
    assert not check(valid, schema)
    assert {f[0] for f in check(without, schema)} == {'IR-02'}

    def hide_release_evidence(history):
        remaining = [r.copy() for r in history if r['record_id'] != item['release_id']]
        stored = next(r for r in remaining if r['record_id'] == item['record_id'])
        del stored['release_id']
        return remaining

    assert hide_release_evidence(valid) == hide_release_evidence(without)
    out['C3 release'] = 'reuse permitted in one history only'
    return out


def joint_pairs(records, outcomes, schema, outcome_schema):
    """Two requirements hold in both histories of a pair; only the third tells them apart."""
    out = {}
    blocked = next(c for c in joint_history()[2] if c['case_id'] == 'J01')
    # C1 with C2 and C3 holding: a complete, empty run and a release, over an attempt that matured or was blocked.
    b_out = apply_patch(outcomes, blocked['outcome'])
    keep = [r for r in outcomes if r['record_type'] not in C1_TYPES]
    assert keep == [r for r in b_out if r['record_type'] not in C1_TYPES]
    assert not check(records, schema) and not oc.check(outcomes, outcome_schema) and not oc.check(b_out, outcome_schema)
    assert not check_joint(records, outcomes) and {f[0] for f in check_joint(records, b_out)} == {'XR-01'}
    out['C1 with C2 and C3'] = 'the same released absence is a negative in one history only'
    # C2 with C1 and C3 holding: the same matured reading, read through a complete run or a stalled label feed.
    stalled = copy.deepcopy(records)
    q = next(r for r in stalled if r['record_id'] == 'Q-5')
    q['sources'][0]['ingestion_watermark'] = '2026-05-20T00:00:00Z'
    q['statuses'] = derive_statuses(q)
    assert strip(records, COVERAGE_FIELDS) == strip(stalled, COVERAGE_FIELDS) and q['statuses'] == ['partial']
    assert {f[0] for f in check_both(stalled, outcomes, schema, outcome_schema)} == {'IR-08', 'XR-01'}
    out['C2 with C1 and C3'] = 'the same matured reading supports a negative in one history only'
    return out


def reference_sweep(records, schema, outcomes=None, outcome_schema=None):
    """Point every reference in a passing history at a record of each type it may not have, at a record that does not
    exist, and at an actor of each kind it may not have. The rules must reject every such history. Returns the three
    counts. With the outcome records given, every history goes through both stores' rules and XR-01, so the code for
    XR-01 meets each wrong reference as well, and a claim's channel readings are pointed at outcome records of each
    other type. check() stops at the first stage that reports (the schema and IR-01, then IR-02, then the other rules),
    so a history rejected at an early stage does not reach the later investigation rules."""
    def rejects(history):
        if outcomes is None:
            return check(history, schema)
        return check_both(history, outcomes, schema, outcome_schema)

    assert not rejects(records)
    first = {}
    for r in records:
        first.setdefault(r['record_type'], r['record_id'])
    actors = {}
    for r in records:
        if r['record_type'] == 'Actor':
            actors.setdefault(r['kind'], r['record_id'])
    spare = {'record_type': 'Actor', 'record_id': 'SWEEP-RULE', 'kind': 'rule'}
    actors.setdefault('rule', spare['record_id'])

    def holders(history):   # (record type or 'claim', the object that holds the field)
        for r in history:
            yield r['record_type'], r
            for c in r['claims'] if r['record_type'] == 'DraftOutput' else []:
                yield 'claim', c

    def mutated(index, field, target):
        history = copy.deepcopy(records) + [copy.deepcopy(spare)]
        holder = list(holders(history))[index][1]
        holder[field] = holder[field] + [target] if isinstance(holder[field], list) else target
        return seal(history)

    first_outcome = {}
    for r in outcomes or []:
        first_outcome.setdefault(r['record_type'], r['record_id'])
    wrong_type = wrong_kind = missing = 0
    for index, (where, holder) in enumerate(holders(records)):
        for (kind_of_holder, field), allowed in list(REFERENCES.items()) + list(OUTCOME_REFERENCES.items()):
            if kind_of_holder != where or field not in holder:
                continue
            targets = first
            if (kind_of_holder, field) in OUTCOME_REFERENCES:
                if outcomes is None:
                    continue
                targets = first_outcome
            assert rejects(mutated(index, field, 'SWEEP-NO-SUCH-RECORD')), (holder.get('record_id', holder.get('claim_id')), field)
            missing += 1
            for record_type, target in targets.items():
                if record_type not in allowed:
                    assert rejects(mutated(index, field, target)), (holder.get('record_id', holder.get('claim_id')), field, target)
                    wrong_type += 1
            if (where, field) in ACTOR_KINDS:
                sense, named = ACTOR_KINDS[(where, field)]
                for actor_kind, target in actors.items():
                    if (actor_kind == named) != (sense == 'is'):
                        assert rejects(mutated(index, field, target)), (holder['record_id'], field, target)
                        wrong_kind += 1
    return wrong_type, missing, wrong_kind


def check_extended_reporting_window(records, outcomes, schema, outcome_schema):
    """XR-01 uses the cited reading's effective window, not today's state or the nominal duration."""
    extension = copy.deepcopy(next(r for r in outcomes if r['record_id'] == 'T-4'))
    extension.update(record_id='T-6', state='reopened_or_extended',
                     effective_from='2026-06-01T00:00:00Z', effective_to='2026-06-12T00:00:00Z',
                     learned_at='2026-06-01T00:00:00Z')
    extended = outcomes + [extension]
    assert not oc.check(extended, outcome_schema)
    assert {f[0] for f in check_both(records, extended, schema, outcome_schema)} == {'XR-01'}

    full = copy.deepcopy(records)
    query = next(r for r in full if r['record_id'] == 'Q-5')
    for field in ('requested_interval', 'evaluated_interval'):
        query[field]['to'] = extension['effective_to']
    assert not check_both(full, extended, schema, outcome_schema)

    status = copy.deepcopy(records)
    for record in status:
        for claim in record.get('claims', []):
            if claim.get('outcome_use') == 'negative':
                claim['outcome_use'] = 'status'
    assert not check_both(seal(status), extended, schema, outcome_schema)

    correction = dict(extension, record_id='T-7', corrects='T-6', effective_to='2026-06-04T00:00:00Z',
                      learned_at='2026-06-13T00:00:00Z')
    assert not check_both(records, extended + [correction], schema, outcome_schema)
    # A negative is judged by what was known at the draft (2 August), not at the reading (15 June).
    # A correction learned between the two counts; one learned after the draft does not.
    between = dict(correction, learned_at='2026-06-16T00:00:00Z')
    assert not check_both(records, extended + [between], schema, outcome_schema)
    after_draft = dict(correction, learned_at='2026-08-05T00:00:00Z')
    assert {f[0] for f in check_both(records, extended + [after_draft], schema, outcome_schema)} == {'XR-01'}
    # The same for an extension: learned between the reading and the draft it needs the longer run; learned later it is unseen.
    extension_between = dict(extension, learned_at='2026-06-16T00:00:00Z')
    assert {f[0] for f in check_both(records, outcomes + [extension_between], schema, outcome_schema)} == {'XR-01'}
    assert not check_both(full, outcomes + [extension_between], schema, outcome_schema)
    extension_after_draft = dict(extension, learned_at='2026-08-05T00:00:00Z')
    assert not check_both(records, outcomes + [extension_after_draft], schema, outcome_schema)


def check_current_period_coverage(valid, schema):
    """One in-period entity cannot carry a multi-entity current-conduct claim."""
    records = copy.deepcopy(valid)
    draft = next(r for r in records if r['record_id'] == 'DR-1')
    claim = next(c for c in draft['claims'] if c['claim_id'] == 'CL-1')
    second = copy.deepcopy(next(r for r in records if r['record_id'] == 'O-1'))
    second.update(record_id='O-SECOND', root_ids=['O-SECOND'])
    second['entity']['id'] = 'ACC-SECOND'
    records.insert(0, second)
    claim['entities'].append(second['entity'])
    claim['supporting'].append(second['record_id'])
    claim['distinct_roots'] += 1
    # Both named entities have qualifying observations with the original period.
    assert not check(seal(records), schema)
    # Move only the period start: only the original entity now has in-period support.
    draft['current_period']['from'] = '2026-05-02T00:00:00Z'
    assert {f[0] for f in check(seal(records), schema)} == {'IR-10'}


def run_conformance():
    schema = json.loads(SCHEMA.read_text(encoding='utf-8'))
    valid = json.loads(VALID.read_text(encoding='utf-8'))['records']
    cases = json.loads(INVALID.read_text(encoding='utf-8'))['cases']
    base = check(valid, schema)
    assert not base, ('valid case fails', base)
    check_current_period_coverage(valid, schema)
    rules = set()
    for case in cases:
        history = seal(apply_patch(valid, case))
        got = {f[0] for f in check(history, schema)}
        assert got == {case['rule']}, (case['case_id'], case['rule'], sorted(got))
        assert set(check(history[::-1], schema)) == set(check(history, schema)), ('record order matters', case['case_id'])
        rules.add(case['rule'])
    expected = {'SCHEMA'} | {f'IR-{n:02d}' for n in range(1, 15)}
    assert rules == expected, ('rules without a failing case', sorted(expected - rules))
    pairs = necessity_pairs(valid, schema)
    records, outcomes, joint_cases = joint_history()
    outcome_schema = json.loads(oc.SCHEMA.read_text(encoding='utf-8'))
    assert not check_both(records, outcomes, schema, outcome_schema), check_both(records, outcomes, schema, outcome_schema)
    for case in joint_cases:
        r2, o2 = seal(apply_patch(records, case.get('investigation', {}))), apply_patch(outcomes, case.get('outcome', {}))
        got = {f[0] for f in check_both(r2, o2, schema, outcome_schema)}
        assert got == {case['rule']}, (case['case_id'], case['rule'], sorted(got))
        assert set(check_both(r2[::-1], o2[::-1], schema, outcome_schema)) == set(check_both(r2, o2, schema, outcome_schema)), \
            ('record order matters', case['case_id'])
    joint = joint_pairs(records, outcomes, schema, outcome_schema)
    check_extended_reporting_window(records, outcomes, schema, outcome_schema)
    # A channel correction learned after the reading and the draft changes neither, wherever it sits in the file.
    rule = next(r for r in outcomes if r['record_id'] == 'CH-CB-FRAUD-v1')
    later = dict(copy.deepcopy(rule), record_id='CH-CB-FRAUD-v2', corrects=rule['record_id'], learned_at='2026-08-07T00:00:00Z',
                 reporting_window=dict(rule['reporting_window'], days=180))
    for history in (outcomes + [later], [later] + outcomes):
        assert not check_both(records, history, schema, outcome_schema), 'a later channel correction changes an earlier reading'
    accept = json.loads(ACCEPT.read_text(encoding='utf-8'))['cases']
    for case in accept:   # changes the requirements allow must still pass
        if 'investigation' in case or 'outcome' in case:
            got = check_both(seal(apply_patch(records, case.get('investigation', {}))),
                             apply_patch(outcomes, case.get('outcome', {})), schema, outcome_schema)
        else:
            got = check(seal(apply_patch(valid, case)), schema)
        assert not got, (case['case_id'], got)
    wrong_type, missing, wrong_kind = reference_sweep(records, schema, outcomes, outcome_schema)
    return {'valid_records': len(valid), 'invalid_cases': len(cases), 'rules_exercised': len(rules), 'necessity_pairs': len(pairs),
            'joint_records': len(records) - len(valid), 'joint_cases': len(joint_cases), 'joint_pairs': len(joint),
            'accept_cases': len(accept), 'wrong_type_references': wrong_type, 'missing_references': missing,
            'wrong_kind_references': wrong_kind}


if __name__ == '__main__':
    if len(sys.argv) > 1:
        schema = json.loads(SCHEMA.read_text(encoding='utf-8'))
        records = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))['records']
        if len(sys.argv) > 2:
            outcomes = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))['records']
            found = check_both(records, outcomes, schema, json.loads(oc.SCHEMA.read_text(encoding='utf-8')))
        else:
            found = check(records, schema)
            if any(c.get('outcome_items') or c.get('outcome_readings') or 'outcome_use' in c
                   for r in records if r.get('record_type') == 'DraftOutput' for c in r.get('claims', [])):
                found.append(('XR-01', '-', 'a claim lists outcome items: give the outcome records as a second file'))
        for f in found:
            print(*f, sep='\t')
        sys.exit(1 if found else 0)
    print(json.dumps(run_conformance()))
