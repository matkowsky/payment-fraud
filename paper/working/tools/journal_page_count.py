"""Count the anonymous manuscript's pages in a double-spaced journal layout.

Usage (from paper/working):
    python3 tools/journal_page_count.py [--stretch 1.667] [--out build/pagecount]

Recipe, so a reported page count can be reproduced:
- Source: SOURCE/manuscript.md with the removals in SOURCE/anonymize.txt applied and the byline
  (author and correspondence lines) removed, as in the anonymous review copy. The declarations
  that remain (use of generative AI, data and code availability, funding, ethics) are counted.
- Pandoc with citeproc, REFERENCES.json and SOURCE/references.csl; SOURCE/journal_review.lua and SOURCE/header.tex.
- XeLaTeX, article class, US Letter, 12 pt Latin Modern, 1-inch margins.
- Line spacing: setspace stretch 1.667 is LaTeX's standard double spacing (\\doublespacing at 12 pt);
  --stretch 2 gives a stricter reading.
The script prints the Pandoc and XeLaTeX versions, the page count, the page on which the references
begin and the number of text lines on the last page.
"""
import argparse, re, subprocess, sys
from pathlib import Path

B = Path(__file__).resolve().parents[1]


def anonymous_source():
    text = (B / 'SOURCE' / 'manuscript.md').read_text(encoding='utf-8')
    lines = text.split('\n')
    assert lines[0].startswith('# ') and lines[1] == '' and lines[3] == '' and lines[5] == ''
    # Byline (line 3), correspondence (line 5) and dated status line (line 7) are removed.
    lines = [lines[0]] + lines[8:]
    text = '\n'.join(lines)
    for entry in (B / 'SOURCE' / 'anonymize.txt').read_text(encoding='utf-8').splitlines():
        if not entry or entry.startswith('#') or entry.startswith('status:'):
            continue
        kind, value = entry.split(': ', 1)
        if kind == 'block':
            hits = [p for p in text.split('\n\n') if p.startswith('**' + value + '**')]
            assert len(hits) == 1, entry
            text = text.replace('\n\n' + hits[0], '', 1)
        elif kind == 'text':
            assert text.count(value) == 1, entry
            text = text.replace(' ' + value, '', 1) if (' ' + value) in text else text.replace(value, '', 1)
        else:
            raise SystemExit('unknown anonymize entry: ' + entry)
    text = re.sub(r'\]\(\.\./', '](', text)
    return text + '\n\n## References\n\n::: {#refs}\n:::\n'


def run(args):
    r = subprocess.run(args, cwd=B, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode:
        raise SystemExit(' '.join(args) + '\n' + r.stdout[-4000:])
    return r.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stretch', default='1.667')
    ap.add_argument('--out', default='build/pagecount')
    a = ap.parse_args()
    out = (B / a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    src = out / 'anonymous_manuscript.md'; src.write_text(anonymous_source(), encoding='utf-8')
    tex = out / 'pagecount.tex'
    run(['pandoc', str(src), '-f', 'markdown-implicit_figures', '--citeproc', '--bibliography=REFERENCES.json',
         '--csl=SOURCE/references.csl', '-t', 'latex', '--standalone', '--lua-filter=SOURCE/journal_review.lua',
         '--include-in-header=SOURCE/header.tex', '-V', 'documentclass=article', '-V', 'papersize=letter',
         '-V', 'fontsize=12pt', '-V', 'geometry:margin=1in', '-V', 'mainfont=lmroman10-regular.otf',
         '-V', 'mainfontoptions=BoldFont=lmroman10-bold.otf,ItalicFont=lmroman10-italic.otf,BoldItalicFont=lmroman10-bolditalic.otf',
         '-V', 'sansfont=lmsans10-regular.otf', '-V', 'monofont=lmmono10-regular.otf',
         '-V', 'mathfont=latinmodern-math.otf', '-V', 'linestretch=' + a.stretch, '-o', str(tex)])
    for _ in range(2):
        run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', '-output-directory=' + str(out), str(tex)])
    pdf = out / 'pagecount.pdf'
    pages = int(re.search(r'Pages:\s+(\d+)', run(['pdfinfo', str(pdf)])).group(1))
    ref_page = None
    for p in range(1, pages + 1):
        t = run(['pdftotext', '-f', str(p), '-l', str(p), '-layout', str(pdf), '-'])
        if re.search(r'^\s*References\s*$', t, re.M):
            ref_page = p; break
    last = run(['pdftotext', '-f', str(pages), '-l', str(pages), '-layout', str(pdf), '-'])
    print(run(['pandoc', '--version']).splitlines()[0])
    print(run(['xelatex', '--version']).splitlines()[0])
    print(f'stretch={a.stretch} pages={pages} references_begin_on_page={ref_page} '
          f'text_lines_on_last_page={sum(1 for l in last.splitlines() if l.strip())}')
    print('pdf:', pdf)


if __name__ == '__main__':
    main()
