"""Altmatura BHS – Teil B 2017-PT1, Teile ohne SRDP-Gegenstück: Weinbau HTL/BAfEP (a; HTL c), Lego BAfEP (a, b, c), Sinkende Kugeln HTL (a, b2, c)."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, solve

seed(32137)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Weinbau (HTL, BAfEP)
T = Alt('bhs-2017-PT1-B-HTL-weinbau', 'weinbau-handpresse-zylinder-mostanteil-normalverteilung-mu-sigma', 'Weinbau: Zylindervolumen der Handpresse, Mostanteil und μ, σ aus dem 95-%-Intervall',
        ['teil b', 'zylinder', 'volumen', 'prozent', 'normalverteilung', 'standardabweichung'], grade=12, diff=2, mins=20, also=['bhs-2017-PT1-B-BAFEP-weinbau'])
T.context = 'In einem kleinen Weingut werden Trauben mit einer Handpresse gepresst. Der zylinderförmige Korb hat die Höhe $h = [[o.h]]$ cm und den Innenradius $r = [[o.r]]$ cm.'
T.mc('a1', 'A2 2.10', 'Welche der beiden Aussagen ist richtig? Aussage 1: „Wäre die Presse [[o.h2]] m hoch (bei gleichem Durchmesser), so würde sie das doppelte Volumen fassen.“ Aussage 2: „Hätte die Presse einen Innenradius von [[o.r2]] cm (bei gleicher Höhe), so würde sie das doppelte Volumen fassen.“',
     '$V = r^2 \\pi h$: $V$ ist proportional zu $h$, aber zu $r^2$.', '[[o.a1A]]')
T.mc('a2', 'A1 1.4', 'Der Korb ist zu [[o.fp]] % mit Trauben gefüllt. Aus diesen Trauben werden [[o.M]] Liter Traubenmost gepresst. Wie groß ist der Anteil des Mosts am ursprünglichen Volumen der Trauben?',
     'Traubenvolumen $= [[o.fd]] \\cdot r^2 \\pi h$; 1 dm³ = 1 L.', '[[o.a2A]]')
T.mc('c', ['B-HTL 5.1', 'A5 5.6'], 'Das Füllvolumen der Flaschen ist annähernd normalverteilt. 95 % der Füllvolumina liegen im um $\\mu$ symmetrischen Intervall von [[o.lo]] ml bis [[o.hi]] ml. Welche Werte haben $\\mu$ und $\\sigma$?',
     '$\\mu$ ist die Intervallmitte; halbe Intervallbreite $= 1{,}96 \\cdot \\sigma$.', '[[o.cA]]')
V = []
for (h, r), (fp, M), (lo, w) in grid([(80, 42), (70, 40), (90, 45), (75, 38), (60, 35)], [(95, 350), (90, 300), (92, 320), (95, 280)], [(995, 20), (745, 16), (990, 30), (497, 12), (1490, 24)]):
    o = dict(h=h, r=r, h2=de(2 * h / 100), r2=2 * r, fp=fp, M=M, fd=de(fp / 100), lo=lo, hi=lo + w)
    o.update(four('a1', 'Nur Aussage 1 ist richtig (doppelte Höhe → doppeltes Volumen; doppelter Radius → vierfaches Volumen).',
                  ['Nur Aussage 2 ist richtig.', 'Beide Aussagen sind richtig.', 'Keine der beiden Aussagen ist richtig.', 'Nur Aussage 1 ist richtig (doppelter Radius → dreifaches Volumen).']))
    Vl = r * r * math.pi * h / 1000
    q = M / (fp / 100 * Vl)
    pc = lambda x: f'rund {de(round(100 * x, 1))} %'
    if not 0.4 < q < 0.98:
        continue
    o.update(four('a2', pc(q), [pc(M / Vl), pc(M / (4 * r * r * math.pi * h / 1000 * fp / 100)), pc(q * fp / 100), pc(M / (fp / 100 * r * r * math.pi * h / 1000 * 4 / 3))]))
    mu, s = lo + w / 2, w / 2 / 1.96
    ms = lambda m, ss: f'$\\mu = {dm(m)}$ ml, $\\sigma \\approx {dm(round(ss, 2))}$ ml'
    o.update(four('c', ms(mu, s), [ms(mu, w / 2), ms(mu, w / 2 / 1.645), ms(mu, w / 1.96), ms(lo, s)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Lego (BAfEP)


def walls(a, p, b, q, thr):
    """Verteilung von (Noppensumme, Züge) beim Ziehen ohne Zurücklegen bis Summe ≥ thr."""
    out = {}

    def go(na, nb, s, k, pr):
        if s >= thr or na + nb == 0:
            out[(s, k)] = out.get((s, k), 0) + pr
            return
        n = na + nb
        if na:
            go(na - 1, nb, s + p, k + 1, pr * Fr(na, n))
        if nb:
            go(na, nb - 1, s + q, k + 1, pr * Fr(nb, n))
    go(a, b, 0, 0, Fr(1))
    return out


T = Alt('bhs-2017-PT1-B-BAFEP-lego', 'lego-turm-zehnerpotenzen-mauer-zufallsvariable-erwartungswert', 'Lego: Turm bis zum Mond, Zehnerpotenzen und Mauer aus zufällig gezogenen Steinen',
        ['teil b', 'zehnerpotenzen', 'einheiten', 'baumdiagramm', 'zufallsvariable', 'erwartungswert'], grade=11, diff=2, mins=20)
T.context = 'Legosteine sind Bausteine aus Kunststoff.'
T.mc('a', 'A1 1.4', 'Könnte man [[o.N]] Milliarden Legosteine gleicher Höhe aufeinanderstecken, so würde der „Turm“ [[o.ziel]] reichen ([[o.D]] km). Wie hoch ist ein Legostein, der dieser Überlegung zugrunde liegt?',
     '1 km = 100 000 cm', '[[o.aA]]')
T.mc('b', 'A1 1.2', 'Es gibt etwa [[o.W]] Milliarden Legosteine. Welche Zahl entspricht diesem Wert **nicht**?', '1 Milliarde $= 10^9$', '[[o.bA]]')
T.mc('c1', ['B-BAFEP 5.2', 'A5 5.1'], 'Tobias hat [[o.a]] Steine mit [[o.p]] Noppen und [[o.b]] Steine mit [[o.q]] Noppen in einer Reihe. Er zieht zufällig einen Stein nach dem anderen (ohne Zurücklegen) und legt sie aneinander, bis die Mauer mindestens [[o.thr]] Noppen lang ist. $X$ ist die gesamte Noppenanzahl der Mauer. Wie groß ist $P(X = [[o.x]])$?',
     'Alle Pfade des Baumdiagramms mit Noppensumme [[o.x]] addieren.', '[[o.c1A]]')
T.mc('c2', ['B-BAFEP 5.2', 'A5 5.2'], 'Die Zufallsvariable $Y$ beschreibt die Anzahl der Züge, die Tobias für die Mauer benötigt (gleiche Situation). Wie groß ist der Erwartungswert $E(Y)$?',
     '$E(Y) = \\sum y_i \\cdot P(Y = y_i)$', '[[o.c2A]]')
V = []
targets = [('bis zum Mond', 384400), ('bis zum Mond', 384400), ('rund um die Erde', 40075), ('von Wien nach Sydney', 16000)]
for (ziel, D), N, W, (a, p, b, q, thr) in grid(targets, [30, 35, 40, 45, 50], [564.6, 428.3, 712.5, 389.7],
                                                [(2, 3, 3, 4, 7), (2, 2, 3, 4, 6), (3, 2, 2, 4, 6), (2, 3, 2, 6, 8), (3, 3, 2, 4, 7), (2, 4, 3, 2, 6)]):
    if ziel != 'bis zum Mond' and N > 40:
        N = N // 10
    hcm = D * 1e5 / (N * 1e9)
    o = dict(N=N, ziel=ziel, D=f'{D:,}'.replace(',', '\\,'), W=de(W), a=a, p=p, b=b, q=q, thr=thr)
    o['D'] = f'${o["D"]}$'
    cm = lambda x: f'rund {de(round(x, 3 if x < 1 else 2))} cm'
    o.update(four('a', cm(hcm), [cm(hcm * 10), cm(hcm / 10), cm(hcm * 1000), cm(hcm / 100)]))
    e9 = lambda m, e: f'${dm(m)} \\cdot 10^{{{e}}}$'
    w9 = round(W * 1e9)
    rights = [e9(round(W / 1000, 4), 12), e9(round(W * 100), 7), e9(round(W / 10, 3), 10), e9(W, 9), e9(round(W * 10000), 5)]
    wrongs = [e9(round(W / 100, 4), 12), e9(round(W * 10), 7), e9(round(W, 3), 10), e9(round(W * 1000), 5)]
    o.update(four('b', R.choice(wrongs), rights))
    dist = walls(a, p, b, q, thr)
    X, Y = {}, {}
    for (s, k), pr in dist.items():
        X[s] = X.get(s, 0) + pr
        Y[k] = Y.get(k, 0) + pr
    if len(X) < 2:
        continue
    x = R.choice(sorted(X))
    o['x'] = x
    fr = lambda f: f'${dm(round(float(f), 4))}$'
    others = [v for v in [X[s] for s in X if s != x] + [1 - X[x], X[x] / 2, Fr(1, len(X)), X[x] + Fr(1, 10), X[x] - Fr(1, 10), X[x] * Fr(3, 2)] if 0 < v < 1]
    o.update(four('c1', fr(X[x]), [fr(v) for v in others]))
    ey = sum(k * pr for k, pr in Y.items())
    o.update(four('c2', fr(ey), [fr(ey + Fr(1, 2)), fr(sum(Y) / len(Y)), fr(ey - Fr(3, 10)), fr(max(Y)), fr(ey + Fr(1, 5))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sinkende Kugeln (HTL)
T = Alt('bhs-2017-PT1-B-HTL-sinkende kugeln', 'sinkende-kugeln-monotonie-beschleunigung-weg-integral', 'Sinkende Kugeln: Monotonie, Beschleunigung im Graphen und zurückgelegter Weg als Integral',
        ['teil b', 'exponentialfunktion', 'ableitung', 'monotonie', 'integral', 'weg-zeit'], grade=12, diff=3, mins=20)
T.context = 'Die Sinkgeschwindigkeit einer in einer Flüssigkeit sinkenden Metallkugel ist $v(t) = g \\cdot \\tau \\cdot \\left(1 - e^{-t/\\tau}\\right)$ mit $t \\geq 0$ ($t$ in s, $v(t)$ in m/s, Zeitkonstante $\\tau > 0$ in s, $g \\approx 9{,}81$ m/s²).'
T.mc('a', ['B-HTL 4.4', 'A4 4.3'], 'Welche Begründung zeigt mathematisch, dass die Sinkgeschwindigkeit ständig zunimmt?', 'Vorzeichen der 1. Ableitung', '[[o.aA]]')
T.mc('b2', ['B-HTL 4.4', 'A4 4.2'], 'Zum Zeitpunkt $t_0$ ist die Beschleunigung einer Kugel $K_2$ größer als die einer Kugel $K_1$. Woran erkennt man das im Geschwindigkeit-Zeit-Diagramm?', 'Beschleunigung = Ableitung der Geschwindigkeit', '[[o.b2A]]')
T.mc('c1', ['B-HTL 4.5', 'A4 4.8'], 'Für eine bestimmte Kugel ist $\\tau = [[o.tau]]$ s. Welchen Weg legt sie in den ersten [[o.T]] s zurück?', '$s = \\int_0^{[[o.T]]} v(t)\\,dt$', '[[o.c1A]]')
T.mc('c2', ['B-HTL 4.5', 'A4 4.8'], 'Im Zeitintervall $\\lbrack 0;\\ t_1 \\rbrack$ legt dieselbe Kugel ($\\tau = [[o.tau]]$ s) einen Weg von [[o.S]] m zurück. Wie groß ist $t_1$?', '$\\int_0^{t_1} v(t)\\,dt = [[o.S]]$ mit Technologie lösen.', '[[o.c2A]]')
V = []
g = 9.81
for tau, T_, S in grid([0.2, 0.25, 0.3, 0.4, 0.5, 0.6], [1, 2, 1.5], [5, 8, 10, 12]):
    s = lambda t: g * tau * (t - tau * (1 - math.exp(-t / tau)))
    o = dict(tau=dm(tau), T=de(T_), S=S)
    o.update(four('a', '$v\'(t) = g \\cdot e^{-t/\\tau} > 0$ für alle $t \\geq 0$, also ist $v$ streng monoton steigend.',
                  ['$v(t) > 0$ für alle $t > 0$, also ist $v$ streng monoton steigend.', '$v\'\'(t) < 0$ für alle $t \\geq 0$, also nimmt $v$ ständig zu.',
                   '$v(0) = 0$ und $v$ nähert sich $g \\cdot \\tau$, also nimmt $v$ ständig zu.', '$v\'(t) = -g \\cdot e^{-t/\\tau} < 0$, also ist $v$ streng monoton steigend.']))
    o.update(four('b2', 'Die Tangente an den Graphen von $v_2$ an der Stelle $t_0$ ist steiler als die Tangente an den Graphen von $v_1$.',
                  ['Der Graph von $v_2$ liegt an der Stelle $t_0$ höher als der Graph von $v_1$.', 'Die Fläche unter dem Graphen von $v_2$ bis $t_0$ ist größer als jene unter $v_1$.',
                   'Der Graph von $v_2$ beginnt später als der Graph von $v_1$.', 'Der Graph von $v_2$ hat an der Stelle $t_0$ eine waagrechte Tangente.']))
    m = lambda x: f'rund {de(round(x, 2))} m'
    st = s(T_)
    o.update(four('c1', m(st), [m(g * tau * (1 - math.exp(-T_ / tau))), m(g * tau * T_), m(g * tau * tau * (1 - math.exp(-T_ / tau))), m(g * T_ * T_ / 2)]))
    t1 = solve(lambda t: s(t) - S, 0.01, 100)
    if t1 is None:
        continue
    ts = lambda x: f'$t_1 \\approx {dm(round(x, 2))}$ s'
    o.update(four('c2', ts(t1), [ts(S / (g * tau)), ts(t1 - tau), ts(math.sqrt(2 * S / g)), ts(t1 + tau)]))
    V.append(o)
T.write(V)
