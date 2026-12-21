"""Themengebiete je Aufgabe („Kurvendiskussion“, „Gleichungssysteme“ …) für die Suche im Aufgabenpool.

Schüler:innen kennen meist das Thema, nicht die Kompetenz-Codes. Die Themen werden aus Sammlung,
Kompetenzen und Schlagwörtern abgeleitet und als `topics:` in die Aufgabe geschrieben (idempotent;
läuft über sync-tracker.py nach jedem Import).
Aufruf: python3 import/topics.py [--dry]
"""
import importlib.util, pathlib, re, sys, collections as C

ROOT = pathlib.Path(__file__).resolve().parent
TASKS = ROOT.parent / 'tasks'
spec = importlib.util.spec_from_file_location('st', ROOT / 'school-types.py')
st = importlib.util.module_from_spec(spec)
spec.loader.exec_module(st)

# Reihenfolge = Anzeigereihenfolge
TOPICS = [
    'Zahlen und Zahlenmengen', 'Einheiten und Größen', 'Prozentrechnung', 'Terme und Formeln', 'Potenzen und Logarithmen',
    'Lineare Gleichungen', 'Quadratische Gleichungen', 'Gleichungssysteme', 'Matrizen und Gozinto-Graphen',
    'Funktionen allgemein', 'Lineare Funktionen', 'Quadratische Funktionen', 'Polynomfunktionen', 'Potenzfunktionen',
    'Exponentialfunktionen (Wachstum und Zerfall)', 'Beschränktes und logistisches Wachstum', 'Winkelfunktionen',
    'Folgen und Reihen', 'Finanzmathematik', 'Kosten- und Preistheorie', 'Lineare Optimierung',
    'Rechtwinkeliges Dreieck', 'Allgemeines Dreieck', 'Geometrie (Flächen und Körper)', 'Vektoren',
    'Änderungsmaße', 'Differentialrechnung', 'Kurvendiskussion', 'Extremwertaufgaben', 'Funktionen aus Bedingungen (Umkehraufgaben)',
    'Integralrechnung', 'Bewegungsaufgaben', 'Differentialgleichungen', 'Komplexe Zahlen',
    'Statistik', 'Regression und Korrelation', 'Wahrscheinlichkeit', 'Bedingte Wahrscheinlichkeit', 'Zufallsvariablen',
    'Binomialverteilung', 'Normalverteilung', 'Konfidenzintervalle', 'Mengen und Venn-Diagramme',
]

COLL = {
    'Aenderungsmasse': ['Änderungsmaße'], 'Bewegungsaufgaben': ['Bewegungsaufgaben'], 'Differentialrechnung': ['Differentialrechnung'],
    'Differentialrechnung_Umkehraufgaben': ['Funktionen aus Bedingungen (Umkehraufgaben)'], 'Integralrechnung': ['Integralrechnung'],
    'Kosten-und-Preistheorie': ['Kosten- und Preistheorie'], 'Lineare-Optimierung': ['Lineare Optimierung'],
    'Beschraenkte-und-logistische-Funktionen': ['Beschränktes und logistisches Wachstum'],
    'Exponentialfunktion': ['Exponentialfunktionen (Wachstum und Zerfall)'], 'Finanzmathematik': ['Finanzmathematik'],
    'Folgen-und-Reihen': ['Folgen und Reihen'], 'Lineare-Funktion': ['Lineare Funktionen'], 'Polynomfunktionen': ['Polynomfunktionen'],
    'Quadratische-Funktion': ['Quadratische Funktionen'], 'Trigonometrische-funktionen': ['Winkelfunktionen'],
    'Trigonometrie_allgemein': ['Allgemeines Dreieck'], 'Trigonometrie_rechtwinklig': ['Rechtwinkeliges Dreieck'],
    'Vektoren': ['Vektoren'], 'Gleichungssysteme': ['Gleichungssysteme'], 'Mengen-und-Venn-Diagramme': ['Mengen und Venn-Diagramme'],
    'BedingteWahrscheinlichkeit': ['Bedingte Wahrscheinlichkeit'], 'Binomialverteilung': ['Binomialverteilung'],
    'Normalverteilung': ['Normalverteilung'], 'Regression': ['Regression und Korrelation'], 'Statistik': ['Statistik'],
    'Wahrscheinlichkeitsrechnung': ['Wahrscheinlichkeit'], 'Wahrscheinlichkeitsverteilung': ['Zufallsvariablen'],
}

AHS = [  # Präfix des Codes -> Themen
    ('AG 1', ['Zahlen und Zahlenmengen']), ('AG 2.1', ['Terme und Formeln']), ('AG 2.2', ['Lineare Gleichungen']),
    ('AG 2.3', ['Quadratische Gleichungen']), ('AG 2.4', ['Lineare Gleichungen']), ('AG 2.5', ['Gleichungssysteme']),
    ('AG 3', ['Vektoren']), ('AG 4', ['Rechtwinkeliges Dreieck']),
    ('FA 1', ['Funktionen allgemein']), ('FA 2', ['Lineare Funktionen']), ('FA 3', ['Potenzfunktionen']),
    ('FA 4', ['Polynomfunktionen']), ('FA 5', ['Exponentialfunktionen (Wachstum und Zerfall)']), ('FA 6', ['Winkelfunktionen']),
    ('AN 1', ['Änderungsmaße']), ('AN 2', ['Differentialrechnung']), ('AN 3.3', ['Kurvendiskussion']), ('AN 3', ['Differentialrechnung']),
    ('AN 4', ['Integralrechnung']), ('WS 1', ['Statistik']), ('WS 2', ['Wahrscheinlichkeit']), ('WS 3.1', ['Zufallsvariablen']),
    ('WS 3', ['Binomialverteilung']), ('WS 4', ['Konfidenzintervalle']),
]
BHS = {
    'A1 1.1': ['Zahlen und Zahlenmengen'], 'A1 1.2': ['Zahlen und Zahlenmengen'], 'A1 1.3': ['Einheiten und Größen'],
    'A1 1.4': ['Zahlen und Zahlenmengen'], 'A1 1.5': ['Prozentrechnung'], 'A1 1.6': ['Zahlen und Zahlenmengen'],
    'A2 2.1': ['Terme und Formeln'], 'A2 2.2': ['Potenzen und Logarithmen'], 'A2 2.3': ['Potenzen und Logarithmen'],
    'A2 2.4': ['Lineare Gleichungen'], 'A2 2.5': ['Geometrie (Flächen und Körper)'], 'A2 2.6': ['Terme und Formeln'],
    'A2 2.7': ['Gleichungssysteme'], 'A2 2.8': ['Gleichungssysteme'], 'A2 2.9': ['Quadratische Gleichungen'],
    'A2 2.10': ['Exponentialfunktionen (Wachstum und Zerfall)'], 'A2 2.11': ['Funktionen allgemein'], 'A2 2.12': ['Rechtwinkeliges Dreieck'],
    'A3 3.1': ['Funktionen allgemein'], 'A3 3.2': ['Lineare Funktionen'], 'A3 3.3': ['Potenzfunktionen'],
    'A3 3.4': ['Polynomfunktionen', 'Kurvendiskussion'], 'A3 3.5': ['Exponentialfunktionen (Wachstum und Zerfall)'],
    'A3 3.6': ['Exponentialfunktionen (Wachstum und Zerfall)'], 'A3 3.7': ['Funktionen allgemein'], 'A3 3.8': ['Funktionen allgemein'],
    'A3 3.9': ['Funktionen allgemein'], 'A3 3.10': ['Winkelfunktionen'],
    'A4 4.1': ['Differentialrechnung'], 'A4 4.2': ['Änderungsmaße'], 'A4 4.3': ['Differentialrechnung'], 'A4 4.4': ['Kurvendiskussion'],
    'A4 4.5': ['Integralrechnung'], 'A4 4.6': ['Integralrechnung'], 'A4 4.7': ['Integralrechnung'], 'A4 4.8': ['Integralrechnung'],
    'A5 5.1': ['Statistik'], 'A5 5.2': ['Statistik'], 'A5 5.3': ['Wahrscheinlichkeit'], 'A5 5.4': ['Wahrscheinlichkeit'],
    'A5 5.5': ['Binomialverteilung'], 'A5 5.6': ['Normalverteilung'],
    'B-HTL 1.1': ['Zahlen und Zahlenmengen'], 'B-HTL 1.2': ['Komplexe Zahlen'], 'B-HTL 2.1': ['Allgemeines Dreieck'],
    'B-HTL 2.2': ['Potenzen und Logarithmen'], 'B-HTL 2.3': ['Vektoren'], 'B-HTL 2.4': ['Komplexe Zahlen'],
    'B-HTL 2.5': ['Matrizen und Gozinto-Graphen', 'Gleichungssysteme'], 'B-HTL 3.1': ['Funktionen allgemein'],
    'B-HTL 3.2': ['Funktionen allgemein'], 'B-HTL 3.3': ['Winkelfunktionen'], 'B-HTL 3.4': ['Potenzen und Logarithmen'],
    'B-HTL 4.1': ['Beschränktes und logistisches Wachstum'], 'B-HTL 4.2': ['Differentialrechnung'], 'B-HTL 4.3': ['Integralrechnung'],
    'B-HTL 4.4': ['Differentialrechnung'], 'B-HTL 4.5': ['Integralrechnung'], 'B-HTL 4.6': ['Differentialgleichungen'],
    'B-HTL 4.7': ['Differentialgleichungen'], 'B-HTL 5.1': ['Normalverteilung'], 'B-HTL 5.2': ['Normalverteilung'],
    'B-HTL 5.3': ['Konfidenzintervalle'], 'B-HTL 5.4': ['Regression und Korrelation'], 'B-HTL 5.5': ['Regression und Korrelation'],
    'B-BAFEP 1.1': ['Mengen und Venn-Diagramme'], 'B-BAFEP 2.1': ['Vektoren'], 'B-BAFEP 2.2': ['Allgemeines Dreieck'],
    'B-BAFEP 3.1': ['Polynomfunktionen'], 'B-BAFEP 3.2': ['Folgen und Reihen'], 'B-BAFEP 3.3': ['Potenzen und Logarithmen'],
    'B-BAFEP 4.1': ['Funktionen aus Bedingungen (Umkehraufgaben)'], 'B-BAFEP 5.1': ['Regression und Korrelation'],
    'B-BAFEP 5.2': ['Zufallsvariablen'],
}
for cl in ('HAK', 'HUM'):
    BHS.update({f'B-{cl} 2.1': ['Lineare Optimierung'] if cl == 'HUM' else ['Matrizen und Gozinto-Graphen'],
                f'B-{cl} 2.2': ['Lineare Optimierung'] if cl == 'HUM' else ['Matrizen und Gozinto-Graphen'],
                f'B-{cl} 2.3': ['Matrizen und Gozinto-Graphen'],
                **{f'B-{cl} 3.{i}': ['Finanzmathematik'] for i in (1, 2, 3, 4, 6)},
                f'B-{cl} 3.5': ['Beschränktes und logistisches Wachstum'],
                **{f'B-{cl} 4.{i}': ['Kosten- und Preistheorie'] for i in range(1, 6)},
                f'B-{cl} 5.1': ['Normalverteilung'], f'B-{cl} 5.2': ['Regression und Korrelation'],
                f'B-{cl} 5.3': ['Regression und Korrelation'], f'B-{cl} 5.4': ['Bedingte Wahrscheinlichkeit'], f'B-{cl} 5.5': ['Statistik']})

TAGS = [  # Teilwort im Schlagwort -> Thema
    (('kurvendiskussion', 'extremstelle', 'wendestelle', 'wendepunkt', 'hochpunkt', 'tiefpunkt', 'monotonie', 'kruemmung', 'extrempunkt'), 'Kurvendiskussion'),
    (('extremwert', 'extremwertaufgabe', 'optimale-', 'optimierungsproblem'), 'Extremwertaufgaben'),
    (('umkehraufgabe', 'funktion-aufstellen', 'aus-bedingungen'), 'Funktionen aus Bedingungen (Umkehraufgaben)'),
    (('gleichungssystem', 'lgs'), 'Gleichungssysteme'), (('matrix', 'matrizen', 'gozinto'), 'Matrizen und Gozinto-Graphen'),
    (('prozent', 'promille'), 'Prozentrechnung'), (('kosten', 'erloes', 'gewinn', 'cournot', 'break-even'), 'Kosten- und Preistheorie'),
    (('geschwindigkeit', 'beschleunigung', 'bewegung', 'weg-zeit'), 'Bewegungsaufgaben'),
    (('logistisch', 'beschraenkt', 'saettigung'), 'Beschränktes und logistisches Wachstum'),
    (('exponential', 'halbwertszeit', 'verdopplung', 'verdoppelung', 'wachstumsfaktor', 'zerfall'), 'Exponentialfunktionen (Wachstum und Zerfall)'),
    (('sinus', 'cosinus', 'periode', 'amplitude', 'winkelfunktion'), 'Winkelfunktionen'),
    (('sinussatz', 'kosinussatz', 'cosinussatz', 'allgemeines-dreieck'), 'Allgemeines Dreieck'),
    (('vektor', 'skalarprodukt'), 'Vektoren'), (('integral', 'stammfunktion', 'flaeche-zwischen', 'flaecheninhalt-integral'), 'Integralrechnung'),
    (('ableitung', 'tangente', 'differential'), 'Differentialrechnung'), (('aenderungsrate', 'differenzenquotient'), 'Änderungsmaße'),
    (('binomial',), 'Binomialverteilung'), (('normalverteil',), 'Normalverteilung'), (('regression', 'korrelation'), 'Regression und Korrelation'),
    (('bedingte',), 'Bedingte Wahrscheinlichkeit'), (('baumdiagramm', 'laplace', 'gegenereignis'), 'Wahrscheinlichkeit'),
    (('median', 'mittelwert', 'boxplot', 'quartil', 'standardabweichung', 'histogramm'), 'Statistik'),
    (('quadratische-gleichung',), 'Quadratische Gleichungen'), (('quadratische-funktion', 'parabel'), 'Quadratische Funktionen'),
    (('lineare-funktion',), 'Lineare Funktionen'), (('polynom',), 'Polynomfunktionen'), (('zinseszins', 'rente', 'kredit', 'barwert'), 'Finanzmathematik'),
    (('venn', 'mengenlehre', 'mengenoperation'), 'Mengen und Venn-Diagramme'), (('folgen', 'arithmetische-folge', 'geometrische-folge', 'geometrische-reihe'), 'Folgen und Reihen'),
    (('differentialgleichung',), 'Differentialgleichungen'), (('logarithm',), 'Potenzen und Logarithmen'),
]


def topics_for(slug, coll, comps, tags):
    out = []
    add = lambda xs: out.extend(x for x in xs if x not in out)
    if coll:
        add(COLL.get(coll.split('/')[-1], []))
    for c in comps:
        if c in BHS:
            add(BHS[c])
        else:
            for pre, t in AHS:
                if c.startswith(pre):
                    add(t)
                    break
    for t in tags:
        for keys, topic in TAGS:
            if any(k in t for k in keys):
                add([topic])
    return sorted(out, key=TOPICS.index)


TOP = re.compile(r'^topics:\n(?:  - .*\n)*', re.M)


def main(dry=False):
    coll = st.collections()
    stats, changed = C.Counter(), 0
    for f in sorted(TASKS.rglob('*.yaml')):
        text = f.read_text()
        slug = re.search(r'^id: (\S+)', text, re.M).group(1)
        mm, tags = st.block(text, 'tags')
        comps = re.findall(r'^\s+- ((?:[A-Z]{2}|A\d|B-[A-Z]+) \d+\.\d+)\s*$', text, re.M)
        tp = topics_for(slug, coll.get(slug), comps, tags)
        stats.update(tp)
        if not tp:
            stats['(ohne)'] += 1
        block = 'topics:\n' + ''.join(f'  - {t}\n' for t in tp) if tp else ''
        new = TOP.sub('', text)
        anchor = mm.end() if mm else re.search(r'^technology: .*\n', new, re.M).end()
        if mm:
            mm2, _ = st.block(new, 'tags')
            anchor = mm2.end()
        new = new[:anchor] + block + new[anchor:]
        if new != text:
            changed += 1
            if not dry:
                f.write_text(new)
    print(changed, 'Dateien angepasst;', ', '.join(f'{k} {v}' for k, v in stats.most_common()))


if __name__ == '__main__':
    main(dry='--dry' in sys.argv)
