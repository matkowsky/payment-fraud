"""Regression checks for the audit's missing-impact bounds; no case data."""
import itertools
from pathlib import Path
import unittest

import summarize as audit


def form(n, occurred=0, changed=0, impact_unknown=0, occurrence_unknown=0):
    result = {'cases_sampled': str(n), 'I1_yes': '0'}
    for failure in audit.FAILURES:
        values = {'occurred': 0, 'not_occurred': n, 'unsettled': 0,
                  'changed': 0, 'change_unsettled': 0, 'first_codes_agree': n}
        if failure == 'F1':
            values.update(occurred=occurred, not_occurred=n-occurred-occurrence_unknown,
                          unsettled=occurrence_unknown, changed=changed,
                          change_unsettled=impact_unknown)
        result.update({f'{failure}_{key}': str(value) for key, value in values.items()})
    return result


class AuditImpactBounds(unittest.TestCase):
    def test_all_impacts_unknown_is_not_zero_effect(self):
        row = audit.summarize(form(10, occurred=10, impact_unknown=10))['F1']
        self.assertEqual(row['changed_of_all_range_percent'], [0.0, 100.0])
        self.assertEqual(row['changed_conclusion_of_settled']['count'], 0)
        self.assertEqual(row['change_unsettled'], 10)

    def test_unknown_occurrence_and_unknown_impact_are_both_retained(self):
        row = audit.summarize(form(10, occurred=6, changed=2,
                                   impact_unknown=3, occurrence_unknown=2))['F1']
        self.assertEqual(row['occurred_of_all_range_percent'], [60.0, 80.0])
        self.assertEqual(row['changed_of_all_range_percent'], [20.0, 70.0])
        self.assertEqual(row['changed_conclusion_of_settled']['of'], 8)

    def test_complete_impacts_preserve_existing_example(self):
        result = audit.summarize(audit.read_form(Path(__file__).with_name('EXAMPLE_FORM.csv')))
        self.assertEqual(result['cases_sampled'], 200)
        self.assertEqual(result['F1']['occurred_of_settled'],
                         {'count': 22, 'of': 182, 'percent': 12.1, 'interval_95': [7.7, 17.7]})
        self.assertEqual(result['F1']['changed_of_all_range_percent'], [4.5, 13.5])
        self.assertEqual(result['F2']['changed_of_all_range_percent'], [3.0, 8.5])
        self.assertEqual(result['F3']['changed_of_all_range_percent'], [0.0, 6.0])

    def test_extremes_are_attainable_under_every_small_missingness_pattern(self):
        # Enumerate possible hidden binary impacts, not another copy of the bound formula.
        for n in range(1, 5):
            for occurred in range(n + 1):
                for changed in range(occurred + 1):
                    for impact_unknown in range(occurred - changed + 1):
                        for occurrence_unknown in range(n - occurred + 1):
                            possible = [100 * (changed + sum(bits)) / n
                                        for bits in itertools.product((0, 1),
                                            repeat=impact_unknown + occurrence_unknown)]
                            row = audit.summarize(form(n, occurred, changed, impact_unknown,
                                                       occurrence_unknown))['F1']
                            self.assertEqual(row['changed_of_all_range_percent'],
                                             [round(min(possible), 1), round(max(possible), 1)])

    def test_missing_impact_field_is_not_silently_zero(self):
        old = form(10)
        del old['F1_change_unsettled']
        with self.assertRaisesRegex(SystemExit, 'F1_change_unsettled'):
            audit.summarize(old)

    def test_invalid_or_overlapping_counts_are_rejected(self):
        for values in [form(10, occurred=4, changed=3, impact_unknown=2),
                       form(10, occurred=4, impact_unknown=-1)]:
            with self.assertRaises(SystemExit):
                audit.summarize(values)

    def test_all_occurrences_unknown_has_no_settled_share(self):
        row = audit.summarize(form(10, occurrence_unknown=10))['F1']
        self.assertNotIn('changed_conclusion_of_settled', row)
        self.assertEqual(row['changed_of_all_range_percent'], [0.0, 100.0])


if __name__ == '__main__':
    unittest.main()
