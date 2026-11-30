"""Show that JOURNAL_BUILD.py's text and numbering checks fail when the journal copy differs from the source.
Needs Pandoc only."""
import importlib.util, copy, json
from pathlib import Path
spec = importlib.util.spec_from_file_location('jb', Path(__file__).resolve().parents[1] / 'JOURNAL_BUILD.py')
jb = importlib.util.module_from_spec(spec); spec.loader.exec_module(jb)

src = jb.pandoc_json(jb.source_text())
real = jb.pandoc_json


def with_change(change):
    def fake(text, mode=None):
        doc = real(text, mode)
        if mode: change(doc)
        return doc
    jb.pandoc_json = fake
    try:
        return jb.text_check(src, 'preprint')
    finally:
        jb.pandoc_json = real


def first(doc, t, pred=lambda b: True):
    return next(b for b in doc['blocks'] if b['t'] == t and pred(b))


# Unchanged: passes.
_, _, diff, problems, *_ = jb.text_check(src, 'preprint')
assert not diff and not problems, 'unchanged copy should pass'

# One word changed in a paragraph: the text check fails.
def word(doc):
    p = first(doc, 'Para', lambda b: any(x['t'] == 'Str' and x['c'] == 'chargeback' for x in b['c']))
    next(x for x in p['c'] if x['t'] == 'Str' and x['c'] == 'chargeback')['c'] = 'chargebacks'
_, _, diff, _, *_ = with_change(word)
assert any('chargebacks' in l for l in diff), 'a changed word must fail the text check'

# A paragraph dropped: the text check fails.
def drop(doc):
    i = next(i for i, b in enumerate(doc['blocks']) if b['t'] == 'Para' and i > 10)
    doc['blocks'].pop(i)
_, _, diff, _, *_ = with_change(drop)
assert diff, 'a dropped paragraph must fail the text check'

# A citation key changed: the text check fails.
def cite(doc):
    for b in doc['blocks']:
        for x in b['c'] if b['t'] == 'Para' else []:
            if x['t'] == 'Cite':
                x['c'][0][0]['citationId'] = 'Changed2026'; return
_, _, diff, _, *_ = with_change(cite)
assert any('Changed2026' in l for l in diff), 'a changed citation key must fail the text check'

# A heading whose printed number would differ from the typed one: the numbering check fails.
def number(doc):
    h = [b for b in doc['blocks'] if b['t'] == 'Header' and 'unnumbered' not in b['c'][1][1]]
    h[1]["c"][1][1].append('unnumbered')  # the template would then renumber every later heading
    h[1]["c"][1][2] = [kv for kv in h[1]['c'][1][2] if kv[0] != 'typed-number']
_, _, diff, problems, *_ = with_change(number)
assert problems, 'a numbering shift must fail the numbering check'

# Removal entries: one that matches twice is refused.
units = jb.source_units(src)
orig = (jb.B / 'SOURCE' / 'anonymize.txt').read_text(encoding='utf-8')
try:
    (jb.B / 'SOURCE' / 'anonymize.txt').write_text('block: The\n', encoding='utf-8')
    try:
        jb.apply_removals(units); raise SystemExit('an ambiguous removal must be refused')
    except AssertionError:
        pass
finally:
    (jb.B / 'SOURCE' / 'anonymize.txt').write_text(orig, encoding='utf-8')

# A removal entry that no longer matches the source is refused, so a reworded sentence cannot stay in by accident.
try:
    (jb.B / 'SOURCE' / 'anonymize.txt').write_text('text: This sentence is not in the source.\n', encoding='utf-8')
    try:
        jb.apply_removals(units); raise SystemExit('a removal that matches nothing must be refused')
    except AssertionError:
        pass
finally:
    (jb.B / 'SOURCE' / 'anonymize.txt').write_text(orig, encoding='utf-8')

# Identifying strings: each sentinel is its DOI as norm() writes it, and the real anonymous copy has none.
assert jb.FORBIDDEN == ['matkowsky'] + [jb.norm(d) for d in jb.DOIS] and len(jb.DOIS) == 2
assert all(f == jb.norm(f) and f.startswith('105281zenodo') for f in jb.FORBIDDEN[1:])
_, anon_units, *_ = jb.text_check(src, 'anonymous')
assert jb.anonymous_leaks(anon_units) == [], 'the anonymous copy must carry no identifying string'
# A second mention of either DOI, however it is worded, or of the surname, is caught. The author block is not text.
for leak, found in (('The data are at https://doi.org/10.5281/zenodo.23772005.', jb.FORBIDDEN[1]),
                    ('See DOI 10.5281/zenodo.23772006 for version 1.0.', jb.FORBIDDEN[2]),
                    ('Deposited as 10.5281 / Zenodo. 23772005 last year.', jb.FORBIDDEN[1]),
                    ('See github.com/matkowsky/payment-fraud.', 'matkowsky')):
    assert jb.anonymous_leaks(anon_units + [('para', leak)]) == [found], leak
assert jb.anonymous_leaks([anon_units[0], ('para', 'Jonathan Matkowsky'), ('para', 'Jonathan@matkowsky.com')]) == []

# Anonymous supplement: only the byline and the status line go; a reordered opening is refused.
manuscript = '# Title\n\nA. Author\n\nCity.\n'
text, author, status = jb.strip_byline('# Supplement\n\nA. Author\n\n1 January 2026 · Draft\n\nBody text.\n', manuscript)
assert (text, author, status) == ('# Supplement\n\nBody text.\n', 'A. Author', '1 January 2026 · Draft')
for bad in ('# Supplement\n\n1 January 2026 · Draft\n\nA. Author\n\nBody text.\n',  # status before byline
            '# Supplement\n\nA. Author\n\nBody text.\n',                              # no status line
            '# Supplement\n\nB. Other\n\n1 January 2026 · Draft\n\nBody text.\n'):   # not the manuscript's byline
    try:
        jb.strip_byline(bad, manuscript); raise SystemExit('an opening without byline then status line must be refused')
    except AssertionError:
        pass

# Any other difference between the two TeX files is reported.
assert jb.tex_removals('a\n\nb\nc\n', 'a\nB\n') == (['b', 'c'], ['B'])

# The real supplement passes, and one changed word in the anonymous copy fails.
lines, failed = jb.anonymous_supplement(check_only=True)
assert not failed, lines
real_tex = jb.article_tex
def altered(text, stem, author=None):
    tex = real_tex(text, stem, author)
    if author is None: tex.write_text(tex.read_text(encoding='utf-8').replace('chargeback', 'chargebacks', 1), encoding='utf-8')
    return tex
jb.article_tex = altered
try:
    assert jb.anonymous_supplement(check_only=True)[1], 'a changed word in the anonymous supplement must fail'
finally:
    jb.article_tex = real_tex

# PDF text: the first page's author address, read after the page's last line, must not split a paragraph
# that continues on page 2. Elsewhere, a line that starts the same way is kept.
heads = {jb.norm('Title'), ''}
page1 = 'Title\nFirst half of a paragraph\nAuthor’s address: A. Author, City, a@example.com.\n'
page2 = 'Title\n2\nsecond half of it.\n'
text = jb.norm('\n'.join(jb.clean_page(p, n, heads) for n, p in enumerate([page1, page2], 1)))
assert jb.norm('First half of a paragraph second half of it.') in text, text
assert jb.norm('Author’s address:') not in text
assert jb.norm('Author’s address: kept') in jb.norm(jb.clean_page('Body\nAuthor’s address: kept\n', 2, heads))
print('OK')
