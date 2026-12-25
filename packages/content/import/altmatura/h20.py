"""Altmatura BHS 2024 (2024-PT1, 2024-PT2, 2024-PT3) – Teil B: HUM (Handcreme, Drucker) und HTL (Backofen, Dreibein,
Kondensatoren und ihre Spannungen, Auf dem Eislaufplatz). Zeichen- und Ableseteile werden als Rechen- bzw. Auswahlaufgaben umgedeutet."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, roots, gauss, zq, Phi, r0, r1, r2, r3, r4

seed(24024)
T975 = {9: 2.262, 11: 2.201, 15: 2.131, 19: 2.093, 24: 2.064}


def vec(*c):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(dm(round(x, 4)) for x in c) + ' \\end{pmatrix}'


def pt(*c):
    return '(' + ' \\mid '.join(dm(round(x, 4)) for x in c) + ')'


# ---------------------------------------------------------------- HUM 7 Handcreme (2024-PT1)
T = Alt('bhs-2024-PT1-B-HUM-handcreme', 'handcreme-preisfunktion-grenzkosten', 'Handcreme: Preisfunktion der Nachfrage, Sättigungsmenge und Kostenfunktion',
        ['teil b', 'preisfunktion', 'saettigungsmenge', 'erloesfunktion', 'grenzkosten', 'kostenfunktion'], grade=12, diff=3, mins=20)
T.context = 'Ein Unternehmen produziert verschiedene Handcremen ($x$ … Menge in ME).'
T.mc('a1', 'B-HUM 4.1', 'Bei einem Preis von [[o.p1]] GE/ME werden [[o.x1]] ME nachgefragt. Wird der Preis auf [[o.p2]] GE/ME gesenkt, verdoppelt sich die nachgefragte Menge. Wie lauten die lineare Preisfunktion der Nachfrage $p_N$ und die Sättigungsmenge?',
     'Gerade durch $([[o.x1]] \\mid [[o.p1]])$ und $([[o.x2]] \\mid [[o.p2]])$; Sättigungsmenge: $p_N(x) = 0$.', '$p_N(x) = -[[o.k]] x + [[o.d]]$; Sättigungsmenge [[o.xs]] ME')
T.mc('a2', 'B-HUM 4.2', 'In einer Abbildung sind $p_N$ und ein Graph $E$ dargestellt; die positive Nullstelle von $E$ liegt deutlich links von der Nullstelle von $p_N$. Warum kann $E$ nicht die zu $p_N$ passende Erlösfunktion sein?',
     '$E(x) = x \\cdot p_N(x)$.', 'Die positive Nullstelle von $E$ müsste mit der Nullstelle von $p_N$ (Sättigungsmenge) übereinstimmen.')
T.mc('c1', 'B-HUM 4.4', 'Für ein anderes Produkt gilt $K\'(x) = [[o.q3]] x^2 + b x + [[o.c0]]$; die Fixkosten betragen [[o.F]] GE, und bei [[o.x0]] ME betragen die Gesamtkosten [[o.K0]] GE. Wie groß ist $b$?',
     '$K(x) = [[o.q]] x^3 + \\frac{b}{2} x^2 + [[o.c0]] x + [[o.F]]$; $K([[o.x0]]) = [[o.K0]]$.', '$b = [[o.b]]$')
V = []
for (p1, dp, x1), (q, b, c0, F, x0) in grid([(4.2, 1, 500), (6, 1.5, 400), (5, 0.8, 600), (8, 2, 300), (3.6, 0.6, 800), (7.5, 2.5, 250)],
                                            [(0.0001, -0.2, 40, 500, 100), (0.0002, -0.3, 50, 400, 100), (0.0001, -0.1, 30, 600, 200), (0.0003, -0.4, 60, 800, 50), (0.0002, -0.2, 45, 300, 150)]):
    k = dp / x1
    d = p1 + dp
    xs = d / k
    K0 = q * x0 ** 3 + b / 2 * x0 ** 2 + c0 * x0 + F
    V.append(dict(p1=de(p1), p2=de(round(p1 - dp, 2)), x1=x1, x2=2 * x1, k=dm(round(k, 6)), d=dm(d), xs=r0(xs), q3=dm(round(3 * q, 6)), q=dm(q), c0=c0, F=F, x0=x0, K0=r0(K0), b=dm(b),
                  a1A=f'$p_N(x) = -{dm(round(k, 6))} x + {dm(d)}$; {r0(xs)} ME', a1B=f'$p_N(x) = -{dm(round(k, 6))} x + {dm(p1)}$; {r0(p1 / k)} ME',
                  a1C=f'$p_N(x) = -{dm(round(dp / (2 * x1), 6))} x + {dm(round(p1 + dp / 2, 4))}$; {r0((p1 + dp / 2) / (dp / (2 * x1)))} ME', a1D=f'$p_N(x) = -{dm(round(k, 6))} x + {dm(d)}$; {r0(xs / 2)} ME',
                  a2A='Die positive Nullstelle von $E$ müsste mit der Nullstelle von $p_N$ (Sättigungsmenge) übereinstimmen.', a2B='$E$ müsste eine lineare Funktion sein.',
                  a2C='Das Maximum von $E$ müsste bei der Sättigungsmenge liegen.', a2D='$E$ müsste die $y$-Achse beim Höchstpreis schneiden.',
                  c1A=f'$b = {dm(b)}$', c1B=f'$b = {dm(round(b / 2, 4))}$', c1C=f'$b = {dm(round(2 * b, 4))}$', c1D=f'$b = {dm(round(b + 2 * F / x0 ** 2, 4))}$'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Drucker (2024-PT2)
T = Alt('bhs-2024-PT2-B-HUM-drucker', 'drucker-preisuntergrenze-cournot', 'Drucker: Preisuntergrenze, Kostenkehre und Cournot’scher Preis',
        ['teil b', 'kostenfunktion', 'preisuntergrenze', 'kostenkehre', 'gewinnfunktion', 'cournot'], grade=12, diff=3, mins=25)
T.context = 'Ein Unternehmen produziert und verkauft Drucker ($x$ … Menge in ME, Kosten und Gewinn in GE).'
T.mc('a1', 'B-HUM 4.3', 'Für ein Druckermodell gilt $K(x) = [[o.a3]] x^3 - [[o.a2]] x^2 + [[o.a1]] x + [[o.a0]]$. Wie groß ist die langfristige Preisuntergrenze?', 'Minimum der Stückkosten $\\overline{K}(x) = \\frac{K(x)}{x}$.',
     'Betriebsoptimum $\\approx [[o.xo]]$ ME; langfristige Preisuntergrenze $\\approx [[o.lp]]$ GE/ME')
T.mc('b1', 'B-HUM 4.2', 'Für $K(x) = a x^3 + b x^2 + c x + d$ gilt: Die Kostenkehre liegt bei [[o.x0]] ME, und die Grenzkosten bei [[o.x0]] ME betragen [[o.g]] GE/ME. Welche beiden Gleichungen beschreiben das?',
     'Kostenkehre: $K\'\'(x_0) = 0$; Grenzkosten: $K\'(x_0)$.', '$[[o.e1]] a + 2 b = 0$ und $[[o.e2]] a + [[o.e3]] b + c = [[o.g]]$')
T.gap('c1', 'B-HUM 4.2', 'Für ein weiteres Modell gilt $G(x) = a x^3 + b x^2 + c x + d$. Ergänzen Sie: (1) entspricht einer Lösung der Gleichung (2).', '$G = 0$: Gewinngrenzen; $G\' = 0$: Extremstellen; $G\'\' = 0$: Wendestelle.', '(1) [[o.c1g1a]], (2) [[o.c1g2a]]')
T.mc('d1', 'B-HUM 4.2', 'Für 3-D-Drucker gilt $K(x) = [[o.k3]] x^3 - [[o.k2]] x^2 + [[o.k1]] x + [[o.k0]]$ und $G(x) = -[[o.k3]] x^3 + [[o.gk2]] x^2 [[o.gk1]] x - [[o.k0]]$. Wie lauten $p_N$ und der Cournot’sche Preis?',
     '$E(x) = G(x) + K(x) = x \\cdot p_N(x)$; Cournot: Maximum von $G$.', '$p_N(x) = -[[o.m]] x + [[o.P]]$; $x_C \\approx [[o.xc]]$ ME, $p_C \\approx [[o.pc]]$ GE/ME')
GC = [('Diejenige Absatzmenge, bei der der maximale Gewinn erzielt wird,', "$G'(x) = 0$"), ('Die untere Gewinngrenze', '$G(x) = 0$'), ('Die obere Gewinngrenze', '$G(x) = 0$'),
      ('Diejenige Absatzmenge, bei der der Gewinn am stärksten zunimmt,', "$G''(x) = 0$")]
EQ = ['$G(x) = 0$', "$G'(x) = 0$", "$G''(x) = 0$"]
V = []
for (a3, a2, a1, a0), (x0, g), gc, (k3, k2, k1, k0, m, P) in grid([(2, 30, 187, 1000), (1, 15, 100, 500), (3, 36, 200, 1200), (2, 24, 150, 800), (1, 12, 80, 1000)], [(4, 1), (5, 3), (6, 2), (8, 5), (3, 2)], GC,
                                                                  [(0.01, 5.6, 1125, 20000, 1.2, 900), (0.01, 5, 1000, 15000, 1, 800), (0.02, 8, 1500, 25000, 2, 1200), (0.01, 6, 1200, 18000, 1.5, 1000)]):
    Kq = lambda x: a3 * x * x - a2 * x + a1 + a0 / x
    xo = solve(lambda x: 2 * a3 * x - a2 - a0 / x ** 2, 0.5, 500)
    xmin = a2 / (2 * a3)
    G = lambda x: -m * x * x + P * x - (k3 * x ** 3 - k2 * x * x + k1 * x + k0)
    gk2, gk1 = k2 - m, P - k1
    rts = [z for z in roots(lambda x: -3 * k3 * x * x + 2 * gk2 * x + gk1, 0.1, 1000)]
    if not rts:
        continue
    xc = max(rts, key=G)
    if G(xc) <= 0:
        continue
    pc = P - m * xc
    o1, o2 = gc
    V.append(dict(a3=a3, a2=a2, a1=a1, a0=a0, xo=r1(xo), lp=r2(Kq(xo)), x0=x0, g=g, e1=6 * x0, e2=3 * x0 * x0, e3=2 * x0, k3=dm(k3), k2=dm(k2), k1=k1, k0=eu(k0, 0), gk2=dm(gk2), gk1=('+ ' if gk1 > 0 else '- ') + dm(abs(gk1)),
                  m=dm(m), P=P, xc=r1(xc), pc=r2(pc),
                  a1A=f'$\\approx {r2(Kq(xo))}$ GE/ME', a1B=f'$\\approx {r2(a3 * xmin * xmin - a2 * xmin + a1)}$ GE/ME', a1C=f'$\\approx {r2(Kq(xmin))}$ GE/ME' if abs(xmin - xo) > 0.3 else f'$\\approx {r2(Kq(xo) * 1.1)}$ GE/ME',
                  a1D=f'$\\approx {r2(xo)}$ GE/ME',
                  b1A=f'${6 * x0} a + 2 b = 0$ und ${3 * x0 * x0} a + {2 * x0} b + c = {g}$', b1B=f'${3 * x0 * x0} a + {2 * x0} b + c = 0$ und ${6 * x0} a + 2 b = {g}$',
                  b1C=f'${6 * x0} a + 2 b = 0$ und ${x0 ** 3} a + {x0 * x0} b + {x0} c + d = {g}$', b1D=f'$3 a + 2 b = {x0}$ und ${3 * x0 * x0} a + {2 * x0} b + c = {g}$',
                  c1g1a=o1, c1g1b='Der Cournot’sche Preis in GE/ME', c1g1c='Der maximale Gewinn in GE', c1g2a=o2, c1g2b=[e for e in EQ if e != o2][0], c1g2c=[e for e in EQ if e != o2][1],
                  d1A=f'$p_N(x) = -{dm(m)} x + {P}$; $p_C \\approx {r2(pc)}$ GE/ME', d1B=f'$p_N(x) = -{dm(m)} x + {P}$; $p_C \\approx {r2(P - m * min(rts))}$ GE/ME' if len(rts) > 1 else f'$p_N(x) = -{dm(m)} x + {P}$; $p_C \\approx {r2(P / 2)}$ GE/ME',
                  d1C=f'$p_N(x) = -{dm(2 * m)} x + {P}$; $p_C \\approx {r2(P - 2 * m * xc)}$ GE/ME', d1D=f'$p_N(x) = -{dm(m)} x + {P}$; $p_C \\approx {r2(P / 2)}$ GE/ME' if abs(P / 2 - pc) > 1 else f'$p_N(x) = -{dm(m)} x + {P}$; $p_C \\approx {r2(pc + 50)}$ GE/ME'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Backofen (2024-PT1)
T = Alt('bhs-2024-PT1-B-HTL-backofen', 'backofen-kerntemperatur-abkuehlung-dgl', 'Backofen: Kerntemperatur eines Bratens und Abkühlung einer Pizza',
        ['teil b', 'exponentialfunktion', 'extremwert', 'differenzialgleichung', 'trennung-der-variablen'], grade=12, diff=3, mins=25)
T.context = 'Die Kerntemperatur eines Bratens wird durch $T(t) = a + A \\cdot t \\cdot e^{1 - c t}$ mit $A = [[o.A]]$ beschrieben ($t$ in h, $T$ in °C, $a, c > 0$). Es gilt $T_{max} = \\left(\\frac{1}{c} \\mid a + \\frac{A}{c}\\right)$.'
T.mc('a1', 'B-HTL 4.4', 'Warum hängt die Stelle des Maximums von $T$ nicht von $a$ ab?', 'Ableiten.', 'Beim Ableiten fällt $a$ weg; $a$ verschiebt den Graphen nur senkrecht.')
T.mc('a2', 'B-HTL 4.4', 'Die Anfangstemperatur beträgt [[o.a]] °C, die maximale Kerntemperatur [[o.Tm]] °C. Wie groß ist $c$, und wann wird das Maximum erreicht?', '$T(0) = a$; $a + \\frac{A}{c} = [[o.Tm]]$.',
     '$c = [[o.c]]$; Maximum nach $\\frac{1}{c} \\approx [[o.tm]]$ h')
T.mc('b1', 'B-HTL 4.6', 'Eine Pizza kühlt ab; die momentane Änderungsrate der Temperatur $T$ ist proportional zur Differenz zwischen $T$ und der Umgebungstemperatur $T_U$ (Faktor $k > 0$). Welche Differenzialgleichung und welche homogene Lösung gehören dazu?',
     'Abkühlung: $T$ sinkt, solange $T > T_U$.', '$\\frac{dT}{dt} = -k \\cdot (T - T_U)$; $T_h(t) = C \\cdot e^{-k t}$')
T.mc('b2', 'B-HTL 4.7', 'Es gilt $k = [[o.k]]$ min⁻¹, $T_U = [[o.TU]]$ °C und $T(0) = [[o.T0]]$ °C. Wie lautet die spezielle Lösung, und welche Temperatur hat die Pizza nach [[o.t1]] min?',
     'Allgemeine Lösung $T(t) = T_U + C \\cdot e^{-k t}$; $C$ aus $T(0)$.', '$T(t) = [[o.TU]] + [[o.C]] \\cdot e^{-[[o.k]] t}$; $T([[o.t1]]) \\approx [[o.T1]]$ °C')
V = []
for A, (a, Tm), (k, TU, T0), t1 in grid([100 / 3, 30, 40, 25], [(30, 80), (20, 75), (25, 70), (35, 85), (15, 65)], [(0.026, 20, 200), (0.03, 22, 220), (0.02, 18, 180), (0.035, 21, 250)], [10, 15, 20, 30]):
    c = A / (Tm - a)
    C = T0 - TU
    T1 = TU + C * math.exp(-k * t1)
    V.append(dict(A='\\frac{100}{3}' if abs(A - 100 / 3) < 1e-9 else dm(A), a=a, Tm=Tm, c=r4(c), tm=r2(1 / c), k=dm(k), TU=TU, T0=T0, C=C, t1=t1, T1=r1(T1),
                  a1A='Beim Ableiten fällt $a$ weg; $a$ verschiebt den Graphen nur senkrecht.', a1B='$a$ ist immer kleiner als $c$.', a1C='Für $t = 0$ ist $T(0) = a$ unabhängig von $c$.', a1D='$a$ bewirkt eine waagrechte Verschiebung des Graphen.',
                  a2A=f'$c \\approx {r4(c)}$; nach $\\approx {r2(1 / c)}$ h', a2B=f'$c \\approx {r4(A / Tm)}$; nach $\\approx {r2(Tm / A)}$ h', a2C=f'$c \\approx {r4(c)}$; nach $\\approx {r2(c)}$ h' if abs(c - 1 / c) > 0.02 else f'$c \\approx {r4(c)}$; nach $\\approx {r2(2 / c)}$ h',
                  a2D=f'$c \\approx {r4((Tm - a) / A)}$; nach $\\approx {r2(A / (Tm - a))}$ h',
                  b1A='$\\frac{dT}{dt} = -k \\cdot (T - T_U)$; $T_h(t) = C \\cdot e^{-k t}$', b1B='$\\frac{dT}{dt} = k \\cdot (T - T_U)$; $T_h(t) = C \\cdot e^{k t}$',
                  b1C='$\\frac{dT}{dt} = -k \\cdot T$; $T_h(t) = T_U + C \\cdot e^{-k t}$', b1D='$\\frac{dT}{dt} = -k \\cdot (T - T_U)$; $T_h(t) = T_U \\cdot e^{-k t}$',
                  b2A=f'$T({t1}) \\approx {r1(T1)}$ °C', b2B=f'$T({t1}) \\approx {r1(T0 * math.exp(-k * t1))}$ °C', b2C=f'$T({t1}) \\approx {r1(TU + T0 * math.exp(-k * t1))}$ °C', b2D=f'$T({t1}) \\approx {r1(TU + C * math.exp(k * t1) ** -0.5)}$ °C'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Dreibein (2024-PT1)
T = Alt('bhs-2024-PT1-B-HTL-dreibein', 'dreibein-vektoren-rotation-abkuehlung', 'Dreibein: Geraden im Raum, Rotationsvolumen und Abkühlung',
        ['teil b', 'vektoren', 'gerade-im-raum', 'rotationskoerper', 'exponentialfunktion'], grade=12, diff=3, mins=25)
T.context = 'Ein Dreibein mit Topf steht über einer Feuerstelle; der horizontale Boden liegt in der $xy$-Ebene (Koordinaten in cm). Die Spitze ist $S = [[o.S]]$.'
T.mc('a1', 'B-HTL 2.3', 'Die Strecke $AS$ liegt auf $g: X = S + t \\cdot [[o.u]]$, der Standpunkt $A$ liegt am Boden. An $S$ hängt eine [[o.L]] cm lange Kette senkrecht nach unten bis $P$. Wie lauten $A$ und $P$?',
     '$A$: $z$-Koordinate $0$; $P = S - [[o.L]] \\cdot \\vec{e}_z$.', '$t = [[o.t]]$; $A = [[o.Ap]]$; $P = [[o.Pp]]$')
T.mc('a2', 'B-HTL 2.1', 'Mit welcher Formel lässt sich der Winkel $\\alpha = \\angle BSC$ aus den Streckenlängen berechnen?', 'Cosinussatz im Dreieck $BSC$.', '$\\alpha = \\arccos\\left(\\frac{\\overline{SB}^2 + \\overline{SC}^2 - \\overline{BC}^2}{2 \\cdot \\overline{SB} \\cdot \\overline{SC}}\\right)$')
T.mc('b1', 'B-HTL 4.5', 'Das Topfinnere entsteht durch Rotation von $y = \\frac{1}{[[o.kk]]} x^4$ um die $y$-Achse. Der Topf wird bis zur Höhe $y = [[o.h]]$ cm befüllt. Wie groß ist das Füllvolumen?',
     '$V = \\pi \\int_0^{[[o.h]]} x^2 \\, dy$ mit $x^2 = \\sqrt{[[o.kk]] y}$.', '$V \\approx [[o.Vf]]$ cm³')
T.mc('c1', 'B-HTL 3.2', 'Eine Suppe kühlt nach $T(t) = a \\cdot b^t$ ab ($t$ in min); $T(0) = [[o.T0]]$ °C, $T([[o.t1]]) = [[o.T1]]$ °C. Nach wie vielen Minuten beträgt die Temperatur [[o.Tz]] °C?',
     '$b = \\left(\\frac{[[o.T1]]}{[[o.T0]]}\\right)^{1/[[o.t1]]}$; $T(t) = [[o.Tz]]$ lösen.', '$b \\approx [[o.b]]$; $t \\approx [[o.tz]]$ min')
V = []
for (S, u), L, (kk, h), (T0, t1, T1, Tz) in grid([((37, 16, 108), (3, 4, 12)), ((40, 20, 120), (2, -3, 12)), ((30, 25, 96), (-4, 3, 12)), ((50, 10, 100), (2, 2, 10)), ((45, 30, 110), (-2, 4, 11))],
                                                [50, 40, 60, 45], [(500, 15), (400, 12), (600, 16), (300, 10), (800, 18)], [(80, 45, 6, 37), (90, 40, 10, 45), (85, 50, 8, 40), (75, 30, 12, 50)]):
    t = -S[2] / u[2]
    A = [S[i] + t * u[i] for i in range(3)]
    P = (S[0], S[1], S[2] - L)
    Vf = math.pi * math.sqrt(kk) * 2 / 3 * h ** 1.5
    b = (T1 / T0) ** (1 / t1)
    tz = math.log(Tz / T0) / math.log(b)
    V.append(dict(S=pt(*S), u=vec(*u), L=L, t=dm(round(t, 4)), Ap=pt(*A), Pp=pt(*P), kk=kk, h=h, Vf=r0(Vf), T0=T0, t1=t1, T1=T1, Tz=Tz, b=r4(b), tz=r1(tz),
                  a1A=f'$A = {pt(*A)}$; $P = {pt(*P)}$', a1B=f'$A = {pt(*[S[i] - t * u[i] for i in range(3)])}$; $P = {pt(*P)}$', a1C=f'$A = {pt(*A)}$; $P = {pt(S[0], S[1], L)}$', a1D=f'$A = {pt(S[0] - u[0], S[1] - u[1], 0)}$; $P = {pt(*P)}$',
                  a2A='$\\alpha = \\arccos\\left(\\frac{\\overline{SB}^2 + \\overline{SC}^2 - \\overline{BC}^2}{2 \\cdot \\overline{SB} \\cdot \\overline{SC}}\\right)$',
                  a2B='$\\alpha = \\arccos\\left(\\frac{\\overline{SB}^2 + \\overline{BC}^2 - \\overline{SC}^2}{2 \\cdot \\overline{SB} \\cdot \\overline{BC}}\\right)$',
                  a2C='$\\alpha = \\arccos\\left(\\frac{\\overline{BC}^2 - \\overline{SB}^2 - \\overline{SC}^2}{2 \\cdot \\overline{SB} \\cdot \\overline{SC}}\\right)$',
                  a2D='$\\alpha = \\arcsin\\left(\\frac{\\overline{BC}}{\\overline{SB} + \\overline{SC}}\\right)$',
                  b1A=f'$\\approx {r0(Vf)}$ cm³', b1B=f'$\\approx {r0(math.pi * (kk * h) ** 0.5 * h)}$ cm³', b1C=f'$\\approx {r0(math.pi * (kk * h) ** 0.5 * h / 3)}$ cm³', b1D=f'$\\approx {r0(math.pi * kk ** 0.25 * 0.8 * h ** 1.25)}$ cm³',
                  c1A=f'$\\approx {r1(tz)}$ min', c1B=f'$\\approx {r1(t1 * (T0 - Tz) / (T0 - T1))}$ min', c1C=f'$\\approx {r1(t1 * Tz / T0)}$ min', c1D=f'$\\approx {r1(math.log(Tz / T0) / math.log(T1 / T0))}$ min'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Kondensatoren und ihre Spannungen (2024-PT2)
T = Alt('bhs-2024-PT2-B-HTL-kondensatoren und ihre spannungen', 'kondensatoren-stichprobe-dgl-logskala', 'Kondensatoren und ihre Spannungen: Stichprobenmittelwerte, Vertrauensbereich und Aufladen',
        ['teil b', 'normalverteilung', 'stichprobenmittelwert', 'konfidenzintervall', 'differenzialgleichung', 'logarithmische-skala'], grade=12, diff=3, mins=25)
T.context = 'Kondensatoren sind elektrische Bauelemente; ihre Kapazität wird in Farad (F) angegeben.'
T.mc('a1', 'B-HTL 5.2', 'Die Kapazität ist normalverteilt mit $\\mu = [[o.mu]]$ pF und $\\sigma = [[o.sg]]$ pF. Die Dichte der Stichprobenmittelwerte hat Wendepunkte bei [[o.wl]] pF und [[o.wr]] pF. Wie groß sind $n$ und $1 - P([[o.lo]] \\le \\bar{X} \\le [[o.hi]])$?',
     'Wendepunkte bei $\\mu \\pm \\frac{\\sigma}{\\sqrt{n}}$.', '$n = [[o.n]]$; Wahrscheinlichkeit $\\approx [[o.P]]$')
T.mc('b1', 'B-HTL 5.3', 'Bei einer Stichprobe vom Umfang $n = [[o.m]]$ wurden $\\bar{x} = [[o.xq]]$ nF und $s_{n-1} = [[o.s]]$ nF ermittelt. Wie lautet der zweiseitige 95-%-Vertrauensbereich für $\\mu$?',
     '$\\bar{x} \\pm t_{[[o.df]];0{,}975} \\cdot \\frac{s}{\\sqrt{n}}$ mit $t_{[[o.df]];0{,}975} = [[o.tq]]$.', '$\\lbrack [[o.clo]]; [[o.chi]] \\rbrack$ nF')
T.mc('c1', 'B-HTL 4.6', 'Beim Aufladen ist die momentane Änderungsrate der Spannung $u$ direkt proportional zur Differenz zwischen Batteriespannung $U_0$ und $u$ (Faktor $k > 0$). Welche Differenzialgleichung beschreibt das?',
     'Änderungsrate $= \\frac{du}{dt}$.', '$\\frac{du}{dt} = k \\cdot (U_0 - u)$')
T.mc('d1', 'B-HTL 3.4', 'Beim Entladen ist der Graph von $u$ in einem ordinatenlogarithmischen Koordinatensystem eine Gerade durch $(0 \\mid [[o.u0]])$ und $([[o.t2]] \\mid [[o.u2]])$ ($t$ in ms, $u$ in V). Welche Funktionsgleichung trifft zu?',
     'Gerade bei logarithmischer $y$-Achse $\\Leftrightarrow$ Exponentialfunktion.', '$u(t) = [[o.u0]] \\cdot [[o.b]]^t$')
V = []
for (mu, sg, d), (dl, dr), (m, xq, s), (u0, t2, u2) in grid([(250, 6, 2), (100, 4, 1), (470, 9, 3), (330, 5, 1), (220, 8, 2)], [(1.5, 2), (1, 2), (2, 1), (1.5, 1)],
                                                           [(16, 47, 3.2), (10, 22, 1.8), (12, 33, 2.4), (20, 68, 4.1), (25, 100, 5.5)], [(10, 20, 5), (12, 50, 3), (9, 40, 2), (15, 30, 6)]):
    n = round((sg / d) ** 2)
    lo, hi = mu - dl * d, mu + dr * d
    P = 1 - (Phi(dr) - Phi(-dl))
    tq = T975[m - 1]
    hw = tq * s / math.sqrt(m)
    b = (u2 / u0) ** (1 / t2)
    V.append(dict(mu=mu, sg=sg, wl=mu - d, wr=mu + d, lo=dm(lo), hi=dm(hi), n=n, P=r4(P), m=m, xq=xq, s=dm(s), df=m - 1, tq=dm(tq), clo=r2(xq - hw), chi=r2(xq + hw), u0=u0, t2=t2, u2=u2, b=r4(b),
                  a1A=f'$n = {n}$; $\\approx {r4(P)}$', a1B=f'$n = {round(sg / d)}$; $\\approx {r4(1 - (Phi(dr * d / sg) - Phi(-dl * d / sg)))}$', a1C=f'$n = {n}$; $\\approx {r4(1 - P)}$', a1D=f'$n = {2 * n}$; $\\approx {r4(P / 2)}$',
                  b1A=f'$\\lbrack {r2(xq - hw)}; {r2(xq + hw)} \\rbrack$', b1B=f'$\\lbrack {r2(xq - 1.96 * s / math.sqrt(m))}; {r2(xq + 1.96 * s / math.sqrt(m))} \\rbrack$',
                  b1C=f'$\\lbrack {r2(xq - tq * s)}; {r2(xq + tq * s)} \\rbrack$', b1D=f'$\\lbrack {r2(xq - tq * s / m)}; {r2(xq + tq * s / m)} \\rbrack$',
                  c1A='$\\frac{du}{dt} = k \\cdot (U_0 - u)$', c1B='$\\frac{du}{dt} = k \\cdot u$', c1C='$\\frac{du}{dt} = k \\cdot u \\cdot (U_0 - u)$', c1D='$\\frac{du}{dt} = k \\cdot (u - U_0)$',
                  d1A=f'$u(t) = {u0} \\cdot {r4(b)}^t$', d1B=f'$u(t) = -{dm(round((u0 - u2) / t2, 4))} t + {u0}$', d1C=f'$u(t) = {u0} \\cdot t^{{{r4(b)}}}$', d1D=f'$u(t) = {u0} \\cdot \\sin({r4(b)} t)$'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Auf dem Eislaufplatz (2024-PT3)
T = Alt('bhs-2024-PT3-B-HTL-auf dem eislaufplatz', 'eislaufplatz-vektoren-konfidenzintervall', 'Auf dem Eislaufplatz: Vektoren, Winkel und Konfidenzintervalle',
        ['teil b', 'vektoren', 'einheitsvektor', 'winkel', 'konfidenzintervall'], grade=11, diff=2, mins=20)
T.context = 'Auf einem rechteckigen Eislaufplatz (Koordinaten in m) betritt man die Eisfläche im Punkt $E = [[o.E]]$.'
T.mc('a1', 'B-HTL 2.3', 'Tinas Weg wird durch $\\vec{a} = [[o.va]]$ und $\\vec{b} = [[o.vb]]$ beschrieben. Für $\\vec{c}$ gilt $\\vec{a} + \\vec{b} + \\vec{c} = \\vec{0}$. Wie lautet $\\vec{c}$?', '$\\vec{c} = -(\\vec{a} + \\vec{b})$.', '$\\vec{c} = [[o.vc]]$')
T.mc('a2', 'B-HTL 2.3', 'Felix bewegt sich von $E$ aus [[o.L]] m in Richtung $\\vec{d} = [[o.vd]]$ und gelangt zu $F$. Wie lautet $F$?', '$F = E + [[o.L]] \\cdot \\vec{d}_0$ mit $\\vec{d}_0 = \\frac{\\vec{d}}{|\\vec{d}|}$.', '$F = [[o.F]]$')
T.mc('a3', 'B-HTL 2.3', 'Für die Richtung $\\vec{v}$ von Max gilt $\\frac{\\vec{a} \\cdot \\vec{v}}{|\\vec{a}| \\cdot |\\vec{v}|} = [[o.cv]]$. Wie groß ist der von $\\vec{a}$ und $\\vec{v}$ eingeschlossene Winkel?', '$\\cos \\varphi = [[o.cv]]$.', '$\\varphi \\approx [[o.ph]]°$')
T.mc('b1', 'B-HTL 5.3', 'Zwei Stichproben liefern zum gleichen Konfidenzniveau die Konfidenzintervalle $\\lbrack [[o.l1]]; [[o.h1]] \\rbrack$ (Umfang $n_1$) und $\\lbrack [[o.l2]]; [[o.h2]] \\rbrack$ (Umfang $n_2$) in min. Welches Verhältnis $n_1 : n_2$ trifft zu?',
     'Intervallbreite $\\sim \\frac{1}{\\sqrt{n}}$.', '$n_1 : n_2 = [[o.r]]$')
T.mc('b2', 'B-HTL 5.3', 'Die Aufenthaltsdauer ist normalverteilt mit $\\sigma = [[o.sg]]$ min. Eine Stichprobe von $n = [[o.n]]$ Personen ergibt $\\bar{x} = [[o.xq]]$ min. Wie lautet das zweiseitige 95-%-Konfidenzintervall für $\\mu$?',
     '$\\bar{x} \\pm z_{0{,}975} \\cdot \\frac{\\sigma}{\\sqrt{n}}$, $z_{0{,}975} \\approx 1{,}96$.', '$\\lbrack [[o.clo]]; [[o.chi]] \\rbrack$ min')
DV = [((-3, 4), 12), ((4, 3), 10), ((-6, 8), 15), ((5, -12), 26), ((8, 6), 5), ((-12, 5), 13)]
RAT = [(10, 20, '4 : 1'), (20, 10, '1 : 4'), (10, 10 * math.sqrt(2), '2 : 1'), (20, 20 / math.sqrt(2), '1 : 2')]
V = []
for (E, va, vb), (vd, L), cv, (w1, w2, rr), (sg, n, xq) in grid([((30, 5), (-10, 15), (-12, -6)), ((20, 8), (8, 12), (-14, 4)), ((25, 4), (-6, 18), (-10, -8)), ((15, 10), (12, 6), (4, -15))],
                                                               DV, [0.25, 0.4, -0.3, 0.6, 0.15], RAT, [(15, 30, 92), (12, 25, 80), (20, 40, 105), (10, 36, 65)]):
    vc = (-(va[0] + vb[0]), -(va[1] + vb[1]))
    dl = math.hypot(*vd)
    F = (E[0] + L * vd[0] / dl, E[1] + L * vd[1] / dl)
    ph = math.degrees(math.acos(cv))
    c1 = 100
    l1, h1 = c1 - w1 / 2, c1 + w1 / 2
    c2 = 95
    l2, h2 = round(c2 - w2 / 2, 1), round(c2 + w2 / 2, 1)
    hw = 1.959964 * sg / math.sqrt(n)
    rats = ['4 : 1', '1 : 4', '2 : 1', '1 : 2', '1 : \\sqrt{2}']
    others = [x for x in rats if x != rr]
    V.append(dict(E=pt(*E), va=vec(*va), vb=vec(*vb), vc=vec(*vc), L=L, vd=vec(*vd), F=pt(*F), cv=dm(cv), ph=r2(ph), l1=dm(l1), h1=dm(h1), l2=dm(l2), h2=dm(h2), r=rr, sg=sg, n=n, xq=xq, clo=r2(xq - hw), chi=r2(xq + hw),
                  a1A=f'${vec(*vc)}$', a1B=f'${vec(va[0] + vb[0], va[1] + vb[1])}$', a1C=f'${vec(va[0] - vb[0], va[1] - vb[1])}$', a1D=f'${vec(vb[0] - va[0], vb[1] - va[1])}$',
                  a2A=f'$F = {pt(*F)}$', a2B=f'$F = {pt(E[0] + L * vd[0], E[1] + L * vd[1])}$', a2C=f'$F = {pt(E[0] + L * vd[0] / dl ** 2, E[1] + L * vd[1] / dl ** 2)}$', a2D=f'$F = {pt(E[0] - L * vd[0] / dl, E[1] - L * vd[1] / dl)}$',
                  a3A=f'$\\approx {r2(ph)}°$', a3B=f'$\\approx {r2(abs(90 - ph))}°$', a3C=f'$\\approx {r2(180 - ph)}°$', a3D=f'$\\approx {r2(math.degrees(math.atan(abs(cv))))}°$',
                  b1A=f'${rr}$', b1B=f'${others[0]}$', b1C=f'${others[1]}$', b1D=f'${others[3]}$',
                  b2A=f'$\\lbrack {r2(xq - hw)}; {r2(xq + hw)} \\rbrack$', b2B=f'$\\lbrack {r2(xq - 1.959964 * sg)}; {r2(xq + 1.959964 * sg)} \\rbrack$',
                  b2C=f'$\\lbrack {r2(xq - 1.644854 * sg / math.sqrt(n))}; {r2(xq + 1.644854 * sg / math.sqrt(n))} \\rbrack$', b2D=f'$\\lbrack {r2(xq - 1.959964 * sg / n)}; {r2(xq + 1.959964 * sg / n)} \\rbrack$'))
T.write(V)
