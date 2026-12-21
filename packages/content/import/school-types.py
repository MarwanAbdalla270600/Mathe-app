"""Schultypen der Aufgaben abgleichen: was für die AHS geeignet ist, soll auch bei AHS erscheinen – und umgekehrt.

Regeln (idempotent, läuft nach jedem Import über sync-tracker.py):
- AHS-Aufgaben (AHS_TYP_1/AHS_TYP_2) bekommen zusätzlich alle BHS-Schultypen. Der BHS-Lehrplan
  (Teil A) deckt die AHS-Grundkompetenzen weitgehend ab.
- BHS-Teil-A-Aufgaben bekommen zusätzlich „AHS“, wenn ihr Thema zu den AHS-Grundkompetenzen gehört.
  Maßgeblich ist die Sammlung (Kosten- und Preistheorie ist im Original ausdrücklich als
  „Geeignet für: AHS · HTL“ markiert); ohne bekannte Sammlung entscheiden Kompetenzen und Schlagwörter.
- Teil-B-Aufgaben bleiben clusterspezifisch; AHS nur, wenn die Sammlung AHS-Stoff ist (AHS_TEIL_B).
Die Klausur-Simulationen wählen weiterhin nach Format, bleiben also matura-echt.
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


def block(text, key, indent=''):
    mm = re.search(rf'^{indent}{key}:\n((?:{indent}  - .*\n)+)', text, re.M)
    return (mm, [l.strip()[2:].strip() for l in mm.group(1).splitlines()]) if mm else (None, [])


def main(dry=False):
    coll = collections()
    changed, stats = 0, {'ahs->bhs': 0, 'bhs->ahs': 0, 'teil-b->ahs': 0, 'bhs-only': 0}
    for f in sorted(TASKS.rglob('*.yaml')):
        text = f.read_text()
        fmt = re.search(r'^format: (\S+)', text, re.M).group(1)
        slug = re.search(r'^id: (\S+)', text, re.M).group(1)
        mm, st = block(text, 'schoolTypes')
        if not mm:
            continue
        _, tags = block(text, 'tags')
        comps = re.findall(r'^\s+- ([A-Z][\w-]* \d[\d.]*)\s*$', text, re.M)
        want = list(st)
        if fmt.startswith('AHS'):
            want += [s for s in BHS if s not in want]
            stats['ahs->bhs'] += 1
        elif fmt == 'BHS_TEIL_A':
            c = coll.get(slug)
            ok = (c not in NOT_AHS) if c else True
            ok = ok and not (set(tags) & NOT_AHS_TAGS) and not any(x.startswith(NOT_AHS_COMP) for x in comps)
            if ok and 'AHS' not in want:
                want = ['AHS'] + want
            stats['bhs->ahs' if ok else 'bhs-only'] += 1
        elif fmt == 'BHS_TEIL_B':
            c = coll.get(slug)
            ok = c in AHS_TEIL_B and not (set(tags) & NOT_AHS_TAGS)
            if ok and 'AHS' not in want:
                want = ['AHS'] + want
            if not ok and 'AHS' in want:
                want.remove('AHS')
            stats['teil-b->ahs' if ok else 'bhs-only'] += 1
        c = coll.get(slug)
        if c in TABLE:
            ok = set(TABLE[c])
            if fmt == 'BHS_TEIL_B':
                cl = {x.split()[0][2:] for x in comps if x.startswith('B-')}
                ok = (ok & (cl | {'AHS'})) or cl
            if fmt.startswith('AHS'):
                ok.add('AHS')
            want = [x for x in ORDER if x in ok]
        if want != st:
            new = 'schoolTypes:\n' + ''.join(f'  - {s}\n' for s in want)
            text = text[:mm.start()] + new + text[mm.end():]
            if not dry:
                f.write_text(text)
            changed += 1
    print(f'{changed} Dateien angepasst', stats)


if __name__ == '__main__':
    main(dry='--dry' in sys.argv)
