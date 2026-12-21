"""Altmatura AHS, Herbsttermin 2018 – Teil 2 (Aufgaben 1–4). Überlagerung b ist als srdp-fa-ueberlagerung-schwingungen-periode
vorhanden, Lachsbestand c1 (Histogramm zeichnen) entfällt. Quadratische Funktion und Roulette sind inhaltlich verschieden von
den gleichnamigen Aufgaben 2017 bzw. 2016."""
import itertools, math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2016)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def fr(q):
    q = Fr(q).limit_denominator(100)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def th(x):
    return f'{x:,}'.replace(',', '.')


# ---------------------------------------------------------------- 1 Quadratische Funktion
T = Alt('ahs-2018-PT2-2-01', 'quadratische-funktion-scheitel-auf-x-achse', 'Quadratische Funktion mit Scheitel auf der x-Achse',
        ['typ 2', 'quadratische-funktion', 'parameter', 'ableitung', 'extremstelle', 'begruenden'], grade=11, diff=4, mins=20)
T.context = ('Der Graph einer Polynomfunktion $f$ zweiten Grades schneidet die positive senkrechte Achse im Punkt $A = (0 \\mid y_A)$ und hat mit der positiven '
             '$x$-Achse den Punkt $B = (x_B \\mid 0)$ gemeinsam, wobei $B$ ein Extrempunkt von $f$ ist. Es gilt $f(x) = [[o.a]] \\cdot x^2 + b \\cdot x + c$ mit $b, c \\in \\mathbb{R}$.')
T.gap('a1', 'FA 3.2', 'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Für den Koeffizienten $c$ gilt **(1)**, für den Koeffizienten $b$ gilt **(2)**.',
      '$c = f(0) = y_A$; die Extremstelle liegt bei $x_B = -\\frac{b}{2 \\cdot [[o.a]]}$.',
      '$c = y_A > 0$, weil $A$ auf der positiven senkrechten Achse liegt. Aus $x_B = -\\frac{b}{2 \\cdot [[o.a]]} > 0$ folgt $b < 0$.')
T.mc('b1', 'AN 3.3', 'Ist der Punkt $B$ ein Schnittpunkt der Graphen von $f$ und $f\'$?', 'Was gilt für $f(x_B)$ und $f\'(x_B)$?',
     'Wahr: $f(x_B) = 0$ (Nullstelle) und $f\'(x_B) = 0$ (Extremstelle), also liegt $B$ auf beiden Graphen.')
T.mc('b2', 'AN 3.3', 'An genau einer Stelle $x_t$ haben $f$ und $f\'$ die gleiche Steigung. Welche ist es?', 'Ansatz $f\'(x) = f\'\'(x)$.',
     '$2 \\cdot [[o.a]] \\cdot x + b = 2 \\cdot [[o.a]] \\Rightarrow x_t = [[o.b2A]]$')
T.mc('c1', 'FA 3.2', 'Welcher Zusammenhang zwischen $b$ und $c$ muss bestehen, damit die Extremstelle $x_B$ auch Nullstelle von $f$ ist?',
     'Die quadratische Gleichung $f(x) = 0$ darf nur eine (doppelte) Lösung haben.', 'Diskriminante null: $b^2 - 4 \\cdot [[o.a]] \\cdot c = 0$, also [[o.c1A]]')
T.mc('c2', 'FA 3.2', 'Wie lauten $b$ und $c$ in Abhängigkeit von $x_B$?', 'Scheitelform $f(x) = [[o.a]] \\cdot (x - x_B)^2$ ausmultiplizieren.',
     '$f(x) = [[o.a]] \\cdot (x - x_B)^2 = [[o.a]] x^2 - [[o.a2]] x_B x + [[o.a]] x_B^2$: [[o.c2A]]')
V = []
for a, o1 in grid([Fr(1, 4), Fr(1, 2), Fr(1, 3), Fr(2), Fr(3), Fr(1, 5), Fr(3, 4), Fr(1, 8)], [1, 2, 3, 4, 5, 6]):
    xB = o1
    A, A2, A4 = fr(a), fr(2 * a), fr(4 * a)
    i2 = fr(1 / (2 * a))
    i4 = fr(1 / (4 * a))
    def bx(k):
        return 'b' if k == '1' else f'{k} b'
    c1A = f'$c = {i4} b^2$' if a != Fr(1, 4) else '$c = b^2$'
    c1A = c1A.replace(' 1 b', ' b')
    V.append(dict(a=A, a2=A2,
                  a1g1a='$c > 0$', a1g1b='$c = 0$', a1g1c='$c < 0$', a1g2a='$b < 0$', a1g2b='$b = 0$', a1g2c='$b > 0$',
                  b1A='Wahr, denn $f(x_B) = 0$ und $f\'(x_B) = 0$.', b1B='Falsch, denn $f\'$ hat an der Stelle $x_B$ den Wert $2 \\cdot ' + A + '$.',
                  b1C='Falsch, denn die Graphen von $f$ und $f\'$ schneiden einander nie.', b1D='Wahr, denn $f(x_B) = f\'\'(x_B)$.',
                  b2A=f'1 - {i2} b' if a != Fr(1, 2) else '1 - b', b2B=f'-{i2} b' if a != Fr(1, 2) else '-b', b2C=f'1 + {i2} b' if a != Fr(1, 2) else '1 + b', b2D='1 - 2 b' if a != Fr(1, 4) else '1 - b',
                  c1A=c1A, c1B=f'$c = {A4} b^2$', c1C=f'$b = {A4} c$', c1D='$c = -b$',
                  c2A=f'$b = -{A2} x_B$, $c = {A} x_B^2$', c2B=f'$b = {A2} x_B$, $c = {A} x_B^2$', c2C=f'$b = -{A} x_B$, $c = {A2} x_B^2$', c2D=f'$b = -{A2} x_B$, $c = -{A} x_B^2$'))
    for k in ('b2A', 'b2B', 'b2C', 'b2D'):
        V[-1][k] = f'${V[-1][k]}$' if not V[-1][k].startswith('$') else V[-1][k]
    for k in ('c2A', 'c2B', 'c2C', 'c2D'):
        V[-1][k] = V[-1][k].replace('-1 x_B', '-x_B').replace(' 1 x_B', ' x_B')
    bb, cc = -2 * a * xB, a * xB * xB
    V[-1].update(xB=xB, c3A=f'$f(x) = {A} x^2 {"-" if bb < 0 else "+"} {fr(abs(bb))} x + {fr(cc)}$'.replace(' 1 x', ' x'),
                 c3B=f'$f(x) = {A} x^2 + {fr(abs(bb))} x + {fr(cc)}$'.replace(' 1 x', ' x'),
                 c3C=f'$f(x) = {A} x^2 - {fr(abs(bb))} x - {fr(cc)}$'.replace(' 1 x', ' x'),
                 c3D=f'$f(x) = {A} x^2 - {fr(abs(a * xB))} x + {fr(cc * 2)}$'.replace(' 1 x', ' x'))
# b2A steckt im Lösungstext mit $…$: dort ohne Dollarzeichen
T.mc('c3', 'FA 3.2', 'Welche Funktionsgleichung hat $f$, wenn der Extrempunkt bei $x_B = [[o.xB]]$ liegt?', 'Die Ergebnisse aus der vorigen Teilaufgabe verwenden.',
     '[[o.c3A]]')
T.subs[2] = T.subs[2].replace('x_t = [[o.b2A]]$', 'x_t$: [[o.b2A]]')
# Varianten unterscheiden sich sonst nur durch a – zusätzlich die Lückenreihenfolge variieren
V2 = []
for v in V:
    for sw in (0, 1):
        w = dict(v)
        if sw:
            w['a1g1b'], w['a1g1c'] = v['a1g1c'], v['a1g1b']
            w['a1g2b'], w['a1g2c'] = v['a1g2c'], v['a1g2b']
        V2.append(w)
T.write(V2)

# ---------------------------------------------------------------- 2 Überlagerung von Schwingungen (a, c, d)
T = Alt('ahs-2018-PT2-2-02', 'ueberlagerung-von-schwingungen', 'Überlagerung von Schwingungen', ['typ 2', 'winkelfunktionen', 'periode', 'integral', 'amplitude', 'koordinaten'],
        grade=12, diff=4, mins=25)
T.context = ('Ein Ton kann durch $s(t) = a \\cdot \\sin(b \\cdot t)$ mit $a, b > 0$ beschrieben werden ($t$ in ms). Die Töne $h_1(t) = \\sin([[o.c1]] \\pi t)$, $h_2(t) = \\sin([[o.c2]] \\pi t)$ '
             'und $h_3(t) = \\sin([[o.c3]] \\pi t)$ überlagern sich zum Klang $h = h_1 + h_2 + h_3$. Der Schalldruck eines Tons wird durch $p(t) = \\hat{p} \\cdot \\sin(\\omega t)$ beschrieben.')
T.mc('a1', 'FA 6.3', 'Welche Periodenlänge $T$ (in ms) hat ein Ton $g(t) = \\sin(c \\cdot \\pi \\cdot t)$ mit $c > 0$?', 'Eine volle Schwingung entspricht dem Argument $2\\pi$.',
     '$c \\pi T = 2 \\pi \\Rightarrow T = \\frac{2}{c}$')
T.mc('a2', 'AN 4.3', 'Der Effektivwert ist $p_{eff} = \\sqrt{\\frac{1}{T} \\int_0^T p^2(t)\\,\\mathrm{d}t}$. Wie groß ist er für $\\hat{p} = [[o.p]]$ und $\\omega = [[o.w]]$?',
     'Das Integral von $\\sin^2$ über eine volle Periode ist $\\frac{T}{2}$.', '$T = [[o.Tp]]$, $\\int_0^T p^2\\,\\mathrm{d}t = [[o.p2]] \\cdot \\frac{T}{2}$ ⇒ $p_{eff} = \\frac{[[o.p]]}{\\sqrt{2}} \\approx [[o.pe]]$ Pa')
T.mc('c1', 'FA 6.4', 'Welche Amplitude hat $h$ und zu welchem Zeitpunkt wird sie erstmals erreicht?', 'Graph von $h$ über eine Periode mit Technologie untersuchen.',
     'Maximum von $h$ (Technologie): $h([[o.tm]]) \\approx [[o.am]]$')
T.mc('c2', 'FA 6.4', 'Warum ist die Amplitude von $h$ kleiner als die Summe 3 der drei Einzelamplituden?', 'Wann wäre die Summe 3 erreichbar?',
     'Die Maxima von $h_1$, $h_2$ und $h_3$ liegen an verschiedenen Stellen; die Summe 3 würde nur erreicht, wenn alle drei gleichzeitig den Wert 1 annähmen.')
T.mc('d1', 'AG 3.1', 'Fünf Lautsprecher sind jeweils $[[o.r]]$ m vom Hörer $H = (0 \\mid 0)$ entfernt. Der Center-Lautsprecher $C$ liegt auf der positiven $y$-Achse, '
     '$R_1$ liegt um $[[o.al]]°$ und $R_2$ um weitere $[[o.be]]°$ im Uhrzeigersinn gedreht. Welche Koordinaten hat $R_1$?', 'Polarkoordinaten: Winkel von der $y$-Achse aus gemessen.',
     '$R_1 = ([[o.r]] \\cdot \\sin([[o.al]]°) \\mid [[o.r]] \\cdot \\cos([[o.al]]°))$, also [[o.d1A]]')
T.mc('d2', 'AG 3.1', 'Wie weit sind die symmetrisch liegenden Lautsprecher $L_2$ und $R_2$ voneinander entfernt?', '$R_2$ liegt um $[[o.al]]° + [[o.be]]°$ von der $y$-Achse gedreht.',
     '$\\overline{L_2 R_2} = 2 \\cdot [[o.r]] \\cdot \\sin([[o.ab]]°) \\approx [[o.dd]]$ m')
V = []
for (c1, c2, c3), (p, wk), r, (al, be) in grid([(2, 2.5, 3), (1, 1.5, 2), (2, 3, 4), (1, 2, 3), (1, 2.5, 4)], [(1, 2), (2, 2), (1, 4), (3, 1), (0.5, 2)], [2, 2.5, 3],
                                                [(30, 80), (30, 90), (25, 85), (30, 70)]):
    # Amplitude numerisch
    Tg = 0
    for Tc in range(1, 41):
        if all(abs((c * Tc / 2) - round(c * Tc / 2)) < 1e-9 for c in (c1, c2, c3)):
            Tg = Tc
            break
    best, tm = -9, 0
    N = 200000
    for i in range(N):
        t = Tg * i / N
        y = sum(math.sin(c * math.pi * t) for c in (c1, c2, c3))
        if y > best + 1e-9:
            best, tm = y, t
    w = wk * math.pi
    pe = p / math.sqrt(2)
    ab = al + be
    xr, yr = r * math.sin(math.radians(al)), r * math.cos(math.radians(al))
    dd = 2 * r * math.sin(math.radians(ab))
    V.append(dict(c1=dm(c1) if c1 != 1 else '', c2=dm(c2), c3=dm(c3), p=dm(p), w=f'{dm(wk)} \\pi' if wk != 1 else '\\pi', Tp=fr(Fr(2) / Fr(wk)), p2=dm(p * p), pe=dm(round(pe, 4)),
                  tm=dm(round(tm, 3)), am=dm(round(best, 3)), r=dm(r), al=al, be=be, ab=ab, dd=dm(round(dd, 3)),
                  a1A='$T = \\frac{2}{c}$', a1B='$T = \\frac{1}{c}$', a1C='$T = 2 c$', a1D='$T = \\frac{2 \\pi}{c}$',
                  a2A=f'rund {de(round(pe, 3))} Pa', a2B=f'rund {de(round(p / 2, 3))} Pa' if p / 2 != round(pe, 3) else 'rund 0 Pa', a2C=f'{de(p)} Pa', a2D=f'rund {de(round(p * p / 2, 3) + (0.001 if p * p / 2 == p / 2 else 0))} Pa',
                  c1A=f'Amplitude rund {de(round(best, 3))}, erstmals bei $t \\approx {dm(round(tm, 3))}$ ms',
                  c1B=f'Amplitude 3, erstmals bei $t \\approx {dm(round(1 / (2 * c1), 3))}$ ms',
                  c1C=f'Amplitude rund {de(round(best, 3))}, erstmals bei $t \\approx {dm(round(tm + Tg / 2, 3))}$ ms',
                  c1D=f'Amplitude 1, erstmals bei $t \\approx {dm(round(1 / (2 * c1), 3))}$ ms',
                  c2A='Die drei Einzeltöne erreichen ihre Maxima nie gleichzeitig.', c2B='Die Amplitude einer Summe ist immer das Produkt der Einzelamplituden.',
                  c2C='Die Frequenzen der drei Töne sind gleich groß.', c2D='Die Amplitude von $h$ ist gleich der kleinsten Einzelamplitude.',
                  d1A=f'$R_1 \\approx ({dm(round(xr, 3))} \\mid {dm(round(yr, 3))})$', d1B=f'$R_1 \\approx ({dm(round(yr, 3))} \\mid {dm(round(xr, 3))})$',
                  d1C=f'$R_1 \\approx ({dm(round(r * math.sin(math.radians(ab)), 3))} \\mid {dm(round(r * math.cos(math.radians(ab)), 3))})$',
                  d1D=f'$R_1 \\approx ({dm(round(r * al / 90, 3))} \\mid {dm(round(r - r * al / 90, 3))})$',
                  d2A=f'rund {de(round(dd, 2))} m', d2B=f'rund {de(round(r * math.sin(math.radians(ab)), 2))} m', d2C=f'rund {de(round(2 * r * math.cos(math.radians(ab - 90)) * 0.9, 2))} m',
                  d2D=f'rund {de(round(2 * r * math.sin(math.radians(be)), 2))} m'))
T.write(V)

# ---------------------------------------------------------------- 3 Lachsbestand
T = Alt('ahs-2018-PT2-2-03', 'lachsbestand-ricker-modell', 'Lachsbestand (Ricker-Modell)', ['typ 2', 'exponentialfunktion', 'extremstelle', 'gleichung', 'rekursion', 'interpretieren'],
        grade=12, diff=4, mins=25)
T.context = ('Nach dem Ricker-Modell gilt für den zu erwartenden Bestand der Nachfolgegeneration $R(n) = a \\cdot n \\cdot e^{-b \\cdot n}$ ($n$ … Bestand der Elterngeneration, '
             'beides in tausend Lachsen). Für einen Fluss wurden $a = [[o.a]]$ und $b = [[o.b]]$ ermittelt. Eine Lachsgeneration umfasst vier Jahre.')
T.mc('a1', 'AN 1.3', 'Welche Lösung $n_0 > 0$ hat die Gleichung $R(n) = n$?', 'Durch $n$ dividieren, dann logarithmieren.', '$a \\cdot e^{-b n} = 1 \\Rightarrow n_0 = \\frac{\\ln a}{b} \\approx [[o.n0]]$')
T.mc('a2', 'FA 5.6', 'Wie ist $n_0$ im Kontext zu interpretieren?', 'Was passiert, wenn $R(n_0) = n_0$ ist?', '[[o.a2A]]')
T.mc('b1', 'AN 3.3', 'Welche Koordinaten hat der Extrempunkt $E = (n_E \\mid R(n_E))$ in Abhängigkeit von $a$ und $b$?', 'Produktregel: $R\'(n) = a e^{-b n}(1 - b n)$.',
     '$R\'(n) = 0 \\Rightarrow n_E = \\frac{1}{b}$, $R(n_E) = \\frac{a}{b \\cdot e}$; $R\'$ wechselt dort von $+$ auf $-$, also lokales Maximum.')
T.mc('b2', 'AN 3.3', 'Für welche Werte von $a$ ist $R(n_E)$ stets größer als $n_E$?', '$\\frac{a}{b e} > \\frac{1}{b}$ vereinfachen.', '$\\frac{a}{b e} > \\frac{1}{b} \\Leftrightarrow a > e$')
T.gap('c2', 'FA 5.3', 'Ausgehend vom beobachteten Bestand von [[o.s0T]] tausend Lachsen werden mit $R$ die Bestände der nächsten Generationen berechnet. '
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Für die zweite Generation erhält man rund **(1)** tausend Lachse, für die dritte rund **(2)** tausend Lachse.',
      'Jeweils den vorigen Wert in $R$ einsetzen.', '$R([[o.s0]]) \\approx [[o.s1]]$, $R([[o.s1]]) \\approx [[o.s2]]$, $R([[o.s2]]) \\approx [[o.s3]]$')
V = []
for (a, b), s0 in grid([(1.535, 0.000783), (1.8, 0.0009), (2.2, 0.0012), (1.6, 0.0007), (2.5, 0.0015), (1.4, 0.0005)], [1098, 900, 1200, 800, 1000, 650, 1500]):
    Rf = lambda n: a * n * math.exp(-b * n)
    n0 = math.log(a) / b
    s1 = Rf(s0); s2 = Rf(s1); s3 = Rf(s2)
    if len({round(s0), round(s1), round(s2), round(s3)}) < 4:
        continue
    V.append(dict(a=dm(a), b=dm(b), n0=dm(round(n0, 1)), s0=s0, s0T=th(s0), s1=dm(round(s1, 1)), s2=dm(round(s2, 1)), s3=dm(round(s3, 1)),
                  a1A=f'$n_0 \\approx {dm(round(n0, 1))}$', a1B=f'$n_0 \\approx {dm(round(1 / b, 1))}$', a1C=f'$n_0 \\approx {dm(round(a / b, 1))}$', a1D=f'$n_0 \\approx {dm(round(math.log(a) * b * 1e6, 1))}$',
                  a2A=f'Bei rund {th(round(n0))} tausend Lachsen in der Elterngeneration ist laut Modell auch die Nachfolgegeneration gleich groß (Gleichgewichtsbestand).',
                  a2B=f'Bei rund {th(round(n0))} tausend Lachsen ist der Bestand der Nachfolgegeneration maximal.',
                  a2C=f'Ab rund {th(round(n0))} tausend Lachsen stirbt die Population aus.',
                  a2D=f'Rund {th(round(n0))} tausend Lachse ist der größtmögliche Bestand im Fluss.',
                  b1A='$E = \\left(\\frac{1}{b} \\,\\middle|\\, \\frac{a}{b \\cdot e}\\right)$', b1B='$E = \\left(\\frac{1}{b} \\,\\middle|\\, \\frac{a}{e}\\right)$',
                  b1C='$E = \\left(b \\,\\middle|\\, a \\cdot b \\cdot e^{-b^2}\\right)$', b1D='$E = \\left(\\frac{\\ln a}{b} \\,\\middle|\\, \\frac{\\ln a}{b}\\right)$',
                  b2A='$a > e$', b2B='$a > 1$', b2C='$a > \\frac{1}{e}$', b2D='$a > b \\cdot e$',
                  c2g1a=th(round(s2)), c2g1b=th(round(s1)), c2g1c=th(round(s0 * a)),
                  c2g2a=th(round(s3)), c2g2b=th(round(s2 * a)) if round(s2 * a) != round(s3) else th(round(s3) + 37), c2g2c=th(round(Rf(s3)))))
T.write(V)

# ---------------------------------------------------------------- 4 Roulette
T = Alt('ahs-2018-PT2-2-04', 'roulette-martingale', 'Roulette (Martingale-System)', ['typ 2', 'binomialverteilung', 'erwartungswert', 'unabhaengigkeit', 'begruenden'],
        grade=12, diff=4, mins=20)
T.context = ('Beim Roulette wird eine der 37 Zahlen 0 bis 36 mit gleicher Wahrscheinlichkeit ausgewählt; die Spiele sind unabhängig. 18 Zahlen sind rot, 18 schwarz, die Null ist grün. '
             'Bei „Rot“ wird im Erfolgsfall der einfache Einsatz als Gewinn ausbezahlt (zusätzlich zum Einsatz). Beim Martingale-System verdoppelt man nach jedem verlorenen Spiel den Einsatz; '
             'sobald man gewinnt, endet die Serie mit dem Starteinsatz als Gewinn.')
T.mc('a1', 'WS 3.2', 'Wie groß ist die Wahrscheinlichkeit, dass die Kugel bei [[o.n]] Spielen mindestens [[o.k]]-mal auf eine bestimmte Zahl fällt?',
     '$X \\sim B([[o.n]]; \\frac{1}{37})$, Gegenwahrscheinlichkeit verwenden.', '$P(X \\ge [[o.k]]) = 1 - P(X \\le [[o.k1]]) \\approx [[o.pa]]$')
T.mc('a2', 'WS 2.2', 'Ein Spieler notiert 37 Spiele lang die gefallenen Zahlen und setzt danach auf die nicht gefallenen Zahlen. Kann er so seine Gewinnchancen erhöhen?',
     'Hängen die Spiele voneinander ab?', 'Nein: Die Spiele sind unabhängig, jede Zahl fällt in jedem Spiel mit Wahrscheinlichkeit $\\frac{1}{37}$.')
T.mc('b1', 'WS 2.2', 'Eine Spielerin setzt nach dem Martingale-System auf „Rot“ mit Starteinsatz € [[o.s]]; nach [[o.m]] verlorenen Spielen erlaubt der Höchsteinsatz keine Verdopplung mehr. '
     'Wie groß ist die Wahrscheinlichkeit, alle [[o.m]] Spiele zu verlieren?', 'Verlustwahrscheinlichkeit pro Spiel: $\\frac{19}{37}$.', '$q = \\left(\\frac{19}{37}\\right)^{[[o.m]]} \\approx [[o.q]]$')
T.mc('b2', 'WS 3.1', 'Welchen Erwartungswert hat der Gewinn der Spielerin pro Spielserie?', 'Gewinn € [[o.s]] mit Wahrscheinlichkeit $1 - q$, sonst Verlust aller Einsätze.',
     '$E = [[o.s]] \\cdot (1 - q) - [[o.L]] \\cdot q \\approx [[o.E]]$ – negativ, also ungünstig.')
V = []
for (n, k), s, m in grid([(80, 4), (80, 5), (100, 4), (60, 3), (120, 5), (50, 3), (90, 4)], [10, 5, 20], [8, 9, 10, 11]):
    p = 1 / 37
    pa = 1 - sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k))
    q = (19 / 37) ** m
    L = s * (2 ** m - 1)
    E = s * (1 - q) - L * q
    V.append(dict(n=n, k=k, k1=k - 1, pa=dm(round(pa, 4)), s=s, m=m, q=dm(round(q, 6)), L=L, E=dm(round(E, 3)),
                  a1A=f'rund {de(round(pa * 100, 2))} %', a1B=f'rund {de(round((1 - sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))) * 100, 2))} %',
                  a1C=f'rund {de(round(math.comb(n, k) * p ** k * (1 - p) ** (n - k) * 100, 2))} %', a1D=f'rund {de(round((1 - pa) * 100, 2))} %',
                  a2A='Nein, denn die Spiele sind unabhängig – jede Zahl hat in jedem Spiel die Wahrscheinlichkeit $\\frac{1}{37}$.',
                  a2B='Ja, denn nicht gefallene Zahlen müssen nach dem Gesetz der großen Zahlen bald fallen.',
                  a2C='Ja, denn die Wahrscheinlichkeit für eine nicht gefallene Zahl steigt mit jedem Spiel.',
                  a2D='Nein, denn die bereits gefallenen Zahlen fallen mit höherer Wahrscheinlichkeit erneut.',
                  b1A=f'rund {de(round(q * 100, 4))} %', b1B=f'rund {de(round(0.5 ** m * 100, 4))} %', b1C=f'rund {de(round((18 / 37) ** m * 100, 4))} %', b1D=f'rund {de(round(19 / 37 * 100 / m, 4))} %',
                  b2A=f'rund € {de(round(E, 2))}', b2B=f'rund € {de(round(s * (1 - q), 2))}', b2C=f'rund € {de(round(s * (1 - q) - s * 2 ** (m - 1) * q, 2))}',
                  b2D=f'rund € {de(round(s * 18 / 37 - s * 19 / 37, 2))}'))
T.write(V)
