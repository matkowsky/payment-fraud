"""Check a closed-case audit form and compute its shares, exact intervals and ranges.

Usage: python3 summarize.py RESULTS_FORM.csv
Standard library only. The form holds counts; no case data is read.
"""
import csv
import json
import sys
from math import exp, expm1, log

FAILURES = ('F1', 'F2', 'F3')


def binom_cdf(k, n, p):
    """Sum binomial masses relative to the mode, avoiding huge coefficients."""
    if k < 0:
        return 0.0
    if k >= n or p == 0:
        return 1.0
    if p == 1:
        return 0.0
    mode = min(n, int((n + 1) * p))
    below = float(mode <= k)
    above = 1.0 - below
    # Adjacent mass ratios decrease away from the mode on both sides.
    weight = 1.0
    for i in range(mode, 0, -1):
        weight *= (i * (1 - p)) / ((n - i + 1) * p)
        if weight == 0:
            break
        if i - 1 <= k:
            below += weight
        else:
            above += weight
    weight = 1.0
    for i in range(mode, n):
        weight *= ((n - i) * p) / ((i + 1) * (1 - p))
        if weight == 0:
            break
        if i + 1 <= k:
            below += weight
        else:
            above += weight
    return below / (below + above)


def exact_interval(k, n, alpha=0.05):
    """Equal-tailed Clopper-Pearson interval for k of n."""
    tail = alpha / 2
    if k == 0:
        return 0.0, -expm1(log(tail) / n)
    if k == n:
        return exp(log(tail) / n), 1.0

    def upper_endpoint(successes):
        lo, hi = 0.0, 1.0
        while True:
            mid = (lo + hi) / 2
            if mid == lo or mid == hi:
                return mid
            if binom_cdf(successes, n, mid) > tail:
                lo = mid
            else:
                hi = mid

    # Under success/failure exchange, the lower endpoint is the
    # complement of the corresponding upper endpoint for failures.
    return 1 - upper_endpoint(n - k), upper_endpoint(k)


def read_form(path):
    with open(path, encoding='utf-8', newline='') as f:
        return {r['item']: r['value'].strip() for r in csv.DictReader(f)}


def count(form, item):
    value = form.get(item, '')
    if not value.isdigit():
        raise SystemExit(f'{item}: enter a whole number, found {value!r}')
    return int(value)


def share(k, n):
    lo, hi = exact_interval(k, n)
    return {'count': k, 'of': n, 'percent': round(100 * k / n, 1), 'interval_95': [round(100 * lo, 1), round(100 * hi, 1)]}


def summarize(form):
    total = count(form, 'cases_sampled')
    if total == 0:
        raise SystemExit('cases_sampled: no cases')
    out = {'identified_as': form.get('identified_as', ''), 'sampling_frame': form.get('sampling_frame', ''),
           'period': form.get('period', ''), 'fixed_in_advance': form.get('fixed_in_advance', ''), 'cases_sampled': total}
    for f in FAILURES:
        occurred, absent, unsettled, changed, change_unsettled, agree = (count(form, f'{f}_{k}') for k in
            ('occurred', 'not_occurred', 'unsettled', 'changed', 'change_unsettled', 'first_codes_agree'))
        if occurred + absent + unsettled != total:
            raise SystemExit(f'{f}: occurred, not occurred and unsettled sum to {occurred + absent + unsettled}, not {total}')
        if changed + change_unsettled > occurred:
            raise SystemExit(f'{f}: confirmed changes plus unknown impacts ({changed + change_unsettled}) exceed occurrences ({occurred})')
        if agree > total:
            raise SystemExit(f'{f}: more agreeing cases ({agree}) than cases ({total})')
        settled = occurred + absent
        row = {'settled': settled, 'unsettled': unsettled, 'change_unsettled': change_unsettled,
               'first_codes_agree_percent': round(100 * agree / total, 1)}
        if settled:
            row['occurred_of_settled'] = share(occurred, settled)
            # This is the confirmed-yes share, not an estimate resolving unknown impacts.
            row['changed_conclusion_of_settled'] = share(changed, settled)
        # Occurrence-unknown and impact-unknown cases are disjoint.
        # These identification ranges do not include sampling uncertainty.
        row['occurred_of_all_range_percent'] = [round(100 * occurred / total, 1), round(100 * (occurred + unsettled) / total, 1)]
        row['changed_of_all_range_percent'] = [round(100 * changed / total, 1), round(100 * (changed + change_unsettled + unsettled) / total, 1)]
        out[f] = row
    gaps = count(form, 'I1_yes')
    unresolved = count(form, 'I1_unsettled')
    if gaps + unresolved > total:
        raise SystemExit('I1: confirmed gaps plus unsettled cases exceed cases sampled')
    out['inventory_gap'] = {'count': gaps, 'unsettled': unresolved,
                            'no_gap': total - gaps - unresolved, 'of': total,
                            'kinds': form.get('I1_kinds', '')}
    return out


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    print(json.dumps(summarize(read_form(sys.argv[1])), indent=2))
