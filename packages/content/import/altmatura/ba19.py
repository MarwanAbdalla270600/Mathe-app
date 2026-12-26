"""Altmatura BHS – Teil A 2017-PT1, Teilaufgaben ohne SRDP-Gegenstück: Vergnügungspark (a, c), Fußballspielen im Park (b), Der Bodensee (a, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, roots, r0, r1, r2, r3, r4

seed(41919)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Vergnügungspark (2017-PT1)
T = Alt('bhs-2017-PT1-A-vergnügungspark', 'vergnuegungspark-baumdiagramm-anreise-binomialterm', 'Vergnügungspark: Anreise im Baumdiagramm und Ereignis zu einem Binomialterm',
        ['teil a', 'baumdiagramm', 'bedingte-wahrscheinlichkeit', 'binomialverteilung'], grade=11, diff=1)
T.context = 'Bei einer Besucherbefragung in einem Vergnügungspark wurde erhoben: [[o.pi]] % der Besucher kommen aus dem Inland; von ihnen reisen [[o.ip]] % mit dem PKW an, die übrigen öffentlich. Von den Besuchern aus dem Ausland reisen [[o.ao]] % öffentlich an, die übrigen mit dem PKW.'
T.mc('a1', 'A5 5.4', 'Mit welcher Wahrscheinlichkeit reist eine zufällig ausgewählte Person [[o.wtxt]]?', 'Baumdiagramm: Pfadwahrscheinlichkeiten multiplizieren, passende Pfade addieren.', '[[o.a1A]]')
T.mc('c1', 'A5 5.5', 'Eine Attraktion wird von jeder Person mit Wahrscheinlichkeit $p$ genutzt; [[o.n]] Personen werden zufällig ausgewählt. Für welches Ereignis $E$ gilt $P(E) = [[o.expr]]$?',
     'Der Exponent von $p$ gibt die Anzahl der Personen an, die die Attraktion nutzen.', '[[o.c1A]]')
V = []
for (pi, ip, ao), w, (n, k, mode) in grid([(60, 45, 90), (55, 40, 85), (70, 50, 80), (65, 35, 75), (50, 55, 88)], ['pkw', 'oeff', 'in-pkw', 'aus-oeff'], [(10, 3, 'p'), (10, 7, 'p'), (12, 4, 'q'), (8, 2, 'p'), (12, 5, 'q')]):
    Pi, Ip, Ao = pi / 100, ip / 100, ao / 100
    pk = Pi * Ip + (1 - Pi) * (1 - Ao)
    vals = {'pkw': ('mit dem PKW an', pk), 'oeff': ('öffentlich an', 1 - pk), 'in-pkw': ('aus dem Inland mit dem PKW an', Pi * Ip), 'aus-oeff': ('aus dem Ausland öffentlich an', (1 - Pi) * Ao)}
    wtxt, val = vals[w]
    wrong = [Pi * Ip, (1 - Pi) * (1 - Ao), Ip + (1 - Ao), (Ip + 1 - Ao) / 2, 1 - pk, pk, (1 - Pi) * Ao, Pi * (1 - Ip), Ao * (1 - Pi) + Pi * (1 - Ip)]
    o = dict(pi=pi, ip=ip, ao=ao, wtxt=wtxt, n=n)
    o.update(four('a1', f'$\\approx {r4(val)}$', [f'$\\approx {r4(x)}$' for x in wrong if 0 < x < 1]))
    if mode == 'p':
        o['expr'] = f'\\binom{{{n}}}{{{k}}} \\cdot p^{{{k}}} \\cdot (1 - p)^{{{n - k}}}'
        ok = f'Genau {k} der {n} Personen nutzen die Attraktion.'
        wr = [f'Genau {n - k} der {n} Personen nutzen die Attraktion.', f'Höchstens {k} der {n} Personen nutzen die Attraktion.', f'Mindestens {k} der {n} Personen nutzen die Attraktion.', f'Höchstens {n - k} der {n} Personen nutzen die Attraktion.']
    else:
        o['expr'] = f'\\sum_{{i = 0}}^{{{k}}} \\binom{{{n}}}{{i}} \\cdot p^{{i}} \\cdot (1 - p)^{{{n} - i}}'
        ok = f'Höchstens {k} der {n} Personen nutzen die Attraktion.'
        wr = [f'Genau {k} der {n} Personen nutzen die Attraktion.', f'Mindestens {k} der {n} Personen nutzen die Attraktion.', f'Weniger als {k} der {n} Personen nutzen die Attraktion.', f'Höchstens {n - k} der {n} Personen nutzen die Attraktion.']
    o.update(four('c1', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Fußballspielen im Park (2017-PT1, b)
T = Alt('bhs-2017-PT1-A-fußballspielen im park', 'fussball-park-flugbahn-fanghoehe-zwei-stellen', 'Fußballspielen im Park: Stellen gleicher Höhe auf einer kubischen Flugbahn',
        ['teil a', 'polynomfunktion', 'gleichung', 'modellieren'], grade=11, diff=1)
T.context = 'Die Flugbahn eines Fußballs wird durch $h(x) = -[[o.a]] \\cdot x^3 + [[o.b]] \\cdot x^2$ mit $x \\geq 0$ beschrieben ($x$ … horizontale Entfernung von der Abschussstelle in m, $h(x)$ … Höhe in m).'
T.mc('b1', 'A2 2.8', 'Julia fängt den Ball in einer Höhe von [[o.H]] m. In welchen horizontalen Entfernungen von der Abschussstelle kann sie sich dabei befinden?', 'Gleichung $h(x) = [[o.H]]$ mit Technologieeinsatz lösen; nur Lösungen mit $0 < x <$ Landestelle sind sinnvoll.', '[[o.b1A]]')
T.mc('b2', 'A3 3.1', 'In welcher Entfernung landet der Ball wieder auf dem Boden?', 'Nullstelle von $h$ mit $x > 0$.', '[[o.b2A]]')
V = []
for (a, b), H in grid([(0.003, 0.057), (0.004, 0.07), (0.0025, 0.05), (0.005, 0.08), (0.0035, 0.06), (0.002, 0.045)], [1.8, 1.5, 2, 1.2, 2.2]):
    h = lambda x: -a * x ** 3 + b * x ** 2
    xl = b / a
    rs = [x for x in roots(lambda x: h(x) - H, 0.01, xl) if 0 < x < xl]
    if len(rs) != 2:
        continue
    x1, x2 = rs
    o = dict(a=dm(a), b=dm(b), H=de(H))
    o.update(four('b1', f'$x_1 \\approx {r2(x1)}$ m oder $x_2 \\approx {r2(x2)}$ m', [f'$x_1 \\approx {r2(x1)}$ m oder $x_2 \\approx {r2(xl)}$ m', f'$x_1 \\approx {r2(2 * b / (3 * a) - x1)}$ m oder $x_2 \\approx {r2(2 * b / (3 * a) + x1)}$ m',
                                                                                 f'$x \\approx {r2(2 * b / (3 * a))}$ m', f'$x_1 \\approx {r2(math.sqrt(H / b))}$ m oder $x_2 \\approx {r2(x2)}$ m']))
    o.update(four('b2', f'nach rund ${r2(xl)}$ m', [f'nach rund ${r2(2 * b / (3 * a))}$ m', f'nach rund ${r2(x2)}$ m', f'nach rund ${r2(b / (3 * a))}$ m', f'nach rund ${r2(math.sqrt(b / a))}$ m']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Der Bodensee (2017-PT1, a, c)
T = Alt('bhs-2017-PT1-A-der bodensee', 'bodensee-erdkruemmung-sichthoehe-radfahrer-einholen', 'Der Bodensee: Erdkrümmung und Sichthöhe, Einholen beim Radfahren',
        ['teil a', 'trigonometrie', 'bogenmass', 'lineare-funktion', 'integral'], grade=11, diff=2)
T.context = 'Ein See misst in seiner längsten Ausdehnung [[o.b]] km (Bogenlänge auf der Erdoberfläche, Erdradius $r = 6371$ km). Aufgrund der Erdkrümmung ist das gegenüberliegende Ufer vom Seeniveau aus nicht zu sehen.'
T.mc('a1', ['A2 2.12', 'A2 2.5'], 'Wie groß ist der Mittelpunktswinkel $\\varphi$, und in welcher Höhe $h$ über dem Seeniveau muss sich ein Beobachter mindestens befinden, damit die Sichtlinie das gegenüberliegende Ufer gerade berührt?',
     '$\\varphi = \\frac{b}{r}$ (Bogenmaß); rechtwinkeliges Dreieck: $\\cos(\\varphi) = \\frac{r}{r + h}$.', '[[o.a1A]]')
T.mc('c1', 'A3 3.8', 'Sabine startet [[o.d0]] km vom Ort A entfernt und fährt mit konstant [[o.vs]] km/h vom Ort A weg. Johanna startet [[o.dt]] h später in A und fährt in dieselbe Richtung mit [[o.vj]] km/h. Wie lange ist Johanna unterwegs, bis sie Sabine einholt?',
     '$S(t) = [[o.d0]] + [[o.vs]] t$ und $J(t) = [[o.vj]] \\cdot (t - [[o.dt]])$ gleichsetzen ($t$ ab Sabines Start).', '[[o.c1A]]')
T.mc('c2', 'A4 4.5', 'Ottos Geschwindigkeit wird durch $v(t)$ beschrieben ($t$ in h, $v(t)$ in km/h). Was beschreibt $\\int_0^{[[o.T]]} v(t)\\,\\mathrm{d}t$?', 'Integral der Geschwindigkeit über die Zeit.', '[[o.c2A]]')
V = []
for b, (d0, vs, dt, vj), Tt in grid([66, 50, 40, 80, 72], [(12, 15, 1, 30), (10, 18, 0.5, 27), (8, 12, 1, 24), (15, 16, 0.5, 28), (6, 14, 1.5, 25)], [2, 3, 1.5]):
    phi = b / 6371
    h = 6371 / math.cos(phi) - 6371
    t = (d0 + vj * dt) / (vj - vs)
    tj = t - dt
    o = dict(b=b, d0=d0, vs=vs, dt=de(dt), vj=vj, T=dm(Tt))
    o.update(four('a1', f'$\\varphi \\approx {dm(round(math.degrees(phi), 3))}°$; $h \\approx {r0(h * 1000)}$ m', [f'$\\varphi \\approx {dm(round(math.degrees(phi), 3))}°$; $h \\approx {r0(6371 * (1 - math.cos(phi)) * 1000)}$ m' if abs(6371 * (1 - math.cos(phi)) - h) * 1000 >= 0.5 else f'$\\varphi \\approx {dm(round(math.degrees(phi), 3))}°$; $h \\approx {r0(h * 2000)}$ m',
                                                                                                         f'$\\varphi \\approx {dm(round(phi, 4))}°$; $h \\approx {r0(h * 1000)}$ m', f'$\\varphi \\approx {dm(round(math.degrees(phi), 3))}°$; $h \\approx {r0(6371 * math.tan(phi) * 1000)}$ m',
                                                                                                         f'$\\varphi \\approx {dm(round(math.degrees(phi), 3))}°$; $h \\approx {r3(h)}$ m']))
    o.update(four('c1', f'rund {de(round(tj, 2))} h', [f'rund {de(round(t, 2))} h', f'rund {de(round(d0 / (vj - vs), 2))} h', f'rund {de(round((d0 + vj * dt) / (vj + vs), 2))} h', f'rund {de(round(d0 / (vj - vs) + dt, 2))} h' if abs(d0 / (vj - vs) + dt - tj) > 0.005 else f'rund {de(round(tj + 0.5, 2))} h']))
    o.update(four('c2', f'Den in den ersten {de(Tt)} Stunden zurückgelegten Weg in km.', [f'Die mittlere Geschwindigkeit in den ersten {de(Tt)} Stunden in km/h.', f'Die Geschwindigkeit nach {de(Tt)} Stunden in km/h.',
                                                                                         f'Die Beschleunigung in den ersten {de(Tt)} Stunden in km/h².', f'Die Fahrzeit für die ersten {de(Tt)} km in h.']))
    V.append(o)
T.write(V)
