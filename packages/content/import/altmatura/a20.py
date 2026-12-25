"""Altmatura AHS, Nebentermin 2 2017 (2017-PT3) – Teil 2 (Aufgaben 1–4). Skizzen (Funktion b2, Dichtefunktion a2/c2)
werden als Auswahl gestellt; Ablesungen aus den HDI-Abbildungen werden durch angegebene Werte ersetzt."""
import itertools, math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2020)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def fr(q):
    q = Fr(q).limit_denominator(1000)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def sg(q):
    """Zahl mit Vorzeichen für Summen: + 3, - 2."""
    return f'+ {fr(q)}' if q >= 0 else f'- {fr(-q)}'


# ---------------------------------------------------------------- 1 Funktion
T = Alt('ahs-2017-PT3-2-01', 'quadratische-funktion-tangente-nullstelle', 'Quadratische Funktion: Tangente, Nullstelle, Extrempunkt',
        ['typ 2', 'quadratische-funktion', 'tangente', 'diskriminante', 'extremstelle', 'parameter'], grade=12, diff=4, mins=20)
T.context = 'Gegeben ist eine quadratische Funktion $f$ mit $f(x) = a \\cdot x^2 + b \\cdot x + c$ und $a, b, c \\in \\mathbb{R}$, $a \\neq 0$.'
T.mc('a1', 'AN 3.3', 'In welchem Punkt $P$ hat die Tangente an den Graphen von $f$ die Steigung $b$, und welche Gleichung hat diese Tangente?', '$f\'(x) = 2ax + b = b$ lösen.',
     '$2ax + b = b \\Rightarrow x_P = 0$, $P = (0 \\mid c)$; $t(x) = b \\cdot x + c$')
T.mc('a2', 'AN 3.3', 'Der Graph von $f$ verläuft durch $A = ([[o.xA]] \\mid [[o.yA]])$ und hat im Punkt $P$ (siehe oben) die Tangente $t(x) = [[o.b]] x [[o.cS]]$. Welche Werte haben $a$, $b$ und $c$?',
     'Aus der Tangente in $P$: $b$ und $c$ ablesen; dann $A$ einsetzen.', '$b = [[o.b]]$, $c = [[o.c]]$; $f([[o.xA]]) = [[o.yA]] \\Rightarrow a = [[o.a]]$')
T.mc('b1', 'AG 2.3', 'Für $b = [[o.bb]]$ und $c = [[o.cb]]$: Welchen Wert muss $a$ haben, damit $f$ genau eine Nullstelle hat, und wo liegt sie?', 'Diskriminante $b^2 - 4ac = 0$.',
     '$a = \\frac{b^2}{4c} = [[o.ab]]$; doppelte Nullstelle bei $x = -\\frac{b}{2a} = [[o.xb]]$')
T.mc('c1', 'AN 3.3', 'Für $a = [[o.ac]]$ und $c = [[o.cc]]$: Wo liegt das lokale Extremum von $f$ in Abhängigkeit von $b$?', '$f\'(x) = 0$ lösen und in $f$ einsetzen.',
     '$x_E = -\\frac{b}{[[o.a2c]]}$, $f(x_E) = [[o.cc]] - \\frac{b^2}{[[o.a4c]]}$')
T.mc('c2', 'FA 1.5', 'Auf welchem Graphen liegen diese Extrempunkte für alle Werte von $b$?', '$x_E$ in die Kandidaten einsetzen und mit $f(x_E)$ vergleichen.',
     '$g(x) = [[o.cc]] - [[o.ac]] x^2$: $g(x_E) = [[o.cc]] - [[o.ac]] \\cdot \\frac{b^2}{[[o.a2c2]]} = [[o.cc]] - \\frac{b^2}{[[o.a4c]]} = f(x_E)$')
V = []
for (b, c), (xA, a), (bb, cb), (ac, cc) in grid([(9, 4), (6, 2), (-4, 3), (5, -1), (8, 5)], [(-1, 25), (2, 3), (-2, -1), (1, 4), (3, 2)],
                                                [(6, 3), (4, 2), (12, 4), (10, 5), (8, 8), (6, 9)], [(16, 9), (4, 1), (9, 4), (1, 6), (25, 3)]):
    yA = a * xA * xA + b * xA + c
    ab = Fr(bb * bb, 4 * cb)
    xb = -Fr(bb) / (2 * ab)
    V.append(dict(xA=xA, yA=yA, b=b, c=c, cS=sg(c), a=a, bb=bb, cb=cb, ab=fr(ab), xb=fr(xb), ac=ac, cc=cc, a2c=2 * ac, a4c=4 * ac, a2c2=(2 * ac) ** 2,
                  a1A='$P = (0 \\mid c)$, $t(x) = b x + c$', a1B='$P = (1 \\mid a + b + c)$, $t(x) = b x + a + c$', a1C='$P = \\left(-\\frac{b}{2a} \\mid c\\right)$, $t(x) = b x$',
                  a1D='$P = (0 \\mid 0)$, $t(x) = b x$',
                  a2A=f'$a = {a}$, $b = {b}$, $c = {c}$', a2B=f'$a = {yA - c}$, $b = {b}$, $c = {c}$' if yA - c != a else f'$a = {a + 1}$, $b = {b}$, $c = {c}$',
                  a2C=f'$a = {a}$, $b = {c}$, $c = {b}$', a2D=f'$a = {-a}$, $b = {b}$, $c = {c}$',
                  b1A=f'$a = {fr(ab)}$, Nullstelle ${fr(xb)}$', b1B=f'$a = {fr(Fr(bb * bb, cb))}$, Nullstelle ${fr(-Fr(bb) / (2 * Fr(bb * bb, cb)))}$',
                  b1C=f'$a = {fr(Fr(bb, 4 * cb))}$, Nullstelle ${fr(-Fr(bb) / (2 * Fr(bb, 4 * cb)))}$', b1D=f'$a = {fr(ab)}$, Nullstelle ${fr(-xb)}$',
                  c1A=f'$x_E = -\\frac{{b}}{{{2 * ac}}}$, $f(x_E) = {cc} - \\frac{{b^2}}{{{4 * ac}}}$', c1B=f'$x_E = -\\frac{{b}}{{{ac}}}$, $f(x_E) = {cc} - \\frac{{b^2}}{{{ac}}}$',
                  c1C=f'$x_E = \\frac{{b}}{{{2 * ac}}}$, $f(x_E) = {cc} + \\frac{{b^2}}{{{4 * ac}}}$', c1D=f'$x_E = -\\frac{{b}}{{{2 * ac}}}$, $f(x_E) = {cc} - \\frac{{b^2}}{{{2 * ac}}}$',
                  c2A=f'$g(x) = {cc} - {ac} x^2$', c2B=f'$g(x) = {cc} + {ac} x^2$', c2C=f'$g(x) = {cc} - {2 * ac} x^2$', c2D=f'$g(x) = {ac} - {cc} x^2$'))
T.write(V)

# ---------------------------------------------------------------- 2 Ansteigende Straße
T = Alt('ahs-2017-PT3-2-02', 'ansteigende-strasse', 'Ansteigende Straße', ['typ 2', 'differenzenquotient', 'wendestelle', 'steigungswinkel', 'aenderungsrate', 'modellieren'],
        grade=12, diff=3, mins=20)
T.context = ('Der Höhenverlauf eines ansteigenden, kurvenfreien Straßenabschnitts zwischen $A = (0 \\mid 0)$ und $B = (60 \\mid [[o.H]])$ wird durch '
             '$h(x) = \\frac{[[o.H]]}{648\\,000} \\cdot (-x^3 + 120 x^2 + 7200 x)$ für $x \\in \\lbrack 0; 60 \\rbrack$ modelliert ($x$ … waagrechte Entfernung von $A$ in m, $h(x)$ … Höhe über $A$ in m).')
T.mc('a1', 'AN 1.3', 'Welchen Wert hat der Differenzenquotient von $h$ in $\\lbrack 0; 60 \\rbrack$, und was bedeutet er?', '$\\frac{h(60) - h(0)}{60}$.',
     '$\\frac{[[o.H]] - 0}{60} \\approx [[o.dq]]$: Die Straße steigt pro Meter in waagrechter Richtung im Mittel um rund [[o.cm]] cm an.')
T.mc('a2', 'AN 3.3', '„Wird ein ansteigender Straßenabschnitt durch eine Polynomfunktion dritten Grades mit Wendestelle im Abschnitt modelliert, so ist die Straße an der Wendestelle am steilsten.“ Trifft das sicher zu?',
     'An einer Wendestelle hat die Steigung ein lokales Extremum – welches?', 'Nein: Die Steigung kann an der Wendestelle auch minimal sein (z. B. $f(x) = x^3$ bei $x = 0$).')
T.mc('b1', 'AG 4.1', 'Die Straße soll zwischen $A$ und $B$ eine konstante Steigung bekommen. Welche Gleichung hat $h_1$, und unter welchem Winkel steigt die neue Straße an?',
     'Gerade durch $A$ und $B$; $\\tan \\alpha = k$.', '$h_1(x) = [[o.kf]] x$; $\\alpha = \\arctan([[o.kf]]) \\approx [[o.al]]°$')
T.mc('c1', 'AN 1.3', 'Die Höhe des Autos über $A$ wird zeitabhängig durch $g(t) = [[o.p]] t^2 + [[o.qt]]$ beschrieben ($t$ in s). Wie lange dauert die Fahrt von $A$ nach $B$?',
     '$g(t) = [[o.H]]$ lösen.', '$[[o.p]] t^2 + [[o.qt]] = [[o.H]] \\Rightarrow t \\approx [[o.T]]$ s')
T.mc('c2', 'AN 1.3', 'Ab einer momentanen Änderungsrate der Höhe von [[o.th]] m/s entsteht ein unangenehmer Druck auf den Ohren. Wird dieser Wert während der Fahrt überschritten?',
     '$g\'$ ist steigend, also ist der größte Wert am Ende der Fahrt.', '$g\'(t) = [[o.p2]] t + [[o.q]]$, $g\'([[o.T]]) \\approx [[o.gm]]$ m/s: [[o.c2A]]')
V = []
for H, (p, q), th in grid([10, 12, 8, 15, 6, 9], [(Fr(1, 5), 1), (Fr(1, 4), 1), (Fr(1, 5), 2), (Fr(1, 10), 1), (Fr(1, 2), 1)], [4, 3, 5]):
    k = Fr(H, 60)
    pf = float(p)
    T_ = (-q + math.sqrt(q * q + 4 * pf * H)) / (2 * pf)
    gm = 2 * pf * T_ + q
    over = gm > th
    al = math.degrees(math.atan(float(k)))
    V.append(dict(H=H, dq=dm(round(float(k), 3)), cm=de(round(float(k) * 100)), kf=fr(k), al=dm(round(al, 1)), p=fr(p), p2=fr(2 * p), q=q, qt=('t' if q == 1 else f'{q} t'), T=dm(round(T_, 2)), gm=dm(round(gm, 2)), th=th,
                  a1A=f'$\\approx {dm(round(float(k), 3))}$: mittlere Höhenzunahme pro Meter waagrecht', a1B=f'${H}$: mittlere Höhenzunahme pro Meter waagrecht',
                  a1C=f'$\\approx {dm(round(float(k), 3))}$: Steigung der Straße im Punkt $B$', a1D=f'$\\approx {dm(round(60 / H, 2))}$: mittlere Höhenzunahme pro Meter waagrecht',
                  a2A='Nein, an der Wendestelle kann die Steigung auch minimal sein.', a2B='Ja, an jeder Wendestelle ist die Steigung maximal.',
                  a2C='Ja, weil die Straße ansteigt.', a2D='Nein, weil Polynomfunktionen dritten Grades keine Wendestelle haben.',
                  b1A=f'$h_1(x) = {fr(k)} x$, $\\alpha \\approx {dm(round(al, 1))}°$', b1B=f'$h_1(x) = {fr(k)} x$, $\\alpha \\approx {dm(round(math.degrees(math.atan(60 / H)), 1))}°$',
                  b1C=f'$h_1(x) = {fr(1 / k)} x$, $\\alpha \\approx {dm(round(al, 1))}°$', b1D=f'$h_1(x) = {fr(k)} x$, $\\alpha \\approx {dm(round(float(k) * 90, 1))}°$',
                  c1A=f'rund ${dm(round(T_, 2))}$ s', c1B=f'rund ${dm(round(H / q, 2))}$ s', c1C=f'rund ${dm(round(math.sqrt(H / pf), 2))}$ s', c1D=f'rund ${dm(round(T_ * 2, 2))}$ s',
                  c2A=(f'Ja, der größte Wert ${dm(round(gm, 2))}$ m/s liegt über {th} m/s.' if over else f'Nein, der größte Wert ${dm(round(gm, 2))}$ m/s liegt unter {th} m/s.'),
                  c2B=(f'Nein, der größte Wert ${dm(round(gm, 2))}$ m/s liegt unter {th} m/s.' if over else f'Ja, der größte Wert ${dm(round(gm, 2))}$ m/s liegt über {th} m/s.'),
                  c2C=f'Nein, die mittlere Änderungsrate ${dm(round(H / T_, 2))}$ m/s ist entscheidend.', c2D='Das lässt sich ohne die Geschwindigkeit des Autos nicht entscheiden.'))
T.write(V)

# ---------------------------------------------------------------- 3 Human Development Index
T = Alt('ahs-2017-PT3-2-03', 'human-development-index', 'Human Development Index (HDI)', ['typ 2', 'logarithmus', 'prozentrechnung', 'lineare-funktion', 'mittelwert', 'interpretieren'],
        grade=12, diff=3, mins=20)
T.context = ('Der HDI wird mit $\\text{HDI} = \\sqrt[3]{\\text{LEI} \\cdot \\text{BI} \\cdot \\text{EI}}$ berechnet, wobei $\\text{LEI} = \\frac{LE - 20}{85 - 20}$ ($LE$ … Lebenserwartung in Jahren) und '
             '$\\text{EI} = \\frac{\\ln(B) - \\ln(100)}{\\ln(75\\,000) - \\ln(100)}$ ($B$ … Bruttonationaleinkommen pro Kopf in US-Dollar). Kategorien: E1 ab $0{,}8$, E2 $\\lbrack 0{,}7; 0{,}8)$, '
             'E3 $\\lbrack 0{,}55; 0{,}7)$, E4 unter $0{,}55$. Der HDI einer Region ist das arithmetische Mittel der HDIs ihrer Länder.\n\n'
             '| Region | HDI 1980 | HDI 2010 |\n|---|---|---|\n| arabische Staaten | $[[o.ar0]]$ | $[[o.ar1]]$ |\n| Südasien | $[[o.sa0]]$ | $[[o.sa1]]$ |\n'
             '| Subsahara-Afrika | $[[o.ss0]]$ | $[[o.ss1]]$ |\n| Lateinamerika und Karibik | $[[o.la0]]$ | $[[o.la1]]$ |')
T.mc('a1', 'FA 5.2', 'Für ein Land gilt $LE = [[o.LE]]$ Jahre, $\\text{BI} = [[o.BI]]$ und $B = [[o.B]]$ US-Dollar. Wie groß ist sein HDI?', 'Erst LEI und EI berechnen, dann die dritte Wurzel.',
     '$\\text{LEI} \\approx [[o.LEI]]$, $\\text{EI} \\approx [[o.EI]]$, $\\text{HDI} \\approx [[o.HDI]]$')
T.mc('a2', 'FA 2.2', 'Dieser HDI war um rund $[[o.pz]] \\%$ größer als der HDI des Landes fünf Jahre davor. Wie groß war der frühere HDI?', '$\\text{HDI}_{\\text{neu}} = \\text{HDI}_{\\text{alt}} \\cdot [[o.fz]]$.',
     '$\\text{HDI}_{\\text{alt}} = \\frac{[[o.HDI]]}{[[o.fz]]} \\approx [[o.old]]$')
T.mc('b1', 'FA 2.2', 'Der HDI der arabischen Staaten soll durch $H(t) = k \\cdot t + d$ beschrieben werden ($t$ … Jahre ab 1980). Welche Werte haben $k$ und $d$?', 'Gerade durch $(0 \\mid H_{1980})$ und $(30 \\mid H_{2010})$.',
     '$k = \\frac{[[o.ar1]] - [[o.ar0]]}{30} \\approx [[o.k]]$, $d = [[o.ar0]]$')
T.mc('b2', 'AN 1.1', 'In welcher Region entsprach die mittlere jährliche Zunahme des HDI 1980–2010 am ehesten jener der arabischen Staaten?', 'Differenzenquotienten vergleichen.', '[[o.b2A]]')
T.mc('c1', 'FA 2.2', 'Der HDI von Lateinamerika und Karibik wird zwischen 1980 und 2010 als linear angenommen. Ab welchem Jahr gehört die Region zur Kategorie E2?', '$H(t) = 0{,}7$ lösen.', '[[o.c1A]]')
T.mc('c2', 'WS 1.3', 'Gehört ab diesem Zeitpunkt sicher etwa die Hälfte der Länder dieser Region zur Kategorie E2?', 'Der HDI der Region ist ein arithmetisches Mittel.',
     'Nein: Wenige Länder mit sehr hohem HDI können das arithmetische Mittel über $0{,}7$ heben, auch wenn die meisten Länder darunter liegen.')
REG = [(0.44, 0.64, 0.36, 0.54, 0.37, 0.46, 0.58, 0.73), (0.45, 0.66, 0.35, 0.56, 0.38, 0.47, 0.57, 0.74), (0.43, 0.63, 0.37, 0.56, 0.36, 0.44, 0.59, 0.72),
       (0.46, 0.65, 0.34, 0.52, 0.39, 0.48, 0.58, 0.75)]
CO = [(81.1, 0.819, 45400), (82.3, 0.86, 51000), (79.4, 0.79, 38500), (76.2, 0.72, 15600), (74.5, 0.68, 11200), (80.6, 0.84, 42000)]
V = []
for (ar0, ar1, sa0, sa1, ss0, ss1, la0, la1), (LE, BI, B), pz in grid(REG, CO, [2.5, 3, 4, 1.5, 2]):
    LEI = (LE - 20) / 65
    EI = (math.log(B) - math.log(100)) / (math.log(75000) - math.log(100))
    HDI = (LEI * BI * EI) ** (1 / 3)
    fz = 1 + pz / 100
    old = HDI / fz
    k = (ar1 - ar0) / 30
    ty = 1980 + 30 * (0.7 - la0) / (la1 - la0)
    yr = math.ceil(ty)
    sl = {'Südasien': (sa1 - sa0) / 30, 'Subsahara-Afrika': (ss1 - ss0) / 30, 'Lateinamerika und Karibik': (la1 - la0) / 30}
    best = min(sl, key=lambda r: abs(sl[r] - k))
    rest = [r for r in sl if r != best]
    V.append(dict(ar0=dm(ar0), ar1=dm(ar1), sa0=dm(sa0), sa1=dm(sa1), ss0=dm(ss0), ss1=dm(ss1), la0=dm(la0), la1=dm(la1), LE=dm(LE), BI=dm(BI), B=f'{B:,}'.replace(',', '\\,'),
                  LEI=dm(round(LEI, 3)), EI=dm(round(EI, 3)), HDI=dm(round(HDI, 3)), pz=dm(pz), fz=dm(round(fz, 3)), old=dm(round(old, 3)), k=dm(round(k, 5)),
                  a1A=f'$\\text{{HDI}} \\approx {dm(round(HDI, 3))}$', a1B=f'$\\text{{HDI}} \\approx {dm(round((LEI + BI + EI) / 3, 4))}$', a1C=f'$\\text{{HDI}} \\approx {dm(round(LEI * BI * EI, 3))}$',
                  a1D=f'$\\text{{HDI}} \\approx {dm(round(((LE / 85) * BI * EI) ** (1 / 3) + 0.004, 3))}$',
                  a2A=f'rund ${dm(round(old, 3))}$', a2B=f'rund ${dm(round(HDI * (1 - pz / 100), 4))}$', a2C=f'rund ${dm(round(HDI - pz / 100, 3))}$', a2D=f'rund ${dm(round(HDI * fz, 3))}$',
                  b1A=f'$k \\approx {dm(round(k, 5))}$, $d = {dm(ar0)}$', b1B=f'$k \\approx {dm(round(ar1 - ar0, 2))}$, $d = {dm(ar0)}$', b1C=f'$k \\approx {dm(round(k, 5))}$, $d = {dm(ar1)}$',
                  b1D=f'$k \\approx {dm(round((ar1 - ar0) / 31, 5))}$, $d = {dm(ar0)}$' if round((ar1 - ar0) / 31, 5) != round(k, 5) else f'$k \\approx {dm(round(k * 2, 5))}$, $d = {dm(ar0)}$',
                  b2A=f'{best}, weil dort der Differenzenquotient ${dm(round(sl[best], 5))}$ dem Wert ${dm(round(k, 5))}$ am nächsten kommt.',
                  b2B=f'{rest[0]}, weil dort der Differenzenquotient ${dm(round(sl[rest[0]], 5))}$ dem Wert ${dm(round(k, 5))}$ am nächsten kommt.',
                  b2C=f'{rest[1]}, weil dort der Differenzenquotient ${dm(round(sl[rest[1]], 5))}$ dem Wert ${dm(round(k, 5))}$ am nächsten kommt.',
                  b2D='Lateinamerika und Karibik, weil dort der HDI 2010 am größten ist.' if best != 'Lateinamerika und Karibik' else 'Subsahara-Afrika, weil dort der HDI 1980 am kleinsten ist.',
                  c1A=f'ab {yr} ($t \\approx {dm(round(ty - 1980, 1))}$)', c1B=f'ab {yr + 4}', c1C=f'ab {yr - 5}', c1D='ab 2010',
                  c2A='Nein, das arithmetische Mittel kann durch wenige Länder mit sehr hohem HDI über $0{,}7$ liegen.',
                  c2B='Ja, das arithmetische Mittel teilt die Länder immer in zwei gleich große Hälften.', c2C='Ja, weil alle Länder einen HDI über $0{,}7$ haben.',
                  c2D='Nein, weil dann alle Länder zur Kategorie E1 gehören.'))
T.write(V)

# ---------------------------------------------------------------- 4 Dichtefunktion und Verteilungsfunktion
T = Alt('ahs-2017-PT3-2-04', 'dichtefunktion-sinus', 'Dichtefunktion und Verteilungsfunktion', ['typ 2', 'dichtefunktion', 'verteilungsfunktion', 'integral', 'winkelfunktion', 'symmetrie'],
        grade=12, diff=4, mins=20)
T.context = ('Für eine stetige Zufallsvariable $X$ mit Dichtefunktion $f$ gilt $P(a \\le X \\le b) = \\int_a^b f(x)\\,\\mathrm{d}x$ und für die Verteilungsfunktion $F(x) = P(X \\le x)$. '
             'Es sei $f(x) = k \\cdot \\sin([[o.w]]x)$ für $x \\in \\lbrack 0; c \\rbrack$ mit $k > 0$, wobei $c = [[o.c]]$ die erste positive Nullstelle ist; außerhalb von $\\lbrack 0; c \\rbrack$ ist $f(x) = 0$.')
T.mc('a1', 'WS 3.4', 'Welchen Wert hat $F(0)$, und warum gilt $F(c) = 1$?', 'Links von 0 ist $f(x) = 0$.', '$F(0) = 0$; $F(c) = P(X \\le c) = 1$, weil $f(x) = 0$ für $x > c$.')
T.mc('a2', 'AN 3.3', 'Wie ist der Graph von $F$ in $\\lbrack 0; c \\rbrack$ gekrümmt?', '$F\' = f$: Wo nimmt $f$ zu, wo ab?',
     'Bis $x = \\frac{c}{2}$ (Maximum von $f$) linksgekrümmt, danach rechtsgekrümmt.')
T.mc('b1', 'AN 4.3', 'Wodurch ist $k$ festgelegt, und welchen Wert hat $k$?', 'Die Gesamtfläche unter einer Dichtefunktion ist 1.',
     '$\\int_0^{[[o.c]]} k \\sin([[o.w]]x)\\,\\mathrm{d}x = k \\cdot \\frac{2}{[[o.wn]]} = 1 \\Rightarrow k = [[o.k]]$')
T.mc('b2', 'AN 4.3', 'Welcher Term beschreibt $F$ im Intervall $\\lbrack 0; c \\rbrack$?', 'Stammfunktion mit $F(0) = 0$.', '$F(x) = \\frac{1}{2} - \\frac{1}{2}\\cos([[o.w]]x)$')
T.mc('c1', 'WS 3.4', 'Für ein Ereignis $E$ gilt $P(E) = 1 - P(X \\le c - a)$ mit $a \\in \\lbrack 0; c \\rbrack$. Welches Ereignis ist $E$?', 'Gegenereignis.', '$E$: $X$ nimmt einen Wert größer als $c - a$ an.')
T.mc('c2', 'WS 3.4', 'Wie groß ist $P(a \\le X \\le c - a)$ für $a = [[o.a]]$?', 'Wegen der Symmetrie gilt $P(a \\le X \\le c - a) = 1 - 2 \\cdot P(X \\le a)$.',
     '$1 - 2 \\cdot F([[o.a]]) = \\cos([[o.wa]]) \\approx [[o.P]]$')
W = [(1, '', '\\pi', '1', Fr(1, 2)), (2, '2', '\\frac{\\pi}{2}', '2', Fr(1)), (Fr(1, 2), '\\tfrac{1}{2}', '2\\pi', '\\frac{1}{2}', Fr(1, 4)), (3, '3', '\\frac{\\pi}{3}', '3', Fr(3, 2)),
     (4, '4', '\\frac{\\pi}{4}', '4', Fr(2))]
V = []
for (w, ws, cs, wn, k), af in grid(W, [Fr(1, 6), Fr(1, 4), Fr(1, 3), Fr(1, 8), Fr(1, 12), Fr(1, 5)]):
    # a als Bruchteil von c
    c = math.pi / float(w)
    a = float(af) * c
    P = math.cos(float(w) * a)
    num, den = (af / w).numerator, (af / w).denominator
    a_tex = (f'\\frac{{{"" if num == 1 else num}\\pi}}{{{den}}}' if den != 1 else f'{num}\\pi')
    wa = af  # w * a = af * pi
    wa_tex = f'\\frac{{{"" if wa.numerator == 1 else wa.numerator}\\pi}}{{{wa.denominator}}}'
    V.append(dict(w=ws, c=cs, wn=wn, k=fr(k), a=a_tex, wa=wa_tex, P=dm(round(P, 4)),
                  a1A='$F(0) = 0$; $F(c) = 1$, weil $f(x) = 0$ für $x > c$', a1B='$F(0) = 1$; $F(c) = 1$, weil $f(c) = 0$', a1C='$F(0) = 0$; $F(c) = 1$, weil $f(c) = 0$',
                  a1D=f'$F(0) = {fr(k)}$; $F(c) = 1$, weil $f(x) = 0$ für $x > c$',
                  a2A='bis $\\frac{c}{2}$ linksgekrümmt, danach rechtsgekrümmt', a2B='bis $\\frac{c}{2}$ rechtsgekrümmt, danach linksgekrümmt', a2C='im ganzen Intervall linksgekrümmt',
                  a2D='im ganzen Intervall rechtsgekrümmt',
                  b1A=f'Gesamtfläche 1: $k = {fr(k)}$', b1B=f'Maximum von $f$ gleich 1: $k = 1$' if k != 1 else 'Maximum von $f$ gleich 1: $k = 2$', b1C=f'Gesamtfläche 1: $k = {fr(2 * k)}$',
                  b1D=f'Gesamtfläche 1: $k = {fr(k / 2)}$',
                  b2A=f'$F(x) = \\frac{{1}}{{2}} - \\frac{{1}}{{2}}\\cos({ws}x)$', b2B=f'$F(x) = -\\frac{{1}}{{2}}\\cos({ws}x)$', b2C=f'$F(x) = {fr(k)}\\cos({ws}x)$',
                  b2D=f'$F(x) = \\frac{{1}}{{2}} + \\frac{{1}}{{2}}\\cos({ws}x)$',
                  c1A='$X > c - a$', c1B='$X \\le c - a$', c1C='$X > a$', c1D='$a \\le X \\le c - a$',
                  c2A=f'$\\approx {dm(round(P, 4))}$', c2B=f'$\\approx {dm(round((1 - P) / 2, 4))}$', c2C=f'$\\approx {dm(round(1 - (1 - P) / 4, 4))}$',
                  c2D=f'$\\approx {dm(round(1 - 2 * af, 4))}$' if abs(float(1 - 2 * af) - P) > 0.002 else f'$\\approx {dm(round(P / 2, 4))}$'))
T.write(V)
