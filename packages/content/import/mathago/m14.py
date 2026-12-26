"""Mathago BHS Teil A – Änderungsmaße, Differentialrechnung, Umkehraufgaben:
A_129, A_184, A_223, A_026, A_218, A_013, A_214, A_207, A_180, A_213, A_093."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

EXP = math.exp

# ================================================================ Änderungsmaße
G = Gen('Aenderungsmasse', fmt='BHS_TEIL_A', grade=11, seed=11401)
R = G.R

# ---------------------------------------------------------------- Wasserquelle b)
V = []
for g0, k, T in G.grid([17000, 15000, 12000, 20000, 18000], [0.01, 0.02, 0.015, 0.025], [12, 10, 24, 8], n=80):
    g = lambda t: g0 * EXP(-k * t)
    q = lambda v: f'$\\approx {r(v, 1)}$ L/h pro Stunde'
    addmc(V, [q((g(T) - g(0)) / T), q(g(T) - g(0)), q(-k * g0), q((g(T) - g(0)) / T * -1)], g0=num(g0), k=dm(k), T=T)
G.mc('wasserquelle-mittlere-aenderungsrate', 'A_129', 'Wasserquelle', 2, 3, ['mittlere-aenderungsrate', 'exponentialfunktion'], V, 19, 'Wasserquelle', ['A4 4.2'],
     '''Der Volumenstrom einer Quelle kann während einer Messung mit der Funktion $g$ beschrieben werden:
$$g(t) = [[o.g0]] \\cdot e^{-[[o.k]] \\cdot t}$$
$t$ … Zeit in h, $g(t)$ … Volumenstrom in L/h zur Zeit $t$

Kreuzen Sie die mittlere Änderungsrate des Volumenstroms in den ersten $[[o.T]]$ Stunden dieser Messung an.''',
     'Mittlere Änderungsrate: $\\frac{g([[o.T]]) - g(0)}{[[o.T]] - 0}$.',
     '$\\frac{g([[o.T]]) - g(0)}{[[o.T]]}$ [[o.A]]')

V = []
for g0, k, t0 in G.grid([17000, 15000, 12000, 20000, 18000], [0.01, 0.02, 0.015, 0.025], [5, 3, 8, 10], n=60):
    addmc(V, [f'um wie viel L/h pro Stunde sich der Volumenstrom zum Zeitpunkt $t = {t0}$ h momentan ändert',
              f'wie viele Liter Wasser in den ersten ${t0}$ Stunden insgesamt geflossen sind',
              f'wie groß der Volumenstrom zum Zeitpunkt $t = {t0}$ h ist',
              f'um wie viel L/h sich der Volumenstrom in den ersten ${t0}$ Stunden durchschnittlich pro Stunde ändert'],
          g0=num(g0), k=dm(k), t0=t0)
G.mc('wasserquelle-ableitung-deuten', 'A_129', 'Wasserquelle', 1, 2, ['ableitung', 'momentane-aenderungsrate'], V, 19, 'Wasserquelle', ['A4 4.2'],
     '''Bei einer anderen Messung wird der Volumenstrom durch $g(t) = [[o.g0]] \\cdot e^{-[[o.k]] \\cdot t}$ beschrieben ($t$ in h, $g(t)$ in L/h).

Die 1. Ableitung $g\'([[o.t0]])$ gibt in diesem Sachzusammenhang an, …''',
     'Die Ableitung ist die momentane Änderungsrate.',
     '$g\'([[o.t0]])$ gibt an, [[o.A]].', calc=False)
merge('BHS_TEIL_A', ['wasserquelle-mittlere-aenderungsrate', 'wasserquelle-ableitung-deuten'])

# ---------------------------------------------------------------- Abfallwirtschaft b)
V = []
for a, b, c, (t1, t2) in G.grid([120, 90, 150, 80], [80, 60, 100, 40], [41072, 38500, 45210], [(5, 9), (2, 6), (3, 8), (4, 10), (1, 5)], n=120):
    R_ = lambda t: a * t * t + b * t + c
    q = lambda v: f'${num(round(v))}$ t pro Jahr' if float(v).is_integer() else f'$\\approx {r(v, 1)}$ t pro Jahr'
    addmc(V, [q((R_(t2) - R_(t1)) / (t2 - t1)), q(R_(t2) - R_(t1)), q(2 * a * t2 + b), q(R_(t2) / t2)], a=a, b=b, c=num(c), t1=t1, t2=t2)
G.mc('abfallwirtschaft-restmuell-aenderungsrate', 'A_184', 'Abfallwirtschaft', 1, 2, ['mittlere-aenderungsrate', 'quadratische-funktion'], V, 24, 'Abfallwirtschaft', ['A4 4.2'],
     '''Die Entwicklung der Restmüllmenge einer Stadt kann mithilfe der Funktion $R$ näherungsweise beschrieben werden:
$$R(t) = [[o.a]] \\cdot t^2 + [[o.b]] \\cdot t + [[o.c]]$$
$t$ … Zeit in Jahren ab Beobachtungsbeginn, $R(t)$ … Restmüllmenge zur Zeit $t$ in Tonnen (t)

Kreuzen Sie die mittlere Änderungsrate für $t = [[o.t1]]$ bis $t = [[o.t2]]$ an.''',
     'Differenzenquotient $\\frac{R([[o.t2]]) - R([[o.t1]])}{[[o.t2]] - [[o.t1]]}$.',
     '$\\frac{R([[o.t2]]) - R([[o.t1]])}{[[o.t2]] - [[o.t1]]}$ $=$ [[o.A]]')

# ---------------------------------------------------------------- Blut und Blutdruck c)
V = []
for c0, k, (t1, t2) in G.grid([8, 6, 10, 12], [0.75, 0.5, 0.6, 0.8, 0.9], [(2, 4), (1, 3), (3, 6), (2, 5), (4, 8)], n=100):
    f = lambda t: c0 * t * EXP(-k * t)
    q = lambda v: f'$\\approx {r(v, 3)}$ mg/L pro Stunde'
    addmc(V, [q((f(t2) - f(t1)) / (t2 - t1)), q(f(t2) - f(t1)), q((f(t2) + f(t1)) / 2), q((f(t2) - f(t1)) / t2)], c0=c0, k=dm(k), t1=t1, t2=t2)
G.mc('blutdruck-wirkstoff-mittlere-aenderungsrate', 'A_223', 'Blut und Blutdruck', 2, 3, ['mittlere-aenderungsrate', 'exponentialfunktion'], V, 26, 'Blut und Blutdruck', ['A4 4.2'],
     '''Die Konzentration eines blutdrucksenkenden Wirkstoffs im Blut kann für die ersten $10$ Stunden nach Einnahme näherungsweise durch die Funktion $f$ beschrieben werden:
$$f(t) = [[o.c0]] \\cdot t \\cdot e^{-[[o.k]] \\cdot t}$$
$t$ … Zeit in Stunden nach der Einnahme, $f(t)$ … Konzentration zur Zeit $t$ in mg/L

Kreuzen Sie die mittlere Änderungsrate der Konzentration im Zeitintervall $\\lbrack [[o.t1]]; [[o.t2]] \\rbrack$ an.''',
     '$\\frac{f([[o.t2]]) - f([[o.t1]])}{[[o.t2]] - [[o.t1]]}$',
     '$\\frac{f([[o.t2]]) - f([[o.t1]])}{[[o.t2]] - [[o.t1]]}$ [[o.A]]')

# ================================================================ Differentialrechnung
G = Gen('Differentialrechnung', fmt='BHS_TEIL_A', grade=11, seed=11402)
R = G.R

# ---------------------------------------------------------------- Simulation eines Golfballflugs c)
V = []
for x0, (s, st) in G.grid([90, 100, 110, 120, 130, 150, 80, 140], [(0.2, '\\frac{x}{5}'), (0.25, '\\frac{x}{4}'), (1 / 6, '\\frac{x}{6}')], n=24):
    k = round(3 * x0 * x0 / s)
    h0 = 2 * s * x0 / 3
    P = lambda x, y: f'$H = ({r(x, 1)} \\mid {r(y, 1)})$'
    addmc(V, [P(x0, h0), P(x0, s * x0), P(x0 * math.sqrt(3), 0), P(x0 / 2, -(x0 / 2) ** 3 / k + s * x0 / 2)], k=num(k), st=st)
G.mc('golfball-hoechster-punkt', 'A_026', 'Simulation eines Golfballflugs', 2, 3, ['extremwert', 'polynomfunktion'], V, 25, 'Simulation eines Golfballflugs', ['A4 4.4'],
     '''In einem Simulationsprogramm soll die Flugbahn eines Golfballs dargestellt werden. Sie kann näherungsweise durch folgende Funktion beschrieben werden:
$$h(x) = -\\frac{1}{[[o.k]]} \\cdot x^3 + [[o.st]], \\quad x \\ge 0$$
$x$ … waagrechte Entfernung vom Abschlag in m, $h(x)$ … Höhe des Balls in m

Kreuzen Sie die Koordinaten des höchsten Punkts $H$ der Flugbahn an.''',
     'Lösen Sie $h\'(x) = 0$ und setzen Sie die Lösung in $h$ ein.',
     '$h\'(x) = -\\frac{3}{[[o.k]]} x^2 + \\ldots = 0$ liefert die $x$-Koordinate; [[o.A]]')

# ---------------------------------------------------------------- Bevölkerungsentwicklung b) (Krümmung und Monotonie zuordnen)
V = []
SIGN = {(1, 1): '$N\'(t) > 0$ und $N\'\'(t) > 0$', (-1, 1): '$N\'(t) < 0$ und $N\'\'(t) > 0$', (-1, -1): '$N\'(t) < 0$ und $N\'\'(t) < 0$', (1, -1): '$N\'(t) > 0$ und $N\'\'(t) < 0$'}
for sg, T, tp, tq, N0 in G.grid([-1, 1], [70, 80, 90], [5, 8, 10, 12, 15, 18, 20, 25], [48, 50, 52, 55, 58], [13000, 6000, 9000], n=400):
    if not tp < T / 2 < tq:
        continue
    if sg < 0 and N0 < 9000 or sg > 0 and N0 > 9000:
        continue
    D = 7000 if sg < 0 else 6000
    c = D / (T * 3600 / 2 - 216000 / 3)
    f = lambda t: N0 + sg * c * (T * t * t / 2 - t ** 3 / 3)
    expr = f'{N0}{"+" if sg > 0 else "-"}{e(c * T / 2, 8)}x^2{"-" if sg > 0 else "+"}{e(c / 3, 9)}x^3'
    cp, cq = (sg, sg), (sg, -sg)
    rest = [k for k in SIGN if k not in (cp, cq)]
    V.append({'l1': 'Punkt $P$', 'l2': 'Punkt $Q$', 'r1': SIGN[cp], 'r2': SIGN[cq], 'r3': SIGN[rest[0]], 'r4': SIGN[rest[1]],
              'fx': expr, 'tp': tp, 'yp': round(f(tp), 1), 'tq': tq, 'yq': round(f(tq), 1)})
FIG = funcfig('Graph der Bevölkerungszahl über 60 Jahre mit Wendepunkt; markiert sind die Punkte P und Q.', [('fx', 'N')], ('0', '60'), ('0', '16000'),
              points=[('o.tp', 'o.yp', 'P'), ('o.tq', 'o.yq', 'Q')])
G.match('bevoelkerung-monotonie-kruemmung-zuordnen', 'A_218', 'Bevölkerungsentwicklung', 2, 3, ['monotonie', 'kruemmung', 'graph'], V, 26, 'Bevölkerungsentwicklung', ['A4 4.4'],
        '''Im nachstehenden Diagramm wird die Entwicklung der Bevölkerungszahl einer Gemeinde über einen Zeitraum von $60$ Jahren näherungsweise durch den Graphen der Polynomfunktion $N$ dargestellt ($t$ … Zeit in Jahren, $N(t)$ … Bevölkerungszahl).

Markiert sind die Punkte $P$ (bei $t = [[o.tp]]$) und $Q$ (bei $t = [[o.tq]]$). Ordnen Sie den Punkten $P$ und $Q$ jeweils die an der entsprechenden Stelle zutreffende Aussage aus A bis D zu.''',
        'Fallender Graph: $N\' < 0$. Linkskrümmung (Graph wird flacher beim Fallen bzw. steiler beim Steigen): $N\'\' > 0$.',
        '[[o.l1]]: [[o.r1]]; [[o.l2]]: [[o.r2]]', nl=2, nr=4, figs=FIG, calc=False)

# ---------------------------------------------------------------- Ortsumfahrung a) (Tangenten in W und S)
V = []
for c, k in G.grid([4, 5, 6, 3, 8], [0.0625, 0.05, 0.04, 0.1, 0.08, 0.02], n=30):
    if k * (c / 2) ** 4 >= c / 2:
        continue
    f = lambda x: -x + c - k * x * x * (x - c) ** 2
    expr = f'f(x) = -{e(k)} x^4 + {e(2 * k * c)} x^3 - {e(k * c * c)} x^2 - x + {c}'.replace('.', '{,}')
    true = [f'$f(0) = {c}$ und $f({c}) = 0$, also liegen $W$ und $S$ auf dem Graphen von $f$.',
            f'$f\'(0) = -1$, das ist die Steigung der Geraden durch $S$ und $W$.',
            f'$f\'({c}) = -1$, das ist die Steigung der Geraden durch $S$ und $W$.',
            f'Die Gerade durch $S$ und $W$ hat die Gleichung $y = -x + {c}$.']
    false = [f'$f\'(0) = 0$, daher ist die Gerade in $W$ eine Tangente.', f'$f\'({c}) = 1$, das ist die Steigung der Geraden durch $S$ und $W$.',
             f'Die Gerade durch $S$ und $W$ hat die Gleichung $y = x + {c}$.', f'$f({dm(c / 2)}) = {dm(c / 2)}$, daher liegt $P$ auf dem Graphen von $f$.',
             f'$f\'\'(0) = -1$, daher ist die Gerade in $W$ eine Tangente.']
    for _ in range(3):
        add2(V, R, true, false, c=c, fx=expr, h=dm(c / 2))
G.mc2('ortsumfahrung-tangenten-nachweis', 'A_013', 'Ortsumfahrung', 2, 4, ['tangente', 'ableitung', 'polynomfunktion'], V, 43, 'Ortsumfahrung', ['A4 4.4'],
      '''Eine Ortschaft $P = ([[o.h]] \\mid [[o.h]])$ liegt an einer geraden Straße zwischen den Dörfern $W = (0 \\mid [[o.c]])$ und $S = ([[o.c]] \\mid 0)$ (Koordinaten in km). Eine Umfahrungsstraße wird durch die Funktion
$$[[o.fx]]$$
beschrieben. Sie soll in $S$ und $W$ tangential in die ursprüngliche Straße einmünden.

Kreuzen Sie die beiden Aussagen an, die für den Nachweis, dass die Gerade durch $S$ und $W$ in diesen Punkten eine Tangente an $f$ ist, zutreffend sind.''',
      'Tangente in einem Punkt: gleicher Funktionswert und gleiche Steigung wie die Gerade.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, calc=True)

# ---------------------------------------------------------------- Durchhängende Kette b) (Winkel der Stangen)
V = []
ex = lambda b: f'e^{{{dm(b)}x}} + e^{{-{dm(b)}x}}' if b != 1 else 'e^{x} + e^{-x}'
for a, b, d in G.grid([1, 0.5, 2, 1.5, 0.8], [1, 0.5, 0.8, 1.2], [1, 1.5, 2], n=60):
    m = a * b * (EXP(b * d) - EXP(-b * d))
    if not 0.5 < m < 6:
        continue
    al = 90 - math.degrees(math.atan(m))
    w = lambda x: f'$\\alpha \\approx {r(x, 1)}^\\circ$'
    addmc(V, [w(al), w(90 - al), w(90 - math.degrees(math.atan(m / 2))), w(90 - math.degrees(math.atan(a * (EXP(b * d) + EXP(-b * d)) / d)))],
          fx=(f'{dm(a)} \\cdot \\left({ex(b)}\\right)' if a != 1 else ex(b)), d=dm(d), d2=dm(2 * d))
G.mc('kette-stangen-winkel', 'A_214', 'Durchhängende Kette', 3, 4, ['ableitung', 'steigungswinkel', 'exponentialfunktion'], V, 44, 'Durchhängende Kette', ['A4 4.2', 'A2 2.12'],
     '''Eine durchhängende Kette zwischen $2$ Masten gleicher Höhe, die $[[o.d2]]$ m voneinander entfernt sind, kann mit der Funktion
$$f(x) = [[o.fx]]$$
beschrieben werden ($|x|$ … Abstand von der vertikalen Achse in m, $f(x)$ … Höhe in m). Die Kette soll an den Punkten $A$ und $B$ ($x = \\pm[[o.d]]$) an $2$ Stangen befestigt werden, die an diesen Punkten die gleichen Steigungswinkel wie die Kette haben.

Kreuzen Sie den Winkel $\\alpha$ an, den die Stangen mit der Senkrechten einschließen.''',
     'Steigung in $B$: $f\'([[o.d]])$. Der Steigungswinkel wird zur Waagrechten gemessen; $\\alpha$ ist sein Ergänzungswinkel auf $90^\\circ$.',
     '$\\arctan(f\'([[o.d]]))$ ist der Winkel zur Waagrechten; $\\alpha = 90^\\circ - \\arctan(f\'([[o.d]]))$, also [[o.A]].')

# ================================================================ Umkehraufgaben
G = Gen('Differentialrechnung_Umkehraufgaben', fmt='BHS_TEIL_A', grade=11, seed=11403)
R = G.R

# ---------------------------------------------------------------- Strahlenbelastung a) (Gleichungen aus Messwerten)
V = []
for h, y0, y1, y2 in G.grid([12, 6, 8, 10], ['0{,}0092', '0{,}012', '0{,}0085'], [350, 280, 410, 320], [1050, 980, 1200, 870], n=60):
    true = [f'$c = {y0}$', f'${h * h} \\cdot a + {h} \\cdot b + c = {y1}$', f'${4 * h * h} \\cdot a + {2 * h} \\cdot b + c = {y2}$']
    false = [f'${h} \\cdot a + {h} \\cdot b + c = {y1}$', f'${4 * h * h} \\cdot a + {2 * h} \\cdot b = {y2}$', f'${2 * h * h} \\cdot a + {2 * h} \\cdot b + c = {y2}$',
             f'$a + b + c = {y0}$', f'${h * h} \\cdot a + {h} \\cdot b + c = {y2}$']
    for _ in range(2):
        add2(V, R, true, false, h=h, h2=2 * h, y0=y0, y1=y1, y2=y2)
G.mc2('strahlenbelastung-gleichungssystem', 'A_207', 'Strahlenbelastung', 2, 3, ['gleichungssystem', 'quadratische-funktion', 'modellieren'], V, 5, 'Strahlenbelastung', ['A2 2.8'],
      '''An einem bestimmten Tag wurden folgende Messwerte der Dosisleistung (in mSv/h) aufgezeichnet: um $0$ Uhr $[[o.y0]]$, um $[[o.h]]$ Uhr $[[o.y1]]$ und um $[[o.h2]]$ Uhr $[[o.y2]]$. Der zeitliche Verlauf wird durch $f(t) = a \\cdot t^2 + b \\cdot t + c$ beschrieben ($t$ … Uhrzeit in h).

Kreuzen Sie die beiden Gleichungen an, die zum Gleichungssystem für die Koeffizienten $a$, $b$ und $c$ gehören.''',
      'Jeder Messwert liefert eine Gleichung $f(t) = $ Messwert.',
      'Richtig sind: [[o.R1]] [[o.R2]] (Das vollständige System besteht aus $f(0)$, $f([[o.h]])$ und $f([[o.h2]])$.)', nR=2, nF=3)

# ---------------------------------------------------------------- Feinstaubemissionen a) (linearer Teil, Gleichungssystem)
V = []
for E0, tA, EA, tS, ES in G.grid([6000, 5000, 4000], [6, 4, 5], [8000, 7000, 7500], [12, 10, 14], [9000, 8500, 9500], n=120):
    if EA <= E0 or ES <= EA or tS <= tA:
        continue
    k = (EA - E0) / tA
    g1 = [f'${num(E0)} + {r(k, 2)} \\cdot t$', f'${num(E0)} + {r((ES - E0) / tS, 2)} \\cdot t$', f'${r(k, 2)} + {num(E0)} \\cdot t$']
    sys_ = lambda a, b, c: f'$\\begin{{cases}} {a} \\\\ {b} \\\\ {c} \\end{{cases}}$'
    I = f'a \\cdot {tA * tA} + b \\cdot {tA} + c = {num(EA)}'
    II = f'a \\cdot {tS * tS} + b \\cdot {tS} + c = {num(ES)}'
    g2 = [sys_(I, II, f'2a \\cdot {tS} + b = 0'), sys_(I, II, f'2a \\cdot {tA} + b = 0'), sys_(I, II, f'a \\cdot {tS * tS} + b \\cdot {tS} = 0')]
    addgap(V, g1, g2, E0=num(E0), tA=tA, EA=num(EA), tS=tS, ES=num(ES))
G.gap('feinstaub-stueckweise-funktion', 'A_180', 'Feinstaubemissionen', 2, 4, ['gleichungssystem', 'quadratische-funktion', 'lineare-funktion', 'scheitelpunkt'], V, 7, 'Feinstaubemissionen', ['A2 2.8', 'A3 3.2'],
      f'''Die Feinstaubemissionen des Straßenverkehrs lassen sich durch eine Funktion $E$ modellieren ($t$ … Zeit in Jahren, $E(t)$ … Emission in Tonnen pro Jahr). $E$ verläuft in den ersten $[[o.tA]]$ Jahren linear von $E(0) = [[o.E0]]$ bis zum Punkt $A = ([[o.tA]] \\mid [[o.EA]])$ und ab dort quadratisch mit $E(t) = a \\cdot t^2 + b \\cdot t + c$. Der Scheitelpunkt der Parabel ist $S = ([[o.tS]] \\mid [[o.ES]])$.

{GAPTXT}

Für $0 \\le t < [[o.tA]]$ gilt $E(t) =$ **(1)**; die Koeffizienten $a$, $b$, $c$ erhält man aus **(2)**.''',
      'Lineare Funktion durch $(0 \\mid [[o.E0]])$ und $A$. Für die Parabel: $A$ und $S$ liegen auf dem Graphen, im Scheitelpunkt ist die Steigung $0$.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Weitsprung (2) a)
V = []
for h0, al, w, h1 in G.grid([1.2, 1.1, 1, 1.3], [23, 20, 25, 18, 22], [6.5, 7, 6, 7.5, 5.5], [0.3, 0.4, 0.5], n=80):
    sys_ = lambda a, b, c: f'$\\begin{{cases}} {a} \\\\ {b} \\\\ {c} \\end{{cases}}$'
    I, III = f'c = {dm(h0)}', f'a \\cdot {dm(round(w * w, 2))} + b \\cdot {dm(w)} + c = {dm(h1)}'
    addmc(V, [sys_(I, f'b = \\tan({al}^\\circ)', III), sys_(I, f'b = {al}', III), sys_(I, f'2a + b = \\tan({al}^\\circ)', III),
              sys_(I, f'b = \\tan({al}^\\circ)', f'a \\cdot {dm(round(w * w, 2))} + b \\cdot {dm(w)} + c = 0')],
          h0=dm(h0), al=al, w=dm(w), h1=dm(h1), hc=int(round(h1 * 100)))
G.mc('weitsprung-gleichungssystem-parabel', 'A_213', 'Weitsprung (2)', 2, 3, ['gleichungssystem', 'quadratische-funktion', 'steigungswinkel'], V, 8, 'Weitsprung (2)', ['A2 2.8', 'A4 4.2'],
     '''Der Körperschwerpunkt eines Weitspringers befindet sich beim Absprung in einer Höhe von $[[o.h0]]$ m. Der Absprungwinkel beträgt $[[o.al]]^\\circ$. Die Sprungweite beträgt $[[o.w]]$ m; an der Stelle der Landung befindet sich der Körperschwerpunkt $[[o.hc]]$ cm über dem Boden. Die Flugbahn wird durch $f(x) = a \\cdot x^2 + b \\cdot x + c$ beschrieben ($x$ … horizontale Entfernung von der Absprungstelle in m, $f(x)$ … Höhe in m).

Kreuzen Sie das Gleichungssystem zur Berechnung der Koeffizienten $a$, $b$ und $c$ an.''',
     '$f(0)$ ist die Absprunghöhe, $f\'(0) = \\tan(\\alpha)$ die Steigung beim Absprung, $f([[o.w]])$ die Höhe bei der Landung.',
     '[[o.A]]', calc=False)

# ---------------------------------------------------------------- Alkoholspiegel b) (knickfreier Übergang)
V = []
for y0, t0, y1 in G.grid([0.7, 0.6, 0.8, 0.9, 1, 1.1], [4, 5, 6], [0.1, 0.2], n=36):
    k = (y1 - y0) / t0
    if abs(round(k, 3) - k) > 1e-9:
        continue
    g1 = [f'${dm(y1)}$', f'${dm(y0)}$', f'${dm(round(k, 3))}$']
    g2 = ['$-\\lambda \\cdot c$', '$c$', '$\\lambda$']
    addgap(V, g1, g2, y0=dm(y0), t0=t0, y1=dm(y1), k=dm(round(k, 3)))
G.gap('alkoholspiegel-knickfrei-gleichungssystem', 'A_093', 'Alkoholspiegel', 2, 3, ['gleichungssystem', 'exponentialfunktion', 'knickfrei'], V, 18, 'Alkoholspiegel', ['A4 4.2', 'A2 2.8'],
      f'''Der Abbau von Alkohol im Körper verläuft zunächst linear (Funktion $f$, vom Startwert $[[o.y0]]$ ‰ bis $[[o.y1]]$ ‰ zum Zeitpunkt $t = [[o.t0]]$ h) und danach exponentiell (Funktion $g$ mit $g(t) = c \\cdot e^{{-\\lambda \\cdot t}}$). Die beiden Funktionsgraphen schließen „knickfrei“ aneinander an, das heißt, sie haben an der Stelle $t = [[o.t0]]$ denselben Funktionswert und dieselbe Steigung. Die Parameter $c$ und $\\lambda$ können mithilfe des folgenden Gleichungssystems berechnet werden:

I: $c \\cdot e^{{-\\lambda \\cdot [[o.t0]]}} = \\square_1$, II: $\\square_2 \\cdot e^{{-\\lambda \\cdot [[o.t0]]}} = [[o.k]]$

{GAPTXT}

Im Kästchen $\\square_1$ steht **(1)**, im Kästchen $\\square_2$ steht **(2)**.''',
      'Gleicher Funktionswert: $g([[o.t0]]) = f([[o.t0]])$. Gleiche Steigung: $g\'([[o.t0]])$ ist die Steigung der Geraden $f$; $g\'(t) = -\\lambda \\cdot c \\cdot e^{-\\lambda t}$.',
      '(1) [[o.g1a]]; (2) [[o.g2a]] (die Steigung von $f$ ist $\\frac{[[o.y1]] - [[o.y0]]}{[[o.t0]]} = [[o.k]]$)', calc=False)
