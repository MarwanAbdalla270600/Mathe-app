"""Einmalige Umstellung der BHS-Aufgaben auf die offiziellen SRDP-Deskriptoren (siehe bhs-catalog.py).

- alte Plattform-Codes (A4 1.2 …) → offizielle Deskriptoren (A4 4.4 …), verfeinert über Sammlung und Schlagwörter
- Inhalte, die laut Katalog nur in Teil B (clusterspezifisch) vorkommen, werden zu BHS_TEIL_B
  (Regression, Matrizen, Finanzmathematik, logistisch/beschränkt, Folgen, lineare Optimierung, Mengen,
  allgemeines Dreieck, Vektoren, allgemeine Sinusfunktion, Stückkosten/Grenzkosten/Marktgleichgewicht,
  bedingte Wahrscheinlichkeit, Zufallsvariablen)
- Schultypen: Teil A alle BHS-Formen, Teil B die Cluster der vergebenen Codes (AHS ergänzt school-types.py)
Aufruf: python3 import/remap-bhs.py [--dry]
"""
import collections, importlib.util, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent
TASKS = ROOT.parent / 'tasks'
spec = importlib.util.spec_from_file_location('st', ROOT / 'school-types.py')
st = importlib.util.module_from_spec(spec)
spec.loader.exec_module(st)

DEFAULT = {
    'A1 1.1': ['A1 1.2'], 'A1 1.2': ['A1 1.3'], 'A1 1.3': ['A1 1.5'],
    'A2 1.1': ['A2 2.6'], 'A2 1.2': ['A2 2.7'], 'A2 2.1': ['A2 2.5'], 'A2 2.2': ['A2 2.12'],
    'A2 2.3': ['B-HTL 2.3', 'B-BAFEP 2.1'],
    'A3 1.1': ['A3 3.2'], 'A3 1.2': ['A3 3.4'], 'A3 1.3': ['A3 3.5'], 'A3 1.4': ['A3 3.10'],
    'A3 3.1': ['B-BAFEP 3.2'], 'A3 3.2': ['B-BAFEP 3.2'],
    'A4 1.1': ['A4 4.2'], 'A4 1.2': ['A4 4.4'], 'A4 1.3': ['A4 4.8'], 'A4 2.1': ['A4 4.5'],
    'A5 1.1': ['A5 5.2'], 'A5 1.2': ['A5 5.2'], 'A5 2.1': ['A5 5.4'], 'A5 2.2': ['A5 5.5'], 'A5 2.3': ['A5 5.6'],
    'B-HTL 1.1': ['B-HTL 4.4'], 'B-HTL 1.2': ['B-HTL 4.5'], 'B-HTL 1.3': ['B-HTL 4.6'],
    'B-HAK 1.1': ['B-HAK 3.2', 'B-HUM 3.2'], 'B-HAK 1.2': ['B-HAK 4.2', 'B-HUM 4.2'], 'B-HAK 1.3': ['B-HAK 3.6'],
    'B-HUM 1.1': ['B-HUM 4.1', 'B-HAK 4.1'], 'B-HUM 1.2': ['B-HUM 3.5', 'B-HAK 3.5'], 'B-HUM 1.3': ['B-HTL 5.3'],
    'B-BAFEP 1.1': ['B-BAFEP 5.1'], 'B-BAFEP 1.2': ['B-BAFEP 5.2'], 'B-BAFEP 1.3': ['B-BAFEP 5.2'],
}
SINUS_PARAM = {'parameter', 'periode', 'amplitude', 'verschiebung', 'phase', 'frequenz', 'gedaempfte-schwingung'}
KOSTEN_B = {
    'stueckkosten': ['B-HAK 4.3', 'B-HUM 4.3'], 'durchschnittskosten': ['B-HAK 4.3', 'B-HUM 4.3'],
    'betriebsoptimum': ['B-HAK 4.3', 'B-HUM 4.3'], 'grenzkosten': ['B-HAK 4.4', 'B-HUM 4.4'],
    'kostenkehre': ['B-HAK 4.2', 'B-HUM 4.2'], 'cournot': ['B-HAK 4.2', 'B-HUM 4.2'],
    'nachfragefunktion': ['B-HAK 4.1', 'B-HUM 4.1'], 'angebot-nachfrage': ['B-HAK 4.5'],
    'marktgleichgewicht': ['B-HAK 4.5'], 'gozinto': ['B-HAK 2.3'], 'matrizen': ['B-HAK 2.3'],
}


def new_codes(old, coll, tags):
    """Neue Codes für einen alten Code einer Teilaufgabe."""
    T = set(tags)
    c = coll or ''
    if old.startswith(('AG', 'FA', 'AN', 'WS')) or old not in DEFAULT and not old.startswith(('A', 'B-')):
        return [old]
    if c.endswith('Regression'):
        out = ['B-HAK 5.2', 'B-HUM 5.2', 'B-BAFEP 5.1', 'B-HTL 5.4' if old == 'A3 1.1' or 'lineare-funktion' in T else 'B-HTL 5.5']
        if 'korrelation' in T:
            out += ['B-HAK 5.3', 'B-HUM 5.3']
        return out
    if c.endswith('Beschraenkte-und-logistische-Funktionen'):
        return ['B-HAK 3.5', 'B-HUM 3.5', 'B-HTL 4.1'] if old == 'A3 1.3' else DEFAULT.get(old, [old])
    if c.endswith('Finanzmathematik'):
        if T & {'kredit', 'restschuld', 'tilgungsplan', 'annuitaet', 'teilzahlung', 'restzahlung'}:
            k = '3.4'
        elif T & {'rente', 'ansparen', 'quartalsrate', 'ratenzahlung', 'vorschuessig', 'aufgeschoben'}:
            k = '3.3'
        elif 'zeitachse' in T:
            k = '3.1'
        else:
            k = '3.2'
        return [f'B-HAK {k}', f'B-HUM {k}']
    if c.endswith('Folgen-und-Reihen'):
        return ['B-BAFEP 3.2'] if old in ('A3 3.1', 'A3 3.2', 'A3 1.3', 'A2 1.2') else DEFAULT.get(old, [old])
    if c.endswith('Lineare-Optimierung'):
        return ['B-HUM 2.2'] if T & {'zielfunktion', 'optimierung', 'optimum', 'lineare-optimierung'} else ['B-HUM 2.1', 'B-HUM 2.2']
    if c.endswith('Mengen-und-Venn-Diagramme'):
        return ['B-BAFEP 1.1']
    if c.endswith('Trigonometrie_allgemein'):
        return ['B-HTL 2.3', 'B-BAFEP 2.1'] if old == 'A2 2.3' else ['B-HTL 2.1', 'B-BAFEP 2.2']
    if c.endswith('Vektoren'):
        return ['B-HTL 2.3', 'B-BAFEP 2.1']
    if c.endswith('Trigonometrische-funktionen') and old == 'A3 1.4':
        return ['B-HTL 3.3'] if T & SINUS_PARAM else ['A3 3.10']
    if c.endswith('BedingteWahrscheinlichkeit'):
        return ['B-HAK 5.4']
    if c.endswith('Wahrscheinlichkeitsverteilung'):
        return ['B-BAFEP 5.2']
    if c.endswith('Wahrscheinlichkeitsrechnung'):
        if old.startswith('B-BAFEP'):
            return ['B-BAFEP 5.2']
        if 'binomialverteilung' in T and old == 'A5 2.2':
            return ['A5 5.5']
        if T & {'laplace'} and not T & {'baumdiagramm'}:
            return ['A5 5.3']
        return ['A5 5.4']
    if c.endswith('Kosten-und-Preistheorie'):
        if old.startswith('B-'):
            hits = [x for t in tags for x in KOSTEN_B.get(t, [])]
            return hits or ['A3 3.9']
        return DEFAULT.get(old, [old])
    if c.endswith('Gleichungssysteme') and 'matrizen' in T:
        return ['B-HTL 2.5', 'B-HAK 2.1']
    if c.endswith('Integralrechnung') and old == 'A4 1.3':
        out = []
        if 'stammfunktion' in T or 'integrationsregeln' in T:
            out.append('A4 4.6')
        if T & {'gesamtaenderung', 'zufluss', 'aenderungsrate', 'mittlere-aenderungsrate', 'hauptsatz'}:
            out.append('A4 4.5')
        if T & {'flaeche', 'flaeche-zwischen-graphen', 'bestimmtes-integral'} or not out:
            out.append('A4 4.8')
        if T & {'volumen', 'rotationskoerper'}:
            out = ['B-HTL 4.5']
        return out
    if c.endswith('Differentialrechnung') and old == 'A4 1.2':
        out = ['A4 4.3'] if T & {'ableitungsregeln', 'kettenregel', 'konstanter-faktor'} else []
        return out + ['A4 4.4']
    if c.endswith('Differentialrechnung_Umkehraufgaben'):
        return ['A4 4.4', 'A2 2.8']
    if c.endswith('Bewegungsaufgaben') and old == 'A4 1.3':
        return ['A4 4.5']
    if c.endswith('Exponentialfunktion') and old == 'A3 1.3':
        return ['A3 3.5'] + (['A2 2.10'] if 'exponentialgleichung' in T else [])
    if c.endswith('Quadratische-Funktion') and old == 'A3 1.2' and 'quadratische-gleichung' in T:
        return ['A3 3.4', 'A2 2.9']
    return DEFAULT.get(old, [old])


COMP_BLOCK = re.compile(r'^(\s+)competences:\n((?:\1  - .*\n)+)', re.M)
CLUSTERS = ['HTL', 'HAK', 'HUM', 'BAFEP']


def main(dry=False):
    coll = st.collections()
    stats = collections.Counter()
    moves = []
    for f in sorted(TASKS.rglob('*.yaml')):
        text = f.read_text()
        fmt = re.search(r'^format: (\S+)', text, re.M).group(1)
        if not fmt.startswith('BHS'):
            continue
        slug = re.search(r'^id: (\S+)', text, re.M).group(1)
        _, tags = st.block(text, 'tags')
        c = coll.get(slug)
        allcodes = []

        def repl(m):
            ind = m.group(1)
            olds = [l.strip()[2:].strip() for l in m.group(2).splitlines()]
            news = []
            for o in olds:
                for n in new_codes(o, c, tags):
                    if n not in news:
                        news.append(n)
            allcodes.extend(news)
            return f'{ind}competences:\n' + ''.join(f'{ind}  - {n}\n' for n in news)

        text = COMP_BLOCK.sub(repl, text)
        newfmt = 'BHS_TEIL_B' if any(x.startswith('B-') for x in allcodes) else 'BHS_TEIL_A'
        if newfmt == 'BHS_TEIL_A':
            schools = list(CLUSTERS)
        else:
            schools = [k for k in CLUSTERS if any(x.startswith(f'B-{k} ') for x in allcodes)]
        text = re.sub(r'^format: \S+', f'format: {newfmt}', text, count=1, flags=re.M)
        mm, old_st = st.block(text, 'schoolTypes')
        keep_ahs = ['AHS'] if 'AHS' in old_st else []
        text = text[:mm.start()] + 'schoolTypes:\n' + ''.join(f'  - {s}\n' for s in keep_ahs + schools) + text[mm.end():]
        stats[(fmt, newfmt)] += 1
        rel = f.relative_to(TASKS)
        parts = list(rel.parts)
        if fmt != newfmt:
            a, b = ('teil-a', 'teil-b') if newfmt == 'BHS_TEIL_B' else ('teil-b', 'teil-a')
            parts = [b if p == a else p for p in parts]
            parts = [p for p in parts if p != 'basis'] if newfmt == 'BHS_TEIL_B' else parts
        dest = TASKS.joinpath(*parts)
        if not dry:
            f.write_text(text)
            if dest != f:
                moves.append((f, dest))
    for a, b in moves:
        b.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(['git', 'mv', str(a), str(b)], check=True, cwd=TASKS.parent)
        t = b.read_text()
        depth = len(b.relative_to(TASKS).parts)
        t = re.sub(r'^# yaml-language-server: \$schema=\S+', f'# yaml-language-server: $schema={"../" * depth}schema/task.schema.json', t, count=1, flags=re.M)
        b.write_text(t)
    print(dict(stats), f'{len(moves)} verschoben')


if __name__ == '__main__':
    main(dry='--dry' in sys.argv)
