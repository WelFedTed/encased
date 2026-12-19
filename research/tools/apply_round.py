import json, os, sys, importlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rounds')); R=importlib.import_module(sys.argv[1]).R
names=set(l.rstrip('\n') for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'names.txt'), encoding='utf-8'))
f=json.load(open('build/fits.json',encoding='utf-8'))
keys={frozenset(e['models']):e for e in f}
bad=[]; add=[]; up=0
for ms,w,src,note in R:
  miss=[m for m in ms if m not in names]
  if miss: bad.append(miss); continue
  k=frozenset(ms)
  if k in keys:
    e=keys[k]
    if e.get('weak') and not w: e.pop('weak'); e['sources']=src; e['note']=note; up+=1
    continue
  if not w:
    for e in list(f):
      if e.get('weak') and set(e['models'])<=k: f.remove(e); up+=1
  e={"models":ms,"fit":"same"}
  if w: e['weak']=True
  e['sources']=src; e['note']=note; f.append(e); add.append(e)
print('missing',bad); print('added',len(add),'strong',sum(1 for e in add if not e.get('weak')),'upgraded',up)
open('build/fits.json','w',encoding='utf-8',newline='\n').write('[\n'+',\n'.join(json.dumps(e,ensure_ascii=False) for e in f)+'\n]\n')
