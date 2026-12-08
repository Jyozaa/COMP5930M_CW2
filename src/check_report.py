"""Verify the compiled report, its dependencies and displayed numerical values."""
import ast
import json
import hashlib
from pathlib import Path
import re
import unicodedata
import pymupdf
from sync_listings import sync
from report_numbers import report_values, formatted_values, numbers_tex

ROOT = Path(__file__).resolve().parents[1]


def check():
    sync(check=True)
    summary = json.loads((ROOT/'results'/'summary.json').read_text())
    validation = json.loads((ROOT/'results'/'validation.json').read_text())
    assert validation['all_passed']
    pdf = ROOT/'answers'/'main.pdf'
    doc = pymupdf.open(pdf)
    assert 1 <= len(doc) <= 10
    rendered = ROOT/'build'/'report_pages'
    rendered.mkdir(parents=True, exist_ok=True)
    texts = []
    boundary_issues = []
    for k, page in enumerate(doc):
        text = re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', page.get_text()))
        texts.append(text)
        assert len(text) > 100
        page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5)).save(rendered/f'page-{k+1:02}.png')
        for block in page.get_text('dict')['blocks']:
            if 'lines' not in block:
                continue
            for line in block['lines']:
                for span in line['spans']:
                    x0, y0, x1, y1 = span['bbox']
                    if x0 < 15 or x1 > page.rect.width-15 or y0 < 15 or y1 > page.rect.height-15:
                        boundary_issues.append([k+1, span['text']])
    assert not boundary_issues, boundary_issues
    all_text = '\n'.join(texts)
    assert '??' not in all_text
    assert '% BEGIN GENERATED' not in all_text
    assert all(f'Listing {n}:' in all_text for n in [1, 2, 3])
    assert all(f'Figure {n}:' in all_text for n in range(1, 7))
    assert all(f'Table {n}:' in all_text for n in [1, 2])
    assert 'substantial generative AI assistance' in all_text
    displayed = {}
    for name, r in summary['newton'].items():
        if r['converged']:
            for key in ['p0', 'p1', 'speed']:
                value = f'{r[key]:.6f}'
                assert value in all_text, (name, key, value)
                displayed[f'{name}.{key}'] = value
            assert str(r['total_updates']) in all_text
    for name, r in summary['cg'].items():
        assert str(r['iterations']) in all_text
        assert f"{r['max_u']:.6f}" in all_text
    # Check all displayed experimental macros against this run, including
    # unstable diagnostics. Never compare with another environment's mantissas.
    formatted = formatted_values(report_values())
    assert (ROOT/'answers/sections/numbers.tex').read_text() == numbers_tex(formatted)
    assert json.loads((ROOT/'results/report_values.json').read_text()) == formatted
    sections = '\n'.join(path.read_text() for path in
                         (ROOT/'answers/sections').glob('*.tex')
                         if path.name != 'numbers.tex')
    compact = re.sub(r'\s+', '', all_text).replace('−', '-')
    for command, key in re.findall(r'\\(val|six|four|two|sci)\{([^}]+)\}', sections):
        style = 'plain' if command == 'val' else command
        expected = formatted[key][style]
        if style == 'sci':
            expected = expected.replace(r'\times', '×').replace('{', '').replace('}', '').replace('^', '')
        assert expected in compact, (key, style, expected)
        displayed[key+':'+style] = formatted[key][style]
    artifacts = json.loads((ROOT/'results/experiment_artifacts.json').read_text())
    for relative, digest in artifacts.items():
        assert hashlib.sha256((ROOT/relative).read_bytes()).hexdigest() == digest, relative
    # A failed run must not acquire a final-time position or speed.
    for record in summary['newton'].values():
        if not record['converged']:
            assert record['p1'] is None and record['speed'] is None
            assert record['last_residual'] > record['tol']
    # Check the stated location of the isotropic plot after compilation.
    previous = next(i for i, t in enumerate(texts) if 'on the following page shows the solution surface' in t)
    following = next(i for i, t in enumerate(texts) if 'Figure 4:' in t)
    assert following == previous+1
    aniso_previous = next(i for i, t in enumerate(texts)
                          if 'on the following page shows both requested' in t)
    aniso_following = next(i for i, t in enumerate(texts) if 'Figure 5:' in t)
    assert aniso_following == aniso_previous+1
    for number in [1, 2, 3, 6]:
        description = next(i for i, t in enumerate(texts) if f'Figure {number} below' in t)
        caption = next(i for i, t in enumerate(texts) if f'Figure {number}:' in t)
        assert description == caption
    # Ensure all paths can be resolved using only the answers directory.
    deps = []
    for path in (ROOT/'answers').rglob('*.tex'):
        content = path.read_text()
        assert '\u2014' not in content
        assert '\\lstinputlisting' not in content
        for target in re.findall(r'\\input\{([^}]+)\}', content):
            target = target if target.endswith('.tex') else target+'.tex'
            assert (ROOT/'answers'/target).exists(), target
            deps.append(target)
        for target in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', content):
            assert (ROOT/'answers'/target).exists(), target
            deps.append(target)
    for path in list((ROOT/'src').glob('*.py'))+list((ROOT/'answers'/'code').glob('*.py')):
        ast.parse(path.read_text())
    # Resolve scientific macros against the saved outputs, not hand-edited copies.
    section_text = '\n'.join(p.read_text() for p in (ROOT/'answers'/'sections').glob('*.tex'))
    nums = (ROOT/'answers'/'sections'/'numbers.tex').read_text()
    for macro in re.findall(r'\\(?:sci|six|four|two|val)\{([^}]+)\}', section_text):
        assert r'\csname '+macro in nums, macro
    log = (ROOT/'build'/'main.log').read_text()
    assert 'Overfull' not in log
    assert 'undefined' not in log.lower()
    result = dict(pages=len(doc), listings=3, figures=6, tables=2,
                  all_numerical_checks_passed=True, exact_excerpts=True,
                  standalone_answers_dependencies=sorted(set(deps)),
                  figure_following_page_statement=True,
                  page_boundary_issues=boundary_issues,
                  no_overfull_boxes=True, no_undefined_references=True,
                  displayed_saved_values=displayed,
                  saved_experiments_and_figures_match_hashes=True,
                  all_automatic_document_checks_passed=True)
    (ROOT/'results'/'document_checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    print(f'Rendered all {len(doc)} pages in {rendered}')


if __name__ == '__main__':
    check()
