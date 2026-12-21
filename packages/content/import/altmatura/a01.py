"""Altmatura AHS, Haupttermin 2026 – Teil 2 (Aufgaben 25–28)."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip

R = random.Random(2601)


def grid(*lists, n=80):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def r(x, d=2):
    return dm(round(x, d))


# ---------------------------------------------------------------- 25 Golf
T = Alt('ahs-2026-PT1-2-25', 'golf', 'Golf', ['typ 2', 'quadratische-funktion', 'ableitung', 'nullstelle', 'direkte-proportionalitaet', 'mittelwert'],
        grade=11, diff=2, mins=20)
T.context = ('Beim Golf ist der sogenannte Abschlag der erste Schlag auf einer Spielbahn. Modellhaft wird angenommen, dass der Golfball '
             'den Boden im Abschlagpunkt verlässt und die Spielbahn waagrecht ist.')
T.gap('a1', 'AN 3.3',
      'Die Flugbahn eines Golfballs wird durch die quadratische Funktion $h_1$ modelliert ($x$ … waagrechte Entfernung vom Abschlagpunkt in m, '
      '$h_1(x)$ … Flughöhe in m). Der Golfball erreicht an der Stelle $x = [[o.X]]$ die größte Flughöhe.\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. An der Stelle $x = [[o.s]]$ gilt **(1)** und an der Stelle $x = [[o.X]]$ gilt **(2)**.',
      'Links vom Hochpunkt steigt der Graph, rechts davon fällt er. Im Hochpunkt ist die Tangente waagrecht.',
      'Der Graph von $h_1$ ist eine nach unten offene Parabel mit Scheitel bei $x = [[o.X]]$. An der Stelle $x = [[o.s]]$ ist er [[o.mono]], '
      'also [[o.a1g1a]]. Im Hochpunkt gilt $h_1\'([[o.X]]) = 0$.')
T.mc('a2', 'FA 4.3',
     'Die Flugbahn eines anderen Golfballs wird durch $h_2(x) = -\\frac{1}{[[o.A]]} \\cdot x^3 + [[o.B]] \\cdot x$ modelliert '
     '($x$ und $h_2(x)$ in m). In welcher waagrechten Entfernung vom Abschlagpunkt trifft der Golfball auf dem Boden auf?',
     'Gesucht ist die positive Nullstelle von $h_2$.',
     '$h_2(x) = x \\cdot \\left(-\\frac{x^2}{[[o.A]]} + [[o.B]]\\right) = 0 \\Rightarrow x^2 = [[o.A]] \\cdot [[o.B]]$, also $x \\approx [[o.a2A]]$.',
     mist=[('B', 'Die Stelle der größten Flughöhe berechnet ($h_2\'(x) = 0$).', 'Beim Auftreffen ist die Höhe null – gesucht ist $h_2(x) = 0$.')])
T.mc('b1', 'FA 2.2',
     'Die Ballgeschwindigkeit ist direkt proportional zur Schlägerkopfgeschwindigkeit $v$ (beides in m/s). Bei einem Abschlag beträgt die '
     'Schlägerkopfgeschwindigkeit [[o.S]] m/s und die Ballgeschwindigkeit [[o.Bv]] m/s. Welche Funktionsgleichung beschreibt die Ballgeschwindigkeit $b(v)$?',
     'Direkt proportional heißt $b(v) = k \\cdot v$.',
     '$k = \\frac{[[o.Bv]]}{[[o.S]]}$, also $b(v) = \\frac{[[o.Bv]]}{[[o.S]]} \\cdot v$.')
T.mc('c1', 'WS 1.3',
     'Bei [[o.n]] Abschlägen hat John die mittlere Schlagweite $\\bar L$. Für die Schlagweite des nächsten Abschlags gilt $L_{[[o.n1]]} = \\bar L + d$ mit $d > 0$. '
     'Für das arithmetische Mittel $\\bar L_{\\text{neu}}$ aller [[o.n1]] Schlagweiten gilt $\\bar L_{\\text{neu}} = \\bar L + c \\cdot d$. Wie groß ist $c$?',
     'Die Summe der Schlagweiten wächst um $\\bar L + d$, geteilt wird durch eine Anzahl mehr.',
     '$\\bar L_{\\text{neu}} = \\frac{[[o.n]] \\cdot \\bar L + \\bar L + d}{[[o.n1]]} = \\bar L + \\frac{1}{[[o.n1]]} \\cdot d$')
V = []
for X, s, A, B, S, Bv, n in grid([80, 90, 100, 110, 120, 130, 140], [0.4, 0.5, 0.75, 1.25, 1.5], [100000, 120000, 140000, 160000, 180000],
                                   [0.25, 0.3, 0.3125, 0.35, 0.375, 0.4], [40, 42, 44, 45, 48, 50], [58, 60, 62, 65, 68, 70], [12, 15, 18, 20, 24, 25], n=200):
    sx = round(X * s)
    up = sx < X
    g = ["h_1'(" + str(sx) + ') > 0', "h_1'(" + str(sx) + ') < 0', "h_1'(" + str(sx) + ') = 0']
    if not up:
        g[0], g[1] = g[1], g[0]
    z = math.sqrt(A * B)
    from fractions import Fraction
    k = Fraction(Bv, S)
    V.append(dict(X=X, s=sx, mono='steigend' if up else 'fallend',
                  a1g1a=g[0], a1g1b=g[1], a1g1c=g[2],
                  a1g2a=f"h_1'({X}) = 0", a1g2b=f'h_1({X}) = 0', a1g2c=f"h_1''({X}) = 0",
                  A=A, B=dm(B), a2A=f'{de(round(z, 1))} m', a2B=f'{de(round(math.sqrt(A * B / 3), 1))} m',
                  a2C=f'{de(round(math.sqrt(2 * A * B), 1))} m', a2D=f'{de(round(A * B / 1000, 1))} m',
                  S=S, Bv=Bv,
                  b1A=f'$b(v) = \\frac{{{Bv}}}{{{S}}} \\cdot v$', b1B=f'$b(v) = \\frac{{{S}}}{{{Bv}}} \\cdot v$',
                  b1C=f'$b(v) = v + {Bv - S}$', b1D=f'$b(v) = {Bv} \\cdot v$',
                  n=n, n1=n + 1,
                  c1A=f'$\\frac{{1}}{{{n + 1}}}$', c1B=f'$\\frac{{1}}{{{n}}}$', c1C=f'$\\frac{{{n}}}{{{n + 1}}}$', c1D='$1$'))
for v in V:
    v['a1g1a'], v['a1g1b'], v['a1g1c'] = (f'${v[k]}$' for k in ('a1g1a', 'a1g1b', 'a1g1c'))
    v['a1g2a'], v['a1g2b'], v['a1g2c'] = (f'${v[k]}$' for k in ('a1g2a', 'a1g2b', 'a1g2c'))
T.write(V)

# ---------------------------------------------------------------- 26 Blobbing
T = Alt('ahs-2026-PT1-2-26', 'blobbing', 'Blobbing', ['typ 2', 'tiefenwinkel', 'quadratische-funktion', 'gleichungssystem', 'median', 'kennzahlen'],
        grade=11, diff=3, mins=25)
T.context = ('Blobbing ist eine Wassersportart: Eine Person (der Blobber) sitzt auf einem im Wasser treibenden Luftkissen. Eine weitere Person '
             '(der Jumper) springt von einem Sprungturm auf das Luftkissen und schleudert dadurch den Blobber in die Luft.\n\n'
             'Unmittelbar vor dem Absprung befindet sich der Jumper im Punkt $J = (0{,}5 \\mid [[o.Jy]])$ und der Blobber im Punkt '
             '$B = ([[o.Bx]] \\mid [[o.By]])$ (Koordinaten in m, $x$ … waagrechte Entfernung vom Sprungturm, $y$ … Höhe über der Wasseroberfläche).')
T.mc('a1', 'AG 4.1', 'Der Jumper sieht den Blobber unter dem Tiefenwinkel $\\alpha$. Wie groß ist $\\alpha$?',
     'Zeichnen Sie das rechtwinkelige Dreieck mit dem waagrechten Abstand und dem Höhenunterschied von $J$ und $B$.',
     '$\\tan(\\alpha) = \\frac{[[o.Jy]] - [[o.By]]}{[[o.Bx]] - 0{,}5}$, also $\\alpha \\approx [[o.a1A]]$.',
     mist=[('B', 'Gegen- und Ankathete vertauscht.', 'Der Tiefenwinkel wird zur Waagrechten gemessen: Gegenkathete ist der Höhenunterschied.')])
T.mc('a2', 'AG 2.5',
     'Die Flugbahn des Blobbers wird durch $h(x) = a x^2 + b x + c$ beschrieben. Die maximale Höhe beträgt [[o.p]] % der Absprunghöhe des Jumpers '
     'und wird in einer waagrechten Entfernung von $[[o.xs]]$ m vom Sprungturm erreicht. Der Blobber startet im Punkt $B$. '
     'Mit welchem Gleichungssystem können $a$, $b$ und $c$ berechnet werden?',
     'Drei Bedingungen: der Startpunkt, die Höhe im Hochpunkt und die waagrechte Tangente im Hochpunkt.',
     'I: $h([[o.Bx]]) = [[o.By]]$, II: $h([[o.xs]]) = [[o.H]]$ (= [[o.p]] % von $[[o.Jy]]$), III: $h\'([[o.xs]]) = 0$.')
T.mc('a3', 'AN 3.3', 'Gemäß diesem Modell gilt $h(x) = [[o.hx]]$. In welcher waagrechten Entfernung vom Sprungturm trifft der Blobber auf die Wasseroberfläche?',
     'Gesucht ist die Nullstelle von $h$ rechts vom Hochpunkt.',
     '$h(x) = 0$ liefert $x \\approx [[o.a3A]]$ (die zweite Nullstelle liegt links vom Startpunkt und ist nicht relevant).',
     mist=[('B', 'Die Stelle berechnet, an der der Blobber wieder auf Starthöhe ist.', 'Die Wasseroberfläche hat die Höhe 0, nicht die Starthöhe.')])
T.mc2('b1', 'WS 1.3',
      'Bei einem Wettbewerb werden die Höhen von 20 Blobbern auf Dezimeter genau gemessen. Die geringste Höhe beträgt [[o.mn]] m, die größte [[o.mx]] m. '
      'Genau [[o.k1]] Blobber erreichten höchstens 3 m, genau [[o.k2]] Blobber mehr als 3 m und höchstens 4,5 m. '
      'Kreuzen Sie die beiden auf jeden Fall zutreffenden Aussagen an.',
      'Ordnen Sie die 20 Werte der Größe nach: Wo liegen der 10. und der 11. Wert?',
      'Mehr als 4,5 m erreichten $20 - [[o.k1]] - [[o.k2]] = [[o.r]]$ Blobber. Da mindestens 11 Werte höchstens 4,5 m betragen, ist der Median höchstens 4,5 m. '
      'Die Spannweite beträgt [[o.sp]] m. Über den Modus lässt sich nichts sicher sagen.', nR=3, nF=4)
V = []
for Jy, Bx, By, p, dx in grid([7, 7.5, 8, 8.5, 9], [7, 7.5, 8, 8.5], [2, 2.2, 2.4, 2.6], [60, 65, 70], [2, 2.5, 3, 3.5], n=200):
    H = Jy * p / 100
    if H <= By + 1:
        continue
    xs = Bx + dx
    a = (By - H) / (Bx - xs) ** 2
    b, c = -2 * a * xs, a * xs * xs + H
    land = xs + math.sqrt(-H / a)
    al = math.degrees(math.atan((Jy - By) / (Bx - 0.5)))
    eq = lambda rows: '$\\begin{aligned}' + ' \\\\ '.join(rows) + '\\end{aligned}$'
    hB, hS = f'h({dm(Bx)}) = {dm(By)}', f'h({dm(xs)}) = {dm(round(H, 2))}'
    k1 = R.choice([5, 6, 7, 8])
    k2 = R.choice([v for v in range(8, 13) if 11 <= k1 + v <= 17])
    rr = 20 - k1 - k2
    mn, mx = R.choice([1.1, 1.2, 1.3, 1.5]), R.choice([7.2, 7.5, 7.9, 8.1])
    sp = round(mx - mn, 1)
    hx = f'{dm(round(a, 4))} \\cdot x^2 + {dm(round(b, 4))} \\cdot x {"-" if c < 0 else "+"} {dm(abs(round(c, 4)))}'
    V.append(dict(Jy=dm(Jy), Bx=dm(Bx), By=dm(By), p=p, xs=dm(xs), H=dm(round(H, 2)), hx=hx,
                  a1A=f'{de(round(al, 2))}°', a1B=f'{de(round(90 - al, 2))}°',
                  a1C=f'{de(round(math.degrees(math.atan(Jy / Bx)), 2))}°',
                  a1D=f'{de(round(math.degrees(math.atan((Jy - By) / Bx)), 2))}°',
                  a2A=eq([hB, hS, f"h'({dm(xs)}) = 0"]), a2B=eq([hB, hS, f"h'({dm(Bx)}) = 0"]),
                  a2C=eq([hB, f'h({dm(xs)}) = 0', f"h'({dm(xs)}) = 0"]), a2D=eq([f'h(0{{,}}5) = {dm(Jy)}', hS, f"h'({dm(xs)}) = 0"]),
                  a3A=f'{de(round(land, 2))} m', a3B=f'{de(round(2 * xs - Bx, 2))} m', a3C=f'{de(round(2 * xs, 2))} m',
                  a3D=f'{de(round(xs + math.sqrt(H), 2))} m',
                  mn=de(mn), mx=de(mx), k1=k1, k2=k2, r=rr, sp=de(sp),
                  b1R1=f'Die relative Häufigkeit der Höhen von mehr als 4,5 m beträgt {de(rr / 20)}.',
                  b1R2='Der Median der erreichten Höhen ist höchstens 4,5 m.',
                  b1R3=f'Die Spannweite der erreichten Höhen beträgt {de(sp)} m.',
                  b1F1='Der Median der erreichten Höhen ist größer als 4,5 m.',
                  b1F2='Der Modus der erreichten Höhen ist höchstens 3 m.',
                  b1F3=f'Die Spannweite der erreichten Höhen ist mindestens {de(mx + 1)} m.',
                  b1F4=f'Die relative Häufigkeit der Höhen von höchstens 3 m beträgt {de(k1 / (k1 + k2), 2) if k1 / (k1 + k2) != k1 / 20 else de(k1 / 10)}.'))
T.write(V)

# ---------------------------------------------------------------- 27 Freizeitpark (Teil c ist als srdp-typ2-freizeitpark vorhanden)
T = Alt('ahs-2026-PT1-2-27', 'freizeitpark-riesenrad', 'Freizeitpark – Riesenrad', ['typ 2', 'kreisbewegung', 'sinusfunktion', 'parameter', 'geschwindigkeit'],
        grade=11, diff=2, mins=12)
T.context = ('In einem Freizeitpark wird ein neues Riesenrad errichtet. Die Gondeln bewegen sich im Testbetrieb mit konstanter Geschwindigkeit $v$ '
             'entlang einer Kreisbahn mit einem Durchmesser von [[o.D]] m. Für eine volle Umdrehung benötigt eine Gondel [[o.T]] min.')
T.mc('a1', 'AG 2.1', 'Wie groß ist $v$ in km/h?', 'Weg einer Umdrehung = Kreisumfang; Zeit in Stunden umrechnen.',
     '$v = \\frac{[[o.D]] \\cdot \\pi \\text{ m}}{[[o.T]] \\text{ min}} = \\frac{[[o.D]] \\cdot \\pi / 1000 \\text{ km}}{[[o.T]] / 60 \\text{ h}} \\approx [[o.a1A]]$',
     mist=[('B', 'Mit dem Radius statt mit dem Durchmesser gerechnet.', 'Der Umfang ist $d \\cdot \\pi$ bzw. $2 r \\pi$.')])
T.gap('a2', 'FA 6.2',
      'Eine Gondel befindet sich zum Zeitpunkt $t = 0$ auf der Höhe des Mittelpunkts der Kreisbahn in der Aufwärtsbewegung. Ihre Höhe relativ zum Mittelpunkt wird durch '
      '$f(t) = a \\cdot \\sin(b \\cdot t)$ beschrieben ($t$ in min, $f(t)$ in m, $a, b > 0$).\n\nErgänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Es gilt $a =$ **(1)** und $b =$ **(2)**.',
      'Die Amplitude ist der Radius, die Periode ist die Umlaufzeit.',
      '$a = \\frac{[[o.D]]}{2} = [[o.r]]$ m. Periode $\\frac{2\\pi}{b} = [[o.T]]$ ergibt $b = \\frac{2\\pi}{[[o.T]]}$ rad/min.')
V = []
from fractions import Fraction
for D, T_ in grid(range(64, 132, 4), range(12, 31), n=200):
    v = D * math.pi / 1000 / (T_ / 60)
    fr = Fraction(2, T_)
    bt = (f'\\frac{{{fr.numerator}\\pi}}{{{fr.denominator}}}' if fr.numerator != 1 else f'\\frac{{\\pi}}{{{fr.denominator}}}')
    bw = Fraction(1, T_)
    bwt = f'\\frac{{\\pi}}{{{bw.denominator}}}'
    V.append(dict(D=D, T=T_, r=D // 2 if D % 2 == 0 else dm(D / 2),
                  a1A=f'{de(round(v, 3))} km/h', a1B=f'{de(round(v / 2, 3))} km/h', a1C=f'{de(round(D * math.pi / T_, 3))} km/h',
                  a1D=f'{de(round(D * math.pi / 1000 * T_ / 60, 3))} km/h',
                  a2g1a=f'${dm(D / 2)}$ m', a2g1b=f'${D}$ m', a2g1c=f'${dm(D / 4)}$ m',
                  a2g2a=f'${bt}$', a2g2b=f'${bwt}$', a2g2c=f'${T_}$'))
T.write(V)

# ---------------------------------------------------------------- 28 Pistazien
T = Alt('ahs-2026-PT1-2-28', 'pistazien', 'Pistazien', ['typ 2', 'kostenfunktion', 'gewinnmaximum', 'fixkosten', 'symmetrie', 'lineare-funktion'],
        grade=12, diff=3, mins=20)
T.context = ('Das Unternehmen Pistazienwunder füllt Pistazien in Packungen ab und verkauft sie. Alle produzierten Packungen werden verkauft.\n\n'
             '$K(x) = \\frac{x^3}{10^6} - \\frac{[[o.c]] \\cdot x^2}{10^4} + 1{,}5 \\cdot x + [[o.F]]$ … Kosten für $x$ Packungen in Euro\n\n'
             '$E(x) = p \\cdot x$ … Erlös in Euro, $p$ … Verkaufspreis in Euro pro Packung')
T.mc('a1', 'AN 3.3', 'Der maximale Gewinn wird beim Verkauf von [[o.X]] Packungen erzielt. Wie groß ist $p$?',
     'Im Gewinnmaximum gilt $G\'(x) = 0$, also $p = K\'(x)$.',
     '$G(x) = p x - K(x)$, $G\'([[o.X]]) = p - K\'([[o.X]]) = 0$. Mit $K\'(x) = \\frac{3x^2}{10^6} - \\frac{2 \\cdot [[o.c]] \\cdot x}{10^4} + 1{,}5$ folgt $p \\approx [[o.a1A]]$.',
     mist=[('B', 'Die Stückkosten $\\frac{K(x)}{x}$ berechnet.', 'Gesucht ist die Stelle, an der der Grenzgewinn null ist: $p = K\'(x)$.')])
T.mc2('a2', 'AN 1.3', 'Die Fixkosten werden gesenkt, alle anderen Bedingungen bleiben gleich. Lisa behauptet: „Der maximale Gewinn wird weiterhin beim Verkauf von '
      '[[o.X]] Packungen erzielt.“ Kreuzen Sie die beiden zutreffenden Begründungen an.',
      'Was passiert mit den Graphen von $K$ und $G$, wenn nur der konstante Summand kleiner wird?',
      'Die Fixkosten sind der konstante Summand von $K$. Ihre Änderung verschiebt die Graphen von $K$ und $G$ nur senkrecht; beim Ableiten fällt dieser Summand weg, '
      '$G\'$ bleibt unverändert.', nR=2, nF=4)
T.gap('b2', 'FA 2.3',
      'Das Firmenlogo hat die Form einer Pistazie und ist symmetrisch zur senkrechten Achse. Seine schrägen Seitenkanten werden durch '
      '$g_1(x) = k_1 \\cdot x + d_1$ mit $-[[o.u]] \\le x \\le -[[o.l]]$ und $g_2(x) = k_2 \\cdot x + d_2$ mit $[[o.l]] \\le x \\le [[o.u]]$ beschrieben.\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Es gilt **(1)** und **(2)**.',
      'Spiegeln an der $y$-Achse ändert das Vorzeichen der Steigung, aber nicht den Schnittpunkt mit der $y$-Achse.',
      'Bei Spiegelung an der $y$-Achse gilt $g_1(x) = g_2(-x)$, also $k_1 = -k_2$ und $d_1 = d_2$.')
V = []
for c, X, F, l, u in grid([10, 12, 15, 18, 20], range(1200, 2100, 100), [800, 1000, 1200, 1500], [2, 3], [5, 6, 7], n=200):
    p = 3 * X * X / 1e6 - 2 * c * X / 1e4 + 1.5
    if 6 * X / 1e6 - 2 * c / 1e4 <= 0:
        continue
    st = (X ** 3 / 1e6 - c * X * X / 1e4 + 1.5 * X + F) / X
    V.append(dict(c=c, X=X, F=F, l=l, u=u,
                  a1A=f'{de(round(p, 2))} €', a1B=f'{de(round(st, 2))} €', a1C=f'{de(round(3 * X * X / 1e6 - c * X / 1e4 + 1.5, 2))} €',
                  a1D=f'{de(round(3 * X * X / 1e6 - 2 * c * X / 1e4, 2))} €',
                  a2R1='Durch die Änderung der Fixkosten werden die Graphen von $K$ und $G$ nur in senkrechter Richtung verschoben.',
                  a2R2='Beim Ableiten der Gewinnfunktion fällt der Summand weg, der von den Fixkosten stammt.',
                  a2F1='Geringere Fixkosten verringern die Steigung der Kostenfunktion an jeder Stelle.',
                  a2F2='Bei geringeren Fixkosten steigt der Verkaufspreis $p$, deshalb bleibt die Menge gleich.',
                  a2F3='Das Gewinnmaximum liegt immer an der Wendestelle der Kostenfunktion.',
                  a2F4='Die Fixkosten beeinflussen nur den Erlös, nicht den Gewinn.',
                  b2g1a='$k_1 = -k_2$', b2g1b='$k_1 = k_2$', b2g1c='$k_1 = -\\frac{1}{k_2}$',
                  b2g2a='$d_1 = d_2$', b2g2b='$d_1 = -d_2$', b2g2c='$d_1 = -\\frac{1}{d_2}$'))
T.write(V)
