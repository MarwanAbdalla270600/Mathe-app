"""Altmatura BHS – Teil B 2025-PT1, Teile ohne SRDP-Gegenstück: James Bond BAfEP (a1, c1, c2), Kleiderständer HAK/HUM (b2, c1),
Spielesammlung BAfEP (a1, a2, b1), Konsumkredite HAK/HUM (a1, c1, c2)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et

seed(33485)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


eur = lambda v: f'€ {et(round(v, 2), 2)}'
pct = lambda p: f'${dm(round(100 * p, 2))}$ %'

# ---------------------------------------------------------------- James Bond (BAfEP)
T = Alt('bhs-2025-PT1-B-BAFEP-james bond', 'james-bond-venn-bereich-hypergeometrisch-erwartungswert-autos', 'James Bond: Bereich im Venn-Diagramm, Filmabend-Wahrscheinlichkeit und Erwartungswert',
        ['teil b', 'venn-diagramm', 'wahrscheinlichkeit', 'erwartungswert', 'zufallsvariable'], grade=10, diff=2, mins=10)
T.context = '$G$ … Menge aller [[o.N]] Filme einer Agentenreihe, $O$ … Filme mit Oscar, $S$ … Filme mit einem Schauplatz in Österreich, $A$ … Filme, in denen der Agent einen Sportwagen einer bestimmten Marke fährt.'
T.mc('a1', ['B-BAFEP 1.1'], 'Ein Film [[o.desc]]. In welcher Menge liegt er?', 'Zutreffende Mengen schneiden, nicht zutreffende abziehen', '[[o.a1A]]')
T.mc('c1', ['B-BAFEP 5.2'], 'In [[o.k]] der [[o.N]] Filme spielt derselbe Schauspieler die Hauptrolle. Für einen Filmabend werden [[o.m]] verschiedene Filme zufällig ausgewählt. Wie groß ist die Wahrscheinlichkeit, dass er in mindestens einem davon die Hauptrolle spielt?', 'Gegenereignis: kein ausgewählter Film mit ihm (Ziehen ohne Zurücklegen)', '[[o.c1A]]')
T.mc('c2', ['B-BAFEP 5.2'], 'Für die Anzahl $X$ der Autos, die der Agent in einem zufällig ausgewählten Film fährt, gilt: [[o.tab]]. Wie groß ist $E(X)$?', '$E(X) = \\sum x_i \\cdot P(X = x_i)$ mit $P = \\frac{\\text{Anzahl der Filme}}{[[o.N]]}$', '[[o.c2A]]')
regions = [('hat einen Schauplatz in Österreich und der Agent fährt darin den Sportwagen, aber er hat keinen Oscar gewonnen', '(S \\cap A) \\setminus O'),
           ('hat einen Oscar gewonnen, aber weder einen Schauplatz in Österreich noch den Sportwagen', 'O \\setminus (S \\cup A)'),
           ('hat einen Oscar gewonnen und einen Schauplatz in Österreich, der Agent fährt aber nicht den Sportwagen', '(O \\cap S) \\setminus A'),
           ('hat weder einen Oscar gewonnen noch einen Schauplatz in Österreich, der Agent fährt aber den Sportwagen', 'A \\setminus (O \\cup S)'),
           ('erfüllt alle drei Eigenschaften', 'O \\cap S \\cap A')]
tabs = [[5, 6, 8, 3, 0, 1, 1], [4, 7, 7, 4, 1, 1, 0], [6, 6, 6, 3, 2, 0, 1], [3, 8, 8, 2, 2, 1, 0], [7, 5, 6, 4, 1, 0, 1]]
V = []
for (desc, ok), (k, m), tb in grid(regions, [(6, 3), (5, 3), (7, 4), (4, 2), (6, 4)], tabs):
    N = sum(tb)
    o = dict(N=N, desc=desc, k=k, m=m, tab=', '.join(f'{c} Film{"e" if c > 1 else ""} mit {i + 1} Auto{"s" if i else ""}' for i, c in enumerate(tb) if c))
    o.update(four('a1', f'${ok}$', [f'${e}$' for _, e in regions if e != ok] + ['$S \\cup A \\setminus O$']))
    p = 1 - math.comb(N - k, m) / math.comb(N, m)
    o.update(four('c1', pct(p), [pct(1 - ((N - k) / N) ** m), pct(m * k / N), pct(k / N), pct(math.comb(N - k, m) / math.comb(N, m))]))
    e = sum((i + 1) * c for i, c in enumerate(tb)) / N
    ee = lambda v: f'$E(X) \\approx {dm(round(v, 2))}$'
    o.update(four('c2', ee(e), [ee(sum(range(1, 8)) / 7), ee(sum((i + 1) * c for i, c in enumerate(tb)) / 7), ee(max(range(7), key=lambda i: tb[i]) + 1 + 0.0), ee(e + 0.5)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kleiderständer (HAK, HUM)
T = Alt('bhs-2025-PT1-B-HAK-kleiderständer', 'kleiderstaender-durchschnittskosten-preisuntergrenzen-lueckentext', 'Kleiderständer: Durchschnittskosten und Preisuntergrenzen',
        ['teil b', 'kostenfunktion', 'durchschnittskosten', 'preisuntergrenze', 'betriebsminimum', 'betriebsoptimum'], grade=12, diff=2, mins=7, also=['bhs-2025-PT1-B-HUM-kleiderständer'])
T.context = 'Für die Kosten von Kleiderständern der Marke B gilt $K(x) = [[o.a]] \\cdot x^3 - [[o.b]] \\cdot x^2 + [[o.c]] \\cdot x + [[o.F]]$ ($x$ in ME, $K(x)$ in GE).'
T.mc('b2', ['B-HAK 4.3', 'B-HUM 4.3'], 'Wie hoch sind die Durchschnittskosten bei einer Produktion von [[o.x]] ME?', '$\\bar K(x) = \\frac{K(x)}{x}$', '[[o.b2A]]')
T.mc('c1', ['B-HAK 4.3', 'B-HUM 4.3'], 'Durch Einsetzen der Stelle [[o.wo]] in die … erhält man die … . Welche Ergänzung ist richtig?', 'Betriebsminimum ↔ variable Stückkosten; Betriebsoptimum ↔ Stückkosten', '[[o.c1A]]')
V = []
for (a, b, c, F), x, bo in grid([(0.001, 0.12, 9, 400), (0.002, 0.18, 10, 300), (0.0015, 0.1, 8, 500), (0.0008, 0.09, 7, 350)], [60, 40, 80], [True, False]):
    K = a * x ** 3 - b * x ** 2 + c * x + F
    o = dict(a=dm(a), b=dm(b), c=c, F=F, x=x, wo='des Betriebsminimums' if bo else 'des Betriebsoptimums')
    g = lambda v: f'rund ${dm(round(v, 2))}$ GE/ME'
    o.update(four('b2', g(K / x), [g((K - F) / x), g(3 * a * x * x - 2 * b * x + c), g(K / 100), g(K / x + F / x)]))
    opts = {True: 'variable Durchschnittskostenfunktion … kurzfristige Preisuntergrenze', False: 'Durchschnittskostenfunktion … langfristige Preisuntergrenze'}
    o.update(four('c1', opts[bo], [opts[not bo], 'Gesamtkostenfunktion … minimalen Kosten', 'variable Durchschnittskostenfunktion … langfristige Preisuntergrenze' if bo else 'Durchschnittskostenfunktion … kurzfristige Preisuntergrenze',
                                     'Grenzkostenfunktion … Cournot’schen Preis']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Spielesammlung (BAfEP)
T = Alt('bhs-2025-PT1-B-BAFEP-spielesammlung', 'spielesammlung-skalarprodukt-gegenvektor-gleiche-laenge', 'Spielesammlung: Skalarprodukt null, Gegenvektor und Vektoren gleicher Länge',
        ['teil b', 'vektoren', 'skalarprodukt', 'betrag', 'gegenvektor'], grade=10, diff=1, mins=8)
T.context = 'Spielzüge auf einem Spielbrett werden durch Vektoren beschrieben ($x$, $y$ in Längeneinheiten).'
T.mc('a1', ['B-BAFEP 2.1'], 'Für zwei Spielzug-Vektoren gilt $\\vec a = [[o.a]]$, $\\vec b = [[o.b]]$ und $\\vec a \\cdot \\vec b = 0$. Was bedeutet das geometrisch?', 'Skalarprodukt null', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 2.1'], 'Der Vektor $\\vec c$ ist der Gegenvektor von $\\vec b$. Welche Aussage trifft **nicht** zu?', 'Gegenvektor: gleiche Länge, entgegengesetzte Richtung', '[[o.a2A]]')
T.mc('b1', ['B-BAFEP 2.1'], 'Zwei Spielzüge sind $\\vec u = [[o.u]]$ und $\\vec v = [[o.v]]$. Welche Aussage über ihre Längen trifft zu?', '$|\\vec w| = \\sqrt{w_x^2 + w_y^2}$', '[[o.b1A]]')
vec = lambda x, y: f'\\begin{{pmatrix}} {x} \\\\ {y} \\end{{pmatrix}}'
V = []
for (ax, ay, s), (u, v, L, same) in grid([(2, 2, 1), (3, 1, 2), (1, 2, 1), (2, -1, 3), (3, 3, 1)],
                                          [((4, 0), ('2', '2 \\cdot \\sqrt{3}'), 4, True), ((0, 6), ('3 \\cdot \\sqrt{3}', '3'), 6, True), ((5, 0), ('3', '4'), 5, True),
                                           ((0, 4), ('2', '3'), 4, False), ((6, 0), ('4', '4'), 6, False), ((-2, 0), ('1', '\\sqrt{3}'), 2, True)]):
    bx, by = -ay * s, ax * s
    o = dict(a=vec(ax, ay), b=vec(bx, by), u=vec(*u), v=vec(*v))
    o.update(four('a1', '$\\vec a$ und $\\vec b$ stehen normal aufeinander.', ['$\\vec a$ und $\\vec b$ sind parallel.', '$\\vec a$ und $\\vec b$ sind gleich lang.', '$\\vec a$ und $\\vec b$ heben einander auf, der Stein bleibt am Ausgangspunkt.', '$\\vec a$ oder $\\vec b$ ist der Nullvektor.']))
    o.update(four('a2', '$\\vec c = \\frac{1}{|\\vec b|} \\cdot \\vec b$', ['$|\\vec b| = |\\vec c|$', '$\\vec b = -\\vec c$', f'$\\vec b + \\vec c = {vec(0, 0)}$', '$\\vec b \\cdot \\vec c = -|\\vec b|^2$']))
    vv = {'2 \\cdot \\sqrt{3}': 12, '3 \\cdot \\sqrt{3}': 27, '\\sqrt{3}': 3}
    q = lambda t: vv[t] if t in vv else int(t) ** 2
    lv = math.sqrt(q(v[0]) + q(v[1]))
    ok = f'Beide haben die Länge ${L}$ LE.' if same else f'Sie sind verschieden lang: $|\\vec u| = {L}$ LE, $|\\vec v| \\approx {dm(round(lv, 2))}$ LE.'
    wrong = [f'Beide haben die Länge ${L}$ LE.' if not same else f'Sie sind verschieden lang: $|\\vec u| = {L}$ LE, $|\\vec v| \\approx {dm(round(lv + 1.3, 2))}$ LE.',
             f'$|\\vec v|$ ist um ${dm(round(abs(sum(map(abs, u)) - lv), 2)) if not same else 2}$ LE länger als $|\\vec u|$.', 'Man kann die Längen nicht vergleichen, weil die Vektoren in verschiedene Richtungen zeigen.',
             f'Beide haben die Länge ${L * L}$ LE.']
    o.update(four('b1', ok, wrong))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Konsumkredite (HAK, HUM)
T = Alt('bhs-2025-PT1-B-HAK-konsumkredite', 'konsumkredite-ueberziehung-gleichung-barwert-zeitachse-tilgungsplan-letzte-zeile', 'Konsumkredite: Gleichung für den Monatszinssatz, Barwerte von Ratenvarianten und letzte Tilgungsplanzeile',
        ['teil b', 'zinseszins', 'barwert', 'tilgungsplan', 'kredit', 'zeitachse'], grade=12, diff=2, mins=12, also=['bhs-2025-PT1-B-HUM-konsumkredite'])
T.context = 'Konsumkredite sind oft mit hohen Zinsen verbunden.'
T.mc('a1', ['B-HAK 3.2', 'B-HUM 3.2'], 'Ein Konto wird auf € −[[o.S]] überzogen. Nach einem und nach zwei Monaten werden jeweils € [[o.E]] eingezahlt; danach beträgt der Kontostand € [[o.End]]. Welche Gleichung liefert den Monatszinssatz $i_{12}$?', 'Schuld und Einzahlungen auf den Zeitpunkt nach 2 Monaten aufzinsen', '[[o.a1A]]')
T.mc('c1', ['B-HAK 3.1', 'B-HUM 3.1'], 'Ein Tischler bietet [[o.n]] Quartalsraten zu je € [[o.R]] bei einem Quartalszinssatz von [[o.iq]] % an; die erste Rate ist [[o.when]] nach dem Kauf fällig, die weiteren folgen vierteljährlich. Welche Berechnung liefert den Barwert?', 'Rentenendwert mit $q^{-k}$ abzinsen; $k$ = Zeitpunkt der letzten Rate', '[[o.c1A]]')
T.mc('c2', ['B-HAK 3.4', 'B-HUM 3.4'], 'Im Tilgungsplan (Jahreszinssatz [[o.i]] %) beträgt die Restschuld am Ende des Jahres 3 € [[o.K3]]; im Jahr 4 wird der Kredit vollständig getilgt. Wie lautet die Zeile für das Jahr 4?', 'Zinsanteil = Restschuld · i; Tilgungsanteil = Restschuld', '[[o.c2A]]')
V = []
for (S, E, i12), (n, R_, iq, k1), (i, K3) in grid([(2350, 1200, 0.012), (1800, 950, 0.011), (3000, 1550, 0.0125), (2600, 1350, 0.01)], [(3, 2000, 1, 1), (3, 2000, 1, 2), (4, 1500, 1.5, 1), (4, 1500, 1.5, 3), (5, 1200, 2, 2)], [(4, 1445.18), (3.5, 980.4), (5, 2210.75)]):
    q = 1 + i12
    End = round(-S * q * q + E * q + E, 2)
    o = dict(S=et(S, 0), E=et(E, 0), End=et(End, 2), n=n, R=et(R_, 0), iq=de(iq), when='ein Quartal' if k1 == 1 else f'{k1} Quartale', i=de(i), K3=et(K3, 2))
    eq = lambda l, r: f'${l} = {r}$'
    o.update(four('a1', eq(f'-{S} \\cdot (1 + i_{{12}})^2 + {E} \\cdot (1 + i_{{12}}) + {E}', dm(End)),
                  [eq(f'-{S} \\cdot (1 + i_{{12}})^2 + {E} \\cdot (1 + i_{{12}})^2 + {E}', dm(End)), eq(f'-{S} + {E} + {E}', dm(End)),
                   eq(f'-{S} \\cdot (1 + i_{{12}}) + {E} + {E}', dm(End)), eq(f'{S} \\cdot (1 + i_{{12}})^2 - {2 * E}', dm(End))]))
    qq = dm(1 + iq / 100)
    last = k1 + n - 1
    bw = lambda e: f'${R_} \\cdot \\frac{{{qq}^{{{n}}} - 1}}{{{qq} - 1}} \\cdot {qq}^{{-{e}}}$'
    o.update(four('c1', bw(last), [bw(last + 1), bw(last - 1) if last > 1 else bw(n + 2), f'${R_} \\cdot {n}$', bw(k1)]))
    z = K3 * i / 100
    row = lambda zz, tt, aa, rr: f'Zinsanteil {eur(zz)}, Tilgungsanteil {eur(tt)}, Annuität {eur(aa)}, Restschuld {eur(rr)}'
    o.update(four('c2', row(z, K3, K3 + z, 0), [row(z, K3 - z, K3, z), row(0, K3, K3, 0), row(z, K3 + z, K3 + z, 0), row(K3 * i / 1200, K3, K3 + K3 * i / 1200, 0)]))
    V.append(o)
T.write(V)
