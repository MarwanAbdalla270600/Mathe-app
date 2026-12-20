"""SRDP Änderungsmaße, S. 20–29."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Aenderungsmasse'
G = Gen(S, fmt='BHS_TEIL_A', grade=10, seed=6161)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=11, seed=6162)
bc.init(G)
C1 = ['A4 1.1']
TAGS = ['aenderungsmasse']
EX, LN = math.exp, math.log


def e(x, d=6):
    return f'{round(x, d):g}'


def spread(vals, rel=0.05):
    return all(abs(a - b) > rel * max(abs(a), abs(b), 1e-9) for i, a in enumerate(vals) for b in vals[i + 1:])


def _m(c):
    import re
    return re.sub(r'(\[\[o\.\w+\]\])', r'$\1$', c) if '$' not in c else c


def tablefig(columns, rows):
    rows = [[_m(c) for c in row] for row in rows]
    s = '    figures:\n      - kind: table\n        columns: [' + ', '.join(f"'{yq(c)}'" for c in columns) + ']\n        rows:\n'
    for row in rows:
        s += '          - [' + ', '.join(f"'{yq(c)}'" for c in row) + ']\n'
    return s


def solve(f, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(lo) < 0) == (f(m) < 0) else (lo, m)
    return (lo + hi) / 2




# ---------------------------------------------------------------- Auslastung von Flügen a) (Lückentext)
V = []
for m, o, p in grid([500, 400, 300, 250, 450, 350, 200], [6, 4, 8, 10], [0.9, 0.88, 0.92, 0.85, 0.95], n=400):
    n = round(m * (1 + o / 100))
    E = n * p
    if abs(E - round(E, 1)) > 1e-9:
        continue
    addgap(V, [f'$n = {n}$', f'$n = {round(E * p)}$', f'$n = {round(E * (1 + o / 100))}$'],
           [f'$m = {m}$', f'$m = {round(n * (1 - o / 100))}$', f'$m = {n - o}$'], o=o, p=dm(round(p * 100)), E=dm(round(E, 1)))
G.gap('auslastung-fluege-tickets-plaetze', 'ms_auslastung-fluege-a', 'Auslastung von Flügen', 2, 4, TAGS + ['prozentrechnung', 'erwartungswert'], V, 20, 'Auslastung von Flügen', C1,
      f'''Bei Flügen werden nicht alle verkauften Tickets in Anspruch genommen. Die Wahrscheinlichkeit, dass eine Person ihr Ticket in Anspruch nimmt, beträgt $[[o.p]]\\,\\%$. Für einen Flug werden $[[o.o]]\\,\\%$ mehr Tickets verkauft, als Plätze zur Verfügung stehen.

Es stehen $m$ Plätze zur Verfügung, und es werden $n$ Tickets verkauft. Der Erwartungswert für die in Anspruch genommenen Tickets beträgt $[[o.E]]$.

{GAPTXT}

Es gilt **(1)** und **(2)**.''',
      'Erwartungswert $= n \\cdot p$. „$[[o.o]]\\,\\%$ mehr als $m$“ heißt $n = m \\cdot (1 + \\frac{[[o.o]]}{100})$.',
      '(1) $n = \\frac{[[o.E]]}{0{,}[[o.p]]}$ bzw. $n \\cdot p = [[o.E]]$. (2) $m = \\frac{n}{1 + \\frac{[[o.o]]}{100}}$ – nicht $n$ minus $[[o.o]]\\,\\%$ von $n$.', calc=True)

# ---------------------------------------------------------------- Krankenstände a) (Lückentext)
V = []
for y1, T, k1, k2 in grid([2000, 2005, 1995], [15, 10, 12, 20], [12.6, 13.2, 11.8, 14.1], [9.9, 10.4, 8.7, 11.2], n=300):
    if k2 >= k1:
        continue
    sl = (k2 - k1) / T
    rel = (k2 - k1) / k1
    addgap(V, [f'$K(t) = {dm(k1)} - {r(-sl, 3)} \\cdot t$', f'$K(t) = {dm(k1)} - {r(k1 - k2, 3)} \\cdot t$', f'$K(t) = {dm(k2)} - {r(-sl, 3)} \\cdot t$'],
           [f'die durchschnittliche Dauer von {y1} bis {y1 + T} um rund ${r(-rel * 100, 1)}\\,\\%$ gesunken ist',
            f'die durchschnittliche Dauer von {y1} bis {y1 + T} jährlich um rund ${r(-rel * 100, 1)}\\,\\%$ gesunken ist',
            f'die durchschnittliche Dauer von {y1} bis {y1 + T} um rund ${r(-rel, 3)}$ Tage gesunken ist'],
           y1=y1, y2=y1 + T, k1=dm(k1), k2=dm(k2), rv=r(rel, 3))
G.gap('krankenstaende-lineares-modell-relative-aenderung', 'ms_krankenstaende-a', 'Krankenstände', 1, 3, TAGS + ['lineare-funktion', 'relative-aenderung'], V, 21, 'Krankenstände', C1,
      f'''Die durchschnittliche Dauer der Krankenstände in einem Betrieb betrug im Jahr $[[o.y1]]$ $[[o.k1]]$ Tage und im Jahr $[[o.y2]]$ $[[o.k2]]$ Tage. Eine lineare Funktion $K$ soll die durchschnittliche Dauer in Abhängigkeit von der Zeit $t$ (in Jahren, $t = 0$ für das Jahr $[[o.y1]]$) beschreiben.

Es wird außerdem berechnet: $\\frac{{[[o.k2]] - [[o.k1]]}}{{[[o.k1]]}} \\approx [[o.rv]]$

{GAPTXT}

Es gilt **(1)**, und das Ergebnis der Berechnung bedeutet, dass **(2)**.''',
      'Steigung $= \\frac{\\Delta K}{\\Delta t}$. Der Bruch ist eine relative Änderung über den gesamten Zeitraum.',
      '(1) $K(t) = [[o.k1]] + \\frac{[[o.k2]] - [[o.k1]]}{[[o.y2]] - [[o.y1]]} \\cdot t$. (2) Die relative Änderung bezieht sich auf den gesamten Zeitraum, nicht auf ein einzelnes Jahr.')

# ---------------------------------------------------------------- Zehnkampf b) (Lückentext)
V = []
for x1, x2, d in grid([500, 450, 520, 480, 400], [780, 750, 800, 820, 700], [115, 100, 80, 120, 90], n=300):
    P = lambda x: math.floor(0.14354 * (x - 220) ** 1.4)
    z1 = P(x1 + d) - P(x1)
    z2 = P(x2 + d) - P(x2)
    addgap(V, [f'${z1}$ bzw. ${z2}$ Punkte', f'${z1}$ bzw. ${z1}$ Punkte', f'${z2}$ bzw. ${z1}$ Punkte'],
           ['der Graph von $P$ streng monoton steigend und positiv gekrümmt ist (Exponent $1{,}4 > 1$)', 'der Graph von $P$ streng monoton steigend und negativ gekrümmt ist',
            'der Graph von $P$ eine Gerade ist'], x1=x1, x2=x2, d=d, x1d=x1 + d, x2d=x2 + d)
G.gap('zehnkampf-weitsprung-punktezuwachs', 'ms_zehnkampf-b', 'Zehnkampf', 2, 4, TAGS + ['potenzfunktion', 'absolute-aenderung'], V, 22, 'Zehnkampf', C1,
      f'''Beim Zehnkampf gilt für die Punkte im Weitsprung $P = 0{{,}}14354 \\cdot (x - 220)^{{1{{,}}4}}$ ($x$ … Sprungweite in cm); $P$ wird auf Ganze abgerundet.

{GAPTXT}

Steigt die Sprungweite um $[[o.d]]$ cm, so beträgt der Punktezuwachs in den Intervallen $[[[o.x1]];\\ [[o.x1d]]]$ und $[[[o.x2]];\\ [[o.x2d]]]$ **(1)**; der Zuwachs ist bei größeren Ausgangsweiten höher, weil **(2)**.'''.replace('$[[[o.x1]];', '$\\left[ [[o.x1]];').replace('[[o.x1d]]]$', '[[o.x1d]] \\right]$').replace('$[[[o.x2]];', '$\\left[ [[o.x2]];').replace('[[o.x2d]]]$', '[[o.x2d]] \\right]$'),
      'Punkte für beide Ränder jedes Intervalls berechnen (abrunden!) und die Differenzen bilden.',
      '$P([[o.x1d]]) - P([[o.x1]])$ bzw. $P([[o.x2d]]) - P([[o.x2]])$. Bei einer Potenzfunktion mit Exponent größer als $1$ wird der Graph immer steiler (positiv gekrümmt).', calc=True)

# ---------------------------------------------------------------- Leistungskurve b) (Lückentext)
V = []
for t1, t2, L1, L2, r2, t3 in grid([9, 8, 10], [12, 11, 13], [110, 105, 100, 115], [140, 135, 130, 145], [-12, -10, -15, -8], [14, 15, 16], n=300):
    if t3 <= t2:
        continue
    m = (L2 - L1) / (t2 - t1)
    L3 = L2 + r2 * (t3 - t2)
    addgap(V, [f'${r(m, 2)}$ % pro Stunde', f'${L2 - L1}$ % pro Stunde', f'${r((L2 - L1) / L1 * 100, 2)}$ % pro Stunde'],
           [f'${r(L3, 1)}\\,\\%$', f'${r(L2 + r2, 1)}\\,\\%$', f'${r(L2 * (1 + r2 / 100) ** (t3 - t2), 1)}\\,\\%$'], t1=t1, t2=t2, t3=t3, L1=L1, L2=L2, r2=r2)
G.gap('leistungskurve-mittlere-aenderungsrate', 'ms_leistungskurve-b-am', 'Leistungskurve', 1, 3, TAGS + ['mittlere-aenderungsrate'], V, 23, 'Leistungskurve', C1,
      f'''Um $[[o.t1]]$ Uhr beträgt die Leistungsbereitschaft einer Arbeitnehmerin $[[o.L1]]\\,\\%$, um $[[o.t2]]$ Uhr $[[o.L2]]\\,\\%$. Im Zeitintervall von $[[o.t2]]$ Uhr bis $[[o.t3]]$ Uhr beträgt die mittlere Änderungsrate der Leistungsbereitschaft $[[o.r2]]\\,\\%$ pro Stunde.

{GAPTXT}

Die mittlere Änderungsrate von $[[o.t1]]$ Uhr bis $[[o.t2]]$ Uhr beträgt **(1)**, und um $[[o.t3]]$ Uhr beträgt die Leistungsbereitschaft **(2)**.''',
      'Mittlere Änderungsrate = Änderung durch Zeitdauer. Die Angabe „% pro Stunde“ meint Prozentpunkte pro Stunde (absolute Änderung).',
      '(1) $\\frac{[[o.L2]] - [[o.L1]]}{[[o.t2]] - [[o.t1]]}$. (2) $[[o.L2]] + ([[o.r2]]) \\cdot ([[o.t3]] - [[o.t2]])$.')

# ---------------------------------------------------------------- Gold c) (1 aus 4)
BASEG = [400, 700, 500, 650, 1300, 900, 1200, 1450, 1250, 2200, 2600, 2700]
V = []
for sd in range(1500):
    R = G.R
    vals = [max(100, round(v + R.uniform(-260, 260), -1)) for v in BASEG]
    st = R.choice([0, 1, 2, 3, 4, 5, 6])
    kind = R.choice(['gestiegen', 'gesunken'])
    idx = list(range(st, len(vals) - 1))
    inc = {i: vals[i + 1] - vals[i] for i in idx}
    rel = {i: vals[i + 1] / vals[i] for i in idx}
    srt = sorted(inc.values(), reverse=(kind == 'gestiegen'))
    if abs(srt[0] - srt[1]) < 60:
        continue
    if kind == 'gestiegen':
        ok = max(idx, key=lambda i: inc[i]); d1 = max(idx, key=lambda i: rel[i]); d2 = len(vals) - 2; d3 = min(idx, key=lambda i: inc[i])
    else:
        ok = min(idx, key=lambda i: inc[i]); d1 = min(idx, key=lambda i: rel[i]); d2 = min(idx, key=lambda i: vals[i]); d3 = max(idx, key=lambda i: inc[i])
    if len({ok, d1, d2, d3}) < 4 or (kind == 'gesunken' and inc[ok] >= 0):
        continue
    dec = lambda i: f'{1900 + 10 * i} bis {1910 + 10 * i}'
    d = {f'g{i}': f'{vals[i]:,}'.replace(',', '\\,') for i in range(len(vals))}
    addmc(V, [dec(ok), dec(d1), dec(d2), dec(d3)], st=1900 + 10 * st, kind=kind, **d)
G.mc('goldfoerderung-staerkste-zunahme-jahrzehnt', 'ms_gold-c', 'Gold', 1, 3, TAGS + ['absolute-aenderung', 'relative-aenderung'], V, 23, 'Gold', C1,
     '''Die Tabelle zeigt (modellhaft gerundet) die weltweite jährliche Goldförderung in Tonnen pro Jahr jeweils zu Beginn eines Jahrzehnts.

Kreuzen Sie an, in welchem Jahrzehnt im Zeitraum von [[o.st]] bis 2010 die weltweite Förderung **absolut** am stärksten [[o.kind]] ist.''',
     'Absolute Änderung: Differenz zweier aufeinanderfolgender Werte – nicht der Quotient (relative Änderung).',
     'Differenzen aufeinanderfolgender Werte ab [[o.st]] bilden und die extremste suchen: [[o.A]].',
     figs=tablefig(['Jahr', 'Tonnen pro Jahr'], [[str(1900 + 10 * i), f'[[o.g{i}]]'] for i in range(12)]),
     mist=[('B', 'Relative statt absolute Änderung verglichen.', 'Gefragt ist die größte Differenz, nicht der extremste Wachstumsfaktor.')])

# ---------------------------------------------------------------- Weizenbier a) (1 aus 4)
V = []
for K, B, k, (t1, t2) in grid([663, 600, 700, 650, 720], [72, 60, 80, 50], [0.547, 0.5, 0.6, 0.45], [(4, 12), (2, 10), (5, 9), (3, 8), (6, 14)], n=400):
    f = lambda t: K / (1 + B * EX(-k * t))
    tm = (t1 + t2) / 2
    fp = K * B * k * EX(-k * tm) / (1 + B * EX(-k * tm)) ** 2
    vals = [(f(t2) - f(t1)) / (t2 - t1), fp, f(t2) - f(t1), (f(t2) - f(t1)) / t2]
    if not spread(vals):
        continue
    addmc(V, [f'rund ${r(v, 1)}$ mg/h' for v in vals], K=K, Bk=B, k=dm(k), t1=t1, t2=t2, tmid=dm(tm))
G.mc('weizenbier-hefe-mittlere-aenderungsrate', 'ms_weizenbier-a', 'Weizenbier', 1, 3, TAGS + ['mittlere-aenderungsrate', 'logistisches-wachstum'], V, 24, 'Weizenbier', C1,
     '''Die Masse der Hefe während der Gärung wird modellhaft beschrieben durch

$f(t) = \\frac{[[o.K]]}{1 + [[o.Bk]] \\cdot e^{-[[o.k]] \\cdot t}}$ mit $t \\ge 0$ ($t$ … Zeit in h, $f(t)$ … Masse der Hefe in mg).

Kreuzen Sie die mittlere Änderungsrate der Masse im Zeitintervall $[[[o.t1]];\\ [[o.t2]]]$ an.'''.replace('$[[[o.t1]];', '$\\left[ [[o.t1]];').replace('[[o.t2]]]$ an', '[[o.t2]] \\right]$ an'),
     'Mittlere Änderungsrate: $\\frac{f(t_2) - f(t_1)}{t_2 - t_1}$.',
     '$\\frac{f([[o.t2]]) - f([[o.t1]])}{[[o.t2]] - [[o.t1]]}$ ergibt [[o.A]].', calc=True,
     mist=[('B', 'Momentane Änderungsrate in der Intervallmitte berechnet.', 'Gefragt ist die mittlere Änderungsrate über das ganze Intervall.')])

# ---------------------------------------------------------------- Burgernomics b) (Lückentext)
V = []
for p0, p1, p2, Y0, tq in grid([2.2, 2.0, 2.4, 1.9], [2.51, 2.45, 2.7, 2.3], [3.73, 3.5, 3.9, 3.2], [1990, 1985, 1995], [30, 25, 35], n=300):
    if not p0 < p1 < p2:
        continue
    a = (p2 - 2 * p1 + p0) / 200
    b = (p1 - p0) / 10 - 10 * a
    pv = a * tq ** 2 + b * tq + p0
    addgap(V, [f'$c = {dm(p0)}$, $100a + 10b + c = {dm(p1)}$, $400a + 20b + c = {dm(p2)}$', f'$c = {dm(p0)}$, $10a + 10b + c = {dm(p1)}$, $20a + 20b + c = {dm(p2)}$',
               f'$c = {dm(p0)}$, $100a + 10b + c = {dm(p2)}$, $400a + 20b + c = {dm(p1)}$'],
           [f'ein Big Mac im Jahr {Y0 + tq} laut Modell rund ${r(pv, 2)}$ US-Dollar kostet', f'der Preis bis zum Jahr {Y0 + tq} laut Modell um rund ${r(pv, 2)}$ US-Dollar steigt',
            f'ein Big Mac im Jahr {tq} laut Modell rund ${r(pv, 2)}$ US-Dollar kostet'],
           p0=dm(p0), p1=dm(p1), p2=dm(p2), Y0=Y0, Y1=Y0 + 10, Y2=Y0 + 20, tq=tq, pv=r(pv, 2))
G.gap('burgernomics-gleichungssystem-deutung', 'ms_burgernomics-b', 'Burgernomics', 2, 4, TAGS + ['gleichungssystem', 'quadratische-funktion'], V, 24, 'Burgernomics', C1,
      f'''Der Preis für einen Big Mac betrug in den Jahren $[[o.Y0]]$, $[[o.Y1]]$ und $[[o.Y2]]$ jeweils $[[o.p0]]$, $[[o.p1]]$ bzw. $[[o.p2]]$ US-Dollar. Die Entwicklung wird durch $p(t) = a \\cdot t^2 + b \\cdot t + c$ beschrieben ($t$ in Jahren mit $t = 0$ für das Jahr $[[o.Y0]]$, $p(t)$ in US-Dollar). Es ergibt sich $p([[o.tq]]) \\approx [[o.pv]]$.

{GAPTXT}

Ein passendes Gleichungssystem ist **(1)**, und $p([[o.tq]]) \\approx [[o.pv]]$ bedeutet, dass **(2)**.''',
      'Setzen Sie $t = 0$, $t = 10$ und $t = 20$ ein. $t = [[o.tq]]$ entspricht dem Jahr $[[o.Y0]] + [[o.tq]]$.',
      '(1) $p(0) = [[o.p0]]$, $p(10) = [[o.p1]]$, $p(20) = [[o.p2]]$. (2) $p([[o.tq]])$ ist ein Preis (kein Preisanstieg) im Jahr $[[o.Y0]] + [[o.tq]]$.')

# ---------------------------------------------------------------- Heizungstechnik c) (1 aus 4)
BASEW = [(1971, 24), (1981, 31), (1991, 33), (2001, 38), (2004, 41), (2005, 41.5), (2010, 43), (2015, 44), (2017, 44.5)]
V = []
for sd in range(300):
    R = G.R
    ws = [round(w + R.uniform(-1, 1) * 0.8, 1) for _, w in BASEW]
    ws = sorted(ws)
    q1 = (ws[1] - ws[0]) / 10
    q2 = (ws[4] - ws[3]) / 3
    if q2 <= q1 + 0.1:
        continue
    d = {f'w{i}': dm(w) for i, w in enumerate(ws)}
    addmc(V, [f'$\\frac{{{dm(ws[1])} - {dm(ws[0])}}}{{10}} \\approx {r(q1, 2)}$ m² pro Jahr ist kleiner als $\\frac{{{dm(ws[4])} - {dm(ws[3])}}}{{3}} \\approx {r(q2, 2)}$ m² pro Jahr – die Behauptung ist falsch.',
              f'${dm(ws[1])} - {dm(ws[0])} = {r(ws[1] - ws[0], 1)}$ m² ist größer als ${dm(ws[4])} - {dm(ws[3])} = {r(ws[4] - ws[3], 1)}$ m² – die Behauptung ist richtig.',
              f'$\\frac{{{dm(ws[1])} - {dm(ws[0])}}}{{{dm(ws[0])}}} \\approx {r((ws[1] - ws[0]) / ws[0], 3)}$ ist größer als $\\frac{{{dm(ws[4])} - {dm(ws[3])}}}{{{dm(ws[3])}}} \\approx {r((ws[4] - ws[3]) / ws[3], 3)}$ – die Behauptung ist richtig.'
              if (ws[1] - ws[0]) / ws[0] > (ws[4] - ws[3]) / ws[3] else
              f'$\\frac{{{dm(ws[1])} - {dm(ws[0])}}}{{{dm(ws[0])}}} \\approx {r((ws[1] - ws[0]) / ws[0], 3)}$ ist kleiner als $\\frac{{{dm(ws[4])} - {dm(ws[3])}}}{{{dm(ws[3])}}} \\approx {r((ws[4] - ws[3]) / ws[3], 3)}$ – die Behauptung ist falsch, weil die relative Zunahme kleiner ist.',
              f'$\\frac{{{dm(ws[1])} - {dm(ws[0])}}}{{3}} \\approx {r((ws[1] - ws[0]) / 3, 2)}$ m² pro Jahr ist größer als $\\frac{{{dm(ws[4])} - {dm(ws[3])}}}{{10}} \\approx {r((ws[4] - ws[3]) / 10, 2)}$ m² pro Jahr – die Behauptung ist richtig.'],
          **d)
G.mc('wohnflaeche-durchschnittliche-zunahme-vergleich', 'ms_heizungstechnik-c', 'Heizungstechnik', 2, 3, TAGS + ['mittlere-aenderungsrate', 'argumentieren'], V, 25, 'Heizungstechnik', C1,
     '''Die Tabelle zeigt die Entwicklung der Wohnfläche pro Kopf in Österreich (in m², Datenpunkte durch Geradenstücke verbunden).

Bernhard behauptet: „Im Zeitraum von 1971 bis 1981 ist die durchschnittliche jährliche Zunahme der Wohnfläche pro Kopf größer als im Zeitraum von 2001 bis 2004.“

Kreuzen Sie die zutreffende Überprüfung der Behauptung an.''',
     'Durchschnittliche jährliche Zunahme: Zunahme durch die Anzahl der Jahre ($10$ bzw. $3$).',
     'Mittlere Änderungsraten vergleichen: 1971–1981 über $10$ Jahre, 2001–2004 über $3$ Jahre: [[o.A]]',
     figs=tablefig(['Jahr', 'Wohnfläche pro Kopf in m²'], [[str(y), f'[[o.w{i}]]'] for i, (y, _) in enumerate(BASEW)]),
     mist=[('B', 'Absolute Zunahmen über verschieden lange Zeiträume verglichen.', 'Für die **jährliche** Zunahme muss durch die Zahl der Jahre dividiert werden.')])

# ---------------------------------------------------------------- Leuchtdioden b) (Lückentext)
V = []
for T1, T2, L1, L2 in grid([140, 145, 150, 135], [160, 165, 170, 155], [60000, 55000, 58000], [30000, 25000, 35000, 20000], n=300):
    if T2 - T1 < 10:
        continue
    m = (L2 - L1) / (T2 - T1)
    addgap(V, [f'${r(m, 0)}$ Betriebsstunden pro °C', f'${r(-m, 0)}$ Betriebsstunden pro °C', f'${r((L2 - L1) / L1 * 100 / (T2 - T1), 2)}$ Betriebsstunden pro °C'],
           ['zur Temperatur $180$ °C mehrere Werte der Lebensdauer gehören (senkrechtes Kurvenstück)', 'die Kurve an der Stelle $150$ °C einen Knick hat',
            'die Lebensdauer bei hohen Temperaturen abnimmt'], T1=T1, T2=T2, L1=f'{L1:,}'.replace(',', '\\,'), L2=f'{L2:,}'.replace(',', '\\,'))
G.gap('leuchtdioden-lebensdauer-aenderungsrate', 'ms_leuchtdioden-b', 'Leuchtdioden', 1, 3, TAGS + ['mittlere-aenderungsrate', 'funktionsbegriff'], V, 26, 'Leuchtdioden', C1,
      f'''Die Lebensdauer von LEDs hängt von der Temperatur am LED-Chip ab. Laut einer Grafik beträgt sie bei $[[o.T1]]$ °C rund $[[o.L1]]$ Betriebsstunden und bei $[[o.T2]]$ °C rund $[[o.L2]]$ Betriebsstunden. Bei $180$ °C endet die Kurve mit einem senkrechten Abschnitt bis zur Lebensdauer $0$.

{GAPTXT}

Die mittlere Änderungsrate der Lebensdauer bei Erhöhung der Temperatur von $[[o.T1]]$ °C auf $[[o.T2]]$ °C beträgt **(1)**. Die Kurve ist kein Graph einer Funktion, weil **(2)**.''',
      'Mittlere Änderungsrate mit Vorzeichen: Die Lebensdauer nimmt ab. Bei einer Funktion gehört zu jedem Argument genau ein Wert.',
      '(1) $\\frac{L_2 - L_1}{[[o.T2]] - [[o.T1]]}$ (negativ). (2) Ein senkrechtes Kurvenstück ordnet einer Temperatur mehrere Werte zu.')

# ---------------------------------------------------------------- Sonnenlicht und Vitamin D a) (Lückentext)
V = []
for M, Am, ph, thr, dd in grid([47.5, 45, 50, 42], [23, 22, 25, 20], [172, 170, 175], [45, 40, 50, 35], [90, 60, 120], n=400):
    S = lambda t: M - Am * math.cos(2 * math.pi * (t - ph + 182.5) / 365)
    S = lambda t: M + Am * math.cos(2 * math.pi * (t - ph) / 365)
    if not (S(0) < thr < M + Am - 1):
        continue
    t1 = solve(lambda t: S(t) - thr, 0, ph)
    t2 = solve(lambda t: S(t) - thr, ph, 365)
    q = (S(dd) - S(0)) / dd
    addgap(V, [f'$[{round(t1)};\\ {round(t2)}]$', f'$[0;\\ {round(t1)}]$', f'$[{round(ph - (t2 - t1) / 4)};\\ {round(ph + (t2 - t1) / 4)}]$'],
           [f'in den ersten ${dd}$ Tagen im Mittel um rund ${r(q, 2)}^\\circ$ pro Tag zunimmt', f'in den ersten ${dd}$ Tagen um rund ${r(q, 2)}^\\circ$ zunimmt',
            f'am Tag ${dd}$ um rund ${r(q, 2)}^\\circ$ pro Tag zunimmt'],
           M=dm(M), Am=Am, ph=ph, thr=thr, dd=dd, q=r(q, 2), sx=f'{e(M)}+{Am}\\cos({e(2 * math.pi / 365)}(x-{ph}))', ym=math.ceil(M + Am) + 5)
G.gap('sonnenlicht-einfallswinkel-intervall-aenderungsrate', 'ms_sonnenlicht-vitamin-d-a', 'Sonnenlicht und Vitamin D', 2, 4, TAGS + ['winkelfunktion', 'mittlere-aenderungsrate'], V, 27,
      'Sonnenlicht und Vitamin D', C1,
      f'''Für jeden Tag eines Jahres wird der größte Einfallswinkel der Sonnenstrahlen betrachtet. Für eine Stadt wird er modellhaft beschrieben durch

$S(t) = [[o.M]] + [[o.Am]] \\cdot \\cos\\left(\\frac{{2\\pi}}{{365}} \\cdot (t - [[o.ph]])\\right)$ ($t$ … Zeit ab Jahresbeginn in Tagen, $S(t)$ in Grad; siehe Abbildung).

Es wird berechnet: $\\frac{{S([[o.dd]]) - S(0)}}{{[[o.dd]]}} \\approx [[o.q]]$

{GAPTXT}

Der größte Einfallswinkel beträgt mindestens $[[o.thr]]^\\circ$ im Zeitintervall **(1)** (in Tagen), und das Ergebnis der Berechnung bedeutet, dass der größte Einfallswinkel **(2)**.''',
      'Gleichung $S(t) = [[o.thr]]$ hat im Jahr zwei Lösungen; dazwischen liegt der Graph darüber. Der Bruch ist eine mittlere Änderungsrate (Grad pro Tag).',
      '(1) $S(t) = [[o.thr]]$ mit Technologie lösen. (2) Der Differenzenquotient ist die mittlere Zunahme pro Tag im Intervall $[0;\\ [[o.dd]]]$.',
      figs=funcfig('Sinusartiger Jahresverlauf mit Maximum im Sommer und Minimum im Winter.', [('sx', 'S')], ('0', '365'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Sozialausgaben (2) b) (1 aus 4)
BASES = [(1990, 35.5), (1995, 51.0), (2000, 59.8), (2005, 71.2), (2010, 87.8), (2015, 102.5)]
V = []
for sc, i in grid([1, 1.05, 0.95, 1.1, 0.9, 1.02, 0.97], [0, 1, 2, 3, 4], n=200):
    vals = [round(v * sc, 1) for _, v in BASES]
    a, b = vals[i], vals[i + 1]
    q = (b / a) ** 0.2 - 1
    y1, y2 = BASES[i][0], BASES[i + 1][0]
    addmc(V, [f'Die Sozialausgaben sind von {y1} bis {y2} durchschnittlich um rund ${r(q * 100, 1)}\\,\\%$ pro Jahr gestiegen.',
              f'Die Sozialausgaben sind von {y1} bis {y2} insgesamt um rund ${r(q * 100, 1)}\\,\\%$ gestiegen.',
              f'Die Sozialausgaben sind von {y1} bis {y2} durchschnittlich um rund ${r(q, 3)}$ Milliarden Euro pro Jahr gestiegen.',
              f'Die Sozialausgaben sind von {y1} bis {y2} durchschnittlich um rund ${r(q * 100, 1)}$ Milliarden Euro pro Jahr gestiegen.'],
          a=dm(a), b=dm(b), qv=r(q, 3), **{f's{j}': dm(v) for j, v in enumerate(vals)})
G.mc('sozialausgaben-mittleres-jaehrliches-wachstum', 'ms_sozialausgaben2-b', 'Sozialausgaben (2)', 2, 3, TAGS + ['relative-aenderung', 'wachstumsfaktor'], V, 28, 'Sozialausgaben (2)', C1,
     '''Die Tabelle gibt die Sozialausgaben in Österreich für ausgewählte Jahre an (in Milliarden Euro, gerundet). Es wird berechnet:

$\\sqrt[5]{\\frac{[[o.b]]}{[[o.a]]}} - 1 \\approx [[o.qv]]$

Kreuzen Sie die zutreffende Interpretation an.''',
     'Die 5. Wurzel aus dem Wachstumsfaktor über 5 Jahre ergibt den mittleren jährlichen Wachstumsfaktor.',
     '$\\frac{[[o.b]]}{[[o.a]]}$ ist der Faktor über $5$ Jahre, die 5. Wurzel der durchschnittliche jährliche Faktor; minus $1$ ergibt die mittlere jährliche prozentuelle Zunahme: [[o.A]]',
     figs=tablefig(['Jahr', 'Sozialausgaben in Milliarden Euro'], [[str(y), f'[[o.s{j}]]'] for j, (y, _) in enumerate(BASES)]),
     mist=[('B', 'Faktor auf den Gesamtzeitraum bezogen.', 'Die 5. Wurzel verteilt das Wachstum gleichmäßig auf $5$ Jahre.')])

# ---------------------------------------------------------------- Wandern b) (Lückentext)
V = []
for h0, h1, T, tp in grid([500, 450, 600, 520, 380], [1650, 1600, 1500, 1720, 1400], [3, 2.5, 3.5, 4], [1.5, 1.75, 2, 1.25], n=300):
    if tp >= T:
        continue
    m = (h1 - h0) / T
    addgap(V, [f'rund ${r(m, 0)}$ m/h', f'rund ${r(h1 - h0, 0)}$ m/h', f'rund ${r(h1 / T, 0)}$ m/h'],
           ['man auch auf gleichbleibender Höhe weitergegangen sein kann', 'der Graph während einer Pause fallen müsste', 'eine Pause nur an einem Knick des Graphen erkennbar ist'],
           h0=h0, h1=h1, T=dm(T), tp=dm(tp))
G.gap('wandern-hoehenverlauf-mittlere-aenderungsrate', 'ms_wandern-b', 'Wandern', 1, 3, TAGS + ['mittlere-aenderungsrate', 'interpretation'], V, 29, 'Wandern', C1,
      f'''Bei einer $[[o.T]]$-stündigen Wanderung beginnt man auf $[[o.h0]]$ m Seehöhe und endet auf $[[o.h1]]$ m Seehöhe. Im Höhenverlauf (Seehöhe in Abhängigkeit von der Zeit) gibt es nach etwa $[[o.tp]]$ Stunden einen waagrechten Abschnitt.

Jemand behauptet: „Dort wurde eine Pause eingelegt, denn der Graph verläuft waagrecht.“

{GAPTXT}

Die mittlere Änderungsrate der Seehöhe für die gesamte Wanderung beträgt **(1)**. Die Behauptung muss nicht zutreffen, weil **(2)**.''',
      'Mittlere Änderungsrate = Höhenunterschied durch Gesamtdauer. Ein waagrechter Graph bedeutet nur: keine Höhenänderung.',
      '(1) $\\frac{[[o.h1]] - [[o.h0]]}{[[o.T]]}$ m/h. (2) Waagrecht heißt nur, dass sich die Seehöhe nicht ändert – man kann dabei weitergehen.')
