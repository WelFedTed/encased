"""Refresh ds/devices.json from a tempered checkout.

  python tools/sync_devices.py ../tempered

Takes every model from tempered's data.json (phones, tablets, wearables, handhelds, iPods), with its brand,
release month, model numbers, screen size, body size and tempered glass group, then adds the flip and feature
phones tempered leaves out, from the GSMArena catalogue snapshot in tempered's ds/ folder.
Each device is [brand code, name, device type, released, model numbers, screen, body, glass group, foldable].
"""
import json, os, re, sys

TEMPERED = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '../tempered')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(TEMPERED, 'build2'))
from classify import classify, date  # noqa: E402

d = json.load(open(os.path.join(TEMPERED, 'data.json'), encoding='utf-8'))
brands = {b[0]: b for b in d['brands'] if b[0] != 'UNI'}
# Brand names as they start model names ("Nokia / HMD" -> Nokia, HMD), for groups that span brands
starts = {c: [w.strip().lower() for w in b[1].split('/')] for c, b in brands.items()}


# Round watches that tempered files under universal glass (UNI), by the first word of their name
FIRST = {'Garmin': 'GAR', 'Huawei': 'HUA', 'Amazfit': 'AMF', 'Galaxy': 'SAM', 'Gear': 'SAM', 'Xiaomi': 'XIA', 'Redmi': 'XIA',
         'Polar': 'POL', 'Suunto': 'SUU', 'Honor': 'HON', 'Coros': 'COR', 'OnePlus': 'ONE', 'LG': 'LGE', 'Realme': 'REA',
         'TicWatch': 'TIC', 'Oppo': 'OPP', 'Fossil': 'FOS', 'Skagen': 'FOS', 'vivo': 'VIV', 'Allview': 'ALL', 'ZTE': 'ZTE',
         'Asus': 'ASU', 'Ulefone': 'ULE', 'Moto': 'MOT', 'Nothing': 'NTH', 'Cubot': 'CUB', 'Gionee': 'GIO', 'HMD': 'NOK',
         'Intex': 'INX', 'Sony': 'SON'}


def model_brand(g, name):
    if g['brands'] == ['UNI']:
        if name.split()[0] in FIRST: return FIRST[name.split()[0]]
        raise SystemExit(f'No brand for round watch {name!r}: add its first word to FIRST')
    if len(g['brands']) == 1: return g['brands'][0]
    n = name.lower()
    for c in g['brands']:
        if any(n.startswith(w + ' ') for w in starts.get(c, [])): return c
    return g['brands'][0]


def per(g, key):
    return g.get(key) or [''] * len(g['models'])


devices, seen = [], set()
# Round watches can sit in their own group and in a universal glass group (UNI): their own group comes first
for g in sorted(d['groups'], key=lambda g: g['brands'] == ['UNI']):
    for m, r, c, sc, dm in zip(g['models'], g['released'], per(g, 'codes'), per(g, 'screens'), per(g, 'dims')):
        if m in seen or m.startswith('Universal round glass'): continue
        seen.add(m)
        devices.append([model_brand(g, m), m, 'Wearable' if g['brands'] == ['UNI'] else g['device'], r, c, sc, dm, g['id'], 'cover' in g.get('tags', [])])

# Flip and feature phones (GSMArena "phone" class, 2010 on) for brands tempered already has a code for
CODE = {'Apple': 'APP', 'Samsung': 'SAM', 'Google': 'GOO', 'Oppo': 'OPP', 'OnePlus': 'ONE', 'ZTE': 'ZTE', 'Microsoft': 'MIC',
        'Lenovo': 'LEN', 'Asus': 'ASU', 'Motorola': 'MOT', 'Xiaomi': 'XIA', 'Nokia': 'NOK', 'HMD': 'NOK', 'vivo': 'VIV',
        'Realme': 'REA', 'Huawei': 'HUA', 'Honor': 'HON', 'TCL': 'TCL', 'alcatel': 'TCL', 'Nothing': 'NTH', 'LG': 'LGE',
        'HTC': 'HTC', 'BlackBerry': 'BLB', 'Fairphone': 'FAI', 'Sony': 'SON', 'Sony Ericsson': 'SON', 'Acer': 'ACE'}
CODE.update(json.load(open(os.path.join(TEMPERED, 'build2', 'newcodes.json'), encoding='utf-8')))
key = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
have = {key(x[1]) for x in devices}
cat = json.load(open(os.path.join(TEMPERED, 'ds', 'gsmarena-catalog-builder', 'catalogs', 'gsmarena-full-catalog.gscatalog'),
                     encoding='utf-8'))['devices']
added = 0
for r in cat:
    b = r['brand']
    if b not in CODE or CODE[b] not in brands or classify(r) != 'phone': continue
    if re.search(r'Cancelled|Rumored', r['specs'].get('Launch', {}).get('Status', '')): continue
    when = date(r)
    if not when or when < '2010': continue
    name = re.sub(r'^alcatel ', 'Alcatel ', r['model'])
    if re.search(r'watch|band|\bfit\b|tracker|kids', name, re.I) or key(name) in have: continue
    dims = (re.match(r'\s*([\d.]+ x [\d.]+ x [\d.]+ mm)', r['specs'].get('Body', {}).get('Dimensions') or '') or [None, ''])[1]
    size = (re.match(r'\s*([\d.]+) inches', r['specs'].get('Display', {}).get('Size') or '') or [None, ''])[1]
    flip = bool(re.search(r'flip|clamshell', name + ' ' + json.dumps(r['specs'].get('Body', {})), re.I))
    have.add(key(name))
    devices.append([CODE[b], name, 'Phone', when, '', size + 'in' if size else '', dims, '', flip])
    added += 1

out = dict(source='tempered data.json and its GSMArena catalogue snapshot', brands=sorted(brands.values()), devices=devices)
with open(os.path.join(ROOT, 'ds', 'devices.json'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('{"source":' + json.dumps(out['source']) + ',\n"brands":[\n' + ',\n'.join(json.dumps(b, ensure_ascii=False) for b in out['brands'])
            + '],\n"devices":[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in devices) + ']}\n')
print(len(devices), 'devices,', added, 'flip and feature phones from GSMArena')
