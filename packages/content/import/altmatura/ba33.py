"""Altmatura BHS – Teil A 2023-PT3, Teilaufgaben ohne SRDP-Gegenstück: Käse (c), Bremsvorgänge (a), Fluggepäck (a, b1)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, Phi, r0, r1, r2, r3, r4

seed(42733)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Käse (c)
T = Alt('bhs-2023-PT3-A-käse', 'kaese-trockenmasse-fett-in-trockenmasse', 'Käse: Trockenmasse, Wasser und Fett in der Trockenmasse',
        ['teil a', 'prozent', 'anteile'], grade=9, diff=1)
T.context = 'Bei Käse ist die Gesamtmasse die Summe aus der Trockenmasse und der Masse an enthaltenem Wasser.'
T.mc('c1', 'A1 1.5', 'Ein Käsestück hat eine Gesamtmasse von [[o.M]] g, sein Wasseranteil beträgt [[o.w]] %. Der Fettanteil in der Trockenmasse wird mit [[o.f]] % angegeben. Welche Aussage trifft zu?',
     'Trockenmasse = Gesamtmasse minus Wasser; der Fettanteil bezieht sich nur auf die Trockenmasse.', '[[o.c1A]]')
V = []
for M, w, f, which in grid([120, 150, 200, 250, 180, 100], [35, 40, 45, 30, 50], [40, 45, 50, 30], [0, 1, 2, 3]):
    D = M * (1 - w / 100)
    F = D * f / 100
    W = M - D
    fs = F / M * 100
    st = [(f'Die Trockenmasse beträgt {de(round(D, 1))} g.', f'Die Trockenmasse beträgt {de(round(M - w, 1))} g.'),
          (f'Die Fettmasse beträgt {de(round(F, 1))} g.', f'Die Fettmasse beträgt {de(round(M * f / 100, 1))} g.'),
          (f'Der Fettanteil an der Gesamtmasse beträgt {de(round(fs, 1))} %.', f'Der Fettanteil an der Gesamtmasse beträgt {f} %.'),
          (f'Die Wassermasse beträgt {de(round(W, 1))} g.', f'Die Wassermasse beträgt {de(round(D * w / 100, 1))} g.')]
    ok = st[which][0]
    wr = [s[1] for i, s in enumerate(st) if i != which] + [f'Der Anteil der Trockenmasse an der Gesamtmasse beträgt {w} %.']
    o = dict(M=M, w=w, f=f)
    o.update(four('c1', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bremsvorgänge (a)
T = Alt('bhs-2023-PT3-A-bremsvorgänge', 'bremsvorgang-lkw-anfangsgeschwindigkeit-stillstand', 'Bremsvorgänge: Anfangsgeschwindigkeit in km/h und Zeitpunkt des Stillstands',
        ['teil a', 'ableitung', 'geschwindigkeit', 'einheiten'], grade=11, diff=1)
T.context = 'Ein LKW bremst vor einer Kreuzung ab. Seine Weg-Zeit-Funktion vom Beginn des Bremsvorgangs bis zum Stillstand lautet $s(t) = [[o.v0]] t - [[o.c]] t^2$ ($t$ in s, $s(t)$ in m).'
T.mc('a1', ['A4 4.4', 'A1 1.3'], 'Wie groß ist die Geschwindigkeit des LKW zu Beginn des Bremsvorgangs in km/h?', '$v(t) = s\'(t)$; 1 m/s = 3,6 km/h.', '[[o.a1A]]')
T.mc('a2', 'A4 4.4', 'Zu welchem Zeitpunkt kommt der LKW zum Stillstand, und wie lang ist der Bremsweg?', 'Stillstand: $v(t) = 0$; Bremsweg: $s$ zu diesem Zeitpunkt.', '[[o.a2A]]')
V = []
for v0, c in grid([12, 15, 14, 18, 10, 16, 20], [1, 1.5, 2, 1.25, 2.5]):
    ts = v0 / (2 * c)
    sb = v0 * ts - c * ts * ts
    o = dict(v0=dm(v0), c=dm(c) + ' \\cdot' if c != 1 else '')
    o.update(four('a1', f'{de(round(v0 * 3.6, 1))} km/h', [f'{de(round(v0 / 3.6, 2))} km/h', f'{v0} km/h', f'{de(round((v0 - 2 * c) * 3.6, 1))} km/h', f'{de(round(v0 * 3.6 / 2, 1))} km/h']))
    tx = lambda t, s: f'nach {de(round(t, 2))} s; Bremsweg rund {de(round(s, 1))} m'
    o.update(four('a2', tx(ts, sb), [tx(v0 / c, sb), tx(ts, v0 * ts), tx(2 * ts, sb), tx(ts / 2, v0 * ts / 2 - c * ts * ts / 4)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Fluggepäck (a, b1)
T = Alt('bhs-2023-PT3-A-fluggepäck', 'fluggepaeck-mittelwert-standardabweichung-median-normalverteilung', 'Fluggepäck: Mittelwert und Standardabweichung aus Häufigkeiten, Median und Normalverteilung',
        ['teil a', 'arithmetisches-mittel', 'standardabweichung', 'median', 'normalverteilung'], grade=11, diff=2)
T.context = 'Bei einer Fluglinie darf jeder Fluggast höchstens 2 Gepäckstücke aufgeben. $H_0$, $H_1$, $H_2$ sind die absoluten Häufigkeiten der Fluggäste mit 0, 1 bzw. 2 Gepäckstücken; $\\bar x$ ist das arithmetische Mittel.'
T.mc('a1', 'A5 5.2', 'Mit welcher Formel berechnet man $\\bar x$?', 'Summe aller Gepäckstücke durch die Anzahl der Fluggäste.', '[[o.a1A]]')
T.mc('a2', 'A5 5.2', 'Welcher Ausdruck gibt in jedem Fall die Standardabweichung der Anzahl der Gepäckstücke pro Fluggast an?', 'Quadrierte Abweichungen der Werte mit ihren Häufigkeiten gewichten, durch die Anzahl der Fluggäste dividieren, Wurzel ziehen.', '[[o.a2A]]')
T.mc('a3', 'A5 5.1', 'In einer Reisegruppe von [[o.n]] Fluggästen beträgt der Median der Anzahl der Gepäckstücke [[o.md]]. Genau [[o.h0]] Fluggäste haben kein Gepäckstück. Welche Aufteilung ist möglich?', 'Ordnen Sie die Werte der Größe nach: Welche Werte stehen in der Mitte?', '[[o.a3A]]')
T.mc('b1', 'A5 5.6', 'Die Masse eines Gepäckstücks ist normalverteilt mit $\\mu = [[o.mu]]$ kg und $\\sigma = [[o.sg]]$ kg. Mit welcher Wahrscheinlichkeit hat ein Gepäckstück eine Masse von mindestens [[o.x]] kg?', '$P(X \\geq [[o.x]]) = 1 - \\Phi\\left(\\frac{[[o.x]] - \\mu}{\\sigma}\\right)$', '[[o.b1A]]')
V = []
for (n, h0, md), (mu, sg, x), form in grid([(12, 5, 2), (10, 2, 1), (14, 6, 2), (11, 3, 1), (12, 2, 1), (9, 4, 2), (15, 4, 1)], [(20, 2, 25), (18, 2.5, 22), (21, 3, 26), (19, 1.5, 22), (20, 2.5, 24)], [0, 1]):
    o = dict(n=n, h0=h0, md=md, mu=mu, sg=dm(sg), x=x)
    mean = '$\\bar x = \\frac{H_1 + 2 \\cdot H_2}{H_0 + H_1 + H_2}$'
    o.update(four('a1', mean, ['$\\bar x = \\frac{H_0 + H_1 + H_2}{3}$', '$\\bar x = \\frac{0 + 1 + 2}{H_0 + H_1 + H_2}$', '$\\bar x = \\frac{H_1 + 2 \\cdot H_2}{3}$', '$\\bar x = \\frac{H_0 + H_1 + H_2}{H_1 + 2 \\cdot H_2}$']))
    sd = '$\\sqrt{\\frac{(0 - \\bar x)^2 \\cdot H_0 + (1 - \\bar x)^2 \\cdot H_1 + (2 - \\bar x)^2 \\cdot H_2}{H_0 + H_1 + H_2}}$'
    o.update(four('a2', sd, ['$\\sqrt{\\frac{(0 - \\bar x)^2 + (1 - \\bar x)^2 + (2 - \\bar x)^2}{3}}$', '$\\sqrt{\\frac{(H_0 - \\bar x)^2 + (H_1 - \\bar x)^2 + (H_2 - \\bar x)^2}{3}}$',
                             '$\\sqrt{\\frac{(0 - \\bar x)^2 \\cdot H_0 + (1 - \\bar x)^2 \\cdot H_1 + (2 - \\bar x)^2 \\cdot H_2}{H_1 + 2 \\cdot H_2}}$', '$\\sqrt{\\frac{(H_0 - \\bar x)^2 \\cdot 0 + (H_1 - \\bar x)^2 \\cdot 1 + (H_2 - \\bar x)^2 \\cdot 2}{H_0 + H_1 + H_2}}$']))
    # gültige Aufteilungen (H1, H2) mit H0 + H1 + H2 = n und Median md
    def med(h1, h2):
        L = [0] * h0 + [1] * h1 + [2] * h2
        m = len(L)
        return L[m // 2] if m % 2 else (L[m // 2 - 1] + L[m // 2]) / 2
    rest = n - h0
    pairs = [(h1, rest - h1) for h1 in range(rest + 1)]
    good = [p for p in pairs if med(*p) == md]
    bad = [p for p in pairs if med(*p) != md]
    if not good or len(bad) < 3:
        continue
    g = good[form % len(good)]
    fg = lambda k: f'{k} Fluggast' if k == 1 else f'{k} Fluggäste'
    tx = lambda p: f'1 Gepäckstück: {fg(p[0])}; 2 Gepäckstücke: {fg(p[1])}'
    R.shuffle(bad)
    o.update(four('a3', tx(g), [tx(p) for p in bad]))
    P = 1 - Phi((x - mu) / sg)
    o.update(four('b1', f'$\\approx {r4(P)}$', [f'$\\approx {r4(1 - P)}$', f'$\\approx {r4(1 - Phi((x - mu) / sg ** 2))}$', f'$\\approx {r4(1 - Phi((x - mu) / (2 * sg)))}$', f'$\\approx {r4(Phi((x - mu) / sg) - 0.5)}$']))
    V.append(o)
T.write(V)
