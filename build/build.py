"""Build data.json, the case fit catalogue, from its sources.

  python build/build.py

Sources, in order:
  1. ds/devices.json   every model on tempered.info plus flip and feature phones (refresh with tools/sync_devices.py)
  2. build/extra.txt   hand-researched laptops and earbuds
  3. build/fits.json   seller listings that show models share one case

Every model starts in a case group of its own. Models are merged only by a "same" finding in build/fits.json:
a case maker or seller lists them together. A finding marked "weak" (one listing that disagrees with the rest)
is shown as a note but doesn't merge anything. A "oneway" finding (the "cases" models' cases also fit the "also"
models, but not the other way round, e.g. a bigger camera bump) never merges: the "also" models keep their own group
and are also listed, as guests, in the "cases" models' group. A "both" finding adds an extra group listing its models,
each of which keeps its own group (for cases that fit all of them, when other cases fit one only).
"""
import json, os, re, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DS = json.load(open(os.path.join(ROOT, 'ds', 'devices.json'), encoding='utf-8'))

CATBASE = {'Misc': 0, 'Phone': 1000, 'Tablet': 2000, 'Wearable': 3000, 'Handheld': 4000, 'Laptop': 5000, 'Earbuds': 6000}
TYPE = {'L': 'Laptop', 'E': 'Earbuds'}

# Brand codes and notes. tempered's notes are about glass, so only what still holds for cases is kept.
NEW_BRANDS = [['BEA', 'Beats', 'Beats earbuds (Apple owns Beats)']]
brands = {}
for code, name, note in DS['brands'] + NEW_BRANDS:
    keep = [s for s in re.split(r'\. ', note or '') if re.search(r'approximate|rebadge|owns|are under', s, re.I)]
    brands[code] = [code, name, '. '.join(keep)]
brands['APP'][2] = 'iPhone, iPad, Apple Watch, iPod, MacBook and AirPods'
brands['SAM'][2] = 'Galaxy phones, Galaxy Tab, Galaxy Watch, Gear and Galaxy Buds'

# 1-2. Models: [brand, name, device, released, model numbers, screen, body, glass group, foldable]
models = [list(d) for d in DS['devices']]
for line in open(os.path.join(ROOT, 'build', 'extra.txt'), encoding='utf-8'):
    line = line.strip()
    if not line or line.startswith('#'): continue
    when, t, code, name, codes, screen, body = line.split('|')
    if code not in brands: sys.exit(f'extra.txt: unknown brand code {code} for {name}')
    models.append([code, name, TYPE[t], when, codes, screen, body, '', False])
by = {}
for i, m in enumerate(models):
    if m[1] in by: sys.exit(f'Two models are called {m[1]!r}')
    by[m[1]] = i

# 3. Seller findings
fits = json.load(open(os.path.join(ROOT, 'build', 'fits.json'), encoding='utf-8'))
parent = list(range(len(models)))
def find(i):
    while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
    return i
for f in fits:
    if f['fit'] not in ('same', 'oneway', 'both'): sys.exit(f'fits.json: unknown fit {f["fit"]}')
    if f['fit'] == 'oneway' and set(f['cases'] + f['also']) != set(f['models']): sys.exit(f'fits.json: oneway {f["models"]} needs cases + also = models')
    missing = [m for m in f['models'] if m not in by]
    if missing: sys.exit(f'fits.json: no model called {missing}')
    if f['fit'] == 'same' and not f.get('weak'):
        ids = [by[m] for m in f['models']]
        for j in ids[1:]: parent[find(j)] = find(ids[0])
members = collections.defaultdict(list)
for i in range(len(models)): members[find(i)].append(i)


# Fit tags: why a case for a near twin might not fit
def tags(m):
    brand, name, dev, *_ , fold = m
    t = []
    if re.match(r'iPhone (1[2-9]|Air)\b', name) and not re.search(r'\b16e\b', name): t.append('magsafe')
    if re.match(r'iPhone (15 Pro|1[6-9]|Air)\b', name): t.append('action')
    if re.match(r'iPhone (1[6-9]|Air)\b', name) and not re.search(r'\d+e\b', name): t.append('camctl')
    if re.match(r'Galaxy (Note|S2[2-5] Ultra)', name) and dev == 'Phone': t.append('spen')
    if re.match(r'Nintendo Switch', name): t.append('joycon')
    if fold: t.append('foldable')
    if dev not in ('Earbuds',) and not m[6]: t.append('measure')
    return t


groups = []
for ids in members.values():
    ids.sort(key=lambda i: (models[i][3] or '9999', models[i][1]))
    ms = [models[i] for i in ids]
    names = {m[1] for m in ms}
    # A one-way fit's note and sources go on the group of the models whose cases fit both (see guests below)
    found = [f for f in fits if f['fit'] != 'both' and names & set(f['cases'] if f['fit'] == 'oneway' else f['models'])]
    note = '. '.join(dict.fromkeys(f['note'] for f in found if f.get('note')))
    srcs = [[s['name'], s['url']] for f in found for s in f['sources']]
    srcs = [list(x) for x in dict.fromkeys(map(tuple, srcs))]
    tg = [t for t in ['magsafe', 'camctl', 'action', 'spen', 'joycon', 'foldable', 'measure'] if any(t in tags(m) for m in ms)]
    groups.append(dict(brand=ms[0][0], brands=list(dict.fromkeys(m[0] for m in ms)), device=ms[0][2],
                       check='Shared' if len(ms) > 1 else 'Single', note=note,
                       models=[m[1] for m in ms], released=[m[3] for m in ms], codes=[m[4] for m in ms],
                       screens=[m[5] for m in ms], dims=[m[6] for m in ms], glass=[('P-' + m[7] if m[7] and not m[7].startswith('P-') else m[7]) for m in ms],
                       sources=srcs, tags=tg))

# A "both" fit adds a group of its own, listing models that each keep their own group too (e.g. cases with a plain
# camera cutout fit the 12 mini and 13 mini, while cases with lens holes fit one only)
for f in fits:
    if f['fit'] != 'both': continue
    home0 = {m: g for g in groups if not g.get('_both') for m in g['models']}
    own = [home0[m] for m in f['models']]
    rows = [(o, o['models'].index(m)) for m, o in zip(f['models'], own)]
    groups.append(dict(brand=own[0]['brand'], brands=list(dict.fromkeys(b for o in own for b in o['brands'])), device=own[0]['device'],
                       check='Shared', note=f.get('note', ''), _both=True,
                       **{k2: [o[k2][i] for o, i in rows] for k2 in ('models', 'released', 'codes', 'screens', 'dims', 'glass')},
                       sources=[[x['name'], x['url']] for x in f['sources']], tags=list(dict.fromkeys(t for o in own for t in o['tags']))))

# Number oldest first within each brand and device type
groups.sort(key=lambda g: (g['brand'], CATBASE[g['device']], min(r or '9999' for r in g['released']), g['models'][0]))
# Hand-picked exceptions to that order: the groups these two models belong to trade places
SWAP = [('iPhone 6 Plus', 'iPhone 7')]  # keeps the two Plus groups (6 Plus to 8 Plus) next to each other
for a, b in SWAP:
    i, j = (next(n for n, g in enumerate(groups) if not g.get('_both') and m in g['models']) for m in (a, b))
    groups[i], groups[j] = groups[j], groups[i]
count = collections.Counter()
for g in groups:
    k = (g['brand'], g['device'])
    count[k] += 1
    # C- marks a case group, so codes never clash with tempered.info's P- screen protector groups
    g['id'] = f"C-{g['brand']}-{CATBASE[g['device']] + count[k]:04d}"
    if count[k] > 999: sys.exit(f'More than 999 {g["device"]} groups for {g["brand"]}')
    g['brand'] = brands[g['brand']][1]

# One-way fits: the "also" models keep their own group and are listed as guests in the group whose cases also fit them
home = {m: g for g in groups if not g.get('_both') for m in g['models']}
for g in groups:
    if not g.pop('_both', None): continue
    g['also'] = [[m, home[m]['id']] for m in g['models']]
    which = f"both the {' and the '.join(g['models'])}" if len(g['models']) == 2 else f"all of the {', '.join(g['models'])}"
    for o in {id(home[m]): home[m] for m in g['models']}.values():  # once per group, though it may hold several of them
        o['note'] = '. '.join(filter(None, [f"Cases that fit {which} are in {g['id']}", o['note']]))
for f in fits:
    if f['fit'] != 'oneway': continue
    g = home[f['cases'][0]]
    for m in f['also']:
        own = home[m]; i = own['models'].index(m)
        for k2 in ('models', 'released', 'codes', 'screens', 'dims', 'glass'): g[k2].append(own[k2][i])
        g.setdefault('also', []).append([m, own['id']])
        own['note'] = '. '.join(filter(None, [f"{' and '.join(f['cases'])} cases also fit the {m}: see {g['id']}", own['note']]))
    g['check'] = 'Shared'
# List every member oldest first, guests included. Done after numbering, so it never changes a code
for g in groups:
    cols = ('models', 'released', 'codes', 'screens', 'dims', 'glass')
    order = sorted(range(len(g['models'])), key=lambda i: (g['released'][i] or '9999', g['models'][i]))
    for k2 in cols: g[k2] = [g[k2][i] for i in order]
    if 'also' in g: g['also'].sort(key=lambda a: g['models'].index(a[0]))
for g in groups:
    for k2 in ('codes', 'screens', 'dims', 'glass', 'sources', 'tags', 'note'):
        if not any(g[k2]) if isinstance(g[k2], list) else not g[k2]: del g[k2]
groups.sort(key=lambda g: g['id'])

used = {b for g in groups for b in g['brands']}
out = dict(brands=[brands[c] for c in sorted(brands) if c in used], groups=groups)
with open(os.path.join(ROOT, 'data.json'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('{"brands":[\n' + ',\n'.join(json.dumps(b, ensure_ascii=False) for b in out['brands']) + '],\n"groups":[\n'
            + ',\n'.join(json.dumps(g, ensure_ascii=False) for g in groups) + ']}\n')
shared = sum(g['check'] == 'Shared' for g in groups)
print(f'{len(groups)} case groups, {len(models)} models, {len(used)} brands, {shared} shared by sellers')
