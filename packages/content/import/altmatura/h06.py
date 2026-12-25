"""Altmatura BHS, Nebentermin 1 2017 (2017-PT2) – Teil B: HUM (Grenzkosten und Grenzerlös, Pensionsvorsorge) und HTL
(Bügeleisen, Bewegte elektrische Ladungen, Sport und Gesundheit, Rolltreppen). Grafiken werden durch Angaben ersetzt."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(17062)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def eu(x, d=2):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', '{,}').replace(' ', '\\,')


def et(x, d=2):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')


def solve(f, lo, hi):
    for _ in range(200):
        m = (lo + hi) / 2
        if (f(lo) > 0) == (f(m) > 0):
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def roots(f, lo, hi, n=2000):
    out, h = [], (hi - lo) / n
    for i in range(n):
        a, b = lo + i * h, lo + (i + 1) * h
        if f(a) == 0 or (f(a) > 0) != (f(b) > 0):
            out.append(solve(f, a, b))
    return out


r1 = lambda v: dm(round(v, 1))
r2 = lambda v: dm(round(v, 2))

# ---------------------------------------------------------------- HUM 8 Grenzkosten und Grenzerlös
T = Alt('bhs-2017-PT2-B-HUM-grenzkosten und grenzerlös', 'grenzkosten-grenzerloes-flaeche', 'Grenzkosten und Grenzerlös: Änderungsraten und Fläche', ['teil b', 'grenzkosten', 'differenzenquotient', 'grenzerloes', 'integral'],
        grade=12, diff=3, mins=25)
T.context = 'Für ein Unternehmen gilt $K(x) = [[o.k3]] x^3 - [[o.k2]] x^2 + [[o.k1]] x + [[o.F]]$ ($x$ in ME, $K(x)$ in GE).'
T.mc('a1', 'B-HUM 4.1', 'Wie groß ist die mittlere Änderungsrate von $K$, wenn die Produktion von [[o.x1]] ME auf [[o.x2]] ME erhöht wird?', '$\\frac{K([[o.x2]]) - K([[o.x1]])}{[[o.x2]] - [[o.x1]]}$.',
     '$\\frac{[[o.Kx2]] - [[o.Kx1]]}{[[o.dx]]} = [[o.mr]]$ GE/ME')
T.mc('a2', 'B-HUM 4.1', 'Wie hoch sind die Grenzkosten bei [[o.x1]] ME, und was bedeuten sie?', '$K\'(x) = [[o.k33]] x^2 - [[o.k22]] x + [[o.k1]]$.',
     '$K\'([[o.x1]]) = [[o.Kd]]$ GE/ME: Eine Steigerung um 1 ME erhöht die Kosten um rund $[[o.Kd]]$ GE.')
T.mc('b1', 'B-HUM 4.4', 'Für $\\overline{K}(x) = a x^2 + b x + c + \\frac{d}{x}$ wurde $\\overline{K}\'(x) = 2 a x + b + \\frac{d}{x}$ gerechnet. Wie lautet die richtige Ableitung?', '$\\frac{d}{x} = d \\cdot x^{-1}$.',
     '$\\overline{K}\'(x) = 2 a x + b - \\frac{d}{x^2}$')
T.mc('c1', 'B-HUM 4.2', 'Eine lineare Grenzerlösfunktion $E\'$ hat den Achsenabschnitt [[o.p0]] GE/ME und die Nullstelle [[o.xN]] ME. Wie lautet $E\'$, und wie groß ist die Fläche unter $E\'$ von $0$ bis [[o.xa]] ME?',
     'Fläche = Erlös $E([[o.xa]])$ (Trapez).', '$E\'(x) = -\\frac{[[o.p0]]}{[[o.xN]]} x + [[o.p0]]$; Fläche $= [[o.A]]$: Bei [[o.xa]] ME beträgt der Erlös $[[o.A]]$ GE.')
T.mc('c2', 'B-HUM 4.2', 'Was bedeutet die Nullstelle von $E\'$ für die Erlösfunktion $E$?', 'Ableitung null.', 'Bei [[o.xN]] abgesetzten ME ist der Erlös maximal.')
V = []
for (k3, k2, k1, F), (x1, dx), (p0, xN, xa) in grid([(0.001, 0.115, 5.2, 50), (0.002, 0.15, 6, 40), (0.001, 0.12, 6.5, 60), (0.003, 0.2, 7, 45)], [(20, 5), (15, 5), (30, 10), (25, 5)],
                                                  [(8, 50, 20), (10, 40, 15), (6, 60, 25), (12, 80, 30)]):
    K = lambda x: k3 * x ** 3 - k2 * x ** 2 + k1 * x + F
    x2 = x1 + dx
    mr = (K(x2) - K(x1)) / dx
    Kd = 3 * k3 * x1 ** 2 - 2 * k2 * x1 + k1
    A = (p0 + p0 - p0 / xN * xa) * xa / 2
    V.append(dict(k3=dm(k3), k2=dm(k2), k1=dm(k1), F=F, x1=x1, x2=x2, dx=dx, Kx2=r2(K(x2)), Kx1=r2(K(x1)), mr=r2(mr), k33=dm(round(3 * k3, 3)), k22=dm(round(2 * k2, 3)), Kd=r2(Kd),
                  p0=p0, xN=xN, xa=xa, A=r2(A),
                  a1A=f'${r2(mr)}$ GE/ME', a1B=f'${r2(K(x2) - K(x1))}$ GE/ME', a1C=f'${r2(Kd)}$ GE/ME', a1D=f'${r2(K(x2) / x2)}$ GE/ME',
                  a2A=f'${r2(Kd)}$ GE/ME; Kostenzuwachs für die nächste ME', a2B=f'${r2(K(x1) / x1)}$ GE/ME; Kostenzuwachs für die nächste ME',
                  a2C=f'${r2(Kd)}$ GE/ME; Kosten pro Stück bei ${x1}$ ME', a2D=f'${r2(K(x1))}$ GE/ME; Kostenzuwachs für die nächste ME',
                  b1A='$2 a x + b - \\frac{d}{x^2}$', b1B='$2 a x + b + \\frac{d}{x^2}$', b1C='$2 a x + b - \\frac{d}{x}$', b1D='$2 a x + b$',
                  c1A=f'Fläche ${r2(A)}$ = Erlös bei ${xa}$ ME', c1B=f'Fläche ${r2(p0 * xa)}$ = Erlös bei ${xa}$ ME', c1C=f'Fläche ${r2(A)}$ = Gewinn bei ${xa}$ ME',
                  c1D=f'Fläche ${r2(p0 * xN / 2)}$ = Erlös bei ${xa}$ ME',
                  c2A='maximaler Erlös', c2B='Erlös ist null', c2C='maximaler Gewinn', c2D='Erlös nimmt ab dort zu'))
T.write(V)

# ---------------------------------------------------------------- HUM 10 Pensionsvorsorge
T = Alt('bhs-2017-PT2-B-HUM-pensionsvorsorge', 'pensionsvorsorge-rente-zinssatz', 'Pensionsvorsorge: Ansparen, Zinssatz und Auszahlung', ['teil b', 'finanzmathematik', 'rentenrechnung', 'zinseszins', 'aequivalenzprinzip'],
        grade=12, diff=3, mins=25)
T.context = 'Alexander spart für seine Pension (die Kapitalertragssteuer bleibt unberücksichtigt).'
T.mc('a1', 'B-HUM 3.4', 'Er zahlt [[o.n1]] Jahre lang monatlich vorschüssig € [[o.Rt]] auf ein mit $[[o.im]] \\%$ p. m. verzinstes Konto und lässt das Geld danach [[o.n2]] Jahre liegen. Wie hoch ist der Betrag am Ende?',
     'Vorschüssiger Endwert, dann aufzinsen.', '$[[o.R]] \\cdot q \\cdot \\frac{q^{[[o.m1]]} - 1}{q - 1} \\approx [[o.E1]]$; $\\cdot q^{[[o.m2]]} \\approx [[o.E]]$ €')
T.mc('b1', 'B-HUM 3.4', 'Durch Einzahlungen von € [[o.P0t]] sofort, € [[o.P1t]] nach [[o.t1]] Jahren und € [[o.P2t]] nach [[o.t2]] Jahren erhält er nach 40 Jahren € [[o.Kt]]. Welcher Jahreszinssatz liegt zugrunde?',
     'Alle Zahlungen auf das Jahr 40 aufzinsen und gleichsetzen.', '$[[o.K]] = [[o.P0]] (1 + i)^{40} + [[o.P1]] (1 + i)^{[[o.u1]]} + [[o.P2]] (1 + i)^{[[o.u2]]} \\Rightarrow i \\approx [[o.ib]] \\%$')
T.mc('c1', 'B-HUM 3.4', 'Von € [[o.Ct]] bei $[[o.ic]] \\%$ p. a. hebt er am Ende jedes Jahres € [[o.Wt]] ab. Wie oft kann er den vollen Betrag abheben?', 'Barwert einer nachschüssigen Rente.',
     '$n \\approx [[o.n]]$: [[o.nv]]-mal')
T.mc('c2', 'B-HUM 3.4', 'Warum bleibt das Kapital erhalten, wenn er jährlich nur € [[o.Zt]] abhebt?', 'Zinsen berechnen.', 'Der abgehobene Betrag entspricht genau den jährlichen Zinsen.')
V = []
for (n1, R_, im), (P0, P1, t1, P2, t2, K), (C, ic, W) in grid([(15, 400, 0.27), (20, 300, 0.25), (10, 500, 0.3), (12, 350, 0.2), (18, 250, 0.22)],
                                                            [(20000, 30000, 5, 40000, 15, 200000), (10000, 20000, 10, 30000, 20, 120000), (30000, 20000, 5, 20000, 10, 180000), (15000, 25000, 8, 35000, 18, 160000)],
                                                            [(200000, 2, 12000), (150000, 1.5, 10000), (250000, 2.5, 15000), (180000, 2, 11000)]):
    q = 1 + im / 100
    m1, n2 = 12 * n1, 40 - n1
    E1 = R_ * q * (q ** m1 - 1) / (q - 1)
    E = E1 * q ** (12 * n2)
    ib = solve(lambda i: P0 * (1 + i) ** 40 + P1 * (1 + i) ** (40 - t1) + P2 * (1 + i) ** (40 - t2) - K, 0.0001, 0.2) * 100
    qc = 1 + ic / 100
    n = -math.log(1 - C * ic / 100 / W) / math.log(qc)
    Z = C * ic / 100
    V.append(dict(n1=n1, Rt=R_, R=R_, im=dm(im), n2=n2, m1=m1, m2=12 * n2, E1=eu(E1), E=eu(E), P0t=et(P0, 0), P1t=et(P1, 0), P2t=et(P2, 0), t1=t1, t2=t2, Kt=et(K, 0), K=eu(K, 0), P0=eu(P0, 0),
                  P1=eu(P1, 0), P2=eu(P2, 0), u1=40 - t1, u2=40 - t2, ib=r2(ib), Ct=et(C, 0), ic=dm(ic), Wt=et(W, 0), n=r2(n), nv=math.floor(n), Zt=et(Z, 0),
                  a1A=f'$\\approx {eu(E)}$ €', a1B=f'$\\approx {eu(E / q)}$ €', a1C=f'$\\approx {eu(E1)}$ €', a1D=f'$\\approx {eu(R_ * m1 * q ** (12 * n2))}$ €',
                  b1A=f'$\\approx {r2(ib)} \\%$', b1B=f'$\\approx {r2(((K / (P0 + P1 + P2)) ** (1 / 40) - 1) * 100)} \\%$', b1C=f'$\\approx {r2((K - P0 - P1 - P2) / (P0 + P1 + P2) / 40 * 100)} \\%$',
                  b1D=f'$\\approx {r2(ib * 1.25)} \\%$',
                  c1A=f'${math.floor(n)}$-mal', c1B=f'${math.floor(n) + 1}$-mal', c1C=f'${math.floor(C / W)}$-mal' if math.floor(C / W) not in (math.floor(n), math.floor(n) + 1) else f'${math.floor(n) - 2}$-mal',
                  c1D=f'${math.floor(n) + 3}$-mal',
                  c2A='Abhebung = jährliche Zinsen', c2B='Abhebung kleiner als die Zinsen', c2C='Der Zinssatz steigt mit der Zeit', c2D='Das Kapital wird nachschüssig verzinst'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Bügeleisen
T = Alt('bhs-2017-PT2-B-HTL-bügeleisen', 'buegeleisen-kosten-erloes-gewinn', 'Bügeleisen: degressive Kosten, Betriebsoptimum und Gewinn', ['teil b', 'kostenfunktion', 'kruemmung', 'betriebsoptimum', 'erloesfunktion'],
        grade=12, diff=3, mins=25)
T.context = 'Für die Produktion von Bügeleisen gilt $K(x) = [[o.k3]] x^3 - [[o.k2]] x^2 + [[o.k1]] x + [[o.F]]$ ($x \\ge 0$ in ME, $K(x)$ in GE).'
T.mc('a1', 'B-HTL 4.3', 'Ein Kostenverlauf ist degressiv, wo der Graph negativ gekrümmt ist. In welchem Bereich ist der Kostenverlauf degressiv?', '$K\'\'(x) < 0$.', '$K\'\'(x) = [[o.k36]] x - [[o.k22]] < 0 \\Rightarrow x < [[o.xw]]$')
T.mc('b1', 'B-HTL 4.4', 'Bei welcher Produktionsmenge sind die Stückkosten minimal, und was gilt dort?', '$\\overline{K}\'(x) = 0$.', '$x_{opt} \\approx [[o.xo]]$ ME; $\\overline{K}(x_{opt}) = K\'(x_{opt}) \\approx [[o.Ko]]$ GE/ME')
T.mc('c1', 'B-HTL 4.2', 'Die Erlösfunktion $E(x) = a x^2 + b x$ hat die Nullstellen $0$ und [[o.xN]] und den Hochpunkt $([[o.xH]] \\mid [[o.Em]])$. Wie lautet $E$?', 'Nach unten offene Parabel: $a < 0$.',
     '$E(x) = [[o.a]] x^2 + [[o.b]] x$')
T.mc('c2', 'B-HTL 4.2', 'Für welche Produktionsmengen beträgt der Gewinn [[o.G0]] GE?', '$E(x) - K(x) = [[o.G0]]$ mit Technologie lösen.', '$x_1 \\approx [[o.g1]]$ ME, $x_2 \\approx [[o.g2]]$ ME')
V = []
for (k3, k2, k1, F), (xN, Em), G0 in grid([(0.001, 0.13, 6.2, 75), (0.001, 0.12, 6, 80), (0.002, 0.2, 8, 60), (0.001, 0.15, 7, 70), (0.0015, 0.14, 6.5, 65)],
                                          [(100, 250), (110, 242), (120, 300), (100, 220), (90, 225)], [50, 40, 30]):
    K = lambda x: k3 * x ** 3 - k2 * x ** 2 + k1 * x + F
    Kd = lambda x: 3 * k3 * x ** 2 - 2 * k2 * x + k1
    xw = k2 / (3 * k3)
    xo = solve(lambda x: 2 * k3 * x - k2 - F / x ** 2, 1, 500)
    a, b = -4 * Em / xN ** 2, 4 * Em / xN
    g = roots(lambda x: a * x * x + b * x - K(x) - G0, 0.01, xN)
    if len(g) != 2:
        continue
    V.append(dict(k3=dm(k3), k2=dm(k2), k1=dm(k1), F=F, k36=dm(round(6 * k3, 4)), k22=dm(round(2 * k2, 3)), xw=r1(xw), xo=r1(xo), Ko=r2(K(xo) / xo), xN=xN, xH=xN // 2, Em=Em, a=dm(round(a, 4)), b=dm(round(b, 2)),
                  G0=G0, g1=r1(g[0]), g2=r1(g[1]),
                  a1A=f'$[0; {r1(xw)}]$', a1B=f'$[{r1(xw)}; \\infty)$', a1C=f'$[0; {r1(xo)}]$', a1D=f'$[0; {r1(2 * xw)}]$',
                  b1A=f'$\\approx {r1(xo)}$ ME; $\\overline{{K}} = K\' \\approx {r2(K(xo) / xo)}$', b1B=f'$\\approx {r1(xw)}$ ME; $\\overline{{K}} = K\' \\approx {r2(Kd(xw))}$',
                  b1C=f'$\\approx {r1(xo)}$ ME; $\\overline{{K}} = K \\approx {r2(K(xo))}$', b1D=f'$\\approx {r1(xo)}$ ME; $K\' = 0$',
                  c1A=f'$E(x) = {dm(round(a, 4))} x^2 + {dm(round(b, 2))} x$', c1B=f'$E(x) = {dm(round(-a, 4))} x^2 - {dm(round(b, 2))} x$',
                  c1C=f'$E(x) = {dm(round(a / 4, 4))} x^2 + {dm(round(b / 2, 2))} x$', c1D=f'$E(x) = {dm(round(-Em / xN ** 2 * 2, 4))} x^2 + {dm(round(2 * Em / xN, 2))} x$',
                  c2A=f'$\\approx {r1(g[0])}$ und $\\approx {r1(g[1])}$ ME', c2B=f'$\\approx {r1(g[0])}$ und ${xN}$ ME', c2C=f'$\\approx {r1(g[1] - g[0])}$ und $\\approx {r1(g[1])}$ ME',
                  c2D=f'$\\approx {r1(g[0] + 5)}$ und $\\approx {r1(g[1] + 5)}$ ME'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Bewegte elektrische Ladungen
T = Alt('bhs-2017-PT2-B-HTL-bewegte elektrische ladungen', 'elektrische-ladungen-matrix-zeiger', 'Bewegte elektrische Ladungen: Matrix, Zeigerdiagramm und Skalarprodukt', ['teil b', 'matrix', 'gleichungssystem', 'zeigerdiagramm', 'skalarprodukt'],
        grade=12, diff=3, mins=25)
T.context = 'In der Elektrotechnik werden Ströme mit Gleichungssystemen und Zeigern beschrieben.'
T.mc('a1', 'B-HTL 2.3', 'In einem Netzwerk gilt $I_1 + I_2 = -I_3$, $[[o.p]] I_1 - [[o.q]] I_2 + [[o.r]] = 0$ und $[[o.s]] - [[o.u]] I_3 + [[o.w]] I_2 = 0$. Welche Matrixschreibweise $A \\cdot \\vec{I} = \\vec{c}$ ist richtig?',
     'Alle Unbekannten nach links, Konstanten nach rechts; Reihenfolge $I_1, I_2, I_3$.', '[[o.a1A]]')
T.mc('b1', 'B-HTL 2.4', 'Es gilt $i_1(t) = [[o.A1]] \\sin(100 \\pi t + [[o.f1]])$ und $i_2(t) = [[o.A2]] \\sin(100 \\pi t - [[o.f2]])$. Im Zeigerdiagramm wird die Amplitude des Gesamtstroms mit dem Cosinussatz $A = \\sqrt{[[o.A1]]^2 + [[o.A2]]^2 - 2 \\cdot [[o.A1]] \\cdot [[o.A2]] \\cos \\alpha}$ berechnet. Wie groß sind $\\alpha$ und $A$?',
     '$\\alpha$ ist der Winkel im Zeigerdreieck: $\\pi$ minus Phasendifferenz.', '$\\alpha = \\pi - [[o.dp]] \\approx [[o.al]]$ rad; $A \\approx [[o.A]]$ A')
T.mc('c1', 'B-HTL 2.2', 'Für welche Winkel $\\varphi$ (mit $0° \\le \\varphi \\le 180°$) ist das Skalarprodukt $\\vec{a} \\cdot \\vec{b} = |\\vec{a}| \\cdot |\\vec{b}| \\cdot \\cos \\varphi$ negativ, und was ist $|\\vec{b}| \\cos \\varphi$?',
     'Vorzeichen des Cosinus.', '[[o.c1A]]')
V = []
M = lambda r: '\\begin{pmatrix} ' + ' \\\\ '.join(' & '.join(str(v) for v in row) for row in r) + ' \\end{pmatrix}'
for (p, q, r, s, u, w), (A1, f1, A2, f2) in grid([(8, 4, 3, 2, 5, 4), (6, 3, 2, 4, 7, 2), (5, 2, 4, 3, 6, 5), (9, 5, 1, 6, 4, 3), (7, 6, 5, 1, 8, 2)],
                                               [(4, 0.75, 3, 0.5), (5, 0.6, 2, 0.4), (6, 0.3, 4, 0.8), (3, 1.0, 2, 0.2), (5, 0.9, 3, 0.7)]):
    eq = lambda A_, c_: f'${M(A_)} \\cdot \\begin{{pmatrix}} I_1 \\\\ I_2 \\\\ I_3 \\end{{pmatrix}} = {M([[c] for c in c_])}$'
    good = eq([[1, 1, 1], [p, -q, 0], [0, w, -u]], [0, -r, -s])
    dp = f1 + f2
    al = math.pi - dp
    A = math.sqrt(A1 ** 2 + A2 ** 2 - 2 * A1 * A2 * math.cos(al))
    V.append(dict(p=p, q=q, r=r, s=s, u=u, w=w, A1=A1, A2=A2, f1=dm(f1), f2=dm(f2), dp=dm(round(dp, 2)), al=r2(al), A=r2(A),
                  a1A=good, a1B=eq([[1, 1, 1], [p, -q, 0], [0, w, -u]], [0, r, s]), a1C=eq([[1, 1, -1], [p, -q, 0], [0, w, -u]], [0, -r, -s]), a1D=eq([[1, 1, 1], [p, -q, 0], [0, -u, w]], [0, -r, -s]),
                  b1A=f'$\\alpha \\approx {r2(al)}$; $A \\approx {r2(A)}$', b1B=f'$\\alpha \\approx {r2(dp)}$; $A \\approx {r2(math.sqrt(A1 ** 2 + A2 ** 2 - 2 * A1 * A2 * math.cos(dp)))}$',
                  b1C=f'$\\alpha \\approx {r2(al)}$; $A = {A1 + A2}$', b1D=f'$\\alpha \\approx {r2(abs(f1 - f2))}$; $A \\approx {r2(math.sqrt(A1 ** 2 + A2 ** 2))}$',
                  c1A='$90° < \\varphi \\le 180°$; Länge der Projektion von $\\vec{b}$ auf $\\vec{a}$ (mit Vorzeichen)', c1B='$0° \\le \\varphi < 90°$; Länge der Projektion von $\\vec{b}$ auf $\\vec{a}$', c1C='$90° < \\varphi \\le 180°$; Länge von $\\vec{a} - \\vec{b}$',
                  c1D='nur für $\\varphi = 180°$; Länge der Projektion von $\\vec{a}$ auf $\\vec{b}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Sport und Gesundheit
T = Alt('bhs-2017-PT2-B-HTL-sport und gesundheit', 'sport-gesundheit-golf-slackline', 'Sport und Gesundheit: Golfball, Vitalkapazität und Slackline', ['teil b', 'quadratische-funktion', 'winkelfunktionen', 'formeln', 'sinussatz'],
        grade=11, diff=3, mins=25)
T.context = 'Golfball: $h(t) = v_0 \\sin(\\alpha) \\cdot t - \\frac{g}{2} t^2$ ($t$ in s, $h$ in m, $g = 9{,}81$ m/s²); Schlagweite $w = \\frac{v_0^2}{g} \\sin(2\\alpha)$.'
T.mc('a1', 'B-HTL 3.3', 'Wann landet der Ball für $v_0 = [[o.v0]]$ m/s und $\\alpha = [[o.al]]°$ wieder auf dem Boden?', '$h(t) = 0$, $t \\ne 0$.', '$t = \\frac{2 v_0 \\sin \\alpha}{g} \\approx [[o.tl]]$ s')
T.mc('a2', 'A3 3.8', 'Wie ändert sich die Schlagweite bei konstantem $\\alpha$, wenn $v_0$ [[o.kw]] wird?', '$w$ ist proportional zu $v_0^2$.', 'Sie wird [[o.k2w]].')
T.mc('b1', 'A1 1.2', 'Für den Sollwert der Vitalkapazität gilt $V_m = ([[o.c0]] - [[o.c1]] x) \\cdot y$ ($x$ Alter in Jahren, $y$ Größe in cm, $V_m$ in cm³). Um wie viel sinkt $V_m$ für einen [[o.y]] cm großen Mann in [[o.dj]] Jahren?',
     '$\\Delta V = [[o.c1]] \\cdot [[o.dj]] \\cdot [[o.y]]$ cm³.', '$\\approx [[o.dV]]$ L')
T.mc('c1', 'B-HTL 2.1', 'Eine Person ($F_G = [[o.FG]]$ N) steht auf einer Slackline. Im Kräfteparallelogramm schließen die Seilkräfte mit der Vertikalen die Winkel $\\alpha = [[o.a]]°$ ($F_1$) und $\\beta = [[o.b]]°$ ($F_2$) ein. Wie groß ist $F_2$?',
     'Sinussatz: $\\frac{F_2}{\\sin \\alpha} = \\frac{F_G}{\\sin(180° - \\alpha - \\beta)}$.', '$F_2 = \\frac{[[o.FG]] \\cdot \\sin([[o.a]]°)}{\\sin([[o.gm]]°)} \\approx [[o.F2]]$ N')
V = []
for (v0, al), (k, kw, k2w), (c0, c1, y, dj), (FG, a, b) in grid([(60, 30), (50, 35), (40, 25), (55, 40), (45, 20)], [(3, 'verdreifacht', 'verneunfacht'), (2, 'verdoppelt', 'vervierfacht'), (4, 'vervierfacht', 'versechzehnfacht')],
                                                               [(27.63, 0.112, 180, 10), (27.63, 0.112, 175, 15), (27.63, 0.112, 190, 20), (27.63, 0.112, 170, 5)], [(588.6, 82, 75), (686.7, 80, 78), (784.8, 84, 72), (637.65, 79, 81)]):
    tl = 2 * v0 * math.sin(math.radians(al)) / 9.81
    dV = c1 * dj * y / 1000
    gm = 180 - a - b
    F2 = FG * math.sin(math.radians(a)) / math.sin(math.radians(gm))
    F1 = FG * math.sin(math.radians(b)) / math.sin(math.radians(gm))
    w = {2: 'verdoppelt', 3: 'verdreifacht', 4: 'vervierfacht'}
    V.append(dict(v0=v0, al=al, tl=r2(tl), kw=kw, k2w=k2w, c0=dm(c0), c1=dm(c1), y=y, dj=dj, dV=dm(round(dV, 4)), FG=dm(FG), a=a, b=b, gm=gm, F2=dm(round(F2)),
                  a1A=f'$\\approx {r2(tl)}$ s', a1B=f'$\\approx {r2(tl / 2)}$ s', a1C=f'$\\approx {r2(2 * v0 * math.cos(math.radians(al)) / 9.81)}$ s', a1D=f'$\\approx {r2(v0 * math.sin(math.radians(al)) / 9.81 * 4)}$ s',
                  a2A=k2w, a2B=kw, a2C='versechsfacht' if k != 3 else 'verachtzehnfacht', a2D='halbiert',
                  b1A=f'$\\approx {dm(round(dV, 4))}$ L', b1B=f'$\\approx {dm(round(dV * 1000, 1))}$ L', b1C=f'$\\approx {dm(round(c1 * y / 1000, 4))}$ L', b1D=f'$\\approx {dm(round(dV * 10, 3))}$ L',
                  c1A=f'$\\approx {dm(round(F2))}$ N', c1B=f'$\\approx {dm(round(F1))}$ N', c1C=f'$\\approx {dm(round(FG / math.sin(math.radians(gm))))}$ N',
                  c1D=f'$\\approx {dm(round(FG / 2 / math.cos(math.radians((a + b) / 2))))}$ N'))
T.write(V)

# ---------------------------------------------------------------- HTL 10 Rolltreppen
T = Alt('bhs-2017-PT2-B-HTL-rolltreppen', 'rolltreppen-parabel-knickfrei', 'Rolltreppen: knickfreie Übergänge und Steigungswinkel', ['teil b', 'quadratische-funktion', 'gleichungssystem', 'ableitung', 'winkelfunktionen'],
        grade=12, diff=3, mins=25)
T.context = ('Eine Rolltreppe besteht aus dem Parabelstück $g(x) = \\frac{1}{[[o.c]]} x^2$ (von $A = (0 \\mid 0)$ bis $B$), einem geraden Stück von $B$ bis $C$ (bei $x = [[o.xC]]$) und dem Parabelstück $h(x) = a x^2 + b x + c$ bis $D = ([[o.xD]] \\mid [[o.yD]])$ '
             '(Angaben in cm). Die Übergänge sind knickfrei.')
T.mc('a1', 'B-HTL 3.3', 'In $B$ hat $g$ eine Steigung von [[o.pc]] %. Bei welchem $x$ liegt $B$?', '$g\'(x) = \\frac{2}{[[o.c]]} x$.', '$\\frac{2}{[[o.c]]} x = [[o.m]] \\Rightarrow x_B = [[o.xB]]$')
T.mc('a2', 'B-HTL 3.2', 'In $D$ verläuft die Rolltreppe waagrecht. Welches Gleichungssystem liefert die Koeffizienten von $h$?', 'Funktionswert in $D$, Steigung in $D$ und in $C$.',
     '$h([[o.xD]]) = [[o.yD]]$, $h\'([[o.xD]]) = 0$, $h\'([[o.xC]]) = [[o.m]]$')
T.mc('b1', 'A2 2.6', 'Eine Treppe überwindet die Höhe [[o.ht]] auf der horizontalen Länge [[o.bt]]; beim Umbau wird ein waagrechter Treppenabsatz der Länge $a$ eingebaut. Wie lautet der neue Steigungswinkel $\\beta$, und wann ist $\\beta < 45°$?',
     'Die Stufen verteilen sich auf die Länge $b - a$.', '$\\beta = \\arctan\\left(\\frac{h}{b - a}\\right)$; $\\beta < 45°$ für $a < b - h$')
T.mc('c1', 'B-HTL 4.6', 'In einem $v$-$t$-Diagramm sind die Flächen unter $v_1$ auf $[t_0; t_1]$ und unter $v_2$ auf $[t_0; t_2]$ gleich groß. Was bedeutet das?', 'Fläche unter der Geschwindigkeitskurve = Weg.',
     'Die Stufen beider Rolltreppen legen in den jeweiligen Zeitintervallen den gleichen Weg zurück.')
V = []
for c, m, (xC, dx), (ht, bt) in grid([360, 400, 300, 320, 480], [0.5, 0.6, 0.4, 0.75], [(490, 90), (450, 80), (520, 100), (400, 120)], [('$h$', '$b$')]):
    xB = m * c / 2
    yB = m * xB / 2
    xD = xC + dx
    yD = yB + m * (xC - xB) + m * dx / 2
    if xB >= xC or abs(xB - round(xB, 1)) > 1e-9:
        continue
    V.append(dict(c=c, xC=xC, xD=xD, yD=dm(round(yD, 2)), pc=round(m * 100), m=dm(m), xB=dm(xB), ht=ht, bt=bt,
                  a1A=f'$x_B = {dm(xB)}$', a1B=f'$x_B = {dm(m * c)}$', a1C=f'$x_B = {dm(round(math.sqrt(m * c), 2))}$', a1D=f'$x_B = {dm(m * c / 4)}$',
                  a2A=f'$h({xD}) = {dm(round(yD, 2))}$, $h\'({xD}) = 0$, $h\'({xC}) = {dm(m)}$', a2B=f'$h({xD}) = {dm(round(yD, 2))}$, $h({xC}) = 0$, $h\'({xC}) = {dm(m)}$',
                  a2C=f'$h({xD}) = {dm(round(yD, 2))}$, $h\'({xD}) = {dm(m)}$, $h\'({xC}) = 0$', a2D=f'$h({xD}) = 0$, $h\'({xD}) = {dm(round(yD, 2))}$, $h\'({xC}) = {dm(m)}$',
                  b1A='$\\arctan\\left(\\frac{h}{b - a}\\right)$; $a < b - h$', b1B='$\\arctan\\left(\\frac{b - a}{h}\\right)$; $a < b - h$', b1C='$\\arctan\\left(\\frac{h}{b - a}\\right)$; $a > b - h$',
                  b1D='$\\arcsin\\left(\\frac{h}{b - a}\\right)$; $a < h$',
                  c1A='gleicher Weg', c1B='gleiche Endgeschwindigkeit', c1C='gleiche Beschleunigung', c1D='gleiche Fahrzeit'))
T.write(V)
