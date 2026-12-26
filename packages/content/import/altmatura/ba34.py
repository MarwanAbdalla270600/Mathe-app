"""Altmatura BHS – Teil A 2024-PT1, Teilaufgaben ohne SRDP-Gegenstück: Windparks (a), Tomaten (b, d), Wasserstand (a3, b)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(42734)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def bcdf(n, p, k):
    return sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(0, k + 1))


# ---------------------------------------------------------------- Windparks (a)
T = Alt('bhs-2024-PT1-A-windparks', 'windkraftanlage-rotorblatt-horizontale-entfernung-winkel', 'Windparks: horizontale Entfernung einer Rotorblattspitze und Winkel',
        ['teil a', 'trigonometrie', 'rechtwinkeliges-dreieck', 'formel-aufstellen'], grade=10, diff=1)
T.context = ('Der Mittelpunkt des Rotors einer Windkraftanlage hat die horizontale Entfernung $a$ vom Turm. Ein Rotorblatt der Länge $\\ell$ (Entfernung der Spitze vom Mittelpunkt) '
             'schließt mit der Waagrechten den Winkel $\\alpha$ ein und zeigt vom Turm weg nach unten; die Spitze hat die horizontale Entfernung $b$ vom Turm.')
T.mc('a1', 'A2 2.12', 'Welche Formel beschreibt $b$?', 'Die waagrechte Komponente des Rotorblatts ist die Ankathete von $\\alpha$.', '[[o.a1A]]')
T.mc('a2', 'A2 2.12', 'Für eine Anlage gilt $a = [[o.a]]$ m, $b = [[o.b]]$ m und $\\ell = [[o.l]]$ m. Wie groß ist $\\alpha$, wenn $\\alpha$ der Winkel zur [[o.ref]] ist?', '$\\cos(\\alpha) = \\frac{b - a}{\\ell}$ bzw. Winkel zur Senkrechten = $90° - \\alpha$.', '[[o.a2A]]')
V = []
for a, b, l, ref in grid([3, 4, 2.5, 3.5, 5], [13, 15, 18, 20, 11], [60, 55, 70, 50], [0, 1]):
    if b - a >= l:
        continue
    al = math.degrees(math.acos((b - a) / l))
    ang = al if ref == 0 else 90 - al
    o = dict(a=dm(a), b=b, l=l, ref='Waagrechten' if ref == 0 else 'Senkrechten')
    o.update(four('a1', '$b = a + \\ell \\cdot \\cos(\\alpha)$', ['$b = a + \\ell \\cdot \\sin(\\alpha)$', '$b = \\ell \\cdot \\cos(\\alpha) - a$', '$b = a \\cdot \\ell \\cdot \\cos(\\alpha)$', '$b = a + \\frac{\\ell}{\\cos(\\alpha)}$']))
    o.update(four('a2', f'$\\alpha \\approx {r1(ang)}°$', [f'$\\alpha \\approx {r1(90 - ang)}°$', f'$\\alpha \\approx {r1(math.degrees(math.acos(b / l)) if ref == 0 else 90 - math.degrees(math.acos(b / l)))}°$',
                                                         f'$\\alpha \\approx {r1(math.degrees(math.atan((b - a) / l)) if ref == 0 else 90 - math.degrees(math.atan((b - a) / l)))}°$', f'$\\alpha \\approx {r1(math.degrees(math.acos((b + a) / l)) if ref == 0 else 90 - math.degrees(math.acos((b + a) / l)))}°$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Tomaten (b, d)
T = Alt('bhs-2024-PT1-A-tomaten', 'tomaten-ernte-pro-quadratmeter-keimung-binomial', 'Tomaten: Erntemenge pro Quadratmeter vergleichen und Keimwahrscheinlichkeit',
        ['teil a', 'einheiten', 'verhaeltnis', 'binomialverteilung'], grade=11, diff=1)
T.context = 'Tomaten werden weltweit angebaut.'
T.mc('b1', 'A1 1.3', 'Weltweit wurden in einem Jahr auf [[o.F]] km² rund [[o.M]] Megatonnen Tomaten geerntet. In den Niederlanden waren es durchschnittlich [[o.nl]] kg pro m². Jemand behauptet, das sei mehr als das [[o.k]]-Fache des weltweiten Durchschnitts. Welche Aussage trifft zu?',
     '1 Mt = $10^9$ kg, 1 km² = $10^6$ m².', '[[o.b1A]]')
T.mc('d1', 'A5 5.4', 'Jedes Korn eines Saatguts keimt unabhängig mit der Wahrscheinlichkeit [[o.p]] %. Wie groß ist die Wahrscheinlichkeit, dass von [[o.n]] Körnern höchstens [[o.m]] keimen?', 'Binomialverteilung: $P(X \\leq [[o.m]])$.', '[[o.d1A]]')
V = []
for (F, M), nl, k, (p, n, m) in grid([(47625, 182), (50300, 186), (45000, 175), (48900, 190)], [51, 45, 38, 56, 42], [10, 12], [(93, 100, 88), (90, 80, 70), (95, 60, 55), (92, 120, 108), (88, 50, 42)]):
    w = M * 1e9 / (F * 1e6)
    f = nl / w
    if abs(f - k) < 0.3:
        continue
    tx = lambda ok, ww, ff: f'{"Richtig" if ok else "Falsch"}: weltweit rund {de(round(ww, 2))} kg/m², das ist rund das {de(round(ff, 1))}-Fache.'
    o = dict(F=et(F, 0), M=M, nl=nl, k=k, p=p, n=n, m=m)
    o.update(four('b1', tx(f > k, w, f), [tx(f <= k, w, f), tx(nl / (w * 1000) > k, w * 1000, nl / (w * 1000)), tx(nl / (w * 100) > k, w * 100, nl / (w * 100)), tx(nl / (w * 10) > k, w * 10, nl / (w * 10))]))
    P = bcdf(n, p / 100, m)
    o.update(four('d1', f'$\\approx {r4(P)}$', [f'$\\approx {r4(1 - P)}$', f'$\\approx {r4(bcdf(n, p / 100, m - 1))}$', f'$\\approx {r4(math.comb(n, m) * (p / 100) ** m * (1 - p / 100) ** (n - m))}$', f'$\\approx {r4(1 - bcdf(n, p / 100, m - 1))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wasserstand (a3, b)
T = Alt('bhs-2024-PT1-A-wasserstand', 'wasserstand-aenderungsraten-polynom-eigenschaften', 'Wasserstand: Änderungsraten deuten und Eigenschaften von Polynomfunktionen',
        ['teil a', 'mittlere-aenderungsrate', 'momentane-aenderungsrate', 'polynomfunktion', 'kruemmung'], grade=11, diff=2)
T.context = 'Der Wasserstand eines Flusses wird zuerst durch eine Polynomfunktion 3. Grades $f$ und danach durch eine quadratische Funktion $g$ beschrieben ($t$ … Zeit in h, Wasserstand in cm).'
T.gap('a3', 'A4 4.3', 'Zum Zeitpunkt $t_2$ gilt: $f\'(t_2) = \\frac{f([[o.T]]) - f(0)}{[[o.T]]}$. Zum Zeitpunkt $t_2$ ist **(1)** gleich groß wie **(2)** im Intervall $[0;\\ [[o.T]]]$.',
      'Links steht eine Ableitung, rechts ein Differenzenquotient.', '$f\'(t_2)$ ist die momentane Änderungsrate, der Differenzenquotient die mittlere Änderungsrate.')
T.match('b1', 'A3 3.2', 'Man betrachtet $f(t) = [[o.fa]] t^3 [[o.fb]] t^2 + [[o.fc]] t + [[o.fd]]$ und die quadratische Funktion $g$, deren Graph [[o.gtxt]] ist, auf ganz $\\mathbb{R}$. Ordnen Sie den beiden Funktionen jeweils eine zutreffende Fortsetzung zu.',
        'Eine Polynomfunktion 3. Grades hat genau einen Wendepunkt; eine quadratische Funktion genau eine Extremstelle.', '$f$: [[o.fs]]; $g$: hat genau 1 Extremstelle.', nl=2, nr=4)
V = []
for T_, (fa, fb, fc, fd), up, alt in grid([20, 15, 10, 25], [(0.00469, -0.218, 1.48, 164), (0.004, -0.2, 1.3, 150), (0.005, -0.23, 1.6, 172), (-0.003, 0.12, 0.9, 140), (-0.004, 0.15, 1.1, 158)], [0, 1], [0, 1]):
    o = dict(T=T_, fa=dm(fa), fb=('- ' + dm(-fb)) if fb < 0 else ('+ ' + dm(fb)), fc=dm(fc), fd=fd, gtxt='nach oben geöffnet' if up else 'nach unten geöffnet')
    o.update(a3g1a='die momentane Änderungsrate des Wasserstands', a3g1b='der Wasserstand', a3g1c='die prozentuelle Änderung des Wasserstands seit Beginn der Messung',
             a3g2a='die mittlere Änderungsrate des Wasserstands', a3g2b='die absolute Änderung des Wasserstands', a3g2c='die relative Änderung des Wasserstands')
    if alt:
        o.update(a3g1b='die absolute Änderung des Wasserstands', a3g2b='der Wasserstand zu Beginn')
    o['fs'] = 'nimmt beliebig große Funktionswerte an'
    o.update(b1l1='$f$ …', b1l2='$g$ …', b1r1='… nimmt beliebig große Funktionswerte an.', b1r2='… hat genau 1 Extremstelle.', b1r3='… hat 2 Wendepunkte.',
             b1r4='… ist im gesamten Definitionsbereich negativ gekrümmt.' if up else '… ist im gesamten Definitionsbereich positiv gekrümmt.')
    if up:
        # nach oben geöffnetes g nimmt ebenfalls beliebig große Werte an: Zuordnung für f über den Wendepunkt
        o.update(b1r1='… hat genau 1 Wendepunkt.', fs='hat genau 1 Wendepunkt')
    V.append(o)
T.write(V)
