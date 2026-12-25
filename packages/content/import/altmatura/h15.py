"""Altmatura BHS, Nebentermin 2 2020 (2020-PT3) – Teil B: HUM (Scharniere) und HTL (Zirbenkugel-Wassergefäße).
Ablesen und Einzeichnen in Grafiken wird durch Angaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import seed, grid, eu, et, solve, roots, gauss, r0, r1, r2, r3, r4

seed(20031)


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


# ---------------------------------------------------------------- HTL 7 Zirbenkugel-Wassergefäße
T = Alt('bhs-2020-PT3-B-HTL-zirbenkugel wassergefäße', 'zirbenkugel-gefaess-volumen', 'Zirbenkugel-Wassergefäße: Rotationsvolumen und Kugelmasse', ['teil b', 'rotationskoerper', 'integral', 'tangente', 'kugel'],
        grade=12, diff=4, mins=30)
T.context = ('Ein Wassergefäß entsteht durch Rotation von $f(x) = -\\frac{1}{170} x^2 - \\frac{3}{85} x + \\frac{24}{5}$ ($0 \\le x \\le 17$) und $g(x) = \\frac{5}{6} \\sqrt{x - 8}$ ($17 \\le x \\le 24$) um die $x$-Achse '
             '($x$ = Höhe über dem Boden in cm; der obere Rand liegt bei $x = 24$).')
T.mc('a1', 'B-HTL 4.3', 'Unter welchem stumpfen Winkel $\\alpha$ schneiden sich die Tangenten an $f$ und $g$ im Punkt $P$ bei $x = 17$?', '$\\alpha = 180° - |\\arctan f\'(17)| - \\arctan g\'(17)$.', '$\\alpha \\approx 158{,}85°$')
T.mc('a2', 'B-HTL 4.7', 'Das Gefäß ist $[[o.hw]]$ cm hoch gefüllt. Wie viel Wasser enthält es, und wie weit unter dem oberen Rand liegt die Markierung für $[[o.VL]]$ L?',
     '$\\pi \\int_0^{17} f^2 \\, dx + \\pi \\int_{17}^{h} g^2 \\, dx$.', '$\\approx [[o.W]]$ L; Markierung bei $x \\approx [[o.xm]]$, also $\\approx [[o.ab]]$ cm unter dem Rand')
T.mc('c1', 'A1 1.2', 'Eine Zirbenholzkugel hat den Durchmesser [[o.d]] mm, die Dichte beträgt [[o.rho]] kg/m³. Wie groß ist die Masse?', '$m = \\varrho \\cdot \\frac{4}{3} \\pi r^3$, Einheiten umrechnen.', '$m \\approx [[o.m]]$ g')
T.mc('b1', 'B-HTL 2.1', 'Die Kugel (Radius $R$) liegt auf dem kreisförmigen Rand (Radius $r$). Wie groß ist der Abstand $h$ des Kugelmittelpunkts von der Randebene für $R = [[o.R]]$ mm und $r = [[o.r]]$ mm?',
     'Pythagoras.', '$h = \\sqrt{R^2 - r^2} \\approx [[o.h]]$ mm')
f = lambda x: -x * x / 170 - 3 * x / 85 + 24 / 5
g = lambda x: 5 / 6 * math.sqrt(x - 8)
V17 = math.pi * simpson(lambda x: f(x) ** 2, 0, 17)
vol = lambda h: V17 + math.pi * simpson(lambda x: g(x) ** 2, 17, h) if h > 17 else math.pi * simpson(lambda x: f(x) ** 2, 0, h)
V = []
for hw, VL, (d, rho), r in grid([18, 20, 22, 19, 23], [1, 0.95, 1.05, 0.9], [(70, 380), (60, 400), (80, 380), (65, 420), (75, 360)], [25, 20, 30]):
    W = vol(hw) / 1000
    xm = solve(lambda h: vol(h) - VL * 1000, 1, 24)
    if xm > 24:
        continue
    R = d / 2
    m = rho * 4 / 3 * math.pi * (R / 1000) ** 3 * 1000
    V.append(dict(hw=hw, VL=dm(VL), W=r3(W), xm=r2(xm), ab=r2(24 - xm), d=d, rho=rho, m=r1(m), R=dm(R), r=r, h=r2(math.sqrt(R * R - r * r)),
                  a1A='$\\approx 158{,}85°$', a1B='$\\approx 21{,}15°$', a1C='$\\approx 166{,}76°$', a1D='$\\approx 172{,}09°$',
                  a2A=f'$\\approx {r3(W)}$ L; $\\approx {r2(24 - xm)}$ cm', a2B=f'$\\approx {r3(W)}$ L; $\\approx {r2(xm)}$ cm', a2C=f'$\\approx {r3(W * 1000 / math.pi / 100)}$ L; $\\approx {r2(24 - xm)}$ cm',
                  a2D=f'$\\approx {r3(V17 / 1000)}$ L; $\\approx {r2(24 - xm)}$ cm',
                  c1A=f'$\\approx {r1(m)}$ g', c1B=f'$\\approx {r1(m * 8)}$ g', c1C=f'$\\approx {r1(m / 1000)}$ g', c1D=f'$\\approx {r1(rho * math.pi * (R / 1000) ** 2 * 1000 * 4)}$ g',
                  b1A=f'$\\approx {r2(math.sqrt(R * R - r * r))}$ mm', b1B=f'$\\approx {r2(math.sqrt(R * R + r * r))}$ mm', b1C=f'$\\approx {r2(R - r)}$ mm', b1D=f'$\\approx {r2(R - math.sqrt(R * R - r * r))}$ mm'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Scharniere
T = Alt('bhs-2020-PT3-B-HUM-scharniere', 'scharniere-grenzkosten-gewinn', 'Scharniere: Grenzkosten, Durchschnittskosten und Gewinn', ['teil b', 'grenzkosten', 'stammfunktion', 'betriebsoptimum', 'gewinngrenzen'],
        grade=12, diff=3, mins=25)
T.context = 'Ein Unternehmen stellt verschiedene Scharniere her ($x$ in ME, Beträge in GE).'
T.mc('a1', 'B-HUM 4.1', 'Die lineare Grenzkostenfunktion hat $K\'(0) = [[o.k0]]$ und $K\'([[o.xa]]) = [[o.ka]]$; die Fixkosten betragen [[o.F]] GE. Wie lautet $K$?', 'Gerade aufstellen, Stammfunktion bilden.',
     '$K\'(x) = [[o.m]] x + [[o.k0]]$; $K(x) = [[o.m2]] x^2 + [[o.k0]] x + [[o.F]]$')
T.mc('a2', 'B-HUM 4.2', 'Es gilt $E\'(x) = -[[o.e1]] x + [[o.e0]]$. Was bedeutet die Nullstelle von $E\'$?', 'Ableitung null.', 'Bei [[o.xn]] ME ist der Erlös maximal.')
T.mc('b1', 'B-HUM 4.4', 'Für $\\overline{K}(x) = [[o.c1]] x + [[o.c0]] + \\frac{[[o.cF]]}{x}$ liefert $\\overline{K}\'(x) = 0$ die Lösung $x_1 = [[o.xo]]$. Was bedeutet $x_1$?', 'Minimum der Durchschnittskosten.',
     'Betriebsoptimum: Bei [[o.xo]] ME sind die Durchschnittskosten minimal.')
T.mc('d1', 'B-HUM 4.2', 'Für $G(x) = -[[o.g3]] x^3 + [[o.g2]] x^2 + [[o.g1]] x - [[o.g0]]$: Wo liegt die untere Gewinngrenze, und wie groß ist der maximale Gewinn?', 'Erste Nullstelle; $G\'(x) = 0$.',
     'untere Gewinngrenze $\\approx [[o.u]]$ ME; $G_{max} \\approx [[o.Gm]]$ GE')
V = []
for (k0, xa, ka, F), (e1, e0), (c1, c0, cF), (g3, g2, g1, g0) in grid([(5, 50, 25, 50), (4, 40, 20, 60), (6, 30, 18, 40), (2, 50, 22, 80)], [(0.5, 20), (0.4, 16), (0.25, 15), (0.8, 24)],
                                                                    [(0.25, 3, 1), (1, 2, 16), (0.5, 4, 8), (0.2, 5, 5)], [(0.01, 0.28, 1.75, 50), (0.02, 0.3, 2, 40), (0.01, 0.2, 3, 60), (0.015, 0.25, 2.5, 45)]):
    m = (ka - k0) / xa
    xo = math.sqrt(cF / c1)
    G = lambda x: -g3 * x ** 3 + g2 * x ** 2 + g1 * x - g0
    rr = roots(G, 0, 100)
    if not rr:
        continue
    xm = (2 * g2 + math.sqrt(4 * g2 * g2 + 12 * g3 * g1)) / (6 * g3)
    V.append(dict(k0=k0, xa=xa, ka=ka, F=F, m=dm(m), m2=dm(round(m / 2, 4)), e1=dm(e1), e0=e0, xn=r2(e0 / e1), c1=dm(c1), c0=c0, cF=cF, xo=r2(xo), g3=dm(g3), g2=dm(g2), g1=dm(g1), g0=g0, u=r2(rr[0]), Gm=r2(G(xm)),
                  a1A=f'$K(x) = {dm(round(m / 2, 4))} x^2 + {k0} x + {F}$', a1B=f'$K(x) = {dm(m)} x^2 + {k0} x + {F}$', a1C=f'$K(x) = {dm(round(m / 2, 4))} x^2 + {k0} x$',
                  a1D=f'$K(x) = {dm(round(m / 2, 4))} x^2 + {F} x + {k0}$',
                  a2A=f'maximaler Erlös bei ${r2(e0 / e1)}$ ME', a2B=f'Erlös null bei ${r2(e0 / e1)}$ ME', a2C=f'maximaler Gewinn bei ${r2(e0 / e1)}$ ME', a2D=f'maximaler Erlös bei ${r2(e0 / (2 * e1))}$ ME',
                  b1A='Betriebsoptimum', b1B='Kostenkehre', b1C='Betriebsminimum', b1D='Break-even-Point',
                  d1A=f'$\\approx {r2(rr[0])}$ ME; $\\approx {r2(G(xm))}$ GE', d1B=f'$\\approx {r2(xm)}$ ME; $\\approx {r2(G(xm))}$ GE', d1C=f'$\\approx {r2(rr[0])}$ ME; $\\approx {r2(G(xm) + g0)}$ GE',
                  d1D=f'$\\approx {r2(rr[-1])}$ ME; $\\approx {r2(G(xm))}$ GE' if len(rr) > 1 else f'$0$ ME; $\\approx {r2(G(xm))}$ GE'))
T.write(V)
