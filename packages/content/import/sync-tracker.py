"""Hält die Bestandsliste der SRDP-Übungssammlungen aktuell und erzeugt FORTSCHRITT.md.

    python3 sync-tracker.py               # Status aus den Aufgaben ableiten, FORTSCHRITT.md neu schreiben
    python3 sync-tracker.py --merge s.json  # Rohliste aus scan-collections.py einarbeiten

Regeln für „übernommen“:
- Eintrag mit SRDP-Nummer und ohne Teilaufgaben: erledigt, sobald eine Aufgabe das Tag srdp-<Nummer> hat.
- Eintrag mit Teilaufgaben (z. B. „b)–c)“) oder ohne Nummer: erledigt, wenn im Feld `aufgabe`
  die ID einer vorhandenen Aufgabe steht (beim Übernehmen von Hand eintragen, ebenso `srdp`).
- `zurückgestellt` (mit `grund`) bleibt stehen.
Nur die Standardbibliothek wird gebraucht.
"""
import json, re, sys, pathlib
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
INV = HERE / 'srdp-inventory.json'
MD = HERE / 'FORTSCHRITT.md'
STUFEN = ['T', '★', '★★', '★★★', None]


def key(e):
    return (e['sammlung'], e['seite'], e['titel'], e.get('teile'))


def load_tasks():
    tags, ids = defaultdict(list), set()
    for f in sorted((ROOT / 'tasks').rglob('*.yaml')):
        s = f.read_text()
        m = re.search(r'^id: (\S+)', s, re.M)
        if not m:
            continue
        ids.add(m.group(1))
        for t in re.findall(r'^  - srdp-(\S+)', s, re.M):
            tags[t].append(m.group(1))
    return tags, ids


def merge(inv, scan):
    for e in inv:
        e['titel'] = re.sub(r'(?<=[a-zäöü])[J7M+](?=[a-zäöü])', 'ff', e['titel'])
    old = {key(e): e for e in inv}
    by_title = defaultdict(list)
    for e in inv:
        by_title[(e['sammlung'], e['titel'])].append(e)
    out = []
    for n in scan:
        o = old.get(key(n))
        if o is None:
            cands = [c for c in by_title.get((n['sammlung'], n['titel']), []) if c.get('status') != 'offen']
            o = cands[0] if len(cands) == 1 else None
        e = dict(n)
        e['status'] = 'offen'
        if o:
            for k in ('status', 'aufgabe', 'grund'):
                if k in o: e[k] = o[k]
            if o.get('srdp') and not e.get('srdp'): e['srdp'] = o['srdp']
        out.append(e)
    return out


def sync(inv):
    tags, ids = load_tasks()
    for e in inv:
        if e['status'] == 'zurückgestellt':
            continue
        a = e.get('aufgabe')
        if isinstance(a, str): a = [a]
        if a and all(x in ids for x in a):
            e['status'] = 'übernommen'; continue
        sid = e.get('srdp')
        if sid and not e.get('teile') and sid in tags:
            e['status'] = 'übernommen'; e['aufgabe'] = tags[sid][0] if len(tags[sid]) == 1 else tags[sid]; continue
        e['status'] = 'offen'; e.pop('aufgabe', None)
    return inv


def label(e):
    s = e['titel'] + (f" {e['teile']}" if e.get('teile') else '')
    if e.get('srdp'): s += f" ({e['srdp']})"
    if e.get('quelle'): s += f" – {e['quelle']}"
    return s


def write_md(inv):
    groups = defaultdict(list)
    for e in inv:
        groups[e['sammlung']].append(e)
    tot = Counter(e['status'] for e in inv)
    L = ['# Fortschritt: SRDP-Übungssammlungen', '',
         'Automatisch erzeugt von `sync-tracker.py` aus `srdp-inventory.json` – nicht von Hand bearbeiten.',
         'Ein Eintrag ist eine Aufgabe (bzw. die angegebenen Teilaufgaben) auf einer Seite einer Sammlung;',
         'dieselbe SRDP-Aufgabe kann in mehreren Sammlungen mit anderen Teilen vorkommen.', '',
         f"**Gesamt: {len(inv)} Einträge · {tot['übernommen']} übernommen · {tot['offen']} offen · {tot['zurückgestellt']} zurückgestellt**", '',
         '| Sammlung | Einträge | übernommen | offen |', '|---|---:|---:|---:|']
    for s in sorted(groups):
        c = Counter(e['status'] for e in groups[s])
        L.append(f"| [{s}](#{re.sub(r'[^a-z0-9äöüß-]', '', s.lower().replace('/', '').replace(' ', '-'))}) | {len(groups[s])} | {c['übernommen']} | {c['offen']} |")
    for s in sorted(groups):
        L += ['', f'## {s}']
        for st in STUFEN:
            es = [e for e in groups[s] if e.get('stufe') == st]
            if not es:
                continue
            L += ['', f"### {st or 'ohne Stufe'}"]
            for e in sorted(es, key=lambda e: e['seite']):
                box = 'x' if e['status'] == 'übernommen' else ' '
                extra = ''
                if e['status'] == 'übernommen':
                    a = e['aufgabe']; extra = ' → ' + ', '.join(a if isinstance(a, list) else [a])
                elif e['status'] == 'zurückgestellt':
                    extra = f" ⏸ zurückgestellt: {e.get('grund', '')}"
                L.append(f"- [{box}] S. {e['seite']}: {label(e)}{extra}")
    MD.write_text('\n'.join(L) + '\n')
    return tot


if __name__ == '__main__':
    inv = json.loads(INV.read_text())
    if len(sys.argv) > 2 and sys.argv[1] == '--merge':
        inv = merge(inv, json.loads(pathlib.Path(sys.argv[2]).read_text()))
    inv = sync(inv)
    INV.write_text(json.dumps(inv, ensure_ascii=False, indent=2) + '\n')
    print(dict(write_md(inv)), len(inv))
    # Schultypen streng nach Herkunft setzen (AHS nur AHS, BHS nur BHS), siehe school-types.py
    import runpy
    runpy.run_path(str(pathlib.Path(__file__).with_name('school-types.py')), run_name='__main__')
    runpy.run_path(str(pathlib.Path(__file__).with_name('topics.py')), run_name='__main__')
