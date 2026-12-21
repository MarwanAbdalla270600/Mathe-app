"""Fortschritt des Altmatura-Imports als Markdown (import/ALTMATURA.md)."""
import collections, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
data = json.load(open(HERE / 'inventory.json'))
L = ['# Altmatura-Import – Fortschritt', '',
     'Erzeugt mit `python3 import/altmatura/track.py` aus `import/altmatura/inventory.json`.',
     'Status: übernommen (eigene Aufgabe), dublette (Inhalt schon durch eine andere Aufgabe abgedeckt –',
     'Rerollen ersetzt Fast-Duplikate), im-srdp-pool (schon über den SRDP-Import vorhanden), offen.', '']
tot = collections.Counter(e['status'] for e in data)
L += [f'**Gesamt:** {len(data)} Einträge – ' + ', '.join(f'{k} {v}' for k, v in sorted(tot.items())), '']
L += ['| Matura | Teil | gesamt | übernommen | dublette | im SRDP-Pool | offen |', '|---|---|---|---|---|---|---|']
g = collections.defaultdict(collections.Counter)
for e in data:
    g[(e['matura'], e['teil'])][e['status']] += 1
for k in sorted(g):
    c = g[k]
    L.append(f"| {k[0]} | {k[1]} | {sum(c.values())} | {c['übernommen']} | {c['dublette']} | {c['im-srdp-pool']} | {c['offen']} |")
L.append('')
by = collections.defaultdict(list)
for e in data:
    by[(e['matura'], e['termin'])].append(e)
for (m, t), es in sorted(by.items(), reverse=True):
    L += [f"## {m} – {es[0]['terminName']}", '']
    for e in sorted(es, key=lambda x: (x['teil'], min(x['nr'].values()))):
        nr = '/'.join(f'{k} {v}' for k, v in e['nr'].items())
        mark = {'übernommen': 'x', 'dublette': '=', 'im-srdp-pool': 's', 'grafikgebunden': 'g'}.get(e['status'], ' ')
        extra = f" → `{e['aufgabe']}`" if e.get('aufgabe') else ''
        note = f" ({e['notiz']})" if e.get('notiz') else ''
        L.append(f"- [{mark}] Teil {e['teil']} · {nr} · {e['titel'][:70]}{extra}{note}")
    L.append('')
(HERE.parent / 'ALTMATURA.md').write_text('\n'.join(L) + '\n')
print(dict(tot))
