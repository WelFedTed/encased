"""Write research/names.txt (every model name) and research/existing.txt (fits already recorded) for research agents.
Run from the repo root after build/build.py: python research/tools/make_lists.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
d = json.load(open(os.path.join(ROOT, 'data.json'), encoding='utf-8'))
names = sorted({m for g in d['groups'] for m in g['models']})
open(os.path.join(ROOT, 'research', 'names.txt'), 'w', encoding='utf-8').write('\n'.join(names) + '\n')
f = json.load(open(os.path.join(ROOT, 'build', 'fits.json'), encoding='utf-8'))
with open(os.path.join(ROOT, 'research', 'existing.txt'), 'w', encoding='utf-8') as o:
    for e in f:
        tag = 'WEAK ' if e.get('weak') else '' if e['fit'] == 'same' else e['fit'].upper() + ' '
        o.write(tag + ' | '.join(e['models']) + '\n')
print(len(names), 'names,', len(f), 'fits')
