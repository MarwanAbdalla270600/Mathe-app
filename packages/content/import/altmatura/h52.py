"""Altmatura BHS – Teil B 2019-PT3, Teile ohne SRDP-Gegenstück: Straßenbahn HTL/BAfEP (b; c nur mit Abbildung), Kfz-Bestand HAK/HUM/HTL/BAfEP (a, b, d)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, gauss, linreg, et

seed(32152)


def et_(x):
    return et(round(x, -3), 0)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def quad(f, a, b, n=4000):
    h = (b - a) / n
    return sum(f(a + (i + 0.5) * h) for i in range(n)) * h


# ---------------------------------------------------------------- Straßenbahn (HTL, BAfEP)
T = Alt('bhs-2019-PT3-B-HTL-straßenbahn', 'strassenbahn-gleisverbindung-knickfrei-polynom-laenge', 'Straßenbahn: knickfreie Gleisverbindung als Polynom 3. Grades und ihre Länge',
        ['teil b', 'polynomfunktion', 'gleichungssystem', 'knickfrei', 'bogenlaenge'], grade=12, diff=3, mins=15, also=['bhs-2019-PT3-B-BAFEP-straßenbahn'])
T.context = ('Zwei geradlinige Gleise enden in den Punkten $A = ([[o.xa]] \\mid [[o.ya]])$ und $B = ([[o.xb]] \\mid [[o.yb]])$ (Ansicht von oben, $x$, $y$ in km). Das Gleis bei $A$ hat die Steigung $[[o.ka]]$, das Gleis bei $B$ die Steigung $[[o.kb]]$. '
             'Die Gleise werden durch $g(x) = a x^3 + b x^2 + c x + d$ knickfrei verbunden (gleicher Funktionswert und gleiche Steigung an den Anschlussstellen).')
T.mc('b1', ['B-HTL 3.3', 'B-BAFEP 4.1', 'A3 3.3'], 'Welches Gleichungssystem liefert die Koeffizienten von $g$?', '$g(x_A)$, $g(x_B)$, $g\'(x_A)$, $g\'(x_B)$', '[[o.b1A]]')
T.mc('b2', ['B-HTL 4.5', 'A4 4.8'], 'Wie lang ist die Gleisverbindung zwischen $A$ und $B$?', 'Bogenlänge $\\int_{x_A}^{x_B} \\sqrt{1 + (g\'(x))^2}\\,dx$', '[[o.b2A]]')
V = []
for (xa, ya, ka), (xb, yb, kb) in grid([(1, 0, 0), (0, 0, 0), (1, 1, 0), (2, 0, 0.5), (0, 1, 0)], [(5, 4, 1), (4, 3, 1), (6, 4, 0.5), (5, 3, 0), (6, 5, 1)]):
    if xb - xa < 3:
        continue
    eq = lambda x: [x ** 3, x ** 2, x, 1]
    dq = lambda x: [3 * x * x, 2 * x, 1, 0]
    a, b, c, d = gauss([eq(xa), eq(xb), dq(xa), dq(xb)], [ya, yb, ka, kb])
    o = dict(xa=xa, ya=ya, xb=xb, yb=yb, ka=dm(ka), kb=dm(kb))
    li = lambda co, r: ' + '.join(f'{dm(v)} {s}' if v != 1 else s for v, s in zip(co, 'abcd') if v != 0) + f' = {dm(r)}'
    sy = lambda *e: '; '.join(f'${x}$' for x in e)
    o.update(four('b1', sy(li(eq(xa), ya), li(eq(xb), yb), li(dq(xa), ka), li(dq(xb), kb)),
                  [sy(li(eq(xa), ya), li(eq(xb), yb), li(eq(xa), ka), li(eq(xb), kb)), sy(li(eq(xa), ka), li(eq(xb), kb), li(dq(xa), ya), li(dq(xb), yb)),
                   sy(li(eq(xa), ya), li(eq(xb), yb), li([6 * xa, 2, 0, 0], ka), li([6 * xb, 2, 0, 0], kb)), sy(li(eq(xa), yb), li(eq(xb), ya), li(dq(xa), ka), li(dq(xb), kb))]))
    gp = lambda x: 3 * a * x * x + 2 * b * x + c
    L = quad(lambda x: math.sqrt(1 + gp(x) ** 2), xa, xb)
    km = lambda x: f'rund {de(round(x, 2))} km'
    o.update(four('b2', km(L), [km(math.hypot(xb - xa, yb - ya)), km(quad(lambda x: 1 + gp(x) ** 2, xa, xb)), km((xb - xa) + (yb - ya)), km(quad(lambda x: math.sqrt(1 + gp(x) ** 2), xa, (xa + xb) / 2))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kfz-Bestand (HAK, HUM, HTL, BAfEP)
T = Alt('bhs-2019-PT3-B-HAK-kfz bestand', 'kfz-bestand-regression-mittleres-wachstum-verdopplung-logistisch', 'Kfz-Bestand: lineare Regression, mittleres Wachstum, Verdopplungszeit und logistischer Grenzwert',
        ['teil b', 'lineare-regression', 'exponentielles-wachstum', 'verdopplungszeit', 'logistisches-wachstum'], grade=12, diff=2, mins=25,
        also=['bhs-2019-PT3-B-HUM-kfz bestand', 'bhs-2019-PT3-B-HTL-kfz bestand', 'bhs-2019-PT3-B-BAFEP-kfz bestand'])
T.context = 'Kfz-Bestand in Millionen jeweils zum Jahresende: [[o.tab]].'
T.mc('a1', ['B-HAK 5.2', 'B-HUM 5.2', 'B-BAFEP 5.1', 'A3 3.3'], 'Welche Gleichung hat die lineare Regressionsfunktion $K$ ($t$ in Jahren, $t = 0$ für [[o.j0]])?', 'Lineare Regression mit Technologie', '[[o.a1A]]')
T.mc('a2', ['B-HAK 5.2', 'B-HUM 5.2', 'B-BAFEP 5.1', 'A3 3.4'], 'Was bedeutet die Steigung von $K$, und nach welcher Zeit ist gemäß $K$ mit [[o.Z]] Millionen Kfz zu rechnen?', 'Steigung = Änderung pro Jahr; $K(t) = [[o.Z]]$ lösen', '[[o.a2A]]')
T.mc('b1', ['B-HAK 3.5', 'B-HUM 3.5', 'B-HTL 4.1', 'A1 1.5'], 'Jemand rechnet $\\sqrt[20]{\\frac{[[o.yE]]}{[[o.yA]]}} - 1 \\approx [[o.r]]$. Was bedeutet das Ergebnis?', 'Mittlere relative Änderung pro Jahr', '[[o.b1A]]')
T.mc('b2', ['B-HAK 3.5', 'B-HUM 3.5', 'B-HTL 4.1', 'A3 3.2'], 'Weiters wird $2 = [[o.q]]^t$ gelöst: $t = \\frac{\\ln(2)}{\\ln([[o.q]])} \\approx [[o.td]]$. Was bedeutet diese Zahl?', 'Wann hat sich der Bestand verdoppelt?', '[[o.b2A]]')
T.mc('d', ['B-HAK 3.5', 'B-HUM 3.5', 'B-HTL 4.1', 'A3 3.4'], 'In einem logistischen Modell gilt $K_L(t) = \\frac{[[o.zl]]}{[[o.n1]] + [[o.n2]] \\cdot e^{-[[o.k]] t}}$. Welchem Wert nähert sich der Kfz-Bestand langfristig, und warum?', 'Grenzwert für $t \\to \\infty$', '[[o.dA]]')
V = []
data = [(1992, [4.5, 5.2, 5.4, 5.8, 6.3]), (1990, [4.1, 4.7, 5.1, 5.6, 6.0]), (1995, [4.9, 5.3, 5.7, 6.0, 6.6]), (1993, [4.3, 4.9, 5.5, 5.9, 6.2])]
for (j0, ys), Z, (zl, n1, n2, k) in grid(data, [7, 7.5, 8, 8.5], [(22.5, 3, 2, 0.06264), (24, 3, 2, 0.06), (21, 3, 1.5, 0.07), (32, 4, 3, 0.05), (27, 4, 2, 0.065)]):
    xs = [0, 5, 10, 15, 20]
    kk, dd = linreg(xs, ys)
    o = dict(tab='; '.join(f'{j0 + x}: ${dm(y)}$' for x, y in zip(xs, ys)), j0=j0, Z=de(Z), T=20, yA=dm(ys[0]), yE=dm(ys[-1]))
    eq = lambda a, b: f'$K(t) = {dm(round(a, 3))} \\cdot t + {dm(round(b, 2))}$'
    o.update(four('a1', eq(kk, dd), [eq((ys[-1] - ys[0]) / 20, ys[0]), eq(kk * 5, dd), eq(kk, ys[0]), eq(kk, dd + 5 * kk)]))
    tz = (Z - dd) / kk
    tx = lambda per, t: f'Der Bestand nimmt jährlich um rund {et_(per)} Kfz zu; {de(round(t, 1))} Jahre nach Ende {j0}.'
    o.update(four('a2', tx(kk * 1e6, tz), [tx(kk * 1e6, Z / kk), tx(kk * 1e6, (Z - ys[0]) / ((ys[-1] - ys[0]) / 20)), tx(kk * 5e6, tz / 5), tx(kk * 1e6, tz + 20)]))
    q = (ys[-1] / ys[0]) ** (1 / 20)
    o.update(r=dm(round(q - 1, 4)), q=dm(round(q, 4)), td=dm(round(math.log(2) / math.log(q), 1)))
    pr = round(100 * (q - 1), 1)
    o.update(four('b1', f'Der Kfz-Bestand ist von {j0} bis {j0 + 20} im Mittel um rund {de(pr)} % pro Jahr gewachsen.',
                  [f'Der Kfz-Bestand ist von {j0} bis {j0 + 20} insgesamt um rund {de(pr)} % gewachsen.', f'Der Kfz-Bestand ist von {j0} bis {j0 + 20} jährlich um rund {de(pr)} Millionen gewachsen.',
                   f'Der Kfz-Bestand wächst jedes Jahr um genau {de(pr)} %.', f'Der Kfz-Bestand ist von {j0} bis {j0 + 20} im Mittel um rund {de(round(pr / 20, 2))} % pro Jahr gewachsen.']))
    td = round(math.log(2) / math.log(q), 1)
    o.update(four('b2', f'Bei gleichbleibendem mittlerem Wachstum verdoppelt sich der Kfz-Bestand in rund {de(td)} Jahren.',
                  [f'Nach rund {de(td)} Jahren ist der Kfz-Bestand um 2 Millionen gewachsen.', f'Der Kfz-Bestand halbiert sich in rund {de(td)} Jahren.',
                   f'Nach rund {de(td)} Jahren beginnt der Bestand zu sinken.', f'Nach rund {de(td)} Jahren hat der Bestand um 2 % zugenommen.']))
    lim = zl / n1
    lv = lambda v, why: f'gegen ${dm(round(v, 2))}$ Millionen, {why}'
    o.update(k=dm(k), zl=dm(zl), n1=n1, n2=dm(n2))
    o.update(four('d', lv(lim, f'weil $e^{{-{dm(k)} t}} \\to 0$ und damit $K_L(t) \\to \\frac{{{dm(zl)}}}{{{n1}}}$'),
                  [lv(zl / (n1 + n2), 'weil $K_L(0)$ der größte Wert ist'), lv(zl, f'weil der Nenner gegen 1 geht'), lv(zl / n2, f'weil $e^{{-{dm(k)} t}} \\to 1$'),
                   lv(lim, f'weil $e^{{-{dm(k)} t}} \\to \\infty$')]))
    V.append(o)
T.write(V)
