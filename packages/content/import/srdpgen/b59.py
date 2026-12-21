"""SRDP Integralrechnung, S. 46–55 (Sammlung abgeschlossen)."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Integralrechnung'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=5959)
bc.init(G)
C3 = ['A4 1.3']
TAGS = ['integralrechnung']
EX, LN = math.exp, math.log


def e(x, d=6):
    return f'{round(x, d):g}'


def solve(f, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(lo) < 0) == (f(m) < 0) else (lo, m)
    return (lo + hi) / 2


def integ(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def spread(vals, rel=0.06):
    return all(abs(a - b) > rel * max(abs(a), abs(b)) for i, a in enumerate(vals) for b in vals[i + 1:])


def INT(a, b, body='f(x)', v='x'):
    return f'\\int_{{{a}}}^{{{b}}} {body} \\,\\mathrm{{d}}{v}'


# ---------------------------------------------------------------- Im Möbelhaus a) (1 aus 4)
V = []
for a, db, c in grid([1.8, 2, 2.2, 1.9, 2.4, 1.6], [0.04, 0.05, 0.06, 0.08], [0.9, 1, 1.1, 1.2, 0.8], n=300):
    b = round(a + db, 2)
    A_, B_, C_ = dm(a), dm(b), dm(c)
    addmc(V, [f'$A = {INT(0, A_, "(f(x) - g(x))")} + ({B_} - {A_}) \\cdot {C_} - {INT(A_, B_, "g(x)")}$',
              f'$A = {INT(0, A_, "(f(x) - g(x))")} + ({B_} - {A_}) \\cdot {C_} + {INT(A_, B_, "g(x)")}$',
              f'$A = {INT(0, B_, "(f(x) - g(x))")}$',
              f'$A = {INT(0, A_, "(f(x) - g(x))")} + {B_} \\cdot {C_} - {INT(0, B_, "g(x)")}$'], a=A_, b=B_, c=C_)
G.mc('moebelhaus-liege-profilflaeche', 'ms_moebelhaus-a-int', 'Im Möbelhaus', 3, 4, TAGS + ['flaeche-zwischen-graphen', 'formel'], V, 46, 'Im Möbelhaus', C3,
     '''Der Profilverlauf einer Liege wird durch die Funktionen $f$ (obere Kante) und $g$ (untere Kante) beschrieben ($x$, $f(x)$, $g(x)$ in m). Beide Graphen beginnen im Ursprung und verlaufen oberhalb der $x$-Achse. Oben endet die Liege in der Höhe $[[o.c]]$ m: Der Graph von $f$ erreicht diese Höhe bei $x = [[o.a]]$, der Graph von $g$ erst bei $x = [[o.b]]$. Zwischen $x = [[o.a]]$ und $x = [[o.b]]$ bildet die waagrechte Strecke in der Höhe $[[o.c]]$ m den oberen Abschluss.

Kreuzen Sie die Formel für den Inhalt $A$ der Profilfläche an.''',
     'Bis $x = [[o.a]]$ liegt die Fläche zwischen $f$ und $g$. Danach: Rechteck bis zur Höhe $[[o.c]]$ ohne die Fläche unter $g$.',
     'Erster Teil: Fläche zwischen den Graphen bis $[[o.a]]$. Zweiter Teil: Rechteck mit Breite $[[o.b]] - [[o.a]]$ und Höhe $[[o.c]]$, davon die Fläche unter $g$ abgezogen: [[o.A]].',
     mist=[('C', 'Bis $b$ zwischen $f$ und $g$ integriert.', 'Der Graph von $f$ endet bei $x = [[o.a]]$ – danach ist die obere Begrenzung die waagrechte Strecke.')])

# ---------------------------------------------------------------- Modell-Kuh c) (1 aus 4)
V = []
for t1, t2, t3, t4, h in grid([0.5, 0.4, 0.6, 0.3], [1, 1.2, 0.8], [6.5, 6, 7, 5.5], [8, 7.5, 8.5, 9], [3.5, 3, 4, 2.5, 3.2], n=400):
    if not (t1 < t2 < t3 < t4):
        continue
    A = h * ((t4 - t1) + (t3 - t2)) / 2
    addmc(V, [f'rund ${r(A, 2)}$ kg', f'rund ${r(h * (t4 - t1), 2)}$ kg', f'rund ${r(h * (t3 - t2), 2)}$ kg', f'rund ${r(h * (t4 - t1) / 2, 2)}$ kg'],
          t1=dm(t1), t2=dm(t2), t3=dm(t3), t4=dm(t4), h=dm(h))
G.mc('modell-kuh-milchmenge-trapez', 'ms_modell-kuh-c', 'Modell-Kuh', 1, 3, TAGS + ['trapez', 'gesamtaenderung'], V, 47, 'Modell-Kuh', C3,
     '''Der Milchfluss während eines Melkvorgangs (in kg/min) wird durch einen Streckenzug in Form eines Trapezes modelliert ($t$ in min): Er steigt von $0$ zur Zeit $t = [[o.t1]]$ linear auf $[[o.h]]$ kg/min zur Zeit $t = [[o.t2]]$, bleibt bis $t = [[o.t3]]$ konstant und fällt dann linear auf $0$ zur Zeit $t = [[o.t4]]$.

Kreuzen Sie die insgesamt gemolkene Milchmenge an.''',
     'Die Milchmenge ist die Fläche unter dem Graphen des Milchflusses – hier ein Trapez.',
     'Trapez mit den parallelen Seiten $[[o.t4]] - [[o.t1]]$ und $[[o.t3]] - [[o.t2]]$ und der Höhe $[[o.h]]$: $\\frac{([[o.t4]] - [[o.t1]]) + ([[o.t3]] - [[o.t2]])}{2} \\cdot [[o.h]]$ ergibt [[o.A]].',
     mist=[('B', 'Rechteck statt Trapez gerechnet.', 'An- und Abstieg sind schräg – dort ist nur ein Dreieck unter dem Graphen.')])

# ---------------------------------------------------------------- Der Genfer See b) (Lückentext)
V = []
for tmin, half, M, Am in grid([2, 3, 4, 5], [22, 24, 25, 26], [18, 16, 20], [15, 14, 12], n=400):
    tmax = tmin + half
    R = G.R
    a0 = tmin + R.choice([1, 2])
    b0 = tmax - R.choice([1, 2, 3])
    tw = tmin + half / 2
    TT = [f'$F$ ist im Intervall $[{a0};\\ {b0}]$ monoton steigend', f'$F$ ist im Intervall $[{tmin + 1};\\ {tmax - 1}]$ positiv gekrümmt',
          f'$F$ hat die Stelle mit dem größten Anstieg im Intervall $[{tmax - 2};\\ {tmax + 2}]$']
    FF = [f'$F$ hat eine Maximumstelle im Intervall $[{tmax - 2};\\ {tmax + 2}]$', f'$F$ ist im Intervall $[{tmax + 3};\\ 48]$ monoton fallend',
          f'$F$ hat die Stelle mit dem größten Anstieg im Intervall $[{round(tw) - 2};\\ {round(tw) + 2}]$', f'$F$ ist im Intervall $[0;\\ {tmin}]$ positiv gekrümmt']
    if tmax + 3 >= 48:
        continue
    t_ = R.choice(TT)
    f1, f2 = R.sample(FF, 2)
    addgap(V, ['die in $48$ Stunden abgeflossene Wassermenge in m³', 'die mittlere Durchflussrate in m³/h', 'die Änderung der Durchflussrate in m³/h'],
           [t_, f1, f2], tmin=tmin, tmax=tmax, M=M, Am=Am, P=2 * half,
           fx=f'{M}-{Am}\\cos({e(math.pi / half)}(x-{tmin}))', ym=M + Am + 4)
G.gap('genfer-see-durchflussrate-stammfunktion', 'ms_genfer-see-b', 'Der Genfer See', 2, 4, TAGS + ['stammfunktion', 'interpretation'], V, 48, 'Der Genfer See', C3,
      f'''Die Durchflussrate des Wassers beim Abfluss eines Sees innerhalb von $48$ Stunden wird durch

$f(t) = \\left([[o.M]] - [[o.Am]] \\cdot \\cos\\left(\\frac{{2\\pi}}{{[[o.P]]}} \\cdot (t - [[o.tmin]])\\right)\\right) \\cdot 10^5$

beschrieben ($t$ in h, $f(t)$ in m³/h; siehe Abbildung, Werte in $10^5$ m³/h). $f$ hat bei $t = [[o.tmin]]$ ein Minimum und bei $t = [[o.tmax]]$ ein Maximum. $F$ ist eine Stammfunktion von $f$.

{GAPTXT}

Mit $\\int_0^{{48}} f(t) \\,\\mathrm{{d}}t$ wird **(1)** berechnet, und es gilt: **(2)**.''',
      '$F\' = f > 0$: $F$ steigt überall. Wo $f$ steigt, ist $F$ positiv gekrümmt; das Maximum von $f$ ist die Stelle des größten Anstiegs von $F$.',
      'Das Integral einer Durchflussrate über die Zeit ist eine Wassermenge (m³). Da $f$ überall positiv ist, hat $F$ keine Extremstellen und fällt nirgends; der größte Anstieg von $F$ liegt beim Maximum von $f$ ($t = [[o.tmax]]$).',
      figs=funcfig('Durchflussrate: Minimum am Anfang, Maximum nach etwa einem Tag, danach wieder Abnahme; stets positiv.', [('fx', 'f')], ('0', '48'), ('0', 'o.ym')))

# ---------------------------------------------------------------- Flussläufe und Pegelstände b) (Lückentext)
V = []
for B, b, D, d, L in grid([35, 30, 40, 36], [30, 25, 32, 28], [3, 2.5, 3.5, 4], [2.5, 2, 3], [100, 50, 200, 150], n=400):
    if not (B > b + 2 and D > d):
        continue
    A = 2 / 3 * (D * B - d * b)
    addgap(V, ['das Volumen des auszubaggernden Materials in m³', 'den Inhalt der Querschnittsfläche des neuen Flussbetts in m²', 'den Inhalt der auszubaggernden Querschnittsfläche in m²'],
           [f'rund ${r(A * L, 0)}$ m³', f'rund ${r(A * L / 2, 0)}$ m³', f'rund ${r(2 / 3 * D * B * L, 0)}$ m³'], B=B, b=b, hB=dm(B / 2), hb=dm(b / 2), D=dm(D), d=dm(d), L=L)
G.gap('flussbett-ausbaggern-volumen', 'ms_flusslaeufe-b', 'Flussläufe und Pegelstände', 3, 5, TAGS + ['volumen', 'quadratische-funktion'], V, 49, 'Flussläufe und Pegelstände', C3,
      f'''Ein geradliniger Flussabschnitt soll verbreitert und vertieft werden. Im Querschnitt ($x$, $y$ in m) ist $f$ die Profillinie des ursprünglichen Flussbetts (Breite $[[o.b]]$ m, Tiefe $[[o.d]]$ m) und $h$ die des neuen (Breite $[[o.B]]$ m, Tiefe $[[o.D]]$ m). $f$ und $h$ sind quadratische Funktionen mit zur $y$-Achse symmetrischen Graphen und verlaufen unterhalb der $x$-Achse. Ein Teilstück der Länge $L = [[o.L]]$ m wird ausgebaggert.

Betrachtet wird $2 \\cdot \\left| \\int_0^{{[[o.hB]]}} h(x) \\,\\mathrm{{d}}x - \\int_0^{{[[o.hb]]}} f(x) \\,\\mathrm{{d}}x \\right| \\cdot L$.

{GAPTXT}

Der Ausdruck beschreibt **(1)**; sein Wert beträgt **(2)**.''',
      'Die Integrale sind (negative) Flächen der halben Querschnitte; ihre Differenz ist die halbe zusätzliche Querschnittsfläche. Mal $L$ ergibt ein Volumen.',
      'Für eine Parabel durch die Randpunkte mit Tiefe $T$ und Breite $W$ ist die Fläche zwischen Graph und $x$-Achse $\\frac{2}{3} \\cdot T \\cdot W$. Ausgebaggerte Querschnittsfläche: $\\frac{2}{3} \\cdot ([[o.D]] \\cdot [[o.B]] - [[o.d]] \\cdot [[o.b]])$, mal $L$ ergibt das Volumen in m³.', calc=True)

# ---------------------------------------------------------------- Stausee a) (Lückentext)
V = []
for z, k, V0, T, (p, q) in grid([2.5, 2, 3], [4, 5, 3, 6], [1.5, 2, 1.2, 2.4], [4, 3, 2], [(1, 2), (0.5, 1.5), (0, 1), (3.2, 3.8), (2.6, 3.4), (1.5, 2.2)], n=400):
    u = lambda t: k * t * (t - z) * (t - 4)
    if T > 4 or q > 4:
        continue
    us = [u(p + (q - p) * i / 20) for i in range(21)]
    if min(us) > 0.05:
        verb, ok = 'zunimmt', f'$u(t) > 0$ für alle $t \\in [{dm(p)};\\ {dm(q)}]$'
        bad = f'$u(t) < 0$ für alle $t \\in [{dm(p)};\\ {dm(q)}]$'
    elif max(us) < -0.05:
        verb, ok = 'abnimmt', f'$u(t) < 0$ für alle $t \\in [{dm(p)};\\ {dm(q)}]$'
        bad = f'$u(t) > 0$ für alle $t \\in [{dm(p)};\\ {dm(q)}]$'
    else:
        continue
    addgap(V, [f'das Wasservolumen nach ${T}$ h in m³', f'die Zunahme des Wasservolumens in den ersten ${T}$ h in m³', 'die mittlere Änderungsrate des Wasservolumens in m³/h'],
           [ok, bad, f'$u({dm(p)}) = u({dm(q)})$'], z=dm(z), k=k, V0=dm(V0), T=T, p=dm(p), q=dm(q), verb=verb,
           ux=f'{k}x(x-{e(z)})(x-4)', ymin=-math.ceil(k * 4), ymax=math.ceil(k * 4))
G.gap('stausee-volumen-aenderungsrate-deuten', 'ms_stausee-a', 'Stausee', 2, 4, TAGS + ['interpretation', 'gesamtaenderung'], V, 50, 'Stausee', C3,
      f'''Zu Beginn einer Beobachtung beträgt das Wasservolumen in einem Stausee $[[o.V0]] \\cdot 10^8$ m³. Die momentane Änderungsrate des Wasservolumens wird im Zeitintervall $[0;\\ 4]$ durch

$u(t) = [[o.k]] \\cdot 10^5 \\cdot t \\cdot (t - [[o.z]]) \\cdot (t - 4)$

beschrieben ($t$ in h, $u(t)$ in m³/h; siehe Abbildung, Werte in $10^5$ m³/h).

{GAPTXT}

Mit $[[o.V0]] \\cdot 10^8 + \\int_0^{{[[o.T]]}} u(t) \\,\\mathrm{{d}}t$ wird **(1)** berechnet. Dass das Wasservolumen im Intervall $[[[o.p]];\\ [[o.q]]]$ [[o.verb]], folgt aus **(2)**.'''.replace('$[[[o.p]];', '$\\left[ [[o.p]];').replace('[[o.q]]]$ [[o.verb]]', '[[o.q]] \\right]$ [[o.verb]]'),
      'Anfangsvolumen plus Gesamtänderung ergibt das Volumen zu einem späteren Zeitpunkt. Das Volumen nimmt zu, wo die Änderungsrate positiv ist.',
      'Der Ausdruck ist das Volumen nach $[[o.T]]$ h (Anfangswert plus Zunahme). Das Vorzeichen von $u$ im Intervall entscheidet, ob das Volumen zu- oder abnimmt.',
      figs=funcfig('Graph der Änderungsrate u: positiv zwischen 0 und z, negativ zwischen z und 4.', [('ux', 'u')], ('0', '4'), ('o.ymin', 'o.ymax')))

# ---------------------------------------------------------------- Bastelarbeit im Kindergarten b) (1 aus 4)
V = []
for a, b, c, p, q in grid([0.5, 0.4, 0.6], [1.8, 1.6, 2, 1.5], [5, 4.5, 5.5, 6], [0.8, 1, 0.6], [1, 0.5, 1.5], n=400):
    A2, B2, C2 = -a, b - p, c - q
    disc = B2 * B2 - 4 * A2 * C2
    X = (-B2 - math.sqrt(disc)) / (2 * A2)
    if X <= 0:
        continue
    x0 = math.sqrt(X)
    f = lambda x: -a * x ** 4 + b * x ** 2 + c
    gg = lambda x: p * x ** 2 + q
    I = integ(lambda x: f(x) - gg(x), -x0, x0, 400)
    addmc(V, [f'$A \\approx {r(I, 2)}$ cm²', f'$A \\approx {r(integ(f, -x0, x0, 400), 2)}$ cm²', f'$A \\approx {r(I / 2, 2)}$ cm²', f'$A \\approx {r(2 * I, 2)}$ cm²'],
          a=dm(a), b=dm(b), c=dm(c), p=dm(p), q=dm(q), fx=f'-{e(a)}x^4+{e(b)}x^2+{e(c)}', gx=f'{e(p)}x^2+{e(q)}', xr=round(x0 + 0.3, 2), ym=math.ceil(c + b * b / (4 * a)) + 1)
G.mc('bastelarbeit-katzenkopf-flaeche', 'ms_bastelarbeit-kiga-b', 'Bastelarbeit im Kindergarten', 2, 4, TAGS + ['flaeche-zwischen-graphen', 'symmetrie'], V, 51, 'Bastelarbeit im Kindergarten', C3,
     '''Katzenköpfe aus Modelliermasse werden mit einer Ausstechform gestaltet. Ihre Begrenzungslinien werden durch die Graphen der Funktionen $f$ und $g$ beschrieben:

$f(x) = -[[o.a]] \\cdot x^4 + [[o.b]] \\cdot x^2 + [[o.c]]$ und $g(x) = [[o.p]] \\cdot x^2 + [[o.q]]$ ($x$, $f(x)$, $g(x)$ in cm)

Die Ausstechform ist die von beiden Graphen eingeschlossene Fläche (siehe Abbildung). Kreuzen Sie ihren Inhalt $A$ an.''',
     'Schnittstellen aus $f(x) = g(x)$ (Substitution $u = x^2$), dann $\\int (f(x) - g(x)) \\,\\mathrm{d}x$ zwischen den beiden Schnittstellen.',
     'Die Schnittstellen liegen symmetrisch bei $\\pm x_0$. $A = \\int_{-x_0}^{x_0} (f(x) - g(x)) \\,\\mathrm{d}x$: [[o.A]].',
     figs=funcfig('Katzenkopf: oben der Graph von f mit zwei „Ohren“, unten die Parabel g; sie schneiden einander symmetrisch.', [('fx', 'f'), ('gx', 'g', True)], ('-o.xr', 'o.xr'), ('0', 'o.ym')), calc=True,
     mist=[('B', 'Fläche unter $f$ statt zwischen den Graphen berechnet.', 'Die untere Begrenzung ist der Graph von $g$, nicht die $x$-Achse.'),
           ('C', 'Nur eine Hälfte berechnet.', 'Die Form reicht von $-x_0$ bis $x_0$.')])

# ---------------------------------------------------------------- Gewitter c) (★★, Lückentext)
V = []
for a, b, t0, (t1, t2) in grid([6, 5, 7, 8], [3, 4, 2.5, 3.5], [0.85, 0.9, 0.8, 0.75], [(1.25, 1.5), (1, 1.25), (0.25, 0.5), (1.4, 1.6), (0.5, 0.75)], n=400):
    Tp = lambda t: a * (t - t0) ** 3 + b * (t - t0)
    I = integ(Tp, t1, t2, 200)
    if abs(I) < 0.15:
        continue
    addgap(V, ['eine Minimumstelle', 'eine Maximumstelle', 'eine Wendestelle'],
           [f'rund ${r(I, 2)}$ °C', f'rund ${r(Tp(t2) - Tp(t1), 2)}$ °C', f'rund ${r(Tp(t2) * (t2 - t1), 2)}$ °C'],
           a=a, b=dm(b), t0=dm(t0), t1=dm(t1), t2=dm(t2), tx=f'{a}(x-{t0})^3+{e(b)}(x-{t0})')
G.gap('gewitter-stammfunktion-temperaturaenderung', 'ms_gewitter-c-ir52', 'Gewitter', 2, 4, TAGS + ['stammfunktion', 'gesamtaenderung'], V, 52, 'Gewitter', C3,
      f'''Die momentane Änderungsrate der Temperatur während eines Gewitternachmittags wird durch

$T\'(t) = [[o.a]] \\cdot (t - [[o.t0]])^3 + [[o.b]] \\cdot (t - [[o.t0]])$

beschrieben ($t$ in h, $T\'(t)$ in °C/h; siehe Abbildung). $T\'$ hat an der Stelle $t_0 = [[o.t0]]$ eine Nullstelle und ist streng monoton steigend.

{GAPTXT}

Jede Stammfunktion von $T\'$ hat an der Stelle $t_0$ **(1)**, und im Zeitintervall $[[[o.t1]];\\ [[o.t2]]]$ ändert sich die Temperatur um **(2)**.'''.replace('$[[[o.t1]];', '$\\left[ [[o.t1]];').replace('[[o.t2]]]$ ändert', '[[o.t2]] \\right]$ ändert'),
      'An einer Nullstelle mit Vorzeichenwechsel von $-$ nach $+$ der Ableitung hat die Stammfunktion einen Tiefpunkt. Die Temperaturänderung ist das Integral von $T\'$.',
      '$T\'$ wechselt bei $t_0$ von negativ zu positiv – jede Stammfunktion fällt vorher und steigt nachher: Minimumstelle. (2) $\\int_{[[o.t1]]}^{[[o.t2]]} T\'(t) \\,\\mathrm{d}t$ (negativ: Abkühlung).',
      figs=funcfig('Steigender Graph von T\', der bei t_0 die Zeitachse schneidet.', [('tx', "T''")], ('0', '1.7'), ('-8', '10')), calc=True)

# ---------------------------------------------------------------- Ausstellungshalle b) (Lückentext)
V = []
for y0, xs, ys, X, k in grid([3, 2.5, 3.5], [6, 5, 7], [5, 4.5, 5.5], [9, 10, 8.5], [0.2, 0.15, 0.25, 0.3], n=400):
    if X <= xs + 1:
        continue
    m = (ys - y0) / xs
    f1 = lambda x: y0 + m * x
    g1 = lambda x: ys + m * (x - xs) - k * (x - xs) ** 2
    A = integ(f1, 0, xs, 200) + integ(g1, xs, X, 200)
    W = integ(lambda x: f1(x) + g1(x), 0, X, 200)
    W3 = integ(f1, 0, X, 200) + integ(g1, xs, X, 200)
    if not spread([A, W, W3]):
        continue
    addgap(V, ['Ein Integral über $[0;\\ 6]$ und eines über $[6;\\ 9]$ dürfen nicht zu einem Integral über $[0;\\ 9]$ mit der Summe der Funktionen zusammengefasst werden.'.replace('6', str(xs)).replace('9', dm(X)),
               'Die Fläche unter $g_1$ hätte von der Fläche unter $f_1$ abgezogen werden müssen.',
               'Die beiden Teilflächen hätten multipliziert statt addiert werden müssen.'],
           [f'rund ${r(A, 1)}$ m²', f'rund ${r(W, 1)}$ m²', f'rund ${r(W3, 1)}$ m²'],
           y0=dm(y0), xs=xs, ys=dm(ys), X=dm(X), m=r(m, 4), k=dm(k), mm=dm(round(m, 4)))
G.gap('ausstellungshalle-integral-fehler', 'ms_ausstellungshalle-b', 'Ausstellungshalle', 2, 4, TAGS + ['integrationsregeln', 'flaeche'], V, 53, 'Ausstellungshalle', C3,
      f'''Die verglaste Seitenfläche einer Ausstellungshalle wird oben im Intervall $[0;\\ [[o.xs]]]$ durch den Graphen der linearen Funktion $f_1$ und im Intervall $[[[o.xs]];\\ [[o.X]]]$ durch den Graphen von $g_1$ begrenzt, unten durch die $x$-Achse ($x$, $y$ in m):

$f_1(x) = [[o.y0]] + [[o.m]] \\cdot x$, $\\quad g_1(x) = [[o.ys]] + [[o.m]] \\cdot (x - [[o.xs]]) - [[o.k]] \\cdot (x - [[o.xs]])^2$

Jemand berechnet: $A = \\int_0^{{[[o.xs]]}} f_1(x) \\,\\mathrm{{d}}x + \\int_{{[[o.xs]]}}^{{[[o.X]]}} g_1(x) \\,\\mathrm{{d}}x = \\int_0^{{[[o.X]]}} (f_1(x) + g_1(x)) \\,\\mathrm{{d}}x$

{GAPTXT}

Der Fehler besteht darin: **(1)** Richtig berechnet beträgt der Flächeninhalt **(2)**.'''.replace('$[[[o.xs]];', '$\\left[ [[o.xs]];').replace('[[o.X]]]$ durch', '[[o.X]] \\right]$ durch'),
      'Die Summenregel $\\int_a^b (f + g) = \\int_a^b f + \\int_a^b g$ gilt nur bei **gleichen** Integrationsgrenzen.',
      'Das erste Gleichheitszeichen ist richtig, das zweite falsch: Die Integrale haben verschiedene Grenzen. Richtig ist $A = \\int_0^{[[o.xs]]} f_1(x) \\,\\mathrm{d}x + \\int_{[[o.xs]]}^{[[o.X]]} g_1(x) \\,\\mathrm{d}x$.', calc=True)

# ---------------------------------------------------------------- Flugzeuge (2) a) (Lückentext)
f1 = lambda x: 50 / 3 * x ** 3 - 10 * x ** 2 + 28 / 15 * x
f2 = lambda x: 2 / 15 * (1 - x)
gw = lambda x: 0.051 * x ** 4 - 0.142 * x ** 3 + 0.176 * x ** 2 + 0.063 * x - 0.148 * math.sqrt(x)
V = []
for x1, x2, L in grid([0.1, 0.05, 0.12, 0.08, 0.15], [0.7, 0.6, 0.75, 0.65, 0.8], [5, 4, 4.5, 5.5, 6], n=300):
    A = integ(f1, x1, 0.2, 200) + integ(f2, 0.2, x2, 200) - integ(gw, x1, x2, 400)
    Aw = integ(f1, x1, 0.2, 200) + integ(f2, 0.2, x2, 200) + integ(gw, x1, x2, 400)
    Vl = A * L * 1000
    xs1, xs2 = dm(x1), dm(x2)
    addgap(V, [f'$A = {INT(xs1, "0{,}2", "f_1(x)")} + {INT("0{,}2", xs2, "f_2(x)")} - {INT(xs1, xs2, "g(x)")}$',
               f'$A = {INT(xs1, "0{,}2", "f_1(x)")} + {INT("0{,}2", xs2, "f_2(x)")} + {INT(xs1, xs2, "g(x)")}$',
               f'$A = {INT(xs1, xs2, "(f_1(x) + f_2(x) - g(x))")}$'],
           [f'rund ${r(Vl, 0)}$ L', f'rund ${r(Aw * L * 1000, 0)}$ L', f'rund ${r(A * L, 3)}$ L'], x1=xs1, x2=xs2, L=dm(L))
G.gap('kleinflugzeug-tankvolumen-querschnitt', 'ms_flugzeuge2-a', 'Flugzeuge (2)', 3, 6, TAGS + ['flaeche-zwischen-graphen', 'volumen'], V, 54, 'Flugzeuge (2)', C3,
      f'''Der Querschnitt eines Flügels eines Kleinflugzeugs wird durch die Graphen der Funktionen $f_1$, $f_2$ (oben) und $g$ (unten) modelliert ($x$ und alle Funktionswerte in m):

$f_1(x) = \\frac{{50}}{{3}} \\cdot x^3 - 10 \\cdot x^2 + \\frac{{28}}{{15}} \\cdot x$ mit $0 \\le x \\le 0{{,}}2$

$f_2(x) = \\frac{{2}}{{15}} \\cdot (1 - x)$ mit $0{{,}}2 \\le x \\le 1$

$g(x) = 0{{,}}051 x^4 - 0{{,}}142 x^3 + 0{{,}}176 x^2 + 0{{,}}063 x - 0{{,}}148 \\sqrt{{x}}$ mit $0 \\le x \\le 1$ (verläuft unterhalb der $x$-Achse)

Im Flügel befindet sich ein Tank zwischen der Vorderkante $x_1 = [[o.x1]]$ und der Hinterkante $x_2 = [[o.x2]]$; seine Länge (Flügeltiefe) beträgt $L = [[o.L]]$ m.

{GAPTXT}

Für den Inhalt $A$ der Querschnittsfläche des Tanks gilt **(1)**, und das Volumen des Tanks beträgt **(2)**.''',
      'Oben wechselt die Begrenzung bei $x = 0{,}2$ von $f_1$ zu $f_2$. Unten liegt $g$ unterhalb der Achse – „oben minus unten“. $1$ m³ $= 1000$ L.',
      'Querschnitt: Fläche zwischen der oberen Begrenzung ($f_1$, dann $f_2$) und $g$ von $x_1$ bis $x_2$. Volumen $V = A \\cdot L$ in m³, mal $1000$ ergibt Liter.', calc=True)

# ---------------------------------------------------------------- Spirometrie a) (Lückentext)
V = []
for h, Vv in grid([3, 2.5, 2, 3.5, 1.5, 4], [0.5, 0.6, 0.8, 0.4, 1, 0.7], n=300):
    I = integ(lambda t: t * (t - h) * (t - 2 * h), 0, h, 200)
    addgap(V, ['das eingeatmete Luftvolumen in L', 'die maximale Durchflussrate in L/s', 'die mittlere Durchflussrate beim Einatmen in L/s'],
           [f'$a \\approx {r(Vv / I, 4)}$', f'$a \\approx {r(I / Vv, 4)}$', f'$a \\approx {r(-Vv / I, 4)}$'], h=dm(h), H=dm(2 * h), Vv=dm(Vv))
G.gap('spirometrie-durchflussrate-parameter', 'ms_spirometrie-a', 'Spirometrie', 3, 4, TAGS + ['parameter', 'interpretation'], V, 55, 'Spirometrie', C3,
      f'''In einem Modell wird die Durchflussrate der Atemluft durch die Funktion $Q$ beschrieben:

$Q(t) = a \\cdot t \\cdot (t - [[o.h]]) \\cdot (t - [[o.H]])$

$t$ … Zeit in s ($t = 0$: Beginn des Einatmens), $Q(t)$ … Durchflussrate in L/s, $a$ … Parameter

Im Intervall $[0;\\ [[o.h]]]$ wird eingeatmet ($Q(t) > 0$), danach ausgeatmet. Es gilt $\\int_0^{{[[o.h]]}} Q(t) \\,\\mathrm{{d}}t = [[o.Vv]]$.

{GAPTXT}

Der Inhalt der Fläche zwischen dem Graphen von $Q$ und der Zeitachse im Intervall $[0;\\ [[o.h]]]$ beschreibt **(1)**, und für den Parameter gilt **(2)**.''',
      'Integral einer Durchflussrate (L/s) über die Zeit (s) ergibt ein Volumen (L). Für $a$: das Integral mit $a$ als Faktor berechnen und gleich $[[o.Vv]]$ setzen.',
      '$\\int_0^{[[o.h]]} a \\cdot t (t - [[o.h]])(t - [[o.H]]) \\,\\mathrm{d}t = a \\cdot I$ mit $I = \\int_0^{[[o.h]]} t (t - [[o.h]])(t - [[o.H]]) \\,\\mathrm{d}t > 0$; aus $a \\cdot I = [[o.Vv]]$ folgt $a = \\frac{[[o.Vv]]}{I}$.', calc=True)
