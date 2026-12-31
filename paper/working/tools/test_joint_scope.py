"""Development checks for XR-01. Run python3 tools/test_joint_scope.py from paper/working."""
import copy
import json
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import investigation_conformance as ic  # noqa: E402


class JointScopeTests(unittest.TestCase):
    def setUp(self):
        self.records, self.outcomes, _ = ic.joint_history()
        self.schema = json.loads(ic.SCHEMA.read_text(encoding='utf-8'))
        self.outcome_schema = json.loads(ic.oc.SCHEMA.read_text(encoding='utf-8'))
        self.q, self.draft = self.records[-4:-2]
        self.claim = self.draft['claims'][0]
        self.source = self.q['sources'][0]
        self.end = self.q['evaluated_interval']['to']
        self.out = {r['record_id']: r for r in self.outcomes}

    def assert_rules(self, *expected):
        findings = ic.check_both(ic.seal(self.records), self.outcomes, self.schema, self.outcome_schema)
        self.assertEqual({f[0] for f in findings}, set(expected), findings)

    def set_snapshot(self, cutoff):
        self.q['as_of'] = cutoff
        self.source.update(event_watermark=cutoff, ingestion_watermark=cutoff)

    def test_before_window_and_status(self):
        # A run cut off before the end of its interval is partial (IR-05). It supports no absence claim (IR-08)
        # and no negative (XR-01).
        self.q['as_of'] = '2026-02-01T00:00:00Z'
        self.assert_rules('IR-05', 'XR-01')  # still recorded as complete
        self.q['statuses'] = ic.derive_statuses(self.q)
        self.assert_rules('IR-08', 'XR-01')
        # A status statement adds no XR-01 run requirement, but an absence claim still needs its runs.
        self.claim.update(outcome_use='status', claim_text='No report had arrived by the reading.')
        self.assert_rules('IR-08')

    def test_end_and_snapshot_consistency(self):
        # This retrospective query was issued in August. August coverage cannot certify its June snapshot.
        self.q['as_of'] = self.end
        for later in ('event_watermark', 'ingestion_watermark'):
            with self.subTest(later=later):
                self.set_snapshot(self.end)
                self.source[later] = '2026-06-04T00:00:00.0000001Z'
                self.assert_rules('XR-01')
        self.set_snapshot(self.end)
        self.assert_rules()
        self.q['as_of'] = '2026-06-04T01:00:00+01:00'
        self.assert_rules()
        self.q['as_of'] = '2026-06-03T23:59:59.9999999Z'
        self.assert_rules('IR-05', 'XR-01')  # 100 ns short of the interval's end: partial, though recorded as complete
        self.q['statuses'] = ic.derive_statuses(self.q)
        self.assert_rules('IR-08', 'XR-01')

    def test_each_named_source_needs_its_own_snapshot_coverage(self):
        other = copy.deepcopy(self.q)
        other['record_id'] = 'Q-extra'
        other['sources'][0]['source_id'] = 'OTHER'
        self.records.append(other)
        self.claim['query_runs'].append('Q-extra')
        self.q['as_of'] = self.end  # a June cutoff with August watermarks: not a usable snapshot for S-LABEL
        self.assert_rules('XR-01')  # A fresh run on an unnamed source cannot rescue S-LABEL.
        self.claim['sources'].append('OTHER')
        self.assert_rules('XR-01')  # One of two named sources still lacks a usable snapshot.
        self.q['as_of'] = other['as_of']
        self.assert_rules()  # Different runs, each covering the entire window for its own source.
        self.claim['query_runs'].pop()
        self.q['sources'].extend(other['sources'])
        self.assert_rules()  # One run with both sources.

    def test_negative_needs_named_source_even_for_other_claim_types(self):
        self.claim.update(claim_type='presence', material=False)
        self.assert_rules()
        self.claim['sources'] = []
        self.assert_rules('XR-01')
        del self.claim['sources']
        self.assert_rules('XR-01')
        self.claim.update(outcome_use='status', claim_text='No report had arrived by the reading.')
        self.assert_rules()  # XR-01 adds no source requirement to a status statement.
        self.claim['claim_type'] = 'absence'
        self.assert_rules('IR-08')  # An absence claim still needs its named sources.

    def test_stalled_loading(self):
        self.source['ingestion_watermark'] = '2026-06-03T23:59:59Z'
        self.q['statuses'] = ic.derive_statuses(self.q)
        self.assert_rules('IR-08', 'XR-01')

    def test_known_extension_controls_cutoff(self):
        extension = dict(copy.deepcopy(self.out['T-4']), record_id='T-X', state='reopened_or_extended',
                         effective_from='2026-06-01T00:00:00Z', effective_to='2026-06-12T00:00:00Z',
                         learned_at='2026-06-01T00:00:00Z')
        self.outcomes.append(extension)
        for field in ('requested_interval', 'evaluated_interval'):
            self.q[field]['to'] = extension['effective_to']
        self.q['as_of'] = self.end
        self.assert_rules('IR-05', 'XR-01')  # the cutoff stops short of the extended interval
        self.set_snapshot(extension['effective_to'])
        self.assert_rules()

    def test_one_reading_cannot_cover_two_tenants_or_environments(self):
        original = self.records
        for field, replacement in [('T1', 'T2'), ('synthetic', 'production')]:
            with self.subTest(field=field):
                other = json.loads(json.dumps(original[-4:]).replace(field, replacement))
                for row in other:
                    for name in ('record_id', 'draft_id', 'release_id'):
                        if name in row:
                            row[name] += 'X'
                other[1]['claims'][0]['query_runs'] = ['Q-5X']
                self.records = original + other
                self.assert_rules('XR-01')
                # A mismatch fails even without the first investigation present.
                self.records = original[:-4] + other
                self.assert_rules('XR-01')

    def test_ambiguous_or_missing_binding(self):
        for rid in ('RD-3', 'T-4', 'IA-3', 'D-4-rec'):
            r = self.out[rid]
            item = r['item'] if 'item' in r else r['targets'][0]
            original = item.pop('scope')
            with self.subTest(rid=rid):
                self.assert_rules('XR-01')
                item['scope'] = dict(original, environment='production')
                self.assert_rules('XR-01')
                item['scope'] = dict(original, tenant='T2')
                self.assert_rules('XR-01')
                item['scope'] = {'tenant': 'T1'}
                self.assert_rules('SCHEMA')
                item['scope'] = original
        self.assert_rules()

    def test_missing_environment_and_status_binding(self):
        self.q.pop('environment')
        self.assert_rules('XR-01')
        self.q['environment'] = 'production'
        self.assert_rules('XR-01')
        self.claim.update(outcome_use='status', claim_text='No report had arrived by the reading.')
        self.draft.pop('environment')
        self.assert_rules('XR-01')
        self.draft['environment'] = 'production'
        self.assert_rules('XR-01')

    def test_distinct_keys_in_authorized_cross_tenant_search(self):
        # A second item with a different local key has its own binding, reading and prior state.
        second = dict(self.claim['entities'][0], tenant='T2', id='PA-X')
        for group in (self.claim['entities'], self.claim['outcome_items'],
                      self.q['requested_entities'], self.q['evaluated_entities']):
            group.append(second.copy())
        for rid in ('T-4', 'RD-3'):
            row = copy.deepcopy(self.out[rid])
            row['record_id'] += 'X'
            row['item']['item_id'] = 'PA-X'
            row['item']['scope']['tenant'] = 'T2'
            self.outcomes.append(row)
        self.claim.update(claim_text='Neither item drew a fraud chargeback.')
        self.claim['outcome_readings'].append('RD-3X')
        self.assert_rules()
        saved = self.claim['outcome_items'].pop()
        self.assert_rules('XR-01')  # No unlisted reading may ride along on another item's evidence.
        self.claim['outcome_items'].append(saved)
        self.claim['outcome_readings'].pop()
        self.assert_rules('XR-01')


if __name__ == '__main__':
    unittest.main()
