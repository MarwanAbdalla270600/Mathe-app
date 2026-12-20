import sys, math, itertools
sys.path.insert(0, '/private/tmp/claude-501/s/534972888724/scratchpad/gen')
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Funktionen/Exponentialfunktion'
G = Gen(S, fmt='BHS_TEIL_A', grade=10, seed=5252)
bc.init(G)
C = ['A3 1.3']
TAGS = ['exponentialfunktion']
LN = math.log


def e(x, d=6):
    return f'{round(x, d):g}'


def pc(p):
    return dm(round(1 + p / 100, 5))


# ---------------------------------------------------------------- Flugreisen a) (2 aus 5)
V = []
for N0, N1, N2, n in grid([0.14, 0.12, 0.18, 0.2], [28.95, 25.4, 31.2, 27.0], [31.73, 27.9, 34.0, 29.4], [62, 60, 58], n=300):
    b = (N1 / N0) ** (1 / n)
    est = N0 * b ** (n + 1)
    dev = 100 * abs(est - N2) / N2
    if dev >= 1 or abs(N1 * b - N2) / N2 > 0.1:
        continue
    V.append({'N0': dm(N0), 'N1': dm(N1), 'N2': dm(N2), 'y1': 1955 + n, 'y2': 1956 + n,
              'R1': f'$b \\approx {r(b, 4)}$', 'R2': f'Das Modell liefert für {1956 + n} rund ${r(est, 2)}$ Millionen; die Abweichung beträgt rund ${r(dev, 2)}\\,\\%$.',
              'R3': f'$a = {dm(N0)}$',
              'F1': f'$b \\approx {r(N1 / N0 / n, 4)}$', 'F2': f'$a = {dm(N1)}$',
              'F3': f'Das Modell liefert für {1956 + n} rund ${r(N1 + (N1 - N0) / n, 2)}$ Millionen; die Abweichung beträgt rund ${r(100 * abs(N1 + (N1 - N0) / n - N2) / N2, 2)}\\,\\%$.',
              'F4': f'$b \\approx {r((N1 / N0) ** (1 / (n + 1)), 4)}$'})
G.mc2('flugreisen-parameter-abweichung', 'ms_flugreisen-a', 'Flugreisen', 2, 4, TAGS + ['parameter', 'prozentuelle-abweichung'], V, 26, 'Flugreisen', C,
      '''Die jährliche Anzahl aller Fluggäste in Österreich ist von $[[o.N0]]$ Millionen im Jahr 1955 auf $[[o.N1]]$ Millionen im Jahr $[[o.y1]]$ gestiegen. Die Entwicklung wird durch $N(t) = a \\cdot b^t$ beschrieben ($t$ in Jahren mit $t = 0$ für 1955, $N(t)$ in Millionen Fluggästen).

Im Jahr $[[o.y2]]$ gab es tatsächlich $[[o.N2]]$ Millionen Fluggäste. Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$a = N(0)$. $b$ aus $a \\cdot b^{[[o.y1]] - 1955} = [[o.N1]]$. Relative Abweichung $= \\frac{|\\text{Modell} - \\text{Wert}|}{\\text{Wert}}$.',
      '$a = [[o.N0]]$, $b = \\left(\\frac{[[o.N1]]}{[[o.N0]]}\\right)^{1/([[o.y1]] - 1955)}$; damit Modellwert und Abweichung berechnen.', nR=3, nF=4)

# ---------------------------------------------------------------- Bienenhaltung c) (1 aus 5)
V = []
for B0, p in grid([347128, 354080, 353267, 373412, 390607], [16, 12, 20, 18, 14, 25], n=300):
    q = 1 - p / 100
    T = LN(0.5) / LN(q)
    opts = [f'$g(t) = {num(B0)} \\cdot {dm(round(q, 2))}^t$; Halbierung nach rund ${r(T, 2)}$ Jahren',
            f'$g(t) = {num(B0)} \\cdot {dm(round(1 + p / 100, 2))}^t$; Halbierung nach rund ${r(T, 2)}$ Jahren',
            f'$g(t) = {num(B0)} \\cdot {dm(round(q, 2))}^t$; Halbierung nach rund ${r(50 / p, 2)}$ Jahren',
            f'$g(t) = {num(B0)} \\cdot {dm(p)}^t$; Halbierung nach rund ${r(T, 2)}$ Jahren',
            f'$g(t) = {num(B0)} - {num(round(B0 * p / 100))} \\cdot t$; Halbierung nach rund ${r(50 / p, 2)}$ Jahren']
    V.append({'A': opts[0], 'B': opts[1], 'C': opts[2], 'D': opts[3], 'E': opts[4], 'B0': num(B0), 'p': p})
G.mc('bienenvoelker-abnahme-halbierung', 'ms_bienenhaltung-c', 'Bienenhaltung in Österreich', 2, 3, TAGS + ['abnahme', 'halbwertszeit'], V, 26, 'Bienenhaltung', C,
     '''Im Jahr 2015 gab es in Österreich $[[o.B0]]$ Bienenvölker. Ohne erneute Aufzucht durch die Imker/innen würde die Anzahl der Bienenvölker jährlich um durchschnittlich $[[o.p]]\\,\\%$ abnehmen. Diese Entwicklung wird durch die Exponentialfunktion $g$ beschrieben ($t$ … Zeit in Jahren mit $t = 0$ für 2015).

Kreuzen Sie die zutreffende Kombination aus Funktionsgleichung und Halbierungszeit an.''',
     'Abnahme um $[[o.p]]\\,\\%$: Faktor $1 - \\frac{[[o.p]]}{100}$. Halbierungszeit aus $q^T = 0{,}5$.',
     'Zutreffend: [[o.A]]', keys='ABCDE')

# ---------------------------------------------------------------- E-Bikes a) (Lückentext)
V = []
for U0, p in grid([7.68, 6.9, 8.4, 9.2, 5.6], [24.5, 18, 20, 15, 30, 22], n=300):
    q = 1 + p / 100
    addgap(V, [f'$u(t) = {dm(U0)} \\cdot {pc(p)}^t$', f'$u(t) = {dm(U0)} \\cdot {dm(p)}^t$', f'$u(t) = {dm(U0)} + {r(U0 * p / 100, 3)} \\cdot t$'],
           [f'$\\approx {r(LN(2) / LN(q), 2)}$', f'$\\approx {r(100 / p, 2)}$' if abs(100 / p - LN(2) / LN(q)) > 0.05 else f'$\\approx {r(200 / p, 2)}$', f'$\\approx {r(LN(2 * U0) / LN(q), 2)}$'],
           U0=dm(U0), p=dm(p))
G.gap('e-bikes-umsatz-verdopplung', 'ms_e-bikes-a', 'E-Bikes', 1, 2, TAGS + ['wachstum', 'verdopplungszeit'], V, 27, 'E-Bikes', C,
      f'''Im Jahr 2018 betrug der weltweite Umsatz aus dem Verkauf von E-Bikes $[[o.U0]]$ Milliarden US-Dollar. Es wird prognostiziert, dass dieser Umsatz bis 2026 um jährlich $[[o.p]]\\,\\%$ steigen wird.

$t$ … Zeit ab 2018 in Jahren, $u(t)$ … jährlicher Umsatz in Milliarden USD ($0 \\leq t \\leq 8$)

{GAPTXT}

Der Umsatz wird durch **(1)** beschrieben; doppelt so hoch wie 2018 ist er nach **(2)** Jahren.''',
      'Verdopplung: $u(t) = 2 \\cdot [[o.U0]]$, der Startwert kürzt sich heraus.',
      '(1) [[o.g1a]]; (2) $t = \\frac{\\ln 2}{\\ln(1 + [[o.p]]/100)}$ [[o.g2a]].')

# ---------------------------------------------------------------- Bauernhöfe a) (1 aus 4, Graph)
V = []
for a, f10, f21 in grid([171, 150, 190, 160, 180], [258, 235, 275, 245], [389, 350, 420, 370], n=300):
    lam = LN(f21 / a) / 21
    m10 = a * math.exp(lam * 11)
    dev = 100 * abs(m10 - f10) / f10
    if dev > 3 or f10 <= a or f21 <= f10:
        continue
    addmc(V, [f'$\\lambda \\approx {r(lam, 5)}$; Abweichung für 2010 rund ${r(dev, 2)}\\,\\%$',
              f'$\\lambda \\approx {r((f21 / a) / 21, 5)}$; Abweichung für 2010 rund ${r(dev, 2)}\\,\\%$',
              f'$\\lambda \\approx {r(lam, 5)}$; Abweichung für 2010 rund ${r(dev + 4.2, 2)}\\,\\%$',
              f'$\\lambda \\approx {r(LN(f21 / a), 5)}$; Abweichung für 2010 rund ${r(dev, 2)}\\,\\%$'],
          a=a, f10=f10, f21=f21, fx=f'{a}\\cdot e^{{{e(lam)}x}}', ym=round(f21 * 1.15, 3))
G.mc('gefluegelbestand-e-funktion-pruefen', 'ms_bauernhoefe-a', 'Bauernhöfe in Österreich', 2, 3, TAGS + ['e-funktion', 'parameter', 'prozentuelle-abweichung'], V, 27, 'Bauernhöfe', C,
     '''Der durchschnittliche Geflügelbestand pro Bauernhof mit Geflügelhaltung betrug 1999 $[[o.a]]$ Tiere, 2010 $[[o.f10]]$ Tiere und 2020 $[[o.f21]]$ Tiere. Er wird durch

$f(t) = a \\cdot e^{\\lambda \\cdot t}$ ($t$ … Zeit in Jahren mit $t = 0$ für 1999)

modelliert, wobei die Werte für 1999 und 2020 verwendet werden (siehe Graph). Kreuzen Sie die zutreffende Aussage an.''',
     '$a = [[o.a]]$, $\\lambda = \\frac{\\ln([[o.f21]]/[[o.a]])}{21}$. Für 2010 ist $t = 11$.',
     '$\\lambda = \\frac{\\ln([[o.f21]]/[[o.a]])}{21}$; $f(11)$ mit $[[o.f10]]$ vergleichen: [[o.A]].',
     figs=funcfig('Steigender Exponentialgraph des durchschnittlichen Geflügelbestands von 1999 bis 2020.', [('fx', 'f')], ('0', '21'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Desinfektion a) (Zuordnung)
V = []
for t70, k, t90, mins in grid([30000, 20000, 40000, 25000], [10, 8, 5], [300, 400, 250], [10, 5, 15, 20], n=400):
    t80 = t70 / k
    a = (1 / k) ** (1 / 10)
    f90 = t80 / k
    T = 80 + LN(mins * 60 / t80) / LN(a)
    if not 70 < T < 100 or abs(f90 - t90) < 1:
        pass
    if not 70 < T < 100:
        continue
    V.append({'t70': num(t70), 't80': num(round(t80)), 't90': num(t90), 'mins': mins,
              'l1': 'Parameter $a$', 'l2': 'Funktionswert $f(90)$ in Sekunden', 'l3': f'Temperatur für eine Einwirkzeit von {mins} min in °C',
              'r1': f'$\\approx {r(a, 4)}$', 'r2': f'$\\approx {num(round(f90))}$', 'r3': f'$\\approx {r(T, 1)}$',
              'r4': f'$\\approx {r(1 / k, 4)}$', 'r5': f'$\\approx {num(round(t80 - (t70 - t80)))}$' if t80 - (t70 - t80) > 0 else f'$\\approx {num(round(t80 / 2))}$',
              'r6': f'$\\approx {r(80 + LN(mins / t80) / LN(a), 1)}$'})
G.match('desinfektion-einwirkzeit-temperatur', 'ms_desinfektion-a', 'Desinfektion', 2, 4, TAGS + ['parameter', 'logarithmus'], V, 28, 'Desinfektion', C,
        '''Krankheitserreger können mit heißem Wasser abgetötet werden. Die benötigte Einwirkzeit hängt von der Temperatur ab:

| Temperatur in °C | 70 | 80 | 90 |
|---|---|---|---|
| benötigte Einwirkzeit in s | $[[o.t70]]$ | $[[o.t80]]$ | $[[o.t90]]$ |

Die Einwirkzeit wird durch $f(x) = c \\cdot a^x$ beschrieben ($x$ … Temperatur in °C, $f(x)$ … Einwirkzeit in s), wobei $f$ für 70 °C und 80 °C die Tabellenwerte annimmt.

Ordnen Sie den drei Größen jeweils den zutreffenden (gerundeten) Wert zu.''',
        '$a^{10} = \\frac{f(80)}{f(70)}$. Einwirkzeit in Minuten zuerst in Sekunden umrechnen.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]].', nl=3, nr=6)

# ---------------------------------------------------------------- Obst c) (2 aus 5)
V = []
for A0, A1, n in grid([28000, 26000, 30000, 32000, 24000], [15000, 14000, 16000, 12000], [45, 40, 50], n=300):
    k = LN(A0 / A1) / n
    q = 1 - A1 / A0
    V.append({'A0': num(A0), 'A1': num(A1), 'y': 1960 + n, 'qq': dm(round(q, 2)),
              'R1': f'$k \\approx {r(k, 5)}$', 'R2': f'Die Obstanbaufläche ist von 1960 bis {1960 + n} um rund ${r(100 * q, 0)}\\,\\%$ zurückgegangen.',
              'R3': f'$A_0 = {num(A0)}$',
              'F1': f'$k \\approx {r((A0 - A1) / A0 / n, 5)}$', 'F2': f'Die Obstanbaufläche ist von 1960 bis {1960 + n} jährlich um rund ${r(100 * q, 0)}\\,\\%$ zurückgegangen.',
              'F3': f'Im Jahr {1960 + n} betrug die Obstanbaufläche rund ${r(100 * q, 0)}\\,\\%$ der Fläche von 1960.',
              'F4': f'$k \\approx {r(-k, 5)}$'})
G.mc2('obstanbauflaeche-e-funktion-deuten', 'ms_obst-c', 'Obst', 2, 3, TAGS + ['e-funktion', 'interpretation'], V, 28, 'Obst', C,
      '''Im Jahr 1960 betrug die Obstanbaufläche in Österreich rund $[[o.A0]]$ ha, im Jahr $[[o.y]]$ rund $[[o.A1]]$ ha. Die Entwicklung wird durch

$A(t) = A_0 \\cdot e^{-k \\cdot t}$

beschrieben ($t$ … Zeit in Jahren mit $t = 0$ für 1960, $A(t)$ … Fläche in ha). Jemand berechnet $1 - \\frac{[[o.A1]]}{[[o.A0]]} \\approx [[o.qq]]$.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$A_0 = A(0)$; $k$ aus $A_0 \\cdot e^{-k \\cdot [[o.y]] + k \\cdot 1960} = [[o.A1]]$, also $k = \\frac{\\ln(A_0/A_1)}{\\Delta t}$. Der Quotient vergleicht End- und Anfangswert des ganzen Zeitraums.',
      '$A_0 = [[o.A0]]$, $k = \\frac{\\ln([[o.A0]]/[[o.A1]])}{[[o.y]] - 1960}$; $1 - \\frac{A_1}{A_0}$ ist der relative Rückgang über den gesamten Zeitraum.', nR=3, nF=4)

# ---------------------------------------------------------------- Pilzkultur c) (1 aus 4)
V = []
for m0, M, k in grid([1.4, 1.2, 0.8, 2.5, 1.8, 0.5], [7, 5, 10, 3, 12], [2, 3], n=300):
    t = LN(M * 1000 / m0) / LN(k)
    T = math.ceil(t)
    word = 'verdoppelt' if k == 2 else 'verdreifacht'
    addmc(V, [f'nach ${T}$ Tagen', f'nach ${T - 1}$ Tagen', f'nach ${math.ceil(LN(M / m0) / LN(k)) if math.ceil(LN(M / m0) / LN(k)) not in (T, T - 1, T + 1) else T + 3}$ Tagen', f'nach ${T + 1}$ Tagen'],
          m0=dm(m0), M=M, word=word)
G.mc('pilzkultur-masse-erstmals', 'ms_pilzkultur-c', 'Pilzkultur', 2, 2, TAGS + ['verdopplung', 'einheiten'], V, 28, 'Pilzkultur', C,
     '''Zu Beginn der Beobachtung beträgt die Masse einer Pilzkultur $[[o.m0]]$ g. Jeden Tag [[o.word]] sich die Masse.

Kreuzen Sie an, nach wie vielen (ganzen) Tagen die Masse erstmals mehr als $[[o.M]]$ kg beträgt.''',
     'Einheiten angleichen: $[[o.M]]$ kg $= [[o.M]]\\,000$ g. Gleichung lösen und auf die nächste ganze Zahl aufrunden.',
     'Die Lösung der Gleichung liegt zwischen zwei ganzen Tagen; erstmals überschritten wird der Wert [[o.A]].')

# ---------------------------------------------------------------- Beryllium a) (Lückentext)
V = []
iso = [('Beryllium-7', 53, 'Tagen'), ('Iod-131', 8, 'Tagen'), ('Cobalt-60', 5.27, 'Jahren'), ('Radon-222', 3.8, 'Tagen'), ('Phosphor-32', 14.3, 'Tagen'),
       ('Caesium-137', 30.2, 'Jahren'), ('Strontium-90', 28.8, 'Jahren'), ('Natrium-24', 15, 'Stunden'), ('Technetium-99m', 6, 'Stunden'),
       ('Tritium', 12.3, 'Jahren'), ('Kohlenstoff-11', 20.4, 'Minuten')]
for name, T, u in iso:
    for w in [0, 1, 2]:
        lam = LN(2) / T
        g1 = [f'die Halbwertszeit von {name} in {u}', f'die Zeit in {u}, nach der alle Atome zerfallen sind', f'die Anzahl der Atome, die nach einem Tag zerfallen ist']
        if w == 1:
            g1[2] = f'die Zeit in {u}, nach der die Anzahl der Atome um 50 Atome abgenommen hat'
        if w == 2:
            g1[1] = f'die Zeit in {u}, nach der sich die Anzahl der Atome verdoppelt hat'
        addgap(V, g1, [f'$\\lambda \\approx {r(lam, 5)}$', f'$\\lambda \\approx {r(T / LN(2), 4)}$', f'$\\lambda \\approx {r(1 / (2 * T), 5)}$'],
               name=name, T=dm(T), u=u.replace('Tagen', 'Tagen').lower() if False else u)
G.gap('radioaktiver-zerfall-halbwertszeit-lambda', 'ms_beryllium-a', 'Beryllium', 1, 2, TAGS + ['halbwertszeit', 'e-funktion'], V, 29, 'Beryllium', C,
      f'''Der radioaktive Zerfall von [[o.name]] wird durch die Funktion $N$ modelliert:

$N(t) = N_0 \\cdot e^{{-\\lambda \\cdot t}}$ mit $\\lambda > 0$

$t$ … Zeit in [[o.u]], $N(t)$ … Anzahl der Atome zur Zeit $t$, $N_0$ … Anzahl der Atome zur Zeit $t = 0$

Es gilt: $N([[o.T]]) = \\frac{{N_0}}{{2}}$

{GAPTXT}

Die Zahl $[[o.T]]$ ist **(1)**; für den Parameter gilt **(2)**.''',
      'Aus $e^{-\\lambda \\cdot [[o.T]]} = \\frac{1}{2}$ folgt $\\lambda = \\frac{\\ln 2}{[[o.T]]}$.',
      '(1) [[o.g1a]]; (2) [[o.g2a]].')

# ---------------------------------------------------------------- Kfz-Bestand (2) b) (Zuordnung 2 zu 5)
V = []
pairs = [(4.5, 6.3, 1992, 2012), (4.5, 5.8, 1992, 2007), (5.2, 6.3, 1997, 2012), (4.5, 5.4, 1992, 2002), (5.4, 6.3, 2002, 2012), (5.2, 5.8, 1997, 2007)]
for w0, w1, y0, y1 in pairs:
    n = y1 - y0
    q = (w1 / w0) ** (1 / n)
    p = 100 * (q - 1)
    T = LN(2) / LN(q)
    for variant in range(4):
        rr = ['durchschnittliche jährliche Zunahme des Kfz-Bestands in Prozent im Zeitraum von ' + f'{y0} bis {y1}',
              'Zeitdauer in Jahren, in der sich der Kfz-Bestand gemäß diesem Modell jeweils verdoppelt',
              f'Zunahme des Kfz-Bestands in Prozent im gesamten Zeitraum von {y0} bis {y1}',
              'Zeitdauer in Jahren, bis der Kfz-Bestand gemäß diesem Modell um 2 Millionen zugenommen hat',
              'durchschnittliche jährliche Zunahme des Kfz-Bestands in Millionen',
              f'Kfz-Bestand in Millionen im Jahr {y1 + round(T)}']
        extra = [rr[2], rr[3], rr[4], rr[5]]
        ex = extra[:variant] + extra[variant + 1:]
        V.append({'w0': dm(w0), 'w1': dm(w1), 'n': n, 'q': r(q, 4), 'p': r(p, 1), 'T': r(T, 1),
                  'l1': f'die Zahl ${r(p, 1)}\\,\\%$', 'l2': f'die Zahl ${r(T, 1)}$',
                  'r1': rr[0], 'r2': rr[1], 'r3': ex[0], 'r4': ex[1], 'r5': ex[2]})
G.match('kfz-bestand-rechnungen-deuten', 'ms_kfz-bestand-2-b', 'Kfz-Bestand (2)', 2, 3, TAGS + ['interpretation', 'verdopplungszeit'], V, 29, 'Kfz-Bestand (2)', C,
        '''Der Kfz-Bestand in Österreich betrug $[[o.w0]]$ Millionen und $[[o.n]]$ Jahre später $[[o.w1]]$ Millionen. Zur Beschreibung mit einem exponentiellen Modell wurden folgende Berechnungen durchgeführt:

$\\sqrt[[[o.n]]]{\\frac{[[o.w1]]}{[[o.w0]]}} \\approx [[o.q]]$, $\\quad [[o.q]] - 1 \\approx [[o.p]]\\,\\%$

$2 = [[o.q]]^t \\;\\Rightarrow\\; t = \\frac{\\ln(2)}{\\ln([[o.q]])} \\approx [[o.T]]$

Ordnen Sie den beiden berechneten Zahlen jeweils ihre Bedeutung im Sachzusammenhang zu.''',
        'Die $[[o.n]]$-te Wurzel liefert den jährlichen Wachstumsfaktor. Die Gleichung $2 = q^t$ fragt nach einer Verdopplung.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]].', nl=2, nr=5)

# ---------------------------------------------------------------- W-LAN b) (1 aus 5, nicht zutreffend)
V = []
false = ['Wird der Änderungsfaktor $a$ in der Form $e^k$ geschrieben, muss $k$ positiv sein.',
         'Die Funktionswerte der 1. Ableitung der Funktion $d$ sind positiv.',
         'Die Funktionswerte der 2. Ableitung der Funktion $d$ sind negativ.',
         'Die Funktion $d$ ist streng monoton steigend.']
for (x1, d1, x2, d2) in [(5, 500, 50, 10), (2, 400, 40, 20), (5, 600, 60, 15), (4, 300, 30, 12), (3, 450, 45, 9), (10, 250, 80, 5)]:
    a = (d2 / d1) ** (1 / (x2 - x1))
    c = d1 / a ** x1
    true = ['Die Funktionswerte der 1. Ableitung der Funktion $d$ sind negativ.', 'Die $x$-Achse ist für den Graphen der Funktion $d$ eine Asymptote.',
            'Die Funktion $d$ hat an der Stelle $x = 0$ den Funktionswert $c$.', 'Die Funktionswerte der 2. Ableitung der Funktion $d$ sind positiv.',
            f'Es gilt $a \\approx {r(a, 4)}$ und $c \\approx {r(c, 1)}$.', 'Der Graph von $d$ ist linksgekrümmt.']
    for f in false:
        for cmb in itertools.combinations(range(6), 4):
            V.append({'A': f, 'B': true[cmb[0]], 'C': true[cmb[1]], 'D': true[cmb[2]], 'E': true[cmb[3]], 'x1': x1, 'd1': d1, 'x2': x2, 'd2': d2})
G.R.shuffle(V)
G.mc('wlan-datenrate-eigenschaften', 'ms_w-lan-b', 'W-LAN', 2, 3, TAGS + ['eigenschaften', 'ableitung'], V[:2000], 31, 'W-LAN', C,
     '''Eine Technikerin modelliert die Datenübertragungsrate in Abhängigkeit von der Entfernung von einem Access-Point mit

$d(x) = c \\cdot a^x$ ($x$ … Entfernung in m, $d(x)$ … Datenübertragungsrate in Mbit/s).

In $[[o.x1]]$ m Entfernung misst sie $[[o.d1]]$ Mbit/s, in $[[o.x2]]$ m Entfernung $[[o.d2]]$ Mbit/s.

Kreuzen Sie die auf diese Exponentialfunktion **nicht** zutreffende Aussage an.''',
     'Die Datenrate nimmt mit der Entfernung ab, also ist $0 < a < 1$. Dann ist $\\ln(a) < 0$.',
     'Nicht zutreffend ist [[o.A]]', keys='ABCDE')

# ---------------------------------------------------------------- Sozialausgaben (2) b) (1 aus 4, Interpretation)
V = []
tab = {1990: 35.5, 1995: 51.0, 2000: 59.8, 2005: 71.2, 2010: 87.8, 2015: 102.5}
for y0, y1 in itertools.combinations(sorted(tab), 2):
    n = y1 - y0
    q = (tab[y1] / tab[y0]) ** (1 / n) - 1
    root = f'\\sqrt[{n}]{{\\frac{{{dm(tab[y1])}}}{{{dm(tab[y0])}}}}}'
    for kind in range(2):
        A = f'Die Sozialausgaben sind von {y0} bis {y1} durchschnittlich um rund ${r(100 * q, 1)}\\,\\%$ pro Jahr gestiegen.'
        B = f'Die Sozialausgaben sind von {y0} bis {y1} insgesamt um rund ${r(100 * q, 1)}\\,\\%$ gestiegen.'
        Cc = f'Die Sozialausgaben sind von {y0} bis {y1} durchschnittlich um rund ${r(q, 3)}$ Milliarden Euro pro Jahr gestiegen.'
        D = f'Die Sozialausgaben sind im Jahr {y1} um rund ${r(100 * q, 1)}\\,\\%$ höher als im Jahr {y1 - 1}.' if kind == 0 else \
            f'Die Sozialausgaben steigen ab {y1} jährlich um rund ${r(100 * q, 1)}\\,\\%$.'
        addmc(V, [A, B, Cc, D], root=root, qq=r(q, 3), kind=kind)
G.mc('sozialausgaben-wurzel-deuten', 'ms_sozialausgaben-2-b', 'Sozialausgaben (2)', 2, 2, TAGS + ['interpretation', 'mittleres-wachstum'], V, 31, 'Sozialausgaben (2)', C,
     '''Die Sozialausgaben in Österreich (in Milliarden Euro, gerundet) betrugen:

| Jahr | 1990 | 1995 | 2000 | 2005 | 2010 | 2015 |
|---|---|---|---|---|---|---|
| Sozialausgaben | $35{,}5$ | $51{,}0$ | $59{,}8$ | $71{,}2$ | $87{,}8$ | $102{,}5$ |

Jemand berechnet: $[[o.root]] - 1 \\approx [[o.qq]]$

Kreuzen Sie die zutreffende Interpretation dieses Ergebnisses an.''',
     'Die $n$-te Wurzel aus dem Quotienten zweier Werte im Abstand von $n$ Jahren ist der mittlere jährliche Wachstumsfaktor.',
     'Zutreffend: [[o.A]]')

# ---------------------------------------------------------------- Leuchtdioden c) (Lückentext)
V = []
for k, n in grid([20, 10, 15, 30, 5, 25, 8], [10, 8, 12, 5, 6], n=300):
    a = k ** (1 / n)
    addgap(V, [f'$a \\approx {r(a, 4)}$', f'$a = {r(k / n, 4)}$', f'$a \\approx {r(k ** (1 / (n + 1)), 4)}$'],
           [f'jedes Jahr auf das ${r(a, 4)}$-Fache', f'jedes Jahr um das ${r(a, 4)}$-Fache seines Anfangswerts $L_0$', f'alle {n} Jahre um ${r(100 * (a - 1), 1)}\\,\\%$'],
           k=k, n=n)
G.gap('led-lichtstrom-jahresfaktor', 'ms_leuchtdioden-c', 'Leuchtdioden', 2, 2, TAGS + ['wachstumsfaktor', 'interpretation'], V, 32, 'Leuchtdioden', C,
      f'''Der maximale Lichtstrom von LEDs (in Lumen) steigt durch technische Weiterentwicklung exponentiell: Alle $[[o.n]]$ Jahre steigt er auf das $[[o.k]]$-Fache. Die Entwicklung wird durch

$L(t) = L_0 \\cdot a^t$

modelliert ($t$ … Zeit in Jahren, $L_0$ … maximaler Lichtstrom zur Zeit $t = 0$).

{GAPTXT}

Für den Parameter gilt **(1)**; das bedeutet, dass der maximale Lichtstrom **(2)** steigt.''',
      'Aus $a^{[[o.n]]} = [[o.k]]$ folgt $a = \\sqrt[n]{[[o.k]]}$. $a$ ist der Faktor von einem Jahr zum nächsten.',
      '(1) [[o.g1a]]; (2) [[o.g2a]].')

# ---------------------------------------------------------------- Winterdienst c) (Graph + 2 aus 5)
V = []
for Q, X, H in grid([20, 25, 30, 15], [1000, 800, 1200], [600, 500, 400, 700, 900], n=300):
    b = (Q / 100) ** (1 / X)
    x10 = LN(0.1) / LN(b)
    hf = LN(0.5) / LN(b)
    g12 = 100 * 0.5 ** (1200 / H)
    f12 = 100 * b ** 1200
    above = H > hf
    V.append({'Q': Q, 'X': num(X), 'H': H, 'fx': f'100\\cdot{e(b, 7)}^x', 'gx': f'100\\cdot{e(0.5 ** (1 / H), 7)}^x', 'qx': X, 'qy': Q,
              'R1': f'Nach rund ${num(round(x10))}$ Fahrzeugen ist die Salzmenge auf $10\\,\\%$ gesunken.',
              'R2': f'Der Graph von $g$ verläuft durch den Punkt $(1\\,200 \\mid {r(g12, 1)})$.',
              'R3': f'Für $x > 0$ liegt der Graph von $g$ {"oberhalb" if above else "unterhalb"} des Graphen von $f$.',
              'F1': f'Nach rund ${num(round(X * 90 / (100 - Q)))}$ Fahrzeugen ist die Salzmenge auf $10\\,\\%$ gesunken.',
              'F2': f'Der Graph von $g$ verläuft durch den Punkt $(1\\,200 \\mid {r(g12 * 2, 1)})$.',
              'F3': f'Für $x > 0$ liegt der Graph von $g$ {"unterhalb" if above else "oberhalb"} des Graphen von $f$.',
              'F4': 'Die Graphen von $f$ und $g$ schneiden einander an einer Stelle $x > 0$.'})
G.mc2('winterdienst-salzmenge-zwei-modelle', 'ms_winterdienst-c', 'Winterdienst', 3, 4, TAGS + ['graph', 'halbwertszeit'], V, 33, 'Winterdienst', C,
      '''Die Salzmenge auf einer Straße (in Prozent der gestreuten Menge) nimmt mit der Anzahl $x$ der Fahrzeuge exponentiell ab und wird durch die Funktion $f$ beschrieben. Der Graph von $f$ verläuft durch $P = (0 \\mid 100)$ und $Q = ([[o.X]] \\mid [[o.Q]])$.

Bei einem anderen Auftausalz sinkt die Salzmenge nach $[[o.H]]$ Fahrzeugen auf die Hälfte; dies beschreibt die Exponentialfunktion $g$. Beide Graphen sind in der Abbildung dargestellt.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$f(x) = 100 \\cdot b^x$ mit $b^{[[o.X]]} = \\frac{[[o.Q]]}{100}$; $g(x) = 100 \\cdot 0{,}5^{x/[[o.H]]}$. Vergleichen Sie die Halbierungszeiten von $f$ und $g$.',
      'Die zutreffenden Aussagen folgen aus $f(x) = 100 \\cdot \\left(\\frac{[[o.Q]]}{100}\\right)^{x/[[o.X]]}$ und $g(x) = 100 \\cdot 0{,}5^{x/[[o.H]]}$.', nR=3, nF=4,
      figs=funcfig('Zwei fallende Exponentialgraphen f und g der Salzmenge in Prozent; f verläuft durch P und Q.', [('fx', 'f'), ('gx', 'g', True)], ('0', '1200'), ('0', '110'),
                   points=[('0', '100', 'P'), ('o.qx', 'o.qy', 'Q')]), calc=True)

# ---------------------------------------------------------------- Flächenverbauung b) (Lückentext)
V = []
for q, p in grid([0.995, 0.993, 0.997, 0.99, 0.996, 0.992], [5, 3, 8, 10, 2], n=300):
    t = LN(1 - p / 100) / LN(q)
    qs = dm(q)
    addgap(V, [f'$\\approx {r(t, 1)}$ Jahren', f'$\\approx {r(p / (100 * (1 - q)), 1) if abs(p / (100 * (1 - q)) - t) > 0.1 else r(t * 1.2, 1)}$ Jahren', f'$\\approx {r(LN(p / 100) / LN(q), 1)}$ Jahren'],
           [f'${qs}^T - 1$', f'${qs}^T$', f'$-{dm(round(1 - q, 3))} \\cdot T$'], q=qs, p=p)
G.gap('agrarflaeche-relative-aenderung', 'ms_flaechenverbauung-b', 'Flächenverbauung', 2, 3, TAGS + ['relative-aenderung', 'logarithmus'], V, 34, 'Flächenverbauung', C,
      f'''Die Agrarfläche Österreichs wird modellhaft durch

$N(t) = N_0 \\cdot [[o.q]]^t$

beschrieben ($t$ … Zeit in Jahren mit $t = 0$ für den Beginn des Jahres 2017, $N_0$ … Agrarfläche zu Beginn 2017 in ha).

{GAPTXT}

Um $[[o.p]]\\,\\%$ kleiner als 2017 ist die Agrarfläche nach **(1)**; die relative Änderung für jedes Zeitintervall $[0; T]$ berechnet man mit **(2)**.''',
      '„Um $[[o.p]]\\,\\%$ kleiner“ bedeutet $N(t) = (1 - [[o.p]]/100) \\cdot N_0$. Relative Änderung: $\\frac{N(T) - N(0)}{N(0)}$.',
      '(1) $[[o.q]]^t = 1 - \\frac{[[o.p]]}{100}$ liefert [[o.g1a]]; (2) $\\frac{N_0 \\cdot [[o.q]]^T - N_0}{N_0}$ = [[o.g2a]].')

# ---------------------------------------------------------------- Speiseeis (2) c) (1 aus 5)
V = []
for H, t0 in grid([4, 3, 5, 6, 8, 2], [2, 1, 3, 4, 6, 1.5], n=300):
    if t0 >= 2 * H or t0 == H:
        continue
    fac = 0.5 ** (t0 / H)
    cands = [fac, 1 - fac, 0.5 * t0 / H, 1 / fac, 0.5 ** (H / t0)]
    if len({round(c, 2) for c in cands}) < 5:
        continue
    o = [f'$f({dm(t0)}) \\approx {r(c, 2)} \\cdot c$' for c in cands]
    V.append({'A': o[0], 'B': o[1], 'C': o[2], 'D': o[3], 'E': o[4], 'H': H, 't0': dm(t0)})
G.mc('speiseeis-halbwertszeit-funktionswert', 'ms_speiseeis-2-c', 'Speiseeis (2)', 2, 2, TAGS + ['halbwertszeit', 'e-funktion'], V, 34, 'Speiseeis (2)', C,
     '''Bei der Herstellung von Speiseeis wird die Eismasse zu Beginn langsam abgekühlt. Dieser Vorgang wird durch die Exponentialfunktion

$f(t) = c \\cdot e^{-\\lambda \\cdot t}$

mit einer Halbwertszeit von $[[o.H]]$ h beschrieben ($t$ … Zeit in h, $f(t)$ … Temperatur in °C, $c, \\lambda$ … positive Parameter).

Kreuzen Sie die zutreffende Aussage an.''',
     'Es gilt $f(t) = c \\cdot 0{,}5^{t/[[o.H]]}$.',
     '$f([[o.t0]]) = c \\cdot 0{,}5^{[[o.t0]]/[[o.H]]}$: [[o.A]].', keys='ABCDE', calc=True)

# ---------------------------------------------------------------- Erderwärmung b) (2 aus 5)
V = []
for k, m, d, lo, hi, a0 in grid([0.008, 0.007, 0.009], [0.03, 0.025, 0.035], [11.1, 10.8, 11.4], [1.5, 2], [4.5, 4, 5], [2.7, 2.5, 2.9, 2.3, 3.1], n=600):
    E = math.exp(k * 200)
    base = 14.31
    rest = -m * 200 + d
    amin = (base + lo - rest) / E
    amax = (base + hi - rest) / E
    if amin <= 0:
        continue
    ok = amin <= a0 <= amax
    T2100 = a0 * E + rest
    V.append({'k': dm(k), 'm': dm(m), 'd': dm(d), 'lo': dm(lo), 'hi': dm(hi), 'a0': dm(a0),
              'R1': f'$a_{{\\min}} \\approx {r(amin, 3)}$', 'R2': f'$a_{{\\max}} \\approx {r(amax, 3)}$',
              'R3': f'Für $a = {dm(a0)}$ gilt $T(200) \\approx {r(T2100, 2)}$; damit {"wird" if ok else "wird nicht"} die Annahme der Studien bestätigt.',
              'F1': f'$a_{{\\min}} \\approx {r((base + lo) / E, 3)}$', 'F2': f'$a_{{\\max}} \\approx {r((hi - rest) / E, 3)}$',
              'F3': f'Für $a = {dm(a0)}$ gilt $T(200) \\approx {r(T2100, 2)}$; damit {"wird nicht" if ok else "wird"} die Annahme der Studien bestätigt.',
              'F4': f'$a_{{\\min}} \\approx {r((base + lo - rest) / math.exp(k * 100), 3)}$'})
G.mc2('erderwaermung-parameterbereich', 'ms_erderwaermung-b', 'Erderwärmung', 3, 5, TAGS + ['parameter', 'ungleichung', 'modell'], V, 35, 'Erderwärmung', C,
      '''Die globale Mitteltemperatur wird modellhaft beschrieben durch

$T(t) = a \\cdot e^{[[o.k]] \\cdot t} - [[o.m]] \\cdot t + [[o.d]]$ mit $a \\in \\mathbb{R}^+$

($t$ … Zeit in Jahren ab 1900, $T(t)$ … Temperatur in °C). Studien nehmen an, dass die Mitteltemperatur im Jahr 2100 um mindestens $[[o.lo]]$ °C, aber höchstens $[[o.hi]]$ °C über der des Jahres 2000 ($14{,}31$ °C) liegen wird.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Für 2100 ist $t = 200$. Die Bedingung $14{,}31 + [[o.lo]] \\leq T(200) \\leq 14{,}31 + [[o.hi]]$ nach $a$ umformen.',
      '$a = \\frac{T(200) + [[o.m]] \\cdot 200 - [[o.d]]}{e^{[[o.k]] \\cdot 200}}$ für $T(200) = 14{,}31 + [[o.lo]]$ bzw. $14{,}31 + [[o.hi]]$.', nR=3, nF=4)

# ---------------------------------------------------------------- Grünbrücken a) (Zuordnung + Graph)
V = []
for a, x1, h in grid([10, 8, 12, 9, 15], [20, 15, 25, 30], [6, 5, 7, 4], n=300):
    if h >= a:
        continue
    b = LN(a / h) / x1 ** 2
    xs = 1 / math.sqrt(2 * b)
    V.append({'a': a, 'x1': x1, 'h': h, 'fx': f'{a}\\cdot e^{{-{e(b, 7)}x^2}}', 'xm': round(3 * xs, 3), 'xn': round(-3 * xs, 3), 'ym': round(a * 1.2, 3),
              'l1': 'Parameter $a$', 'l2': 'Parameter $b$', 'l3': 'Stelle mit der größten Steigung von $f$',
              'r1': f'${a}$', 'r2': f'$\\approx {r(b, 5)}$', 'r3': f'$\\approx {r(-xs, 2)}$',
              'r4': f'${h}$', 'r5': f'$\\approx {r((a - h) / (a * x1 ** 2), 5)}$', 'r6': f'$\\approx {r(xs, 2)}$'})
G.match('gruenbruecke-gauss-parameter', 'ms_gruenbruecken-a', 'Grünbrücken', 3, 5, TAGS + ['e-funktion', 'wendepunkt', 'parameter'], V, 36, 'Grünbrücken', C,
        '''Die Höhe einer Grünbrücke wird durch die Funktion $f$ beschrieben (siehe Abbildung):

$f(x) = a \\cdot e^{-b \\cdot x^2}$ ($x, f(x)$ … Koordinaten in m; $a, b$ … positive Parameter)

Die Grünbrücke hat an der Stelle $x = 0$ eine Höhe von $[[o.a]]$ m und an der Stelle $x = [[o.x1]]$ eine Höhe von $[[o.h]]$ m.

Ordnen Sie den drei Größen jeweils den zutreffenden Wert zu.''',
        '$f(0) = a$. Für $b$: $[[o.a]] \\cdot e^{-b \\cdot [[o.x1]]^2} = [[o.h]]$. Die größte Steigung liegt an einer Wendestelle mit $f\'(x) > 0$, also links vom Hochpunkt.',
        'Wendestellen bei $x = \\pm\\frac{1}{\\sqrt{2b}}$; positive Steigung links vom Hochpunkt. Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]].', nl=3, nr=6,
        figs=funcfig('Glockenförmiger Graph der Grünbrücke, symmetrisch zur senkrechten Achse, Hochpunkt bei x = 0.', [('fx', 'f')], ('o.xn', 'o.xm'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Grünbrücken b) (Zuordnung 2 zu 4)
V = []
eff = {('a', 'ver'): 'dass das Maximum der Funktion größer wird.', ('a', 'klein'): 'dass das Maximum der Funktion kleiner wird.',
       ('c', 'ver'): 'dass der Graph nach links verschoben wird.', ('c', 'klein'): 'dass der Graph nach rechts verschoben wird.',
       ('b', 'ver'): 'dass der Graph schmäler wird.', ('b', 'klein'): 'dass der Graph breiter wird.'}
word = {'ver': 'Vergrößerung', 'klein': 'Verkleinerung'}
keys = list(eff)
for k1, k2 in itertools.permutations(keys, 2):
    if k1[0] == k2[0]:
        continue
    rest = [k for k in keys if k not in (k1, k2)]
    for d1, d2 in itertools.combinations(rest, 2):
        V.append({'l1': f'Eine {word[k1[1]]} des Parameters ${k1[0]}$ bewirkt, …', 'l2': f'Eine {word[k2[1]]} des Parameters ${k2[0]}$ bewirkt, …',
                  'r1': '… ' + eff[k1], 'r2': '… ' + eff[k2], 'r3': '… ' + eff[d1], 'r4': '… ' + eff[d2]})
G.match('gruenbruecke-parameter-wirkung', 'ms_gruenbruecken-b', 'Grünbrücken', 2, 2, TAGS + ['parameter', 'verschiebung'], V, 36, 'Grünbrücken', C,
        '''Verschiedene Formen von Grünbrücken sollen modelliert werden. Dazu wird der Graph der Funktion $g$ untersucht:

$g(x) = a \\cdot e^{-b \\cdot (x + c)^2}$ mit $a, b, c > 0$

Ordnen Sie den beiden Satzanfängen jeweils die zutreffende Fortsetzung zu.''',
        '$a$ ist der Funktionswert am Hochpunkt. Der Hochpunkt liegt bei $x = -c$. Ein größeres $b$ lässt die Funktionswerte schneller abfallen.',
        'Richtig: [[o.l1]] [[o.r1]]; [[o.l2]] [[o.r2]]', nl=2, nr=4)

print('fertig')
