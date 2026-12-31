"""OR-10 reads a correction only once the system has learned it. Synthetic records; run from paper/working:
python3 tools/test_correction_cutoff.py"""
import copy
import itertools
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import outcome_conformance as oc  # noqa: E402

CORRECTION_LEARNED = '2026-04-01T00:00:00Z'


class CorrectionCutoffTests(unittest.TestCase):
    def setUp(self):
        self.schema = json.loads(oc.SCHEMA.read_text(encoding='utf-8'))
        self.records = json.loads(oc.VALID.read_text(encoding='utf-8'))['records']
        self.t4 = next(r for r in self.records if r['record_id'] == 'T-4')        # PA-3's chargeback channel, open
        self.reading = next(r for r in self.records if r['record_id'] == 'RD-2')  # read on 1 March: open, pending

    def history(self, read_time, state):
        """The valid history, plus a correction of T-4 learned on 1 April and one more reading of PA-3."""
        records = copy.deepcopy(self.records)
        fix = copy.deepcopy(self.t4)
        fix.update(record_id='T-4-FIX', corrects='T-4', state='unknown', learned_at=CORRECTION_LEARNED,
                   cause={'kind': 'unknown', 'reason': 'synthetic correction'})
        extra = copy.deepcopy(self.reading)
        extra.update(record_id='RD-X', read_time=read_time, channel_state=state)  # the window is still open: pending
        return records + [fix, extra]

    def findings(self, records):
        return [f for f in oc.check(records, self.schema) if f[1] in ('RD-2', 'RD-X')]

    def test_correction_is_schema_valid(self):
        self.assertFalse([f for f in oc.check(self.history('2026-03-01T00:00:00Z', 'open'), self.schema) if f[0] == 'SCHEMA'])

    def test_read_before_the_correction_was_learned_sees_the_earlier_state(self):
        # On 1 March the system had not learned the correction, so the channel still reads open.
        self.assertEqual(self.findings(self.history('2026-03-01T00:00:00Z', 'open')), [])

    def test_read_before_the_correction_cannot_use_it(self):
        found = self.findings(self.history('2026-03-01T00:00:00Z', 'unknown'))
        self.assertEqual({f[:2] for f in found if f[0] == 'OR-10'}, {('OR-10', 'RD-X')})

    def test_read_after_the_correction_was_learned_uses_it(self):
        self.assertEqual(self.findings(self.history('2026-04-02T00:00:00Z', 'unknown')), [])
        found = self.findings(self.history('2026-04-02T00:00:00Z', 'open'))
        self.assertEqual({f[:2] for f in found if f[0] == 'OR-10'}, {('OR-10', 'RD-X')})


class SimultaneousTransitionsTests(unittest.TestCase):
    def setUp(self):
        self.schema = json.loads(oc.SCHEMA.read_text(encoding='utf-8'))
        self.valid = json.loads(oc.VALID.read_text(encoding='utf-8'))['records']

    def record(self, rid):
        return copy.deepcopy(next(r for r in self.valid if r['record_id'] == rid))

    def variants(self, original, alternatives, extra=()):
        base = [r for r in self.valid if r['record_id'] != original]
        results = [oc.check(base + list(extra) + list(order), self.schema)
                   for order in itertools.permutations(alternatives)]
        for findings in results:
            self.assertEqual(findings, results[0])
            self.assertTrue(all(rule in {'OR-08', 'OR-10', 'OR-12'}
                                for rule, _, _ in findings), findings)
        return results[0]

    def test_read_disagreement_and_correction_cutoff(self):
        first = self.record('T-4')
        other = dict(first, record_id='T-TIE', state='unknown',
                     cause={'kind': 'unknown', 'reason': 'synthetic tie'})
        for correction, expected in [(None, {'RD-2', 'RD-3'}),
                                     ('2026-02-28T01:00:00Z', set()),
                                     ('2026-04-01T00:00:00Z', {'RD-2'})]:
            with self.subTest(correction=correction):
                variants = [first, other]
                if correction:
                    variants.append(dict(first, record_id='T-FIX', corrects='T-TIE',
                                         learned_at=correction))
                findings = self.variants('T-4', variants)
                self.assertEqual({rid for rule, rid, _ in findings if rule == 'OR-10'}, expected)
                for rule, _, message in findings:
                    if rule == 'OR-10':
                        self.assertIn('T-4, T-TIE', message)

    def test_read_agreement_is_not_a_conflict(self):
        first = self.record('T-4')
        self.assertEqual(self.variants('T-4', [first, dict(first, record_id='T-EQUIV')]), [])

    def test_distinct_submicrosecond_starts_are_not_a_conflict(self):
        first = self.record('T-4')
        first['effective_from'] = first['effective_from'].replace('Z', '.0000001Z')
        later = dict(first, record_id='T-PRECISE',
                     effective_from=first['effective_from'].replace('0000001', '0000002'),
                     state='unknown', cause={'kind': 'unknown', 'reason': 'synthetic precision'})
        findings = self.variants('T-4', [first, later])
        self.assertEqual({message for rule, _, message in findings if rule == 'OR-10'},
                         {"state as of read time is 'unknown'"})

    def test_submicrosecond_after_read_is_not_yet_visible(self):
        first = self.record('T-4')
        other = dict(first, record_id='T-AFTER', learned_at='2026-03-01T00:00:00.0000001Z',
                     state='unknown', cause={'kind': 'unknown', 'reason': 'synthetic visibility'})
        findings = self.variants('T-4', [first, other])
        self.assertEqual({rid for rule, rid, _ in findings if rule == 'OR-10'}, {'RD-3'})

    def tie_decision(self, item):
        """A block of the reported item, recorded with the one closure it causes and linked to the report (OR-06, OR-09)."""
        decision = dict(self.record('D-1-rec'), record_id='D-TIE-REC', decision_id='D-TIE', targets=[item],
                        channel_effects=[{'channel_id': 'CH-CB-FRAUD', 'effect': 'closed'},
                                         {'channel_id': 'CH-EFW', 'effect': 'none'}])
        return [decision, dict(self.record('K-1'), record_id='K-TIE', decision_id='D-TIE')]

    def test_closure_begins_submicrosecond_after_report(self):
        first = self.record('T-3')
        decision = self.tie_decision(first['item'])
        later = dict(first, record_id='T-LATER', state='closed',
                     effective_from='2026-02-21T08:00:00.0000001Z',
                     learned_at='2026-02-21T08:01:00Z',
                     cause={'kind': 'decision', 'decision_id': 'D-TIE'})
        findings = self.variants('T-3', [first, later], decision)
        self.assertFalse([f for f in findings if f[0] == 'OR-08'])

    def test_report_conflict_even_when_closure_labels_match(self):
        first = self.record('T-3')
        decision = self.tie_decision(first['item'])
        closed = dict(first, record_id='T-CLOSED', state='closed',
                      cause={'kind': 'decision', 'decision_id': 'D-TIE'})
        for other in [first, dict(closed, record_id='T-EXPIRED', effective_to='2026-02-03T00:00:00Z')]:
            with self.subTest(other=other['record_id']):
                findings = self.variants('T-3', [closed, other], decision)
                reports = {(rid, message) for rule, rid, message in findings if rule == 'OR-08'}
                ids = ', '.join(sorted([closed['record_id'], other['record_id']]))
                self.assertEqual(reports, {(rid, 'ambiguous simultaneous transitions: ' + ids)
                                           for rid in ['LE-1', 'LE-2', 'LE-3']})

    def test_one_cutoff_per_reading(self):
        reading = self.record('RD-3')
        after = reading['read_time'].replace('Z', '.0000001Z')
        label = dict(next(copy.deepcopy(r) for r in self.valid if r['record_id'] == 'LE-1'),
                     record_id='LE-AFTER', item=reading['item'], channel_id=reading['channel_id'],
                     learned_at=after)
        found = oc.check(self.valid + [label], self.schema)
        self.assertFalse([f for f in found if f[0] == 'OR-11' and f[1] == 'RD-3'], found)


if __name__ == '__main__':
    unittest.main()
