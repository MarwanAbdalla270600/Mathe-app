"""Altmatura BHS – Teil B 2022-PT3, Teile ohne SRDP-Gegenstück: Piratenschiff BAfEP (a, b), Niedrigzinsphase HAK/HUM (a, b),
Biologieunterricht BAfEP (b), Werkzeugproduktion HAK/HUM (a4, b)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, zq, gauss

seed(33468)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def quadreg(xs, ys):
    S = lambda k: sum(x ** k for x in xs)
    T = lambda k: sum(x ** k * y for x, y in zip(xs, ys))
    return gauss([[S(4), S(3), S(2)], [S(3), S(2), S(1)], [S(2), S(1), len(xs)]], [T(2), T(1), T(0)])


# ---------------------------------------------------------------- Piratenschiff (BAfEP)
T = Alt('bhs-2022-PT3-B-BAFEP-piratenschiff', 'piratenschiff-matte-ln-parameter-langbaenke-reckstange-winkel', 'Piratenschiff: Matte als ln-Funktion und an der Reckstange eingehängte Langbänke',
        ['teil b', 'logarithmusfunktion', 'parameter-bestimmen', 'nullstelle', 'cosinussatz', 'trigonometrie'], grade=11, diff=2, mins=14)
T.context = 'Für ein Fangspiel im Turnunterricht wird ein Parcours mit Turngeräten aufgebaut.'
T.mc('a1', ['B-BAFEP 3.3'], 'Eine Matte liegt an einem Kasten. Ihr Verlauf wird durch $f(x) = a - [[o.c]] \\cdot \\ln(x + [[o.s]])$ beschrieben ($x$ … horizontale Entfernung von der Wand in m, $f(x)$ … Höhe in m). Die Matte beginnt im Punkt $A = ([[o.xA]] \\mid [[o.yA]])$ und endet am Boden im Punkt $B = (x_B \\mid 0)$. Wie groß sind $a$ und $x_B$?', '$f(x_A) = y_A$, dann $f(x_B) = 0$', '[[o.a1A]]')
T.mc('b1', ['B-BAFEP 2.2'], 'Auf einer Reckstange in der Höhe $r$ werden zwei Langbänke mit den Längen $b_1$ und $b_2$ eingehängt, die auf verschiedenen Seiten der Stange am Boden stehen. Welche Formel beschreibt den Winkel $\\alpha$ zwischen den beiden Langbänken?', 'Jede Bank bildet mit der Senkrechten ein rechtwinkeliges Dreieck mit Hypotenuse $b_k$.', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 2.2', 'A2 2.11'], 'Es gilt $b_1 = [[o.b1]]$ m, $b_2 = [[o.b2]]$ m und $\\alpha = [[o.al]]°$. Wie groß ist der Abstand $d$ der beiden Fußpunkte am Boden?', 'Cosinussatz', '[[o.b2A]]')
V = []
for (xA, yA, s), c, (b1, b2, al) in grid([(0.5, 1.2, 0.5), (0.4, 1.1, 0.6), (0.6, 1.25, 0.4), (0.5, 1.0, 0.5)], [1.209, 1.1, 1.35, 0.95], [(4.5, 3, 131), (4, 3.5, 125), (4.5, 2.5, 120), (3.5, 3, 118), (4, 2.8, 128)]):
    a = yA + c * math.log(xA + s)
    xB = math.exp(a / c) - s
    d = math.sqrt(b1 ** 2 + b2 ** 2 - 2 * b1 * b2 * math.cos(math.radians(al)))
    o = dict(c=dm(c), s=dm(s), xA=dm(xA), yA=dm(yA), b1=dm(b1), b2=dm(b2), al=al)
    r = lambda aa, xx: f'$a \\approx {dm(round(aa, 3))}$, $x_B \\approx {dm(round(xx, 3))}$ m'
    o.update(four('a1', r(a, xB), [r(yA - c * math.log(xA + s), math.exp((yA - c * math.log(xA + s)) / c) - s), r(a, math.exp(a / c)), r(a, math.exp(-a / c) + s * 3), r(a, 10 ** (a / c) - s)]))
    f = lambda x, y: f'$\\alpha = {x}\\left(\\frac{{{y}}}{{b_1}}\\right) + {x}\\left(\\frac{{{y.replace("b_1", "b_2")}}}{{b_2}}\\right)$'
    o.update(four('b1', f('\\arccos', 'r'), [f('\\arcsin', 'r'), f('\\arctan', 'r'), '$\\alpha = \\arccos\\left(\\frac{b_1}{r}\\right) + \\arccos\\left(\\frac{b_2}{r}\\right)$', '$\\alpha = 180° - \\arccos\\left(\\frac{r}{b_1}\\right) - \\arccos\\left(\\frac{r}{b_2}\\right)$']))
    m = lambda v: f'$d \\approx {dm(round(v, 2))}$ m'
    o.update(four('b2', m(d), [m(math.sqrt(b1 ** 2 + b2 ** 2 + 2 * b1 * b2 * math.cos(math.radians(al)))), m(math.sqrt(b1 ** 2 + b2 ** 2)), m(b1 + b2), m(b1 * math.sin(math.radians(al / 2)) + b2 * math.sin(math.radians(al / 2)) * 0.9)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Niedrigzinsphase (HAK, HUM)
T = Alt('bhs-2022-PT3-B-HAK-niedrigzinsphase', 'niedrigzinsphase-tilgungsplanzeile-zinssatz-kredithoehe-zinssenkung', 'Niedrigzinsphase: Zinssatz und Kredithöhe aus einer Tilgungsplanzeile, Zinssenkung und Sonderfälle',
        ['teil b', 'tilgungsplan', 'kredit', 'annuitaet', 'zinssatz'], grade=12, diff=2, mins=14, also=['bhs-2022-PT3-B-HUM-niedrigzinsphase'])
T.context = 'Für einen Kredit mit jährlich nachschüssigen Annuitäten von je € [[o.A]] wurde ein fixer Jahreszinssatz $i$ vereinbart. Die Zeile des Tilgungsplans für das Jahr [[o.n]]: Zinsanteil € [[o.Z]], Tilgungsanteil € [[o.Tt]], Annuität € [[o.A]], Restschuld € [[o.K]].'
T.mc('a1', ['B-HAK 3.4', 'B-HUM 3.3'], 'Wie hoch ist der Jahreszinssatz $i$?', 'Restschuld des Vorjahres = Restschuld + Tilgungsanteil; $i = \\frac{\\text{Zinsanteil}}{\\text{Restschuld des Vorjahres}}$', '[[o.a1A]]')
T.mc('a2', ['B-HAK 3.4', 'B-HUM 3.3'], 'Wie hoch war der Kredit?', 'Restschuld nach $[[o.m]]$ Jahren: $K_0 \\cdot q^{[[o.m]]} - A \\cdot \\frac{q^{[[o.m]]} - 1}{q - 1}$', '[[o.a2A]]')
T.mc('a3', ['B-HAK 3.4', 'B-HUM 3.3'], 'Nach dem Jahr [[o.n]] wird bei gleicher Annuität ein niedrigerer Zinssatz vereinbart. Wie verhalten sich Zinsanteil $Z_{\\text{neu}}$, Tilgungsanteil $T_{\\text{neu}}$ und Restschuld $K_{\\text{neu}}$ im Jahr [[o.n1]] im Vergleich zu $Z$, $T$, $K$ beim ursprünglichen Zinssatz?', 'Weniger Zinsen bedeutet mehr Tilgung.', '[[o.a3A]]')
T.mc('b1', ['B-HAK 3.4', 'B-HUM 3.3'], 'Welche Fortsetzung ist richtig? „Wenn der Tilgungsanteil in einem bestimmten Jahr [[o.case]], …“', 'Tilgungsanteil = Annuität − Zinsanteil', '[[o.b1A]]')
cases = {'gleich 0 ist': 'so werden in diesem Jahr nur die anfallenden Zinsen beglichen.',
         'negativ ist': 'so wird in diesem Jahr weniger als die anfallenden Zinsen zurückgezahlt.',
         'gleich der Restschuld des Vorjahres ist': 'so wird die Restschuld in diesem Jahr vollständig beglichen.'}
wrongs = list(cases.values()) + ['so ist die Restschuld in diesem Jahr höher als die Annuität.', 'so sinkt der Zinsanteil im Folgejahr.']
V = []
for K0, i, A, n, case in grid([150000, 120000, 180000, 100000], [4.2, 3.8, 4.5, 5], [12000, 14000, 10000], [7, 5, 6], list(cases)):
    q = 1 + i / 100
    K = K0
    for _ in range(n - 1):
        K = K * q - A
    Z = K * i / 100
    Tt = A - Z
    Kn = K - Tt
    if Tt <= 0 or Kn <= 0:
        continue
    o = dict(A=et(A, 0), n=n, n1=n + 1, m=n - 1, Z=et(round(Z, 2), 2), Tt=et(round(Tt, 2), 2), K=et(round(Kn, 2), 2), case=case)
    p = lambda v: f'$i \\approx {dm(round(v, 2))}\\,\\%$'
    o.update(four('a1', p(i), [p(Z / Kn * 100), p(Z / A * 100), p(Tt / K * 100), p(i + 0.5)]))
    e = lambda v: f'€ {et(round(v), 0)}'
    o.update(four('a2', e(K0), [e(K / q ** (n - 1)), e(K + (n - 1) * A), e(Kn + n * Tt), e(K0 * q)]))
    cmp = lambda a, b, c: f'$Z_{{\\text{{neu}}}} {a} Z$, $T_{{\\text{{neu}}}} {b} T$, $K_{{\\text{{neu}}}} {c} K$'
    o.update(four('a3', cmp('<', '>', '<'), [cmp('<', '<', '<'), cmp('<', '>', '>'), cmp('>', '<', '>'), cmp('<', '<', '>')]))
    o.update(four('b1', cases[case], wrongs))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Biologieunterricht (BAfEP)
T = Alt('bhs-2022-PT3-B-BAFEP-biologieunterricht', 'biologie-sprungweite-koerperlaenge-funktion-quadratische-regression', 'Biologieunterricht: Sprungweite in Abhängigkeit von der Körperlänge – Funktion und quadratische Regression',
        ['teil b', 'funktionsbegriff', 'regression', 'quadratische-funktion'], grade=11, diff=1, mins=8)
T.context = 'Körperlängen und Sprungweiten verschiedener Säugetiere (Körperlänge in m | Sprungweite in m): [[o.tab]].'
T.mc('b1', ['B-BAFEP 3.1'], 'Jemand behauptet, die Tabelle sei die Wertetabelle einer Funktion „Sprungweite in Abhängigkeit von der Körperlänge“. Warum ist das falsch?', 'Eindeutigkeit der Zuordnung', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 5.1'], 'Die Sprungweite soll näherungsweise durch eine quadratische Funktion $f$ der Körperlänge $x$ beschrieben werden. Welche Gleichung liefert die Regressionsrechnung?', 'Quadratische Regression mit Technologie', '[[o.b2A]]')
base = [('Fuchs', 0.7, 2.8), ('Känguru', 1.4, 10), ('Löwe', 1.8, 4.5), ('Mauswiesel', 0.2, 1.2), ('Mensch', 1.8, 8.9), ('Tiger', 2, 5), ('Hase', 0.5, 3), ('Leopard', 1.5, 6), ('Hirsch', 2.1, 9)]
V = []
for drop, dx, dy in grid([None, 'Fuchs', 'Tiger', 'Hase', 'Leopard', 'Hirsch'], [0, 0.1], [0, 0.4, -0.3]):
    rows = [(nm, round(x + (dx if nm not in ('Löwe', 'Mensch') else 0), 2), round(y + (dy if nm in ('Känguru', 'Mensch', 'Tiger') else 0), 1)) for nm, x, y in base if nm != drop]
    xs, ys = [r[1] for r in rows], [r[2] for r in rows]
    a, b, c = quadreg(xs, ys)
    o = dict(tab='; '.join(f'{nm} $({dm(x)} \\mid {dm(y)})$' for nm, x, y in rows))
    o.update(four('b1', 'Der Körperlänge $1{,}8$ m sind zwei verschiedene Sprungweiten zugeordnet; die Zuordnung ist nicht eindeutig.',
                  ['Die Sprungweiten nehmen nicht mit der Körperlänge zu.', 'Eine Funktion braucht äquidistante Argumente.', 'Verschiedenen Körperlängen ist teilweise dieselbe Sprungweite zugeordnet.', 'Die Werte liegen nicht auf einer Geraden.']))
    fq = lambda u, v, w: f'$f(x) \\approx {dm(round(u, 3))} x^2 {"+" if v >= 0 else "-"} {dm(abs(round(v, 3)))} x {"+" if w >= 0 else "-"} {dm(abs(round(w, 3)))}$'
    o.update(four('b2', fq(a, b, c), [fq(c, b, a), fq(-a, b, c), fq(a, -b, c), fq(a / 2, b * 1.5, c)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Werkzeugproduktion (HAK, HUM)
T = Alt('bhs-2022-PT3-B-HAK-werkzeugproduktion', 'werkzeug-grenzerloes-grenzkosten-packungsmasse-sigma', 'Werkzeugproduktion: Bedingungen an Erlös und Kosten, Standardabweichung der Packungsmasse',
        ['teil b', 'gewinnmaximum', 'grenzkosten', 'normalverteilung', 'standardabweichung'], grade=12, diff=2, mins=8, also=['bhs-2022-PT3-B-HUM-werkzeugproduktion'])
T.context = 'In einer Fabrik werden Werkzeuge hergestellt. $E$ ist die Erlösfunktion, $K$ die Kostenfunktion (ertragsgesetzlicher Verlauf, Gewinnbereich vorhanden).'
T.mc('a4', ['B-HAK 4.4', 'B-HUM 4.4'], 'Für eine Menge $x_0$ im Gewinnbereich gilt $[[o.cond]]$. Was folgt daraus?', 'Gewinn $G = E - K$', '[[o.a4A]]')
T.mc('b2', ['B-HAK 5.3', 'B-HUM 5.3', 'A5 5.5'], 'Die Masse der Rohstoffpackungen ist normalverteilt mit $\\mu = [[o.mu]]$ kg. Mit [[o.p]] % Wahrscheinlichkeit weicht die Masse um höchstens [[o.d]] kg vom Erwartungswert ab. Wie groß ist die Standardabweichung?', '$P(\\mu - \\delta \\leq X \\leq \\mu + \\delta) = 2\\Phi(z) - 1$', '[[o.b2A]]')
conds = {"E'(x_0) = K'(x_0)": '$x_0$ ist diejenige Menge, bei der der Gewinn maximal ist.',
         "E'(x_0) > K'(x_0)": 'Der Gewinn steigt an der Stelle $x_0$ (Erhöhung der Menge erhöht den Gewinn).',
         "E'(x_0) < K'(x_0)": 'Der Gewinn fällt an der Stelle $x_0$ (Erhöhung der Menge verringert den Gewinn).'}
cw = list(conds.values()) + ['$x_0$ ist der Break-even-Point.', '$x_0 = 0$']
V = []
for cond, (mu, dd), p in grid(list(conds), [(5, 0.1), (2, 0.05), (10, 0.2), (25, 0.5), (4, 0.08)], [90, 95, 80, 85]):
    z = zq((1 + p / 100) / 2)
    s = dd / z
    o = dict(cond=cond, mu=mu, d=de(dd), p=p)
    o.update(four('a4', conds[cond], cw))
    sg = lambda v: f'$\\sigma \\approx {dm(round(v, 4))}$ kg'
    o.update(four('b2', sg(s), [sg(dd / zq(p / 100)), sg(2 * dd / z), sg(dd * z), sg(dd / 1.96 if p != 95 else dd / 1.645)]))
    V.append(o)
T.write(V)
