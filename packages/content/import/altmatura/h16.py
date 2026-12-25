"""Altmatura BHS, Nebentermin 1 2015 (2015-PT2) – Teil B HTL: Stromversorgung einer Baustelle, Länge eines Werkstücks,
Wassergefäße. Periodische Spannungen ist überwiegend grafikgebunden (Ablesen am Graphen, Fourier) und bleibt offen."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import seed, grid, eu, et, solve, roots, gauss, zq, Phi, r0, r1, r2, r3, r4

seed(15021)
skip('bhs-2015-PT2-B-HTL-periodische spannungen', 'grafikgebunden', 'Gleichanteil und Fourier-Koeffizienten am Graphen, Lösungsanteile kennzeichnen')

# ---------------------------------------------------------------- HTL 6 Stromversorgung einer Baustelle
T = Alt('bhs-2015-PT2-B-HTL-stromversorgung einer baustelle', 'stromleitung-parabel-seilkraft', 'Stromversorgung einer Baustelle: Parabeln und Seilkraft', ['teil b', 'quadratische-funktion', 'gleichungssystem', 'extremstelle', 'sinussatz'],
        grade=11, diff=3, mins=25)
T.context = 'Eine Stromleitung zwischen Masten wird abschnittsweise durch quadratische Funktionen beschrieben (Angaben in m).'
T.mc('a1', 'B-HTL 3.2', 'Der Graph von $f(x) = a x^2 + b x + c$ verläuft durch $A = ([[o.xA]] \\mid [[o.yA]])$ und $B = ([[o.xB]] \\mid [[o.yB]])$; die Tangente in $A$ hat die Steigung $[[o.kA]]$. Welche Koeffizienten ergeben sich?',
     '$f([[o.xA]]) = [[o.yA]]$, $f([[o.xB]]) = [[o.yB]]$, $f\'([[o.xA]]) = [[o.kA]]$.', '$a \\approx [[o.a]]$, $b \\approx [[o.b]]$, $c \\approx [[o.c]]$')
T.mc('b1', 'B-HTL 3.3', 'Für $h(x) = [[o.h2]] x^2 - [[o.h1]] x + [[o.h0]]$ ($[[o.x0]] \\le x \\le [[o.x1]]$) soll die Leitung mindestens $[[o.hm]]$ m hoch sein. Ist das erfüllt, und wie lang ist ein Seil, das vom Endpunkt $C$ unter $[[o.th]]°$ zum Mast schräg zum Boden gespannt ist?',
     'Minimum von $h$; Seil: $\\cos([[o.th]]°) = \\frac{h([[o.x1]])}{s}$.', 'Minimum $\\approx [[o.mn]]$ m: [[o.ok]]; $s \\approx [[o.s]]$ m')
T.mc('c1', 'B-HTL 2.1', 'Auf den Befestigungspunkt wirkt eine Kraft von [[o.F]] N unter $[[o.ph]]°$ zur Waagrechten. Sie wird in eine Kraft in Mastrichtung und eine in Seilrichtung zerlegt (Seil unter $[[o.th]]°$ zum Mast). Wie groß ist die Kraft in Seilrichtung?',
     'Kräftedreieck, Sinussatz: Winkel gegenüber $F_S$ ist $90° - [[o.ph]]°$.', '$|F_S| = \\frac{[[o.F]] \\cdot \\sin([[o.be]]°)}{\\sin([[o.th]]°)} \\approx [[o.FS]]$ N')
V = []
for (xA, yA, xB, yB, kA), (h2, h1, h0, x0, x1, hm), th, (F, ph) in grid([(-1, 5, 15, 12, -0.0875), (0, 6, 16, 11, -0.1), (-2, 4, 14, 10, 0.05), (0, 5, 20, 14, -0.05)],
                                                                       [(0.06, 2.8, 40.5, 15, 25, 7), (0.05, 2.5, 39, 15, 25, 7), (0.08, 3.2, 40, 15, 25, 8), (0.04, 2, 32, 18, 28, 7.5)],
                                                                       [30, 25, 35], [(1000, 11.3), (1200, 10), (800, 12.5), (1500, 9)]):
    a, b, c = gauss([[xA * xA, xA, 1], [xB * xB, xB, 1], [2 * xA, 1, 0]], [yA, yB, kA])
    xv = h1 / (2 * h2)
    h = lambda x: h2 * x * x - h1 * x + h0
    mn = h(xv) if x0 <= xv <= x1 else min(h(x0), h(x1))
    if h(x1) <= 0:
        continue
    s = h(x1) / math.cos(math.radians(th))
    be = 90 - ph
    FS = F * math.sin(math.radians(be)) / math.sin(math.radians(th))
    ok = 'erfüllt' if mn >= hm else 'nicht erfüllt'
    V.append(dict(xA=xA, yA=yA, xB=xB, yB=yB, kA=dm(kA), a=r4(a), b=r4(b), c=r3(c), h2=dm(h2), h1=dm(h1), h0=dm(h0), x0=x0, x1=x1, hm=dm(hm), th=th, mn=r2(mn), ok=ok, s=r2(s), F=F, ph=dm(ph), be=dm(be), FS=r0(FS),
                  a1A=f'$a \\approx {r4(a)}$, $b \\approx {r4(b)}$, $c \\approx {r3(c)}$', a1B=f'$a \\approx {r4(-a)}$, $b \\approx {r4(b)}$, $c \\approx {r3(c)}$', a1C=f'$a \\approx {r4(a)}$, $b \\approx {r4(-b)}$, $c \\approx {r3(c)}$' if abs(b) > 1e-4 else f'$a \\approx {r4(a)}$, $b \\approx {r4(kA)}$, $c \\approx {r3(c + 1)}$',
                  a1D=f'$a \\approx {r4(a)}$, $b \\approx {r4(b)}$, $c = {yA}$' if abs(c - yA) > 0.01 else f'$a \\approx {r4(a * 2)}$, $b \\approx {r4(b)}$, $c \\approx {r3(c)}$',
                  b1A=f'{ok}; $s \\approx {r2(s)}$ m', b1B=('nicht erfüllt' if ok == 'erfüllt' else 'erfüllt') + f'; $s \\approx {r2(s)}$ m', b1C=f'{ok}; $s \\approx {r2(h(x1) * math.cos(math.radians(th)))}$ m',
                  b1D=f'{ok}; $s \\approx {r2(h(x1) / math.sin(math.radians(th)))}$ m',
                  c1A=f'$\\approx {r0(FS)}$ N', c1B=f'$\\approx {r0(F * math.sin(math.radians(ph)) / math.sin(math.radians(th)))}$ N', c1C=f'$\\approx {r0(F * math.sin(math.radians(be)) / math.cos(math.radians(th)))}$ N',
                  c1D=f'$\\approx {r0(F * math.cos(math.radians(th)))}$ N'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Länge eines Werkstücks
T = Alt('bhs-2015-PT2-B-HTL-länge eines werkstücks', 'werkstueck-laenge-ausschuss', 'Länge eines Werkstücks: Stichprobenmittel und Ausschuss', ['teil b', 'normalverteilung', 'stichprobenmittelwert', 'streubereich', 'standardabweichung'],
        grade=12, diff=3, mins=25)
T.context = 'Die Länge von Werkstücken ist normalverteilt mit $\\mu = [[o.mu]]$ mm.'
T.mc('a1', 'B-HTL 5.3', 'Mit $\\sigma = [[o.sg]]$ mm werden Stichproben vom Umfang $n = [[o.n]]$ entnommen. Wie lauten die Parameter der Stichprobenmittelwerte und der [[o.pp]]-%-Zufallsstreubereich?',
     '$\\mu_{\\bar{X}} = \\mu$, $\\sigma_{\\bar{X}} = \\frac{\\sigma}{\\sqrt{n}}$.', '$\\sigma_{\\bar{X}} \\approx [[o.se]]$ mm; $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$ mm')
T.mc('a2', 'B-HTL 5.3', 'Wie muss sich der Stichprobenumfang ändern, damit sich die Breite des Bereichs [[o.cw]]?', 'Breite $\\sim \\frac{1}{\\sqrt{n}}$.', 'Er muss [[o.fw]] werden.')
T.mc('b1', 'B-HTL 5.2', 'Abweichungen bis $\\pm [[o.tol]]$ mm werden toleriert. Wie groß ist der Ausschussanteil für $\\sigma = [[o.sg]]$ mm, und welches $\\sigma$ ergäbe einen Ausschuss von $[[o.aq]] \\%$?',
     '$P(|X - \\mu| > [[o.tol]])$; $\\sigma = \\frac{[[o.tol]]}{z}$ mit $z$ zu $1 - \\frac{[[o.aq]] \\%}{2}$.', 'Ausschuss $\\approx [[o.P]] \\%$; $\\sigma \\approx [[o.sn]]$ mm')
V = []
for (mu, sg), n, pp, (cw, fw), (tol, aq) in grid([(72.3, 0.5), (50, 0.4), (120, 0.8), (35.5, 0.3), (88, 0.6)], [7, 5, 9, 10], [95, 99, 90], [('halbiert', 'vervierfacht'), ('drittelt', 'verneunfacht')],
                                               [(0.9, 2), (0.8, 3), (1.2, 1), (1, 5)]):
    z = zq(0.5 + pp / 200)
    se = sg / math.sqrt(n)
    P = 2 * (1 - Phi(tol / sg)) * 100
    sn = tol / zq(1 - aq / 200)
    V.append(dict(mu=dm(mu), sg=dm(sg), n=n, pp=pp, se=r4(se), lo=r3(mu - z * se), hi=r3(mu + z * se), cw=cw, fw=fw, tol=dm(tol), aq=aq, P=r2(P), sn=r3(sn),
                  a1A=f'$[{r3(mu - z * se)}; {r3(mu + z * se)}]$', a1B=f'$[{r3(mu - z * sg)}; {r3(mu + z * sg)}]$', a1C=f'$[{r3(mu - z * sg / n)}; {r3(mu + z * sg / n)}]$',
                  a1D=f'$[{r3(mu - zq(pp / 100) * se)}; {r3(mu + zq(pp / 100) * se)}]$',
                  a2A=fw, a2B='verdoppelt' if fw == 'vervierfacht' else 'verdreifacht', a2C='halbiert' if fw == 'vervierfacht' else 'gedrittelt', a2D='geviertelt' if fw == 'vervierfacht' else 'geneuntelt',
                  b1A=f'$\\approx {r2(P)} \\%$; $\\approx {r3(sn)}$ mm', b1B=f'$\\approx {r2(P / 2)} \\%$; $\\approx {r3(sn)}$ mm', b1C=f'$\\approx {r2(P)} \\%$; $\\approx {r3(tol / zq(1 - aq / 100))}$ mm',
                  b1D=f'$\\approx {r2(100 - P)} \\%$; $\\approx {r3(sn)}$ mm'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Wassergefäße
T = Alt('bhs-2015-PT2-B-HTL-wassergefäße', 'wassergefaesse-potenzfunktion', 'Wassergefäße: Parameter einer Potenzfunktion', ['teil b', 'potenzfunktion', 'symmetrie', 'parameter', 'verschiebung'],
        grade=10, diff=2, mins=10)
T.context = 'Die Form eines Wassergefäßes wird durch $f(x) = a \\cdot (x - b)^4 + c$ beschrieben.'
T.mc('a1', 'B-HTL 3.1', 'Der Graph ist symmetrisch zur $y$-Achse und enthält $(0 \\mid 0)$ und $([[o.x1]] \\mid [[o.y1]])$. Warum gilt $b = 0$ und $c = 0$, und wie groß ist $a$?', 'Symmetrie verhindert eine Verschiebung in $x$-Richtung; $f(0) = c$.',
     '$b = 0$ (Symmetrie zur $y$-Achse), $c = f(0) = 0$; $a = \\frac{[[o.y1]]}{[[o.x1]]^4} \\approx [[o.a]]$')
V = []
for x1 in [25, 20, 30, 15, 18, 22, 24, 28]:
    for y1 in [60, 50, 40, 80]:
        a = y1 / x1 ** 4
        V.append(dict(x1=x1, y1=y1, a=dm(float(f'{a:.3g}')),
                      a1A=f'$a \\approx {dm(float(f"{a:.3g}"))}$', a1B=f'$a \\approx {dm(float(f"{y1 / x1 ** 2:.3g}"))}$', a1C=f'$a \\approx {dm(float(f"{y1 / (4 * x1):.3g}"))}$',
                      a1D=f'$a \\approx {dm(float(f"{x1 ** 4 / y1:.3g}"))}$'))
T.write(V)
