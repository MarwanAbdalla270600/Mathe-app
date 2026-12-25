"""Altmatura AHS, Nebentermin 1 2017 (2017-PT2) – Teil 2 (Aufgaben 1–4). Skizzen (Aktivität c2, Schwimmzonen-Graph) werden
als Auswahl gestellt; die Ablesung des Wachstumsmaximums aus den Perzentilkurven (Wachstumskurve b2) entfällt."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2019)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def sci(x, d=3):
    e = int(math.floor(math.log10(abs(x))))
    m = round(x / 10 ** e, d - 1)
    if abs(m) >= 10:
        m, e = round(m / 10, d - 1), e + 1
    return f'{dm(m)} \\cdot 10^{{{e}}}'


def tt(x):
    return f'{x:,}'.replace(',', '.')


def th(x):
    return f'{x:,}'.replace(',', '\\,')


# ---------------------------------------------------------------- 1 Aktivität und Altersbestimmung
T = Alt('ahs-2017-PT2-2-01', 'aktivitaet-und-altersbestimmung', 'Aktivität und Altersbestimmung (C-14-Methode)',
        ['typ 2', 'exponentialfunktion', 'halbwertszeit', 'logarithmus', 'ableitung', 'physik'], grade=12, diff=4, mins=20)
T.context = ('Beim radioaktiven Zerfall gilt $N(t) = N_0 \\cdot e^{-\\lambda t}$ ($N_0$ … Anzahl der Atomkerne bei $t = 0$, $\\lambda$ … Zerfallskonstante). '
             'Die Aktivität $A(t)$ ist der Betrag der momentanen Änderungsrate von $N$ und wird in Becquerel (Bq, Zerfälle pro Sekunde) gemessen; es gilt $A(t) = A_0 \\cdot e^{-\\lambda t}$.')
T.mc('a1', 'AN 3.3', 'Eine Probe [[o.iso]] hat bei $t = 0$ die Aktivität $[[o.A0]]$ Bq, die Zerfallskonstante ist $\\lambda \\approx [[o.lam]]$ pro Sekunde. Wie viele Atomkerne enthält die Probe bei $t = 0$?',
     '$A(t) = |N\'(t)| = \\lambda N_0 e^{-\\lambda t}$, also $A_0 = \\lambda \\cdot N_0$.', '$N_0 = \\frac{A_0}{\\lambda} = \\frac{[[o.A0]]}{[[o.lam]]} \\approx [[o.N0]]$')
T.mc('b1', 'FA 5.2', 'Lebende Organismen haben eine C-14-Aktivität von $0{,}267$ Bq pro Gramm Kohlenstoff, nach dem Absterben nimmt sie mit $\\lambda \\approx 1{,}21 \\cdot 10^{-4}$ pro Jahr ab. '
     'Ein Holzfund mit [[o.m]] g Kohlenstoff hat die Aktivität $[[o.A]]$ Bq. Vor wie vielen Jahren ist das Holz abgestorben?',
     'Anfangsaktivität $A_0 = [[o.m]] \\cdot 0{,}267$; dann $A = A_0 \\cdot e^{-\\lambda t}$ nach $t$ auflösen.',
     '$A_0 = [[o.A0c]]$ Bq; $t = -\\frac{\\ln([[o.A]] / [[o.A0c]])}{1{,}21 \\cdot 10^{-4}} \\approx [[o.t]]$ Jahre')
T.mc('b2', 'FA 5.3', 'Ist zum Zeitpunkt des Fundes mehr oder weniger als die Hälfte der ursprünglichen C-14-Kerne zerfallen?', 'Halbwertszeit $\\tau = \\frac{\\ln 2}{\\lambda}$ mit dem Alter vergleichen.',
     '$\\tau = \\frac{\\ln 2}{1{,}21 \\cdot 10^{-4}} \\approx 5728$ Jahre; [[o.b2A]]')
T.mc('c1', 'FA 5.3', 'Die Funktion $N$ lässt sich auch als $N(t) = N_0 \\cdot 0{,}5^{\\frac{t}{c}}$ mit $c > 0$ schreiben. Welcher Zusammenhang besteht zwischen $c$ und der Halbwertszeit $\\tau$?',
     '$N(\\tau) = \\frac{N_0}{2}$ einsetzen.', '$0{,}5^{\\frac{\\tau}{c}} = 0{,}5 \\Rightarrow \\tau = c$: $c$ ist die Halbwertszeit.')
T.mc('c2', 'FA 5.3', 'Wie verläuft der Graph von $N_{\\text{neu}}(t) = N_0 \\cdot 0{,}5^{\\frac{t}{c_{\\text{neu}}}}$ mit $c_{\\text{neu}} = [[o.cn]] \\cdot c$ im Vergleich zum Graphen von $N$?',
     'Kleinere Halbwertszeit bedeutet schnelleren Zerfall.', '[[o.c2A]]')
ISO = [('Uran-238', 17, 4.92e-18), ('Radium-226', 25, 1.37e-11), ('Cäsium-137', 40, 7.3e-10), ('Cobalt-60', 12, 4.17e-9), ('Kalium-40', 30, 1.76e-17), ('Uran-238', 8, 4.92e-18)]
V = []
for (iso, A0, lam), (m, A), cn in grid(ISO, [(25, 4), (20, 3), (30, 5), (15, 1.5), (40, 9), (10, 2), (50, 6)], ['0{,}5', '0{,}8', '2', '1{,}5']):
    N0 = A0 / lam
    A0c = m * 0.267
    t = -math.log(A / A0c) / 1.21e-4
    less = t < 5728
    slower = cn in ('2', '1{,}5')
    V.append(dict(iso=iso, A0=A0, lam=sci(lam), N0=sci(N0), m=m, A=dm(A), A0c=dm(round(A0c, 3)), t=dm(round(t)), cn=cn,
                  a1A=f'$N_0 \\approx {sci(N0)}$', a1B=f'$N_0 \\approx {sci(A0 * lam)}$', a1C=f'$N_0 \\approx {sci(N0 * math.log(2))}$', a1D=f'$N_0 \\approx {sci(N0 / A0 / A0)}$',
                  b1A=f'vor rund {tt(round(t))} Jahren', b1B=f'vor rund {tt(round(t * math.log(10)))} Jahren', b1C=f'vor rund {tt(round(-math.log(A / m) / 1.21e-4))} Jahren',
                  b1D=f'vor rund {tt(round((A0c - A) / A0c * 5728 * 2))} Jahren',
                  b2A=('weniger als die Hälfte, weil das Holz jünger als eine Halbwertszeit ist.' if less else 'mehr als die Hälfte, weil das Holz älter als eine Halbwertszeit ist.'),
                  b2B=('mehr als die Hälfte, weil das Holz jünger als eine Halbwertszeit ist.' if less else 'weniger als die Hälfte, weil das Holz älter als eine Halbwertszeit ist.'),
                  b2C='genau die Hälfte, weil die Aktivität exponentiell abnimmt.', b2D='Das lässt sich ohne Kenntnis von $N_0$ nicht entscheiden.',
                  c1A='$c = \\tau$', c1B='$c = \\frac{1}{\\tau}$', c1C='$c = \\frac{\\tau}{2}$', c1D='$c = \\lambda \\cdot \\tau$',
                  c2A=('Er beginnt ebenfalls in $(0 \\mid N_0)$, fällt aber langsamer und liegt für $t > 0$ oberhalb des Graphen von $N$.' if slower
                       else 'Er beginnt ebenfalls in $(0 \\mid N_0)$, fällt aber schneller und liegt für $t > 0$ unterhalb des Graphen von $N$.'),
                  c2B=('Er beginnt ebenfalls in $(0 \\mid N_0)$, fällt aber schneller und liegt für $t > 0$ unterhalb des Graphen von $N$.' if slower
                       else 'Er beginnt ebenfalls in $(0 \\mid N_0)$, fällt aber langsamer und liegt für $t > 0$ oberhalb des Graphen von $N$.'),
                  c2C='Er ist der um $c_{\\text{neu}}$ nach rechts verschobene Graph von $N$.', c2D='Er beginnt in $(0 \\mid c_{\\text{neu}} \\cdot N_0)$ und verläuft parallel zum Graphen von $N$.'))
T.write(V)

# ---------------------------------------------------------------- 2 Schwimmzonen
T = Alt('ahs-2017-PT2-2-02', 'schwimmzonen-extremwert', 'Schwimmzonen (Extremwertaufgabe)',
        ['typ 2', 'extremwertaufgabe', 'quadratische-funktion', 'definitionsmenge', 'winkelfunktion', 'flaecheninhalt'], grade=12, diff=4, mins=25)
T.context = 'Schwimmzonen werden an einem geraden Strand mit zwei Bojen und einem [[o.L]] m langen Seil abgegrenzt; beide Seilenden sind am Strand befestigt.'
T.mc('a1', 'AN 3.3', 'Die Schwimmzone ist rechteckig, die beiden Seitenteile sind je $x$ m lang. Welche Abmessungen hat die Schwimmzone mit dem größten Flächeninhalt?',
     '$A(x) = x \\cdot ([[o.L]] - 2x)$; $A\'(x) = 0$.', '$A(x) = [[o.L]] x - 2x^2$, $A\'(x) = [[o.L]] - 4x = 0 \\Rightarrow x = [[o.x]]$: [[o.a1A]]')
T.mc('b1', 'AN 3.3', 'Die Schwimmzone ist trapezförmig: Die schrägen Seitenteile sind je $x$ m lang, der Abstand der Bojenlinie vom Strand ist $h$ m. Welche Werte darf $x$ annehmen, wenn $h = [[o.h]]$ m ist?',
     'Ein schräges Seitenteil ist mindestens so lang wie $h$; das Mittelstück $[[o.L]] - 2x$ darf nicht negativ sein.', '[[o.b1A]]')
T.mc('b2', 'AN 3.3', 'Welche Werte darf $h$ bei derselben trapezförmigen Schwimmzone annehmen, wenn $x = [[o.xb]]$ m ist?', '$h$ kann höchstens so groß wie $x$ sein.', '[[o.b2A]]')
T.mc('c1', 'AG 4.1', 'Nun sind alle drei Seilabschnitte gleich lang ($[[o.s]]$ m); $\\alpha$ ist der Winkel zwischen schrägem Seitenteil und der Normalen auf den Strand. Welche Formel beschreibt den Flächeninhalt?',
     'Höhe $[[o.s]] \\cos \\alpha$; jeder Überhang $[[o.s]] \\sin \\alpha$.', '$A(\\alpha) = [[o.s2]] \\cos \\alpha + [[o.s2]] \\cos \\alpha \\sin \\alpha$')
T.mc('c2', 'AN 3.3', 'Der Flächeninhalt ist bei $\\alpha = 30°$ am größten. Wie lang ist dann der Strandabschnitt, von dem aus man die Schwimmzone betreten kann?',
     'Strandabschnitt $= [[o.s]] + 2 \\cdot [[o.s]] \\cdot \\sin 30°$.', '$[[o.s]] + 2 \\cdot [[o.s]] \\cdot 0{,}5 = [[o.st]]$ m')
V = []
for L, hf, xf in grid([180, 150, 120, 210, 240, 270, 300, 90], [0.2, 0.25, 0.3], [0.25, 0.3, 0.2]):
    x = L / 4
    h = round(L * hf)
    xb = round(L * xf)
    s = L // 3
    f = lambda v: dm(round(v, 1)) if v != int(v) else str(int(v))
    V.append(dict(L=L, x=f(x), h=h, xb=xb, s=s, s2=s * s, st=2 * s,
                  a1A=f'Länge ${f(L / 2)}$ m, Breite ${f(x)}$ m, Flächeninhalt ${f(L * L / 8)}$ m²',
                  a1B=f'Länge ${f(L / 3)}$ m, Breite ${f(L / 3)}$ m, Flächeninhalt ${f(L * L / 9)}$ m²',
                  a1C=f'Länge ${f(L / 2)}$ m, Breite ${f(L / 2)}$ m, Flächeninhalt ${f(L * L / 4)}$ m²',
                  a1D=f'Länge ${f(L / 4)}$ m, Breite ${f(3 * L / 8)}$ m, Flächeninhalt ${f(3 * L * L / 32)}$ m²',
                  b1A=f'$x \\in \\lbrack {h}; {f(L / 2)} \\rbrack$', b1B=f'$x \\in \\lbrack 0; {f(L / 2)} \\rbrack$', b1C=f'$x \\in \\lbrack {h}; {L} \\rbrack$',
                  b1D=f'$x \\in \\lbrack 0; {h} \\rbrack$',
                  b2A=f'$h \\in \\lbrack 0; {xb} \\rbrack$', b2B=f'$h \\in \\lbrack {xb}; {f(L / 2)} \\rbrack$', b2C=f'$h \\in \\lbrack 0; {L - 2 * xb} \\rbrack$',
                  b2D=f'$h \\in \\lbrack 0; {f(xb / 2)} \\rbrack$',
                  c1A=f'$A(\\alpha) = {s * s} \\cos \\alpha \\cdot (1 + \\sin \\alpha)$', c1B=f'$A(\\alpha) = {s * s} \\sin \\alpha \\cdot (1 + \\cos \\alpha)$',
                  c1C=f'$A(\\alpha) = {s * s} \\cos \\alpha$', c1D=f'$A(\\alpha) = {s * s} \\cos \\alpha \\cdot (1 + 2\\sin \\alpha)$',
                  c2A=f'${2 * s}$ m', c2B=f'${s}$ m', c2C=f'${f(s * (1 + math.sqrt(3)))}$ m', c2D=f'${f(s * 1.5)}$ m'))
T.write(V)

# ---------------------------------------------------------------- 3 Brasilien
T = Alt('ahs-2017-PT2-2-03', 'einwohnerzahl-brasilien', 'Einwohnerzahl Brasiliens', ['typ 2', 'exponentialfunktion', 'lineare-funktion', 'prozentrechnung', 'differenzengleichung', 'modellieren'],
        grade=12, diff=3, mins=20)
T.context = ('Volkszählungen in Brasilien:\n\n| Jahr | 1970 | 1980 | 1991 | 2000 | 2010 |\n|---|---|---|---|---|---|\n'
             '| Einwohnerzahl | 94.508.583 | 121.150.573 | 146.917.459 | 169.590.693 | 190.755.799 |\n\n2014 hatte Brasilien $202{,}74$ Millionen Einwohner.')
T.mc('a1', 'FA 5.2', 'Was gibt der Wert $\\left(\\frac{[[o.P2]]}{[[o.P1]]}\\right)^{\\frac{1}{[[o.dt]]}} \\approx [[o.r]]$ an?', 'Welcher Faktor, $[[o.dt]]$-mal angewendet, führt von $[[o.y1]]$ nach $[[o.y2]]$?',
     'Den mittleren jährlichen Wachstumsfaktor von $[[o.y1]]$ bis $[[o.y2]]$: Die Einwohnerzahl nahm pro Jahr im Mittel um rund $[[o.rp]] \\%$ zu.')
T.mc('a2', 'FA 5.2', 'Im Zeitraum 1970–1980 beträgt der mittlere jährliche Wachstumsfaktor rund $1{,}02515$, im Zeitraum 1991–2000 rund $1{,}01607$. Was folgt daraus?',
     'Bei exponentiellem Wachstum ist die relative Zunahme konstant.', 'Die relative jährliche Zunahme ist nicht annähernd konstant, ein Exponentialmodell für 1970–2010 ist daher nicht angemessen.')
T.mc('b1', 'FA 2.2', 'Die Einwohnerzahl soll anhand der Werte von [[o.ya]] und [[o.yb]] linear modelliert werden ($t = 0$ entspricht [[o.ya]]). Um wie viel Prozent weicht die Vorhersage für 2014 vom tatsächlichen Wert ab?',
     '$k = \\frac{f(t_b) - f(0)}{t_b}$; $f(2014 - [[o.ya]])$ mit $202{,}74$ Mio. vergleichen.',
     '$f(t) = [[o.Pa]] + [[o.k]] \\cdot t$; $f([[o.t14]]) \\approx [[o.f14]]$, Abweichung rund $[[o.dev]] \\%$')
T.mc('c1', 'FA 1.7', 'Für 2010–2015 gilt $x_{n+1} = x_n + x_n \\cdot \\frac{1}{1000} \\cdot (b - d) + m_n$ mit Geburtenrate $b$ und Sterberate $d$ (pro 1000 Einwohner) und Wanderungsbilanz $m_n$. Was beschreibt $x_n \\cdot \\frac{1}{1000} \\cdot (b - d)$?',
     'Geburten minus Todesfälle.', 'Die Zunahme (bzw. Abnahme) der Einwohnerzahl im Jahr $n$ durch Geburten und Todesfälle.')
T.mc('c2', 'FA 2.2', 'Es gelte $b = [[o.b]]$ und $d = [[o.d]]$. Wie groß darf die Wanderungsbilanz 2014 höchstens sein, wenn die Einwohnerzahl 2015 gegenüber 2014 ($202{,}74$ Mio.) um höchstens $[[o.g]] \\%$ steigen soll?',
     '$x_{2014} \\cdot \\left(1 + \\frac{b - d}{1000}\\right) + m \\le [[o.gf]] \\cdot x_{2014}$.',
     '$m \\le \\left([[o.gq]] - \\frac{[[o.b]] - [[o.d]]}{1000}\\right) \\cdot 202\\,740\\,000 = [[o.M]]$')
P = {1970: 94508583, 1980: 121150573, 1991: 146917459, 2000: 169590693, 2010: 190755799}
V = []
for (y1, y2), (ya, yb), (b, d, g) in grid([(1970, 1980), (1991, 2000), (1980, 1991), (2000, 2010), (1970, 2010)],
                                          [(1991, 2010), (1980, 2010), (2000, 2010), (1980, 2000), (1970, 2010), (1991, 2000)],
                                          [(14.6, 6.6, 1), (14.6, 6.6, 0.9), (15.2, 6.4, 1.2), (14.0, 6.8, 0.8), (16.0, 6.0, 1.1)]):
    dt = y2 - y1
    r = (P[y2] / P[y1]) ** (1 / dt)
    tb = yb - ya
    k = (P[yb] - P[ya]) / tb
    f14 = P[ya] + k * (2014 - ya)
    dev = (202740000 - f14) / 202740000 * 100
    M = (g / 100 - (b - d) / 1000) * 202740000
    if M <= 0:
        continue
    V.append(dict(dt=dt, P1=th(P[y1]), P2=th(P[y2]), y1=y1, y2=y2, r=dm(round(r, 5)), rp=dm(round((r - 1) * 100, 3)), ya=ya, yb=yb, Pa=th(P[ya]), k=th(round(k)),
                  t14=2014 - ya, f14=th(round(f14)), dev=dm(round(abs(dev), 2)), b=dm(b), d=dm(d), g=dm(g), gf=dm(1 + g / 100), gq=dm(round(g / 100, 4)), M=th(round(M)),
                  a1A=f'mittlere jährliche Zunahme um rund ${dm(round((r - 1) * 100, 2))} \\%$ von {y1} bis {y2}', a1B=f'Gesamtzunahme um rund ${dm(round((P[y2] / P[y1] - 1) * 100, 2))} \\%$ von {y1} bis {y2}',
                  a1C=f'mittlere jährliche Zunahme um rund {tt(round((P[y2] - P[y1]) / dt))} Personen', a1D=f'mittlere jährliche Zunahme um rund ${dm(round((r - 1) * 1000, 2))} \\%$ von {y1} bis {y2}',
                  a2A='Kein Exponentialmodell, weil die relative jährliche Zunahme deutlich abnimmt.', a2B='Ein Exponentialmodell passt, weil beide Faktoren größer als 1 sind.',
                  a2C='Ein lineares Modell ist ausgeschlossen, weil die Faktoren verschieden sind.', a2D='Ein Exponentialmodell passt, weil die Einwohnerzahl ständig wächst.',
                  b1A=f'rund ${dm(round(abs(dev), 1))} \\%$', b1B=f'rund ${dm(round(abs(dev) * 10, 1))} \\%$', b1C=f'rund ${dm(round(abs(202740000 - f14) / 1e6, 1))} \\%$',
                  b1D=f'rund ${dm(round(abs(dev) + 2.5, 1))} \\%$',
                  c1A='Zunahme durch Geburten minus Todesfälle im Jahr $n$', c1B='Anzahl der Geburten im Jahr $n$', c1C='Zuwanderung minus Abwanderung im Jahr $n$',
                  c1D='relative Zunahme der Einwohnerzahl im Jahr $n$ in Prozent',
                  c2A=f'höchstens {tt(round(M))} Personen', c2B=f'höchstens {tt(round(g / 100 * 202740000))} Personen', c2C=f'höchstens {tt(round(M / 10))} Personen',
                  c2D=f'höchstens {tt(round((b - d) / 1000 * 202740000))} Personen'))
T.write(V)

# ---------------------------------------------------------------- 4 Wachstumskurve von Kindern
T = Alt('ahs-2017-PT2-2-04', 'wachstumskurve-perzentile', 'Wachstumskurven und Perzentile', ['typ 2', 'konfidenzintervall', 'perzentil', 'median', 'boxplot', 'aenderungsrate'],
        grade=12, diff=3, mins=20)
T.context = ('Im Mutter-Kind-Pass sind Perzentilenkurven für Körperhöhe und Masse angegeben. Liegt ein Wert auf dem 10. Perzentil, so sind 10 % der Kinder dieses Alters kleiner oder gleich '
             'und 90 % größer oder gleich diesem Wert. Werte zwischen dem 3. und dem 97. Perzentil gelten als „normal“.')
T.mc('a1', 'WS 4.1', 'Ein Schularzt ermittelt aus einer Stichprobe 8-jähriger Buben für den Anteil im Normalbereich das symmetrische 95-%-Konfidenzintervall $\\lbrack [[o.L]]; [[o.U]] \\rbrack$. '
     'Um wie viele Prozentpunkte weicht der Stichprobenanteil vom Anteil laut Diagramm ($94 \\%$) ab?', 'Der Stichprobenanteil ist die Mitte des Intervalls.', '$h = [[o.h]]$; Abweichung $[[o.pp]]$ Prozentpunkte')
T.mc('a2', 'WS 4.1', 'Wie viele Buben wurden in dieser Stichprobe gemessen?', 'Halbe Breite $= 1{,}96 \\sqrt{\\frac{h(1-h)}{n}}$ nach $n$ auflösen.',
     '$[[o.e]] = 1{,}96 \\cdot \\sqrt{\\frac{[[o.h]] \\cdot [[o.h1]]}{n}} \\Rightarrow n \\approx [[o.n]]$')
T.mc('b1', 'AN 1.3', 'Ein Kind war am 6. Geburtstag $[[o.g6]]$ cm und am 9. Geburtstag $[[o.g9]]$ cm groß. Wie groß ist die durchschnittliche Wachstumsgeschwindigkeit in diesem Zeitraum?',
     'Differenzenquotient.', '$\\frac{g(9) - g(6)}{9 - 6} = \\frac{[[o.g9]] - [[o.g6]]}{3} \\approx [[o.v]]$ cm pro Jahr')
T.mc('c1', 'WS 1.3', 'Welcher statistischen Kennzahl entspricht der Wert auf dem 50. Perzentil?', 'Die Hälfte liegt darunter, die Hälfte darüber.', 'Dem Median.')
T.mc('c2', 'WS 1.3', 'Welche Schwierigkeit tritt auf, wenn man aus den Perzentilkurven einen Boxplot der Körperhöhen 8-jähriger Buben erstellen will?', 'Welche fünf Kennzahlen braucht ein Boxplot?',
     'Quartile und Median lassen sich ablesen, Minimum und Maximum aber nicht.')
V = []
for h, n, (g6, g9) in grid([0.9, 0.88, 0.85, 0.92, 0.86], [160, 200, 250, 300, 120, 400], [(116, 133), (118, 136), (114, 131), (120, 137), (117, 135)]):
    e = 1.96 * math.sqrt(h * (1 - h) / n)
    L, U = round(h - e, 4), round(h + e, 4)
    v = (g9 - g6) / 3
    pp = round((0.94 - h) * 100)
    V.append(dict(L=dm(L), U=dm(U), h=dm(h), h1=dm(round(1 - h, 2)), pp=pp, e=dm(round((U - L) / 2, 4)), n=n, g6=g6, g9=g9, v=dm(round(v, 2)),
                  a1A=f'{pp} Prozentpunkte', a1B=f'{round((0.94 - U) * 100, 2)} Prozentpunkte'.replace('.', ','), a1C=f'{pp + 3} Prozentpunkte', a1D=f'{round(pp / 0.94, 1)} Prozentpunkte'.replace('.', ','),
                  a2A=f'rund {n} Buben', a2B=f'rund {round(n * 1.96 ** 2 / 4)} Buben' if round(n * 1.96 ** 2 / 4) != n else f'rund {2 * n} Buben', a2C=f'rund {round(n / 1.96)} Buben',
                  a2D=f'rund {round(math.sqrt(n) * 1.96 * 2)} Buben',
                  b1A=f'rund ${dm(round(v, 1))}$ cm pro Jahr', b1B=f'rund ${dm(round((g9 - g6) / 4, 1))}$ cm pro Jahr', b1C=f'${g9 - g6}$ cm pro Jahr',
                  b1D=f'rund ${dm(round(g9 / 9, 1))}$ cm pro Jahr',
                  c1A='Median', c1B='arithmetisches Mittel', c1C='Modus', c1D='Spannweite',
                  c2A='Minimum und Maximum lassen sich nicht ablesen, nur Quartile und Median.', c2B='Der Median lässt sich nicht ablesen.',
                  c2C='Die Quartile lassen sich nicht ablesen.', c2D='Boxplots sind nur für diskrete Merkmale möglich.'))
T.write(V)
