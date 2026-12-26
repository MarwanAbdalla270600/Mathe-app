"""Altmatura BHS – Teil B 2018-PT2, Teile ohne SRDP-Gegenstück: Schokoriegel BAfEP (a, b), Motorbootrennen HTL (b1, c1), Energieverbrauch HTL (a, b)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, Phi, zq, solve

seed(32143)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Schokoriegel (BAfEP)
T = Alt('bhs-2018-PT2-B-BAFEP-schokoriegel', 'schokoriegel-packungspreis-prozent-normalverteilung-masse', 'Schokoriegel: versteckte Preiserhöhung und normalverteilte Masse',
        ['teil b', 'prozent', 'normalverteilung', 'wendepunkt', 'quantil'], grade=11, diff=2, mins=20)
T.context = 'Schokoriegel werden in Packungen verkauft; ihre Masse ist annähernd normalverteilt.'
T.mc('a', 'A1 1.4', 'Bisher kostete eine Packung mit [[o.n1]] Schokoriegeln € [[o.p1]], nun kostet eine Packung mit [[o.n2]] Riegeln € [[o.p2]]. Um wie viel Prozent ist ein einzelner Riegel in der neuen Packung teurer?',
     'Stückpreise vergleichen: $\\frac{\\text{neu}}{\\text{alt}} - 1$', '[[o.aA]]')
T.mc('b1', ['B-BAFEP 5.2', 'A5 5.5'], 'Die Masse ist normalverteilt mit $\\mu = [[o.mu]]$ g und $\\sigma = [[o.sg]]$ g. An welchen Stellen hat der Graph der Dichtefunktion seine Wendepunkte, und wo liegt sein Maximum?', 'Wendestellen bei $\\mu \\pm \\sigma$', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 5.2', 'A5 5.6'], 'Mit welcher Wahrscheinlichkeit wiegt ein zufällig ausgewählter Riegel weniger als [[o.g]] g?', '$P(X < [[o.g]])$ mit Technologie', '[[o.b2A]]')
T.mc('b3', ['B-BAFEP 5.2', 'A5 5.6'], 'Welche Masse hat ein Riegel mindestens, wenn er zu den schwersten [[o.q]] % zählt?', '$P(X \\geq m) = [[o.qd]]$', '[[o.b3A]]')
V = []
for (n1, p1, n2, p2), (mu, sg), dg, q in grid([(5, 1.79, 6, 2.49), (4, 1.49, 5, 2.19), (6, 2.29, 8, 3.49), (5, 1.99, 4, 1.89), (10, 3.49, 12, 4.79)], [(48, 1.3), (50, 1.5), (45, 1.2), (52, 2), (40, 1.1)],
                                              [2.3, 2, 1.5, 2.5], [20, 10, 15, 25]):
    g = round(mu - dg * sg)
    o = dict(n1=n1, p1=de(p1), n2=n2, p2=de(p2), mu=dm(mu), sg=dm(sg), g=g, q=q, qd=dm(q / 100))
    r = (p2 / n2) / (p1 / n1) - 1
    pc = lambda x: f'um rund {de(round(100 * x, 1))} %'
    o.update(four('a', pc(r), [pc(x) for x in (p2 / p1 - 1, 1 - (p1 / n1) / (p2 / n2), (p2 - p1) / p2, r * n2 / n1, r / 2) if x > 0 and abs(x - r) > 0.004]))
    wp = lambda a, b, c: f'Wendestellen bei ${dm(a)}$ g und ${dm(b)}$ g, Maximum bei ${dm(c)}$ g'
    o.update(four('b1', wp(round(mu - sg, 2), round(mu + sg, 2), mu), [wp(round(mu - 2 * sg, 2), round(mu + 2 * sg, 2), mu), wp(mu - 1, mu + 1, mu), wp(round(mu - sg / 2, 2), round(mu + sg / 2, 2), mu),
                                                                      wp(round(mu - 1.96 * sg, 2), round(mu + 1.96 * sg, 2), mu)]))
    p = Phi((g - mu) / sg)
    pp = lambda x: f'rund {de(round(100 * x, 2))} %'
    o.update(four('b2', pp(p), [pp(1 - p), pp(Phi((g - mu) / sg ** 2)), pp(Phi((g - mu) / sg) / 2), pp(Phi((g + 0.5 - mu) / sg))]))
    m = mu + zq(1 - q / 100) * sg
    gm = lambda x: f'rund {de(round(x, 2))} g'
    o.update(four('b3', gm(m), [gm(mu - zq(1 - q / 100) * sg), gm(mu + zq(1 - q / 200) * sg), gm(mu + zq(1 - q / 100)), gm(mu + q / 100 * sg)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Motorbootrennen (HTL)
T = Alt('bhs-2018-PT2-B-HTL-motorbootrennen', 'motorbootrennen-tangente-anfangsbeschleunigung-wegformel', 'Motorbootrennen: Tangentensteigung als Anfangsbeschleunigung und Weg als Integral',
        ['teil b', 'tangente', 'beschleunigung', 'integral', 'weg-zeit'], grade=12, diff=2, mins=15)
T.context = 'Die Geschwindigkeit des Motorboots B während einer Wettfahrt ist $v_B(t) = [[o.a]] \\cdot \\left(1 - e^{-[[o.k]] \\cdot t}\\right)$ mit $t \\geq 0$ ($t$ in s, $v_B(t)$ in m/s).'
T.mc('b1', ['B-HTL 4.4', 'A4 4.2'], 'Im Geschwindigkeit-Zeit-Diagramm wird die Tangente $h_B$ an den Graphen von $v_B$ zur Zeit $t = 0$ gelegt. Was gibt ihre Steigung an, und wie groß ist sie?', '$v_B\'(0)$', '[[o.b1A]]')
T.mc('c1', ['B-HTL 4.5', 'A4 4.8'], 'Mit welcher Formel berechnet man den Weg $s$, den das Boot B in den ersten $n$ Sekunden zurücklegt, und wie groß ist er für $n = [[o.n]]$?', 'Weg = Integral der Geschwindigkeit', '[[o.c1A]]')
V = []
for a, k, n in grid([14, 12, 16, 18, 15], [0.1, 0.15, 0.2, 0.08, 0.12], [10, 20, 30]):
    o = dict(a=a, k=dm(k), n=n)
    acc = a * k
    tx = lambda what, val: f'{what}: ${dm(round(val, 2))}$ m/s²'
    o.update(four('b1', tx('die Beschleunigung von Boot B beim Start', acc), [tx('die mittlere Beschleunigung von Boot B während der Fahrt', acc), tx('die Beschleunigung von Boot B beim Start', a),
                                                                            tx('die Beschleunigung von Boot B beim Start', k), tx('die Endgeschwindigkeit von Boot B', acc)]))
    s = a * (n - (1 - math.exp(-k * n)) / k)
    fs = lambda f, v: f'$s = {f}$; $s \\approx {dm(round(v, 1))}$ m'
    o.update(four('c1', fs('\\int_0^n v_B(t)\\,dt', s), [fs('v_B(n) \\cdot n', a * (1 - math.exp(-k * n)) * n), fs('\\int_0^n v_B\'(t)\\,dt', a * (1 - math.exp(-k * n))),
                                                         fs('\\frac{v_B(n)}{n}', a * (1 - math.exp(-k * n)) / n), fs('\\int_0^n v_B(t)\\,dt', a * n)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Energieverbrauch (HTL)
T = Alt('bhs-2018-PT2-B-HTL-energieverbrauch', 'energieverbrauch-trend-sinus-minimum-schwelle-trapez', 'Energieverbrauch: Trend mit Jahresschwankung, Minimumstelle und Trapezformel',
        ['teil b', 'winkelfunktion', 'extremstellen', 'integral', 'trapezregel'], grade=12, diff=3, mins=20)
T.context = 'Der voraussichtliche Energieverbrauch einer Großstadt pro Tag wird für die nächsten 5 Jahre durch $E(t) = [[o.c]] + [[o.m]] \\cdot t + [[o.A]] \\cdot \\sin\\left(\\frac{2 \\pi t}{365} + \\frac{\\pi}{2}\\right)$ mit $t \\geq 0$ modelliert ($t$ in Tagen, $E(t)$ in GWh/Tag).'
T.mc('a1', ['B-HTL 3.3', 'A3 3.2'], 'Nach wie vielen Tagen liegt der Energieverbrauch ab dann ständig über [[o.S]] GWh pro Tag?', 'Ab dem Minimum, das erstmals über dem Schwellenwert liegt: letzte Schnittstelle mit $y = [[o.S]]$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 4.4', 'A4 4.3'], 'Wo liegt die Minimumstelle von $E$ im Intervall $\\lbrack 400;\\ 700 \\rbrack$?', '$E\'(t) = 0$ mit Technologie lösen.', '[[o.a2A]]')
T.mc('b', ['B-HTL 4.5', 'A4 4.8'], 'Was wird mit $\\frac{E([[o.t1]]) + E([[o.t2]])}{2} \\cdot [[o.dt]]$ näherungsweise berechnet?', 'Trapez unter dem Graphen von $E$', '[[o.bA]]')
V = []
for (c, m, A), S, (t1, dt) in grid([(8.9, 0.0002, 0.1), (8.5, 0.0003, 0.12), (9.2, 0.00025, 0.08), (7.8, 0.0004, 0.15)], [0.15, 0.2, 0.25], [(1400, 100), (1000, 50), (1200, 200), (800, 100), (1500, 30)]):
    E = lambda t: c + m * t + A * math.sin(2 * math.pi * t / 365 + math.pi / 2)
    dE = lambda t: m + A * 2 * math.pi / 365 * math.cos(2 * math.pi * t / 365 + math.pi / 2)
    thr = round(c + S + 0.0, 2)
    ts = [t for t in range(0, 1826) if E(t) <= thr]
    if not ts or ts[-1] > 1700 or ts[-1] < 200:
        continue
    tl = solve(lambda t: E(t) - thr, ts[-1], ts[-1] + 1)
    tmin = solve(dE, 450, 650)
    if not 400 < tmin < 700:
        continue
    o = dict(c=dm(c), m=dm(m), A=dm(A), S=de(thr), t1=t1, t2=t1 + dt, dt=dt)
    dd = lambda x: f'nach rund {round(x)} Tagen'
    alts = [tl - 365, tl + 182, tl / 2, (thr - c) / m]
    o.update(four('a1', dd(tl), [dd(x) for x in alts if x > 0 and abs(x - tl) > 20]))
    mn = lambda x: f'$t \\approx {dm(round(x, 1))}$'
    o.update(four('a2', mn(tmin), [mn(x) for x in (547.5, tmin - 182.5, tmin + 91, tmin + 365) if abs(x - tmin) > 0.5]))
    o.update(four('b', f'der Energieverbrauch (in GWh) vom Tag {t1} bis zum Tag {t1 + dt} (Trapez unter dem Graphen)',
                  [f'der mittlere Energieverbrauch pro Tag vom Tag {t1} bis zum Tag {t1 + dt}', f'die Änderung des Energieverbrauchs vom Tag {t1} bis zum Tag {t1 + dt}',
                   f'der Energieverbrauch am Tag {t1 + dt // 2}', f'die mittlere Änderungsrate des Energieverbrauchs vom Tag {t1} bis zum Tag {t1 + dt}']))
    V.append(o)
T.write(V)
