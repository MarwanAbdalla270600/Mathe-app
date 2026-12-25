"""Schultypen der Aufgaben streng nach Herkunft (Entscheidung 2026-12-22: „AHS nur AHS, BHS nur BHS“).

Regeln (idempotent, läuft nach jedem Import über sync-tracker.py):
- AHS-Aufgaben (AHS_TYP_1/AHS_TYP_2, aus dem AHS-Aufgabenpool bzw. der AHS-Matura) → nur „AHS“.
- BHS-Teil-A-Aufgaben → alle BHS-Schultypen (Teil A ist für alle Cluster gleich); ist die Sammlung
  im SRDP-Aufgabenpool nur für bestimmte Schultypen angegeben (Tabelle unten), dann nur diese.
- BHS-Teil-B-Aufgaben → nur die Cluster ihrer Teil-B-Kompetenzen (B-HTL, B-HAK, B-HUM, B-BAFEP);
  Altmatura-Teil-B-Aufgaben → die Cluster der Prüfungshefte, in denen sie wortgleich gestellt wurden
  (altmatura/inventory.json, Haupteintrag plus Dubletten aus altmatura/cluster-dubletten.json).
Eine BHS-Aufgabe erscheint nie bei AHS und umgekehrt.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
TASKS = ROOT.parent / 'tasks'
BHS = ['HTL', 'HAK', 'HUM', 'BAFEP']

# Sammlungen, deren Inhalte nicht zu den AHS-Grundkompetenzen gehören
NOT_AHS = {
    'Wahrscheinlichkeit&Statistik/Normalverteilung',
    'Wahrscheinlichkeit&Statistik/Regression',
    'Funktionen/Finanzmathematik',
    'Funktionen/Beschraenkte-und-logistische-Funktionen',
    'Funktionen/Folgen-und-Reihen',
    'Analysis/Lineare-Optimierung',
    'Sonstige/Mengen-und-Venn-Diagramme',
    'Geometrie/Trigonometrie_allgemein',
}
NOT_AHS_TAGS = {
    'matrizen', 'gozinto', 'bedarfsrechnung', 'regression', 'korrelation', 'normalverteilung',
    'lineare-optimierung', 'ungleichungssystem', 'finanzmathematik', 'zinseszins', 'rente',
    'logistisches-wachstum', 'beschraenktes-wachstum', 'folgen', 'reihen', 'sinussatz', 'kosinussatz',
    'venn-diagramm', 'mengen',
}
NOT_AHS_COMP = ('A5 2.3', 'B-')

# Eignung nach Schultyp je Thema (Tabelle „BMBWF Aufgabenpool – Themen nach Schultyp“, mathago.at):
# AHS, BHS P (BAfEP), T1/T2 (HTL), W1 (HUM), W2 (HAK). „(X)“ zählt als geeignet.
ALL = {'AHS', 'BAFEP', 'HTL', 'HUM', 'HAK'}
NOAHS = ALL - {'AHS'}
TABLE = {
    'Analysis/Aenderungsmasse': ALL, 'Analysis/Bewegungsaufgaben': ALL, 'Analysis/Differentialrechnung': ALL,
    'Analysis/Differentialrechnung_Umkehraufgaben': ALL, 'Analysis/Integralrechnung': ALL,
    'Analysis/Kosten-und-Preistheorie': ALL, 'Analysis/Lineare-Optimierung': {'HUM'},
    'Funktionen/Beschraenkte-und-logistische-Funktionen': {'AHS', 'HTL', 'HUM', 'HAK'},
    'Funktionen/Exponentialfunktion': ALL, 'Funktionen/Finanzmathematik': {'HUM', 'HAK'},
    'Funktionen/Folgen-und-Reihen': {'BAFEP'}, 'Funktionen/Lineare-Funktion': ALL, 'Funktionen/Polynomfunktionen': ALL,
    'Funktionen/Quadratische-Funktion': ALL, 'Funktionen/Trigonometrische-funktionen': {'AHS', 'HTL'},
    'Geometrie/Trigonometrie_allgemein': {'BAFEP', 'HTL'}, 'Geometrie/Trigonometrie_rechtwinklig': ALL,
    'Geometrie/Vektoren': {'AHS', 'BAFEP', 'HTL'}, 'Sonstige/Gleichungssysteme': ALL,
    'Sonstige/Mengen-und-Venn-Diagramme': {'BAFEP'}, 'Wahrscheinlichkeit&Statistik/BedingteWahrscheinlichkeit': {'HAK'},
    'Wahrscheinlichkeit&Statistik/Binomialverteilung': ALL, 'Wahrscheinlichkeit&Statistik/Normalverteilung': NOAHS,
    'Wahrscheinlichkeit&Statistik/Regression': NOAHS, 'Wahrscheinlichkeit&Statistik/Statistik': ALL,
    'Wahrscheinlichkeit&Statistik/Wahrscheinlichkeitsrechnung': ALL,
    'Wahrscheinlichkeit&Statistik/Wahrscheinlichkeitsverteilung': {'AHS', 'BAFEP'},
}
ORDER = ['AHS', 'HTL', 'HAK', 'HUM', 'BAFEP']
# Teil-B-Sammlungen (clusterspezifisch), deren Inhalt trotzdem zu den AHS-Grundkompetenzen gehört
AHS_TEIL_B = {
    'Geometrie/Vektoren',
    'Wahrscheinlichkeit&Statistik/Wahrscheinlichkeitsverteilung',
    'Wahrscheinlichkeit&Statistik/BedingteWahrscheinlichkeit',
    'Analysis/Kosten-und-Preistheorie',
    'Funktionen/Trigonometrische-funktionen',
}


def collections():
    """Aufgaben-Slug -> Sammlung (Tracker plus Generator-Skripte)."""
    m = {}
    inv = json.load(open(ROOT / 'srdp-inventory.json'))
    for e in inv:
        a = e.get('aufgabe')
        for slug in (a if isinstance(a, list) else [a] if a else []):
            m[slug] = e['sammlung']
    for f in sorted((ROOT / 'srdpgen').glob('b*.py')):
        src = f.read_text()
        s = re.search(r"^S = '([^']+)'", src, re.M)
        if not s:
            continue
        for slug in re.findall(r"^G\w*\.\w+\(\s*'([a-z0-9-]+)'", src, re.M):
            for pre in ('srdp-bhs-a-', 'srdp-bhs-b-', 'srdp-typ2-'):
                m.setdefault(pre + slug, s.group(1))
    return m


def altmatura_clusters():
    """Altmatura-Teil-B-Aufgabe -> Cluster aller Prüfungshefte, in denen sie (wortgleich) gestellt wurde."""
    m = {}
    for e in json.load(open(ROOT / 'altmatura' / 'inventory.json')):
        if e['matura'] == 'BHS' and e['teil'] == 'B' and e.get('aufgabe') and e['status'] in ('übernommen', 'dublette'):
            m.setdefault(e['aufgabe'], set()).update(e['cluster'])
    return m


def block(text, key, indent=''):
    mm = re.search(rf'^{indent}{key}:\n((?:{indent}  - .*\n)+)', text, re.M)
    return (mm, [l.strip()[2:].strip() for l in mm.group(1).splitlines()]) if mm else (None, [])


def main(dry=False):
    coll = collections()
    amc = altmatura_clusters()
    changed, stats = 0, {'ahs': 0, 'bhs-a': 0, 'bhs-b': 0}
    for f in sorted(TASKS.rglob('*.yaml')):
        text = f.read_text()
        fmt = re.search(r'^format: (\S+)', text, re.M).group(1)
        slug = re.search(r'^id: (\S+)', text, re.M).group(1)
        mm, st = block(text, 'schoolTypes')
        if not mm:
            continue
        comps = re.findall(r'^\s+- ([A-Z][\w-]* \d[\d.]*)\s*$', text, re.M)
        c = coll.get(slug)
        if fmt.startswith('AHS'):
            want = ['AHS']
            stats['ahs'] += 1
        elif fmt == 'BHS_TEIL_A':
            ok = (set(TABLE[c]) - {'AHS'}) if c in TABLE else set(BHS)
            want = [x for x in ORDER if x in (ok or set(BHS))]
            stats['bhs-a'] += 1
        elif slug in amc:
            # Altmatura: streng nach Herkunft (Cluster der Prüfungshefte, in denen die Aufgabe vorkam)
            want = [x for x in ORDER if x in amc[slug]]
            stats['bhs-b'] += 1
        else:
            cl = {x.split()[0][2:] for x in comps if x.startswith('B-')}
            want = [x for x in ORDER if x in cl] or [x for x in st if x != 'AHS']
            stats['bhs-b'] += 1
        if want != st:
            new = 'schoolTypes:\n' + ''.join(f'  - {s}\n' for s in want)
            text = text[:mm.start()] + new + text[mm.end():]
            if not dry:
                f.write_text(text)
            changed += 1
    print(f'{changed} Dateien angepasst', stats)


if __name__ == '__main__':
    main(dry='--dry' in sys.argv)
