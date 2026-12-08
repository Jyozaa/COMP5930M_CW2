import fitz, json, base64
from pathlib import Path
for name in ['gpt_copy_cw2.pdf','Scientific_Computation_CW2_Maths_Audited.pdf','materials/JHK_CW1.pdf']:
 d=fitz.open(name)
 stem=Path(name).stem
 Path('build/inspection/'+stem+'.txt').write_text('\n'.join(f'\nPAGE {i+1}\n'+p.get_text() for i,p in enumerate(d)))
 print(name,len(d))
 for i,p in enumerate(d):
  p.get_pixmap(matrix=fitz.Matrix(1.25,1.25)).save(f'build/inspection/{stem}-{i+1}.png')
for p in Path('materials').rglob('*.ipynb'):
 nb=json.loads(p.read_text()); out=[]
 for i,c in enumerate(nb['cells']):
  out.append(f"CELL {i} {c['cell_type']}\n"+''.join(c['source']))
  for o in c.get('outputs',[]):
   if 'text' in o: out.append('OUTPUT\n'+''.join(o['text']))
   if 'data' in o:
    out.append('OUTPUT\n'+''.join(o['data'].get('text/plain',[])))
    if 'image/png' in o['data']:
     data=o['data']['image/png']
     if isinstance(data,list): data=''.join(data)
     Path(f'build/inspection/{p.stem}-cell{i}.png').write_bytes(base64.b64decode(data))
 Path('build/inspection/'+p.stem+'.txt').write_text('\n\n'.join(out))
for p in Path('materials').rglob('*.pdf'):
 if p.name=='JHK_CW1.pdf': continue
 d=fitz.open(p)
 Path('build/inspection/'+p.stem+'.txt').write_text('\n'.join(f'\nPAGE {i+1}\n'+pg.get_text() for i,pg in enumerate(d)))
