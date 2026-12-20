"""SRDP Integralrechnung, S. 17–37."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Integralrechnung'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=5757)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=5758)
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


def INT(a, b, body='f(x)'):
    return f'\\int_{{{a}}}^{{{b}}} {body} \\,\\mathrm{{d}}x'


# ---------------------------------------------------------------- Vergleich bestimmter Integrale a) (AHS, 2 aus 5)
V = []
ROOTS = [(-5, -1, 1), (-5, 0, 1), (-6, -1, 2), (-5, -2, 1), (-4, -1, 1), (-5, -1, 0), (-3, -1, 1), (-6, -2, 1), (-5, 1), (-1, 1), (-5, -1), (-2, 2), (-4, 1)]


def polytxt(lead, roots):
    s = '' if lead == 1 else ('-' if lead == -1 else dm(lead) + ' \\cdot ')
    for z in roots:
        s += '(x' + (f' + {-z}' if z < 0 else (f' - {z}' if z > 0 else '')) + ')' if z != 0 else 'x'
    return f'$f(x) = {s}$'


for (a, b, c), seed in grid([(-5, -1, 1), (-4, -1, 1), (-5, -2, 0), (-6, -1, 1), (-3, -1, 2), (-5, 0, 2)], range(12), n=200):
    R = G.R
    cands = []
    for roots in ROOTS:
        for lead in (1, -1, 0.5, -0.5, 2):
            fn = lambda x, roots=roots, lead=lead: lead * math.prod(x - z for z in roots)
            I = integ(fn, b, c, 200)
            if abs(I) > 0.3:
                cands.append((polytxt(lead, roots), I < 0))
    R.shuffle(cands)
    T = list(dict.fromkeys(s for s, t in cands if t))
    F = list(dict.fromkeys(s for s, t in cands if not t))
    V.append({'R1': T[0], 'R2': T[1], 'F1': F[0], 'F2': F[1], 'F3': F[2], 'a': a, 'b': b, 'c': c})
GA.mc2('integrale-vergleichen-vorzeichen', 'ms_vergleich-integrale-a', 'Vergleich bestimmter Integrale', 3, 4, ['integral', 'flaeche', 'polynomfunktion'], V, 17,
       'Vergleich bestimmter Integrale', ['AN 4.3'],
       '''Gegeben sind fünf Polynomfunktionen in Linearfaktorform.

Kreuzen Sie die beiden Funktionen an, für die gilt: $\\int_{[[o.a]]}^{[[o.b]]} f(x) \\,\\mathrm{d}x > \\int_{[[o.a]]}^{[[o.c]]} f(x) \\,\\mathrm{d}x$.''',
       'Zerlegen Sie: $\\int_{[[o.a]]}^{[[o.c]]} f = \\int_{[[o.a]]}^{[[o.b]]} f + \\int_{[[o.b]]}^{[[o.c]]} f$. Die Ungleichung gilt genau dann, wenn $\\int_{[[o.b]]}^{[[o.c]]} f(x) \\,\\mathrm{d}x < 0$ ist.',
       'Die Ungleichung ist gleichwertig zu $\\int_{[[o.b]]}^{[[o.c]]} f(x) \\,\\mathrm{d}x < 0$ – die Fläche unterhalb der $x$-Achse überwiegt dort. Das Vorzeichen von $f$ zwischen den Nullstellen folgt aus den Linearfaktoren und dem Leitkoeffizienten.', nR=2, nF=3)

# ---------------------------------------------------------------- Zeichnen eines Funktionsgraphen a) (AHS, 1 aus 4)
V = []
for y0, x1, I in grid([-1, -2, 1, -1.5, 2, 0.5], [-1, -2, -3], [2.5, 3, 4, -1, 1.5, 5, 2, -2], n=300):
    L = y0 * (x1 + 4) + y0 * (-x1) / 2
    Rr = I - L
    m = Rr / 8
    if abs(m) < 0.05 or abs(m * 4) > 4.5:
        continue
    addmc(V, [f'$f(x) = {r(m, 3)} \\cdot x$', f'$f(x) = {r(I / 8, 3)} \\cdot x$', f'$f(x) = {r(Rr / 4, 3)} \\cdot x$', f'$f(x) = {r((I + L) / 8, 3)} \\cdot x$'],
          y0=dm(y0), x1=x1, I=dm(I))
GA.mc('integral-abschnittsweise-linear-ergaenzen', 'ms_zeichnen-funktionsgraph-a', 'Zeichnen eines Funktionsgraphen', 3, 3, ['integral', 'lineare-funktion', 'flaeche'], V, 26,
      'Zeichnen eines Funktionsgraphen', ['AN 4.3'],
      '''Die abschnittsweise lineare Funktion $f$ ist auf dem Intervall $[-4;\\ 4]$ definiert. Im Intervall $[-4;\\ 0]$ verläuft ihr Graph geradlinig von $(-4 \\mid [[o.y0]])$ nach $([[o.x1]] \\mid [[o.y0]])$ und von dort geradlinig zum Ursprung $(0 \\mid 0)$.

Es gilt: $\\int_{-4}^{4} f(x) \\,\\mathrm{d}x = [[o.I]]$

Im Intervall $[0;\\ 4]$ ist $f$ eine lineare Funktion durch den Ursprung. Kreuzen Sie die zutreffende Funktionsgleichung an.''',
      'Berechnen Sie zuerst $\\int_{-4}^{0} f(x) \\,\\mathrm{d}x$ (Rechteck plus Dreieck, Vorzeichen beachten). Für $f(x) = k \\cdot x$ gilt $\\int_0^4 f(x) \\,\\mathrm{d}x = 8k$.',
      'Linker Teil: $([[o.y0]]) \\cdot ([[o.x1]] + 4) + \\frac{1}{2} \\cdot ([[o.y0]]) \\cdot (0 - ([[o.x1]]))$. Der Rest bis $[[o.I]]$ muss im Intervall $[0;\\ 4]$ liegen; aus $8k = $ Rest folgt [[o.A]].',
      mist=[('B', 'Das linke Teilintegral vergessen.', 'Das Gesamtintegral setzt sich aus dem Teil über $[-4;\\ 0]$ und dem über $[0;\\ 4]$ zusammen.'),
            ('C', 'Dreiecksfläche ohne den Faktor $\\frac{1}{2}$ berechnet.', 'Der Graph von $k \\cdot x$ bildet mit der Achse ein Dreieck: $\\frac{1}{2} \\cdot 4 \\cdot 4k = 8k$.')])

# ---------------------------------------------------------------- Baumhaus b) (1 aus 4)
V = []
for a, b, c, L in grid([0.003, 0.0028, 0.0032, 0.0029, 0.0031], [0.164, 0.16, 0.17, 0.155, 0.168], [2.25, 2.2, 2.3, 2.1, 2.4], [40], n=400):
    f = lambda x: -a * x ** 3 + b * x ** 2 - c * x + L
    vals = [f(x / 4) for x in range(4 * L + 1)]
    if max(vals) > L + 0.5 or min(vals) < 5:
        continue
    A = integ(f, 0, L)
    p = (1 - A / L ** 2) * 100
    addmc(V, [f'um rund ${r(p, 1)}\\,\\%$', f'um rund ${r(A / L ** 2 * 100, 1)}\\,\\%$', f'um rund ${r((L ** 2 - A) / A * 100, 1)}\\,\\%$', f'um rund ${r((L - f(L)) / L * 100, 1)}\\,\\%$'],
          a=dm(a), b=dm(b), c=dm(c), L=L, fx=f'-{e(a)}x^3+{e(b)}x^2-{e(c)}x+{L}')
G.mc('baumhaus-fensterflaeche-prozent', 'ms_baumhaus-b', 'Baumhaus', 1, 4, TAGS + ['flaeche', 'prozent'], V, 28, 'Baumhaus', C3,
     '''Die Fenster eines Baumhauses sollen eine spezielle Form haben: unten durch die $x$-Achse, links und rechts durch senkrechte Strecken bei $x = 0$ und $x = [[o.L]]$ und oben durch den Graphen der Funktion $f$ begrenzt (siehe Abbildung).

$f(x) = -[[o.a]] \\cdot x^3 + [[o.b]] \\cdot x^2 - [[o.c]] \\cdot x + [[o.L]]$ mit $0 \\le x \\le [[o.L]]$ ($x$, $f(x)$ in cm)

Kreuzen Sie an, um wie viel Prozent diese Fensterfläche kleiner ist als die eines quadratischen Fensters mit der Seitenlänge $[[o.L]]$ cm.''',
     'Fensterfläche $A = \\int_0^{[[o.L]]} f(x) \\,\\mathrm{d}x$, Quadrat $[[o.L]]^2$. Die prozentuelle Abweichung bezieht sich auf das Quadrat.',
     '$A = \\int_0^{[[o.L]]} f(x) \\,\\mathrm{d}x$ mit Technologie; $\\left(1 - \\frac{A}{[[o.L]]^2}\\right) \\cdot 100\\,\\%$ ergibt [[o.A]].',
     figs=funcfig('Graph von f über dem Intervall von 0 bis L: Er beginnt bei der Höhe L, hat einen Tiefpunkt und einen Hochpunkt und fällt am Ende ab; die Fläche darunter ist das Fenster.', [('fx', 'f')], ('0', 'o.L'), ('0', 'o.L + 5')),
     calc=True, mist=[('B', 'Den Anteil der Fensterfläche statt der Abnahme angegeben.', 'Gefragt ist, um wie viel Prozent die Fläche **kleiner** ist: $100\\,\\% -$ Anteil.'),
                      ('C', 'Auf die Fensterfläche statt auf das Quadrat bezogen.', 'Der Vergleichswert (Grundwert) ist das quadratische Fenster.')])

# ---------------------------------------------------------------- Gewitter c) (1 aus 4)
V = []
for a, b, t0, (t1, t2) in grid([6, 5, 7, 8], [3, 4, 2.5, 3.5], [0.85, 0.9, 0.8], [(1.25, 1.5), (1, 1.5), (0.25, 0.75), (1.2, 1.6), (0.5, 1), (0, 0.5)], n=400):
    Tp = lambda t: a * (t - t0) ** 3 + b * (t - t0)
    I = integ(Tp, t1, t2, 200)
    if abs(I) < 0.2:
        continue
    addmc(V, [f'rund ${r(I, 2)}$ °C', f'rund ${r(Tp(t2) - Tp(t1), 2)}$ °C', f'rund ${r((Tp(t1) + Tp(t2)) / 2, 2)}$ °C', f'rund ${r(-I, 2)}$ °C'],
          a=a, b=dm(b), t0=dm(t0), t1=dm(t1), t2=dm(t2), tx=f'{a}(x-{t0})^3+{e(b)}(x-{t0})')
G.mc('gewitter-temperaturaenderung-integral', 'ms_gewitter-c-ir29', 'Gewitter', 2, 4, TAGS + ['gesamtaenderung', 'aenderungsrate'], V, 29, 'Gewitter', C3,
     '''Während eines Nachmittags mit Gewitter wurde die Veränderung der Temperatur ermittelt. Die momentane Änderungsrate der Temperatur wird durch

$T\'(t) = [[o.a]] \\cdot (t - [[o.t0]])^3 + [[o.b]] \\cdot (t - [[o.t0]])$

beschrieben ($t$ … Zeit seit Beginn der Messung in h, $T\'(t)$ in °C/h; siehe Abbildung). Die absolute Temperaturänderung in einem Zeitintervall $[t_1;\\ t_2]$ kann durch $\\int_{t_1}^{t_2} T\'(t) \\,\\mathrm{d}t$ berechnet werden.

Kreuzen Sie die Temperaturänderung im Zeitintervall $[[[o.t1]];\\ [[o.t2]]]$ an.'''.replace('$[[[o.t1]];', '$\\left[ [[o.t1]];').replace('[[o.t2]]]$ an', '[[o.t2]] \\right]$ an'),
     'Die Temperaturänderung ist das Integral der Änderungsrate – nicht die Differenz der Änderungsraten.',
     '$\\int_{[[o.t1]]}^{[[o.t2]]} T\'(t) \\,\\mathrm{d}t$ mit Technologie (oder mit der Stammfunktion) berechnen: [[o.A]]. Ein negativer Wert bedeutet eine Abkühlung.',
     figs=funcfig('Steigender Graph der Änderungsrate T\', der bei t_0 die Zeitachse von unten nach oben schneidet.', [('tx', "T''")], ('0', '1.7'), ('-8', '10')), calc=True,
     mist=[('B', 'Differenz der Änderungsraten berechnet.', 'Gesucht ist die Gesamtänderung $\\int T\'(t) \\,\\mathrm{d}t$, nicht $T\'(t_2) - T\'(t_1)$.')])

# ---------------------------------------------------------------- Schwimmbecken b) (Lückentext)
V = []
for p0, T0, (al, be, ga), t1 in grid([2, 3, 4], [19, 12, 15, 18, 20], [(1 / 96, 1 / 4, 35 / 24), (1 / 80, 1 / 5, 1.2), (1 / 100, 0.3, 1.8), (1 / 90, 0.25, 1.6)], [6, 5, 8, 4], n=400):
    W = lambda t: -al * t ** 3 + be * t ** 2 - ga * t
    if max(W(t / 10) for t in range(1, 10 * t1 + 1)) >= 0:
        continue
    I = -integ(W, 0, t1, 200)
    K = p0 * T0
    addgap(V, [f'$T = \\frac{{{K}}}{{p}}$', f'$T = \\frac{{{T0} \\cdot p}}{{{p0}}}$', f'$T = {K} \\cdot p$'],
           [f'rund ${r(I, 2)}$ m³', f'rund ${r(abs(W(t1)), 2)}$ m³', f'rund ${r(abs(W(t1)) * t1, 2)}$ m³'],
           p0=p0, T0=T0, t1=t1, al=f'\\frac{{1}}{{{round(1 / al)}}}', be=dm(round(be, 4)), ga=dm(round(ga, 4)) if ga != 35 / 24 else '\\frac{35}{24}')
G.gap('schwimmbecken-pumpen-verdunstung', 'ms_schwimmbecken-b-ir', 'Schwimmbecken', 2, 4, TAGS + ['indirekte-proportionalitaet', 'gesamtaenderung'], V, 30, 'Schwimmbecken', C3,
      f'''Zum Füllen eines Schwimmbeckens werden $p$ gleich starke Pumpen verwendet. Für $p = [[o.p0]]$ beträgt die Fülldauer $[[o.T0]]$ h.

Die Wassermenge nimmt durch Verdunstung und betriebsbedingte Ursachen ab. Die Funktion $W$ mit $W(t) = -[[o.al]] \\cdot t^3 + [[o.be]] \\cdot t^2 - [[o.ga]] \\cdot t$ beschreibt die momentane Änderungsrate der Wassermenge ($t$ in h, $W(t)$ in m³/h).

{GAPTXT}

Für die Fülldauer $T$ (in h) gilt **(1)**, und im Zeitintervall $[0;\\ [[o.t1]]]$ nimmt die Wassermenge um **(2)** ab.''',
      'Doppelt so viele Pumpen brauchen halb so lange (indirekte Proportionalität). Die Abnahme ist das Integral der (negativen) Änderungsrate.',
      '(1) $T \\cdot p$ ist konstant: $T \\cdot p = [[o.p0]] \\cdot [[o.T0]]$. (2) $\\int_0^{[[o.t1]]} W(t) \\,\\mathrm{d}t$ ist negativ; ihr Betrag ist die Abnahme.', calc=True)

# ---------------------------------------------------------------- Schlosspark b) (1 aus 4)
V = []
for a, b, k, h in grid([1, 1.5, 2, 0.5, 2.5], [6, 7, 8, 5, 9], [0.05, 0.04, 0.06, 0.08, 0.1], [3, 4, 5, 3.5], n=400):
    if b - a < 3:
        continue
    f = lambda x: k * (x - a) ** 2 * (b - x)
    xm = a + 2 * (b - a) / 3
    if f(xm) > h - 0.5 or f(xm) < 0.6:
        continue
    I = k * (b - a) ** 4 / 12
    addmc(V, [f'$A \\approx {r(h * b - I, 2)}$ m²', f'$A \\approx {r(h * (b - a) - I, 2)}$ m²', f'$A \\approx {r(I, 2)}$ m²', f'$A \\approx {r(h * b - f(xm) * (b - a), 2)}$ m²'],
          a=dm(a), b=b, k=dm(k), h=dm(h), fx=f'{e(k)}(x-{e(a)})^2({b}-x)', ym=h + 1)
G.mc('schlosspark-blumenbeet-rosenflaeche', 'ms_schlosspark-b', 'Schlosspark', 2, 4, TAGS + ['flaeche', 'polynomfunktion'], V, 30, 'Schlosspark', C3,
     '''Ein rechteckiges Blumenbeet mit den Eckpunkten $(0 \\mid 0)$ und $([[o.b]] \\mid [[o.h]])$ ist in einen Bereich für Rosen und einen Bereich für Tulpen unterteilt. Die Begrenzungslinie wird durch den Graphen der Funktion $f$ mit

$f(x) = [[o.k]] \\cdot (x - [[o.a]])^2 \\cdot ([[o.b]] - x)$ für $[[o.a]] \\le x \\le [[o.b]]$ ($x$, $f(x)$ in m)

beschrieben (siehe Abbildung). Die Tulpen wachsen zwischen dem Graphen und der $x$-Achse, der Rest des Beets ist für Rosen.

Kreuzen Sie den Inhalt $A$ der Rosenfläche an.''',
     'Rosenfläche = Rechteck minus Fläche unter dem Graphen von $f$.',
     '$A = [[o.b]] \\cdot [[o.h]] - \\int_{[[o.a]]}^{[[o.b]]} f(x) \\,\\mathrm{d}x$: [[o.A]].',
     figs=funcfig('Im Rechteck verläuft der Graph von f zwischen den Nullstellen a und b oberhalb der x-Achse; darüber liegt die Rosenfläche.', [('fx', 'f')], ('0', 'o.b'), ('0', 'o.ym')), calc=True,
     mist=[('B', 'Rechteckbreite nur von $a$ bis $b$ gerechnet.', 'Das Beet beginnt bei $x = 0$, die Rosenfläche reicht bis dorthin.')])

# ---------------------------------------------------------------- Seifenkisten c) (1 aus 4)
V = []
for p, q, L in grid([0.9, 1, 1.1, 1.2, 0.8, 0.95], [0.9, 1, 1.1, 1.2, 1.3], [8, 6, 9, 7, 10], n=400):
    if p * p * L < q * q * (L - 1) + 0.05 * L:
        continue
    F = p * 2 / 3 * L ** 1.5
    Gq = q * 2 / 3 * (L - 1) ** 1.5
    w = integ(lambda x: p * math.sqrt(x) - q * math.sqrt(x - 1), 1, L, 400)
    addmc(V, [f'$A \\approx {r(F - Gq, 2)}$ dm²', f'$A \\approx {r(w, 2)}$ dm²', f'$A \\approx {r(F, 2)}$ dm²', f'$A \\approx {r(F + Gq, 2)}$ dm²'],
          p=dm(p), q=dm(q), L=L, fx=f'{e(p)}\\sqrt{{x}}', gx=f'{e(q)}\\sqrt{{x-1}}', ym=math.ceil(p * math.sqrt(L)) + 1)
G.mc('seifenkiste-bemalte-flaeche-wurzelfunktionen', 'ms_seifenkisten-c', 'Seifenkisten', 2, 4, TAGS + ['flaeche-zwischen-graphen', 'wurzelfunktion'], V, 31, 'Seifenkisten', C3,
     '''Die Seitenfläche einer Seifenkiste wird bemalt. Die obere Begrenzungslinie der bemalten Fläche wird im Intervall $[0;\\ [[o.L]]]$ durch $f(x) = [[o.p]] \\cdot \\sqrt{x}$ beschrieben, die untere Begrenzungslinie im Intervall $[1;\\ [[o.L]]]$ durch $g(x) = [[o.q]] \\cdot \\sqrt{x - 1}$; zwischen $x = 0$ und $x = 1$ ist die $x$-Achse die untere Begrenzung, bei $x = [[o.L]]$ eine senkrechte Strecke ($x$, $y$ in dm; siehe Abbildung).

Kreuzen Sie den Inhalt $A$ der bemalten Fläche an.''',
     'Fläche unter $f$ über dem ganzen Intervall, davon die Fläche unter $g$ (die erst bei $x = 1$ beginnt) abziehen.',
     '$A = \\int_0^{[[o.L]]} f(x) \\,\\mathrm{d}x - \\int_1^{[[o.L]]} g(x) \\,\\mathrm{d}x$: [[o.A]].',
     figs=funcfig('Zwei Wurzelgraphen: f beginnt im Ursprung, g bei x = 1; die bemalte Fläche liegt zwischen ihnen bzw. zwischen f und der x-Achse.', [('fx', 'f'), ('gx', 'g', True)], ('0', 'o.L'), ('0', 'o.ym')),
     calc=True, mist=[('B', 'Das Stück zwischen $0$ und $1$ vergessen.', 'Zwischen $x = 0$ und $x = 1$ gehört die ganze Fläche unter $f$ dazu.')])

# ---------------------------------------------------------------- Der Grazbach c) (Lückentext)
V = []
for x1, x2, n0, m in grid([-150, -140, -160, -120], [15, 10, 20, 25], [8, 10, 12, 9], [-0.02, 0.02, 0.03, -0.01, 0.01], n=400):
    d = lambda x: n0 + m * x
    if min(d(x1), d(x2)) < 4:
        continue
    A = n0 * (x2 - x1) + m / 2 * (x2 ** 2 - x1 ** 2)
    addgap(V, [f'$A = {INT(x1, x2, "(f(x) - g(x))")}$', f'$A = {INT(x1, x2, "(g(x) - f(x))")}$', f'$A = {INT(x1, x2, "f(x)")} + {INT(x1, x2, "g(x)")}$'],
           [f'rund ${r(A, 0)}$ m²', f'rund ${r(d(x2) * (x2 - x1), 0)}$ m²', f'rund ${r(n0 * (x2 - x1), 0) if m else r(A + 100, 0)}$ m²' if abs(m) > 0 else '0'],
           x1=x1, x2=x2, n0=n0, m=dm(abs(m)), sg='+' if m > 0 else '-')
G.gap('grazbach-kanalflaeche-zwischen-graphen', 'ms_grazbach-c', 'Der Grazbach', 2, 4, TAGS + ['flaeche-zwischen-graphen'], V, 32, 'Der Grazbach', C3,
      f'''Ein Abschnitt eines Bachkanals wird in einem Vermessungsplan im Intervall $[[[o.x1]];\\ [[o.x2]]]$ durch die Graphen der Funktionen $f$ (obere Begrenzungslinie) und $g$ (untere Begrenzungslinie) modelliert ($x$, $y$ in m). Für die Breite des Kanals in $y$-Richtung gilt:

$f(x) - g(x) = [[o.n0]] [[o.sg]] [[o.m]] \\cdot x$

{GAPTXT}

Für den Inhalt der Kanalfläche gilt **(1)**; er beträgt **(2)**.'''.replace('$[[[o.x1]];', '$\\left[ [[o.x1]];').replace('[[o.x2]]]$ durch', '[[o.x2]] \\right]$ durch'),
      'Die Fläche zwischen zwei Graphen ist das Integral von „oben minus unten“.',
      '$A = \\int_{[[o.x1]]}^{[[o.x2]]} (f(x) - g(x)) \\,\\mathrm{d}x = \\int_{[[o.x1]]}^{[[o.x2]]} ([[o.n0]] [[o.sg]] [[o.m]] \\cdot x) \\,\\mathrm{d}x$ – die Funktionen selbst werden dazu nicht benötigt.', calc=True)

# ---------------------------------------------------------------- Federung von Mountainbikes c) (Lückentext)
V = []
for al, q, m, F0, (x1, x2), (u1, u2) in grid([0.008, 0.01, 0.012, 0.006], [4, 5, 6, 3], [40, 35, 45, 50], [600, 500, 700, 650],
                                             [(60, 95), (50, 90), (70, 100), (40, 80)], [(110, 130), (100, 120), (120, 140), (90, 110)], n=400):
    c3 = round(al / 3, 6)
    F = lambda x: c3 * (x - m) ** 3 + q * (x - m) + F0
    f = lambda x: 3 * c3 * (x - m) ** 2 + q
    if F(0) < 0:
        continue
    addgap(V, [f'rund ${r((F(x2) - F(x1)) / (x2 - x1), 2)}$ N/mm', f'rund ${r(F(x2) - F(x1), 1)}$ N/mm', f'rund ${r((f(x1) + f(x2)) / 2 + 3, 2)}$ N/mm'],
           [f'rund ${r(F(u2) - F(u1), 1)}$ N', f'rund ${r(f(u2) - f(u1), 1)}$ N', f'rund ${r((F(u2) - F(u1)) / (u2 - u1), 2)}$ N'],
           al=dm(c3), q=q, m=m, F0=F0, x1=x1, x2=x2, u1=u1, u2=u2)
G.gap('federung-mtb-federkraft-integral', 'ms_federung-mtb-c-ir', 'Federung von Mountainbikes', 2, 4, TAGS + ['mittlere-aenderungsrate', 'hauptsatz'], V, 33, 'Federung von Mountainbikes', C3,
      f'''Die Federkraft einer Federgabel in Abhängigkeit von der Stauchung $x$ (in mm) wird durch die Funktion $F$ beschrieben:

$F(x) = [[o.al]] \\cdot (x - [[o.m]])^3 + [[o.q]] \\cdot (x - [[o.m]]) + [[o.F0]]$ ($F(x)$ in N)

$f$ ist die 1. Ableitung von $F$ ($f(x)$ in N/mm).

{GAPTXT}

Die mittlere Änderungsrate von $F$ im Intervall $[[[o.x1]];\\ [[o.x2]]]$ beträgt **(1)**, und es gilt $\\int_{{[[o.u1]]}}^{{[[o.u2]]}} f(x) \\,\\mathrm{{d}}x \\approx$ **(2)**.'''.replace('$[[[o.x1]];', '$\\left[ [[o.x1]];').replace('[[o.x2]]]$ beträgt', '[[o.x2]] \\right]$ beträgt'),
      'Mittlere Änderungsrate: $\\frac{F(x_2) - F(x_1)}{x_2 - x_1}$. Da $f = F\'$ ist, gilt $\\int_a^b f(x) \\,\\mathrm{d}x = F(b) - F(a)$.',
      '(1) $\\frac{F([[o.x2]]) - F([[o.x1]])}{[[o.x2]] - [[o.x1]]}$. (2) Hauptsatz: $\\int_{[[o.u1]]}^{[[o.u2]]} f(x) \\,\\mathrm{d}x = F([[o.u2]]) - F([[o.u1]])$, die Zunahme der Federkraft in N.', calc=True)

# ---------------------------------------------------------------- Walnüsse c) (Lückentext)
V = []
for c, tH, d, (t1, t2) in grid([100, 80, 120, 90, 110], [8, 6, 10, 7], [4, 3, 5], [(50, 80), (40, 70), (60, 90), (30, 60), (20, 50)], n=400):
    Vp = lambda t: c * t / (t * t + tH * tH) + d
    I = c / 2 * LN((t2 ** 2 + tH ** 2) / (t1 ** 2 + tH ** 2)) + d * (t2 - t1)
    addgap(V, ['monoton steigend', f'bei $t = {tH}$ maximal', f'an der Stelle $t = {tH}$ negativ gekrümmt'],
           [f'um rund ${r(I, 0)}$ m³ zu', f'auf rund ${r(I, 0)}$ m³', f'um rund ${r(Vp(t2) - Vp(t1), 2)}$ m³ zu'],
           c=c, tH=tH, d=d, t1=t1, t2=t2, vx=f'\\frac{{{c}x}}{{x^2+{tH * tH}}}+{d}', ym=math.ceil(c / (2 * tH) + d) + 2)
G.gap('walnuesse-holzvolumen-zunahme', 'ms_walnuesse-c', 'Walnüsse', 2, 4, TAGS + ['stammfunktion', 'gesamtaenderung'], V, 34, 'Walnüsse', C3,
      f'''Die momentane Änderungsrate des Holzvolumens einer Walnussplantage wird durch die Funktion $V\'$ beschrieben (siehe Abbildung):

$V\'(t) = \\frac{{[[o.c]] \\cdot t}}{{t^2 + [[o.tH]]^2}} + [[o.d]]$ ($t$ … Zeit in Jahren, $V\'(t)$ in m³ pro Jahr)

Der Graph von $V\'$ hat bei $t = [[o.tH]]$ einen Hochpunkt.

{GAPTXT}

Das Holzvolumen $V$ ist im Intervall $[0;\\ 100]$ **(1)**, und von $t = [[o.t1]]$ bis $t = [[o.t2]]$ nimmt es **(2)**.''',
      '$V\' > 0$ bedeutet: $V$ steigt. Ein Hochpunkt von $V\'$ ist eine Wendestelle von $V$. Die Zunahme ist $\\int_{[[o.t1]]}^{[[o.t2]]} V\'(t) \\,\\mathrm{d}t$.',
      '$V\'(t) > 0$ für alle $t$, also ist $V$ monoton steigend; bei $t = [[o.tH]]$ hat $V$ eine Wendestelle (keinen Hochpunkt). Die Fläche unter $V\'$ von $[[o.t1]]$ bis $[[o.t2]]$ ist die Zunahme des Holzvolumens in m³.',
      figs=funcfig('Graph der Änderungsrate: steigt rasch bis zum Hochpunkt bei t_H und fällt danach langsam ab, bleibt aber positiv.', [('vx', "V''")], ('0', '100'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Schwimmbad (2) a) (1 aus 4)
V = []
for xQ, xT, xR, p1, p2 in grid([1, 0.5, 2], [7, 8, 9], [15, 16, 17], [3, 4, 5], [11, 12, 13], n=400):
    ok = f'{INT(xQ, xT, "w(x)")} + {INT(xT, xR, "f(x)")} - {INT(p1, p2, "p(x)")}'
    addmc(V, [f'$A = {ok}$', f'$A = {INT(xQ, xT, "w(x)")} + {INT(xT, xR, "f(x)")} + {INT(p1, p2, "p(x)")}$',
              f'$A = {INT(xQ, xR, "w(x)")} + {INT(xT, xR, "f(x)")} - {INT(p1, p2, "p(x)")}$', f'$A = {INT(xQ, xT, "w(x)")} + {INT(xT, xR, "f(x)")} - {INT(xQ, xR, "p(x)")}$'],
          xQ=dm(xQ), xT=xT, xR=xR, p1=p1, p2=p2)
G.mc('schwimmbad-poolflaeche-formel', 'ms_schwimmbad2-a', 'Schwimmbad (2)', 2, 3, TAGS + ['flaeche', 'formel'], V, 35, 'Schwimmbad (2)', C3,
     '''Die Grundfläche eines Pools (Ansicht von oben, $x$ und $y$ in m) wird so begrenzt:

- links durch eine senkrechte Strecke bei $x = [[o.xQ]]$, rechts durch eine senkrechte Strecke bei $x = [[o.xR]]$,
- oben durch den Graphen von $w$ (von $x = [[o.xQ]]$ bis zum Punkt $T$ bei $x = [[o.xT]]$) und daran anschließend durch den Graphen von $f$ (bis $x = [[o.xR]]$),
- unten durch die $x$-Achse, aus der zwischen den Nullstellen $x = [[o.p1]]$ und $x = [[o.p2]]$ der Parabelbogen $p$ (oberhalb der $x$-Achse) herausgeschnitten ist.

Kreuzen Sie die Formel für den Inhalt $A$ der Grundfläche an.''',
     'Fläche unter der oberen Begrenzung (stückweise aus $w$ und $f$) minus die Fläche unter dem Parabelbogen.',
     'Die obere Begrenzung wechselt bei $T$ von $w$ zu $f$; der Parabelbogen wird abgezogen: [[o.A]].',
     mist=[('B', 'Die Fläche unter $p$ addiert.', 'Der Bereich unter dem Parabelbogen gehört nicht zum Pool – er wird abgezogen.')])

# ---------------------------------------------------------------- Blutdruck a) (Lückentext)
V = []
for A, k, c, m0 in grid([1.2, 1, 1.5, 0.8, 1.4], [0.04, 0.05, 0.03, 0.06], [0.1, 0.12, 0.08, 0.15], [10, 8, 12, 15], n=400):
    K = m0 + A / k
    m = lambda t: -A / k * EX(-k * t) - c * t + K
    tz = solve(m, 1, 2000)
    tp = LN(A / c) / k
    if abs(tz - m0 / c) < 1 or abs(tz - tp) < 1:
        continue
    addgap(V, [f'$m(t) = -{r(A / k, 2)} \\cdot e^{{-{dm(k)} \\cdot t}} - {dm(c)} \\cdot t + {r(K, 2)}$', f'$m(t) = {r(A / k, 2)} \\cdot e^{{-{dm(k)} \\cdot t}} - {dm(c)} \\cdot t + {r(m0 - A / k, 2)}$',
               f'$m(t) = -{r(A / k, 2)} \\cdot e^{{-{dm(k)} \\cdot t}} - {dm(c)} \\cdot t + {m0}$'],
           [f'rund ${r(tz, 1)}$ min', f'rund ${r(tp, 1)}$ min', f'rund ${r(m0 / c, 1)}$ min'],
           amp=dm(A), k=dm(k), c=dm(c), m0=m0)
G.gap('blutdruck-wirkstoff-stammfunktion-abbau', 'ms_blutdruck-a', 'Blutdruck', 2, 5, TAGS + ['stammfunktion', 'exponentialfunktion'], V, 35, 'Blutdruck', C3,
      f'''Die Wirkstoffmenge eines Medikaments im Blut wird durch eine Funktion $m$ beschrieben, deren 1. Ableitung bekannt ist:

$m\'(t) = [[o.amp]] \\cdot e^{{-[[o.k]] \\cdot t}} - [[o.c]]$ mit $t \\ge 0$ ($t$ in min, $m\'(t)$ in mg/min)

Zum Zeitpunkt $t = 0$ beträgt die Wirkstoffmenge $[[o.m0]]$ mg.

{GAPTXT}

Es gilt **(1)**, und der Wirkstoff ist nach **(2)** vollständig abgebaut.''',
      'Stammfunktion von $e^{-kt}$ ist $-\\frac{1}{k} \\cdot e^{-kt}$. Die Integrationskonstante folgt aus $m(0) = [[o.m0]]$. Vollständig abgebaut heißt $m(t) = 0$.',
      '$m(t) = -\\frac{[[o.amp]]}{[[o.k]]} \\cdot e^{-[[o.k]] \\cdot t} - [[o.c]] \\cdot t + C$ mit $m(0) = -\\frac{[[o.amp]]}{[[o.k]]} + C = [[o.m0]]$. Die Gleichung $m(t) = 0$ wird mit Technologie gelöst.', calc=True)

# ---------------------------------------------------------------- Staudamm (1) a) (1 aus 4)
V = []
for H, x1, x2 in grid([50, 40, 60, 45, 55], [10, 8, 12, 6], [20, 24, 18, 22, 26], n=300):
    if x2 < x1 + 6:
        continue
    be = round(H / LN(x2 / x1), 1)
    al = round(be * LN(x2), 1)
    f = lambda x: al - be * LN(x)
    I = integ(f, x1, x2, 400)
    addmc(V, [f'rund ${r(H * x1 + I, 0)}$ m²', f'rund ${r(I, 0)}$ m²', f'rund ${r(H * x1 + H * (x2 - x1) / 2, 0)}$ m²', f'rund ${r(H * x2, 0)}$ m²'],
          H=H, x1=x1, x2=x2, al=dm(al), be=dm(be))
G.mc('staudamm-querschnittsflaeche-ln', 'ms_staudamm1-a', 'Staudamm (1)', 2, 4, TAGS + ['flaeche', 'logarithmusfunktion'], V, 36, 'Staudamm (1)', C3,
     '''Ein Staudamm hat einen Querschnitt mit den Punkten $(0 \\mid 0)$, $(0 \\mid [[o.H]])$, $P_1 = ([[o.x1]] \\mid [[o.H]])$ und $P_2 = ([[o.x2]] \\mid 0)$ (alle Angaben in m). Zwischen $(0 \\mid [[o.H]])$ und $P_1$ verläuft die Dammkrone waagrecht, zwischen $P_1$ und $P_2$ wird die Böschung durch den Graphen von

$f(x) = [[o.al]] - [[o.be]] \\cdot \\ln(x)$

beschrieben. Kreuzen Sie den Inhalt der Querschnittsfläche an.''',
     'Die Fläche zerfällt in ein Rechteck (bis $x = [[o.x1]]$) und die Fläche unter $f$ von $[[o.x1]]$ bis $[[o.x2]]$.',
     '$A = [[o.H]] \\cdot [[o.x1]] + \\int_{[[o.x1]]}^{[[o.x2]]} f(x) \\,\\mathrm{d}x$ (Integral mit Technologie): [[o.A]].', calc=True,
     mist=[('B', 'Rechteck vergessen.', 'Links von $P_1$ gehört das Rechteck mit Breite $[[o.x1]]$ und Höhe $[[o.H]]$ zur Fläche.'),
           ('C', 'Böschung als Gerade angenähert.', 'Die Böschung ist gekrümmt – die Fläche darunter wird mit dem Integral berechnet.')])

# ---------------------------------------------------------------- Scheunentor b) (1 aus 4)
V = []
for k, H, b in grid([0.08, 0.06, 0.1, 0.05, 0.07], [4, 3.5, 4.5, 5], [2.5, 2, 3, 2.25], n=300):
    I = 2 * (H * b - k * b ** 3 / 3)
    addmc(V, [f'rund ${r(I, 2)}$ m²', f'rund ${r(2 * b * (H - k * b * b), 2)}$ m²', f'rund ${r(I / 2, 2)}$ m²', f'rund ${r(2 * b * H, 2)}$ m²'], k=dm(k), H=dm(H), b=dm(b))
G.mc('scheunentor-vorderseite-flaeche', 'ms_scheunentor-b', 'Scheunentor', 1, 3, TAGS + ['flaeche', 'quadratische-funktion'], V, 36, 'Scheunentor', C3,
     '''Ein Scheunentor besteht aus zwei symmetrischen Flügeln, die jeweils $[[o.b]]$ m breit sind. Die Vorderseite ist ein Rechteck mit einem aufgesetzten Bogen. Die obere Begrenzung lässt sich durch den Graphen der quadratischen Funktion $f$ beschreiben:

$f(x) = -[[o.k]] \\cdot x^2 + [[o.H]]$ ($x$ … Koordinate in m, gemessen von der Tormitte; $f(x)$ … Höhe des Tores an der Stelle $x$ in m)

Kreuzen Sie den Flächeninhalt der Vorderseite des Scheunentors an.''',
     'Das Tor reicht von $x = -[[o.b]]$ bis $x = [[o.b]]$. Die Fläche unter dem Bogen bis zum Boden ist ein Integral.',
     '$A = \\int_{-[[o.b]]}^{[[o.b]]} f(x) \\,\\mathrm{d}x = 2 \\cdot \\left([[o.H]] \\cdot [[o.b]] - \\frac{[[o.k]] \\cdot [[o.b]]^3}{3}\\right)$: [[o.A]].', calc=True,
     mist=[('C', 'Nur einen Flügel berechnet.', 'Das Tor besteht aus zwei Flügeln – integriert wird von $-[[o.b]]$ bis $[[o.b]]$.'),
           ('B', 'Nur das Rechteck ohne Bogen berechnet.', 'Der aufgesetzte Bogen gehört zur Vorderseite dazu.')])

# ---------------------------------------------------------------- Stand-up-Paddling (1) a) (1 aus 4)
V = []
for L, x1 in grid([4, 3.5, 3.8, 4.2, 3.6, 3.2], [2.8, 2.5, 3, 2.6, 2.4, 2.2], n=300):
    if x1 > L - 0.6:
        continue
    addmc(V, [f'$A = {INT(0, dm(L), "f(x)")} - {INT(0, dm(x1), "g(x)")}$', f'$A = {INT(0, dm(x1), "(f(x) - g(x))")}$',
              f'$A = {INT(0, dm(L), "(f(x) - g(x))")}$', f'$A = {INT(dm(x1), dm(L), "f(x)")}$'], L=dm(L), x1=dm(x1))
G.mc('sup-board-zweifarbig-flaeche-formel', 'ms_sup1-a', 'Stand-up-Paddling (1)', 2, 3, TAGS + ['flaeche-zwischen-graphen', 'formel'], V, 37, 'Stand-up-Paddling (1)', C3,
     '''Ein Entwurf für ein zweifarbiges Stand-up-Paddling-Board ist in der Ansicht von oben dargestellt ($x$, $y$ in m). Der Außenrand der oberen Hälfte wird im Intervall $[0;\\ [[o.L]]]$ durch den Graphen von $f$ beschrieben, der bei $x = [[o.L]]$ die $x$-Achse erreicht. Die Grenze des innen liegenden hellen Bereichs wird im Intervall $[0;\\ [[o.x1]]]$ durch den Graphen von $g$ beschrieben, der bei $x = [[o.x1]]$ auf die $x$-Achse trifft; es gilt $0 \\le g(x) \\le f(x)$.

Die farbige Fläche liegt zwischen dem Graphen von $f$ und dem hellen Bereich (bzw. zwischen $f$ und der $x$-Achse, wo der helle Bereich endet). Kreuzen Sie die Formel für ihren Inhalt $A$ an.''',
     'Gesamte Fläche unter $f$ minus die Fläche des hellen Bereichs unter $g$.',
     'Die farbige Fläche ist die Fläche unter $f$ von $0$ bis $[[o.L]]$ ohne die Fläche unter $g$ von $0$ bis $[[o.x1]]$: [[o.A]].',
     mist=[('C', 'Über das ganze Intervall $f - g$ integriert.', '$g$ ist nur bis $x = [[o.x1]]$ definiert; danach gehört die ganze Fläche unter $f$ dazu.')])
