"""Erzeugt curriculum/bhs.yaml nach den offiziellen SRDP-Kompetenzkatalogen (Angewandte Mathematik).

Quellen: „Mathematische Grundkompetenzen im gemeinsamen Kern“ (Stand 09.09.2019) und die
„Schulformspezifischen Kompetenzen und Begriffe“ der Cluster (HTL 1, HTL 2, HAK, HUM, BAfEP).
Codes: Teil A „A<Bereich> <Deskriptor>“ (z. B. A2 2.7 = Deskriptor 2.7), Teil B „B-<Cluster> <Deskriptor>“
(z. B. B-HAK 4.3 = B_W_4.3). HTL 1 und HTL 2 sind zum Plattform-Cluster HTL zusammengeführt; der
offizielle Code steht in Klammern. Beschreibungen sind eigene, verkürzte Formulierungen.
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / 'curriculum' / 'bhs.yaml'

A = [
    ('A1', 'Zahlen und Maße', 'A1 1', 'Zahlen, Größen und Einheiten', [
        ('1.1', 'Mit natürlichen, ganzen, rationalen und reellen Zahlen rechnen und sie auf der Zahlengeraden darstellen', []),
        ('1.2', 'Zahlen in Fest- und Gleitkommadarstellung (a · 10^k) verstehen und anwenden', ['A1 1.1']),
        ('1.3', 'Einheiten mit Vorsilben (Nano bis Tera) umrechnen und Größen als Maßzahl mal Einheit verstehen', ['A1 1.2']),
        ('1.4', 'Ergebnisse abschätzen und in sinnvoller Genauigkeit runden', ['A1 1.1']),
        ('1.5', 'Prozent- und Promilleangaben im Kontext verstehen und anwenden', ['A1 1.1']),
        ('1.6', 'Den Betrag einer Zahl verstehen und anwenden', ['A1 1.1']),
    ]),
    ('A2', 'Algebra und Geometrie', 'A2 2', 'Terme, Gleichungen und Geometrie', [
        ('2.1', 'Mit Termen rechnen', ['A1 1.1']),
        ('2.2', 'Rechenregeln für Potenzen und Wurzeln anwenden', ['A2 2.1']),
        ('2.3', 'Rechengesetze für Logarithmen anwenden', ['A2 2.2']),
        ('2.4', 'Probleme mit linearen Gleichungen in einer Unbekannten modellieren, lösen und deuten', ['A2 2.1']),
        ('2.5', 'Formeln der elementaren Geometrie (Flächen, Volumina, Pythagoras, Ähnlichkeit) anwenden und erstellen', ['A2 2.1']),
        ('2.6', 'Zusammenhänge durch Formeln modellieren, umformen und die Abhängigkeit der Größen deuten', ['A2 2.4']),
        ('2.7', 'Lineare Gleichungssysteme in zwei Variablen aufstellen, lösen und Lösungsfälle deuten', ['A2 2.4']),
        ('2.8', 'Lineare Gleichungssysteme in mehreren Variablen mit Technologie lösen und deuten', ['A2 2.7']),
        ('2.9', 'Quadratische Gleichungen aufstellen, lösen und Lösungsfälle deuten', ['A2 2.4']),
        ('2.10', 'Exponentialgleichungen vom Typ a^(k·x) = b lösen', ['A2 2.3']),
        ('2.11', 'Polynom-, Exponential- und trigonometrische Gleichungen mit Technologie lösen und deuten', ['A2 2.9']),
        ('2.12', 'Sinus, Cosinus und Tangens im rechtwinkeligen Dreieck anwenden', ['A2 2.5']),
    ]),
    ('A3', 'Funktionale Zusammenhänge', 'A3 3', 'Funktionen und Modelle', [
        ('3.1', 'Funktionen als eindeutige Zuordnung verstehen, Graphen darstellen und Funktionswerte deuten', ['A2 2.6']),
        ('3.2', 'Mit linearen Funktionen modellieren, Parameter deuten und Graphen skizzieren', ['A3 3.1']),
        ('3.3', 'Potenzfunktionen und ihre Eigenschaften (Symmetrie, Polstelle, Asymptoten) deuten', ['A3 3.1']),
        ('3.4', 'Null-, Extrem- und Wendestellen sowie Monotonie von Polynomfunktionen bestimmen und deuten', ['A3 3.1']),
        ('3.5', 'Exponentialfunktionen als Wachstums- und Abnahmemodelle deuten; Verdoppelungs- und Halbwertszeit', ['A3 3.1', 'A2 2.10']),
        ('3.6', 'Lineare und exponentielle Modelle vergleichen und ihre Angemessenheit beurteilen', ['A3 3.2', 'A3 3.5']),
        ('3.7', 'Nullstellen bestimmen und als Lösungen von Gleichungen deuten', ['A3 3.1']),
        ('3.8', 'Schnittpunkte zweier Funktionsgraphen bestimmen und deuten', ['A3 3.7']),
        ('3.9', 'Mit linearen, Polynom- und Exponentialfunktionen modellieren (inkl. Kosten, Erlös, Gewinn, Zinseszins)', ['A3 3.2', 'A3 3.4', 'A3 3.5']),
        ('3.10', 'Sinus-, Cosinus- und Tangensfunktion im Bogenmaß, Einheitskreis', ['A2 2.12']),
    ]),
    ('A4', 'Analysis', 'A4 4', 'Differential- und Integralrechnung', [
        ('4.1', 'Grenzwerte und Stetigkeit intuitiv deuten', ['A3 3.1']),
        ('4.2', 'Differenzen- und Differentialquotient als mittlere und lokale Änderungsrate deuten und anwenden', ['A4 4.1']),
        ('4.3', 'Ableitungsregeln (Faktor-, Summen-, Produkt-, Kettenregel) anwenden', ['A4 4.2']),
        ('4.4', 'Monotonie, Tangentensteigung, Extrema, Krümmung und Wendepunkte mit Ableitungen bestimmen und deuten', ['A4 4.3']),
        ('4.5', 'Zusammenhang zwischen Funktion, Ableitung und Stammfunktion deuten; Integral als Gesamteffekt', ['A4 4.4']),
        ('4.6', 'Stammfunktionen von Potenz- und Polynomfunktionen berechnen', ['A4 4.5']),
        ('4.7', 'Bestimmtes Integral als Grenzwert einer Produktsumme deuten', ['A4 4.6']),
        ('4.8', 'Bestimmtes Integral als orientierten Flächeninhalt berechnen und anwenden', ['A4 4.6']),
    ]),
    ('A5', 'Stochastik', 'A5 5', 'Statistik und Wahrscheinlichkeit', [
        ('5.1', 'Daten aufbereiten, Häufigkeiten bestimmen und in Diagrammen darstellen', []),
        ('5.2', 'Lage- und Streuungsmaße berechnen und deuten; Boxplots erstellen und deuten', ['A5 5.1']),
        ('5.3', 'Laplace-Wahrscheinlichkeit; Zusammenhang mit relativen Häufigkeiten', ['A5 5.1']),
        ('5.4', 'Mehrstufige Zufallsexperimente mit Baumdiagrammen und Pfadregeln berechnen', ['A5 5.3']),
        ('5.5', 'Mit der Binomialverteilung modellieren, Wahrscheinlichkeiten und Erwartungswert berechnen', ['A5 5.4']),
        ('5.6', 'Mit der Normalverteilung modellieren, Wahrscheinlichkeiten und Quantile berechnen', ['A5 5.2']),
    ]),
]

B = {
    'HTL': ('Teil B – Cluster HTL', [
        ('1', 'Zahlen und Fehler', [
            ('1.1', 'Absolute und relative Fehler verstehen und anwenden (B_T_1.1)', ['A1 1.4']),
            ('1.2', 'Komplexe Zahlen darstellen, umrechnen und mit ihnen rechnen – HTL 2 (B_T2_1.2)', ['A1 1.1']),
        ]),
        ('2', 'Algebra und Geometrie', [
            ('2.1', 'Trigonometrie des allgemeinen Dreiecks: Sinussatz, Cosinussatz, Flächeninhalt (B_T_2.1)', ['A2 2.12']),
            ('2.2', 'Exponential- und Logarithmusgleichungen mit Technologie lösen (B_T_2.2)', ['A2 2.10']),
            ('2.3', 'Vektoren in ℝ² (HTL 2 auch ℝ³) verstehen und anwenden (B_T1_2.3, B_T2_2.4)', ['A2 2.5']),
            ('2.4', 'Quadratische Gleichungen mit komplexen Lösungen lösen und deuten – HTL 2 (B_T2_2.3)', ['A2 2.9']),
            ('2.5', 'Lineare Gleichungssysteme in Matrizenschreibweise darstellen – HTL 2 (B_T2_2.5)', ['A2 2.8']),
        ]),
        ('3', 'Funktionale Zusammenhänge', [
            ('3.1', 'Funktion und Umkehrfunktion: Spiegelung an der 1. Mediane deuten (B_T_3.1)', ['A3 3.1']),
            ('3.2', 'Lineare, quadratische, Wurzel-, Potenz-, Exponential-, Logarithmus- und Winkelfunktionen darstellen und verknüpfen (B_T_3.2)', ['A3 3.5']),
            ('3.3', 'Mit Polynom- und Winkelfunktionen anwendungsbezogen modellieren (B_T1_3.3, B_T2_3.3)', ['A3 3.9']),
            ('3.4', 'Logarithmische Skalierung deuten und anwenden – HTL 2 (B_T2_3.4)', ['A2 2.3']),
        ]),
        ('4', 'Analysis', [
            ('4.1', 'Asymptotisches Verhalten bei Sättigungs- und Abklingfunktionen, Unstetigkeitsstellen (B_T_4.1)', ['A4 4.1']),
            ('4.2', 'Ableitungen von Winkel-, Logarithmus- und zusammengesetzten Funktionen (B_T1_4.2, B_T2_4.2)', ['A4 4.3']),
            ('4.3', 'Stammfunktionen von Winkel- und Exponentialfunktionen (B_T1_4.3, B_T2_4.3)', ['A4 4.6']),
            ('4.4', 'Differentialrechnung anwendungsbezogen: modellieren, berechnen, deuten (B_T1_4.4, B_T2_4.4)', ['A4 4.4']),
            ('4.5', 'Integralrechnung anwendungsbezogen: modellieren, berechnen, deuten (B_T1_4.5, B_T2_4.5)', ['A4 4.8']),
            ('4.6', 'Änderungsraten mit Differentialgleichungen dy/dx = k·y bzw. k·(r − y) modellieren – HTL 2 (B_T2_4.6)', ['A4 4.2']),
            ('4.7', 'Lineare Differentialgleichungen 1. Ordnung lösen (Trennen der Variablen) – HTL 2 (B_T2_4.7)', ['B-HTL 4.6']),
        ]),
        ('5', 'Stochastik', [
            ('5.1', 'Normalverteilung: Dichte und Verteilungsfunktion, μ bzw. σ aus Bedingungen ermitteln (B_T_5.1)', ['A5 5.6']),
            ('5.2', 'Verteilung des Stichprobenmittelwerts normalverteilter Werte (B_T_5.2)', ['B-HTL 5.1']),
            ('5.3', 'Schätzwerte und zweiseitige Konfidenzintervalle für μ (B_T_5.3)', ['B-HTL 5.2']),
            ('5.4', 'Lineare Regression und Korrelation (B_T_5.4)', ['A5 5.2']),
            ('5.5', 'Ausgleichsfunktionen und Methode der kleinsten Quadrate – HTL 2 (B_T2_5.5)', ['B-HTL 5.4']),
        ]),
    ]),
    'HAK': ('Teil B – Cluster HAK', [
        ('2', 'Matrizen', [
            ('2.1', 'Wirtschaftliche Sachverhalte mit Matrizen modellieren und deuten (B_W2_2.1)', ['A2 2.8']),
            ('2.2', 'Mit Matrizen rechnen, Inverse mit Technologie bestimmen (B_W2_2.2)', ['B-HAK 2.1']),
            ('2.3', 'Produktionsprozesse mit Gozinto-Graphen und Matrizen modellieren (B_W2_2.3)', ['B-HAK 2.2']),
        ]),
        ('3', 'Finanzmathematik und Änderungsprozesse', [
            ('3.1', 'Zahlungen auf einer Zeitachse darstellen und deuten (B_W_3.1)', ['A3 3.9']),
            ('3.2', 'Zahlungsströme mit Zinseszinsrechnung: Barwert, Endwert, Zinssatz (B_W_3.2)', ['B-HAK 3.1']),
            ('3.3', 'Rentenrechnung mit geometrischen Reihen (B_W_3.3)', ['B-HAK 3.2']),
            ('3.4', 'Sparformen, Kredite und Schuldtilgung (B_W_3.4)', ['B-HAK 3.3']),
            ('3.5', 'Änderungsprozesse linear, exponentiell, beschränkt und logistisch modellieren (B_W_3.5)', ['A3 3.6']),
            ('3.6', 'Investitionsrechnung: Kapitalwert und interner Zinssatz (B_W2_3.6)', ['B-HAK 3.2']),
        ]),
        ('4', 'Kosten- und Preistheorie', [
            ('4.1', 'Kosten-, Nachfrage-, Erlös- und Gewinnfunktionen mit Polynomfunktionen modellieren (B_W_4.1)', ['A3 3.9']),
            ('4.2', 'Verläufe von Preis-, Erlös-, Kosten- und Gewinnfunktion deuten; Nullstellen, Extrema, Wendepunkt (B_W_4.2)', ['A4 4.4']),
            ('4.3', 'Betriebsoptimum, Betriebsminimum und Preisuntergrenzen mit Stückkosten bestimmen (B_W_4.3)', ['B-HAK 4.2']),
            ('4.4', 'Grenzfunktionen als Ableitungen; Stammfunktionen von Grenzfunktionen (B_W_4.4)', ['A4 4.5']),
            ('4.5', 'Angebotsfunktion und Marktgleichgewicht (B_W2_4.5)', ['B-HAK 4.1']),
        ]),
        ('5', 'Stochastik und Statistik', [
            ('5.1', 'Erwartungswert bzw. Standardabweichung einer Normalverteilung aus Bedingungen bestimmen (B_W_5.1)', ['A5 5.6']),
            ('5.2', 'Lineare, quadratische, kubische und exponentielle Regression (B_W2_5.2)', ['A5 5.2']),
            ('5.3', 'Korrelationskoeffizient nach Pearson ermitteln und deuten (B_W_5.3)', ['B-HAK 5.2']),
            ('5.4', 'Additionssatz und bedingte Wahrscheinlichkeit (B_W2_5.4)', ['A5 5.4']),
            ('5.5', 'Mittlere prozentuelle Änderung mit dem geometrischen Mittel (B_W2_5.5)', ['A1 1.5']),
        ]),
    ]),
    'HUM': ('Teil B – Cluster HUM (inkl. HLFS)', [
        ('2', 'Lineare Optimierung', [
            ('2.1', 'Lineare Ungleichungssysteme in zwei Variablen und ihren Lösungsbereich (B_W1_2.1)', ['A2 2.7']),
            ('2.2', 'Lineare Optimierung: Zielfunktion aufstellen und Optimum bestimmen (B_W1_2.2)', ['B-HUM 2.1']),
        ]),
        ('3', 'Finanzmathematik und Änderungsprozesse', [
            ('3.1', 'Zahlungen auf einer Zeitachse darstellen und deuten (B_W_3.1)', ['A3 3.9']),
            ('3.2', 'Zahlungsströme mit Zinseszinsrechnung: Barwert, Endwert, Zinssatz (B_W_3.2)', ['B-HUM 3.1']),
            ('3.3', 'Rentenrechnung mit geometrischen Reihen (B_W_3.3)', ['B-HUM 3.2']),
            ('3.4', 'Sparformen, Kredite und Schuldtilgung (B_W_3.4)', ['B-HUM 3.3']),
            ('3.5', 'Änderungsprozesse linear, exponentiell, beschränkt und logistisch modellieren (B_W_3.5)', ['A3 3.6']),
        ]),
        ('4', 'Kosten- und Preistheorie', [
            ('4.1', 'Kosten-, Nachfrage-, Erlös- und Gewinnfunktionen mit Polynomfunktionen modellieren (B_W_4.1)', ['A3 3.9']),
            ('4.2', 'Verläufe von Preis-, Erlös-, Kosten- und Gewinnfunktion deuten; Nullstellen, Extrema, Wendepunkt (B_W_4.2)', ['A4 4.4']),
            ('4.3', 'Betriebsoptimum, Betriebsminimum und Preisuntergrenzen mit Stückkosten bestimmen (B_W_4.3)', ['B-HUM 4.2']),
            ('4.4', 'Grenzfunktionen als Ableitungen; Stammfunktionen von Grenzfunktionen (B_W_4.4)', ['A4 4.5']),
        ]),
        ('5', 'Stochastik und Statistik', [
            ('5.1', 'Erwartungswert bzw. Standardabweichung einer Normalverteilung aus Bedingungen bestimmen (B_W_5.1)', ['A5 5.6']),
            ('5.2', 'Lineare, quadratische, kubische und exponentielle Regression (B_W1_5.2)', ['A5 5.2']),
            ('5.3', 'Korrelationskoeffizient nach Pearson ermitteln und deuten (B_W_5.3)', ['B-HUM 5.2']),
        ]),
    ]),
    'BAFEP': ('Teil B – Cluster BAfEP (inkl. BASOP, BRP)', [
        ('1', 'Mengen', [
            ('1.1', 'Mengenverknüpfungen und Venn-Diagramme (B_P_1.1)', ['A1 1.1']),
        ]),
        ('2', 'Vektoren und Trigonometrie', [
            ('2.1', 'Vektoren in ℝ² verstehen und anwenden (B_P_2.1)', ['A2 2.5']),
            ('2.2', 'Trigonometrie des allgemeinen Dreiecks (B_P_2.2)', ['A2 2.12']),
        ]),
        ('3', 'Funktionen und Folgen', [
            ('3.1', 'Mit Polynomfunktionen bis Grad 4 modellieren (B_P_3.1)', ['A3 3.4']),
            ('3.2', 'Mit arithmetischen und geometrischen Folgen modellieren (B_P_3.2)', ['A3 3.6']),
            ('3.3', 'Mit Logarithmusfunktionen (Basis e und 10) modellieren (B_P_3.3)', ['A2 2.3']),
        ]),
        ('4', 'Analysis', [
            ('4.1', 'Polynomfunktionen bis Grad 4 aus Bedingungen aufstellen („Umkehraufgaben“) (B_P_4.1)', ['A4 4.4']),
        ]),
        ('5', 'Stochastik und Statistik', [
            ('5.1', 'Ausgleichs- bzw. Regressionsfunktionen mit Technologie bestimmen und deuten (B_P_5.1)', ['A5 5.2']),
            ('5.2', 'Diskrete Zufallsvariablen: Verteilung, Erwartungswert und Varianz (B_P_5.2)', ['A5 5.4']),
        ]),
    ]),
}


def comp(code, desc, req, grades, cluster=None):
    s = f"          - {{\n              code: {code},\n              grades: [{grades[0]}, {grades[1]}],\n"
    s += f"              description: '{desc.replace(chr(39), chr(39) * 2)}',\n"
    if req:
        s += f"              requires: [{', '.join(req)}],\n"
    if cluster:
        s += f"              cluster: {cluster},\n"
    return s + '            }\n'


def main():
    out = ['# BHS – Angewandte Mathematik: Teil A (gemeinsamer Kern) und Teil B (Cluster).',
           '# Nach den offiziellen SRDP-Katalogen „Mathematische Grundkompetenzen im gemeinsamen Kern“',
           '# (Stand 09.09.2019) und „Schulformspezifische Kompetenzen und Begriffe“ je Cluster.',
           '# Codes: A<Bereich> <Deskriptor> (Teil A), B-<Cluster> <Deskriptor> (Teil B); offizieller Code in Klammern.',
           '# Erzeugt mit import/bhs-catalog.py – nicht von Hand bearbeiten.',
           'exam: BHS_ANGEWANDTE_MATHEMATIK', "version: '2027.1'", 'title: BHS – Angewandte Mathematik',
           'sourceUrl: https://www.matura.gv.at/srdp/angewandte-mathematik', 'areas:']
    s = '\n'.join(out) + '\n'
    for area, name, ch, title, comps in A:
        s += f'  - code: {area}\n    name: {name}\n    chapters:\n      - code: {ch}\n        title: {title}\n        competences:\n'
        for c, d, req in comps:
            s += comp(f'{area} {c}', d, req, (9, 13))
    for cl, (name, chapters) in B.items():
        s += f'  - code: B-{cl}\n    name: {name}\n    chapters:\n'
        for ch, title, comps in chapters:
            s += f'      - code: B-{cl} {ch}\n        title: {title}\n        competences:\n'
            for c, d, req in comps:
                s += comp(f'B-{cl} {c}', d, req, (11, 13), cl)
    OUT.write_text(s)
    print('ok', OUT)


if __name__ == '__main__':
    main()
