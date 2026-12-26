"""Altmatura BHS – Teil A 2025-PT3, Teilaufgaben ohne SRDP-Gegenstück: Türen (a, b), Teesalon (a, c), Grafikkarte (a2)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, zq, r0, r1, r2, r3, r4

seed(42739)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def bcdf(n, p, k):
    return sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(0, k + 1))


# ---------------------------------------------------------------- Türen (a, b)
T = Alt('bhs-2025-PT3-A-türen', 'tuer-kreisbogen-winkel-fensterflaeche-integral', 'Türen: Winkel eines Kreisbogens und Flächenformel für eine Tür mit Fenster',
        ['teil a', 'kreisbogen', 'bogenmass', 'integral', 'flaecheninhalt'], grade=12, diff=2)
T.context = 'Türen werden modellhaft in der Ansicht von vorne betrachtet.'
T.mc('a1', 'A2 2.5', 'Die obere Begrenzungslinie einer Tür ist ein Kreisbogen der Länge $b = [[o.b]]$ cm mit dem Radius $r = [[o.r]]$ cm. Wie groß ist der zugehörige Winkel $\\alpha$?', '$b = \\frac{r \\cdot \\pi \\cdot \\alpha}{180°}$', '[[o.a1A]]')
T.mc('b1', 'A4 4.8', 'Eine rechteckige Tür reicht von $x = -[[o.B]]$ bis $x = [[o.B]]$ und hat die Höhe $h_1$. Ein Fenster reicht von $x = -[[o.A]]$ bis $x = [[o.A]]$; es wird unten von der Geraden $y = h_2$ und oben vom Graphen von $f$ begrenzt. Mit welcher Formel berechnet man den Inhalt der Türfläche ohne Fenster?',
     'Rechteck minus Fensterfläche; die Fensterfläche liegt zwischen $f$ und $y = h_2$.', '[[o.b1A]]')
V = []
for (b, r), (A, B) in grid([(129, 73), (140, 80), (115, 70), (150, 85), (120, 65), (135, 78)], [('a', 'b'), ('s', 't'), ('u', 'w'), ('p', 'q')]):
    al = math.degrees(b / r)
    o = dict(b=b, r=r, A=A, B=B)
    o.update(four('a1', f'$\\alpha \\approx {r1(al)}°$', [f'$\\alpha \\approx {r1(b / r)}°$', f'$\\alpha \\approx {r1(math.degrees(b / (2 * r)))}°$', f'$\\alpha \\approx {r1(360 * b / (math.pi * r))}°$', f'$\\alpha \\approx {r1(math.degrees(r / b))}°$']))
    ok = f'$2 {B} h_1 - \\int_{{-{A}}}^{{{A}}} (f(x) - h_2)\\,\\mathrm{{d}}x$'
    o.update(four('b1', ok, [f'$2 {B} h_1 - \\int_{{-{A}}}^{{{A}}} f(x)\\,\\mathrm{{d}}x$', f'$2 {B} h_1 - \\int_{{-{B}}}^{{{B}}} (f(x) - h_2)\\,\\mathrm{{d}}x$', f'${B} h_1 - \\int_{{0}}^{{{A}}} (f(x) - h_2)\\,\\mathrm{{d}}x$',
                             f'$2 {B} h_1 - \\int_{{-{A}}}^{{{A}}} (h_2 - f(x))\\,\\mathrm{{d}}x$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Teesalon (a, c)
T = Alt('bhs-2025-PT3-A-teesalon', 'teesalon-kreisdiagramm-gesamtumsatz-binomial-kuchen', 'Teesalon: Gesamtumsatz aus einem Kreisdiagramm und Binomialverteilung',
        ['teil a', 'kreisdiagramm', 'prozent', 'binomialverteilung'], grade=11, diff=1)
T.context = 'Ein Teesalon verfügt über einen Gastronomiebereich, einen Verkaufsbereich und eine Theke für Tea to go.'
T.mc('a1', 'A1 1.5', 'Im Kreisdiagramm der Umsatzanteile hat der Sektor „Gastronomiebereich“ einen Winkel von [[o.w]]°. Der Umsatz des Gastronomiebereichs betrug € [[o.U]]. Wie groß war der gesamte Umsatz?', 'Anteil = Winkel : 360°.', '[[o.a1A]]')
T.mc('c1', 'A5 5.4', '[[o.p]] % der Gäste, die Tee bestellen, bestellen auch Kuchen. Wie groß ist die Wahrscheinlichkeit, dass bei [[o.n]] unabhängigen Teebestellungen höchstens [[o.k]]-mal auch Kuchen bestellt wird?', 'Binomialverteilung: $P(X \\leq [[o.k]])$.', '[[o.c1A]]')
V = []
for (w, U), (p, n, k) in grid([(137, 14500), (120, 12600), (150, 18000), (100, 9800), (162, 20250), (128, 15200)], [(54, 12, 5), (48, 10, 4), (60, 15, 8), (35, 20, 6), (42, 14, 5)]):
    G = U * 360 / w
    o = dict(w=w, U=et(U, 0), p=p, n=n, k=k)
    o.update(four('a1', f'rund € {et(G, 0)}', [f'rund € {et(U * w / 360, 0)}', f'rund € {et(U * 100 / w, 0)}', f'rund € {et(U * 360 / (360 - w), 0)}', f'rund € {et(U * 3, 0)}']))
    P = bcdf(n, p / 100, k)
    o.update(four('c1', f'$\\approx {r4(P)}$', [f'$\\approx {r4(1 - P)}$', f'$\\approx {r4(bcdf(n, p / 100, k - 1))}$', f'$\\approx {r4(math.comb(n, k) * (p / 100) ** k * (1 - p / 100) ** (n - k))}$', f'$\\approx {r4(1 - bcdf(n, p / 100, k - 1))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Grafikkarte (a2)
T = Alt('bhs-2025-PT3-A-grafikkarte', 'grafikkarte-bildfrequenz-quantil-low', 'Grafikkarte: „0,1 % low“ als Quantil einer Normalverteilung',
        ['teil a', 'normalverteilung', 'quantil'], grade=12, diff=2)
T.context = 'Die Bildfrequenz (in FPS) einer Grafikkarte bei einer bestimmten Anwendung ist normalverteilt mit $\\mu = [[o.mu]]$ FPS und $\\sigma = [[o.sg]]$ FPS.'
T.mc('a2', 'A5 5.6', 'Das „[[o.pt]] % low“ ist jene Bildfrequenz, die in [[o.pt]] % der Fälle unterschritten wird. Wie groß ist es?', 'Gesucht ist $a$ mit $P(X < a) = [[o.pd]]$.', '[[o.a2A]]')
V = []
for mu, sg, pp in grid([90, 75, 120, 60, 144, 100], [10, 8, 12, 15, 6], [0.1, 1, 0.5]):
    z = zq(pp / 100)
    a = mu + z * sg
    o = dict(mu=mu, sg=sg, pt=de(pp), pd=dm(pp / 100))
    o.update(four('a2', f'rund {de(round(a, 1))} FPS', [f'rund {de(round(mu - z * sg, 1))} FPS', f'rund {de(round(mu * (1 - pp / 100), 1))} FPS', f'rund {de(round(mu + zq(pp / 10) * sg, 1))} FPS', f'rund {de(round(mu + zq(1 - pp / 100) * sg, 1))} FPS' if pp != 0.1 else f'rund {de(round(mu - 2 * sg, 1))} FPS']))
    V.append(o)
T.write(V)
