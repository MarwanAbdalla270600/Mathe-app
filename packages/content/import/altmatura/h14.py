"""Altmatura BHS, Nebentermin 1 2020 (2020-PT2) – Teil B: HUM (Obsthändler) und HTL (Wagenheber, Elektromagnetische
Strahlung, Obstfliegenfalle). CD- und DVD-Rohlinge ist fast vollständig grafikgebunden und bleibt offen."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import seed, grid, eu, et, solve, roots, gauss, zq, r0, r1, r2, r3, r4

seed(20021)


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


skip('bhs-2020-PT2-B-HUM-produktion von cd rohlingen und dvd rohlingen', 'grafikgebunden', 'Ablesen und Einzeichnen in Kosten-, Gewinn- und Erlösgraphen')

# ---------------------------------------------------------------- HUM 7 Obsthändler
T = Alt('bhs-2020-PT2-B-HUM-obsthändler', 'obsthaendler-semesterraten-bestandsmenge', 'Obsthändler: Semesterraten, Effektivzins und Bestandsmenge', ['teil b', 'finanzmathematik', 'aequivalenzprinzip', 'effektivzinssatz', 'normalverteilung'],
        grade=12, diff=4, mins=30)
T.context = 'Ein Obsthändler plant die Renovierung seiner Geschäftsräume.'
T.mc('a1', 'B-HUM 3.4', 'Ein Kredit über € [[o.St]] wird durch € [[o.P1t]] am Ende des 1. Jahres, € [[o.P3t]] am Ende des 3. Jahres und 6 Halbjahresraten $R$ (erste am Ende des 4. Jahres) getilgt ($[[o.isem]] \\%$ p. s.). Wie groß ist $R$?',
     'In Semestern rechnen: Zahlungen in Semester 2, 6 und ab 8.', '$[[o.S]] = [[o.P1]] q^{-2} + [[o.P3]] q^{-6} + R \\cdot \\frac{1 - q^{-6}}{q - 1} \\cdot q^{-7} \\Rightarrow R \\approx [[o.R]]$ €')
T.mc('b1', 'B-HUM 3.3', 'Er zahlt 2 Jahre lang monatlich nachschüssig € [[o.Mt]] ein und möchte € [[o.St]] erreichen. Welcher effektive Jahreszinssatz ist nötig, und wie ändert er sich bei vorschüssiger Zahlung?',
     '$[[o.M]] \\cdot \\frac{q_{12}^{24} - 1}{q_{12} - 1} = [[o.S]]$; $i = q_{12}^{12} - 1$.', '$i \\approx [[o.ie]] \\%$; vorschüssig wäre er niedriger, weil jede Rate einen Monat länger verzinst wird.')
T.mc('c1', 'B-HUM 5.2', 'Die tägliche Nachfrage ist normalverteilt mit $\\mu = [[o.mu]]$ ME und $\\sigma = [[o.sg]]$ ME. Optimal ist die Bestandsmenge $q$ mit $P(X \\le q) = \\frac{p - c}{p}$. Wie groß ist $q$ für $c = [[o.c]]$ und $p = [[o.p]]$ GE/ME?',
     '$\\frac{p - c}{p} = [[o.pr]]$; $q = \\mu + z \\cdot \\sigma$.', '$q \\approx [[o.q]]$ ME')
T.mc('c2', 'A2 2.3', 'Welche Aussage über $\\frac{p - c}{p}$ ($p \\ne 0$) trifft zu?', 'Bruch kürzen bzw. erweitern.', 'Werden $p$ und $c$ verdoppelt, bleibt der Wert unverändert.')
V = []
for (S, P1, P3, isem), M, (mu, sg), (c, p) in grid([(60000, 15000, 20000, 3), (50000, 10000, 15000, 2.5), (80000, 20000, 25000, 2), (40000, 8000, 12000, 3.5)], [0.96, 0.97, 0.975, 0.98],
                                                   [(12, 2.5), (20, 4), (8, 1.5), (15, 3)], [(2, 5), (3, 8), (1, 4), (4, 10)]):
    M = round(S / 24 * M, -1)
    q = 1 + isem / 100
    R_ = (S - P1 * q ** -2 - P3 * q ** -6) / ((1 - q ** -6) / (q - 1) * q ** -7)
    if 24 * M >= S:
        continue
    q12 = solve(lambda x: M * (x ** 24 - 1) / (x - 1) - S, 1.0000001, 1.05)
    ie = (q12 ** 12 - 1) * 100
    pr = (p - c) / p
    qq = mu + zq(pr) * sg
    V.append(dict(St=et(S, 0), S=eu(S, 0), P1t=et(P1, 0), P3t=et(P3, 0), P1=eu(P1, 0), P3=eu(P3, 0), isem=dm(isem), R=eu(R_), Mt=et(M, 0), M=eu(M, 0), ie=r3(ie), mu=mu, sg=dm(sg), c=c, p=p, pr=r3(pr), q=r2(qq),
                  a1A=f'$\\approx {eu(R_)}$ €', a1B=f'$\\approx {eu((S - P1 - P3) / 6)}$ €', a1C=f'$\\approx {eu((S - P1 * q ** -2 - P3 * q ** -6) / ((1 - q ** -6) / (q - 1) * q ** -8))}$ €',
                  a1D=f'$\\approx {eu((S - P1 * q ** -1 - P3 * q ** -3) / ((1 - q ** -6) / (q - 1) * q ** -7))}$ €',
                  b1A=f'$\\approx {r3(ie)} \\%$; vorschüssig niedriger', b1B=f'$\\approx {r3(ie)} \\%$; vorschüssig höher', b1C=f'$\\approx {r3((q12 - 1) * 1200)} \\%$; vorschüssig niedriger',
                  b1D=f'$\\approx {r3((q12 - 1) * 100)} \\%$; vorschüssig niedriger',
                  c1A=f'$\\approx {r2(qq)}$ ME', c1B=f'$\\approx {r2(mu + zq(c / p) * sg)}$ ME', c1C=f'$\\approx {r2(mu * pr)}$ ME', c1D=f'$\\approx {r2(mu + pr * sg)}$ ME',
                  c2A='verdoppeln: Wert bleibt gleich', c2B='$p = c$: nicht definiert', c2C='$p = 2c$: Wert $\\frac{1}{3}$', c2D='gleich $1 - c$'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Wagenheber
T = Alt('bhs-2020-PT2-B-HTL-wagenheber', 'wagenheber-sinussatz-kraftvektoren', 'Wagenheber: Dreiecke, Kraftvektoren und Gewinn', ['teil b', 'cosinussatz', 'sinussatz', 'vektoren', 'winkel'],
        grade=11, diff=3, mins=20)
T.context = 'Ein Scherenwagenheber wird als Dreieck modelliert: Die Streben $u$ und $v$ schließen den stumpfen Winkel $\\alpha$ ein, $h$ liegt $\\alpha$ gegenüber.'
T.mc('a1', 'B-HTL 2.1', 'Wie lautet $h$, und wie groß ist der stumpfe Winkel $\\alpha$, wenn im Teildreieck mit $v = [[o.v]]$ cm und $w = [[o.w]]$ cm der Winkel $\\beta = [[o.be]]°$ gegenüber $v$ und $\\alpha$ gegenüber $w$ liegt?',
     'Cosinussatz für $h$; Sinussatz für $\\alpha$ (stumpfe Lösung).', '$h = \\sqrt{u^2 + v^2 + 2 u v \\cos \\alpha}$; $\\alpha \\approx [[o.al]]°$')
T.mc('a2', 'B-HTL 2.2', 'Die Gewichtskraft $\\vec{F}_G = \\begin{pmatrix} 0 \\\\ -[[o.g]] \\end{pmatrix}$ kN wird in $\\vec{F}_w = \\begin{pmatrix} [[o.wx]] \\\\ [[o.wy]] \\end{pmatrix}$ kN und $\\vec{F}_v$ zerlegt. Wie lautet $\\vec{F}_v$, und welchen Winkel schließen $\\vec{F}_w$ und $\\vec{F}_v$ ein?',
     '$\\vec{F}_v = \\vec{F}_G - \\vec{F}_w$; Winkel über das Skalarprodukt.', '$\\vec{F}_v = \\begin{pmatrix} [[o.vx]] \\\\ [[o.vy]] \\end{pmatrix}$; Winkel $\\approx [[o.ga]]°$')
V = []
for (v, w, be), (g, wx, wy) in grid([(20, 30, 41), (18, 25, 40), (22, 32, 38), (15, 24, 35), (25, 35, 43), (16, 22, 42)], [(0.75, -1.18, -0.12), (0.8, -1.2, -0.2), (0.6, -0.9, -0.1), (1, -1.5, -0.25), (0.9, -1.3, -0.15)]):
    sa = w * math.sin(math.radians(be)) / v
    if sa >= 1:
        continue
    al = 180 - math.degrees(math.asin(sa))
    vx, vy = -wx, -g - wy
    ga = math.degrees(math.acos((wx * vx + wy * vy) / (math.hypot(wx, wy) * math.hypot(vx, vy))))
    V.append(dict(v=v, w=w, be=be, al=r2(al), g=dm(g), wx=dm(wx), wy=dm(wy), vx=dm(round(vx, 2)), vy=dm(round(vy, 2)), ga=r2(ga),
                  a1A=f'$\\alpha \\approx {r2(al)}°$', a1B=f'$\\alpha \\approx {r2(180 - al)}°$', a1C=f'$\\alpha \\approx {r2(180 - be)}°$', a1D=f'$\\alpha \\approx {r2(180 - math.degrees(math.asin(v * math.sin(math.radians(be)) / w)))}°$',
                  a2A=f'$({dm(round(vx, 2))} \\mid {dm(round(vy, 2))})$; $\\approx {r2(ga)}°$', a2B=f'$({dm(round(-vx, 2))} \\mid {dm(round(-vy, 2))})$; $\\approx {r2(180 - ga)}°$',
                  a2C=f'$({dm(round(vx, 2))} \\mid {dm(round(g + wy, 2))})$; $\\approx {r2(ga)}°$', a2D=f'$({dm(round(vx, 2))} \\mid {dm(round(vy, 2))})$; $\\approx {r2(90 - ga / 2)}°$'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Elektromagnetische Strahlung
T = Alt('bhs-2020-PT2-B-HTL-elektromagnetische strahlung', 'em-strahlung-dgl-kreuzprodukt', 'Elektromagnetische Strahlung: Differentialgleichung, Grenzwert und Kreuzprodukt', ['teil b', 'differentialgleichung', 'trennen-der-variablen', 'grenzwert', 'kreuzprodukt'],
        grade=12, diff=4, mins=25)
T.context = 'Die Intensität $E$ elektromagnetischer Strahlung nimmt mit der Eindringtiefe $x$ ab.'
T.mc('a1', 'B-HTL 4.7', 'Es gilt $\\frac{dE}{dx} = -[[o.k]] E + [[o.S]]$ (Störeinfluss $[[o.S]]$). Wie lautet die allgemeine Lösung, und welchem Wert nähert sich $E$ für große $x$?', 'Trennen der Variablen.',
     '$E(x) = C \\cdot e^{-[[o.k]] x} + [[o.Sk]]$; $E \\to [[o.Sk]]$')
T.mc('b1', 'A3 3.8', 'Für den Streuanteil gilt $A(\\lambda) = 1 - e^{-\\frac{[[o.c]]}{\\lambda^4}}$. Was passiert für wachsendes $\\lambda$, und wie groß ist $A([[o.l]])$?', '$\\frac{[[o.c]]}{\\lambda^4} \\to 0$, $e^0 = 1$.', '$A(\\lambda) \\to 0$; $A([[o.l]]) \\approx [[o.Al]]$')
T.mc('c1', 'B-HTL 2.5', 'Für den Poynting-Vektor gilt $\\vec{S} = k \\cdot (\\vec{E} \\times \\vec{B})$ mit $k > 0$. Welcher Winkel liegt zwischen $\\vec{S}$ und $\\vec{B}$, und welcher Ausdruck ist äquivalent?', 'Kreuzprodukt steht normal; $\\vec{B} \\times \\vec{E} = -\\vec{E} \\times \\vec{B}$.',
     '$90°$; $-\\vec{S} = k \\cdot (\\vec{B} \\times \\vec{E})$')
V = []
for (k, S), (c, l) in grid([(0.5, 2), (0.8, 4), (0.25, 1), (1.2, 3), (0.4, 6), (2, 5)], [(0.0106, 0.4), (0.0106, 0.5), (0.0106, 0.3), (0.0106, 0.7), (0.0106, 0.35)]):
    Al = 1 - math.exp(-c / l ** 4)
    V.append(dict(k=dm(k), S=S, Sk=r3(S / k), c=dm(c), l=dm(l), Al=r4(Al),
                  a1A=f'$C e^{{-{dm(k)} x}} + {r3(S / k)}$', a1B=f'$C e^{{-{dm(k)} x}} - {r3(S / k)}$', a1C=f'$C e^{{{dm(k)} x}} + {r3(S / k)}$', a1D=f'$C e^{{-{dm(k)} x}} + {r3(S * k)}$',
                  b1A=f'$\\to 0$; $\\approx {r4(Al)}$', b1B=f'$\\to 1$; $\\approx {r4(Al)}$', b1C=f'$\\to 0$; $\\approx {r4(math.exp(-c / l ** 4))}$', b1D=f'$\\to 0$; $\\approx {r4(1 - math.exp(-c * l ** 4))}$',
                  c1A='$90°$; $-\\vec{S} = k (\\vec{B} \\times \\vec{E})$', c1B='$90°$; $\\vec{S} = -k (\\vec{E} \\times \\vec{B})$', c1C='$0°$; $-\\vec{S} = k (\\vec{B} \\times \\vec{E})$',
                  c1D='$180°$; $k \\vec{S} = \\vec{E} \\times \\vec{B}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Obstfliegenfalle
T = Alt('bhs-2020-PT2-B-HTL-obstfliegenfalle', 'obstfliegenfalle-volumen-polynom', 'Obstfliegenfalle: Füllhöhe und Polynom 5. Grades', ['teil b', 'rotationskoerper', 'integral', 'polynomfunktion', 'gleichungssystem'],
        grade=12, diff=4, mins=25)
T.context = 'Eine Obstfliegenfalle entsteht durch Rotation von $f(x) = 1 + [[o.A]] \\cdot (x + 0{,}5) \\cdot e^{-\\frac{2x + 1}{4}}$ ($0 \\le x \\le 9$, Angaben in cm) um die $x$-Achse.'
T.mc('a1', 'B-HTL 4.7', 'Die Falle wird mit $[[o.Vf]]$ cm³ Flüssigkeit befüllt. In welcher Höhe $h$ über dem Boden liegt die Markierung?', '$\\pi \\int_0^h f(x)^2 \\, dx = [[o.Vf]]$.', '$h \\approx [[o.h]]$ cm')
T.mc('b1', 'B-HTL 3.2', 'Ein Polynom 5. Grades $p$ hat lokale Extrempunkte in $([[o.x1]] \\mid [[o.y1]])$ und $([[o.x2]] \\mid [[o.y2]])$. Wie viele Gleichungen ergeben sich, und warum ist $p$ nicht eindeutig bestimmt?',
     'Pro Extrempunkt: Funktionswert und waagrechte Tangente.', '4 Gleichungen ($p([[o.x1]]) = [[o.y1]]$, $p\'([[o.x1]]) = 0$, $p([[o.x2]]) = [[o.y2]]$, $p\'([[o.x2]]) = 0$) für 6 Unbekannte – zu wenige.')
V = []
for A, Vf, (x1, y1, x2, y2) in grid([2.7, 2.5, 3, 2.2, 3.2], [50, 40, 60, 30, 70], [(1.5, 3, 9, 1), (2, 4, 8, 1.5), (1, 2.5, 7, 0.5), (2.5, 3.5, 9, 2)]):
    f = lambda x: 1 + A * (x + 0.5) * math.exp(-(2 * x + 1) / 4)
    if math.pi * simpson(lambda x: f(x) ** 2, 0, 9) <= Vf:
        continue
    h = solve(lambda t: math.pi * simpson(lambda x: f(x) ** 2, 0, t, 100) - Vf, 0.01, 9)
    V.append(dict(A=dm(A), Vf=Vf, h=r2(h), x1=dm(x1), y1=dm(y1), x2=x2, y2=dm(y2),
                  a1A=f'$\\approx {r2(h)}$ cm', a1B=f'$\\approx {r2(solve(lambda t: simpson(lambda x: f(x) ** 2, 0, t, 100) - Vf, 0.01, 30))}$ cm' if simpson(lambda x: f(x) ** 2, 0, 30, 100) > Vf else f'$\\approx {r2(h * 2)}$ cm',
                  a1C=f'$\\approx {r2(solve(lambda t: math.pi * simpson(f, 0, t, 100) - Vf, 0.01, 60))}$ cm' if math.pi * simpson(f, 0, 60, 100) > Vf else f'$\\approx {r2(h + 1)}$ cm',
                  a1D=f'$\\approx {r2(9 - h)}$ cm',
                  b1A='4 Gleichungen, 6 Unbekannte', b1B='6 Gleichungen, 6 Unbekannte', b1C='2 Gleichungen, 5 Unbekannte', b1D='4 Gleichungen, 5 Unbekannte'))
T.write(V)
