"""SRDP Differentialrechnung, S. 36–43."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Differentialrechnung'
G = Gen(S, fmt='BHS_TEIL_A', grade=11, seed=5555)
bc.init(G)
C1, C2 = ['A4 1.1'], ['A4 1.2']
TAGS = ['differentialrechnung']
LN = math.log


def e(x, d=6):
    return f'{round(x, d):g}'


def solve(f, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(lo) < 0) == (f(m) < 0) else (lo, m)
    return (lo + hi) / 2


# ---------------------------------------------------------------- Kühe auf der Weide c) (Lückentext)
V = []
for a, b, c, d, H, tq in grid([0.0024, 0.002, 0.0028, 0.0022], [0.19, 0.2, 0.18, 0.21], [5.73, 5.5, 6, 5.8], [73, 70, 75], [110, 115, 120, 105], [10, 12, 14], n=400):
    if b <= 72 * a:
        continue
    h = lambda t: a * t ** 3 - b * t ** 2 + c * t + d
    if not h(1) < H < h(24):
        continue
    tH = solve(lambda t: h(t) - H, 1, 24)
    dq = 3 * a * tq ** 2 - 2 * b * tq + c
    addgap(V, [f'rund ${r(tH, 1)}$ Monaten', f'rund ${r(tH * 1.2, 1)}$ Monaten', f'rund ${r(H / 10, 1)}$ Monaten'],
           [f'im Alter von ${tq}$ Monaten um rund ${r(dq, 1)}$ cm pro Monat zunimmt', f'im Alter von ${tq}$ Monaten rund ${r(dq, 1)}$ cm beträgt',
            f'in den ersten ${tq}$ Monaten durchschnittlich um rund ${r(dq, 1)}$ cm pro Monat zunimmt'],
           a=dm(a), b=dm(b), c=dm(c), d=d, H=H, tq=tq, dq=dm(round(dq, 1)))
G.gap('kuehe-widerristhoehe-alter-aenderungsrate', 'ms_kuehe-weide-c', 'Kühe auf der Weide', 2, 4, TAGS + ['ableitung', 'interpretation'], V, 36, 'Kühe auf der Weide', C1,
      f'''Die Widerristhöhe einer Rinderrasse wird in Abhängigkeit vom Alter modellhaft durch die Funktion $h$ beschrieben:

$h(t) = [[o.a]] \\cdot t^3 - [[o.b]] \\cdot t^2 + [[o.c]] \\cdot t + [[o.d]]$ mit $1 \\le t \\le 24$ ($t$ … Alter in Monaten, $h(t)$ … Widerristhöhe in cm)

Es gilt $h\'([[o.tq]]) \\approx [[o.dq]]$.

{GAPTXT}

Eine Widerristhöhe von $[[o.H]]$ cm wird im Alter von **(1)** erreicht, und der Wert $[[o.dq]]$ bedeutet, dass die Widerristhöhe **(2)**.''',
      'Für (1) die Gleichung $h(t) = [[o.H]]$ mit Technologie lösen. $h\'$ ist eine momentane Änderungsrate (Einheit cm pro Monat).',
      '$h(t) = [[o.H]]$ liefert das Alter; $h\'([[o.tq]])$ ist die momentane Wachstumsgeschwindigkeit im Alter von $[[o.tq]]$ Monaten.', calc=True)

# ---------------------------------------------------------------- Pflanzenwachstum a) (Zuordnung 2 zu 4)
V = []
for names, H, T in grid(list(itertools.permutations(['f', 'g', 'h', 'p'])), [3, 4, 5, 6, 7, 8], [10, 12, 14, 15, 16, 20, 25], n=400):
    conc, lin, sig, conv = names
    V.append({'l1': 'Im Zeitintervall $[0;\\ [[T]]]$ ist die 1. Ableitung streng monoton steigend.'.replace('[[T]]', str(T)),
              'l2': 'Im Zeitintervall $[0;\\ [[T]]]$ ist die 2. Ableitung immer negativ.'.replace('[[T]]', str(T)),
              'r1': f'${conv}$', 'r2': f'${conc}$', 'r3': f'${lin}$', 'r4': f'${sig}$',
              'fc': f'{H}\\sqrt{{\\frac{{x}}{{{T}}}}}', 'fl': f'{e(H / T)}x', 'fs': f'{H}\\cdot(3\\cdot(\\frac{{x}}{{{T}}})^2-2\\cdot(\\frac{{x}}{{{T}}})^3)',
              'fv': f'{H}\\cdot(\\frac{{x}}{{{T}}})^2', 'nc': conc, 'nl': lin, 'ns': sig, 'nv': conv, 'H': H, 'T': T, 'rate': dm(round(H / T, 3))})
figs = '''    figures:
      - kind: function
        functions:
          - { expr: '[[o.fc]]', label: '[[o.nc]]' }
          - { expr: '[[o.fl]]', label: '[[o.nl]]', dashed: true }
          - { expr: '[[o.fs]]', label: '[[o.ns]]' }
          - { expr: '[[o.fv]]', label: '[[o.nv]]', dashed: true }
        xRange: [0, { calc: 'o.T' }]
        yRange: [0, { calc: 'o.H + 1' }]
        description: 'Vier steigende Graphen, die alle bei 0 beginnen und zur Zeit T gleich hoch enden: einer negativ gekrümmt, einer linear, einer S-förmig, einer positiv gekrümmt.'
'''
G.match('pflanzenwachstum-ableitungen-zuordnen', 'ms_pflanzenwachstum-a', 'Pflanzenwachstum', 2, 3, TAGS + ['kruemmung', 'graph'], V, 37, 'Pflanzenwachstum', C2,
        '''Die Höhe von vier Pflanzen wurde über $[[o.T]]$ Tage beobachtet und wird durch die Funktionen $f$, $g$, $h$ und $p$ beschrieben ($t$ … Zeit in Tagen, Höhe in cm). Zur Zeit $t = [[o.T]]$ sind alle vier Pflanzen $[[o.H]]$ cm hoch, die mittlere Änderungsrate im Intervall $[0;\\ [[o.T]]]$ beträgt also bei allen $[[o.rate]]$ cm pro Tag.

Ordnen Sie den beiden Aussagen jeweils die entsprechende Funktion zu.''',
        'Steigende 1. Ableitung bedeutet: Der Graph wird immer steiler (positiv gekrümmt). Negative 2. Ableitung bedeutet: negativ gekrümmt.',
        'Positiv gekrümmt im ganzen Intervall ist $[[o.nv]]$, negativ gekrümmt im ganzen Intervall ist $[[o.nc]]$. Die Gerade hat $f\'\' = 0$, der S-förmige Graph wechselt die Krümmung.',
        nl=2, nr=4, figs=figs, calc=False)

# ---------------------------------------------------------------- Ressourcen b) (Lückentext)
V = []
for y0, y1, T in grid([22, 20, 25, 18, 24], [70, 60, 80, 65, 75], [40, 30, 50, 35], n=300):
    q = (y1 / y0) ** (1 / T)
    m = (y1 - y0) / T
    ts = LN(m / (y0 * LN(q))) / LN(q)
    addgap(V, [f'genau einer Stelle ($t \\approx {r(ts, 1)}$)', f'genau einer Stelle ($t = {r(T / 2, 1)}$)', f'genau zwei Stellen ($t = 0$ und $t = {T}$)'],
           ['$g\'(t) = h\'(t)$', '$g(t) = h(t) = 0$', '$g\'\'(t) = h\'\'(t)$'],
           y0=y0, y1=y1, T=T, gx=f'{y0}+{e(m)}x', hx=f'{y0}\\cdot{e(q)}^x', ym=y1 + 10, Y1=1970 + T)
G.gap('ressourcen-gleiche-steigung-linear-exponentiell', 'ms_ressourcen-b', 'Ressourcen', 2, 4, TAGS + ['ableitung', 'exponentialfunktion'], V, 38, 'Ressourcen', C2,
      f'''Der jährliche globale Rohstoffverbrauch wird ab 1970 durch die lineare Funktion $g$ oder durch die Exponentialfunktion $h$ modelliert ($t$ in Jahren ab 1970, Verbrauch in Milliarden Tonnen). Beide Graphen verlaufen durch $(0 \\mid [[o.y0]])$ und $([[o.T]] \\mid [[o.y1]])$ (siehe Abbildung).

{GAPTXT}

Für **(1)** im Intervall $[0;\\ [[o.T]]]$ gilt **(2)**.''',
      'Die Steigung von $g$ ist konstant, die von $h$ wächst. Wie oft können sie gleich sein?',
      'Die Steigung von $h$ nimmt streng monoton zu und ist am Anfang kleiner, am Ende größer als die konstante Steigung von $g$ – sie stimmen an genau einer Stelle überein: $g\'(t) = h\'(t)$.',
      figs=funcfig('Gerade g und Exponentialgraph h, die sich in den beiden Randpunkten schneiden; h verläuft dazwischen unterhalb von g.', [('gx', 'g'), ('hx', 'h', True)], ('0', 'o.T'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Ressourcen c) (Zuordnung 2 zu 4, Verbalbeschreibungen)
V = []
for y0, ym, ye, yh in grid([1960, 1970, 1980], [2000, 2010, 2020], [2050, 2060], [2030, 2035, 2040], n=300):
    if not y0 < ym < yh < ye:
        continue
    V.append({'l1': f'Für alle $t$ mit ${ym} < t < {ye}$ gilt $f\'\'(t) > 0$.',
              'l2': f'Für genau ein $t$ mit ${y0} < t < {ye}$ gilt $f\'(t) = 0$ und $f\'\'(t) < 0$.',
              'r1': f'Der Graph steigt; ab {ym} wird er immer steiler.',
              'r2': f'Der Graph steigt bis zu einem Hochpunkt um {yh} und fällt danach.',
              'r3': f'Der Graph steigt; um {ym} hat er einen Wendepunkt, danach wird er flacher.',
              'r4': f'Der Graph fällt zuerst bis zu einem Tiefpunkt und steigt danach bis {ye}.',
              'y0': y0, 'ye': ye})
G.match('ressourcen-ableitungsbedingungen-graphen', 'ms_ressourcen-c', 'Ressourcen', 2, 3, TAGS + ['kruemmung', 'extrempunkte'], V, 39, 'Ressourcen', C2,
        '''Die zeitliche Entwicklung des jährlichen globalen Rohstoffverbrauchs von $[[o.y0]]$ bis $[[o.ye]]$ kann durch verschiedene Polynomfunktionen $f$ modelliert werden.

Ordnen Sie den beiden Aussagen jeweils die passende Beschreibung des Graphen von $f$ zu.''',
        '$f\'\' > 0$: positiv gekrümmt (immer steiler steigend). $f\' = 0$ und $f\'\' < 0$: Hochpunkt.',
        'Positive Krümmung im ganzen Bereich passt zum immer steiler steigenden Graphen; genau ein Hochpunkt passt zum Graphen mit Maximum.', nl=2, nr=4, calc=False)

# ---------------------------------------------------------------- Speerwurf c) (Zuordnung 2 zu 4)
V = []
for a, b, c in grid([4.9, 4.5, 5, 4.8], [10, 12, 14, 15, 9, 11], [1.8, 2, 1.5, 2.2], n=300):
    t1 = b / (2 * a)
    V.append({'l1': 'Die momentane Änderungsrate von $h$ zur Zeit $t$ ist negativ für',
              'l2': 'Die momentane Änderungsrate von $h$ zur Zeit $t$ ist null für',
              'r1': f'$t > {r(t1, 2)}$', 'r2': f'$t = {r(t1, 2)}$', 'r3': f'$t < {r(t1, 2)}$', 'r4': '$t = 0$',
              'a': dm(a), 'b': dm(b), 'c': dm(c), 'hx': f'-{e(a)}x^2+{e(b)}x+{e(c)}', 'xm': r(2 * t1 + 0.4, 1).replace('{,}', '.'), 'ym': math.ceil(c + b * b / (4 * a) + 1)})
G.match('speerwurf-momentane-aenderungsrate', 'ms_speerwurf-c', 'Speerwurf', 1, 3, TAGS + ['momentane-aenderungsrate', 'quadratische-funktion'], V, 40, 'Speerwurf', C1,
        '''Die quadratische Funktion $h$ mit $h(t) = -[[o.a]] \\cdot t^2 + [[o.b]] \\cdot t + [[o.c]]$ beschreibt die Höhe der Speerspitze während eines Wurfes ($t$ … Zeit in s, $h(t)$ … Höhe in m).

Ordnen Sie den beiden Satzanfängen jeweils eine Fortsetzung zu, sodass zutreffende Aussagen entstehen.''',
        'Die momentane Änderungsrate ist $h\'(t) = -2 \\cdot [[o.a]] \\cdot t + [[o.b]]$. Wo ist sie null, wo negativ?',
        '$h\'(t) = 0$ am Scheitel $t = \\frac{[[o.b]]}{2 \\cdot [[o.a]]}$; danach fällt die Höhe, also ist $h\'(t) < 0$.', nl=2, nr=4, calc=True,
        figs='')

# ---------------------------------------------------------------- Holzfeuchte und Holztrocknung c) (Lückentext)
V = []
for x1, y1, x2, y2 in grid([45, 40, 50, 35], [7.8, 7.2, 8.4, 6.6, 7.5], [55, 60, 65], [9.4, 10.2, 9.8, 10.6], n=300):
    k = (y2 - y1) / (x2 - x1)
    d = y1 - k * x1
    if k <= 0:
        continue
    addgap(V, [f'$f(x) = {r(k, 3)} \\cdot x {"+" if d >= 0 else "-"} {r(abs(d), 2)}$', f'$f(x) = {r(1 / k, 3)} \\cdot x {"+" if y1 - x1 / k >= 0 else "-"} {r(abs(y1 - x1 / k), 2)}$',
               f'$f(x) = {r(k, 3)} \\cdot x + {r(y1, 2)}$'],
           ['nimmt der Wassergehalt dort pro Prozentpunkt Luftfeuchtigkeit um rund $1$ Prozentpunkt zu',
            'beträgt der Wassergehalt dort $1\\,\\%$',
            'ist der Wassergehalt dort gleich groß wie die Luftfeuchtigkeit'],
           x1=x1, y1=dm(y1), x2=x2, y2=dm(y2))
G.gap('holzfeuchte-lineares-modell-ableitung-deuten', 'ms_holzfeuchte-c', 'Holzfeuchte und Holztrocknung', 2, 3, TAGS + ['lineare-funktion', 'ableitung'], V, 41, 'Holzfeuchte und Holztrocknung', C1,
      f'''Der Zusammenhang zwischen der relativen Luftfeuchtigkeit $x$ (in %) und dem Wassergehalt $w(x)$ (in %) einer Holzsorte wird durch die Funktion $w$ beschrieben. Im Intervall $[[[o.x1]];\\ [[o.x2]]]$ soll er mithilfe der Punkte $A = ([[o.x1]] \\mid [[o.y1]])$ und $B = ([[o.x2]] \\mid [[o.y2]])$ durch eine lineare Funktion $f$ modelliert werden. An einer Stelle $x_0$ gilt $w\'(x_0) = 1$.

{GAPTXT}

Die lineare Funktion lautet **(1)**, und an der Stelle $x_0$ **(2)**.'''.replace('[[[o.x1]];', '\\left[ [[o.x1]];').replace('[[o.x2]]]$ soll', '[[o.x2]] \\right]$ soll'),
      'Steigung $k = \\frac{y_B - y_A}{x_B - x_A}$, dann $d$ durch Einsetzen von $A$. $w\'(x_0)$ ist eine momentane Änderungsrate (Prozentpunkte Wassergehalt pro Prozentpunkt Luftfeuchtigkeit).',
      '$k = \\frac{[[o.y2]] - [[o.y1]]}{[[o.x2]] - [[o.x1]]}$ und $d = [[o.y1]] - k \\cdot [[o.x1]]$. $w\'(x_0) = 1$ heißt: lokal steigt $w$ um $1$ pro Einheit von $x$.', calc=True)

# ---------------------------------------------------------------- Trinkwasser c) (1 aus 4)
V = []
for xp, yp, xs, a in grid([2, 1.5, 2.5, 3], [12, 11, 13, 12.5], [8, 9, 10, 11, 12], [0.05, 0.04, 0.06, 0.08, 0.03], n=300):
    ys = yp + a * (xs - xp) ** 2
    opts = [f'$f(x) = -{dm(a)} \\cdot (x - {xs})^2 + {r(ys, 2)}$', f'$f(x) = {dm(a)} \\cdot (x - {xs})^2 + {r(yp - a * (xs - xp) ** 2, 2)}$',
            f'$f(x) = -{dm(a)} \\cdot (x - {dm(xp)})^2 + {dm(yp)}$', f'$f(x) = -{dm(a)} \\cdot (x + {xs})^2 + {r(yp + a * (xp + xs) ** 2, 2)}$']
    addmc(V, opts, xp=dm(xp), yp=dm(yp), xs=xs)
G.mc('trinkwasser-wasserstrahl-scheitel', 'ms_trinkwasser-c', 'Trinkwasser', 2, 3, TAGS + ['quadratische-funktion', 'hochpunkt'], V, 42, 'Trinkwasser', C2,
     '''Bei einem Trinkbrunnen tritt der Wasserstrahl im Punkt $P = ([[o.xp]] \\mid [[o.yp]])$ aus ($x$, $y$ in cm). Bis zum Auftreffen auf das Wasserbecken wird er durch den Graphen einer quadratischen Funktion $f$ beschrieben. Es gilt $f\'([[o.xs]]) = 0$ und $f\'\'([[o.xs]]) < 0$.

Kreuzen Sie die Funktionsgleichung an, die diese Bedingungen erfüllt und deren Graph durch $P$ verläuft.''',
     '$f\'([[o.xs]]) = 0$ und $f\'\'([[o.xs]]) < 0$: Hochpunkt (Scheitel) bei $x = [[o.xs]]$, nach unten offene Parabel.',
     'Scheitelform $f(x) = -a \\cdot (x - [[o.xs]])^2 + y_S$ mit $a > 0$; $y_S$ so, dass $f([[o.xp]]) = [[o.yp]]$ gilt: [[o.A]].', calc=True)

# ---------------------------------------------------------------- Kaffegetränke d) (1 aus 4)
V = []
for a, b, c in grid([0.02, 0.025, 0.018, 0.03], [0.31, 0.28, 0.35, 0.3, 0.33], [2.44, 2.3, 2.5, 2.6], n=300):
    xs = b / (2 * a)
    fm = c + b * b / (4 * a)
    addmc(V, [f'$d \\approx {r(2 * fm, 2)}$ cm', f'$d \\approx {r(fm, 2)}$ cm', f'$d \\approx {r(2 * c, 2)}$ cm', f'$d \\approx {r(2 * xs, 2)}$ cm'], a=dm(a), b=dm(b), c=dm(c))
G.mc('cappuccino-glas-maximaler-durchmesser', 'ms_kaffeegetraenke-d', 'Kaffegetränke', 2, 3, TAGS + ['extremwert', 'rotationskoerper'], V, 43, 'Kaffegetränke', C2,
     '''Die Form eines Cappuccino-Glases entsteht durch Rotation des Graphen der Funktion $f$ um die $x$-Achse (Außenwand):

$f(x) = -[[o.a]] \\cdot x^2 + [[o.b]] \\cdot x + [[o.c]]$ ($x$ und $f(x)$ in cm, $f$ beschreibt den Außenradius)

Der maximale Außendurchmesser $d$ des Glases wird am Hochpunkt von $f$ erreicht. Kreuzen Sie den zutreffenden Wert an.''',
     'Hochpunkt aus $f\'(x) = 0$; der Durchmesser ist doppelt so groß wie der Radius $f(x)$.',
     '$f\'(x) = -2 \\cdot [[o.a]] \\cdot x + [[o.b]] = 0$ liefert die Stelle des Maximums; $d = 2 \\cdot f(x_{\\max})$: [[o.A]].', calc=True)

# ---------------------------------------------------------------- San Francisco c) (Zuordnung 2 zu 4)
V = []
for L, H in grid([1280, 1000, 1100, 1200, 1400, 960], [230, 150, 180, 200, 210, 160], n=300):
    hL = L // 2
    V.append({'l1': f'Koordinatensystem 1: Ursprung am tiefsten Punkt des Seils, die $y$-Achse ist die Symmetrieachse; die Stützen stehen bei $x = \\pm {hL}$.',
              'l2': f'Koordinatensystem 2: Ursprung am Fuß der linken Stütze; die rechte Stütze steht bei $x = {L}$.',
              'r1': f'$f(-{hL}) = f({hL})$', 'r2': f'$f\'({hL}) = 0$', 'r3': f'$f\'({hL}) = {H}$', 'r4': f'$f(-{hL}) = 0$', 'L': L, 'H': H})
G.match('san-francisco-seil-koordinatensysteme', 'ms_san-francisco-c', 'San Francisco', 2, 3, TAGS + ['quadratische-funktion', 'symmetrie'], V, 43, 'San Francisco', C2,
        '''Der Verlauf der Stahlseile einer Hängebrücke zwischen zwei $[[o.H]]$ m hohen Stützen im Abstand von $[[o.L]]$ m wird durch den Graphen einer quadratischen Funktion $f$ beschrieben. Das Seil hängt symmetrisch durch und berührt in der Mitte die Fahrbahn.

Ordnen Sie den beiden Koordinatensystemen jeweils die zutreffende Aussage zu.''',
        'Wo liegt jeweils der Scheitel der Parabel? Dort ist $f\' = 0$. Liegt die Symmetrieachse auf der $y$-Achse, gilt $f(-x) = f(x)$.',
        'System 1: Symmetrie zur $y$-Achse, daher $f(-x) = f(x)$. System 2: der Scheitel liegt in der Mitte bei $x = \\frac{[[o.L]]}{2}$, dort ist $f\' = 0$.', nl=2, nr=4, calc=False)
