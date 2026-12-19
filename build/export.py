"""Export data.json for the site.

Writes into docs/data/:
  catalogue.json   compact copy of data.json used by the fit finder and label maker
  case-groups.csv  one row per case group
  models.csv       one row per model
  brands.csv       brand codes
"""
import csv, json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', 'data')
os.makedirs(OUT, exist_ok=True)

d = json.load(open(os.path.join(ROOT, 'data.json'), encoding='utf-8'))
groups, brands = d['groups'], d['brands']


# Compact form, trailing empty fields dropped:
# brands [[code, name, notes]]
# groups [[id, brand codes, device, check, note, models, sources, fit tags, guests]]
#   guests  [[model name, its own group]]: one-way fits, listed here and in a group of their own
#   models  [[name, released, model numbers, screen size, body dimensions, tempered.info glass group]]
#   sources [[name, url]]
def trim(a):
    while a and a[-1] in ('', [], None): a.pop()
    return a


def per(g, key):
    return g.get(key) or [''] * len(g['models'])


rows = lambda g: zip(g['models'], g['released'], per(g, 'codes'), per(g, 'screens'), per(g, 'dims'), per(g, 'glass'))
site = dict(
    built=datetime.date.today().isoformat(),
    brands=brands,
    groups=[trim([g['id'], g['brands'], g['device'], g['check'], g.get('note', ''), [trim(list(m)) for m in rows(g)],
                  g.get('sources', []), g.get('tags', []), g.get('also', [])]) for g in groups],
)
with open(os.path.join(OUT, 'catalogue.json'), 'w', encoding='utf-8', newline='\n') as f:
    json.dump(site, f, ensure_ascii=False, separators=(',', ':'))


def write_csv(name, header, data):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(data)


write_csv('case-groups.csv', ['Group', 'Brand', 'Device', 'Fit', 'Fits models', 'First released', 'Notes', 'Fit tags', 'Sources'],
          [[g['id'], g['brand'], g['device'], g['check'], '; '.join(g['models']), min((r for r in g['released'] if r), default=''),
            g.get('note', ''), ' '.join(g.get('tags', [])), ' '.join(u for _, u in g.get('sources', []))] for g in groups])
write_csv('models.csv', ['Model', 'Group', 'Brand', 'Device', 'Released', 'Model numbers', 'Screen', 'Body (mm)', 'Glass group (tempered.info)'],
          [[m, g['id'], g['brand'], g['device'], r, c, sc, dm.replace(' mm', ''), gl] for g in groups for m, r, c, sc, dm, gl in rows(g)])
write_csv('brands.csv', ['Code', 'Brand', 'Notes'], brands)
print(len(groups), 'groups,', sum(len(g['models']) - len(g.get('also', [])) for g in groups), 'models,', len(brands), 'brands ->', OUT)
