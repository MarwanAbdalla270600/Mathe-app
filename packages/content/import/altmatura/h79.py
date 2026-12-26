"""Altmatura BHS – Teil B 2024-PT1, Teile ohne SRDP-Gegenstück: Bärenwald BAfEP (b), Nussbaum und Nüsse HTL (b),
Wohnungen BAfEP (b), Neuwagen HAK/HUM (a2, b1, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, gauss

seed(33479)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def quadreg(xs, ys):
    S = lambda k: sum(x ** k for x in xs)
    T = lambda k: sum(x ** k * y for x, y in zip(xs, ys))
    return gauss([[S(4), S(3), S(2)], [S(3), S(2), S(1)], [S(2), S(1), len(xs)]], [T(2), T(1), T(0)])


def sgn(v, d=3):
    return f'{"+" if v >= 0 else "-"} {dm(abs(round(v, d)))}'


# ---------------------------------------------------------------- Bärenwald (BAfEP)
T = Alt('bhs-2024-PT1-B-BAFEP-bärenwald arbesbach', 'streunerkatzen-folge-nicht-geometrisch-modell-abweichung', 'Streunerkatzen: keine geometrische Folge, geometrisches Modell aus zwei Gliedern und relative Abweichung',
        ['teil b', 'geometrische-folge', 'bildungsgesetz', 'relative-abweichung'], grade=11, diff=2, mins=10)
T.context = 'Auf einer Infotafel steht die Anzahl $a_n$ der Streunerkatzen im Jahr $n$: [[o.tab]].'
T.mc('b1', ['B-BAFEP 3.2'], 'Warum ist $(a_n)$ keine geometrische Folge?', 'Quotienten aufeinanderfolgender Glieder vergleichen', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 3.2'], 'Ein geometrisches Modell $(b_n)$ soll nur mit $b_1 = [[o.a1]]$ und $b_4 = [[o.a4]]$ erstellt werden. Wie lautet sein explizites Bildungsgesetz?', '$b_4 = b_1 \\cdot q^3$', '[[o.b2A]]')
T.mc('b3', ['B-BAFEP 3.2', 'A1 1.4'], 'Um wie viel Prozent (bezogen auf $a_6$) weicht $b_6$ von $a_6$ ab?', '$\\frac{|b_6 - a_6|}{a_6}$', '[[o.b3A]]')
V = []
for a1, ratios, dev in grid([2, 3, 4, 5], [(6, 5.5, 5.79), (5, 4.6, 4.9), (7, 6.2, 6.5), (4, 3.5, 3.8)], [0.004, -0.006, 0.012, -0.015, 0.02, 0.008]):
    a = [a1]
    for r in ratios:
        a.append(round(a[-1] * r))
    q = (a[3] / a[0]) ** (1 / 3)
    b6 = a1 * q ** 5
    a6 = round(b6 * (1 + dev))
    o = dict(tab='; '.join(f'$a_{n} = {v}$' for n, v in zip([1, 2, 3, 4, 6], a + [a6])), a1=a1, a4=a[3])
    o.update(four('b1', f'Die Quotienten aufeinanderfolgender Glieder sind nicht gleich (z. B. ${a[1]} : {a[0]} = {dm(round(a[1] / a[0], 3))}$, aber ${a[2]} : {a[1]} \\approx {dm(round(a[2] / a[1], 3))}$).',
                  [f'Die Differenzen aufeinanderfolgender Glieder sind nicht gleich (${a[1] - a[0]} \\neq {a[2] - a[1]}$).', 'Das Glied $a_5$ fehlt in der Tabelle.', 'Die Glieder wachsen zu schnell für eine geometrische Folge.', f'Der Quotient ${a[1]} : {a[0]}$ ist keine ganze Zahl.']))
    bq = lambda qq, e: f'$b_n = {a1} \\cdot {dm(round(qq, 3))}^{{{e}}}$'
    o.update(four('b2', bq(q, 'n - 1'), [bq(q, 'n'), bq((a[3] / a[0]) ** 0.25, 'n - 1'), bq(a[3] / a[0] / 3, 'n - 1'), bq(q * q, 'n - 1')]))
    rel = abs(b6 - a6) / a6
    pc = lambda v: f'um rund ${dm(round(v * 100, 2))}\\,\\%$'
    o.update(four('b3', pc(rel), [pc(abs(b6 - a6) / b6 * 1.5), pc(rel * 10), pc(abs(a1 * q ** 6 - a6) / a6), pc(rel / 10)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Nussbaum und Nüsse (HTL)
T = Alt('bhs-2024-PT1-B-HTL-nussbaum und nüsse', 'nuesse-packungsmasse-normalverteilung-symmetrie-stichprobenumfang', 'Nüsse: Symmetrie der Normalverteilung und Stichprobenumfang aus den Wendestellen',
        ['teil b', 'normalverteilung', 'symmetrie', 'stichprobenmittelwert', 'wendepunkt'], grade=13, diff=2, mins=8)
T.context = 'Die Masse einer Nusspackung (in g) ist normalverteilt mit Erwartungswert $\\mu$ und Standardabweichung $\\sigma$.'
T.mc('b1', ['B-HTL 5.1'], 'Welche Wahrscheinlichkeit ist gleich groß wie $[[o.P]]$?', 'Symmetrie der Glockenkurve um $\\mu$', '[[o.b1A]]')
T.mc('b2', ['B-HTL 5.2'], 'Es gilt $\\sigma = [[o.s]]$ g. Der Graph der Dichtefunktion der Stichprobenmittelwerte (Stichprobenumfang $n$) hat die Wendestellen bei $[[o.w1]]$ g und $[[o.w2]]$ g. Wie groß ist $n$?', 'Wendestellen bei $\\mu \\pm \\frac{\\sigma}{\\sqrt{n}}$', '[[o.b2A]]')
probs = {'P(X \\geq \\mu - \\sigma)': 'P(X \\leq \\mu + \\sigma)', 'P(\\mu - \\sigma \\leq X \\leq \\mu + \\sigma)': '1 - 2 \\cdot P(X \\geq \\mu + \\sigma)',
         'P(X \\leq \\mu - \\sigma)': '1 - P(X \\leq \\mu + \\sigma)', 'P(X \\leq \\mu - \\sigma) + P(X \\geq \\mu + \\sigma)': '2 \\cdot P(X \\geq \\mu + \\sigma)'}
V = []
for P, (s, n, mu) in grid(list(probs), [(5, 4, 250), (5, 25, 500), (6, 9, 200), (8, 16, 400), (4, 16, 150), (10, 25, 1000)]):
    h = s / math.sqrt(n)
    o = dict(P=P, s=s, w1=dm(round(mu - h, 2)), w2=dm(round(mu + h, 2)))
    o.update(four('b1', f'${probs[P]}$', [f'${v}$' for k, v in probs.items() if k != P] + ['$P(X \\geq \\mu + \\sigma)$']))
    nn = lambda v: f'$n = {v}$'
    o.update(four('b2', nn(n), [nn(round(math.sqrt(n))), nn(n * n), nn(n * 2), nn(n + 5)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wohnungen (BAfEP)
T = Alt('bhs-2024-PT1-B-BAFEP-wohnungen', 'wohnungswert-quadratische-regression-prognose', 'Wohnungswert: quadratische Regression und Prognose',
        ['teil b', 'regression', 'quadratische-funktion', 'prognose'], grade=11, diff=1, mins=6)
T.context = 'Wert einer Wohnung (Jahr | Wert in tausend Euro): [[o.tab]]. Die Entwicklung soll durch eine quadratische Funktion $W$ beschrieben werden ($t = 0$ für [[o.y0]]).'
T.mc('b1', ['B-BAFEP 5.1'], 'Welche Gleichung liefert die Regressionsrechnung, und welcher Wert ergibt sich damit für das Jahr [[o.yp]]?', 'Quadratische Regression mit Technologie; $t = [[o.tp]]$ einsetzen', '[[o.b1A]]')
base = [153, 155, 158, 163, 170, 171, 180]
V = []
for y0, dv, yp in grid([2014, 2015, 2013], [(0, 0, 0), (1, -1, 2), (-1, 2, 0), (2, 0, -2), (0, 3, 1), (1, 1, 3)], [2025, 2026]):
    ys = [v + (dv[i % 3]) for i, v in enumerate(base)]
    ts = list(range(7))
    a, b, c = quadreg(ts, ys)
    tp = yp - y0
    W = a * tp * tp + b * tp + c
    o = dict(tab='; '.join(f'$({y0 + t} \\mid {v})$' for t, v in zip(ts, ys)), y0=y0, yp=yp, tp=tp)
    f = lambda u, v, w, val: f'$W(t) \\approx {dm(round(u, 4))} t^2 {sgn(v)} t {sgn(w, 2)}$; rund € {et(round(val * 1000, -2), 0)}'
    o.update(four('b1', f(a, b, c, W), [f(a, b, c, a * (tp - 1) ** 2 + b * (tp - 1) + c), f(-a, b, c, -a * tp * tp + b * tp + c), f(a, b, c, W + 15), f(b, a, c, b * tp * tp + a * tp + c)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Neuwagen (HAK, HUM)
T = Alt('bhs-2024-PT1-B-HAK-neuwagen', 'neuwagen-zinssaetze-laufzeit-quartalsraten-hochzahlen-zahlungsplan-monatszins', 'Neuwagen: Laufzeit deuten, Hochzahlen einer Ansparformel, Zahlungsplan lesen und äquivalenter Monatszinssatz',
        ['teil b', 'zinseszins', 'rentenrechnung', 'aequivalenter-zinssatz', 'zahlungsplan'], grade=12, diff=2, mins=12, also=['bhs-2024-PT1-B-HUM-neuwagen'])
T.context = 'Mehrere Personen sparen für einen Neuwagen bzw. vergleichen Finanzierungsangebote.'
T.mc('a2', ['B-HAK 3.1', 'B-HUM 3.1'], 'Es gilt $[[o.K0]] \\cdot (1 + i)^n \\cdot (1 + j)^{m - n} = [[o.E]]$ mit $m \\geq n > 0$ ($i$, $j$ … Jahreszinssätze). Was bedeutet $m$?', 'Gesamte Laufzeit', '[[o.a2A]]')
T.mc('b1', ['B-HAK 3.3', 'B-HUM 3.2'], 'Mario zahlte [[o.y1]] Jahre lang nachschüssige Quartalsraten $R$ ein und danach [[o.y2]] Jahre nichts mehr ($q_4$ … vierteljährlicher Aufzinsungsfaktor). Welche Formel beschreibt den heutigen Kontostand $K$?', 'Endwert der Rente, danach aufzinsen', '[[o.b1A]]')
T.mc('c1', ['B-HAK 3.2', 'B-HUM 3.1'], 'Ein Angebot für einen Neuwagen wird durch $[[o.P]] \\cdot q_{12}^{[[o.n]]} = [[o.A0]] \\cdot q_{12}^{[[o.n]]} + [[o.r]] \\cdot \\frac{q_{12}^{[[o.n1]]} - 1}{q_{12} - 1} + [[o.L]]$ beschrieben. Welche Zahlungen erfolgen nach 1 Monat und nach [[o.n]] Monaten?', 'Nachschüssige Monatsraten ab Monat 1; die Rate im Monat [[o.n]] und die Schlusszahlung fallen zusammen', '[[o.c1A]]')
T.mc('c2', ['B-HAK 3.1', 'B-HUM 3.1'], 'Wie rechnet man einen Quartalszinssatz $i_4$ in den äquivalenten Monatszinssatz $i_{12}$ um?', 'Ein Quartal hat 3 Monate.', '[[o.c2A]]')
V = []
for (K0, E), (y1, y2), (P, A0, r, n, L) in grid([(18500, 20000), (15000, 17000), (22000, 25000)], [(4, 2), (3, 3), (5, 1), (2, 4)], [(20990, 5200, 220, 36, 9870), (25490, 6000, 250, 48, 8900), (18990, 4500, 199, 24, 10500)]):
    o = dict(K0=K0, E=E, y1=y1, y2=y2, P=P, A0=A0, r=r, n=n, n1=n, L=L)
    o.update(four('a2', '$m$ ist die gesamte Veranlagungsdauer in Jahren.', ['$m$ ist die Dauer in Jahren, in der der Zinssatz $j$ gilt.', '$m$ ist die Dauer in Monaten, in der der Zinssatz $i$ gilt.', '$m$ ist die Anzahl der Einzahlungen.', '$m$ ist die Dauer in Jahren, in der der Zinssatz $i$ gilt.']))
    e1, e2 = 4 * y1, 4 * y2
    k = lambda a, b: f'$K = R \\cdot \\frac{{q_4^{{{a}}} - 1}}{{q_4 - 1}} \\cdot q_4^{{{b}}}$'
    o.update(four('b1', k(e1, e2), [k(y1, y2), k(e2, e1), k(e1, e1 + e2), k(e1 + e2, e2)]))
    z = lambda a, b: f'nach 1 Monat € {et(a, 0)}, nach {n} Monaten € {et(b, 0)}'
    o.update(four('c1', z(r, r + L), [z(r, L), z(A0, r + L), z(r + A0, L), z(r, P - A0)]))
    o.update(four('c2', '$i_{12} = \\sqrt[3]{1 + i_4} - 1$', ['$i_{12} = \\frac{i_4}{3}$', '$i_{12} = \\sqrt[4]{1 + i_4} - 1$', '$i_{12} = (1 + i_4)^3 - 1$', '$i_{12} = (1 + i_4)^{\\frac{1}{12}} - 1$']))
    V.append(o)
T.write(V)
