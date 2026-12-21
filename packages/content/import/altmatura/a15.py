"""Altmatura AHS, Haupttermin 2018 – Teil 2 (Aufgaben 1–4). Abstandsmessung ist an das Kastenschaubild gebunden;
Bitcoin a nur mit Abbildung, Bitcoin-Kursänderung als srdp-an-bitcoin-relative-aenderung vorhanden."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip

R = random.Random(2015)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


def Phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


skip('ahs-2018-PT1-2-03', 'grafikgebunden', 'Abstandsmessung: alle Teile benötigen das Kastenschaubild bzw. eine Zeichnung')

# ---------------------------------------------------------------- 1 Eigenschaften einer Polynomfunktion dritten Grades
T = Alt('ahs-2018-PT1-2-01', 'eigenschaften-polynomfunktion-dritten-grades', 'Eigenschaften einer Polynomfunktion dritten Grades',
        ['typ 2', 'polynomfunktion', 'nullstellen', 'tangente', 'integral', 'begruenden'], grade=12, diff=4, mins=20)
T.context = 'Gegeben ist $f(x) = a \\cdot x^3 + b \\cdot x$ mit $a, b \\in \\mathbb{R} \\setminus \\{0\\}$.'
T.mc('a1', 'FA 4.3', 'Warum hat $f$ genau drei verschiedene reelle Nullstellen, wenn $a$ und $b$ unterschiedliche Vorzeichen haben?', '$x$ herausheben.',
     '$f(x) = x \\cdot (a x^2 + b) = 0$: $x = 0$ oder $x^2 = -\\frac{b}{a}$; bei verschiedenen Vorzeichen ist $-\\frac{b}{a} > 0$, also zwei weitere Lösungen $\\pm\\sqrt{-\\frac{b}{a}}$.')
T.mc('a2', 'AN 3.3', 'Welche Nullstellen hat $f(x) = [[o.fa]] x^3 [[o.fbs]] x$?', '$x$ herausheben, dann die quadratische Gleichung lösen.', '[[o.a2A]]')
T.mc('a3', 'AN 1.3', 'Warum entspricht die Steigung der Tangente an den Graphen von $f$ an der Stelle $x = 0$ dem Koeffizienten $b$?', 'Ableitung bilden.',
     '$f\'(x) = 3 a x^2 + b$, also $f\'(0) = b$.')
T.mc('b1', 'AN 4.3', 'Welche Beziehung zwischen $a$ und $b$ muss gelten, damit $\\int_0^{[[o.c]]} f(x)\\,\\mathrm{d}x = 0$ ist?',
     'Stammfunktion $F(x) = \\frac{a}{4} x^4 + \\frac{b}{2} x^2$.', '$\\frac{a}{4} \\cdot [[o.c4]] + \\frac{b}{2} \\cdot [[o.c2]] = 0$, also [[o.b1A]]')
T.mc('b2', 'AN 4.3', 'Warum folgt aus $\\int_0^{[[o.c]]} f(x)\\,\\mathrm{d}x = 0$, dass $f$ eine Nullstelle im Intervall $(0; [[o.c]])$ hat?',
     'Was bedeutet ein Integral von 0 für die Flächen oberhalb und unterhalb der $x$-Achse?',
     'Da $f$ in $(0; [[o.c]])$ nicht überall null ist, müssen Flächenstücke oberhalb und unterhalb der $x$-Achse vorkommen – $f$ wechselt dort das Vorzeichen.')
V = []
for (fa, fb), c in grid([(1, -4), (2, -8), (-1, 9), (3, -12), (-2, 18), (1, -9), (0.5, -8), (-3, 3), (2, -18), (-1, 16)], [1, 2, 3, 4]):
    r = math.sqrt(-fb / fa)
    rt = dm(round(r, 3)) if r != int(r) else str(int(r))
    V.append(dict(fa=dm(fa), fbs=(f'- {dm(-fb)}' if fb < 0 else f'+ {dm(fb)}'), c=c, c4=c ** 4, c2=c ** 2,
                  a1A='$f(x) = x(a x^2 + b)$; $x^2 = -\\frac{b}{a}$ hat bei verschiedenen Vorzeichen zwei Lösungen ungleich 0, dazu kommt $x = 0$.',
                  a1B='Eine Polynomfunktion dritten Grades hat immer genau drei reelle Nullstellen.',
                  a1C='Bei verschiedenen Vorzeichen ist $f$ punktsymmetrisch, daher gibt es drei Nullstellen.',
                  a1D='$f\'(x) = 0$ hat zwei Lösungen, daher hat $f$ drei Nullstellen.',
                  a2A=f'$x_1 = 0$, $x_{{2,3}} = \\pm {rt}$', a2B=f'$x_{{1,2}} = \\pm {rt}$', a2C=f'$x_1 = 0$, $x_2 = {rt}$', a2D=f'$x_1 = 0$, $x_{{2,3}} = \\pm {dm(round(-fb / fa, 3))}$',
                  a3A="$f'(x) = 3 a x^2 + b$, also $f'(0) = b$", a3B='$f(0) = b$', a3C="$f''(0) = b$", a3D="$f'(x) = a x^2 + b$, also $f'(0) = b$",
                  b1A=f'a = -\\frac{{2b}}{{{c * c}}}' if c > 1 else 'a = -2b', b1B=f'a = -\\frac{{b}}{{{2 * c * c}}}', b1C=f'a = \\frac{{2b}}{{{c * c}}}' if c > 1 else 'a = 2b', b1D='a = -b',
                  b2A=f'Das Integral 0 bedeutet: Flächen oberhalb und unterhalb der $x$-Achse heben sich auf, also wechselt $f$ in $(0; {c})$ das Vorzeichen.',
                  b2B=f'Weil $f(0) = 0$ ist, muss auch $f({c}) = 0$ sein.', b2C='Jede Polynomfunktion dritten Grades hat eine Nullstelle zwischen 0 und 1.',
                  b2D=f'Weil $F({c}) = F(0)$ ist, hat $f$ dort eine Extremstelle.'))
for v in V:
    for k in ('b1A', 'b1B', 'b1C', 'b1D'):
        v[k] = f'${v[k]}$'
T.write(V)

# ---------------------------------------------------------------- 2 Hopfen
T = Alt('ahs-2018-PT1-2-02', 'hopfen', 'Hopfen', ['typ 2', 'logistisches-wachstum', 'wendestelle', 'lineare-funktion', 'prozentuelle-abweichung', 'parameter'],
        grade=12, diff=4, mins=25)
T.context = ('Die Höhe einer Hopfenpflanze wird modelliert durch $h(t) = \\frac{[[o.a]]}{1 + [[o.b]] \\cdot e^{[[o.k]] \\cdot t}}$ ($t$ in Wochen ab Anfang April, $h(t)$ in m). Messwerte:\n\n'
             '| $t$ | 0 | 2 | 4 | 6 | 8 | 10 | 12 |\n|---|---|---|---|---|---|---|---|\n| Höhe (m) | [[o.tab]] |')
T.mc('a1', 'AN 1.1', 'Um wie viele Meter ist die Pflanze laut Modell in den ersten [[o.T]] Wochen gewachsen, und wie groß ist die prozentuelle Abweichung vom gemessenen Wert?',
     'Wachstum $= h([[o.T]]) - h(0)$; gemessen: Differenz der Tabellenwerte.', '$h([[o.T]]) - h(0) \\approx [[o.gm]]$ m, gemessen $[[o.gw]]$ m ⇒ [[o.a1A]]')
T.mc('b1', 'AN 3.3', 'Wann wächst die Pflanze laut Modell am schnellsten?', 'Maximum von $h\'$: $h\'\'(t) = 0$ (Wendestelle des logistischen Modells, $h = \\frac{a}{2}$).',
     '$h(t) = \\frac{[[o.a]]}{2} \\Leftrightarrow [[o.b]] e^{[[o.k]] t} = 1 \\Rightarrow t = \\frac{\\ln [[o.b]]}{[[o.kk]]} \\approx [[o.tw]]$ Wochen')
T.mc('b2', 'AN 1.3', 'Wie groß ist die maximale Wachstumsgeschwindigkeit?', '$h\'$ an der Wendestelle berechnen.', '$h\'([[o.tw]]) = \\frac{[[o.a]] \\cdot [[o.kk]]}{4} \\approx [[o.gv]]$ m pro Woche')
T.mc('c1', 'FA 2.2', 'Welche lineare Funktion $h_1$ stimmt bei $t = 0$ und $t = 12$ mit den Messwerten überein, und was bedeutet ihre Steigung?', 'Steigung = Höhenzunahme : 12 Wochen.',
     '[[o.c1A]]')
T.mc('d1', 'FA 5.5', 'Gegen welchen Wert $h_{max}$ strebt $h(t)$ für große $t$, und welchen Einfluss hat $k < 0$ darauf?', 'Für $t \\to \\infty$ gilt $e^{k t} \\to 0$.',
     '$h_{max} = [[o.a]]$ m – unabhängig von $k$.')
T.mc('d2', 'FA 5.5', 'Bei günstiger Witterung wächst die Pflanze schneller und nähert sich früher einem größeren Wert $h_{max}$. Wie müssen $a$ und $k$ verändert werden?',
     '$a$ bestimmt $h_{max}$, $|k|$ die Geschwindigkeit.', '$a$ vergrößern und $k$ verkleinern (größerer Betrag von $k$).')
V = []
for (a, b, k), T_ in grid([(8, 15, -0.46), (7, 12, -0.5), (9, 18, -0.42), (6, 10, -0.55), (8.5, 14, -0.48), (7.5, 20, -0.5), (6.5, 16, -0.45), (9.5, 12, -0.4)], [6, 8, 10, 12]):
    h = lambda t: a / (1 + b * math.exp(k * t))
    tab = [h(t) * (1 + R.uniform(-0.04, 0.04)) for t in range(0, 13, 2)]
    tab = [round(x, 1) for x in tab]
    gm = h(T_) - h(0)
    gw = tab[T_ // 2] - tab[0]
    dev = abs(gm - gw) / gw * 100
    kk = -k
    tw = math.log(b) / kk
    g = a * kk / 4
    sl = (tab[6] - tab[0]) / 12
    V.append(dict(a=dm(a), b=b, k=dm(k), kk=dm(kk), tab=' | '.join(de(x) for x in tab), T=T_, gm=dm(round(gm, 3)), gw=dm(round(gw, 1)), tw=dm(round(tw, 3)), gv=dm(round(g, 3)),
                  a1A=f'rund {de(round(gm, 2))} m; Abweichung rund {de(round(dev, 1))} %', a1B=f'rund {de(round(h(T_), 2))} m; Abweichung rund {de(round((h(T_) - gw) / gw * 100, 1))} %',
                  a1C=f'rund {de(round(gm, 2))} m; Abweichung rund {de(round(abs(gm - gw), 2))} %', a1D=f'rund {de(round(gw, 2))} m; Abweichung 0 %',
                  b1A=f'nach rund {de(round(tw, 2))} Wochen', b1B=f'nach rund {de(round(b * kk, 2))} Wochen', b1C=f'nach rund {de(round(tw * 2, 2))} Wochen',
                  b1D=f'nach rund {de(round(math.log(2) / kk, 2))} Wochen',
                  b2A=f'rund {de(round(g, 3))} m pro Woche', b2B=f'rund {de(round(a * kk * b / (1 + b) ** 2, 3))} m pro Woche', b2C=f'rund {de(round(a * kk, 3))} m pro Woche',
                  b2D=f'rund {de(round(a * kk / 2, 3))} m pro Woche',
                  c1A=f'$h_1(t) = {dm(round(sl, 4))} t + {dm(tab[0])}$: Die Pflanze wächst im Mittel um rund {de(round(sl, 2))} m pro Woche.',
                  c1B=f'$h_1(t) = {dm(round(sl, 4))} t + {dm(tab[0])}$: Die Pflanze wächst in jeder Woche um genau {de(round(sl, 2))} m.',
                  c1C=f'$h_1(t) = {dm(round(tab[6] / 12, 4))} t$: Die Pflanze wächst im Mittel um rund {de(round(tab[6] / 12, 2))} m pro Woche.',
                  c1D=f'$h_1(t) = {dm(tab[0])} t + {dm(round(sl, 4))}$: Die Anfangshöhe beträgt {de(round(sl, 2))} m.',
                  d1A=f'$h_{{max}} = {dm(a)}$ m, unabhängig von $k$', d1B=f'$h_{{max}} = {dm(round(a / (1 + b), 3))}$ m, unabhängig von $k$',
                  d1C=f'$h_{{max}} = {dm(a)}$ m; je kleiner $k$, desto größer $h_{{max}}$', d1D=f'$h_{{max}} = {dm(round(a / 2, 2))}$ m, unabhängig von $k$',
                  d2A='$a$ vergrößern, $k$ verkleinern (betragsmäßig vergrößern)', d2B='$a$ vergrößern, $k$ vergrößern (näher an 0)', d2C='$a$ verkleinern, $k$ verkleinern',
                  d2D='$a$ unverändert lassen, $b$ vergrößern'))
T.write(V)

# ---------------------------------------------------------------- 4 Bitcoin (b, c)
T = Alt('ahs-2018-PT1-2-04', 'bitcoin', 'Bitcoin', ['typ 2', 'beschraenktes-wachstum', 'relative-aenderung', 'logarithmus', 'konfidenzintervall'], grade=12, diff=4, mins=20)
T.context = 'Die $t$ Jahre nach Anfang 2009 im Umlauf befindliche Menge an Bitcoins ist annähernd $f(t) = 21 \\cdot 10^6 - 21 \\cdot 10^6 \\cdot e^{-[[o.k]] t}$.'
T.mc('b1', 'AN 1.1', 'Wie groß ist die relative Änderung der umlaufenden Menge im Zeitintervall $\\lbrack [[o.t1]]; [[o.t2]] \\rbrack$, und was bedeutet sie?', '$\\frac{f([[o.t2]]) - f([[o.t1]])}{f([[o.t1]])}$.',
     '$\\frac{f([[o.t2]])}{f([[o.t1]])} - 1 \\approx [[o.rl]]$: [[o.b1A]]')
T.mc('b2', 'FA 5.2', 'Ab welchem Zeitpunkt kann nur mehr [[o.MT]] Bitcoins in Umlauf gebracht werden?', 'Noch nicht ausgegebene Menge: $21 \\cdot 10^6 \\cdot e^{-[[o.k]] t}$.',
     '$21 \\cdot 10^6 \\cdot e^{-[[o.k]] t} = [[o.M]] \\Rightarrow t = \\frac{\\ln(21 / [[o.Mm]])}{[[o.k]]} \\approx [[o.tv]]$ Jahre nach Anfang 2009')
T.mc('c1', 'WS 4.1', 'Unter [[o.n]] befragten Bitcoin-Usern in Österreich sind [[o.x]] männlich. Welches ist das symmetrische 95-%-Konfidenzintervall für den Anteil der männlichen User?',
     '$h \\pm 1{,}96 \\cdot \\sqrt{\\frac{h(1-h)}{n}}$.', '$h \\approx [[o.h]]$, Intervall [[o.c1A]]')
T.mc('c2', 'WS 4.1', 'Welches Konfidenzniveau muss mindestens gewählt werden, damit der weltweite Anteil von [[o.w]] % im symmetrischen Intervall liegt?',
     '$z = \\frac{|[[o.wd]] - h|}{\\sigma_h}$ berechnen, dann $\\gamma = 2\\Phi(z) - 1$.', '$z \\approx [[o.z]]$ ⇒ $\\gamma \\approx [[o.gam]]$')
V = []
for k, (t1, t2), (M, MT, Mm), (n, x, w) in grid([0.18, 0.16, 0.2], [(7, 8), (5, 6), (8, 9), (6, 7), (4, 5)], [(1e6, 'eine Million', 1), (2e6, 'zwei Millionen', 2), (5e5, 'eine halbe Million', 0.5)],
                                                 [(171, 138, 88), (200, 165, 88), (150, 118, 86), (240, 196, 90)]):
    f = lambda t: 21e6 * (1 - math.exp(-k * t))
    rl = f(t2) / f(t1) - 1
    tv = math.log(21 / Mm) / k
    h = x / n
    sh = math.sqrt(h * (1 - h) / n)
    e = 1.96 * sh
    z = abs(w / 100 - h) / sh
    gam = 2 * Phi(z) - 1
    iv = lambda a, b: f'$[{dm(round(a, 4))}; {dm(round(b, 4))}]$'
    V.append(dict(k=dm(k), t1=t1, t2=t2, rl=dm(round(rl, 4)), M=dm(M / 1e6) + ' \\cdot 10^6', MT=MT, Mm=dm(Mm), tv=dm(round(tv, 2)), n=n, x=x, h=dm(round(h, 4)), w=w,
                  wd=dm(w / 100), z=dm(round(z, 3)), gam=dm(round(gam, 4)),
                  b1A=f'Von Anfang {2009 + t1} bis Anfang {2009 + t2} nimmt die umlaufende Menge um rund {de(round(rl * 100, 2))} % zu.',
                  b1B=f'Von Anfang {2009 + t1} bis Anfang {2009 + t2} nimmt die umlaufende Menge um rund {de(round(rl * 100, 2))} Millionen Bitcoins zu.',
                  b1C=f'Anfang {2009 + t2} sind rund {de(round(rl * 100, 2))} % aller Bitcoins im Umlauf.',
                  b1D=f'Von Anfang {2009 + t1} bis Anfang {2009 + t2} nimmt die umlaufende Menge um rund {de(round((f(t2) - f(t1)) / 21e6 * 100, 2))} % zu.',
                  b2A=f'nach rund {de(round(tv, 2))} Jahren', b2B=f'nach rund {de(round(math.log(21 / (21 - Mm)) / k, 2))} Jahren', b2C=f'nach rund {de(round(21 / Mm / k / 10, 2))} Jahren',
                  b2D=f'nach rund {de(round(math.log(21) / k, 2))} Jahren' if Mm != 1 else f'nach rund {de(round(tv / 2, 2))} Jahren',
                  c1A=iv(h - e, h + e), c1B=iv(h - sh, h + sh), c1C=iv(h - 1.96 * h * (1 - h) / n, h + 1.96 * h * (1 - h) / n), c1D=iv(h - 2.576 * sh, h + 2.576 * sh),
                  c2A=f'rund {de(round(gam * 100, 2))} %', c2B=f'rund {de(round(Phi(z) * 100, 2))} %', c2C='95 %', c2D=f'rund {de(round((1 - gam) * 100, 2))} %'))
T.write(V)
