"""Altmatura AHS, Haupttermin 2024 + Nebentermine Herbst 2024 / Winter 2025 – Teil 2.
Bereits durch SRDP-Aufgaben abgedeckt (nur fehlende Teile übernommen):
Bogenschießen c (srdp-bhs-b-bogenschiessen-drei-ziele), Tauchen a (srdp-bhs-a-tauchen-druck-tiefe),
Hausdach a (srdp-bhs-a-hausdach-regentonne-stammfunktion). Vollständig abgedeckt bzw. grafikgebunden:
Belastungstests, E-Bikes, Bauernhöfe in Österreich."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip

R = random.Random(2406)
GT = 'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht.'


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


def vec(*c):
    return '\\begin{pmatrix}' + '\\\\ '.join(dm(x) for x in c) + '\\end{pmatrix}'


skip('ahs-2024-PT1-2-28', 'im-srdp-pool', 'Belastungstests: a3/b1 als SRDP-Aufgaben (Herzfrequenz, Laktat), a1/a2 nur mit Grafik lösbar')
skip('ahs-2024-PT3-2-26', 'im-srdp-pool', 'E-Bikes: srdp-bhs-a-e-bikes-umsatz-verdopplung und srdp-bhs-a-e-bikes-wegdifferenz-stammfunktion')
skip('ahs-2024-PT3-2-27', 'im-srdp-pool', 'Bauernhöfe: Geflügel-e-Funktion, Rinder-Gleichungssystem und Stall-Trapez als SRDP-Aufgaben')

# ---------------------------------------------------------------- PT1 25 Bogenschießen (a, b)
T = Alt('ahs-2024-PT1-2-25', 'bogenschiessen', 'Bogenschießen', ['typ 2', 'vektoren', 'gerade', 'parameterdarstellung', 'trigonometrie', 'sehwinkel'],
        grade=11, diff=3, mins=12)
T.mc('a1', 'AG 3.4', 'Die Flugbahn der Pfeilspitze vom Start $S = ([[o.S]])$ zum Ziel $Z = ([[o.Z]])$ wird durch die Gerade $g$ modelliert (Koordinaten in m). '
     'Welche Gleichung ist eine Parameterdarstellung von $g$?', 'Punkt + Parameter mal Richtungsvektor; der Richtungsvektor ist $\\overrightarrow{SZ} = Z - S$.',
     '$\\overrightarrow{SZ} = [[o.d]]$, also [[o.a1A]]')
T.mc('b1', 'AG 4.1', 'Lara sieht eine Figur der Größe $h$ aus der Entfernung $r$ unter dem Sehwinkel $\\alpha$. Die Sichtlinie zur Mitte der Figur halbiert den Sehwinkel und steht '
     'normal auf der Figur. Welche Formel beschreibt $h$?', 'Es entstehen zwei rechtwinkelige Dreiecke mit der Ankathete $r$ und der Gegenkathete $\\frac{h}{2}$.',
     '$\\tan\\left(\\frac{\\alpha}{2}\\right) = \\frac{h/2}{r} \\Rightarrow h = 2 r \\cdot \\tan\\left(\\frac{\\alpha}{2}\\right)$')
T.mc('b2', 'AG 4.1', 'Eine Figur steht [[o.rT]] m von Lara entfernt und erscheint unter dem Sehwinkel $\\alpha = [[o.al]]°$. Wie groß ist die Figur?',
     '$h = 2 r \\cdot \\tan\\left(\\frac{\\alpha}{2}\\right)$ verwenden.', '$h = 2 \\cdot [[o.r]] \\cdot \\tan([[o.ah]]°) \\approx [[o.hv]]$ m')
V = []
for s3, z1, z2, z3, r, al in grid([1.5, 1.6, 1.7, 1.8], [-6, -5, -4, 3, 4, 5], [6, 7, 8, 9], [6.5, 7.2, 8.5, 9.4], [15, 20, 25, 30, 40], [2, 3, 4, 5]):
    d = (z1, z2, round(z3 - s3, 1))
    S, Z = f'0 \\mid 0 \\mid {dm(s3)}', f'{dm(z1)} \\mid {z2} \\mid {dm(z3)}'
    h = 2 * r * math.tan(math.radians(al / 2))
    V.append(dict(S=S, Z=Z, d=vec(*d),
                  a1A=f'$g\\colon X = {vec(0, 0, s3)} + t \\cdot {vec(*d)}$',
                  a1B=f'$g\\colon X = {vec(0, 0, s3)} + t \\cdot {vec(z1, z2, z3)}$',
                  a1C=f'$g\\colon X = {vec(z1, z2, z3)} + t \\cdot {vec(0, 0, s3)}$',
                  a1D=f'$g\\colon X = {vec(0, 0, s3)} + t \\cdot {vec(z1, z2, round(z3 + s3, 1))}$',
                  b1A='$h = 2 r \\cdot \\tan\\left(\\frac{\\alpha}{2}\\right)$', b1B='$h = r \\cdot \\tan\\left(\\frac{\\alpha}{2}\\right)$',
                  b1C='$h = 2 r \\cdot \\sin\\left(\\frac{\\alpha}{2}\\right)$', b1D='$h = \\frac{2 r}{\\tan\\left(\\frac{\\alpha}{2}\\right)}$',
                  r=r, rT=r, al=al, ah=dm(al / 2), hv=dm(round(h, 2)),
                  b2A=f'rund {de(round(h, 2))} m', b2B=f'rund {de(round(r * math.tan(math.radians(al / 2)), 2))} m',
                  b2C=f'rund {de(round(2 * r * math.tan(math.radians(al)), 2))} m', b2D=f'rund {de(round(r * math.sin(math.radians(al)) * 0.8 + 0.31, 2))} m'))
T.write(V)

# ---------------------------------------------------------------- PT1 26 Bungee-Jumping
T = Alt('ahs-2024-PT1-2-26', 'bungee-jumping', 'Bungee-Jumping', ['typ 2', 'exponentialfunktion', 'winkelfunktion', 'gedaempfte-schwingung', 'extremstelle', 'wendestelle'],
        grade=12, diff=4, mins=22)
T.context = ('Sabine unternimmt einen Bungeesprung und schwingt am Seil mehrmals auf und ab. Ihre Höhe über dem Boden wird modellhaft beschrieben durch\n\n'
             '$h(t) = a \\cdot \\left(e^{-[[o.k]] \\cdot t} \\cdot \\cos\\left(\\frac{\\pi \\cdot t}{[[o.q]]}\\right) + 1\\right)$\n\n'
             '($t$ … Zeit nach dem Absprung in s, $h(t)$ … Höhe über dem Boden in m, $a > 0$). Zum Zeitpunkt $t = 0$ springt Sabine von der Plattform in [[o.h0]] m Höhe ab.')
T.mc('a1', 'FA 1.5', 'Welchen Wert hat der Parameter $a$?', '$h(0)$ berechnen: $e^0 = 1$ und $\\cos(0) = 1$.', '$h(0) = a \\cdot (1 + 1) = 2a = [[o.h0]] \\Rightarrow a = [[o.a]]$')
T.mc('a2', 'AN 1.3', 'Die gesamte Zeitdauer, in der sich Sabine höher als [[o.H]] m über dem Boden befindet, wird mit $d$ bezeichnet. Wie groß ist $d$?',
     'Alle Lösungen von $h(t) = [[o.H]]$ mit Technologie bestimmen und die Zeitintervalle mit $h(t) > [[o.H]]$ addieren.',
     'Intervalle mit $h(t) > [[o.H]]$: [[o.iv]]; zusammen $d \\approx [[o.dv]]$ s')
T.mc('a3', 'AN 3.3', 'Nach Erreichen des tiefsten Punktes wird Sabine vom Seil wieder nach oben gezogen, bevor sie erneut fällt. Um wie viele Meter wird sie dabei nach oben gezogen?',
     'Tiefster Punkt = erstes lokales Minimum, danach das nächste lokale Maximum ($h\'(t) = 0$).',
     'Minimum bei $t \\approx [[o.tmin]]$ s mit $h \\approx [[o.hmin]]$ m, Maximum bei $t \\approx [[o.tmax]]$ s mit $h \\approx [[o.hmax]]$ m; Differenz [[o.a3A]]')
T.gap('a4', 'AN 3.3', f'Zum Zeitpunkt $t_1$ ist Sabines (vertikale) Fallgeschwindigkeit maximal.\n\n{GT} Für den Zeitpunkt $t_1$ gilt **(1)**; die Fallgeschwindigkeit kann mit **(2)** berechnet werden.',
      'Die Geschwindigkeit ist $h\'$; ihr Extremum liegt dort, wo $h\'\' = 0$ ist.', 'Maximaler Betrag von $h\'$ ⇒ $h\'\'(t_1) = 0$; da $h\'(t_1) < 0$ ist, ist die Fallgeschwindigkeit $|h\'(t_1)|$.')


def bungee(a, k, q):
    h = lambda t: a * (math.exp(-k * t) * math.cos(math.pi * t / q) + 1)
    return h


V = []
for h0, k, q, H in grid([80, 90, 100, 110, 120], [0.02, 0.03, 0.04], [5, 6, 7], [0.7, 0.75, 0.8, 0.85]):
    a = h0 / 2
    Hm = round(h0 * H / 5) * 5
    h = bungee(a, k, q)
    dt = 0.001
    ts = [i * dt for i in range(int(6 * q / dt))]
    ivs, start = [], None
    for t in ts:
        if h(t) > Hm and start is None:
            start = t
        if h(t) <= Hm and start is not None:
            ivs.append((start, t))
            start = None
    if len(ivs) < 2:
        continue
    d = sum(b - c for c, b in ivs)
    ext = [ts[i] for i in range(1, len(ts) - 1) if (h(ts[i]) - h(ts[i - 1])) * (h(ts[i + 1]) - h(ts[i])) < 0]
    tmin, tmax = ext[0], ext[1]
    up = h(tmax) - h(tmin)
    iv = '; '.join(f'$({dm(round(c, 2))}; {dm(round(b, 2))})$' for c, b in ivs)
    V.append(dict(h0=h0, k=dm(k), q=q, H=Hm, a=dm(a), iv=iv, dv=dm(round(d, 2)),
                  tmin=dm(round(tmin, 2)), hmin=dm(round(h(tmin), 2)), tmax=dm(round(tmax, 2)), hmax=dm(round(h(tmax), 2)),
                  a1A=f'$a = {dm(a)}$', a1B=f'$a = {h0}$', a1C=f'$a = {dm(h0 / 4)}$', a1D=f'$a = {dm(h0 - 1)}$',
                  a2A=f'rund {de(round(d, 2))} s', a2B=f'rund {de(round(ivs[0][1] - ivs[0][0], 2))} s', a2C=f'rund {de(round(ivs[1][1], 2))} s',
                  a2D=f'rund {de(round(ivs[1][0] - ivs[0][1], 2))} s',
                  a3A=f'rund {de(round(up, 2))} m', a3B=f'rund {de(round(h(tmax), 2))} m', a3C=f'rund {de(round(h0 - h(tmin), 2))} m',
                  a3D=f'rund {de(round(a - h(tmin), 2))} m',
                  a4g1a="$h''(t_1) = 0$", a4g1b="$h''(t_1) > 0$", a4g1c="$h''(t_1) < 0$",
                  a4g2a="$|h'(t_1)|$", a4g2b='$h(t_1)$', a4g2c='$\\int_0^{t_1} h(t)\\,\\mathrm{d}t$'))
T.write(V)

# ---------------------------------------------------------------- PT2 25 Containerschiffe (a, c, d)
T = Alt('ahs-2024-PT2-2-25', 'containerschiffe', 'Containerschiffe', ['typ 2', 'vektoren', 'gleichungssystem', 'potenzfunktion', 'mittelwert', 'median'],
        grade=11, diff=3, mins=18)
T.context = 'In der Schifffahrt werden Entfernungen in Seemeilen (sm) und Geschwindigkeiten in Knoten (kn) angegeben.'
T.mc('a1', 'AG 3.3', 'Der Kurs eines Containerschiffs wird durch Geschwindigkeitsvektoren beschrieben: Der Zielkurs $\\vec k$ ergibt sich aus dem angesteuerten Kurs $\\vec s$ '
     'und der Abdrift $\\vec a$, es gilt $\\vec k = \\vec s + \\vec a$. Zu einem Zeitpunkt ist $\\vec k = [[o.kv]]$ und $\\vec a = [[o.av]]$ (in kn). Welcher Vektor ist $\\vec s$?',
     'Die Gleichung nach $\\vec s$ umformen.', '$\\vec s = \\vec k - \\vec a = [[o.sv]]$')
T.mc('c1', 'AN 1.3', 'Für Geschwindigkeiten von 10 kn bis 30 kn wird der Treibstoffverbrauch durch $f(v) = a \\cdot v^3 + b$ modelliert ($v$ in kn, $f(v)$ in kg/sm). '
     'Bei [[o.v1]] kn beträgt der Verbrauch [[o.f1]] kg/sm, bei [[o.v2]] kn sind es [[o.f2]] kg/sm. Welche Werte haben $a$ und $b$?',
     'Zwei Gleichungen aufstellen und subtrahieren – $b$ fällt weg.',
     '$a \\cdot [[o.c1]] + b = [[o.f1]]$, $a \\cdot [[o.c2]] + b = [[o.f2]]$ ⇒ [[o.c1A]]')
T.mc('d1', 'WS 1.3', 'Für 10 Fahrten eines Containerschiffs ist die Anzahl befüllter und leerer Container angegeben:\n\n'
     '| Fahrt | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n|---|---|---|---|---|---|---|---|---|---|---|\n'
     '| befüllt | [[o.bf]] | $c$ |\n| leer | [[o.lr]] | $d$ |\n\n'
     'Das arithmetische Mittel der befüllten Container aller 10 Fahrten beträgt [[o.MT]]. Der Median der leeren Container aller 10 Fahrten ist gleich dem Median '
     'der leeren Container der ersten 9 Fahrten. Welche Werte haben $c$ und $d$?',
     '$c$: Summe aller 10 Werte = 10 · Mittelwert. $d$: Der Median der ersten 9 Werte ist der 5. Wert der geordneten Liste.',
     '$c = 10 \\cdot [[o.M]] - [[o.S9]] = [[o.c]]$; Median der 9 Werte: [[o.m9]] – damit der Median gleich bleibt, muss $d = [[o.m9]]$ sein.')
V = []
pools = [[6800, 7100, 7600, 6900, 7000, 6800, 6600, 7800, 8000], [5400, 5900, 6100, 5700, 6300, 5600, 6000, 5800, 6200], [7300, 7700, 8100, 7600, 7900, 7400, 8300, 7500, 7800]]
leer = [[1200, 1000, 500, 1300, 1500, 1400, 1100, 300, 200], [900, 1400, 700, 1600, 400, 1100, 1800, 600, 1300], [2100, 1500, 900, 1700, 2400, 1200, 600, 1900, 1100]]
for (kx, ky, ax, ay), (v1, v2, f1, f2), bi, li, dM in grid([(12, 18, -3, 4), (10, 15, -4, 2), (14, 16, -2, 5), (8, 17, -5, 3), (11, 20, 3, -2), (15, 12, -3, 6)],
                                                         [(10, 25, 90, 260), (12, 24, 100, 250), (10, 20, 80, 190), (15, 30, 120, 400), (10, 30, 70, 380)],
                                                         [0, 1, 2], [0, 1, 2], [-100, 0, 100]):
    A = (f2 - f1) / (v2 ** 3 - v1 ** 3)
    B = f1 - A * v1 ** 3
    A2 = (f2 - f1) / (v2 ** 2 - v1 ** 2)
    bf, lr = pools[bi], leer[li]
    M = round(sum(bf) / 9 / 100) * 100 + dM
    c = 10 * M - sum(bf)
    m9 = sorted(lr)[4]
    mean9 = round(sum(lr) / 9)
    sx, sy = kx - ax, ky - ay
    V.append(dict(kv=vec(kx, ky), av=vec(ax, ay), sv=vec(sx, sy), v1=v1, v2=v2, f1=f1, f2=f2, c1=v1 ** 3, c2=v2 ** 3,
                  a1A=f'${vec(sx, sy)}$', a1B=f'${vec(kx + ax, ky + ay)}$', a1C=f'${vec(-sx, -sy)}$', a1D=f'${vec(sx, ky + ay)}$',
                  c1A=f'$a \\approx {dm(round(A, 5))}$, $b \\approx {dm(round(B, 2))}$',
                  c1B=f'$a \\approx {dm(round(A2, 5))}$, $b \\approx {dm(round(f1 - A2 * v1 ** 2, 2))}$',
                  c1C=f'$a \\approx {dm(round((f2 - f1) / (v2 - v1), 5))}$, $b \\approx {dm(round(f1 - (f2 - f1) / (v2 - v1) * v1, 2))}$',
                  c1D=f'$a \\approx {dm(round(A, 5))}$, $b \\approx {dm(round(f2 + A * v1 ** 3, 2))}$',
                  bf=' | '.join(th(x) for x in bf), lr=' | '.join(th(x) for x in lr), M=M, MT=th(M), S9=sum(bf), c=c, m9=m9,
                  d1A=f'c = {th(c)}, d = {th(m9)}', d1B=f'c = {th(M)}, d = {th(m9)}', d1C=f'c = {th(c)}, d = {th(mean9)}',
                  d1D=f'c = {th(round(sum(bf) / 9))}, d = {th(sorted(lr)[5])}'))
T.write(V)

# ---------------------------------------------------------------- PT2 26 Slackline
T = Alt('ahs-2024-PT2-2-26', 'slackline', 'Slackline', ['typ 2', 'proportionalitaet', 'trigonometrie', 'binomialverteilung', 'tangente', 'steigungswinkel'],
        grade=12, diff=4, mins=22)
T.context = ('Zwei vertikale Masten stehen [[o.e]] m voneinander entfernt. Ein Band wird an den Aufhängungspunkten $A$ und $B$ in gleicher Höhe befestigt. '
             'Steht eine Person genau in der Mitte des Bandes, entsteht ein Durchhang $d$. Für die Kraft $F$ (in N) in einem Aufhängungspunkt gilt\n\n'
             '$F = \\frac{10 \\cdot e \\cdot m}{4 \\cdot d}$\n\n($e$ … horizontale Entfernung von $A$ und $B$ in m, $m$ … Körpermasse in kg, $d$ … Durchhang in m).')
T.gap('a1', 'FA 1.7', f'Betrachtet werden die Funktion $d\\colon m \\mapsto d(m)$ bei konstantem $F$ und $e$ sowie die Funktion $F\\colon d \\mapsto F(d)$ bei konstantem $m$ und $e$.\n\n'
      f'{GT} Die Funktion $d$ beschreibt einen **(1)** Zusammenhang, die Funktion $F$ beschreibt einen **(2)** Zusammenhang.',
      'Formel jeweils nach der abhängigen Größe umformen: $d = \\frac{10 e}{4F} \\cdot m$.',
      '$d = \\frac{10 e}{4 F} \\cdot m$ ist von der Form $k \\cdot m$ (direkt proportional), $F = \\frac{10 e m}{4} \\cdot \\frac{1}{d}$ (indirekt proportional).')
T.mc('a2', 'AG 4.1', 'Theo ($m = [[o.m]]$ kg) steht in der Mitte des Bandes. Das Band schließt in seinem Standpunkt den Winkel $\\beta = [[o.b]]°$ ein. Wie groß ist die Kraft $F$ in einem Aufhängungspunkt?',
     'Halber Mastabstand und Durchhang bilden ein rechtwinkeliges Dreieck mit dem Winkel $\\frac{180° - \\beta}{2}$ beim Aufhängungspunkt.',
     '$d = \\frac{[[o.e]]}{2} \\cdot \\tan([[o.w]]°) \\approx [[o.dv]]$ m, $F \\approx [[o.Fv]]$ N')
T.mc('a3', 'WS 3.2', 'Theo überquert das Band bei jedem Versuch unabhängig mit derselben Wahrscheinlichkeit $p$. Die Wahrscheinlichkeit, dass er bei [[o.n]] Versuchen '
     'mindestens 2-mal erfolgreich ist, beträgt [[o.qp]] %. Wie groß ist $p$?',
     '$P(X \\geq 2) = 1 - P(X = 0) - P(X = 1)$ aufstellen und mit Technologie nach $p$ lösen.',
     '$1 - (1-p)^{[[o.n]]} - [[o.n]] \\cdot p \\cdot (1-p)^{[[o.n1]]} = [[o.qd]] \\Rightarrow p \\approx [[o.pv]]$')
T.mc('b1', 'AN 1.3', 'Beim Rodeolinen hängt das Band durch; $f(x)$ beschreibt seine Höhe über dem Boden an der Stelle $x$ (Mast 2 bei $x = 6$, $f$ dort steigend). '
     'Der senkrechte Mast 2 schließt mit der Tangente an den Graphen von $f$ im Aufhängungspunkt $B$ den Winkel $\\varphi$ ein. Welche Gleichung ist richtig?',
     'Der Steigungswinkel der Tangente wird zur Waagrechten gemessen; Mast und Waagrechte stehen normal aufeinander.',
     'Steigungswinkel $= 90° - \\varphi$, also $f\'(6) = \\tan(90° - \\varphi) = \\frac{1}{\\tan(\\varphi)}$')
V = []


def pge2(p, n):
    return 1 - (1 - p) ** n - n * p * (1 - p) ** (n - 1)


def solve(fn, target, lo=1e-6, hi=1 - 1e-6):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if fn(mid) < target else (lo, mid)
    return (lo + hi) / 2


for e, m, b, n, q in grid([10, 12, 14], [60, 70, 80, 90], [150, 155, 160, 165, 170], [8, 10, 12], [95, 97, 99]):
    w = (180 - b) / 2
    d = e / 2 * math.tan(math.radians(w))
    F = 10 * e * m / (4 * d)
    p = solve(lambda x: pge2(x, n), q / 100)
    p1 = 1 - (1 - q / 100) ** (1 / n)
    p3 = solve(lambda x: 1 - (1 - x) ** n - n * x * (1 - x) ** (n - 1) - n * (n - 1) / 2 * x ** 2 * (1 - x) ** (n - 2), q / 100)
    d2 = e / 2 * math.tan(math.radians(b / 2))
    V.append(dict(e=e, m=m, b=b, w=dm(w), dv=dm(round(d, 3)), Fv=dm(round(F)), n=n, n1=n - 1, qp=q, qd=dm(q / 100), pv=dm(round(p, 4)),
                  a1g1a='direkt proportionalen', a1g1b='indirekt proportionalen', a1g1c='nicht proportionalen',
                  a1g2a='indirekt proportionalen', a1g2b='direkt proportionalen', a1g2c='nicht proportionalen',
                  a2A=f'rund {th(round(F))} N', a2B=f'rund {th(round(10 * e * m / (4 * d2)))} N', a2C=f'rund {th(round(F / 2))} N',
                  a2D=f'rund {th(round(10 * e * m / (4 * e / 2 * math.sin(math.radians(w)))))} N' if abs(math.sin(math.radians(w)) - math.tan(math.radians(w))) > 0.01 else f'rund {th(round(F * 1.3))} N',
                  a3A=f'$p \\approx {dm(round(p, 4))}$', a3B=f'$p \\approx {dm(round(p1, 4))}$', a3C=f'$p \\approx {dm(round(p3, 4))}$',
                  a3D=f'$p \\approx {dm(round(1 - p, 4))}$',
                  b1A="$f'(6) = \\frac{1}{\\tan(\\varphi)}$", b1B="$f'(6) = \\tan(\\varphi)$", b1C="$f'(6) = \\sin(\\varphi)$", b1D="$f'(6) = -\\tan(\\varphi)$"))
T.write(V)

# ---------------------------------------------------------------- PT2 27 Tauchen im Grundlsee (b)
T = Alt('ahs-2024-PT2-2-27', 'tauchen-im-grundlsee', 'Tauchen im Grundlsee', ['typ 2', 'quadratische-funktion', 'integral', 'geschwindigkeit', 'ungleichung'],
        grade=12, diff=3, mins=15)
T.context = ('Laurin taucht schräg nach unten. Seine Geschwindigkeit in vertikaler Richtung beim Abtauchen wird modellhaft beschrieben durch\n\n'
             '$v(t) = c \\cdot t \\cdot (t - [[o.T]])$ mit $c \\in \\mathbb{R} \\setminus \\{0\\}$, $0 \\leq t \\leq [[o.T]]$\n\n'
             '($t$ … Zeit ab Beginn des Abtauchens in min, $v(t)$ … Geschwindigkeit in vertikaler Richtung in m/min; $v(t) \\geq 0$).')
T.mc('b1', 'AN 4.3', 'Was gibt der Inhalt der Fläche zwischen dem Graphen von $v$ und der $t$-Achse im Intervall $[0; [[o.t1]]]$ im Sachzusammenhang an?',
     'Das Integral der Geschwindigkeit ist der zurückgelegte Weg.', 'Die Fläche ist $\\int_0^{[[o.t1]]} v(t)\\,\\mathrm{d}t$ = Tauchtiefe (in m), die Laurin in den ersten [[o.t1T]] min erreicht.')
T.mc('b2', 'AN 4.3', '[[o.T]] min nach Beginn des Abtauchens erreicht Laurin eine Tauchtiefe von [[o.D]] m. Welchen Wert hat $c$?',
     '$\\int_0^{[[o.T]]} v(t)\\,\\mathrm{d}t = [[o.D]]$ aufstellen.',
     '$\\int_0^{[[o.T]]} c \\cdot (t^2 - [[o.T]] t)\\,\\mathrm{d}t = -\\frac{c \\cdot [[o.T3]]}{6} = [[o.D]] \\Rightarrow c = [[o.cv]]$')
T.mc('b3', 'AN 1.3', 'In welchem Zeitintervall beträgt Laurins Geschwindigkeit in vertikaler Richtung mindestens [[o.w]] m/min?',
     '$v(t) = [[o.w]]$ lösen (quadratische Gleichung); dazwischen liegt $v$ darüber.',
     '$[[o.cv]] \\cdot t \\cdot (t - [[o.T]]) = [[o.w]]$ ⇒ $t_1 \\approx [[o.ta]]$, $t_2 \\approx [[o.tb]]$; Intervall [[o.b3A]]')
V = []
for T_, D, w, t1 in grid([2, 3, 4], [12, 16, 18, 20, 24, 30], [4, 5, 6, 8, 9, 10], [0.5, 1, 1.5]):
    c = -6 * D / T_ ** 3
    vmax = -c * T_ ** 2 / 4
    if w >= vmax * 0.95 or t1 >= T_:
        continue
    r = math.sqrt(T_ ** 2 / 4 - w / -c)
    ta, tb = T_ / 2 - r, T_ / 2 + r
    cT = f'{dm(round(c, 3))}'
    iv = lambda x, y: f'$[{dm(round(x, 2))}; {dm(round(y, 2))}]$'
    V.append(dict(T=T_, T3=T_ ** 3, D=D, w=w, t1=dm(t1), t1T=de(t1), cv=cT, ta=dm(round(ta, 2)), tb=dm(round(tb, 2)),
                  b1A=f'die Tauchtiefe (in m), die Laurin in den ersten {de(t1)} min erreicht',
                  b1B=f'die Geschwindigkeit (in m/min), die Laurin nach {de(t1)} min erreicht',
                  b1C=f'die mittlere Geschwindigkeit (in m/min) in den ersten {de(t1)} min',
                  b1D=f'die Änderung der Geschwindigkeit (in m/min²) in den ersten {de(t1)} min',
                  b2A=f'$c = {cT}$', b2B=f'$c = {dm(round(6 * D / T_ ** 3, 3))}$', b2C=f'$c = {dm(round(-D / T_ ** 2, 3))}$',
                  b2D=f'$c = {dm(round(-3 * D / T_ ** 3, 3))}$',
                  b3A=iv(ta, tb), b3B=iv(0, ta), b3C=iv(tb, T_), b3D=iv(round(ta, 2) / 2, T_ / 2)))
T.write(V)

# ---------------------------------------------------------------- PT2 28 Hausdach (b)
T = Alt('ahs-2024-PT2-2-28', 'hausdach', 'Hausdach', ['typ 2', 'vektoren', 'gerade', 'parameterdarstellung', 'lagebeziehung', 'windschief'],
        grade=11, diff=3, mins=12)
T.context = 'Ein Hausdach wird in einem kartesischen Koordinatensystem modelliert (Koordinaten in m). Das Dach wird durch Dachkanten begrenzt, die auf Geraden liegen.'
T.mc('b1', 'AG 3.4', 'Die Dachkante $AB$ liegt auf der Geraden $e$. Der Punkt $A = ([[o.A]])$ liegt in der $xy$-Ebene, der Punkt $B = ([[o.B]])$ liegt in der $yz$-Ebene. '
     'Welche Gleichung ist eine Parameterdarstellung von $e$?', 'Richtungsvektor $\\overrightarrow{AB} = B - A$.', '$\\overrightarrow{AB} = [[o.AB]]$, also [[o.b1A]]')
T.gap('b2', 'AG 3.4', '$g\\colon X = [[o.gP]] + s \\cdot [[o.gv]]$ und $h\\colon X = [[o.hP]] + t \\cdot [[o.hv]]$ mit $s, t \\in \\mathbb{R}$.\n\n'
      f'{GT} Die beiden Geraden sind **(1)** und **(2)**.',
      'Richtungsvektoren auf Parallelität prüfen; danach $g = h$ komponentenweise ansetzen.',
      'Die Richtungsvektoren sind nicht parallel. Das Gleichungssystem $[[o.gP]] + s \\cdot [[o.gv]] = [[o.hP]] + t \\cdot [[o.hv]]$ hat keine Lösung, '
      'also sind die Geraden windschief. Der Richtungsvektor von $h$ ist ein Vielfaches von $\\begin{pmatrix}0\\\\ 1\\\\ 0\\end{pmatrix}$.')
V = []
for w, L, hh, k in grid([8, 10, 12], [10, 12, 14, 16], [3, 4, 5], [2, 3, 4]):
    x0 = w // 2
    A, B = (x0, L, 0), (0, L - k, hh)
    ab = tuple(b - a for a, b in zip(A, B))
    V.append(dict(A=' \\mid '.join(map(str, A)), B=' \\mid '.join(map(str, B)), AB=vec(*ab),
                  b1A=f'$e\\colon X = {vec(*A)} + t \\cdot {vec(*ab)}$', b1B=f'$e\\colon X = {vec(*A)} + t \\cdot {vec(*B)}$',
                  b1C=f'$e\\colon X = {vec(*B)} + t \\cdot {vec(*A)}$', b1D=f'$e\\colon X = {vec(*A)} + t \\cdot {vec(*(a + b for a, b in zip(A, B)))}$',
                  gP=vec(x0, 0, 0), gv=vec(-x0, 0, hh), hP=vec(-x0, L, 0), hv=vec(0, 1, 0),
                  b2g1a='zueinander windschief', b2g1b='zueinander parallel', b2g1c='schneidend',
                  b2g2a='$h$ verläuft parallel zur $y$-Achse', b2g2b='$g$ verläuft parallel zur $x$-Achse', b2g2c=f'$h$ verläuft durch den Punkt $(0 \\mid 0 \\mid {hh})$'))
T.write(V)

# ---------------------------------------------------------------- PT3 28 Hotel
T = Alt('ahs-2024-PT3-2-28', 'hotel', 'Hotel', ['typ 2', 'binomialverteilung', 'mittelwert', 'exponentialfunktion', 'differenzenquotient'],
        grade=12, diff=3, mins=20)
T.context = 'In einem bestimmten Hotel gibt es insgesamt [[o.N]] Gästezimmer.'
T.mc('a1', 'WS 3.2', 'Zu Silvester gibt es jedes Jahr [[o.N]] Reservierungen. Im langjährigen Mittel werden [[o.pp]] % der Reservierungen storniert; die Anzahl der Stornierungen '
     'ist binomialverteilt. Wie groß ist die Wahrscheinlichkeit, dass höchstens 1 Reservierung storniert wird?',
     '$P(X \\leq 1) = P(X = 0) + P(X = 1)$.', '$P(X \\leq 1) = [[o.q]]^{[[o.N]]} + [[o.N]] \\cdot [[o.p]] \\cdot [[o.q]]^{[[o.N1]]} \\approx [[o.Pv]]$')
T.mc('b1', 'WS 1.3', 'In einem Jahr gab es durchschnittlich [[o.MT]] Nächtigungen pro Monat, in den ersten 6 Monaten durchschnittlich [[o.M6T]] pro Monat. '
     'Juli bis Oktober: [[o.mon]] Nächtigungen; November $n$, Dezember $d$. Wie groß ist $n + d$?',
     'Jahressumme = 12 · Monatsmittel; davon die bekannten Werte abziehen.', '$n + d = 12 \\cdot [[o.M]] - 6 \\cdot [[o.M6]] - [[o.S4]] = [[o.nd]]$')
T.mc('c1', 'AN 1.3', 'Nach einem Saunaaufguss gilt für die Konzentration des Duftöls $K(t) = [[o.A]] \\cdot t \\cdot e^{-[[o.k]] \\cdot t}$ ($t$ in min, $K(t)$ in ml/m³). '
     'Der Duft ist wahrnehmbar, wenn die Konzentration mindestens [[o.gT]] ml/m³ beträgt. Wie lange ist der Duft wahrnehmbar?',
     '$K(t) = [[o.g]]$ hat zwei Lösungen – mit Technologie bestimmen und die Differenz bilden.',
     '$t_1 \\approx [[o.ta]]$, $t_2 \\approx [[o.tb]]$, Dauer $\\approx [[o.dur]]$ min')
T.gap('c2', 'AN 1.1', f'Die Temperatur $T(t)$ in der Sauna ($t$ in min, $T(t)$ in °C) erfüllt für zwei Zeitpunkte $t_A < t_B$: $T(t_A) > T(t_B)$.\n\n'
      f'{GT} Der Differenzenquotient von $T$ im Intervall $[t_A; t_B]$ gibt in jedem Fall **(1)** in diesem Intervall an; dieser Differenzenquotient ist in jedem Fall **(2)**.',
      '$\\frac{T(t_B) - T(t_A)}{t_B - t_A}$: Zähler negativ, Nenner positiv.',
      'Der Differenzenquotient ist die mittlere Änderungsrate (in °C/min); Zähler < 0, Nenner > 0, also negativ.')
V = []


def binom_le1(N, p):
    return (1 - p) ** N + N * p * (1 - p) ** (N - 1)


for N, pp, (M, M6, mon), (A, k, g) in grid([80, 100, 120, 150], [2, 3, 4, 5],
                                           [(4100, 4000, (4870, 4915, 3680, 3600)), (3800, 3500, (4620, 4810, 3950, 3200)), (5200, 4900, (6100, 6350, 5020, 4480)),
                                            (2900, 2600, (3510, 3780, 2850, 2400))],
                                           [(0.5, 0.8, 0.09), (0.6, 0.7, 0.1), (0.4, 0.9, 0.06), (0.8, 0.6, 0.2), (0.5, 0.5, 0.15)]):
    p = pp / 100
    P = binom_le1(N, p)
    nd = 12 * M - 6 * M6 - sum(mon)
    K = lambda t: A * t * math.exp(-k * t)
    tm = 1 / k
    if K(tm) <= g:
        continue
    ta = solve(lambda t: K(t), g, 0, tm)
    tb = solve(lambda t: -K(t), -g, tm, 60)
    V.append(dict(N=N, N1=N - 1, pp=pp, p=dm(p), q=dm(1 - p), Pv=dm(round(P, 4)),
                  a1A=f'rund {de(round(P * 100, 2))} %', a1B=f'rund {de(round(N * p * (1 - p) ** (N - 1) * 100, 2))} %',
                  a1C=f'rund {de(round((1 - P) * 100, 2))} %', a1D=f'rund {de(round((1 - p) ** N * 100, 2))} %',
                  M=M, MT=th(M), M6=M6, M6T=th(M6), mon=', '.join(th(x) for x in mon), S4=sum(mon), nd=nd,
                  b1A=th(nd), b1B=th(12 * M - 6 * M6), b1C=th(12 * M - 6 * M - sum(mon)),
                  b1D=th(2 * M),
                  A=dm(A), k=dm(k), g=dm(g), gT=de(g), ta=dm(round(ta, 2)), tb=dm(round(tb, 2)), dur=dm(round(tb - ta, 2)),
                  c1A=f'rund {de(round(tb - ta, 2))} min', c1B=f'rund {de(round(tb, 2))} min', c1C=f'rund {de(round(tm, 2))} min',
                  c1D=f'rund {de(round(ta, 2))} min',
                  c2g1a='die mittlere Änderungsrate der Temperatur in °C/min', c2g1b='die momentane Änderungsrate der Temperatur in °C/min',
                  c2g1c='die mittlere Temperatur in °C',
                  c2g2a='negativ', c2g2b='positiv', c2g2c='gleich null'))
T.write(V)
