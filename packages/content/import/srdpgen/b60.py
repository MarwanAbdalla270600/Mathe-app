"""SRDP Änderungsmaße, S. 13–20."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Aenderungsmasse'
G = Gen(S, fmt='BHS_TEIL_A', grade=10, seed=6060)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=11, seed=6061)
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


# ---------------------------------------------------------------- Experiment (AHS, 1 aus 4)
V = []
for t1, dt, y1, dy in grid([20, 10, 15, 25, 5], [10, 5, 15, 20], [62, 55, 48, 70, 40], [11, 9, 12, -8, 15, -6], n=300):
    t2, y2 = t1 + dt, y1 + dy
    addmc(V, [f'${r(dy / dt, 2)}$ °C/min', f'${r(dt / dy, 2)}$ °C/min', f'${dy}$ °C/min', f'${r(y2 / t2 - y1 / t1, 2)}$ °C/min'], t1=t1, t2=t2, y1=y1, y2=y2)
GA.mc('experiment-temperatur-mittlere-aenderungsrate', 'ms_experiment-am', 'Experiment', 1, 2, ['mittlere-aenderungsrate', 'differenzenquotient'], V, 13, 'Experiment', ['AN 1.3'],
      '''Bei einem Experiment wurde die Temperatur einer Flüssigkeit (in °C) gemessen. $[[o.t1]]$ min nach Beobachtungsbeginn betrug sie $[[o.y1]]$ °C, $[[o.t2]]$ min nach Beobachtungsbeginn $[[o.y2]]$ °C.

Kreuzen Sie die mittlere Änderungsrate der Temperatur im Zeitintervall $\\left[ [[o.t1]]\\text{ min};\\ [[o.t2]]\\text{ min} \\right]$ an.''',
      'Mittlere Änderungsrate = Änderung der Temperatur durch Länge des Zeitintervalls.',
      '$\\frac{[[o.y2]] - [[o.y1]]}{[[o.t2]] - [[o.t1]]}$ ergibt [[o.A]].',
      mist=[('B', 'Differenzenquotient verkehrt herum gebildet.', 'Die Änderung der Temperatur steht im Zähler, die Zeitdifferenz im Nenner.')])

# ---------------------------------------------------------------- Triathlon d) (1 aus 4)
V = []
for a, b, c, d, N in grid([0.1275, 0.12, 0.135, 0.13], [8.525, 8.2, 8.8, 8.4], [198.425, 190, 205, 195.5], [15, 12, 20], [40, 35, 38, 42, 30], n=400):
    f = lambda t: a * t ** 3 - b * t ** 2 + c * t + d
    if min(f(t) for t in range(N + 1)) < 0:
        continue
    fp = 3 * a * N ** 2 - 2 * b * N + c
    vals = [(f(N) - f(0)) / N, (f(N) + f(0)) / 2, fp, f(N) - f(0)]
    if not spread(vals):
        continue
    addmc(V, [f'$n \\approx {r(v, 1)}$' for v in vals], a=dm(a), b=dm(b), c=dm(c), d=d, N=N, Y=1978 + N)
G.mc('triathlon-teilnehmer-mittlere-zunahme', 'ms_triathlon-d-am', 'Triathlon', 1, 3, TAGS + ['mittlere-aenderungsrate', 'polynomfunktion'], V, 13, 'Triathlon', C1,
     '''Die Funktion $f$ mit $f(t) = [[o.a]] \\cdot t^3 - [[o.b]] \\cdot t^2 + [[o.c]] \\cdot t + [[o.d]]$ beschreibt für den Zeitraum von 1978 bis $[[o.Y]]$ modellhaft die Anzahl der Personen, die an einem Triathlon-Bewerb teilnehmen ($t$ in Jahren mit $t = 0$ für das Jahr 1978).

Die Anzahl ist in diesem Zeitraum im Mittel um $n$ Personen pro Jahr gestiegen. Kreuzen Sie den zutreffenden Wert von $n$ an.''',
     'Gesucht ist die mittlere Änderungsrate von $f$ im Intervall $[0;\\ [[o.N]]]$.',
     '$n = \\frac{f([[o.N]]) - f(0)}{[[o.N]] - 0}$ ergibt [[o.A]].', calc=True,
     mist=[('C', 'Momentane statt mittlere Änderungsrate berechnet.', '$f\'([[o.N]])$ beschreibt nur die Änderung am Ende des Zeitraums.')])

# ---------------------------------------------------------------- Pelletsheizung a) (Lückentext)
V = []
for y1, y2, p1, p2, o1, o2 in grid([2006, 2008, 2010], [2019, 2020, 2021, 2018], [4.4, 4.2, 4.6, 4.8], [4.84, 5.1, 4.95, 5.3, 4.5], [6.8, 7.2, 6.5], [7.95, 8.4, 7.1, 9.2], n=400):
    dy = y2 - y1
    pm = (p2 - p1) / dy
    rel = (o2 - o1) / o1 * 100
    addgap(V, [f'rund ${r(pm, 3)}$ Cent/kWh pro Jahr', f'rund ${r(p2 - p1, 3)}$ Cent/kWh pro Jahr', f'rund ${r((p2 - p1) / p1 * 100 / dy, 3)}$ Cent/kWh pro Jahr'],
           [f'rund ${r(rel, 1)}\\,\\%$', f'rund ${r((o2 - o1) / o2 * 100, 1)}\\,\\%$', f'rund ${r(o2 / o1 * 100, 1)}\\,\\%$'],
           y1=y1, y2=y2, p1=dm(p1), p2=dm(p2), o1=dm(o1), o2=dm(o2))
G.gap('pelletsheizung-preise-aenderungsmasse', 'ms_pelletsheizung-a', 'Pelletsheizung', 1, 3, TAGS + ['mittlere-aenderungsrate', 'relative-aenderung'], V, 14, 'Pelletsheizung', C1,
      f'''In der Tabelle sind die Jahresdurchschnittspreise für das Heizen mit Heizöl bzw. mit Pellets in Cent pro Kilowattstunde (Cent/kWh) angegeben.

{GAPTXT}

Die mittlere Änderungsrate des Pelletspreises von $[[o.y1]]$ bis $[[o.y2]]$ beträgt **(1)**, und der Heizölpreis ist in diesem Zeitraum um **(2)** gestiegen.''',
      'Mittlere Änderungsrate: Preisänderung durch Anzahl der Jahre. Relative Änderung: Preisänderung durch den Anfangswert.',
      '(1) $\\frac{[[o.p2]] - [[o.p1]]}{[[o.y2]] - [[o.y1]]}$. (2) $\\frac{[[o.o2]] - [[o.o1]]}{[[o.o1]]} \\cdot 100\\,\\%$.',
      figs=tablefig(['', '[[o.y1]]', '[[o.y2]]'], [['Heizöl', '[[o.o1]]', '[[o.o2]]'], ['Pellets', '[[o.p1]]', '[[o.p2]]']]))

# ---------------------------------------------------------------- Skatepark c) (1 aus 4)
V = []
for A, T, (t1, t2) in grid([2.7, 2.5, 3, 2.2, 3.2], [1.4, 1.2, 1.6, 1.5], [(0.6, 1.2), (0.4, 1), (0.2, 0.8), (0.5, 1.1), (0.3, 0.9)], n=300):
    if t2 > T:
        continue
    s = lambda t: A * (3 * (t / T) ** 2 - 2 * (t / T) ** 3)
    vals = [(s(t2) - s(t1)) / (t2 - t1), s(t2) / t2, s(t2) - s(t1), (s(t2) + s(t1)) / 2]
    if not spread(vals):
        continue
    addmc(V, [f'$\\bar v \\approx {r(v, 2)}$ m/s' for v in vals], amp=dm(A), T=dm(T), t1=dm(t1), t2=dm(t2), sx=f'{e(A)}(3(\\frac{{x}}{{{e(T)}}})^2-2(\\frac{{x}}{{{e(T)}}})^3)', ym=math.ceil(A) + 1, Tn=T)
G.mc('skatepark-mittlere-geschwindigkeit', 'ms_skatepark-c', 'Skatepark', 1, 3, TAGS + ['mittlere-geschwindigkeit'], V, 14, 'Skatepark', C1,
     '''Der zurückgelegte Weg eines Skaters in Abhängigkeit von der Zeit wird näherungsweise durch die Funktion $s$ beschrieben (siehe Abbildung):

$s(t) = [[o.amp]] \\cdot \\left(3 \\cdot \\left(\\frac{t}{[[o.T]]}\\right)^2 - 2 \\cdot \\left(\\frac{t}{[[o.T]]}\\right)^3\\right)$ für $0 \\le t \\le [[o.T]]$ ($t$ in s, $s(t)$ in m)

Kreuzen Sie die mittlere Geschwindigkeit zwischen $t = [[o.t1]]$ s und $t = [[o.t2]]$ s an.''',
     'Mittlere Geschwindigkeit = zurückgelegter Weg im Intervall durch die dafür benötigte Zeit.',
     '$\\bar v = \\frac{s([[o.t2]]) - s([[o.t1]])}{[[o.t2]] - [[o.t1]]}$ ergibt [[o.A]].',
     figs=funcfig('S-förmig steigender Weg-Zeit-Graph, der am Ende waagrecht wird.', [('sx', 's')], ('0', 'o.Tn'), ('0', 'o.ym')), calc=True,
     mist=[('B', 'Durchschnitt ab dem Start berechnet.', 'Das Intervall beginnt erst bei $t = [[o.t1]]$ s.')])

# ---------------------------------------------------------------- Altenpflege c) (Lückentext)
V = []
for N0, p1, p2, p3, p4, p5, Y0 in grid([498086, 450000, 520000, 380000], [18.3, 15, 20], [36.1, 30, 25], [26.9, 22, 28], [15.6, 12, 14], [18, 10, 16], [1994, 1990, 1996], n=300):
    ps = [p1, p2, p3, p4, p4]
    Ns = [N0]
    for p in ps:
        Ns.append(round(Ns[-1] * (1 + p / 100)))
    span = 10
    m = (Ns[-1] - Ns[0]) / span
    gpct = ((Ns[-1] / Ns[0]) ** (1 / span) - 1) * 100
    addgap(V, ['der gleiche Prozentsatz sich auf einen größeren Ausgangswert bezieht', 'der gleiche Prozentsatz sich auf einen kleineren Ausgangswert bezieht',
               'die absolute Änderung immer gleich groß ist'],
           [f'um durchschnittlich rund ${r(m, 0)}$ Hausbesuche pro Jahr', f'um durchschnittlich rund ${r(gpct, 1)}\\,\\%$ pro Jahr', f'auf durchschnittlich rund ${r(m, 0)}$ Hausbesuche pro Jahr'],
           **{f'Y{i}': Y0 + 2 * i for i in range(6)}, **{f'N{i}': f'{Ns[i]:,}'.replace(',', '\\,') for i in range(6)}, **{f'P{i}': dm(ps[i - 1]) for i in range(1, 6)},
           Nl=Ns[-1], Nf=Ns[0])
G.gap('altenpflege-hausbesuche-aenderungen-deuten', 'ms_altenpflege-c', 'Altenpflege', 2, 4, TAGS + ['absolute-aenderung', 'relative-aenderung', 'interpretation'], V, 14, 'Altenpflege', C1,
      f'''Die Tabelle zeigt die Anzahl der Hausbesuche pro Jahr durch mobile Dienste in der Altenpflege sowie den prozentuellen Anstieg jeweils im Vergleich zur Anzahl 2 Jahre davor. In den letzten beiden Zwei-Jahres-Abschnitten war der prozentuelle Anstieg gleich groß.

{GAPTXT}

Die absolute Änderung ist im letzten Abschnitt größer als im vorletzten, weil **(1)**. Die Berechnung $\\frac{{[[o.N5]] - [[o.N0]]}}{{[[o.Y5]] - [[o.Y0]]}}$ zeigt, dass die Anzahl der Hausbesuche pro Jahr von $[[o.Y0]]$ bis $[[o.Y5]]$ **(2)** zugenommen hat.''',
      'Gleicher Prozentsatz von einer größeren Zahl ergibt eine größere absolute Zunahme. Der Bruch ist eine mittlere Änderungsrate (Einheit: Hausbesuche pro Jahr, pro Jahr).',
      '(1) $[[o.P5]]\\,\\%$ von einem größeren Wert sind mehr Hausbesuche. (2) Der Differenzenquotient ist die durchschnittliche absolute Zunahme pro Jahr – keine Prozentangabe.',
      figs=tablefig(['Jahr', 'Hausbesuche pro Jahr', 'prozentueller Anstieg'],
                    [['[[o.Y0]]', '[[o.N0]]', '']] + [[f'[[o.Y{i}]]', f'[[o.N{i}]]', f'[[o.P{i}]] %'] for i in range(1, 6)]))

# ---------------------------------------------------------------- Tomaten a) (1 aus 4)
V = []
for y1, y2, y3, h1, h2, h3 in grid([2002, 2000, 2004], [2005, 2006, 2008], [2014, 2015, 2018, 2012], [29.9, 27.5, 31.2], [35.3, 33.8, 37.1], [57.3, 52.6, 60.4, 49.8], n=400):
    q1 = (h2 - h1) / (y2 - y1)
    q2 = (h3 - h2) / (y3 - y2)
    if abs(q1 - q2) < 0.15:
        continue
    q1w = (h2 - h1) / (y2 - y1 + 1)
    addmc(V, [f'$\\frac{{{dm(h2)} - {dm(h1)}}}{{{y2 - y1}}} \\approx {r(q1, 2)}$ und $\\frac{{{dm(h3)} - {dm(h2)}}}{{{y3 - y2}}} \\approx {r(q2, 2)}$ sind verschieden.',
              f'$\\frac{{{dm(h2)} - {dm(h1)}}}{{{y2 - y1}}} \\approx {r(q1, 2)}$ und $\\frac{{{dm(h3)} - {dm(h1)}}}{{{y3 - y1}}} \\approx {r((h3 - h1) / (y3 - y1), 2)}$ sind verschieden.',
              f'${dm(h2)} - {dm(h1)} \\approx {r(h2 - h1, 1)}$ und ${dm(h3)} - {dm(h2)} \\approx {r(h3 - h2, 1)}$ sind verschieden.',
              f'$\\frac{{{dm(h2)}}}{{{dm(h1)}}} \\approx {r(h2 / h1, 3)}$ und $\\frac{{{dm(h3)}}}{{{dm(h2)}}} \\approx {r(h3 / h2, 3)}$ sind verschieden.'],
          y1=y1, y2=y2, y3=y3, h1=dm(h1), h2=dm(h2), h3=dm(h3))
G.mc('tomaten-erntemenge-nicht-linear', 'ms_tomaten-a', 'Tomaten', 2, 3, TAGS + ['differenzenquotient', 'lineare-funktion'], V, 15, 'Tomaten', C1,
     '''Die Erntemenge an Tomaten in Österreich betrug $[[o.h1]]$ Kilotonnen im Jahr $[[o.y1]]$, $[[o.h2]]$ Kilotonnen im Jahr $[[o.y2]]$ und $[[o.h3]]$ Kilotonnen im Jahr $[[o.y3]]$.

Kreuzen Sie die Begründung an, die mithilfe von Differenzenquotienten zeigt, dass zwischen der Zeit und der Erntemenge **kein linearer** Zusammenhang besteht.''',
     'Bei einem linearen Zusammenhang ist der Differenzenquotient für **aufeinanderfolgende** (eigentlich: beliebige) Intervalle gleich. Achten Sie auf die richtigen Zeitdifferenzen.',
     'Zwei Differenzenquotienten über verschiedene Intervalle müssten bei Linearität gleich sein; sie sind es nicht: [[o.A]]. (Auch der Vergleich mit $[ [[o.y1]];\\ [[o.y3]] ]$ wäre zulässig, wenn er verschieden ausfiele – Absolutänderungen über verschieden lange Intervalle oder Quotienten der Erntemengen beweisen dagegen nichts.)',
     mist=[('C', 'Absolute Änderungen über verschieden lange Intervalle verglichen.', 'Bei verschieden langen Zeiträumen müssen die Änderungen durch die Zeitdifferenz dividiert werden.')])

# ---------------------------------------------------------------- Skatepark (2) c) (Lückentext)
V = []
for A, T, (t1, t2) in grid([2.7, 2.5, 3, 2.2, 3.2, 2.8], [1.4, 1.2, 1.6, 1.5], [(0.6, 1.2), (0.4, 1), (0.2, 0.8), (0.5, 1.1), (0.3, 0.9), (0.7, 1.3)], n=300):
    if t2 > T:
        continue
    s = lambda t: A * (3 * (t / T) ** 2 - 2 * (t / T) ** 3)
    vb = (s(t2) - s(t1)) / (t2 - t1)
    v0 = s(t1) / t1
    cmp_ = 'größer' if vb > v0 else 'kleiner'
    ncmp = 'kleiner' if vb > v0 else 'größer'
    if abs(vb - v0) < 0.1:
        continue
    addgap(V, [f'rund ${r(vb, 2)}$ m/s', f'rund ${r(s(t2) - s(t1), 2)}$ m/s', f'rund ${r(s(t2) / t2, 2)}$ m/s'],
           [f'{cmp_} als im Zeitintervall $[0;\\ {dm(t1)}]$', f'{ncmp} als im Zeitintervall $[0;\\ {dm(t1)}]$', f'gleich groß wie im Zeitintervall $[0;\\ {dm(t1)}]$'],
           A=dm(A), T=dm(T), t1=dm(t1), t2=dm(t2), sx=f'{e(A)}(3(\\frac{{x}}{{{e(T)}}})^2-2(\\frac{{x}}{{{e(T)}}})^3)', ym=math.ceil(A) + 1, Tn=T)
G.gap('skatepark-mittlere-geschwindigkeit-vergleich', 'ms_skatepark2-c', 'Skatepark (2)', 2, 3, TAGS + ['mittlere-geschwindigkeit'], V, 15, 'Skatepark (2)', C1,
      f'''Der zurückgelegte Weg eines Skaters wird näherungsweise durch

$s(t) = [[o.A]] \\cdot \\left(3 \\cdot \\left(\\frac{{t}}{{[[o.T]]}}\\right)^2 - 2 \\cdot \\left(\\frac{{t}}{{[[o.T]]}}\\right)^3\\right)$ für $0 \\le t \\le [[o.T]]$

beschrieben ($t$ in s, $s(t)$ in m; siehe Abbildung).

{GAPTXT}

Die mittlere Geschwindigkeit zwischen $t = [[o.t1]]$ s und $t = [[o.t2]]$ s beträgt **(1)** und ist damit **(2)**.''',
      'Mittlere Geschwindigkeit $= \\frac{\\Delta s}{\\Delta t}$. Für $[0;\\ t_1]$ ist das $\\frac{s(t_1)}{t_1}$.',
      '(1) $\\frac{s([[o.t2]]) - s([[o.t1]])}{[[o.t2]] - [[o.t1]]}$. (2) Mit $\\frac{s([[o.t1]]) - s(0)}{[[o.t1]]}$ vergleichen.',
      figs=funcfig('S-förmig steigender Weg-Zeit-Graph.', [('sx', 's')], ('0', 'o.Tn'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Größe von Mädchen b) (Lückentext)
BASE = [51.5, 74.0, 85.4, 95.4, 102.8, 109.5, 115.3]
V = []
for dl, k, j in grid([0, -0.8, 0.6, 1.1, -1.4], [2, 3, 4, 5], [1.0, 1.01, 0.99, 1.02], n=300):
    H = [round(b * j + dl * i / 3, 1) for i, b in enumerate(BASE)]
    abs_ = H[k] - H[k - 1]
    addgap(V, [f'rund ${r(abs_, 1)}$ cm', f'rund ${r(H[k + 1] - H[k], 1)}$ cm', f'rund ${r(abs_ / H[k - 1] * 100, 1)}$ cm'],
           [f'die relative Zunahme der Körpergröße im {k + 2}. Lebensjahr', f'die absolute Zunahme der Körpergröße im {k + 2}. Lebensjahr', f'die relative Zunahme der Körpergröße im {k + 1}. Lebensjahr'],
           **{f'H{i}': dm(H[i]) for i in range(7)}, k=k, kk=k + 1, a=dm(H[k + 1]), b=dm(H[k]))
G.gap('maedchen-koerpergroesse-zuwachs', 'ms_maedchen-groesse-b', 'Größe von Mädchen', 1, 3, TAGS + ['absolute-aenderung', 'relative-aenderung'], V, 16, 'Größe von Mädchen', C1,
      f'''Die Tabelle gibt an, wie groß Mädchen eines bestimmten Alters durchschnittlich sind.

{GAPTXT}

Der absolute Größenzuwachs im $[[o.kk]]$. Lebensjahr beträgt **(1)**, und mit $\\frac{{[[o.a]] - [[o.b]]}}{{[[o.b]]}}$ wird **(2)** berechnet.''',
      'Das $n$. Lebensjahr reicht vom Alter $n - 1$ bis zum Alter $n$. Ein Bruch „Differenz durch Anfangswert“ ist eine relative Änderung.',
      '(1) Das $[[o.kk]]$. Lebensjahr reicht vom Alter $[[o.k]] - 1$ bis $[[o.k]]$: Differenz der beiden Tabellenwerte. (2) Der Bruch ist die relative Änderung vom Alter $[[o.k]]$ bis $[[o.k]] + 1$.',
      figs=tablefig(['Alter (in Jahren)', 'durchschnittliche Körpergröße (in cm)'], [[str(i), f'[[o.H{i}]]'] for i in range(7)]))

# ---------------------------------------------------------------- Wachstum von Holzbeständen c) (1 aus 4)
V = []
for H1, H2, t1, t2 in grid([120, 150, 180, 200, 95], [138, 171, 210, 165, 240, 112], [2000, 2005, 2010], [2015, 2020, 2022], n=300):
    vals = [(H2 - H1) / H1, (H2 - H1) / H2, H2 / H1, (H2 - H1) / (t2 - t1)]
    if not spread(vals):
        continue
    addmc(V, [f'$r \\approx {r(vals[0], 4)}$', f'$r \\approx {r(vals[1], 4)}$', f'$r \\approx {r(vals[2], 4)}$', f'$r \\approx {r(vals[3], 4)}$'], H1=H1, H2=H2, t1=t1, t2=t2)
G.mc('holzbestand-relative-aenderung', 'ms_holzbestaende-c', 'Wachstum von Holzbeständen', 1, 2, TAGS + ['relative-aenderung'], V, 17, 'Wachstum von Holzbeständen', C1,
     '''Ein Student behauptet: „Um die relative Änderung $r$ des Holzbestandes von einem Zeitpunkt $t_1$ bis zu einem späteren Zeitpunkt $t_2$ zu berechnen, subtrahiere ich vom Holzbestand zum Zeitpunkt $t_2$ den Holzbestand zum Zeitpunkt $t_1$ und dividiere die Differenz durch den Holzbestand zum Zeitpunkt $t_1$.“

Im Jahr $[[o.t1]]$ betrug der Holzbestand eines Waldes $[[o.H1]]$ Tausend Festmeter, im Jahr $[[o.t2]]$ $[[o.H2]]$ Tausend Festmeter. Kreuzen Sie den Wert an, den der Student nach seiner Anleitung erhält.''',
     'Übersetzen Sie die Anleitung: $r = \\frac{H(t_2) - H(t_1)}{H(t_1)}$.',
     '$r = \\frac{[[o.H2]] - [[o.H1]]}{[[o.H1]]}$ ergibt [[o.A]].',
     mist=[('B', 'Durch den Endwert dividiert.', 'Laut Anleitung wird durch den Holzbestand zum (früheren) Zeitpunkt $t_1$ dividiert.')])

# ---------------------------------------------------------------- Tagestemperatur b) (Lückentext)


def cubicfit(xs, ys):
    M = [[sum(x ** (i + j) for x in xs) for j in range(4)] for i in range(4)]
    b = [sum(y * x ** i for x, y in zip(xs, ys)) for i in range(4)]
    n = 4
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(M[i][c]))
        M[c], M[p] = M[p], M[c]
        b[c], b[p] = b[p], b[c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            for j in range(c, n):
                M[i][j] -= f * M[c][j]
            b[i] -= f * b[c]
    x = [0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (b[i] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


TT = [2, 5, 8, 11, 14, 17, 20, 23]
BT = [5.4, 4.3, 8.3, 12.2, 15.3, 14.0, 9.1, 7.2]
V = []
for sh, sc, (a1, a2) in grid([0, -1.5, 2, 1, -2.5, 3], [1, 1.1, 0.9, 1.2, 0.8, 1.15], [(6, 12), (8, 14), (4, 10), (10, 16), (6, 10), (12, 18), (5, 11), (9, 13)], n=400):
    ys = [round(sh + sc * y, 1) for y in BT]
    c0, c1, c2, c3 = cubicfit(TT, ys)
    co = [round(c3, 4), round(c2, 4), round(c1, 4), round(c0, 4)]
    f = lambda t: co[0] * t ** 3 + co[1] * t ** 2 + co[2] * t + co[3]
    dq = (f(a2) - f(a1)) / (a2 - a1)
    if abs(dq) < 0.1:
        continue
    addgap(V, [f'rund ${r(dq, 2)}$ °C/h', f'rund ${r(f(a2) - f(a1), 2)}$ °C/h', f'rund ${r((f(a2) - f(a1)) / a2, 2)}$ °C/h'],
           [f'die Temperatur zwischen {a1} Uhr und {a2} Uhr im Mittel pro Stunde {"steigt" if dq > 0 else "sinkt"}',
            f'die Temperatur um {a2} Uhr pro Stunde {"steigt" if dq > 0 else "sinkt"}', f'die mittlere Temperatur zwischen {a1} Uhr und {a2} Uhr angibt'],
           **{f'f{i}': dm(y) for i, y in enumerate(ys)}, a1=a1, a2=a2)
G.gap('tagestemperatur-regression-differenzenquotient', 'ms_tagestemperatur-b', 'Tagestemperatur', 2, 5, TAGS + ['regression', 'differenzenquotient'], V, 17, 'Tagestemperatur', C1,
      f'''An einem Tag im Oktober wurde ein Temperaturverlauf gemessen ($t$ … Zeit nach Mitternacht in Stunden, $f(t)$ … Temperatur in °C; siehe Tabelle). Er wird durch eine Polynomfunktion 3. Grades $f$ angenähert, die mithilfe der Regressionsrechnung ermittelt wird (Koeffizienten auf 4 Nachkommastellen gerundet).

{GAPTXT}

Der Differenzenquotient von $f$ im Intervall $[[[o.a1]];\\ [[o.a2]]]$ beträgt **(1)**; er gibt an, um wie viel **(2)**.'''.replace('$[[[o.a1]];', '$\\left[ [[o.a1]];').replace('[[o.a2]]]$ beträgt', '[[o.a2]] \\right]$ beträgt'),
      'Kubische Regression mit Technologie durchführen, dann $\\frac{f(b) - f(a)}{b - a}$ berechnen.',
      'Mit der Regressionsfunktion $f$: $\\frac{f([[o.a2]]) - f([[o.a1]])}{[[o.a2]] - [[o.a1]]}$. Ein Differenzenquotient ist eine mittlere Änderungsrate (°C pro Stunde) im Intervall.',
      figs=tablefig(['t'] + [str(t) for t in TT], [['f(t)'] + [f'[[o.f{i}]]' for i in range(8)]]), calc=True)

# ---------------------------------------------------------------- Hallenbad b) (Lückentext)
V = []
for W3, W7 in grid([48, 52, 60, 45, 55, 40], [112, 120, 130, 105, 98, 140], n=300):
    vals1 = [W7 / W3 - 1, W7 / W3, 1 - W3 / W7]
    addgap(V, [f'rund ${r(vals1[0] * 100, 1)}\\,\\%$', f'rund ${r(vals1[1] * 100, 1)}\\,\\%$', f'rund ${r(vals1[2] * 100, 1)}\\,\\%$'],
           [f'${W7 - W3}$ cm', f'${r((W7 - W3) / 4, 2)}$ cm', f'${r(W7 / W3, 3)}$ cm'], W3=W3, W7=W7)
G.gap('hallenbad-wasserstand-relative-absolute-aenderung', 'ms_hallenbad-b', 'Hallenbad', 1, 3, TAGS + ['relative-aenderung', 'absolute-aenderung'], V, 17, 'Hallenbad', C1,
      f'''Ein leeres Schwimmbecken wird mit Wasser befüllt. Der Wasserstand nach 3 Stunden beträgt $W_3 = [[o.W3]]$ cm, nach 7 Stunden $W_7 = [[o.W7]]$ cm.

{GAPTXT}

Die relative Änderung des Wasserstands im Zeitintervall $[3\\text{{ h}};\\ 7\\text{{ h}}]$ beträgt **(1)**, die absolute Änderung **(2)**.''',
      'Relative Änderung: $\\frac{W_7 - W_3}{W_3} = \\frac{W_7}{W_3} - 1$. Absolute Änderung: $W_7 - W_3$.',
      '(1) $\\frac{[[o.W7]]}{[[o.W3]]} - 1$ als Prozentsatz. (2) $[[o.W7]] - [[o.W3]]$ in cm (die Division durch $4$ ergäbe die mittlere Änderungsrate in cm/h).')

# ---------------------------------------------------------------- Hunde in Österreich c) (Lückentext)
V = []
for s, m3, m7, m12, A, B in grid([3, 2.5, 3.5, 2], [10, 9, 11, 8], [20, 19, 21], [24, 23.5, 24.5], [25, 26], [24.7, 24.2, 25.1], n=400):
    m2 = m3 - s
    if m2 <= 0:
        continue
    pct = s / m2 * 100
    k = -LN((A - m7) / B) / 7
    dev = A - B * EX(-k * 12) - m12
    if abs(dev) < 0.05:
        continue
    addgap(V, [f'rund ${r(pct, 1)}\\,\\%$', f'rund ${r(s / m3 * 100, 1)}\\,\\%$', f'rund ${r(m3 / m2 * 100, 1)}\\,\\%$'],
           [f'rund ${r(abs(dev), 2)}$ kg', f'rund ${r(abs(A - m12), 2)}$ kg', f'rund ${r(abs(A - B * EX(-k * 7) - m7 + dev * 2), 2)}$ kg'],
           s=dm(s), m3=m3, m4=dm(m3 + s), m5=dm(m3 + 2 * s), m7=m7, m12=dm(m12), A=A, B=dm(B))
G.gap('labrador-masse-linear-und-beschraenkt', 'ms_hunde-c', 'Hunde in Österreich', 2, 5, TAGS + ['relative-aenderung', 'beschraenktes-wachstum'], V, 18, 'Hunde in Österreich', C1,
      f'''Die minimale Masse von Labradorhündinnen beträgt im Alter von 3, 4 bzw. 5 Monaten $[[o.m3]]$ kg, $[[o.m4]]$ kg bzw. $[[o.m5]]$ kg, im Alter von 7 Monaten $[[o.m7]]$ kg und im Alter von 12 Monaten $[[o.m12]]$ kg. Im Alter von 1 bis 5 Monaten wird eine lineare Entwicklung angenommen.

Für das Alter von 7 bis 15 Monaten wird die minimale Masse durch $m(t) = [[o.A]] - [[o.B]] \\cdot e^{{-k \\cdot t}}$ modelliert ($t$ in Monaten, $m(t)$ in kg, $k > 0$). Für 7 Monate stimmt $m$ mit dem Tabellenwert überein.

{GAPTXT}

Von 2 bis 3 Monaten nimmt die minimale Masse um **(1)** zu, und für 12 Monate weicht der Modellwert um **(2)** vom Tabellenwert ab.''',
      'Linear: pro Monat gleiche Zunahme – daraus die Masse mit 2 Monaten. Für $k$: $m(7) = [[o.m7]]$ lösen, dann $m(12)$ mit dem Tabellenwert vergleichen.',
      '(1) Masse mit 2 Monaten: $[[o.m3]] - [[o.s]]$; relative Zunahme $\\frac{[[o.s]]}{[[o.m3]] - [[o.s]]}$. (2) Aus $[[o.A]] - [[o.B]] \\cdot e^{-7k} = [[o.m7]]$ folgt $k$; dann $|m(12) - [[o.m12]]|$.', calc=True)

# ---------------------------------------------------------------- Flugreisen a) (Lückentext)
V = []
for Sz, I, D in grid([54, 48, 60, 45, 52], [147, 132, 155, 120, 140], [85, 90, 95, 80], n=300):
    addgap(V, [f'rund ${r((I / Sz - 1) * 100, 1)}\\,\\%$', f'rund ${r(I / Sz * 100, 1)}\\,\\%$', f'rund ${r((1 - Sz / I) * 100, 1)}\\,\\%$'],
           [f'$G = 6 \\cdot D - K - {Sz} - L - W - {I}$', f'$G = D - \\frac{{K + {Sz} + L + W + {I}}}{{6}}$', f'$G = 6 \\cdot D + K + {Sz} + L + W + {I}$'], Sz=Sz, I=I)
G.gap('flugreisen-parkgebuehren-prozent-mittelwert', 'ms_flugreisen-a-am', 'Flugreisen', 1, 3, TAGS + ['relative-aenderung', 'mittelwert'], V, 19, 'Flugreisen', C1,
      f'''Die Parkgebühren pro Woche in der Nähe von sechs Flughäfen sind in der Tabelle angegeben (in Euro). Das arithmetische Mittel dieser 6 Parkgebühren beträgt $D$ (in Euro).

{GAPTXT}

Die Parkgebühren in Innsbruck waren um **(1)** höher als in Salzburg, und für die Parkgebühren in Graz gilt **(2)**.''',
      'Prozentueller Unterschied bezogen auf Salzburg (Grundwert). Mittelwert: Summe aller sechs Werte durch $6$.',
      '(1) $\\frac{[[o.I]] - [[o.Sz]]}{[[o.Sz]]} \\cdot 100\\,\\%$. (2) Aus $D = \\frac{K + [[o.Sz]] + L + G + W + [[o.I]]}{6}$ folgt $G = 6D - K - [[o.Sz]] - L - W - [[o.I]]$.',
      figs=tablefig(['Flughafen', 'Parkgebühren pro Woche in Euro'], [['Klagenfurt', 'K'], ['Salzburg', '[[o.Sz]]'], ['Linz', 'L'], ['Graz', 'G'], ['Wien-Schwechat', 'W'], ['Innsbruck', '[[o.I]]']]))
