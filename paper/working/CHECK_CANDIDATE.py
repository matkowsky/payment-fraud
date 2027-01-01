"""Finite integrity and hypothetical-arithmetic checks for a proposed version 1.1 revision. No network or real activity.

Run from the extracted package directory: python3 CHECK_CANDIDATE.py
Pull-request checks run python3 CHECK_CANDIDATE.py --sources, which skips the comparison with
generated bibliographies because generated files are rebuilt only after merge.
These checks establish artifact consistency and the arithmetic of stipulated examples only.
They do not prove source claims, novelty, implementation or system performance.
"""
from pathlib import Path
import csv, json, re, collections, subprocess, sys
SOURCES_ONLY = '--sources' in sys.argv[1:]
B = Path(__file__).resolve().parent; S = B / 'SUPPLEMENT'
MS = 'MANUSCRIPT.md'; REFJ = 'REFERENCES.json'; REFB = 'REFERENCES.bib'
def rows(n): return list(csv.DictReader((S / n).open(encoding='utf-8')))
s = rows('S3_SIGNALS.csv'); p = rows('S3_MECHANISM_SIGNAL_PAIRS.csv'); d = rows('S3_SOURCE_DIRECTORY.csv')
j = rows('S3_MAPPING_SOURCE_JOINS.csv'); a = rows('S2_MECHANISM_ALLOCATION.csv'); f = rows('S4_FUNCTIONS.csv')
c = rows('S6_SYNTHETIC_COHORT.csv'); r = json.loads((B / REFJ).read_text(encoding='utf-8'))
t = (B / MS).read_text(encoding='utf-8'); body = (B / 'SOURCE/manuscript.md').read_text(encoding='utf-8')
ts = (B / 'SUPPLEMENT.md').read_text(encoding='utf-8'); sbody = (B / 'SOURCE/supplement.md').read_text(encoding='utf-8')

# Inventory, mappings and lineage
assert len(s) == len({x['signal_id'] for x in s}) == 71
assert len({x['family'] for x in s}) == 12
assert len(p) == len({(x['mechanism'], x['signal_id']) for x in p}) == 163
assert sum(x['support_class'] == 'inference' for x in p) == 9
assert len(d) == len({x['source_id'] for x in d}) == 61
assert len(j) == len({x['row_id'] for x in j}) == len({(x['mechanism_id'], x['source_id']) for x in j}) == 126
sid = {x['signal_id'] for x in s}; src = {x['source_id'] for x in d}; joins = {(x['mechanism_id'], x['source_id']) for x in j}
assert {x['source_id'] for x in j} == src, 'every directory source is joined and every joined source is in the directory'
# Beluri et al. (L044), Section 8 and Table 8: the 19.7% counts inactive profiles, an upper bound on platform blocking
l044 = next(x['scope'] for x in d if x['source_id'] == 'L044')
assert 'inactive profiles 2,259 of 11,457 (19.7%), an upper bound on platform blocking' in l044 and 'platform removal' not in l044
assert round(100 * 2259 / 11457, 1) == 19.7
for x in p:
    assert x['signal_id'] in sid
    for k in re.findall(r'L\d+', x['source_ids']): assert (k in src and (x['mechanism'], k) in joins), (x, k)
g = {x['signal_id']: re.findall(r'SIG-\d+', x['lineage_inputs']) for x in s}
def visit(k, stack):
    assert k not in stack, 'Lineage cycle ' + str(stack + [k])
    for dep in g[k]: assert dep in sid; visit(dep, stack + [k])
for k in g: visit(k, [])
assert sid - {x['signal_id'] for x in p} == {'SIG-44', 'SIG-45', 'SIG-46'}
assert len(a) == len({x['ID'] for x in a}) == 99
counts = collections.Counter(x['disposition'] for x in a)
assert dict(counts) == {'dedicated': 53, 'targeted': 8, 'unreviewed': 20, 'covered': 9, 'record gap': 4, 'screened gap': 4, 'adjacent logged': 1}, counts
# Job-posting topics in the priority basis (Supplement S2): 24 candidates, 23 of the 26 Tier 1, all mapped, 65 links.
posting = {x['ID'] for x in a if re.search(r'(?<![\w:])r:', x['Priority (basis)'])}
tier1 = {x['ID'] for x in a if x['Depth'] == 'Tier 1'}; mapped = {x['mechanism'] for x in p}
assert len(posting) == 24 and len(tier1) == 26 and len(posting & tier1) == 23, (len(posting), len(tier1))
assert posting & tier1 <= mapped and sum(x['mechanism'] in posting & tier1 for x in p) == 65
assert posting - tier1 == {'EC-06'} and 'EC-06' not in mapped
assert len(f) == 24 and {int(x['component']) for x in f} == set(range(1, 25))
assert collections.Counter(x['class'] for x in f) == {'DI': 17, 'AGV': 1, 'INH': 6}
public = collections.Counter('partial' if x['public_representation_label'].startswith('FACT') else 'na' if x['public_representation_label'].startswith('n/a') else 'unlocated' for x in s)
assert public == {'partial': 32, 'na': 32, 'unlocated': 7}, public

# Citations, references and numbering
# All 151 works are cited across the manuscript and supplement pair; each generated bibliography lists the works its text cites.
mkeys = set(re.findall(r'(?<!\w)@([\w]+)', body)); skeys = set(re.findall(r'(?<!\w)@([\w]+)', sbody)); refkeys = {x['id'] for x in r}
keys = mkeys | skeys
assert len(keys) == 151 and keys == refkeys, sorted(refkeys ^ keys)
# The prose that states the count must follow it
assert f'all {len(keys)} works are cited across the pair' in (B / 'REPRODUCE.md').read_text(encoding='utf-8')
assert f'supported claim for each of the {len(keys)} cited works' in sbody
if not SOURCES_ONLY:
    assert set(re.findall(r'<div id="ref-([^"]+)"', t)) == mkeys
    assert set(re.findall(r'<div id="ref-([^"]+)"', ts)) == skeys
assert {x['citation_key'] for x in rows('S1_CITED_SOURCE_NOTES.csv')} == refkeys
assert re.findall(r'\*\*Table (\d+)\.', body) == ['1', '2', '3']  # manuscript Tables 1 to 3, in order
assert set(re.findall(r'\*\*Figure (\d+)\.', body)) == {'1'}
for path in re.findall(r'!\[[^]]*\]\(([^)]+)\)', body):
    assert (B / 'SOURCE' / path).is_file(), path
    for ext in ('.pdf', '.png'): assert (B / 'SOURCE' / path).with_suffix(ext).is_file(), (path, ext)

# Synthetic cohort (Trace B): disjoint cohorts, deduplication and attribution
assert len(c) == len({x['transaction_id'] for x in c}) == 400
cb = {x['transaction_id'] for x in c if int(x['chargeback_report'])}
alerts = {x['transaction_id'] for x in c if int(x['pre_dispute_resolution'])}
assert (len(cb), len(alerts), len(cb & alerts), len(cb | alerts)) == (8, 14, 2, 20)
for ac in 'ABCD':
    z = [x for x in c if x['account_id'] == ac]
    assert len(z) == 100 and sum(int(x['chargeback_report']) for x in z) == 2
    assert sum(1 for x in z if int(x['chargeback_report']) or int(x['pre_dispute_resolution'])) == (8 if ac in 'AB' else 2)
assert len(cb) / len(c) == .02 and len(cb | alerts) / len(c) == .05 and (len(cb) + len(alerts)) / len(c) == .055
assert {x['transaction_id'] for x in c if x['chargeback_recorded_at_account'] == 'account-X'} == {'D001', 'D002'}
# Counting where a chargeback is recorded hides D's two reports; transaction attribution restores them.
recorded = collections.Counter(x['chargeback_recorded_at_account'] for x in c if int(x['chargeback_report']))
assert dict(recorded) == {'A': 2, 'B': 2, 'C': 2, 'account-X': 2}, recorded
by_recording = {ac: recorded.get(ac, 0) / 100 for ac in 'ABCD'}; by_attribution = {ac: 2 / 100 for ac in 'ABCD'}
assert by_recording['D'] == 0 and by_attribution['D'] == .02
# Pooled ratio is the transaction-weighted mean of account ratios for disjoint cohorts.
T = {ac: 100 for ac in 'ABCD'}; D = {ac: 2 for ac in 'ABCD'}
pooled = sum(D.values()) / sum(T.values()); weighted = sum((T[k] / sum(T.values())) * (D[k] / T[k]) for k in T)
assert abs(pooled - weighted) < 1e-12 and min(D[k] / T[k] for k in T) <= pooled <= max(D[k] / T[k] for k in T)

# Supplement S6 (Trace B) uncertainty: exact (Clopper-Pearson) 95 percent intervals and Fisher's two-sided exact test, standard library only.
from math import comb
def binom_cdf(k, n, p): return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k + 1))
def clopper_pearson(k, n, a=0.05):
    def solve(f):
        lo, hi = 0.0, 1.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) else (lo, mid)
        return (lo + hi) / 2
    lower = 0.0 if k == 0 else solve(lambda q: 1 - binom_cdf(k - 1, n, q) < a / 2)
    upper = 1.0 if k == n else solve(lambda q: binom_cdf(k, n, q) > a / 2)
    return lower, upper
def fisher_two_sided(a, b, c, d):
    r1, c1, n = a + b, a + c, a + b + c + d
    pmf = lambda x: comb(c1, x) * comb(n - c1, r1 - x) / comb(n, r1)
    obs = pmf(a)
    return sum(pmf(x) for x in range(max(0, r1 + c1 - n), min(r1, c1) + 1) if pmf(x) <= obs * (1 + 1e-9))
intervals = {(2, 100): (0.24, 7.04), (0, 100): (0.0, 3.62), (8, 400): (0.87, 3.90), (8, 100): (3.52, 15.16)}
for (k, n), (lo, hi) in intervals.items():
    l, u = clopper_pearson(k, n)
    assert (round(100 * l, 2), round(100 * u, 2)) == (lo, hi), (k, n, l, u)
fisher_p = fisher_two_sided(8, 92, 2, 98)
assert round(fisher_p, 2) == 0.10 and abs(fisher_p - 0.1005) < 5e-4, fisher_p

# Supplement S7.1, first study: the widest exact 95 percent interval on a share, which is at half the settled cases.
for n_audit, width in ((200, 14.3), (160, 16.0)):
    l, u = clopper_pearson(n_audit // 2, n_audit)
    assert round(100 * (u - l), 1) == width, (n_audit, l, u)
assert 'With 200 settled cases, an exact 95 percent interval on any share is at most 14.3 points wide; with 160, at most 16.0.' in sbody
# Closed-case audit kit (Supplement S7.1): the script reproduces those widths, the example form adds up, and the blank form asks the same items.
sys.path.insert(0, str(B / 'tools' / 'closed_case_audit'))
import summarize as audit_kit  # noqa: E402
K = B / 'tools/closed_case_audit'
for n_audit, width in ((200, 14.3), (160, 16.0)):
    l, u = audit_kit.exact_interval(n_audit // 2, n_audit)
    assert round(100 * (u - l), 1) == width
kit = audit_kit.summarize(audit_kit.read_form(K / 'EXAMPLE_FORM.csv'))
assert kit['cases_sampled'] == 200 and [kit[f]['settled'] for f in audit_kit.FAILURES] == [182, 189, 188]
assert kit['F1']['occurred_of_settled'] == {'count': 22, 'of': 182, 'percent': 12.1, 'interval_95': [7.7, 17.7]}
assert kit['F3']['occurred_of_settled']['interval_95'] == [0.0, 1.9] and kit['F3']['occurred_of_all_range_percent'] == [0.0, 6.0]
assert kit['F1']['changed_of_all_range_percent'] == [4.5, 13.5]
blank_form = list(csv.DictReader((K / 'RESULTS_FORM.csv').open(encoding='utf-8')))
example_form = list(csv.DictReader((K / 'EXAMPLE_FORM.csv').open(encoding='utf-8')))
assert [(r['item'], r['what_to_enter']) for r in blank_form] == [(r['item'], r['what_to_enter']) for r in example_form]
assert all(r['value'] == '' for r in blank_form) and len(blank_form) == 26
assert all(kit[f]['change_unsettled'] == 0 for f in audit_kit.FAILURES)
assert {k: kit['inventory_gap'][k] for k in ('count', 'unsettled', 'no_gap', 'of')} == {'count': 3, 'unsettled': 4, 'no_gap': 193, 'of': 200}
# Unknown impact is retained separately from unknown failure occurrence.
unknown_impact = audit_kit.read_form(K / 'EXAMPLE_FORM.csv')
unknown_impact.update(F1_changed='0', F1_change_unsettled='22')
assert audit_kit.summarize(unknown_impact)['F1']['changed_of_all_range_percent'] == [0.0, 20.0]
assert 'invented' in (K / 'README.md').read_text(encoding='utf-8') and '../tools/closed_case_audit/README.md' in sbody
# Supplement S10: the linked view's flag rate under faster, base and slower report delays, as stored.
lag = json.loads((S / 'S10_REPLAYS' / 'first_data_results.json').read_text(encoding='utf-8'))['sweep_lag']
assert [lag[k]['A_cell']['SYN-MON-1:cluster'] for k in ('fast', 'base', 'slow')] == [0.986, 0.894, 0.828]
assert '98.6 percent of runs with faster reports, 89.4 at the base delays and 82.8 with slower ones' in sbody

# Supplement S7.1 sizing arithmetic: nine evaluations, four confirmatory at 93 percent power each (union bound);
# the planted false exonerations E8 needs at least to show a release rate below 1 percent with none released;
# and the number it needs for 93 percent power when the true release rate is 0.1 percent, with the implied
# drafts and days if planted false exonerations are 5 percent of drafts and 20 drafts arrive a day.
assert round(1 - 4 * 0.07, 2) == 0.72 and 'all four pass with probability at least 72 percent' in sbody and '79 percent' not in sbody
assert 'E1, E3, E8 and E9 are confirmatory' in sbody and 'E1, E3, E8 and E9 are confirmatory' in body

# Supplement S7.1, E9 worked example: precision under the pass comparator and under C1 on the same 1,000 completed
# attempts, and the reduction in reference error when 40 or 5 more fraud chargebacks arrive.
e9_q0, e9_q1 = (200 + 40) / 1000, (200 + 40) / (1000 - 200)
assert (e9_q0, e9_q1) == (0.24, 0.3) and '$q_0=240/1000=0.240$' in sbody and '$q_1=240/800=0.300$' in sbody
assert 1100 - 100 == 760 + 240 == 1000 and 'The holdout arm has 1,100 flagged attempts, and another control blocked 100 of them.' in sbody
for e9_more, e9_d, e9_text in ((40, 0.02, '$r=280/1000=0.280$ and $D=0.040-0.020=0.020$'), (5, -0.05, '$r=245/1000=0.245$ and $D=0.005-0.055=-0.050$')):
    e9_r = (200 + 40 + e9_more) / 1000
    assert round(abs(e9_q0 - e9_r) - abs(e9_q1 - e9_r), 3) == e9_d and e9_text in sbody, (e9_more, e9_r)
# The two bounds on the same example: unlabeled items counted as negatives, then as positives.
e9_r, e9_neg, e9_pos = 280 / 1000, 240 / 1000, (240 + 200) / 1000
assert e9_neg == e9_q0 and round(abs(e9_q0 - e9_r) - abs(e9_pos - e9_r), 3) == -0.12
assert '$q_1=440/1000=0.440$ and, with 40 later chargebacks, $D=0.040-0.160=-0.120$' in sbody

# Supplement S7.1, E9 interval check: the stored results match the tool's settings and the text, and a reduced run
# of the tool repeats the stored reduced results exactly.
sys.path.insert(0, str(B / 'tools'))
import e9_interval_check as e9c  # noqa: E402
e9c.self_check()
e9_res = json.loads((B / 'SUPPLEMENT/S7_E9_INTERVAL_CHECK.json').read_text(encoding='utf-8'))
assert e9_res['recorded']['settings'] == e9c.RECORDED and e9_res['reduced'] == e9c.run(**e9c.REDUCED)
e9_at_c1, e9_at_zero = (e9_res['recorded']['conditions'][name] for name in ('reference_equals_c1', 'd_is_zero'))
assert e9_at_c1['truth'] == {'q0': 0.24, 'q1': 0.3, 'r': 0.3, 'D': 0.06} and e9_at_zero['truth'] == {'q0': 0.24, 'q1': 0.3, 'r': 0.27, 'D': 0.0}
assert (e9_at_c1['lam'], e9_at_zero['lam']) == (0.06, 0.03) and round(-e9_at_c1['mean_estimate_minus_truth'], 3) == 0.006
e9_pct, e9_parts = e9_at_c1['intervals']['percentile'], e9_at_c1['intervals']['parts']
assert all(sum(t.values()) == 10000 for cond in (e9_at_c1, e9_at_zero) for t in cond['intervals'].values())
assert (e9_pct['covered'], e9_pct['upper_below_truth'], e9_pct['lower_above_truth']) == (8703, 1292, 5)
assert (e9_at_zero['intervals']['percentile']['covered'], e9_parts['covered'], e9_at_zero['intervals']['parts']['covered']) == (9494, 9696, 9765)
assert e9_at_zero['intervals']['percentile']['lower_above_truth'] == 191
for e9_text in ('draws 10,000 samples of 1,000 attempts', 'from 999 resamples of the attempts', 'it contains $D$ in 8,703 samples',
                'It lies wholly below $D$ in 1,292 and wholly above in 5, and the estimate of $D$ averages 0.006 too low',
                'it contains $D$ in 9,494 samples, and its lower bound lies above zero in 191 where the stated level allows 250',
                'It tests the intervals, not the full pass rule.',
                'It contains $D$ in 9,696 samples where $r=q_1$ and in 9,765 where $D=0$',
                'with 60 later chargebacks expected per 1,000 attempts so that $r=q_1=0.300$ and $D=0.060$',
                'with 30 later chargebacks expected so that $r=0.270$'):
    assert e9_text in sbody, e9_text
assert 0.025 * 10000 == 250
assert set(re.findall(r'^#### E(\d) \(', sbody, re.M)) == set(map(str, range(1, 10)))
n_fe = next(n for n in range(1, 1000) if 1 - 0.05 ** (1 / n) < 0.01)
assert n_fe == 299 and 'needs at least 299' in sbody and 'at least 150' not in sbody
def e8_power(n, true, tol=0.01, a=0.05):
    # Pass when the exact one-sided 95 percent upper bound is at or below tol, i.e. at most c releases,
    # where c is the largest count with P(X <= c; n, tol) <= a.
    c = -1
    while c + 1 <= n and binom_cdf(c + 1, n, tol) <= a: c += 1
    return 0.0 if c < 0 else binom_cdf(c, n, true)
n_pow = next(n for n in range(1, 2000) if e8_power(n, 0.001) >= 0.93)
assert n_pow == 628 and all(e8_power(m, 0.001) >= 0.93 for m in range(n_pow, n_pow + 60)) and e8_power(299, 0.001) < 0.93
e8_drafts = round(n_pow / 0.05); e8_days = e8_drafts // 20
assert e8_drafts == 12560 and e8_days == 628 and 'needs 628' in sbody and '12,560 drafts, about 628 days' in sbody
assert round(e8_days / (365.25 / 12)) == 21 and 'One site at that volume would need about 21 months.' in sbody \
    and 'At 20 gate entries every calendar day with planted false exonerations comprising 5 percent, one site would need about 21 months' in sbody  # 628 calendar days; the full E8 question is in S7
assert round(100 * binom_cdf(2, 628, 0.01), 2) == 4.98 and binom_cdf(3, 628, 0.01) > 0.05 and round(100 * binom_cdf(2, 628, 0.001), 1) == 97.4
assert 'two or fewer releases show it' in sbody and 'probability 4.98 percent' in sbody and 'probability 97.4 percent' in sbody
assert round(100 * 0.93 ** 4) == 75 and 'about 75 percent if their results are independent' in sbody
m59 = next(m for m in range(1, 1000) if 1 - 0.95 ** m >= 0.95)  # Section 6.4: sample finding a 5 percent contrary share
assert m59 == 59 and '59 records give 95 percent when $q$ is 5 percent' in sbody

# Trace A timing: the same edge is effective earlier but unavailable to the frozen assessment.
edge = {'effective_minute': -1440, 'known_minute': 1440}; cutoff = 30
assert edge['effective_minute'] <= cutoff < edge['known_minute']
assert not (edge['effective_minute'] <= cutoff and edge['known_minute'] <= cutoff)
assert 2 < 7 * 24  # two available hours cannot establish seven-day absence

# Relative links resolve, including from directly opened source Markdown. With --sources, the documents rebuilt
# after merge are skipped: a renamed file leaves their links stale until the rebuild.
checked_links = 0
GENERATED = {'MANUSCRIPT.md', 'SUPPLEMENT.md', 'CHANGES_SINCE_v1.0.md'}
for md in [*B.glob('*.md'), *(B / 'SOURCE').glob('*.md')]:
    if SOURCES_ONLY and md.parent == B and md.name in GENERATED:
        continue
    for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', md.read_text(encoding='utf-8')):
        if target.startswith(('http://', 'https://', '#', 'mailto:')): continue
        target = target.split('#')[0]
        assert (md.parent / target).is_file(), (md.name, target)
        checked_links += 1

# Links to a section of the same document work on GitHub and in the PDF. GitHub ignores a heading's explicit id and
# makes its own from the heading text, so each explicit id must equal that, and each link must name a heading.
def github_slug(heading): return re.sub(r'[^\w\- ]', '', heading.strip().lower()).replace(' ', '-')
checked_anchors = 0
for name, text in (('manuscript', body), ('supplement', sbody)):
    heads = [re.match(r'^#+ (.*?)(?: \{#([^}]+)\})?$', l).groups() for l in text.splitlines() if re.match(r'^#+ ', l)]
    slugs = [github_slug(h) for h, _ in heads]
    for (h, explicit), slug in zip(heads, slugs):
        assert explicit in (None, slug), (name, h, explicit, slug)
    for frag in re.findall(r'\]\(#([^)]+)\)', text):
        assert slugs.count(frag) == 1, (name, frag)
        checked_anchors += 1
if not SOURCES_ONLY:
    for name, text in ((MS, t), ('SUPPLEMENT.md', ts)):
        slugs = [github_slug(l.lstrip('#')) for l in text.splitlines() if re.match(r'^#+ ', l)]
        for frag in re.findall(r'\]\(#([^)]+)\)', text):
            assert frag.startswith('ref-') or slugs.count(frag) == 1, (name, frag)

# Reader-facing tables cannot retain chat identifiers, repair directions or internal project identifiers.
residue = r'turn\d+(?:view|search|fetch|academia)|manuscript lines?|replace with|sub.agent|\bGate [0-9]|\bWorkstream\b|\bG2-\d|\bRQ-[A-Z]\d|engineering ledger'
for csvpath in S.glob('*.csv'):
    content = csvpath.read_text(encoding='utf-8')
    assert not re.search(residue, content, re.I), csvpath.name

# BibLaTeX identity roundtrip, if Pandoc is available.
try:
    parsed = json.loads(subprocess.check_output(['pandoc', str(B / REFB), '-f', 'biblatex', '-t', 'csljson'], text=True))
    assert {x['id'] for x in parsed} == refkeys
except FileNotFoundError:
    parsed = None

# Public bundle screening: private locations, review records, credentials and em dashes.
private = r'jonathanmatkowsky|jonathan_matkowsky|sharepoint\.com|onedrive|REVIEW_REPORT|PURPOSE_CONTEXT|PRIVATE_RECORDS|supervisory|job search|job application|interview prep|sk-[A-Za-z0-9]{20,}'
screened = 0
for path in [B / MS, B / 'SUPPLEMENT.md', B / 'README.md', B / 'REPRODUCE.md', B / REFB, B / REFJ,
             *[p for p in [B / 'CHANGES_SINCE_v1.0.md'] if p.is_file()],
             *(B / 'SOURCE').glob('*.md'), *(B / 'FIGURES').rglob('*.svg'), *(B / 'SUPPLEMENT').rglob('*.csv'),
             *(B / 'SUPPLEMENT').rglob('*.json')]:
    z = path.read_text(encoding='utf-8')
    assert not re.search(private, z, re.I), path
    assert '—' not in z, ('em dash', path.name)
    screened += 1

# Outcome-record schema (Supplement S4.2): the synthetic valid case passes and each invalid case fails exactly its rule.
sys.path.insert(0, str(B / 'tools'))
from outcome_conformance import run_conformance
outcome = run_conformance()
assert outcome == {'valid_records': 27, 'invalid_cases': 35, 'rules_exercised': 15}, outcome
assert 'Its 27 records pass. Each of the 35 [invalid cases]' in sbody
# Funding example (Supplement S4.2): the worked arithmetic matches the sentences that state it.
loss = 100
cust_a, firm_a = loss - 30 - 50, 50             # A: $30 recovered to the customer, $50 credit funded by the firm
cust_b, firm_b = loss - 0 - 80, 80              # B: nothing recovered, $80 credit funded by the firm
assert (cust_a, cust_b, firm_a, firm_b) == (20, 20, 50, 80)
firm_b -= 30                                    # a later $30 recovery paid to the firm
assert (cust_b, firm_b) == (20, 50)
cust_b, firm_b = cust_b + 10, firm_b - 10       # a settled $10 reversal of the customer's credit
assert (cust_b, firm_b) == (30, 40)
for line in ('A customer loses $100. In history A, $30 is recovered to the customer and the firm funds a $50 credit. '
             'In history B, nothing is recovered and the firm funds an $80 credit. A report stating $80 fits both. ',
             'Suppose separate ledger records show that both the recovery and the credit settled to the customer in A, '
             'and that the credit settled to the customer in B. '
             'The customer then bears $20 in each history, while the firm\'s net outlay is $50 in A and $80 in B. ',
             'In B, a later $30 recovery paid to the firm cuts its outlay to $50 and leaves the customer\'s loss at $20. '
             'A settled $10 reversal of the customer\'s credit then raises that loss to $30 and cuts the outlay to $40. ',
             'A reversal or correction record revises a report. It does not show that cash moved back.'):
    assert line in sbody, line
# Query-run and release schema (Supplement S4.4): the same test, plus four necessity pairs, and the joint case under
# XR-01 with its two cross-requirement pairs.
from investigation_conformance import run_conformance as run_investigation
investigation = run_investigation()
assert investigation == {'valid_records': 25, 'invalid_cases': 69, 'rules_exercised': 15, 'necessity_pairs': 4,
                         'joint_records': 4, 'joint_cases': 11, 'joint_pairs': 2, 'accept_cases': 8,
                         'wrong_type_references': 521, 'missing_references': 75, 'wrong_kind_references': 82}, investigation
assert 'Its four records pass, and each of eleven invalid cases fails XR-01 alone.' in sbody and '29 cross-record rules' in body
assert 'Its 25 records pass. Each of the 69' in sbody and 'Five [further cases]' in sbody and 'Another passing case' in sbody
assert 'A further pair has a full refund change what a chargeback on the attempt means' in sbody   # the seventh passing case
assert 'A matched passing case gives the run the longer window, and the negative stands.' in sbody   # the eighth
# The released negative (manuscript Section 8.6; Supplement S4.4): the statement written without the rules, the 48 pairs,
# the class of every field of the base history, the two smaller designs and the search over 10,000 generated histories.
from negative_property import run as run_negative
negative = run_negative(10000)
assert negative == {'base_records': 13, 'fields': 141, 'pairs': 48,
                    'pairs_by_condition': {'N2': 1, 'N3': 1, 'N4': 6, 'N5': 3, 'N6': 3, 'N7': 17, 'N8': 2, 'N9': 3, 'N1': 2, 'N10': 10},
                    'census': {'has a pair': 45, 'derived by a rule': 6, 'identifier or reference': 45,
                               'read, no single change breaks a condition': 24, 'not read by any rule': 21},
                    'pairs_alike_under_summary_design': 21, 'pairs_alike_under_practice_design': 38,
                    'search': {'generated': 10000, 'accepted': 861, 'rejected_breaking_a_condition': 8866,
                               'rejected_meeting_all_ten': 273, 'accepted_breaking_a_condition': 0}}, negative
for text in ('They hold 141 fields.', 'holds 48 pairs', 'The pairs cover 45 of the 141 fields. Of the other 96, the rules derive 6, and 45 are identifiers, references and scopes. A rule reads 24 more',
             'No rule reads the last 21 when this history is checked', 'It stores 21 of the 48 pairs alike. For the other 27', 'It stores 38 of the 48 pairs alike. The ten it tells apart',
             'The checkers accept 861, and all 861 meet the ten conditions. They reject 8,866 that break a condition and 273 that meet all ten',
             'Sixteen pairs change outcome records (C1), 22 the query run or the draft (C2) and ten the release (C3).'):
    assert text in sbody, text
# The same counts as manuscript Section 8.6 states them.
pair_counts = [negative['pairs_by_condition'][f'N{k}'] for k in range(1, 11)]
assert 'N1 to N10 have ' + ', '.join(map(str, pair_counts[:-1])) + f' and {pair_counts[-1]} pairs.' in body
for text in ('The example of Section 1 rests on 13 records with 141 fields. Each of 48 pairs',
             'The pairs cover 45 fields. Of the other 96, the rules derive 6, 45 identify or refer, 24 are read but have no such pair and 21 are unread.',
             'stores 21 of the 48 pairs alike', 'read generously, store 38 alike', 'generates 10,000 histories by random changes to the example',
             'The checkers accept 861, each of which meets all ten, and reject 273 that meet all ten',
             'gives a detection a precision of 0.240, where leaving them unlabeled gives 0.300'):
    assert text in body, text
assert 'accepted 209 of these histories that break a condition' in body and 'include 209 that those checkers accepted while a condition failed' in sbody
assert '$q_0=240/1000=0.240$' in sbody and '$q_1=240/800=0.300$' in sbody   # the worked example Section 8.6 cites
negative_rows = {r.split('|')[1].strip().split(':')[0]: int(r.split('|')[2]) for r in sbody.split('The table counts the 48 pairs')[1].split('The pairs cover 45')[0].splitlines() if r.startswith('| N')}
assert negative_rows == negative['pairs_by_condition'], negative_rows
# The reference table of S4.4 and the generated test built from it.
assert 'The checkers reject all 521 histories of the first sort, all 75 of the second and all 82 of the third.' in sbody
from investigation_conformance import REFERENCES
table_rows = [line for line in sbody.split('**References between records.**')[1].split('The checker generates')[0].splitlines() if line.startswith('| ')][1:]   # drop the header row
assert len(table_rows) == len(REFERENCES) + 1, (len(table_rows), len(REFERENCES))   # the readings live in the outcome store
# Adversarial test (Supplement S4.4): the fifteen outside histories give the reported outcomes under the current rules.
sys.path.insert(0, str(B / 'tools' / 'adversarial_cases'))
from run_cases import rules_hit
outside = json.loads((B / 'tools/adversarial_cases/round1/CASES.json').read_text(encoding='utf-8'))
sealed = {x['case_id']: rules_hit(x) for x in outside}
assert sealed == {'R01': {'IR-09'}, 'R02': {'IR-05'}, 'R03': {'IR-09'}, 'R04': set(), 'R05': {'IR-11'}, 'R06': {'IR-09'}, 'R07': {'IR-07'},
                  'R08': set(), 'R09': set(), 'R10': {'IR-14'}, 'R11': {'IR-09'}, 'R12': {'SCHEMA'}, 'R13': set(), 'R14': {'IR-09'},
                  'R15': set()}, sealed
meant_to_break = [x['case_id'] for x in outside if x['expect'] == 'reject']
assert len(outside) == 15 and len(meant_to_break) == 13 and sum(1 for i in meant_to_break if sealed[i]) == 9
assert 'IR-11' in rules_hit(next(x for x in outside if x['case_id'] == 'R06'), sealed=False)   # a draft altered after release
assert 'nine of the 13 histories are rejected and the false rejection is gone' in sbody and '10 of the 13 passed' in sbody
# Held-out round (Supplement S4.4): what the frozen rules did is in round2/RESULTS.md, a saved record. The rules were
# revised on 22 November 2026; the fifteen round 2 histories give these outcomes under the revised rules (in sample).
held = json.loads((B / 'tools/adversarial_cases/round2/CASES.json').read_text(encoding='utf-8'))
frozen = (B / 'tools/adversarial_cases/round2/RESULTS.md').read_text(encoding='utf-8')
assert frozen.startswith('Sealed run. Cases: 15.') and frozen.count('| passes |') == 10 and frozen.count('ADJUDICATE: passes') + frozen.count('ADJUDICATE: rejected') == 13
held_hit = {x['case_id']: rules_hit(x) for x in held}
assert held_hit == {'R01': {'IR-09'}, 'R02': {'IR-09'}, 'R03': {'SCHEMA'}, 'R04': {'IR-06'}, 'A01': set(), 'R05': {'XR-01'},
                    'R06': {'IR-14'}, 'R07': {'IR-12'}, 'R08': {'IR-14'}, 'A02': set(), 'R09': {'IR-09'}, 'R10': {'IR-08'},
                    'R11': set(), 'R12': {'IR-08'}, 'A03': {'IR-11'}}, held_hit
held_break = [x['case_id'] for x in held if x['expect'] == 'reject']
assert len(held) == 15 and len(held_break) == 12 and sum(1 for i in held_break if held_hit[i]) == 11
assert [x['case_id'] for x in held if x['expect'] == 'accept' and held_hit[x['case_id']]] == ['A03']
assert 'The frozen rules rejected two of the 12, and all three legitimate histories.' in sbody
assert ('Under the revised rules, 11 of the 12 round 2 histories meant to break a requirement are rejected, and the twelfth '
        'is the one ruled not a breach. Both false rejections are gone, and the intended rejection stands. Round 1 is unchanged '
        'at nine of 13.') in sbody
# Round 3's plan names the packet by its digest; the packet must be the file the plan names.
import hashlib
packet3 = (B / 'tools/adversarial_cases/PACKET_ROUND3.md').read_bytes()
plan3 = (B / 'tools/adversarial_cases/round3/PLAN.md').read_text(encoding='utf-8')
assert hashlib.sha256(packet3).hexdigest() in plan3 and f'{len(packet3):,} bytes' in plan3
# Round 4 is planned and not yet run. Its plan names the packet by its digest and the frozen files by their git blob hashes.
# The packet the builder writes from the current files must be the packet the plan names, so the statement, the rules'
# text, the pairs and the histories stay as they are until the round is closed.
from build_packet import packet4
plan4 = (B / 'tools/adversarial_cases/round4/PLAN.md').read_text(encoding='utf-8')
packet4_file = (B / 'tools/adversarial_cases/PACKET_ROUND4.md').read_bytes()
assert packet4().encode('utf-8') == packet4_file, 'PACKET_ROUND4.md is not what build_packet.py 4 writes from the current files'
assert hashlib.sha256(packet4_file).hexdigest() in plan4 and f'{len(packet4_file):,} bytes' in plan4
frozen4 = re.findall(r'^  - `([^`]+)`: `([0-9a-f]{40})`$', plan4, re.M)
assert len(frozen4) == 10, len(frozen4)
for path4, blob4 in frozen4:
    data4 = (B / path4).read_bytes()
    assert hashlib.sha1(b'blob %d\0' % len(data4) + data4).hexdigest() == blob4, ('frozen for round 4', path4)
assert 'no outside tester has yet tried to break them' in body and 'No outside tester has tried to break the statement or the changed rules.' in sbody
# Round 3 (Supplement S4.4) is closed. What the frozen checkers did is in round3/RESULTS.md, a saved record; the run
# record names each saved file by its digest. The plan's freeze ended with the author's confirmation of the rulings.
R3 = B / 'tools/adversarial_cases/round3'
record3 = (R3 / 'RUN_RECORD.md').read_text(encoding='utf-8')
for saved in ('reply_1.json', 'reply_2.json', 'reply_3.json', 'CASES.json', 'RESULTS.md', 'FIRST_RULINGS_CLAUDE.md',
              'RULINGS_CHECK_PACKET.md', 'RULINGS_CHECK_REPLY.txt'):
    assert hashlib.sha256((R3 / saved).read_bytes()).hexdigest() in record3, saved
assert '"Confirm all four"' in record3
res3 = (R3 / 'RESULTS.md').read_text(encoding='utf-8')
assert res3.startswith('Sealed run. Cases: 16. ADJUDICATE: 3; accepted, as the tester expected: 1; caught by a rule: 9; '
                       'caught by the schema: 2; not a test: 1.')
row3 = {r.split('|')[1].strip(): [x.strip() for x in r.split('|')] for r in res3.splitlines() if re.match(r'\| R\d\d \|', r)}
break3 = [k for k, r in row3.items() if r[3] == 'reject']; legit3 = [k for k, r in row3.items() if r[3] == 'accept']
frozen_rules3 = {k: set(re.findall(r'[IOX]R-\d\d', r[4])) | ({'SCHEMA'} if 'schema' in r[4] else set()) for k, r in row3.items()}
assert len(row3) == 16 and len(break3) == 13 and len(legit3) == 3
assert sum(1 for k in break3 if frozen_rules3[k]) == 11 and [k for k in break3 if row3[k][4] == 'passes'] == ['R05']
assert [k for k in break3 if row3[k][4] == 'malformed'] == ['R14']
assert sorted(k for k in break3 if frozen_rules3[k] == {'SCHEMA'}) == ['R08', 'R15']
assert sorted(k for k in break3 if frozen_rules3[k] and all(x.startswith('OR') for x in frozen_rules3[k])) == ['R12', 'R16']
assert sum(1 for k in break3 if any(x.startswith(('IR', 'XR')) for x in frozen_rules3[k])) == 7
assert [k for k in legit3 if frozen_rules3[k]] == ['R02', 'R13'] and [k for k in legit3 if row3[k][4] == 'passes'] == ['R07']
# Under the current checker the sixteen histories give the same outcomes, except that R14 is rejected where the frozen
# checker raised an error.
third = json.loads((R3 / 'CASES.json').read_text(encoding='utf-8'))
third_hit = {x['case_id']: rules_hit(x, joint=True) for x in third}
assert third_hit == {**{k: v for k, v in frozen_rules3.items() if k != 'R14'}, 'R14': {'IR-06', 'IR-08'}}, third_hit
shape3 = [sum(len(x.get(side, {}).get(key, [])) for side in ('investigation', 'outcome') for key in ('set_fields', 'add_records'))
          for x in third]
assert shape3.count(1) == 13 and shape3.count(2) == 3
for said in ('It wrote 16 histories where the plan asked for 15', 'The frozen checkers rejected 11 of the 13.',
             'The investigation rules or XR-01 rejected seven.', 'The schema rejected two,', 'Outcome rules alone rejected two,',
             'One history passed.', 'One history stopped the checker with an error.', 'one passed and two were rejected',
             'The two agreed on all four, and the author confirmed them', 'the history is rejected by IR-06 and IR-08',
             'this tester got one of 13 past the revised rules', 'Thirteen of the 16 histories change one record'):
    assert said in sbody, said
assert 'seven are new failures of the rules, one does not break a requirement, and two are unresolved' in sbody
assert 'the round 1 rules had rejected three of 13' in sbody and 'the two agreed on seven' in sbody
assert ('10 of its next 12 histories meant to break a requirement passed, seven through new gaps. Revised again and frozen, '
        'the rules rejected 11 of 13 such histories from a third model') in sbody  # Supplement S12.1
assert 'three adversarial rounds give the rules weak support' in body  # abstract and Section 1; counts in Tables S12.1 and S4.4
assert ('46 adversarial histories in three rounds (S4.4) | Resistance to evasion: 10 of 12 attempts passed in round 2, and '
        "round 3's tester differed") in sbody and len(outside) + len(held) + len(third) == 46
# Docket check (Supplement S10.3): all 14 dockets of the count were searched; one holds a counted document.
dockets = list(csv.DictReader((B / 'tools/receiver_report/DOCKET_CHECK.csv').open(encoding='utf-8')))
units14 = [r['unit'] for r in csv.DictReader((B / 'tools/complaint_audit/UNITS.csv').open(encoding='utf-8'))]
assert sorted(r['unit'] for r in dockets) == sorted(units14) and len(dockets) == 14
assert [r['unit'] for r in dockets if r['counted'] != 'none'] == ['U02']
assert sorted(r['unit'] for r in dockets if r['listed_not_held'] != 'none') == ['U02', 'U03']
assert sum(1 for r in dockets if r['counted'] == 'none' and r['listed_not_held'] == 'none') == 12
assert ('All 14 were then put to two searches' in sbody and 'added entry-label filter on the second search for this docket' in sbody
        and 'can miss a record filed under another label' in sbody
        and 'They located one qualifying document that the archive holds in full' in sbody
        and 'No qualifying entry surfaced in the other 12 under those searches' in sbody
        and 'A second docket lists a receiver' in sbody and "S10.4 reads both from the court's copies" in sbody
        and 'same two searches' not in sbody and 'that could be read this way' not in sbody)
# Second case (Supplement S10.4): the findings sheet, the transcribed list of institutions and the text agree.
M = B / 'tools/receiver_report/madera'
found = {r['tactic'].split()[0]: r for r in csv.DictReader((M / 'FINDINGS.csv').open(encoding='utf-8'))}
assert [found[t]['stated'] for t in ('T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7')] == ['unclear', 'yes', 'unclear', 'no', 'no', 'yes', 'unclear']
assert all(found[t]['locator'].startswith('R ') for t in ('T1', 'T2', 'T3', 'T5', 'T6', 'T7', 'P1', 'O1', 'X4'))
u03 = next(x for x in json.loads((B / 'tools/complaint_audit/sheets/ADJUDICATED.json').read_text(encoding='utf-8'))['complaints'] if x['unit'] == 'U03')
assert [t for t in ('T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7') if u03[t]['mark'] == 'alleged'] == ['T2', 'T3', 'T6', 'T7']
banks = list(csv.DictReader((M / 'APPENDIX_B.csv').open(encoding='utf-8')))
notes = collections.Counter(r['note'] for r in banks)
assert len(banks) == 45 and len({r['institution'] for r in banks}) == 45
assert notes == {'Paid': 12, 'No funds': 16, 'No accounts located': 5, 'No response': 5, 'Accounts closed': 4, 'Over Drawn amount': 2, '': 1}
assert sum(notes[k] for k in ('Paid', 'No funds', 'Accounts closed', 'Over Drawn amount')) == 34 and 35 + 14 == 49
for said in ('the report states two of the seven tactics as fact, and both are the processor\'s own acts',
             'at least 49 trade names on file with the state', 'The receiver wrote to 45 financial institutions, and 34 are marked',
             'S10.1 marks this complaint as alleging T2, T3, T6 and T7', 'Three marks are unclear.',
             'All three results fixed in advance as counting against the records occur here, at least in part.',
             'One result fits the records, by analogy only.',
             'A deposit linked to the underlying customer payment or to a reserve-release entry could distinguish them; '
             'seller and date alone could not. What the companies\' programs recorded is unknown.'):
    assert said in sbody, said
assert 'A payment record that keeps its seller and date would tell them apart' not in sbody
assert 'Three court records were then read against the specification (S10.2 to S10.4)' in sbody  # Supplement S12.9
assert body.count("One receiver's report describes four of the five tactics the records could expose, and three court records mark a limit") == 1 and "| One receiver's report describes four of the five tactics the records could expose; three court records mark a limit |" in sbody
assert 'tactics as fact' not in body  # the reports are not court findings
# Section 8.5's figures for the court records, against the first case's sheet and transcribed tables.
apex = {r['tactic'].split()[0]: r['stated'] for r in csv.DictReader((B / 'tools/receiver_report/FINDINGS.csv').open(encoding='utf-8'))}
stated_fact = {t for t in ('T1', 'T2', 'T3', 'T5', 'T6') if apex[t].startswith('yes')}
assert stated_fact == {'T1', 'T2', 'T5', 'T6'} and "One receiver's preliminary report describes four of the five tactics" in sbody
all_seven = {t for t in ('T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7') if apex[t].startswith('yes') or found[t]['stated'] == 'yes'}
assert len(all_seven) == 5  # "most of those tactics" in Sections 1 and 8.5
for said in ('57 nominee companies', 'refunds of 12.7 percent of sales beside chargebacks of 14.6', 'losses unseen for 17 months'):
    assert said in sbody, said  # Supplement S12.9
for said in ('57 nominee companies with 68 bank accounts', 'chargebacks of 14.6 percent of 2015 to 2018 sales and refunds of 12.7 percent',
             'The losses went undiscovered from August 2011 to January 2013'):
    assert said in sbody, said
assert 'with the kit of Supplement S7.1' in body and 'under the protocol of Supplement S10.3' in body
madera_note = (M / 'README.md').read_text(encoding='utf-8')
assert madera_note.index('## Changes after the protocol') > madera_note.index('Recorded by Claude (Anthropic), 22 November 2026.')
# Second-rater check of the links (Supplement S3): the stored answers reproduce the reported counts.
sys.path.insert(0, str(B / 'tools' / 'second_coder'))
from score import tally as rater_tally, kappa as rater_kappa
ra, rb, rc, rd, rdetail, rgot, rlabels, rpaper = rater_tally()
general = {'SIG-07', 'SIG-23', 'SIG-27', 'SIG-56', 'SIG-57', 'SIG-58'}
inference = {(x['mechanism'], x['signal_id']) for x in rows('S3_MECHANISM_SIGNAL_PAIRS.csv') if x['support_class'] == 'inference'}
assert (ra, rb, rc, ra + rb + rc + rd, len(rdetail)) == (49, 3, 70, 1360, 20) and f'{rater_kappa(ra, rb, rc, rd):.2f}' == '0.55'
assert sum(1 for x in rdetail if not x[3] and not x[4]) == 2
assert sum(1 for x in rdetail for sid in x[4] if sid in general) == 32
assert sum(1 for x in rdetail for sid in x[3] if (x[1], sid) in inference) == 2
assert sum(1 for l, m in rlabels.items() if m not in rpaper) == 5 and sum(1 for l, m in rlabels.items() if m not in rpaper and rgot[l][2].lower() == 'none') == 4
assert "made 49 of the paper's 52 links and 70 that the paper lacks (Cohen's kappa 0.55); two mechanisms matched exactly" in sbody
assert 'made 49 of 52 sampled links and 70 that the paper lacks' in body
# The 13 mechanisms first judged covered: the second rater's "missing record" answers match the record-gap labels.
from score import parse as rater_parse
rest_labels = json.loads((B / 'tools/second_coder/KEY_COVERED_REST.json').read_text())['labels']
rest_got = rater_parse((B / 'tools/second_coder/covered_rest/ANSWERS.txt').read_text(encoding='utf-8'), rest_labels)
missing = {m for l, m in rlabels.items() if m not in rpaper and rgot[l][2].lower() != 'none'} | {m for l, m in rest_labels.items() if rest_got[l][2].lower() != 'none'}
triaged = {x['ID'] for x in a if 'COVERED BY EXISTING DESIGN' in x['recorded_status']}
assert len(triaged) == 13 and len(rest_labels) == 8 and set(rest_labels.values()) | {m for m in rlabels.values() if m not in rpaper} == triaged
assert missing == {x['ID'] for x in a if x['disposition'] == 'record gap'} == {'MP-08', 'API-09', 'API-10', 'MP-11'}
assert {x['ID'] for x in a if x['disposition'] == 'covered'} == triaged - missing
f3 = rows('S2_F3_CROSSWALK.csv')
only = collections.Counter(tuple(sorted({lab.split(';')[-1].strip() for lab in re.findall(r'[A-Z]+-\d+ \(([^)]*)\)', x['mechanism_ids'])}))
                           for x in f3 if x['in_scope'] == 'yes' and x['retained'] == 'no')
assert only == {('covered',): 2, ('record gap',): 3, ('unreviewed',): 6, ('covered', 'unreviewed'): 3}, only
assert 'Two of the fourteen rest only on candidates judged covered by existing records' in sbody and 'Three rest only on candidates recorded as record gaps' in sbody
# Best retained coverage per in-scope F3 row: full, partial or none (S2.2 and Section 9.2).
def f3_best(x):
    if x['retained'] in ('no', '') or x['coverage'] == 'none': return 'none'
    if x['coverage'] == 'full' and (x['retained'] == 'yes' or 'Best retained coverage: partial' not in x['note']): return 'full'
    return 'partial'
f3_in = [x for x in f3 if x['in_scope'] == 'yes']
assert (len(f3), len(f3_in)) == (153, 110) and collections.Counter(map(f3_best, f3_in)) == {'full': 34, 'partial': 55, 'none': 21}
assert 'maps each of its 153 techniques' in sbody and 'Of the 110 within the product scope, a retained mechanism covers 34 fully and 55 in part' in sbody
assert '21 of its 110 in-scope techniques have no retained mechanism' in body

result = {'signals': 71, 'families': 12, 'pairs': 163, 'explicit_inference_pairs': 9, 'lineage': 'valid and acyclic',
          'source_directory': 61, 'source_join_rows': 126, 'allocation': dict(counts),
          'posting_priority': {'candidates': 24, 'tier1': 26, 'tier1_with_posting_topic': 23, 'their_links': 65}, 'functions': 24,
          'public_counterparts': dict(public), 'cited_works': 151, 'cited_in_manuscript': len(mkeys), 'cited_in_supplement': len(skeys), 'tables': 3, 'figures': 1,
          'synthetic': {'transactions': 400, 'chargebacks': 8, 'alerts': 14, 'overlap': 2, 'union': 20,
                        'chargeback_ratio': .02, 'broader_report_ratio': .05, 'undeduplicated_sum_rejected': .055,
                        'D_by_recording_account': by_recording['D'], 'D_by_transaction_attribution': by_attribution['D'],
                        'clopper_pearson_and_fisher': f'intervals match Supplement S6; Fisher two-sided p = {fisher_p:.4f}'},
          'bib_parser_checked': parsed is not None, 'private_content_and_dash_screen': f'passed ({screened} files)',
          'relative_links_checked': checked_links, 'section_links_checked': checked_anchors, 'outcome_record_conformance': outcome,
          'as_of_example': 'later-known edge excluded; earlier onset unresolved',
          'evaluation_sizing': {'evaluations': 9, 'confirmatory': 4, 'all_confirmatory_pass_at_least': 0.72, 'e8_false_exonerations_for_1_percent': n_fe,
                                'e8_for_93_percent_power_at_0.1_percent': n_pow, 'e8_drafts_at_5_percent': e8_drafts, 'e8_days_at_20_a_day': e8_days},
          'mode': 'sources only; generated bibliographies not compared' if SOURCES_ONLY else 'full',
          'scope': 'Artifact integrity and hypothetical arithmetic only; not source proof or system evaluation.'}
print(json.dumps(result, indent=2))
