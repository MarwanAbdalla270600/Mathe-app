"""Altmatura BHS – Teil B 2019-PT2, Teile ohne SRDP-Gegenstück: Skulptur BAfEP (b, c2, c3), Autokauf HAK/HUM (a2–d2)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, gauss, solve, eu

seed(32148)


def mo(x):
    return eu(x, 0) if abs(x - round(x)) < 0.005 else eu(x)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Skulptur (BAfEP)
T = Alt('bhs-2019-PT2-B-BAFEP-skulptur', 'skulptur-polynom-bedingungen-vektoren-viereck', 'Skulptur: Polynom 4. Grades aus Bedingungen und ein Viereck aus Vektorpfeilen',
        ['teil b', 'polynomfunktion', 'gleichungssystem', 'vektoren', 'flaeche'], grade=11, diff=2, mins=15)
T.context = 'Die waagrechte Deckfläche einer Skulptur ist (von oben betrachtet) symmetrisch zur $y$-Achse ($x$, $y$ in cm).'
T.mc('b1', ['B-BAFEP 3.1', 'A3 3.3'], 'Ein Teil des Randes wird durch $f(x) = a x^4 + b x^2 + c$ beschrieben. Der Graph geht durch $(0 \\mid [[o.c]])$ und $([[o.x1]] \\mid [[o.y1]])$, und es gilt $f\'(1) = [[o.s]]$. Welches Gleichungssystem liefert $a$, $b$, $c$?',
     '$f\'(x) = 4 a x^3 + 2 b x$', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 3.1', 'A3 3.3'], 'Welche Koeffizienten ergeben sich?', 'Gleichungssystem mit Technologie lösen.', '[[o.b2A]]')
T.mc('c2', ['B-BAFEP 2.2', 'A2 2.12'], 'Ausgehend vom Punkt $(0 \\mid [[o.p]])$ wird der Vektor $\\vec{a} = \\begin{pmatrix} [[o.a1]] \\\\ [[o.a2]] \\end{pmatrix}$ als Pfeil gezeichnet, vom Endpunkt aus der Vektor $\\vec{b} = \\begin{pmatrix} [[o.b1]] \\\\ [[o.b2]] \\end{pmatrix}$. Der Vektor $\\vec{c}$ entsteht durch Spiegelung von $\\vec{a}$ an der $y$-Achse. Welche Koordinaten hat $\\vec{c}$?',
     'Spiegelung an der $y$-Achse ändert das Vorzeichen der $x$-Koordinate.', '[[o.c2A]]')
T.mc('c3', ['B-BAFEP 2.2', 'A2 2.10'], 'Die Pfeile von $\\vec{a}$ und $\\vec{b}$ und ihre Spiegelbilder an der $y$-Achse bilden ein Viereck. Wie groß ist sein Flächeninhalt?', 'In zwei zur $y$-Achse symmetrische Dreiecke zerlegen.', '[[o.c3A]]')
V = []
for (c, x1, y1, s), (p, a1, a2, b2) in grid([(5, 2, 5, -1), (4, 2, 4, -1), (6, 2, 4, -2), (3, 2, 4, -0.5), (5, 2, 3, -1.5)], [(3, 3, 1, -3), (2, 2, 2, -3), (4, 3, -1, -1), (1, 4, 2, -4), (3, 2, 1, -2), (2, 4, 1, -2)]):
    A, B, C = gauss([[0, 0, 1], [x1 ** 4, x1 ** 2, 1], [4, 2, 0]], [c, y1, s])
    o = dict(c=c, x1=dm(x1), y1=dm(y1), s=dm(s), p=p, a1=a1, a2=a2, b1=-a1, b2=b2)
    sy = lambda *e: '; '.join(f'${x}$' for x in e)
    o.update(four('b1', sy(f'c = {c}', f'{dm(x1 ** 4)} a + {dm(x1 ** 2)} b + c = {dm(y1)}', f'4 a + 2 b = {dm(s)}'),
                  [sy(f'c = {c}', f'{dm(x1 ** 4)} a + {dm(x1 ** 2)} b + c = {dm(y1)}', f'a + b + c = {dm(s)}'), sy(f'c = {c}', f'{dm(4 * x1 ** 3)} a + {dm(2 * x1)} b = {dm(y1)}', f'4 a + 2 b = {dm(s)}'),
                   sy(f'a = {c}', f'{dm(x1 ** 4)} a + {dm(x1 ** 2)} b + c = {dm(y1)}', f'4 a + 2 b = {dm(s)}'), sy(f'c = {c}', f'{dm(x1 ** 4)} a + {dm(x1 ** 2)} b + c = {dm(y1)}', f'4 a + 2 b + c = {dm(s)}')]))
    cf = lambda a, b, cc: f'$a = {dm(round(a, 4))}$, $b = {dm(round(b, 4))}$, $c = {dm(round(cc, 4))}$'
    A2, B2, C2 = gauss([[0, 0, 1], [x1 ** 4, x1 ** 2, 1], [1, 1, 1]], [c, y1, s])
    o.update(four('b2', cf(A, B, C), [cf(A2, B2, C2), cf(-A, -B, C), cf(B, A, C), cf(A, B, 0)]))
    vv = lambda x, y: f'$\\vec{{c}} = \\begin{{pmatrix}} {x} \\\\ {y} \\end{{pmatrix}}$'
    o.update(four('c2', vv(-a1, a2), [vv(a1, -a2), vv(-a1, -a2), vv(a2, a1), vv(a1, a2)]))
    # Endpunkte: P0 = (0|p), P1 = (a1|p+a2), P2 = (0|p+a2+b2)
    y2 = p + a2 + b2
    area = abs(p - y2) * a1  # 2 · (1/2 · Basis · Höhe)
    if y2 == p:
        continue
    q = lambda x: f'${dm(x)}$ cm²'
    fc = four('c3', q(area), [q(x) for x in (area / 2, 2 * area, a1 * abs(a2), abs(a1 * b2), area + a1, a1 * (abs(a2) + abs(b2))) if x > 0])
    if not fc:
        continue
    o.update(fc)
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Autokauf (HAK, HUM)
T = Alt('bhs-2019-PT2-B-HAK-autokauf', 'autokauf-null-prozent-drittelfinanzierung-tilgungsplan-zinssatz', 'Autokauf: Null-Prozent-Finanzierung, Drittelfinanzierung, Tilgungsplan und effektiver Zinssatz',
        ['teil b', 'finanzmathematik', 'barwert', 'tilgungsplan', 'rentenrechnung', 'zinssatz'], grade=12, diff=3, mins=25, also=['bhs-2019-PT2-B-HUM-autokauf'])
T.context = 'Frau Kopecek möchte ein Auto mit einem Listenpreis von € $[[o.L]]$ kaufen.'
T.mc('a2', ['B-HAK 3.2', 'B-HUM 3.1', 'A1 1.4'], 'Ein Händler verlangt eine Anzahlung von € $[[o.anz]]$ und [[o.n]] nachschüssige Monatsraten zu je € $[[o.r]]$ und spricht von einer „Null-Prozent-Finanzierung“. Welche Aussage ist richtig?', 'Summe aller Zahlungen mit dem Listenpreis vergleichen.', '[[o.a2A]]')
T.mc('b', ['B-HAK 3.2', 'B-HUM 3.1'], 'Bei „Drittelfinanzierung“ zahlt sie sofort, am Ende des 2. Jahres und am Ende des 3. Jahres jeweils den Betrag $R$; Zinssatz [[o.i]] % p. a. Welche Gleichung gilt, und wie groß ist $R$?', 'Barwerte der drei Zahlungen addieren.', '[[o.bA]]')
T.mc('c', ['B-HAK 3.4', 'B-HUM 3.3'], 'Bei einer anderen Finanzierung werden am Ende des 1. und des 2. Jahres jeweils € $[[o.A]]$ bezahlt; Zinssatz [[o.j]] % p. a. Wie hoch ist die Restschuld am Ende des 2. Jahres, und wie hoch ist die Restzahlung am Ende des 3. Jahres?',
     'Tilgungsplan: Zinsanteil = Restschuld · Zinssatz, Tilgung = Annuität − Zinsanteil', '[[o.cA]]')
T.mc('d', ['B-HAK 3.3', 'B-HUM 3.2'], 'Bei Barzahlung gibt es [[o.rab]] % Preisnachlass. Bei welchem Jahreszinssatz sind Barzahlung und die Ratenfinanzierung (Anzahlung € $[[o.anz]]$, [[o.n]] nachschüssige Monatsraten zu € $[[o.r]]$) gleichwertig?',
     'Barpreis = Anzahlung + Barwert der Monatsraten; $q_{12}$ mit Technologie, dann $i = q_{12}^{12} - 1$', '[[o.dA]]')
V = []
for (L, anzp, n), i, (A, j), rab in grid([(17100, 0.2, 36), (21600, 0.25, 48), (15000, 0.2, 24), (24000, 0.1, 60), (18900, 0.3, 36)], [2, 2.5, 3, 1.5], [(6000, 1.5), (7500, 2), (5000, 1.8), (8000, 2.5)], [8, 6, 10, 5]):
    anz = round(L * anzp)
    r = (L - anz) / n
    if abs(r - round(r, 2)) > 1e-6 or 2 * A >= L:
        continue
    o = dict(L=mo(L), anz=mo(anz), n=n, r=mo(r), i=de(i), A=mo(A), j=de(j), rab=rab)
    o.update(four('a2', f'Richtig: $ {mo(anz)} + {n} \\cdot {mo(r)} = {mo(L)}$, es werden keine Zinsen verrechnet.',
                  [f'Falsch: $ {mo(anz)} + {n} \\cdot {mo(r)} > {mo(L)}$, es werden Zinsen verrechnet.', f'Falsch: Die Monatsraten müssten zusammen genau $ {mo(L)}$ ergeben, die Anzahlung kommt noch dazu.',
                   f'Richtig, weil die Monatsraten nachschüssig sind.', f'Falsch: $ {n} \\cdot {mo(r)} < {mo(L)}$, daher ist die Finanzierung günstiger als null Prozent.']))
    q = 1 + i / 100
    R_ = L / (1 + q ** -2 + q ** -3)
    eqs = lambda e, v: f'${mo(L)} = {e}$; $R \\approx {mo(v)}$'
    o.update(four('b', eqs(f'R + \\frac{{R}}{{{dm(q)}^2}} + \\frac{{R}}{{{dm(q)}^3}}', R_),
                  [eqs(f'R + \\frac{{R}}{{{dm(q)}}} + \\frac{{R}}{{{dm(q)}^2}}', L / (1 + q ** -1 + q ** -2)), eqs(f'R + R \\cdot {dm(q)}^2 + R \\cdot {dm(q)}^3', L / (1 + q ** 2 + q ** 3)),
                   eqs('3 \\cdot R', L / 3), eqs(f'\\frac{{R}}{{{dm(q)}}} + \\frac{{R}}{{{dm(q)}^2}} + \\frac{{R}}{{{dm(q)}^3}}', L / (q ** -1 + q ** -2 + q ** -3))]))
    qj = 1 + j / 100
    s1 = L * qj - A
    s2 = s1 * qj - A
    rest = s2 * qj
    tx = lambda a, b: f'Restschuld € ${mo(a)}$; Restzahlung € ${mo(b)}$'
    o.update(four('c', tx(s2, rest), [tx(s2, s2), tx(L - 2 * A, (L - 2 * A) * qj), tx(s1, s1 * qj), tx(L * qj ** 2 - 2 * A, (L * qj ** 2 - 2 * A) * qj ** 2)]))
    bar = L * (1 - rab / 100)
    pv = lambda q12: anz + r * (1 - q12 ** -n) / (q12 - 1)
    if pv(1.0000001) <= bar:
        continue
    q12 = solve(lambda x: pv(x) - bar, 1.0000001, 1.05)
    ie = q12 ** 12 - 1
    pc = lambda x: f'rund {de(round(100 * x, 2))} % p. a.'
    o.update(four('d', pc(ie), [pc((q12 - 1) * 12), pc(q12 - 1), pc(rab / 100), pc(ie / 2)]))
    V.append(o)
T.write(V)
