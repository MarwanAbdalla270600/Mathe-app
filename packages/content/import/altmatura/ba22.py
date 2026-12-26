"""Altmatura BHS – Teil A 2018-PT2/PT3, Teilaufgaben ohne SRDP-Gegenstück: Kugelstoßen (a, d), Eisenbahn (d), Stausee (b),
Scheunentor (a, c), Statistische Verteilung der Körpermassen (b, c1)."""
import math, statistics, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, roots, Phi, r0, r1, r2, r3, r4

seed(42222)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kugelstoßen (a, d)
T = Alt('bhs-2018-PT2-A-kugelstoßen', 'kugelstossen-weltrekord-faustregel-kugeldurchmesser-dichte', 'Kugelstoßen: lineare Faustregel für den Weltrekord und Durchmesser einer Kugel aus ihrer Dichte',
        ['teil a', 'lineare-funktion', 'kugel', 'einheiten', 'modellieren'], grade=10, diff=1)
T.context = 'Kugelstoßen ist eine olympische Disziplin.'
T.mc('a1', 'A3 3.2', 'Im Jahr [[o.y0]] lag der Weltrekord bei [[o.w0]] m. Laut einer Faustregel verbessert er sich alle [[o.dt]] Jahre um [[o.dw]] cm. Wie lautet die lineare Funktion $f$ ($t$ in Jahren ab [[o.y0]], $f(t)$ in m), und wie groß ist ihre Abweichung vom tatsächlichen Weltrekord von [[o.wr]] m im Jahr [[o.y1]]?',
     'Steigung $= \\frac{[[o.dwm]]}{[[o.dt]]}$ m pro Jahr.', '[[o.a1A]]')
T.mc('d1', ['A2 2.5', 'A1 1.3'], 'Eine Kugel soll die Masse [[o.m]] g haben und einen Durchmesser zwischen [[o.dmin]] cm und [[o.dmax]] cm. Kann man sie aus einer Legierung mit der Dichte [[o.rho]] g/cm³ herstellen?',
     '$V = \\frac{m}{\\varrho}$ und $V = \\frac{4}{3} r^3 \\pi$.', '[[o.d1A]]')
V = []
for (y0, w0, dt, dw, y1, wr), (m, dmin, dmax, rho) in grid([(1948, 17.68, 2.5, 34, 1988, 23.06), (1950, 17.95, 2, 25, 1990, 22.8), (1952, 18.0, 3, 40, 1982, 22.1), (1956, 18.6, 2.5, 30, 1986, 22.6), (1948, 17.68, 4, 50, 1976, 22.0)],
                                                            [(7257, 11, 13, 8.2), (7257, 11, 13, 7.0), (7257, 11, 13, 11.3), (4000, 9.5, 11, 7.8), (4000, 9.5, 11, 5.5), (5000, 10, 12, 7.2)]):
    k = dw / 100 / dt
    f1 = w0 + k * (y1 - y0)
    dev = f1 - wr
    d = 2 * (3 * m / rho / (4 * math.pi)) ** (1 / 3)
    ok = dmin <= d <= dmax
    o = dict(y0=y0, w0=de(w0), dt=de(dt), dw=dw, dwm=dm(dw / 100), y1=y1, wr=de(wr), m=et(m, 0), dmin=de(dmin), dmax=de(dmax), rho=de(rho))
    fx = lambda kk: f'$f(t) = {dm(round(kk, 3))} t + {dm(w0)}$'
    ab = lambda v: f'Abweichung rund {de(round(abs(v), 2))} m'
    o.update(four('a1', f'{fx(k)}; {ab(dev)}', [f'{fx(k * dt)}; {ab(w0 + k * dt * (y1 - y0) - wr)}', f'{fx(k)}; {ab(dev + k * dt)}', f'{fx(k / 10)}; {ab(w0 + k / 10 * (y1 - y0) - wr)}', f'{fx(k)}; {ab(dev - k * dt)}']))
    tx = lambda s, v: f'{s}: Der Durchmesser wäre rund {de(round(v, 2))} cm.'
    o.update(four('d1', tx('Ja' if ok else 'Nein', d), [tx('Nein' if ok else 'Ja', d), tx('Ja' if dmin <= d / 2 <= dmax else 'Nein', d / 2), tx('Ja' if dmin <= (m / rho) ** (1 / 3) <= dmax else 'Nein', (m / rho) ** (1 / 3)),
                                                     tx('Ja' if dmin <= 2 * (m / rho / math.pi) ** (1 / 3) <= dmax else 'Nein', 2 * (m / rho / math.pi) ** (1 / 3))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Eisenbahn (d)
T = Alt('bhs-2018-PT2-A-eisenbahn', 'eisenbahn-sanierung-fahrzeit-quadratische-gleichung', 'Eisenbahn: Fahrzeit vor und nach einer Gleissanierung',
        ['teil a', 'quadratische-gleichung', 'modellieren', 'bewegung'], grade=10, diff=2)
T.context = 'Eine Eisenbahnstrecke ist [[o.L]] km lang. Nach einer Sanierung fahren die Züge um [[o.dv]] km/h schneller, wodurch sich die Fahrzeit um [[o.dttxt]] verringert. $t$ ist die Fahrzeit vor der Sanierung in Stunden.'
T.mc('d1', 'A2 2.8', 'Welche Gleichung beschreibt den Sachverhalt?', 'Geschwindigkeit = Strecke : Zeit; nach der Sanierung: Geschwindigkeit $\\frac{[[o.L]]}{t} + [[o.dv]]$, Fahrzeit $t - [[o.dtm]]$.', '[[o.d1A]]')
T.mc('d2', 'A2 2.8', 'Wie groß ist $t$, und mit welcher Geschwindigkeit fuhren die Züge vor der Sanierung?', 'Quadratische Gleichung lösen; nur die positive Lösung ist sinnvoll.', '[[o.d2A]]')
V = []
for L, dv, (dt, dttxt) in grid([200, 150, 240, 180, 120, 300], [10, 20, 15, 12], [(0.5, 'eine halbe Stunde'), (0.25, 'eine Viertelstunde'), (1, 'eine Stunde'), (0.75, 'eine Dreiviertelstunde')]):
    # (L/t + dv)(t - dt) = L  ->  dv t^2 - dv dt t - L dt = 0
    t = (dv * dt + math.sqrt((dv * dt) ** 2 + 4 * dv * L * dt)) / (2 * dv)
    v = L / t
    if t - dt < 0.5:
        continue
    o = dict(L=L, dv=dv, dttxt=dttxt, dtm=dm(dt))
    eq = lambda a, b: f'$\\left(\\frac{{{L}}}{{t}} {a} {dv}\\right) \\cdot \\left(t {b} {dm(dt)}\\right) = {L}$'
    o.update(four('d1', eq('+', '-'), [eq('-', '+'), eq('+', '+'), eq('-', '-'), f'$\\frac{{{L}}}{{t}} + {dv} = \\frac{{{L}}}{{t}} - {dm(dt)}$']))
    o.update(four('d2', f'$t \\approx {r2(t)}$ h; rund {de(round(v, 1))} km/h', [f'$t \\approx {r2(t - dt)}$ h; rund {de(round(L / (t - dt), 1))} km/h', f'$t \\approx {r2(t)}$ h; rund {de(round(v + dv, 1))} km/h',
                                                                              f'$t \\approx {r2(L / dv * dt)}$ h; rund {de(round(dv / dt, 1))} km/h', f'$t \\approx {r2(t + dt)}$ h; rund {de(round(L / (t + dt), 1))} km/h']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Stausee (b)
T = Alt('bhs-2018-PT2-A-stausee', 'stausee-wasserstand-sperre-dauer-polynom', 'Stausee: Dauer einer Parkplatzsperre bei hohem Wasserstand',
        ['teil a', 'polynomfunktion', 'gleichung', 'modellieren'], grade=11, diff=2)
T.context = 'Der Wasserstand eines Stausees wird durch $h(t) = -[[o.a]] \\cdot 10^{-6} \\cdot t^3 + [[o.b]] \\cdot t^2 + [[o.c]] \\cdot t + [[o.d]]$ mit $0 \\leq t \\leq 150$ beschrieben ($t$ in h, $h(t)$ in m).'
T.mc('b1', 'A2 2.8', 'Ein ufernaher Parkplatz wird gesperrt, solange der Wasserstand [[o.H]] m oder höher ist. Wie lange dauert die Sperre?', '$h(t) = [[o.H]]$ lösen; Differenz der beiden Lösungen im Intervall.', '[[o.b1A]]')
T.mc('b2', 'A4 4.4', 'Wann ist der Wasserstand am höchsten, und wie hoch ist er dann?', 'Nullstelle von $h\'$ im Intervall bestimmen.', '[[o.b2A]]')
V = []
for (a, b, c, d), H in grid([(6, 0.001, 0.005, 5), (5, 0.0009, 0.004, 5.5), (7, 0.0011, 0.006, 4.8), (6.5, 0.001, 0.008, 5.2), (5.5, 0.00085, 0.01, 5), (6, 0.00095, 0.007, 4.6), (6.8, 0.00105, 0.004, 5.3)], [9, 8.5, 9.5, 8, 7.5, 8.8]):
    A = a * 1e-6
    h = lambda t: -A * t ** 3 + b * t ** 2 + c * t + d
    rs = roots(lambda t: h(t) - H, 0, 150)
    if len(rs) != 2:
        continue
    t1, t2 = rs
    tm = (2 * b + math.sqrt(4 * b * b + 12 * A * c)) / (6 * A)
    o = dict(a=dm(a), b=dm(b), c=dm(c), d=dm(d), H=de(H))
    o.update(four('b1', f'rund {de(round(t2 - t1, 1))} h', [f'rund {de(round(t1, 1))} h', f'rund {de(round(t2, 1))} h', f'rund {de(round(150 - t1, 1))} h', f'rund {de(round(2 * (tm - t1), 1))} h' if abs(2 * (tm - t1) - (t2 - t1)) > 0.1 else f'rund {de(round(t2 - t1 + 10, 1))} h']))
    o.update(four('b2', f'nach rund {de(round(tm, 1))} h; rund {de(round(h(tm), 2))} m', [f'nach rund {de(round(b / (3 * A), 1))} h; rund {de(round(h(b / (3 * A)), 2))} m', f'nach 150 h; rund {de(round(h(150), 2))} m',
                                                                                    f'nach rund {de(round(tm, 1))} h; rund {de(round(h(tm) - d, 2))} m', f'nach rund {de(round((t1 + t2) / 2, 1))} h; rund {de(round(H, 2))} m']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Scheunentor (a, c)
T = Alt('bhs-2018-PT3-A-scheunentor', 'scheunentor-bogen-koeffizienten-masse', 'Scheunentor: Koeffizienten des Bogens und Masse des Tors',
        ['teil a', 'quadratische-funktion', 'gleichungssystem', 'einheiten'], grade=10, diff=1)
T.context = 'Ein Scheunentor besteht aus 2 symmetrischen Flügeln, die jeweils [[o.w]] m breit sind. Die Vorderseite ist ein Rechteck mit aufgesetztem Bogen.'
T.mc('a1', 'A3 3.1', 'Der Bogen wird durch $y = a x^2 + b$ beschrieben ($x$ von der Tormitte aus, in m). In der Mitte ist das Tor [[o.H]] m hoch, an den äußeren Rändern [[o.h]] m. Wie groß sind $a$ und $b$?',
     'Punkte $(0 \\mid [[o.H]])$ und $([[o.w]] \\mid [[o.h]])$ einsetzen.', '[[o.a1A]]')
T.mc('c1', 'A1 1.3', 'Die Vorderseite eines anderen Tors hat [[o.A]] m², das Tor ist [[o.dcm]] cm dick und die Materialdichte beträgt [[o.rho]] kg/dm³. Wie groß ist die Masse in Tonnen?', 'Masse = Fläche · Dicke · Dichte; in dm umrechnen.', '[[o.c1A]]')
V = []
for (w, H, h), (A, dcm, rho) in grid([(2, 3.4, 3), (2.5, 4, 3.5), (1.8, 3.2, 2.9), (2.2, 3.6, 3.1), (3, 4.2, 3.6)], [(16, 8, 0.7), (18, 6, 0.65), (14, 10, 0.75), (20, 7, 0.6), (12, 9, 0.8)]):
    a = (h - H) / w ** 2
    mt = A * 100 * dcm / 10 * rho / 1000
    o = dict(w=de(w), H=de(H), h=de(h), A=A, dcm=dcm, rho=de(rho))
    o.update(four('a1', f'$a = {dm(round(a, 4))}$; $b = {dm(H)}$', [f'$a = {dm(round((h - H) / w, 4))}$; $b = {dm(H)}$', f'$a = {dm(round((h - H) / (2 * w) ** 2, 4))}$; $b = {dm(H)}$', f'$a = {dm(round(-a, 4))}$; $b = {dm(H)}$', f'$a = {dm(round(a, 4))}$; $b = {dm(h)}$']))
    o.update(four('c1', f'rund {de(round(mt, 3))} t', [f'rund {de(round(mt * 10, 2))} t', f'rund {de(round(mt / 10, 4))} t', f'rund {de(round(A * dcm * rho / 1000, 4))} t', f'rund {de(round(mt * 1000, 1))} t']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Körpermassen von 12-Jährigen (b, c1)
T = Alt('bhs-2018-PT3-A-statistische verteilung der körpermassen von 12 jährigen', 'koerpermassen-mittelwert-median-normalverteilung-ueber', 'Körpermassen von 12-Jährigen: Mittelwert und Median, Wahrscheinlichkeit einer hohen Körpermasse',
        ['teil a', 'mittelwert', 'median', 'normalverteilung'], grade=10, diff=1)
T.context = 'Körpermassen von 12-jährigen Schülerinnen und Schülern werden statistisch ausgewertet.'
T.mc('b1', 'A5 5.2', 'Eine Schulärztin notiert die Körpermassen von 10 Kindern (in kg): [[o.xs]]. Wie groß sind arithmetisches Mittel und Median?', 'Für den Median die Werte ordnen; bei 10 Werten Mittel aus 5. und 6. Wert.', '[[o.b1A]]')
T.mc('c1', 'A5 5.6', 'Die Körpermasse ist normalverteilt mit $\\mu = [[o.mu]]$ kg und $\\sigma = [[o.sg]]$ kg. Mit welcher Wahrscheinlichkeit hat ein zufällig ausgewähltes Kind mehr als [[o.g]] kg?', '$P(X > g) = 1 - \\Phi(\\frac{g - \\mu}{\\sigma})$.', '[[o.c1A]]')
V = []
for xs, (mu, sg, g) in grid([[37, 34, 38, 48, 68, 38, 40, 48, 38, 47], [41, 36, 39, 52, 44, 37, 61, 40, 43, 39], [35, 42, 38, 45, 39, 58, 41, 36, 44, 40], [44, 39, 47, 36, 41, 65, 38, 42, 40, 46], [33, 40, 37, 49, 42, 36, 55, 39, 41, 38]],
                            [(42, 3.5, 45), (40, 4, 46), (43, 3, 48), (41, 4.5, 47), (44, 3.8, 50)]):
    m, md = statistics.mean(xs), statistics.median(xs)
    p = 1 - Phi((g - mu) / sg)
    o = dict(xs=', '.join(map(str, xs)), mu=dm(mu), sg=dm(sg), g=g)
    o.update(four('b1', f'$\\bar{{x}} = {r1(m)}$ kg; Median {de(md)} kg', [f'$\\bar{{x}} = {r1(md)}$ kg; Median {de(round(m, 1))} kg', f'$\\bar{{x}} = {r1(m)}$ kg; Median {de((xs[4] + xs[5]) / 2)} kg' if (xs[4] + xs[5]) / 2 != md else f'$\\bar{{x}} = {r1(m)}$ kg; Median {de(md + 1)} kg',
                                                                       f'$\\bar{{x}} = {r1((sum(xs) - max(xs)) / 9)}$ kg; Median {de(md)} kg', f'$\\bar{{x}} = {r1(m)}$ kg; Median {de(statistics.median(sorted(xs)[:9]))} kg' if statistics.median(sorted(xs)[:9]) != md else f'$\\bar{{x}} = {r1(m)}$ kg; Median {de(md - 1)} kg']))
    o.update(four('c1', f'$\\approx {r4(p)}$', [f'$\\approx {r4(1 - p)}$', f'$\\approx {r4(1 - Phi((g - mu) / sg ** 2))}$', f'$\\approx {r4(0.5 - p)}$', f'$\\approx {r4(p / 2)}$']))
    V.append(o)
T.write(V)
