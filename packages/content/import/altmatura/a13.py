"""Altmatura AHS, Nebentermin Herbst 2019 – Teil 2 (Aufgaben 25–28). Grafikauswahl (Bremsvorgang d2) weggelassen."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2013)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


# ---------------------------------------------------------------- 25 Bremsvorgang
T = Alt('ahs-2019-PT2-2-25', 'bremsvorgang', 'Bremsvorgang', ['typ 2', 'formel-umformen', 'proportionalitaet', 'einheiten', 'bremsweg', 'integral'], grade=11, diff=3, mins=25)
T.context = ('Für den Bremsweg gilt $s_B = \\frac{v_0^2}{2 b}$ ($v_0$ … Geschwindigkeit zu Bremsbeginn in m/s, $b$ … Bremsverzögerung in m/s², $s_B$ in m). Der Reaktionsweg ist '
             '$s_R = v_0 \\cdot t_R$ ($t_R$ … Reaktionszeit in s). Der Anhalteweg ist $s_A = s_R + s_B$.')
T.mc('a1', 'AG 2.1', 'Welche Formel beschreibt die Geschwindigkeit $v_0$ in Abhängigkeit von $s_B$ und $b$?', 'Nach $v_0^2$ umformen, dann Wurzel ziehen.', '$v_0 = \\sqrt{2 b s_B}$')
T.mc2('a2', 'FA 1.7', 'Kreuzen Sie die beiden zutreffenden Aussagen an.', 'Direkt proportional: $y = k \\cdot x$; indirekt proportional: $y = \\frac{k}{x}$.',
      '$s_R = t_R \\cdot v_0$ ist direkt proportional zu $v_0$; $s_B = \\frac{v_0^2}{2} \\cdot \\frac{1}{b}$ ist indirekt proportional zu $b$.', nR=2, nF=4)
T.mc('b2', 'AG 2.1', 'In Fahrschulen wird $s_B = \\left(\\frac{v}{10}\\right)^2$ mit $v$ in km/h verwendet. Welche Bremsverzögerung wird dabei angenommen?',
     'Mit $v = 3{,}6 \\cdot v_0$ umrechnen und mit $\\frac{v_0^2}{2b}$ vergleichen.', '$\\left(\\frac{3{,}6 v_0}{10}\\right)^2 = 0{,}1296 v_0^2 = \\frac{v_0^2}{2b} \\Rightarrow b \\approx 3{,}86$ m/s²')
T.mc('c1', 'AG 2.1', 'Bei trockener Fahrbahn ist $b = [[o.b1]]$ m/s², bei nasser $b = [[o.b2]]$ m/s². Um welchen Bruchteil ist bei gleicher Geschwindigkeit der Bremsweg bei nasser Fahrbahn länger?',
     '$s_B$ ist indirekt proportional zu $b$.', '$\\frac{s_{nass}}{s_{trocken}} = \\frac{[[o.b1]]}{[[o.b2]]}$, also um [[o.c1A]] länger')
T.mc('c2', 'AG 2.1', 'Ein Fahrzeug fährt mit $v_0 = [[o.v0]]$ m/s, $t_R = 1$ s. Bei trockener Fahrbahn ist $b = [[o.b1]]$ m/s², bei Schneefahrbahn höchstens $[[o.b3]]$ m/s². '
     'Um wie viele Meter ist der Anhalteweg bei Schnee mindestens länger?', 'Der Reaktionsweg ist gleich; nur die Bremswege unterscheiden sich.',
     '$\\frac{[[o.v0]]^2}{2 \\cdot [[o.b3]]} - \\frac{[[o.v0]]^2}{2 \\cdot [[o.b1]]} = [[o.dv]]$ m')
T.mc('d1', 'AN 4.3', 'Das Bremsen beginnt bei $t = 0$; $v(t)$ ist die Geschwindigkeit in m/s ($t$ in s). Was gibt $\\int_0^3 v(t)\\,\\mathrm{d}t$ an?', 'Integral der Geschwindigkeit.',
     'Den in den ersten 3 Sekunden des Bremsvorgangs zurückgelegten Weg (in m).')
V = []
for (b1, b2), v0, b3 in grid([(8, 6), (9, 6), (8, 5), (10, 6), (9, 7), (8, 7)], [15, 20, 25, 30], [4, 3, 3.5]):
    from fractions import Fraction
    fr = Fraction(b1, b2) - 1
    d = v0 * v0 / (2 * b3) - v0 * v0 / (2 * b1)
    frs = f'\\frac{{{fr.numerator}}}{{{fr.denominator}}}'
    V.append(dict(b1=b1, b2=b2, b3=dm(b3), v0=v0, dv=dm(round(d, 2)),
                  a1A='$v_0 = \\sqrt{2 b s_B}$', a1B='$v_0 = 2 b s_B$', a1C='$v_0 = \\sqrt{\\frac{s_B}{2 b}}$', a1D='$v_0 = \\frac{\\sqrt{s_B}}{2 b}$',
                  a2R1='Der Reaktionsweg $s_R$ ist direkt proportional zur Geschwindigkeit $v_0$.', a2R2='Der Bremsweg $s_B$ ist indirekt proportional zur Bremsverzögerung $b$.',
                  a2F1='Der Bremsweg $s_B$ ist direkt proportional zur Geschwindigkeit $v_0$.', a2F2='Der Anhalteweg $s_A$ ist direkt proportional zur Geschwindigkeit $v_0$.',
                  a2F3='Der Anhalteweg $s_A$ ist direkt proportional zur Reaktionszeit $t_R$.', a2F4='Der Bremsweg $s_B$ ist indirekt proportional zur Geschwindigkeit $v_0$.',
                  b2A='rund 3,86 m/s²', b2B='rund 5 m/s²', b2C='rund 0,13 m/s²', b2D='rund 7,72 m/s²',
                  c1A=f'${frs}$', c1B=f'$\\frac{{{b2}}}{{{b1}}}$', c1C=f'$\\frac{{{b1 - b2}}}{{{b1}}}$' if Fraction(b1 - b2, b1) != fr else '$\\frac{1}{2}$',
                  c1D=f'$\\frac{{{b1}}}{{{b2}}}$',
                  c2A=f'{de(round(d, 2))} m', c2B=f'{de(round(d + v0, 2))} m', c2C=f'{de(round(v0 / b3 - v0 / b1, 2))} m', c2D=f'{de(round(v0 * v0 / (2 * b3), 2))} m',
                  d1A='den in den ersten 3 Sekunden des Bremsvorgangs zurückgelegten Weg (in m)', d1B='die Geschwindigkeit (in m/s) nach 3 Sekunden',
                  d1C='die mittlere Geschwindigkeit (in m/s) im Intervall $[0; 3]$', d1D='die Abnahme der Geschwindigkeit (in m/s) in den ersten 3 Sekunden'))
T.write(V)

# ---------------------------------------------------------------- 26 Kostenfunktion (a2, b, c)
T = Alt('ahs-2019-PT2-2-26', 'kostenfunktion', 'Kostenfunktion', ['typ 2', 'kostenfunktion', 'grenzkosten', 'betriebsoptimum', 'gewinnbereich'], grade=12, diff=4, mins=25)
T.context = ('Die monatlichen Produktionskosten werden durch $K(x) = [[o.a3]] \\cdot x^3 - [[o.a2]] \\cdot x^2 + [[o.a1]] \\cdot x + [[o.a0]]$ beschrieben '
             '($x$ in ME, $K(x)$ in GE).')
T.mc('a1', 'AN 1.3', 'Wie groß ist der durchschnittliche Kostenanstieg pro zusätzlicher ME im Intervall $[[o.ivl]]$?', 'Differenzenquotient von $K$.',
     '$\\frac{K([[o.u2]]) - K([[o.u1]])}{[[o.du]]} \\approx [[o.dq]]$ GE/ME')
T.mc('a2', 'AN 3.3', 'Ab welcher Produktionsmenge steigen die Grenzkosten?', 'Grenzkosten $K\'$ steigen, wo $K\'\' > 0$ ist.', '$K\'\'(x) = 0 \\Rightarrow x = [[o.xw]]$ ME')
T.mc('b1', 'AN 3.3', 'Das Betriebsoptimum $x_{opt}$ ist die Menge, bei der die Stückkosten $\\bar K(x) = \\frac{K(x)}{x}$ minimal sind. Wie groß ist $x_{opt}$?',
     '$\\bar K\'(x) = 0$ mit Technologie lösen.', '$x_{opt} \\approx [[o.xo]]$ ME')
T.mc('b2', 'FA 1.4', 'Die Produktionskosten für $x_{opt}$ machen [[o.pp]] % des verfügbaren Kapitals aus. Wie groß ist dieses Kapital?', 'Kapital = Kosten : Anteil.',
     '$K(x_{opt}) \\approx [[o.Ko]]$ GE ⇒ Kapital $\\approx [[o.cap]]$ GE')
T.mc('c1', 'AN 3.3', 'Der Erlös ist $E(x) = p \\cdot x$. Für welchen Preis $p$ wird der maximale Gewinn bei [[o.xg]] ME erzielt?', 'Gewinnmaximum: $G\'(x) = p - K\'(x) = 0$.',
     '$p = K\'([[o.xg]]) \\approx [[o.pv]]$ GE/ME')
T.mc('c2', 'AN 1.3', 'Mit diesem Preis: In welchem Produktionsbereich erzielt der Hersteller Gewinn (maximal [[o.xm]] ME produzierbar)?', '$G(x) = p x - K(x) > 0$ – Nullstellen mit Technologie bestimmen.',
     '$G(x) > 0$ zwischen $x \\approx [[o.g1]]$ ME und $x \\approx [[o.g2]]$ ME (bzw. der Kapazitätsgrenze); Gewinnbereich [[o.c2A]]')
V = []
for (a3, a2, a1, a0), (u1, u2), pp, xg in grid([(8e-7, 7.5e-4, 0.2405, 42), (1e-6, 9e-4, 0.3, 50), (6e-7, 6e-4, 0.2, 35), (9e-7, 8.1e-4, 0.25, 60)],
                                              [(100, 200), (200, 300), (50, 150), (150, 250)], [65, 70, 80, 60], [600, 550, 500]):
    K = lambda x: a3 * x ** 3 - a2 * x ** 2 + a1 * x + a0
    dK = lambda x: 3 * a3 * x ** 2 - 2 * a2 * x + a1
    xw = a2 / (3 * a3)
    if xg <= xw * 1.2:
        continue
    xs = [i / 10 for i in range(10, 20000)]
    xo = min(xs, key=lambda x: K(x) / x)
    Ko = K(xo)
    p = dK(xg)
    G = lambda x: p * x - K(x)
    xm = xg + 50
    roots = [x for x in xs if x <= xm and G(x) * G(x + 0.1) <= 0]
    if not roots:
        continue
    g1 = roots[0]
    g2 = roots[1] if len(roots) > 1 else xm
    rng = f'$[{dm(round(g1, 1))}; {dm(round(g2, 1)) if len(roots) > 1 else xm}]$ (in ME)'
    V.append(dict(a3=dm(a3 * 1e7) + ' \\cdot 10^{-7}', a2=dm(round(a2 * 1e4, 2)) + ' \\cdot 10^{-4}', a1=dm(a1), a0=a0, ivl=f'\\lbrack {u1}; {u2} \\rbrack', u1=u1, u2=u2, du=u2 - u1,
                  dq=dm(round((K(u2) - K(u1)) / (u2 - u1), 4)), xw=dm(round(xw, 1)), xo=dm(round(xo, 1)), pp=pp, Ko=dm(round(Ko, 2)), cap=dm(round(Ko / pp * 100, 2)),
                  xg=xg, pv=dm(round(p, 4)), xm=xm, g1=dm(round(g1, 1)), g2=dm(round(g2, 1)), c2A=rng,
                  a1A=f'rund {de(round((K(u2) - K(u1)) / (u2 - u1), 4))} GE/ME', a1B=f'rund {de(round(dK(u2), 4))} GE/ME',
                  a1C=f'rund {de(round(K(u2) - K(u1), 2))} GE/ME', a1D=f'rund {de(round(K(u2) / u2, 4))} GE/ME',
                  a2A=f'ab {de(round(xw, 1))} ME', a2B=f'ab {de(round(xw * 2, 1))} ME', a2C=f'ab {de(round(a2 / a3 / 2, 1))} ME' if abs(a2 / a3 / 2 - xw) > 5 else f'ab {de(round(xw / 2, 1))} ME',
                  a2D=f'ab {de(round(xo, 1))} ME',
                  b1A=f'rund {de(round(xo, 1))} ME', b1B=f'rund {de(round(xw, 1))} ME', b1C=f'rund {de(round(min(xs, key=dK), 1) * 1.3, 1)} ME', b1D=f'rund {de(round(xo * 0.6, 1))} ME',
                  b2A=f'rund {de(round(Ko / pp * 100, 2))} GE', b2B=f'rund {de(round(Ko * pp / 100, 2))} GE', b2C=f'rund {de(round(Ko * (1 + pp / 100), 2))} GE',
                  b2D=f'rund {de(round(Ko / xo / pp * 100, 4))} GE',
                  c1A=f'rund {de(round(p, 4))} GE/ME', c1B=f'rund {de(round(K(xg) / xg, 4))} GE/ME', c1C=f'rund {de(round(K(xg), 2))} GE/ME', c1D=f'rund {de(round(dK(xw), 4))} GE/ME',
                  c2B=f'$[0; {xm}]$ (in ME)', c2C=f'$[{dm(round(g1, 1))}; {xg}]$ (in ME)', c2D=f'$[{dm(round(xo, 1))}; {xm}]$ (in ME)'))
T.write(V)

# ---------------------------------------------------------------- 27 Fibonacci-Zahlen und der Goldene Schnitt
T = Alt('ahs-2019-PT2-2-27', 'fibonacci-zahlen-goldener-schnitt', 'Fibonacci-Zahlen und der Goldene Schnitt', ['typ 2', 'folgen', 'rekursion', 'logarithmus', 'quadratische-gleichung'],
        grade=11, diff=4, mins=20)
T.context = ('Die Fibonacci-Zahlen sind durch $f(n) = f(n-1) + f(n-2)$ für $n > 2$ mit $f(1) = f(2) = 1$ definiert. Das Verhältnis $f(n) : f(n-1)$ nähert sich dem Goldenen Schnitt '
             '$\\varphi = \\frac{1 + \\sqrt{5}}{2}$.')
T.mc('a2', 'AG 2.1', 'Es gilt $f(n + k) = f(n-1) \\cdot f(k) + f(n) \\cdot f(k+1)$. Welche Rechnung bestätigt die Gleichung für $n = [[o.n]]$ und $k = [[o.k]]$?',
     'Die nötigen Fibonacci-Zahlen auflisten: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, …', '[[o.a2A]]')
T.mc('b1', 'FA 5.2', 'Näherungsweise gilt $f(n) \\approx g(n) = \\frac{1}{\\sqrt 5} \\cdot \\varphi^n$. Für welches $n$ gilt $f(n) = [[o.FT]]$?',
     '$g(n) = [[o.F]]$ nach $n$ lösen (Logarithmus) und runden.', '$n = \\frac{\\ln([[o.F]] \\cdot \\sqrt 5)}{\\ln(\\varphi)} \\approx [[o.nx]]$, also $n = [[o.nn]]$')
T.mc('b2', 'AG 2.3', 'Nach Moivre/Binet gilt $f(n) = \\frac{1}{\\sqrt 5}(x_1^n - x_2^n)$, wobei $x_1 = \\varphi$ und $x_2$ die Lösungen von $x^2 + a x - 1 = 0$ sind. '
     'Welche Werte haben $a$ und $x_2$?', 'Satz von Vieta: $x_1 \\cdot x_2 = -1$ und $x_1 + x_2 = -a$.',
     '$x_2 = -\\frac{1}{\\varphi} = \\frac{1 - \\sqrt 5}{2} \\approx -0{,}618$, $a = -(x_1 + x_2) = -1$')
FIB = [0, 1, 1]
for i in range(3, 50):
    FIB.append(FIB[-1] + FIB[-2])
phi = (1 + 5 ** 0.5) / 2
V = []
for (n, k), nn in grid([(n, k) for n in range(3, 8) for k in range(3, 8)], [20, 22, 25, 27, 30, 32, 35]):
    F = FIB[nn]
    lhs, a_, b_ = FIB[n + k], FIB[n - 1] * FIB[k], FIB[n] * FIB[k + 1]
    V.append(dict(n=n, k=k, F=F, FT=th(F), nx=dm(round(math.log(F * 5 ** 0.5) / math.log(phi), 3)), nn=nn,
                  a2A=f'$f({n + k}) = {lhs}$ und $f({n - 1}) \\cdot f({k}) + f({n}) \\cdot f({k + 1}) = {FIB[n - 1]} \\cdot {FIB[k]} + {FIB[n]} \\cdot {FIB[k + 1]} = {lhs}$',
                  a2B=f'$f({n + k}) = {FIB[n + k - 1]}$ und $f({n - 1}) \\cdot f({k}) + f({n}) \\cdot f({k + 1}) = {FIB[n - 1]} \\cdot {FIB[k]} + {FIB[n]} \\cdot {FIB[k + 1]} = {lhs}$',
                  a2C=f'$f({n + k}) = {lhs}$ und $f({n - 1}) \\cdot f({k}) + f({n}) \\cdot f({k + 1}) = {FIB[n]} \\cdot {FIB[k]} + {FIB[n + 1]} \\cdot {FIB[k + 1]} = {FIB[n] * FIB[k] + FIB[n + 1] * FIB[k + 1]}$',
                  a2D=f'$f({n + k}) = {FIB[n] * FIB[k]}$ und $f({n}) \\cdot f({k}) = {FIB[n]} \\cdot {FIB[k]}$',
                  b1A=f'$n = {nn}$', b1B=f'$n = {nn - 1}$', b1C=f'$n = {nn + 1}$', b1D=f'$n = {round(math.log(F) / math.log(phi))}$' if round(math.log(F) / math.log(phi)) not in (nn, nn - 1, nn + 1) else f'$n = {nn + 2}$',
                  b2A='$a = -1$, $x_2 \\approx -0{,}618$', b2B='$a = 1$, $x_2 \\approx 0{,}618$', b2C='$a = -1$, $x_2 \\approx 0{,}618$', b2D='$a = 1$, $x_2 \\approx -1{,}618$'))
T.write(V)

# ---------------------------------------------------------------- 28 Kino (AHS-Teil)
T = Alt('ahs-2019-PT2-2-28', 'kino', 'Kino', ['typ 2', 'binomialverteilung', 'ziehen-ohne-zuruecklegen', 'konfidenzintervall'], grade=12, diff=3, mins=18)
T.context = ('Ein Kino hat drei Säle mit [[o.s1]], [[o.s2]] und [[o.s3]] Sitzplätzen. An einem Premierendonnerstag ist jeder Sitzplatz unabhängig mit [[o.pp]] % Wahrscheinlichkeit belegt.')
T.mc('a1', 'WS 3.2', '$X$ ist binomialverteilt mit $n = [[o.N]]$ und $p = [[o.p]]$. Was beschreibt $1 - P(X < [[o.g]])$ im Kontext?', '$1 - P(X < [[o.g]]) = P(X \\geq [[o.g]])$.',
     'Die Wahrscheinlichkeit, dass bei einer Vorstellung in allen drei Sälen zusammen mindestens [[o.g]] Plätze belegt sind.')
T.mc('a2', 'WS 2.3', 'Eine Schule mietet alle drei Säle; alle Plätze werden vergeben. Unter allen Tickets werden zwei verschiedene Losnummern gezogen. '
     'Wie groß ist die Wahrscheinlichkeit, dass beide Gewinner/innen im selben Saal sitzen?', 'Für jeden Saal: beide Tickets aus diesem Saal (ohne Zurücklegen); addieren.',
     '$\\frac{[[o.s1]] \\cdot [[o.s1m]] + [[o.s2]] \\cdot [[o.s2m]] + [[o.s3]] \\cdot [[o.s3m]]}{[[o.N]] \\cdot [[o.Nm]]} \\approx [[o.Pv]]$')
T.mc('b1', 'WS 4.1', 'Von [[o.n]] befragten Besucher/innen sind [[o.k]] mit dem Service zufrieden. Welches ist das symmetrische 95-%-Konfidenzintervall für den Anteil der Zufriedenen?',
     '$h \\pm 1{,}96 \\cdot \\sqrt{\\frac{h(1-h)}{n}}$ mit $h = \\frac{[[o.k]]}{[[o.n]]}$.', '$h \\approx [[o.h]]$, Intervall [[o.b1A]]')
T.mc('b2', 'WS 4.1', 'Bei einer zweiten Befragung werden [[o.m]]-mal so viele Personen befragt, der Anteil der Zufriedenen ist gleich. Wie ändert sich die Breite des 95-%-Konfidenzintervalls?',
     'Die Breite ist proportional zu $\\frac{1}{\\sqrt n}$.', 'Die Breite wird mit $\\frac{1}{\\sqrt{[[o.m]]}}$ multipliziert: [[o.b2A]]')
WORD = {4: ('halbiert sich', 'verdoppelt sich', 'viertelt sich'), 9: ('drittelt sich', 'verdreifacht sich', 'wird auf ein Neuntel verkleinert'),
        16: ('wird auf ein Viertel verkleinert', 'vervierfacht sich', 'wird auf ein Sechzehntel verkleinert')}
V = []
for (s1, s2, s3), pp, (n, k), m in grid([(185, 94, 76), (160, 110, 80), (200, 90, 60), (150, 120, 95)], [95, 90, 92], [(628, 515), (500, 380), (800, 620), (450, 400)], [4, 9, 16]):
    N = s1 + s2 + s3
    p = pp / 100
    g = N - round(N * (1 - p) / 2) - 2
    P = (s1 * (s1 - 1) + s2 * (s2 - 1) + s3 * (s3 - 1)) / (N * (N - 1))
    h = k / n
    e = 1.96 * math.sqrt(h * (1 - h) / n)
    w = WORD[m]
    iv = lambda a, b: f'$[{dm(round(a, 4))}; {dm(round(b, 4))}]$'
    V.append(dict(s1=s1, s2=s2, s3=s3, s1m=s1 - 1, s2m=s2 - 1, s3m=s3 - 1, N=N, Nm=N - 1, pp=pp, p=dm(p), g=g, Pv=dm(round(P, 4)), n=n, k=k, h=dm(round(h, 4)), m=m,
                  a1A=f'die Wahrscheinlichkeit, dass insgesamt mindestens {g} Plätze belegt sind', a1B=f'die Wahrscheinlichkeit, dass insgesamt weniger als {g} Plätze belegt sind',
                  a1C=f'die Wahrscheinlichkeit, dass insgesamt mehr als {g} Plätze belegt sind', a1D=f'die Wahrscheinlichkeit, dass mindestens {g} Plätze frei bleiben',
                  a2A=f'rund {de(round(P * 100, 2))} %', a2B=f'rund {de(round((s1 ** 2 + s2 ** 2 + s3 ** 2) / N ** 2 * 100 + 0.3, 2))} %', a2C=f'rund {de(round(100 / 3, 2))} %',
                  a2D=f'rund {de(round(s1 / N * 100, 2))} %',
                  b1A=iv(h - e, h + e), b1B=iv(h - e / 1.96, h + e / 1.96), b1C=iv(h - 2 * e, h + 2 * e), b1D=iv(h - 1.96 * h * (1 - h) / n * 10, h + 1.96 * h * (1 - h) / n * 10),
                  b2A=f'Die Breite {w[0]}.', b2B=f'Die Breite {w[1]}.', b2C=f'Die Breite {w[2]}.', b2D='Die Breite bleibt gleich, weil der Anteil gleich ist.'))
T.write(V)
