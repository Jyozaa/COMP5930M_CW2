"""Extract exact source functions and embed them inside the report's lstlistings."""
import ast
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SPECS = {
    'fun_burgers': ('fun_burgers.py', ['fun_burgers'],
                    ['import numpy as np'], 'exercise1.tex'),
    'laplacianMatrix': ('diffusion.py', ['indexFD', 'laplacianMatrix'],
                        ['import numpy as np', 'import scipy as sp'], 'exercise2.tex'),
    'source_function': ('diffusion.py', ['source_function'], [], 'exercise2.tex')}


def excerpts():
    for name, (module, functions, imports, section) in SPECS.items():
        text = (ROOT/'src'/module).read_text()
        tree = ast.parse(text)
        nodes = [node for node in tree.body
                 if isinstance(node, (ast.FunctionDef, ast.Import))]
        parts = []
        for statement in imports:
            assert any(ast.get_source_segment(text, n)==statement for n in nodes)
            parts.append(statement)
        if imports:
            pass
        for func in functions:
            node = next(n for n in nodes if isinstance(n, ast.FunctionDef) and n.name==func)
            parts.append(ast.get_source_segment(text, node))
        yield name, '\n\n'.join(parts).strip()+'\n', section


def sync(check=False):
    for name, excerpt, section in excerpts():
        code = ROOT/'answers'/'code'/(name+'.py')
        tex = ROOT/'answers'/'sections'/section
        start = '% BEGIN GENERATED '+name+'\n'
        end = '% END GENERATED '+name
        source = tex.read_text()
        pattern = (re.escape(start) + r'(\\begin\{lstlisting\}\[[^\n]*\]\n)'
                   + r'(.*?)' + r'(\\end\{lstlisting\}\n)' + re.escape(end))
        match = re.search(pattern, source, re.S)
        assert match, f'Missing listing markers for {name}'
        block = start + match[1] + excerpt + match[3] + end
        if check:
            assert code.read_text()==excerpt, f'Stale excerpt {name}'
            assert match[2]==excerpt, f'Stale embedded listing {name}'
        else:
            code.write_text(excerpt)
            updated, count = re.subn(pattern, lambda m: block, source, flags=re.S)
            assert count==1
            tex.write_text(updated)
    print('Exact source excerpts '+('verified.' if check else 'synchronised.'))


if __name__ == '__main__':
    import sys
    sync(check='--check' in sys.argv)
