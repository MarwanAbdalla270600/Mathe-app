"""Mathago Bewegungsaufgaben (BHS Teil A): A_088, A_103, A_120, A_163, A_153, A_193."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Bewegungsaufgaben', fmt='BHS_TEIL_A', grade=11, seed=11301)
R = G.R
TAGS = ['bewegung', 'weg-zeit']


def ms(v, d=2):
    return f'$\\approx {r(v, d)}$ m/s'


# ---------------------------------------------------------------- Bungeejumping a) Dauer des freien Falls
V = []
for L in [15, 16, 18, 20, 22, 23, 25, 28, 30, 32, 35, 38, 40, 42, 45, 48, 50, 52, 55, 58, 60, 62, 65, 70, 75]:
    sq = lambda x: f'$\\approx {r(x, 2)}$ s'
    addmc(V, [sq(math.sqrt(2 * L / 10)), sq(math.sqrt(L / 10)), sq(2 * L / 10), sq(math.sqrt(L / 5) * 2)], L=L)
G.mc('bungee-freier-fall-dauer', 'A_088', 'Bungeejumping', 1, 2, TAGS + ['freier-fall'], V, 15, 'Bungeejumping', ['A2 2.6'],
     '''Beim Bungeejumping befindet man sich so lange im freien Fall, bis sich das Seil zu dehnen beginnt. Der dabei zurückgelegte Weg wird annähernd durch die Weg-Zeit-Funktion $s(t) = \\frac{g}{2} \\cdot t^2$ beschrieben ($t$ … Zeit in s, $s(t)$ … zurückgelegter Weg in m, $g \\approx 10$ m/s²).

Für einen Sprung wird ein $[[o.L]]$ m langes Seil verwendet. Kreuzen Sie an, wie lange der freie Fall dauert.''',
     'Lösen Sie $5 t^2 = [[o.L]]$ nach $t$ auf.',
     '$t = \\sqrt{\\frac{2 \\cdot [[o.L]]}{10}}$ [[o.A]]')

V = []
for T in [1.7, 4.2, 2.8, 2.5, 3, 3.2, 2.2, 2.4, 2.6, 3.4, 1.8, 2, 3.5, 3.6, 2.7, 2.9, 3.1, 3.3, 1.9, 2.1, 2.3, 3.8, 4, 1.6]:
    addmc(V, [ms(10 * T, 1), ms(5 * T, 1), ms(5 * T * T, 1), ms(10 * T * T, 1)], T=dm(T))
G.mc('bungee-momentangeschwindigkeit', 'A_088', 'Bungeejumping', 1, 2, TAGS + ['momentangeschwindigkeit', 'ableitung'], V, 15, 'Bungeejumping', ['A4 4.2'],
     '''Bei einem Sprung mit einem längeren Seil dauert der freie Fall $[[o.T]]$ Sekunden. Für den Weg im freien Fall gilt $s(t) = \\frac{g}{2} \\cdot t^2$ mit $g \\approx 10$ m/s².

Kreuzen Sie die Momentangeschwindigkeit nach $[[o.T]]$ Sekunden an.''',
     'Die Momentangeschwindigkeit ist die Ableitung des Weges: $v(t) = s\'(t)$.',
     '$v(t) = s\'(t) = g \\cdot t$, also $v([[o.T]]) = 10 \\cdot [[o.T]]$ [[o.A]]')

V = []
for t1, t2 in G.grid([1, 1.5, 2.5, 3], [1, 1.5, 2.5, 3], n=16):
    if t1 == t2:
        continue
    true = [f'Nach ${dm(t1)}$ Sekunden im freien Fall hat der Bungeejumper rund ${r(5 * t1 * t1, 1)}$ m zurückgelegt.',
            'Die Geschwindigkeit erhöht sich, je länger der freie Fall dauert.',
            f'Für ${r(5 * t2 * t2, 1)}$ m im freien Fall braucht der Bungeejumper etwa ${dm(t2)}$ Sekunde{"" if t2 == 1 else "n"}.']
    false = ['In der 2. und der 3. Sekunde legt der Bungeejumper die gleiche Strecke zurück.',
             'Die Geschwindigkeit während der ersten $2$ Sekunden ist konstant.',
             f'Nach ${dm(t1)}$ Sekunden im freien Fall hat der Bungeejumper rund ${r(10 * t1, 1)}$ m zurückgelegt.',
             f'Für ${r(5 * t2 * t2, 1)}$ m im freien Fall braucht der Bungeejumper etwa ${dm(2 * t2)}$ Sekunden.',
             'Der Weg nimmt in jeder Sekunde um denselben Wert zu.']
    for _ in range(3):
        add2(V, R, true, false, fx='5x^2')
G.mc2('bungee-weg-zeit-diagramm-aussagen', 'A_088', 'Bungeejumping', 1, 2, TAGS + ['graph'], V, 15, 'Bungeejumping', ['A3 3.1'],
      '''Das nachstehende Weg-Zeit-Diagramm zeigt den freien Fall eines Bungeejumpers ($s(t) = 5 t^2$, $t$ in s, $s(t)$ in m).

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Lesen Sie Werte am Graphen ab oder berechnen Sie sie mit $s(t) = 5t^2$. Ein immer steiler werdender Graph bedeutet zunehmende Geschwindigkeit.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3,
      figs=funcfig('Parabelast des Weges im freien Fall von 0 bis 3,5 Sekunden.', [('fx', 's')], ('0', '3.5'), ('0', '50')))
merge('BHS_TEIL_A', ['bungee-freier-fall-dauer', 'bungee-momentangeschwindigkeit', 'bungee-weg-zeit-diagramm-aussagen'])

# ---------------------------------------------------------------- U-Bahn (mittlere und momentane Geschwindigkeit)
V = []
for T, t1, t2 in G.grid([60, 50, 72, 90, 80, 40], [10, 20, 30], [35, 40, 45], n=60):
    if t2 >= T:
        continue
    s = lambda t: -t ** 3 / (3 * T) + t * t / 2
    v = lambda t: -t * t / T + t
    addmc(V, [ms((s(t2) - s(t1)) / (t2 - t1)), ms((s(t2) - s(t1)) / t2), ms(s(t2) / t2), ms(v(t2))], k=3 * T, T=T, t1=t1, t2=t2)
G.mc('ubahn-mittlere-geschwindigkeit', 'A_103', 'U-Bahn', 2, 3, TAGS + ['mittlere-geschwindigkeit', 'differenzenquotient'], V, 16, 'U-Bahn', ['A4 4.2'],
     '''Für die Strecke zwischen zwei Haltestellen benötigt ein U-Bahn-Zug durchschnittlich $[[o.T]]$ Sekunden. Der zurückgelegte Weg lässt sich annähernd durch die Zeit-Weg-Funktion $s$ beschreiben:
$$s(t) = -\\frac{1}{[[o.k]]} \\cdot t^3 + \\frac{1}{2} \\cdot t^2 \\quad \\text{mit } 0 \\le t \\le [[o.T]]$$
$t$ … Zeit nach der Abfahrt in s, $s(t)$ … zurückgelegter Weg in m zum Zeitpunkt $t$

Kreuzen Sie die mittlere Geschwindigkeit des Zugs im Zeitintervall $\\lbrack [[o.t1]]; [[o.t2]] \\rbrack$ an.''',
     'Mittlere Geschwindigkeit = Differenzenquotient $\\frac{s(t_2) - s(t_1)}{t_2 - t_1}$.',
     '$\\frac{s([[o.t2]]) - s([[o.t1]])}{[[o.t2]] - [[o.t1]]}$ [[o.A]]')

V = []
for T, t3 in G.grid([60, 50, 72, 90, 80, 40], [15, 20, 25, 30, 35, 45], n=60):
    if t3 >= T:
        continue
    s = lambda t: -t ** 3 / (3 * T) + t * t / 2
    v = lambda t: -t * t / T + t
    addmc(V, [ms(v(t3)), ms(s(t3) / t3), ms(-t3 * t3 / (3 * T) + t3), ms(s(t3))], k=3 * T, T=T, t3=t3)
G.mc('ubahn-momentangeschwindigkeit', 'A_103', 'U-Bahn', 2, 3, TAGS + ['momentangeschwindigkeit', 'ableitung'], V, 16, 'U-Bahn', ['A4 4.2'],
     '''Für die Fahrt eines anderen U-Bahn-Zugs zwischen zwei Haltestellen gilt $s(t) = -\\frac{1}{[[o.k]]} \\cdot t^3 + \\frac{1}{2} \\cdot t^2$ mit $0 \\le t \\le [[o.T]]$ ($t$ in s, $s(t)$ in m).

Kreuzen Sie die Momentangeschwindigkeit des Zugs zum Zeitpunkt $t = [[o.t3]]$ s an.''',
     'Momentangeschwindigkeit: $v(t) = s\'(t)$.',
     '$s\'(t) = -\\frac{3}{[[o.k]]} \\cdot t^2 + t$, also $s\'([[o.t3]])$ [[o.A]]')
merge('BHS_TEIL_A', ['ubahn-mittlere-geschwindigkeit', 'ubahn-momentangeschwindigkeit'])

# ---------------------------------------------------------------- Mopedfahrt (Weg aus linearer Geschwindigkeit)
V = []
for a, b, T in G.grid([0.3, 0.2, 0.4, 0.25, 0.15], [0.8, 1, 1.5, 0.5, 2], [60, 30, 45, 40], n=100):
    if a * T + b > 22:
        continue
    m = lambda x: f'$\\approx {r(x, 1)}$ m'
    addmc(V, [m(a * T * T / 2 + b * T), m((a * T + b) * T), m(a * T * T / 2), m(a * T / 2 + b)], a=dm(a), b=dm(b), T=T)
G.mc('mopedfahrt-weg-integral', 'A_120', 'Mopedfahrt', 2, 3, ['integral', 'bewegung'], V, 16, 'Mopedfahrt', ['A4 4.8'],
     '''Auf einem Teilstück kann die Geschwindigkeit von Bernd näherungsweise durch die Funktion $v(t) = [[o.a]] \\cdot t + [[o.b]]$ beschrieben werden ($t$ … Zeit in s, $v(t)$ … Geschwindigkeit in m/s).

Kreuzen Sie den Weg an, der innerhalb der ersten $[[o.T]]$ Sekunden zurückgelegt wird.''',
     'Der Weg ist das Integral der Geschwindigkeit: $s = \\int_0^{[[o.T]]} v(t)\\,\\mathrm{d}t$.',
     '$\\int_0^{[[o.T]]} ([[o.a]] t + [[o.b]])\\,\\mathrm{d}t = \\frac{[[o.a]]}{2} \\cdot [[o.T]]^2 + [[o.b]] \\cdot [[o.T]]$ [[o.A]]')

# ---------------------------------------------------------------- Motorradfahrt b) (Weg aus kubischer Geschwindigkeit)
V = []
for a, b, c, d in G.grid([925, 800, 1000, 700, 600], [600, 550, 500, 450], [32, 20, 40, 10], [15, 20, 30, 25], n=200):
    v = lambda t: -a * t ** 3 + b * t * t - c * t + d
    if min(v(i / 100) for i in range(51)) < 5:
        continue
    S = -a / 4 * 0.5 ** 4 + b / 3 * 0.5 ** 3 - c / 2 * 0.25 + d * 0.5
    W = -a / 3 * 0.5 ** 4 + b / 2 * 0.5 ** 3 - c * 0.25 + d * 0.5
    km = lambda x: f'$\\approx {r(x, 2)}$ km'
    addmc(V, [km(S), km(W), km(v(0.5) * 0.5), km((v(0) + v(0.5)) / 2 * 0.5)], a=a, b=b, c=c, d=d)
G.mc('motorradfahrt-weg-halbe-stunde', 'A_163', 'Motorradfahrt', 2, 3, ['integral', 'bewegung', 'polynomfunktion'], V, 17, 'Motorradfahrt', ['A4 4.8'],
     '''Die Geschwindigkeit eines Motorrads kann für eine halbe Stunde Fahrt näherungsweise mit der Funktion $v$ beschrieben werden:
$$v(t) = -[[o.a]] \\cdot t^3 + [[o.b]] \\cdot t^2 - [[o.c]] \\cdot t + [[o.d]] \\quad \\text{mit } 0 \\le t \\le 0{,}5$$
$t$ … Zeit in h, $v(t)$ … Geschwindigkeit zur Zeit $t$ in km/h

Kreuzen Sie den zurückgelegten Weg für diese halbe Stunde an.''',
     'Weg $= \\int_0^{0{,}5} v(t)\\,\\mathrm{d}t$; Stammfunktion von $t^n$ ist $\\frac{t^{n+1}}{n+1}$.',
     '$\\int_0^{0{,}5} v(t)\\,\\mathrm{d}t$ [[o.A]]')

# ---------------------------------------------------------------- Die Streif (Maximum, Wegformel)
V = []
for a, tm, vm in G.grid([0.045, 0.04, 0.05, 0.035, 0.03], [66, 70, 73, 75, 78, 82], [30, 35, 38], n=90):
    b = 2 * a * tm
    c = a * tm * tm - vm
    v = lambda t: -a * t * t + b * t - c
    if min(v(60), v(90)) < 5:
        continue
    g1 = [f'$t = {r(b / (2 * a), 1)}$ s', f'$t = {r(b / a, 1)}$ s', f'$t = {r(b / (4 * a), 1)}$ s']
    g2 = ['$s = \\int_{60}^{90} v(t)\\,\\mathrm{d}t$', '$s = v(90) - v(60)$', '$s = \\int_{60}^{90} v\'(t)\\,\\mathrm{d}t$']
    addgap(V, g1, g2, a=dm(a), b=r(b, 3), c=r(c, 3))
G.gap('streif-maximale-geschwindigkeit-weg', 'A_153', 'Die Streif', 2, 3, ['extremwert', 'integral', 'bewegung'], V, 25, 'Die Streif', ['A4 4.4', 'A4 4.8'],
      f'''Die Geschwindigkeit bei einer Trainingsfahrt kann für einen Abschnitt durch folgende Funktion näherungsweise beschrieben werden:
$$v(t) = -[[o.a]] \\cdot t^2 + [[o.b]] \\cdot t - [[o.c]] \\quad \\text{{mit }} 60 \\le t \\le 90$$
$t$ … Zeit in s, $v(t)$ … Geschwindigkeit zum Zeitpunkt $t$ in m/s

{GAPTXT}

Die Geschwindigkeit ist in diesem Abschnitt zum Zeitpunkt **(1)** maximal; der in diesem Abschnitt zurückgelegte Weg kann mit **(2)** berechnet werden.''',
      'Maximum: $v\'(t) = 0$. Der Weg ist das bestimmte Integral der Geschwindigkeit.',
      '(1) $v\'(t) = -2 \\cdot [[o.a]] \\cdot t + [[o.b]] = 0$ liefert [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- Tauchen (2) (Momentangeschwindigkeit vor dem Auftauchen)
V = []
for k, T, d in G.grid([0.02, 0.025, 0.03, 0.015], [40, 30, 35, 45], [3, 5, 2, 4], n=64):
    t = T - d
    addmc(V, [ms(2 * k * t), ms(k * t), ms((k * T * T - k * t * t) / d), ms(2 * k * T)], k=dm(k), T=T, d=d)
G.mc('tauchen-notaufstieg-geschwindigkeit', 'A_193', 'Tauchen (2)', 2, 3, TAGS + ['momentangeschwindigkeit', 'ableitung'], V, 25, 'Tauchen (2)', ['A4 4.2'],
     '''Eine Taucherin benötigt für einen Notaufstieg $[[o.T]]$ Sekunden. Der zurückgelegte Weg lässt sich näherungsweise durch $s(t) = [[o.k]] \\cdot t^2$ beschreiben ($t$ … Zeit seit Beginn des Notaufstiegs in s, $s(t)$ … zurückgelegter Weg in m).

Kreuzen Sie die momentane Geschwindigkeit der Taucherin $[[o.d]]$ Sekunden, bevor sie die Oberfläche erreicht, an.''',
     'Gesucht ist $s\'([[o.T]] - [[o.d]])$.',
     '$s\'(t) = 2 \\cdot [[o.k]] \\cdot t$, also $s\'([[o.T]] - [[o.d]])$ [[o.A]]')
