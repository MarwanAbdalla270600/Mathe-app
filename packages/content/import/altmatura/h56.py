"""Altmatura BHS – Teil B 2020-PT2/PT3, Teile ohne SRDP-Gegenstück: CD-/DVD-Rohlinge HAK/HUM (b1, c2, c3), Grundstück am See HTL (b, c),
Streaming HAK/HUM/HTL/BAfEP (a, c1), Handball BAfEP (a, b)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, solve, et, eu

seed(32356)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


# ---------------------------------------------------------------- CD-/DVD-Rohlinge (HAK, HUM)
T = Alt('bhs-2020-PT2-B-HAK-produktion von cd rohlingen und dvd rohlingen', 'dvd-rohlinge-saettigungsmenge-grenzerloes-preisfunktion', 'DVD-Rohlinge: Sättigungsmenge, Grenzerlös deuten und Grenzerlösfunktion bestimmen',
        ['teil b', 'preisfunktion-der-nachfrage', 'saettigungsmenge', 'grenzerloes', 'erloesfunktion'], grade=12, diff=2, mins=12,
        also=['bhs-2020-PT2-B-HUM-produktion von cd rohlingen und dvd rohlingen'])
T.context = 'Für bestimmte hochwertige DVD-Rohlinge ist ein Unternehmen Monopolist. Für die Preisfunktion der Nachfrage gilt $p_N(x) = a \\cdot x + b$ ($x$ in ME, $p_N(x)$ in GE/ME, $a < 0$, $b > 0$).'
T.mc('b1', ['B-HAK 4.2', 'B-HUM 4.2', 'A3 3.2'], 'Welcher Ausdruck gibt die Sättigungsmenge an?', 'Nullstelle von $p_N$', '[[o.b1A]]')
T.mc('c2', ['B-HAK 4.4', 'B-HUM 4.4', 'A4 4.3'], 'Die Tangente an den Graphen der Erlösfunktion $E$ im Punkt $P = ([[o.xP]] \\mid E([[o.xP]]))$ hat die Steigung $k = [[o.k]]$ GE/ME. Wie lässt sich dieser Wert im Sachzusammenhang deuten?', 'Steigung der Tangente = Grenzerlös', '[[o.c2A]]')
T.mc('c3', ['B-HAK 4.4', 'B-HUM 4.4', 'A4 4.3'], 'Für die Preisfunktion der Nachfrage gilt $p_N(x) = [[o.pN]]$. Welche Gleichung hat die Grenzerlösfunktion $E\'$?', '$E(x) = p_N(x) \\cdot x$', '[[o.c3A]]')
V = []
for a, b, xP in grid([-0.5, -0.4, -0.25, -0.8, -0.2, -1.5, -0.6], [40, 30, 60, 24, 48], [10, 15, 20, 8]):
    if b / -a <= 2 * xP + 2:
        continue
    k = round(2 * a * xP + b, 2)
    if k <= 0:
        continue
    o = dict(xP=xP, k=dm(k), pN=f'{dm(a)} \\cdot x + {b}')
    o.update(four('b1', '$-\\frac{b}{a}$', ['$\\frac{a}{b}$', '$\\frac{b}{a}$', '$-\\frac{a}{b}$', '$-b - a$']))
    o.update(four('c2', f'Wird die Absatzmenge von {xP} ME um 1 ME erhöht, steigt der Erlös um ca. {de(k)} GE.',
                  [f'Bei einer Absatzmenge von {xP} ME beträgt der Erlös {de(k)} GE.', f'Bei einer Absatzmenge von {xP} ME beträgt der Preis {de(k)} GE/ME.',
                   f'Wird die Absatzmenge von {xP} ME um 1 ME erhöht, sinkt der Preis um ca. {de(k)} GE/ME.', f'Der durchschnittliche Erlös pro ME beträgt bei {xP} ME rund {de(k)} GE.']))
    E = lambda s, c: f'$E\'(x) = {"-x" if s == -1 else dm(s) + " \\cdot x"} + {c}$'
    o.update(four('c3', E(2 * a, b), [E(a, b), E(a / 2, b), E(2 * a, 2 * b), f'$E\'(x) = {dm(a)} \\cdot x^2 + {b} \\cdot x$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Grundstück am See (HTL)
T = Alt('bhs-2020-PT2-B-HTL-grundstück am see', 'grundstueck-see-flaeche-teilung-umfang-grunderwerbsteuer', 'Grundstück am See: Fläche unter der Uferlinie, gleich große Teile, Umfang und Grunderwerbsteuer',
        ['teil b', 'integral', 'flaecheninhalt', 'bogenlaenge', 'prozentrechnung'], grade=12, diff=2, mins=20)
T.context = 'Drei Geschwister erwerben ein Grundstück am See. Es wird von den Koordinatenachsen, der Geraden $x = [[o.L]]$ und der Uferlinie $u(x) = -2 \\cdot 10^{-5} \\cdot x^3 + 1{,}4 \\cdot 10^{-2} \\cdot x^2 - [[o.c1]] \\cdot x + [[o.c0]]$ mit $0 \\leq x \\leq [[o.L]]$ begrenzt ($x$, $u(x)$ in m). Es wird durch zwei Grenzen $x = x_1$ und $x = x_2$ parallel zur $y$-Achse in die drei flächengleichen Grundstücke $G_1$, $G_2$, $G_3$ geteilt.'
T.mc('b1', ['B-HTL 4.5', 'A4 4.6'], 'Wie groß ist der Flächeninhalt des gesamten Grundstücks?', '$A = \\int_0^{[[o.L]]} u(x)\\,dx$', '[[o.b1A]]')
T.mc('b2', ['B-HTL 4.5', 'A4 4.6'], 'Bei welcher Stelle $x_1$ liegt die Grenze zwischen $G_1$ und $G_2$?', '$\\int_0^{x_1} u(x)\\,dx = \\frac{A}{3}$', '[[o.b2A]]')
T.mc('b3', ['B-HTL 4.5'], 'Welcher Ausdruck beschreibt den Umfang des Grundstücks $G_2$?', 'Zwei Grenzlinien, ein Stück $x$-Achse und die Uferlinie', '[[o.b3A]]')
T.mc('c1', ['A1 1.4'], 'Die Grunderwerbsteuer beträgt 0,5 % für die ersten € 250.000, 2 % für die nächsten € 150.000 und 3,5 % für alle Beträge über € 400.000. Wie hoch ist die Steuer bei einem Grundstückswert von € [[o.W]]?', 'Stufenweise berechnen', '[[o.c1A]]')
V = []
for c0, c1, L, W in grid([200, 190, 210, 180], [2.4, 2.3, 2.5], [340, 320, 300], [1640000, 1280000, 2150000, 960000]):
    u = lambda x: -2e-5 * x ** 3 + 1.4e-2 * x ** 2 - c1 * x + c0
    if min(u(i) for i in range(L + 1)) <= 5:
        continue
    A = simpson(u, 0, L)
    x1 = solve(lambda s: simpson(u, 0, s, 400) - A / 3, 1, L)
    o = dict(c0=c0, c1=dm(c1), L=L, W=et(W, 0))
    m2 = lambda v: f'rund ${dm(round(v))}$ m²'
    o.update(four('b1', m2(A), [m2(simpson(u, 0, L / 2)), m2(u(0) * L), m2(A / 3), m2(L * (u(0) + u(L)) / 2 * 1.25)]))
    m = lambda v: f'$x_1 \\approx {dm(round(v, 1))}$ m'
    o.update(four('b2', m(x1), [m(L / 3), m(x1 * 1.25), m(solve(lambda s: simpson(u, 0, s, 400) - A / 2, 1, L)), m(L / 6)]))
    rt = '\\sqrt{1 + (u\'(x))^2}\\,dx'
    o.update(four('b3', f'$x_2 - x_1 + u(x_1) + u(x_2) + \\int_{{x_1}}^{{x_2}} {rt}$',
                  [f'$u(x_2) - u(x_1) + x_1 + x_2 + \\int_{{x_1}}^{{x_2}} {rt}$', f'$x_2 - x_1 + u(x_1) - u(x_2) + \\int_{{x_1}}^{{x_2}} {rt}$',
                   f'$x_2 - x_1 + u(x_1) + u(x_2) + \\int_{{x_1}}^{{x_2}} u(x)\\,dx$', f'$x_2 - x_1 + u(x_1) + u(x_2) + \\int_0^{{x_2}} {rt}$']))
    tax = 0.005 * 250000 + 0.02 * 150000 + 0.035 * (W - 400000)
    eur = lambda v: f'€ {et(round(v, 2), 2)}'
    o.update(four('c1', eur(tax), [eur(0.035 * W), eur(0.005 * 250000 + 0.02 * 150000 + 0.035 * W), eur((0.005 + 0.02 + 0.035) / 3 * W), eur(0.005 * 250000 + 0.02 * 400000 + 0.035 * (W - 400000))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Streaming (HAK, HUM, HTL, BAfEP)
T = Alt('bhs-2020-PT3-B-HAK-streaming', 'streaming-exponentielles-wachstum-wendestelle-logistisch', 'Streaming: exponentielles Kundenwachstum und Zeitpunkt des stärksten Wachstums',
        ['teil b', 'exponentialfunktion', 'logarithmus', 'logistisches-wachstum', 'wendepunkt'], grade=12, diff=2, mins=15,
        also=['bhs-2020-PT3-B-HUM-streaming', 'bhs-2020-PT3-B-HTL-streaming', 'bhs-2020-PT3-B-BAFEP-streaming'])
T.context = 'Ein Fernsehsender bringt einen Streaming-Dienst für Filme auf den Markt. $t$ … Zeit nach der Markteinführung in Monaten. Bei der Markteinführung nutzen [[o.N0]] Kunden das Angebot; im 1. Jahr steigt die Anzahl pro Monat um etwa [[o.p]] % bezogen auf den Vormonat.'
T.mc('a1', ['B-HAK 3.5', 'B-HUM 3.5', 'B-HTL 4.1', 'B-BAFEP 3.3', 'A3 3.3'], 'Welche Funktion $N$ beschreibt die Anzahl der Kunden in Abhängigkeit von $t$?', 'Wachstumsfaktor $1 + \\frac{p}{100}$', '[[o.a1A]]')
T.mc('a2', ['B-HAK 3.5', 'B-HUM 3.5', 'B-HTL 4.1', 'A3 3.3'], 'Wie viele Kunden gibt es gemäß diesem Modell für $t = [[o.t]]$, und wann übersteigt die Anzahl erstmals [[o.S]]?', '$N(t) = [[o.S]]$ mit Logarithmus lösen', '[[o.a2A]]')
T.mc('c', ['B-HAK 3.5', 'B-HTL 4.1', 'A4 4.4'], 'Langfristig wird die Anzahl durch $f(t) = \\dfrac{[[o.G]]}{1 + [[o.c]] \\cdot e^{-[[o.lam]] \\cdot t}}$ beschrieben. Zu welchem Zeitpunkt wächst die Anzahl der Kunden am stärksten?',
     'Wendestelle der logistischen Funktion: $f(t) = \\frac{G}{2}$', '[[o.cA]]')
V = []
for (N0, p), t, S, (G, lam) in grid([(1000, 20), (800, 25), (1200, 18), (1500, 15), (500, 30)], [7, 5, 9, 6], [8000, 10000, 6000, 12000], [(150000, 0.18), (120000, 0.2), (200000, 0.15), (90000, 0.25)]):
    q = 1 + p / 100
    tS = math.log(S / N0) / math.log(q)
    if tS > 12 or tS < t:
        continue
    c = G / N0 - 1
    o = dict(N0=et(N0, 0), p=p, t=t, S=et(S, 0), G=eu(G, 0), c=dm(round(c, 1)), lam=dm(lam))
    N = lambda a, b: f'$N(t) = {a} \\cdot {b}^t$'
    o.update(four('a1', N(N0, dm(q)), [N(N0, dm(p / 100)), f'$N(t) = {N0} + {dm(p / 100 * N0)} \\cdot t$', N(N0, p), f'$N(t) = {N0} \\cdot e^{{{dm(p / 100)} t}}$']))
    nt = N0 * q ** t
    ans = lambda n, ts: f'rund {et(round(n), 0)} Kunden; nach rund {de(round(ts, 1))} Monaten'
    o.update(four('a2', ans(nt, tS), [ans(N0 * (1 + p / 100 * t), tS), ans(nt, S / N0 / q), ans(nt, math.log(S / N0) / math.log(p)), ans(nt, (S - N0) / (N0 * p / 100))]))
    tw = math.log(c) / lam
    tm = lambda v: f'nach rund {de(round(v, 1))} Monaten'
    o.update(four('c', tm(tw), [tm(c / lam / 100), tm(1 / lam), tm(math.log(G) / lam), tm(tw / 2)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Handball (BAfEP)
T = Alt('bhs-2020-PT3-B-BAFEP-handball', 'handball-renovierungskosten-torraum-flaeche', 'Handball: Renovierungskosten als Formel und Fläche des Torraums',
        ['teil b', 'formel-aufstellen', 'quadratische-funktion', 'kreis', 'flaecheninhalt'], grade=10, diff=1, mins=10)
T.context = 'Von einem rechteckigen Handball-Spielfeld mit Breite $x$ und Länge $2 \\cdot x$ (in m) werden der Boden und die Bande (Wand entlang der Begrenzungslinie) renoviert.'
T.mc('a1', ['B-BAFEP 3.1', 'A2 2.1'], 'Die Renovierung kostet € [[o.kb]] pro Meter Bande und € [[o.kf]] pro m² Boden; Werkzeuge und Arbeitsmittel kosten fix € [[o.F]]. Welche Formel beschreibt die Gesamtkosten $K$?', 'Umfang $6x$, Fläche $2x^2$', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 3.1', 'A2 2.1'], 'Wie hoch sind die Gesamtkosten für ein Spielfeld der Breite $x = [[o.x]]$ m?', 'In die Formel einsetzen', '[[o.a2A]]')
T.mc('b1', ['B-BAFEP 2.2', 'A2 2.1'], 'Der Torraum setzt sich aus einem Rechteck (Seiten $a$ und $r$) und zwei Viertelkreisen mit Radius $r$ zusammen. Welche Formel beschreibt seinen Flächeninhalt $A$?', 'Zwei Viertelkreise = ein Halbkreis', '[[o.b1A]]')
V = []
for (kb, kf), F, x in grid([(5, 7.5), (6, 8), (4, 9), (8, 6.5), (5, 10)], [5000, 4000, 6000], [20, 18, 22, 25]):
    o = dict(kb=et(kb, 2), kf=et(kf, 2), F=et(F, 0), x=x)
    K = lambda q, l, f: f'$K = {dm(q)} \\cdot x^2 + {dm(l)} \\cdot x + {f}$'
    o.update(four('a1', K(2 * kf, 6 * kb, F), [K(kf, 6 * kb, F), K(2 * kf, 3 * kb, F), K(2 * kf, 4 * kb, F), K(2 * kb, 6 * kf, F)]))
    eur = lambda v: f'€ {et(v, 2) if v % 1 else et(v, 0)}'
    o.update(four('a2', eur(2 * kf * x * x + 6 * kb * x + F), [eur(kf * x * x + 6 * kb * x + F), eur(2 * kf * x * x + 6 * kb * x), eur(2 * kf * x * x + 3 * kb * x + F), eur(2 * kf * x + 6 * kb * x + F)]))
    o.update(four('b1', '$A = r \\cdot a + \\frac{r^2 \\cdot \\pi}{2}$', ['$A = r \\cdot a + r^2 \\cdot \\pi$', '$A = r \\cdot a + \\frac{r^2 \\cdot \\pi}{4}$', '$A = 2 r \\cdot a + \\frac{r^2 \\cdot \\pi}{2}$', '$A = r \\cdot a + r \\cdot \\pi$']))
    V.append(o)
T.write(V)
