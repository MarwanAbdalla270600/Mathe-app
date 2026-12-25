"""Altmatura BHS, Nebentermin 1 2016 (2016-PT2) – Teil B: HUM (Aufgaben 6–8) und HTL (Statuen und Skulpturen,
Lichtwellenleiter, Skispringen). Diagramme werden durch Kennwerte bzw. Gleichungen ersetzt."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(16081)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def eu(x, d=2):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', '{,}').replace(' ', '\\,')


def et(x, d=2):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')


def binom_ge(n, p, k):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


# ---------------------------------------------------------------- HUM 6 Ansparpläne
T = Alt('bhs-2016-PT2-B-HUM-ansparpläne', 'ansparplaene-zinseszins-rate', 'Ansparpläne: Endwert, Restbetrag und Monatsrate', ['teil b', 'finanzmathematik', 'zinseszins', 'rentenrechnung'],
        grade=11, diff=3, mins=25)
T.context = 'Mehrere Personen sparen Geld an; die Kapitalertragsteuer wird nicht berücksichtigt.'
T.mc('a1', 'B-HUM 3.2', 'Ein Betrag $B$ wird $n$ Jahre lang mit dem Jahreszinssatz $i$ angelegt und wächst auf $E$. Wie lautet $i$?', '$E = B \\cdot (1 + i)^n$ umformen.', '$i = \\sqrt[n]{\\frac{E}{B}} - 1$')
T.mc('b1', 'B-HUM 3.2', 'Auf einem Konto sollen in [[o.N]] Jahren € [[o.Zt]] angespart sein: sofort € [[o.P0t]], nach 1 Jahr € [[o.P1t]] und nach [[o.N1]] Jahren der Restbetrag $R$ ($[[o.i]] \\%$ p. a.). Wie groß ist $R$?',
     'Alle Zahlungen auf den Zeitpunkt [[o.N]] aufzinsen.', '$[[o.P0]] \\cdot [[o.q]]^{[[o.N]]} + [[o.P1]] \\cdot [[o.q]]^{[[o.N1]]} + R \\cdot [[o.q]] = [[o.Z]] \\Rightarrow R \\approx [[o.Rb]]$ €')
T.mc('c1', 'B-HUM 3.1', 'Welcher Ansparplan wird durch $[[o.c0]] \\cdot [[o.cq]]^{[[o.cn]]} + [[o.c1]] \\cdot [[o.cq]]^{[[o.cm]]} \\approx [[o.cE]]$ beschrieben?', 'Exponent = Verzinsungsdauer.', '[[o.c1A]]')
T.mc('d1', 'B-HUM 3.3', 'In 2 Jahren sollen € [[o.Dt]] angespart sein; derzeit sind € [[o.D0t]] vorhanden. Der Rest wird mit gleichbleibenden Beträgen am Ende jedes Monats bei $[[o.im]] \\%$ p. m. angespart. Wie hoch ist ein Monatsbetrag?',
     'Endwert der Ersparnisse plus Endwert der nachschüssigen Rente.', '$[[o.D0]] \\cdot [[o.qm]]^{24} + R \\cdot \\frac{[[o.qm]]^{24} - 1}{[[o.imd]]} = [[o.D]] \\Rightarrow R \\approx [[o.Rd]]$ € (ohne Zinsen: $[[o.R0]]$ €)')
V = []
for (N, Z, P0, P1), i, (c0, c1, cp, cn, cm), (D, D0, im) in grid([(4, 4000, 1000, 1500), (5, 6000, 2000, 1500), (4, 5000, 1500, 2000), (6, 8000, 2000, 2500)], [3, 2.5, 2, 3.5],
                                                                [(5000, 1000, 3.5, 5, 2), (3000, 2000, 2.5, 6, 3), (8000, 1500, 3, 4, 1), (4000, 4000, 2, 8, 4)],
                                                                [(10000, 4000, 0.25), (12000, 3000, 0.2), (8000, 2000, 0.3), (15000, 6000, 0.25)]):
    q = 1 + i / 100
    N1 = N - 1
    Rb = (Z - P0 * q ** N - P1 * q ** N1) / q
    cq = 1 + cp / 100
    cE = c0 * cq ** cn + c1 * cq ** cm
    qm = 1 + im / 100
    Rd = (D - D0 * qm ** 24) * (im / 100) / (qm ** 24 - 1)
    V.append(dict(N=N, N1=N1, Zt=et(Z, 0), Z=eu(Z, 0), P0t=et(P0, 0), P0=eu(P0, 0), P1t=et(P1, 0), P1=eu(P1, 0), i=dm(i), q=dm(q), Rb=eu(Rb),
                  c0=eu(c0, 0), c1=eu(c1, 0), cq=dm(cq), cn=cn, cm=cm, cE=eu(cE),
                  Dt=et(D, 0), D=eu(D, 0), D0t=et(D0, 0), D0=eu(D0, 0), im=dm(im), imd=dm(im / 100), qm=dm(qm), Rd=eu(Rd), R0=eu((D - D0) / 24),
                  a1A='$i = \\sqrt[n]{\\frac{E}{B}} - 1$', a1B='$i = \\frac{E}{B \\cdot n} - 1$', a1C='$i = \\sqrt[n]{E - B}$', a1D='$i = \\left(\\frac{E}{B}\\right)^n - 1$',
                  b1A=f'$\\approx {eu(Rb)}$ €', b1B=f'$\\approx {eu(Z - P0 - P1)}$ €', b1C=f'$\\approx {eu(Z - P0 * q ** N - P1 * q ** N1)}$ €', b1D=f'$\\approx {eu((Z - P0 - P1) / q ** N)}$ €',
                  c1A=f'€ {et(c0, 0)} werden {cn} Perioden zu ${dm(cp)} \\%$ verzinst; nach {cn - cm} Perioden kommen € {et(c1, 0)} dazu; Endwert € {et(cE)}.',
                  c1B=f'€ {et(c0, 0)} werden {cm} Perioden zu ${dm(cp)} \\%$ verzinst; nach {cm} Perioden kommen € {et(c1, 0)} dazu; Endwert € {et(cE)}.',
                  c1C=f'€ {et(c0, 0)} werden {cn} Perioden zu ${dm(round(cq, 3))} \\%$ verzinst; € {et(c1, 0)} werden sofort dazugelegt; Endwert € {et(cE)}.',
                  c1D=f'€ {et(c0 + c1, 0)} werden {cn + cm} Perioden zu ${dm(cp)} \\%$ verzinst; Endwert € {et(cE)}.',
                  d1A=f'$\\approx {eu(Rd)}$ €', d1B=f'$\\approx {eu((D - D0) / 24)}$ €', d1C=f'$\\approx {eu(D * (im / 100) / (qm ** 24 - 1))}$ €', d1D=f'$\\approx {eu((D - D0) * (im / 100) / (qm ** 24 - 1))}$ €'))
T.write(V)

# ---------------------------------------------------------------- HUM 7 Kreativ-Workshop
T = Alt('bhs-2016-PT2-B-HUM-kreativ workshop', 'kreativ-workshop-preis-gewinn', 'Kreativ-Workshop: Preisfunktion, Gewinn und Break-even',
        ['teil b', 'preisfunktion', 'nachfrage', 'gewinnfunktion', 'break-even'], grade=11, diff=2, mins=25)
T.context = 'Ein Kulturverband bietet Kinder-Workshops an ($x$ … Anzahl der teilnehmenden Personen, Preise und Kosten in €).'
T.mc('a1', 'B-HUM 4.1', 'Bei € [[o.pa]] pro Kind würden [[o.xa]] Kinder buchen, bei € [[o.pb]] nur [[o.xb]]. Wie lautet die lineare Preisfunktion der Nachfrage?', 'Gerade durch $([[o.xa]] \\mid [[o.pa]])$ und $([[o.xb]] \\mid [[o.pb]])$.',
     '$p(x) = [[o.k]] x + [[o.d]]$')
T.mc('b1', 'B-HUM 4.2', 'Für einen anderen Workshop gilt $p(x) = -[[o.s]] x + [[o.h]]$. Wie groß sind Höchstpreis und Sättigungsmenge?', 'Höchstpreis: $p(0)$; Sättigungsmenge: $p(x) = 0$.',
     'Höchstpreis € $[[o.h]]$, Sättigungsmenge $[[o.xs]]$ Personen')
T.mc('c1', 'B-HUM 4.2', 'Die Kosten sind $K(x) = [[o.ka]] x^2 + [[o.kb]] x + [[o.kc]]$, der Preis beträgt € [[o.pr]] pro Person. Ab wie vielen Personen wird Gewinn erzielt?', '$G(x) = [[o.pr]] x - K(x) = 0$.',
     '$G(x) = -[[o.ka]] x^2 + [[o.gb]] x - [[o.kc]] = 0 \\Rightarrow x \\approx [[o.xbe]]$: ab [[o.xc]] Personen')
T.mc('d1', 'B-HUM 4.2', 'Wie verändern sich die beiden Gewinngrenzen, wenn die Fixkosten steigen?', '$G$ wird nach unten verschoben.', 'Die untere Gewinngrenze steigt, die obere sinkt – der Gewinnbereich wird schmäler.')
V = []
for (pa, xa, pb, xb), (s, h), (ka, kb, kc, pr) in grid([(23, 1050, 27, 990), (20, 900, 25, 800), (30, 1200, 34, 1100), (18, 700, 21, 640)], [(0.5, 220), (0.4, 180), (0.8, 240), (0.25, 150)],
                                                     [(0.01, 35, 4800, 129), (0.02, 40, 3000, 110), (0.01, 30, 6000, 120), (0.015, 25, 4000, 95)]):
    k = (pb - pa) / (xb - xa)
    d = pa - k * xa
    from fractions import Fraction as Fr
    kf = Fr(pb - pa, xb - xa)
    ktex = f'-\\frac{{{abs(kf.numerator)}}}{{{kf.denominator}}}' if kf.denominator != 1 else str(kf.numerator)
    gb = pr - kb
    xbe = (gb - math.sqrt(gb * gb - 4 * ka * kc)) / (2 * ka)
    V.append(dict(pa=pa, xa=tt(xa) if False else f'{xa:,}'.replace(',', '.'), pb=pb, xb=f'{xb:,}'.replace(',', '.'), k=ktex, d=dm(round(d, 2)), s=dm(s), h=h, xs=dm(h / s), ka=dm(ka), kb=kb,
                  kc=eu(kc, 0), pr=pr, gb=gb, xbe=dm(round(xbe, 1)), xc=math.ceil(xbe),
                  a1A=f'$p(x) = {ktex} x + {dm(round(d, 2))}$', a1B=f'$p(x) = {ktex[1:] if ktex.startswith("-") else "-" + ktex} x + {dm(round(pa - (-k) * xa, 2))}$',
                  a1C=f'$p(x) = {ktex} x + {pa}$', a1D=f'$p(x) = {dm(round(1 / k, 2))} x + {dm(round(xa - pa / k, 2))}$',
                  b1A=f'€ ${h}$; ${dm(h / s)}$ Personen', b1B=f'€ ${dm(h / s)}$; ${h}$ Personen', b1C=f'€ ${h}$; ${dm(h * s)}$ Personen', b1D=f'€ ${dm(h / 2)}$; ${dm(h / s / 2)}$ Personen',
                  c1A=f'ab ${math.ceil(xbe)}$ Personen', c1B=f'ab ${math.ceil(kc / pr)}$ Personen', c1C=f'ab ${math.ceil(kc / gb) + (1 if math.ceil(kc / gb) == math.ceil(xbe) else 0)}$ Personen',
                  c1D=f'ab ${math.ceil((gb + math.sqrt(gb * gb - 4 * ka * kc)) / (2 * ka))}$ Personen',
                  d1A='untere steigt, obere sinkt', d1B='beide steigen', d1C='beide sinken', d1D='untere sinkt, obere steigt'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Blutgruppen
T = Alt('bhs-2016-PT2-B-HUM-blutgruppen', 'blutgruppen-kreisdiagramm-binomial', 'Blutgruppen: Kreisdiagramm, Binomialverteilung und Baumdiagramm',
        ['teil b', 'kreisdiagramm', 'binomialverteilung', 'baumdiagramm', 'wahrscheinlichkeit'], grade=11, diff=2, mins=25)
T.context = ('In einem Land kommen die Blutgruppen mit folgenden relativen Häufigkeiten vor: 0: [[o.p0]] %, A: [[o.pA]] %, B: [[o.pB]] %, AB: [[o.pAB]] %. '
             '[[o.rh]] % aller Personen sind Rhesus-positiv, unabhängig von der Blutgruppe.')
T.mc('a1', 'A5 5.1', 'Welchen Winkel hat der Sektor der Blutgruppe [[o.g]] in einem Kreisdiagramm?', 'Anteil mal 360°.', '$[[o.pgd]] \\cdot 360° = [[o.w]]°$')
T.mc('b1', ['A5 5.5', 'B-HUM 5.1'], 'Mit welcher Wahrscheinlichkeit haben in einer Zufallsstichprobe von [[o.n]] Personen mindestens [[o.k]] Personen die Blutgruppe 0?', 'Binomialverteilung mit $p = [[o.p0d]]$.',
     '$P(X \\ge [[o.k]]) = 1 - P(X \\le [[o.km]]) \\approx [[o.P]]$')
T.mc('c1', 'A5 5.4', 'Mit welcher Wahrscheinlichkeit hat eine zufällig ausgewählte Person die Blutgruppe [[o.g2]] und ist Rhesus-negativ?', 'Pfadregel.', '$[[o.pg2]] \\cdot [[o.rn]] = [[o.Pc]]$')
T.mc('c2', 'A5 5.4', 'Welches Ereignis beschreibt $[[o.pAd]] \\cdot [[o.rhd]] + [[o.pABd]] \\cdot [[o.rhd]]$?', 'Welche Pfade werden addiert?', 'Die Person hat Blutgruppe A oder AB und ist Rhesus-positiv.')
V = []
for (p0, pA, pB, pAB), rh, n, k, g, g2 in grid([(37, 41, 15, 7), (41, 43, 11, 5), (45, 40, 11, 4), (35, 42, 16, 7)], [85, 84, 82], [25, 20, 30], [9, 7, 10], ['A', 'B', 'AB', '0'], ['B', 'AB', 'A']):
    G = {'0': p0, 'A': pA, 'B': pB, 'AB': pAB}
    P = binom_ge(n, p0 / 100, k)
    rn = (100 - rh) / 100
    V.append(dict(p0=p0, pA=pA, pB=pB, pAB=pAB, rh=rh, g=g, pgd=dm(G[g] / 100), w=dm(round(G[g] * 3.6, 1)), n=n, k=k, km=k - 1, p0d=dm(p0 / 100), P=dm(round(P, 4)),
                  g2=g2, pg2=dm(G[g2] / 100), rn=dm(rn), Pc=dm(round(G[g2] / 100 * rn, 4)), pAd=dm(pA / 100), pABd=dm(pAB / 100), rhd=dm(rh / 100),
                  a1A=f'${dm(round(G[g] * 3.6, 1))}°$', a1B=f'${dm(G[g])}°$', a1C=f'${dm(round(G[g] * 1.8, 1))}°$', a1D=f'${dm(round(360 / G[g], 1))}°$',
                  b1A=f'$\\approx {dm(round(P, 4))}$', b1B=f'$\\approx {dm(round(1 - P, 4))}$', b1C=f'$\\approx {dm(round(binom_ge(n, p0 / 100, k + 1), 4))}$',
                  b1D=f'$\\approx {dm(round(math.comb(n, k) * (p0 / 100) ** k * (1 - p0 / 100) ** (n - k), 4))}$',
                  c1A=f'${dm(round(G[g2] / 100 * rn, 4))}$', c1B=f'${dm(round(G[g2] / 100 * rh / 100, 4))}$', c1C=f'${dm(round(G[g2] / 100 + rn, 4))}$', c1D=f'${dm(round(rn, 4))}$',
                  c2A='Blutgruppe A oder AB und Rhesus-positiv', c2B='Blutgruppe A und AB und Rhesus-positiv', c2C='Blutgruppe A oder AB oder Rhesus-positiv', c2D='Blutgruppe A oder AB und Rhesus-negativ'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Statuen und Skulpturen
T = Alt('bhs-2016-PT2-B-HTL-statuen und skulpturen', 'statuen-hoehenwinkel-rotationskoerper', 'Statuen und Skulpturen: Höhenwinkel und Rotationskörper',
        ['teil b', 'sinussatz', 'trigonometrie', 'rotationsvolumen', 'extremwert'], grade=12, diff=4, mins=25)
T.context = ('Ein Denkmal wird vermessen: Von einem Punkt aus erscheint die Spitze unter dem Höhenwinkel $\\alpha = [[o.al]]°$, von einem um $[[o.d]]$ m weiter entfernten Punkt '
             '(auf derselben waagrechten Linie) unter $\\beta = [[o.be]]°$. Ein Abschlusselement aus Marmor (Dichte $2{,}7$ kg/dm³) entsteht durch Rotation von $f(x) = [[o.f0]] - \\frac{x}{2} - \\sin(x)$, $0 \\le x \\le 5$ (in dm), um die $x$-Achse.')
T.mc('a1', 'B-HTL 2.1', 'Wie hoch liegt die Spitze über der Messlinie?', 'Dreieck mit dem Winkel $\\alpha - \\beta$ an der Spitze; Sinussatz.',
     '$z = \\frac{[[o.d]] \\cdot \\sin([[o.be]]°)}{\\sin([[o.al]]° - [[o.be]]°)} \\approx [[o.z]]$ m, Höhe $= z \\cdot \\sin([[o.al]]°) \\approx [[o.h]]$ m')
T.mc('b1', 'B-HTL 4.4', 'Wie bestimmt man die Entfernung mit dem größtmöglichen Sehwinkel $\\varphi(x)$, wenn eine Funktionsgleichung bekannt ist?', 'Extremstelle.',
     '$\\varphi\'(x) = 0$ lösen und die Lösung im betrachteten Intervall als Maximumstelle nachweisen (z. B. $\\varphi\'\'(x) < 0$).')
T.mc('c1', 'B-HTL 4.5', 'Welche Masse hat das Abschlusselement?', '$V = \\pi \\int_0^5 f(x)^2\\,\\mathrm{d}x$.', '$V \\approx [[o.V]]$ dm³, Masse $\\approx [[o.m]]$ kg')
V = []
for (al, be), d, f0 in grid([(45.38, 38.19), (50, 40), (42, 35), (55, 45), (48.5, 39)], [3.4, 4, 5, 6], [4, 4.5, 5]):
    z = d * math.sin(math.radians(be)) / math.sin(math.radians(al - be))
    h = z * math.sin(math.radians(al))
    f = lambda x: f0 - x / 2 - math.sin(x)
    Vv = math.pi * simpson(lambda x: f(x) ** 2, 0, 5)
    V.append(dict(al=dm(al), be=dm(be), d=dm(d), z=dm(round(z, 2)), h=dm(round(h, 2)), f0=dm(f0), V=dm(round(Vv, 2)), m=dm(round(2.7 * Vv, 1)),
                  a1A=f'$\\approx {dm(round(h, 2))}$ m', a1B=f'$\\approx {dm(round(z, 2))}$ m', a1C=f'$\\approx {dm(round(d * math.tan(math.radians(al)), 2))}$ m',
                  a1D=f'$\\approx {dm(round(z * math.sin(math.radians(be)), 2))}$ m',
                  b1A='$\\varphi\'(x) = 0$ lösen, Maximum nachweisen', b1B='$\\varphi(x) = 0$ lösen', b1C='$\\varphi\'\'(x) = 0$ lösen', b1D='den Funktionswert am rechten Rand berechnen',
                  c1A=f'$\\approx {dm(round(2.7 * Vv, 1))}$ kg', c1B=f'$\\approx {dm(round(Vv, 1))}$ kg', c1C=f'$\\approx {dm(round(2.7 * simpson(f, 0, 5), 1))}$ kg',
                  c1D=f'$\\approx {dm(round(2.7 * math.pi * simpson(f, 0, 5), 1))}$ kg'))
T.write(V)

# ---------------------------------------------------------------- HTL 6 Lichtwellenleiter
T = Alt('bhs-2016-PT2-B-HTL-lichtwellenleiter', 'lichtwellenleiter-daempfung-dgl', 'Lichtwellenleiter: Intensität und Dämpfung', ['teil b', 'differentialgleichung', 'exponentialfunktion', 'logarithmus', 'dezibel'],
        grade=13, diff=3, mins=25)
T.context = 'In einem Glasfaserkabel nimmt die Lichtintensität exponentiell ab: $I(x) = I_0 \\cdot e^{-\\lambda x}$ ($x$ in km). Die Dämpfung nach 1 km ist $D = 10 \\cdot \\lg\\left(\\frac{I_0}{I}\\right)$ in dB.'
T.mc('a1', 'B-HTL 4.6', 'Die lokale Änderungsrate der Intensität ist proportional zur vorhandenen Intensität (Faktor $-\\lambda$). Welche Differentialgleichung gilt, und wie lautet ihre allgemeine Lösung?',
     'Trennen der Variablen.', '$\\frac{\\mathrm{d}I}{\\mathrm{d}x} = -\\lambda \\cdot I$; $\\ln|I| = -\\lambda x + C_1 \\Rightarrow I(x) = C \\cdot e^{-\\lambda x}$')
T.mc('b1', 'B-HTL 2.2', 'Nach [[o.x0]] km sind nur noch $[[o.r]] \\%$ der Anfangsintensität vorhanden. Wie groß ist $\\lambda$, und wie lang darf ein Kabel höchstens sein, wenn noch $[[o.m]] \\%$ ankommen müssen?',
     '$[[o.rd]] = e^{-\\lambda \\cdot [[o.x0]]}$.', '$\\lambda = \\frac{\\ln([[o.rinv]])}{[[o.x0]]} \\approx [[o.la]]$; $x_{max} = \\frac{\\ln([[o.minv]])}{\\lambda} \\approx [[o.xm]]$ km')
T.mc('c1', 'B-HTL 3.4', 'Ein Kabel hat nach 1 km noch $[[o.p]] \\%$ von $I_0$. Welcher Dämpfung entspricht das, und wie viel Prozent bleiben bei $[[o.Dd]]$ dB pro km?', '$D = 10 \\cdot \\lg\\left(\\frac{1}{[[o.pd]]}\\right)$; $\\frac{I}{I_0} = 10^{-D/10}$.',
     '$D \\approx [[o.D]]$ dB; bei $[[o.Dd]]$ dB bleiben $[[o.rest]] \\%$')
T.mc('c2', 'A2 2.3', 'Warum gilt für $D_1 = 10 \\cdot \\lg\\left(\\frac{I}{I_0}\\right)$ die Beziehung $D_1 = -D$?', 'Logarithmus eines Kehrwerts.', '$\\lg\\left(\\frac{I}{I_0}\\right) = -\\lg\\left(\\frac{I_0}{I}\\right)$, weil $\\lg\\left(\\frac{1}{a}\\right) = -\\lg(a)$.')
V = []
for (x0, r), m, (p, Dd) in grid([(40, 20), (50, 10), (80, 4), (30, 25), (60, 10)], [20, 30, 50, 5], [(95.5, 20), (96, 10), (97, 30), (94, 3)]):
    la = math.log(100 / r) / x0
    xm = math.log(100 / m) / la
    D = 10 * math.log10(100 / p)
    rest = 100 * 10 ** (-Dd / 10)
    V.append(dict(x0=x0, r=r, rd=dm(r / 100), rinv=dm(round(100 / r, 2)), la=dm(round(la, 5)), m=m, minv=dm(round(100 / m, 2)), xm=dm(round(xm, 1)), p=dm(p), pd=dm(p / 100),
                  D=dm(round(D, 3)), Dd=Dd, rest=dm(round(rest, 3)),
                  a1A='$I\' = -\\lambda I$; $I(x) = C e^{-\\lambda x}$', a1B='$I\' = -\\lambda$; $I(x) = -\\lambda x + C$', a1C='$I\' = -\\lambda x$; $I(x) = -\\frac{\\lambda}{2} x^2 + C$',
                  a1D='$I\' = -\\lambda I$; $I(x) = C - e^{-\\lambda x}$',
                  b1A=f'$\\lambda \\approx {dm(round(la, 5))}$; $\\approx {dm(round(xm, 1))}$ km', b1B=f'$\\lambda \\approx {dm(round(la, 5))}$; $\\approx {dm(round(x0 * (100 - m) / (100 - r), 1))}$ km',
                  b1C=f'$\\lambda \\approx {dm(round((100 - r) / 100 / x0, 5))}$; $\\approx {dm(round(xm, 1))}$ km', b1D=f'$\\lambda \\approx {dm(round(math.log(r / 100) / x0, 5))}$; $\\approx {dm(round(-xm, 1))}$ km',
                  c1A=f'$\\approx {dm(round(D, 3))}$ dB; ${dm(round(rest, 3))} \\%$', c1B=f'$\\approx {dm(round(100 - p, 3))}$ dB; ${dm(round(100 - Dd, 3))} \\%$',
                  c1C=f'$\\approx {dm(round(10 * math.log(100 / p), 3))}$ dB; ${dm(round(100 * math.exp(-Dd / 10), 3))} \\%$', c1D=f'$\\approx {dm(round(-D, 3))}$ dB; ${dm(round(10 ** (Dd / 10), 3))} \\%$',
                  c2A='$\\lg\\left(\\frac{1}{a}\\right) = -\\lg(a)$', c2B='$\\lg(a \\cdot b) = \\lg(a) \\cdot \\lg(b)$', c2C='$\\lg(-a) = -\\lg(a)$', c2D='$\\lg(a^n) = \\lg(a)^n$'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Skispringen
T = Alt('bhs-2016-PT2-B-HTL-skispringen', 'skispringen-winkel-kreisbogen-regression', 'Skispringen: Winkel, Kreisbogen und Regression',
        ['teil b', 'cosinussatz', 'kreisbogen', 'relativer-fehler', 'lineare-regression'], grade=12, diff=3, mins=25)
T.context = ('Sensoren am Skispringer: Schuh–Knie $[[o.sk]]$ m, Knie–Hüfte $[[o.kh]]$ m, Schuh–Hüfte $[[o.sh]]$ m. Der Anlauf einer Schanze enthält einen Kreisbogen mit Radius $r = [[o.r]]$ m; '
             'die Sehne $\\overline{AB}$ ist $[[o.s]]$ m lang. Messdaten:\n\n| Absprunggeschwindigkeit in km/h | [[o.vs]] |\n|---|---|---|---|---|---|---|---|\n| Sprungweite in m | [[o.ws]] |')
T.mc('a1', 'B-HTL 2.1', 'Wie groß ist der Winkel am Knie (zwischen Schuh und Hüfte)?', 'Cosinussatz, Gegenseite Schuh–Hüfte.', '$\\cos \\kappa = \\frac{[[o.sk]]^2 + [[o.kh]]^2 - [[o.sh]]^2}{2 \\cdot [[o.sk]] \\cdot [[o.kh]]} \\Rightarrow \\kappa \\approx [[o.ka]]°$')
T.mc('b1', 'B-HTL 2.1', 'Um wie viel Prozent ist die Sehne $\\overline{AB}$ kürzer als der Kreisbogen von $A$ nach $B$?', '$\\sin\\frac{\\alpha}{2} = \\frac{\\overline{AB}/2}{r}$, Bogen $b = r \\cdot \\alpha$ (Bogenmaß).',
     '$\\alpha \\approx [[o.alg]]°$, $b \\approx [[o.b]]$ m; $\\frac{b - [[o.s]]}{b} \\approx [[o.pc]] \\%$')
T.mc('c1', 'B-HTL 5.4', 'Welche Gleichung hat die lineare Regressionsfunktion (Sprungweite in Abhängigkeit von der Absprunggeschwindigkeit), und was bedeutet die Steigung?', 'Regression mit Technologie.',
     '$f(x) \\approx [[o.k]] x [[o.dsg]]$: Pro km/h mehr Absprunggeschwindigkeit nimmt die Sprungweite um rund $[[o.k]]$ m zu.')
DATA = [([88.0, 89.9, 90.2, 91.2, 91.5, 91.9, 92.5], [110.0, 112.5, 113.7, 115.8, 116.6, 118.7, 120.0]),
        ([86.5, 87.2, 88.4, 89.0, 89.8, 90.5, 91.1], [104.0, 106.5, 108.0, 110.5, 112.0, 113.5, 116.0]),
        ([90.1, 90.8, 91.5, 92.0, 92.6, 93.3, 94.0], [118.0, 119.5, 121.5, 122.0, 124.5, 126.0, 128.5])]
V = []
for (sk, kh, sh), (r, s), (xs, ys) in grid([(0.49, 0.80, 0.46), (0.50, 0.78, 0.52), (0.45, 0.82, 0.60), (0.48, 0.75, 0.40)], [(105.6, 43.4), (100, 40), (90, 35), (120, 50)], DATA):
    ka = math.degrees(math.acos((sk ** 2 + kh ** 2 - sh ** 2) / (2 * sk * kh)))
    al = 2 * math.asin(s / 2 / r)
    b = r * al
    pc = (b - s) / b * 100
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    k = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    d = my - k * mx
    V.append(dict(sk=dm(sk), kh=dm(kh), sh=dm(sh), ka=dm(round(ka, 2)), r=dm(r), s=dm(s), alg=dm(round(math.degrees(al), 3)), b=dm(round(b, 3)), pc=dm(round(pc, 2)),
                  vs=' | '.join(f'${dm(x)}$' for x in xs), ws=' | '.join(f'${dm(y)}$' for y in ys), k=dm(round(k, 2)), dsg=(f'+ {dm(round(d, 1))}' if d >= 0 else f'- {dm(round(-d, 1))}'),
                  a1A=f'$\\approx {dm(round(ka, 2))}°$', a1B=f'$\\approx {dm(round(180 - ka, 2))}°$', a1C=f'$\\approx {dm(round(math.degrees(math.atan(sh / sk)), 2))}°$',
                  a1D=f'$\\approx {dm(round(math.degrees(math.acos((sk ** 2 + sh ** 2 - kh ** 2) / (2 * sk * sh))), 2))}°$',
                  b1A=f'$\\approx {dm(round(pc, 2))} \\%$', b1B=f'$\\approx {dm(round((b - s) / s * 100 * 10, 2))} \\%$', b1C=f'$\\approx {dm(round(b - s, 2))} \\%$',
                  b1D=f'$\\approx {dm(round((r * math.radians(math.degrees(al) / 2) * 2 - s) / s * 100 + 1, 2))} \\%$',
                  c1A=f'$f(x) \\approx {dm(round(k, 2))} x {"+" if d >= 0 else "-"} {dm(round(abs(d), 1))}$; $+{dm(round(k, 2))}$ m pro km/h',
                  c1B=f'$f(x) \\approx {dm(round(1 / k, 3))} x {"+" if d >= 0 else "-"} {dm(round(abs(d), 1))}$; $+{dm(round(1 / k, 3))}$ m pro km/h',
                  c1C=f'$f(x) \\approx {dm(round(k, 2))} x {"+" if d >= 0 else "-"} {dm(round(abs(d), 1))}$; Sprungweite bei $0$ km/h',
                  c1D=f'$f(x) \\approx {dm(round(k, 2))} x$; $+{dm(round(k, 2))}$ km/h pro m'))
T.write(V)
