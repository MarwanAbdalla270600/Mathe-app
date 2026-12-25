"""Altmatura BHS, Nebentermin 2 2018 (2018-PT3) – Teil B: Werbung (gemeinsam HTL/HUM/HAK), HUM (Ansparplan, Verkehrsbetriebe)
und HTL (Flugbahn und Bewegungsgleichung, Tauchgang). Ablesen aus Grafiken wird durch Angaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import seed, grid, eu, et, solve, roots, gauss, r0, r1, r2, r3, r4

seed(18031)

# ---------------------------------------------------------------- 7 Werbung (HTL, HUM, HAK)
T = Alt('bhs-2018-PT3-B-HTL-werbung', 'werbung-geruecht-logistisch', 'Werbung: Gerücht und Werbekampagne', ['teil b', 'logistisches-wachstum', 'beschraenktes-wachstum', 'wendepunkt', 'schnittpunkt'],
        grade=12, diff=3, mins=25, also=('bhs-2018-PT3-B-HUM-werbung', 'bhs-2018-PT3-B-HAK-werbung'), schools=['HTL', 'HUM', 'HAK'])
T.context = ('Auf einem Campus mit [[o.N]] Studierenden verbreitet sich ein Gerücht: $N_G(t) = \\frac{[[o.N]]}{1 + [[o.N1]] \\cdot e^{-[[o.k]] t}}$ ($t$ in Tagen). '
             'Auf einem vergleichbaren Campus erreicht eine Plakatkampagne $N_W(t) = [[o.N]] \\cdot (1 - e^{-[[o.m]] t})$ Studierende ($t \\ge 1$).')
T.mc('a1', ['A3 3.8', 'B-HUM 3.5', 'B-HAK 3.5', 'B-HTL 4.1'], 'Wie viele Studierende haben nach [[o.t1]] Tagen vom Gerücht erfahren?', '$N_G([[o.t1]])$ berechnen.', '$N_G([[o.t1]]) \\approx [[o.Nt]]$')
T.mc('b1', 'A2 2.3', 'Zu welchem Zeitpunkt $t \\ge 1$ haben gleich viele Studierende vom Gerücht erfahren, wie von der Kampagne erreicht wurden?', '$N_G(t) = N_W(t)$ mit Technologie lösen.', '$t \\approx [[o.ts]]$ Tage')
T.mc('c1', 'A4 4.5', 'An der Stelle $t_0$ hat $N_G\'$ ein Maximum. Was gilt dort, und was bedeutet $t_0$?', 'Maximum der Ableitung = Wendestelle.',
     '$t_0 = \\frac{\\ln [[o.N1]]}{[[o.k]]} \\approx [[o.t0]]$: Wendepunkt von $N_G$; dort verbreitet sich das Gerücht am schnellsten. Danach ist $N_G\'\' < 0$.')
V = []
for (N, k), m, t1 in grid([(1200, 0.99), (1500, 0.8), (1000, 1.1), (2000, 0.7), (800, 1.2)], [0.077, 0.06, 0.1, 0.09, 0.05], [3, 5, 8, 6]):
    NG = lambda t: N / (1 + (N - 1) * math.exp(-k * t))
    NW = lambda t: N * (1 - math.exp(-m * t))
    rr = roots(lambda t: NG(t) - NW(t), 1, 80)
    if len(rr) != 1:
        continue
    ts = rr[0]
    t0 = math.log(N - 1) / k
    V.append(dict(N=N, N1=N - 1, k=dm(k), m=dm(m), t1=t1, Nt=r0(NG(t1)), ts=r2(ts), t0=r2(t0),
                  a1A=f'$\\approx {r0(NG(t1))}$', a1B=f'$\\approx {r0(NW(t1))}$', a1C=f'$\\approx {r0(N * k * t1 / (1 + k * t1))}$', a1D=f'$\\approx {r0(N / (1 + (N - 1) * math.exp(-k)) * t1)}$',
                  b1A=f'$\\approx {r2(ts)}$ Tage', b1B=f'$\\approx {r2(t0)}$ Tage', b1C=f'$\\approx {r2(ts + 2)}$ Tage', b1D=f'$\\approx {r2(math.log(2) / m)}$ Tage',
                  c1A=f'$t_0 \\approx {r2(t0)}$: Wendepunkt, schnellste Ausbreitung', c1B=f'$t_0 \\approx {r2(t0)}$: Hochpunkt, alle wissen es',
                  c1C=f'$t_0 \\approx {r2(t0 / 2)}$: Wendepunkt, schnellste Ausbreitung', c1D=f'$t_0 \\approx {r2(t0)}$: Tiefpunkt, langsamste Ausbreitung'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Ansparplan
T = Alt('bhs-2018-PT3-B-HUM-ansparplan', 'ansparplan-stufenzins-rente', 'Ansparplan: Stufenzinsen, Einzahlungen und Rente', ['teil b', 'finanzmathematik', 'zinseszins', 'aequivalenzprinzip', 'rentenrechnung'],
        grade=12, diff=3, mins=25)
T.context = 'Monika möchte in [[o.n]] Jahren € [[o.Zt]] ansparen (ohne Kapitalertragssteuer).'
T.mc('a1', 'B-HUM 3.1', 'Eine Anleihe bringt [[o.y1]] Jahre $[[o.p1]] \\%$, dann [[o.y2]] Jahre $[[o.p2]] \\%$ und zuletzt [[o.y3]] Jahre $[[o.p3]] \\%$ p. a. Wie hoch ist der mittlere Zinssatz, und wie viel muss sie jetzt anlegen?',
     'Gesamtaufzinsungsfaktor bilden; $i = \\sqrt[n]{\\text{Faktor}} - 1$.', '$i \\approx [[o.im]] \\%$; Anlage $\\approx [[o.K0]]$ €')
T.mc('b1', 'B-HUM 3.2', 'Bei $[[o.ib]] \\%$ p. a. zahlt sie sofort € [[o.Et]] und zwei gleiche Beträge $Z$ nach [[o.u1]] und nach [[o.u2]] Jahren ein. Wie groß ist $Z$?',
     'Alle Zahlungen auf das Jahr [[o.n]] aufzinsen.', '$[[o.E]] \\cdot q^{[[o.n]]} + Z \\cdot q^{[[o.v1]]} + Z \\cdot q^{[[o.v2]]} = [[o.Zm]] \\Rightarrow Z \\approx [[o.Z]]$ €')
T.mc('c1', 'B-HUM 3.3', 'Wie hoch ist der jährliche Betrag $R$, wenn sie bei $[[o.ib]] \\%$ p. a. zu Beginn jedes Jahres einzahlt?', 'Endwert einer vorschüssigen Rente.', '$R \\approx [[o.R]]$ €')
T.mc('c2', 'B-HUM 3.3', 'Statt $R$ am Jahresbeginn zahlt sie zu Beginn jedes Monats $\\frac{R}{12}$ ein. Erreicht sie das Sparziel rechtzeitig?', 'Wann wird das Geld eingezahlt?',
     'Nein: Die Beträge werden später eingezahlt und daher kürzer verzinst.')
V = []
for (n, Z0), (y1, p1, y2, p2, p3), (ib, E, u1, u2) in grid([(12, 20000), (10, 15000), (15, 30000), (12, 25000)], [(3, 1.5, 4, 2.5, 4), (2, 1, 5, 2, 3.5), (4, 2, 4, 3, 4.5), (3, 0.5, 3, 1.5, 3)],
                                                          [(2, 8000, 3, 8), (2.5, 5000, 2, 6), (1.5, 10000, 4, 7), (3, 6000, 3, 9)]):
    y3 = n - y1 - y2
    F = (1 + p1 / 100) ** y1 * (1 + p2 / 100) ** y2 * (1 + p3 / 100) ** y3
    im = (F ** (1 / n) - 1) * 100
    q = 1 + ib / 100
    if u2 >= n:
        continue
    Z = (Z0 - E * q ** n) / (q ** (n - u1) + q ** (n - u2))
    if Z <= 0:
        continue
    R_ = Z0 * (q - 1) / (q * (q ** n - 1))
    V.append(dict(n=n, Zt=et(Z0, 0), Zm=eu(Z0, 0), y1=y1, y2=y2, y3=y3, p1=dm(p1), p2=dm(p2), p3=dm(p3), im=r3(im), K0=eu(Z0 / F), ib=dm(ib), Et=et(E, 0), E=eu(E, 0), u1=u1, u2=u2, v1=n - u1, v2=n - u2,
                  Z=eu(Z), R=eu(R_),
                  a1A=f'$\\approx {r3(im)} \\%$; $\\approx {eu(Z0 / F)}$ €', a1B=f'$\\approx {r3((y1 * p1 + y2 * p2 + y3 * p3) / n)} \\%$; $\\approx {eu(Z0 / (1 + (y1 * p1 + y2 * p2 + y3 * p3) / 100))}$ €',
                  a1C=f'$\\approx {r3((p1 + p2 + p3) / 3)} \\%$; $\\approx {eu(Z0 / F)}$ €', a1D=f'$\\approx {r3(im)} \\%$; $\\approx {eu(Z0 / F * (1 + im / 100))}$ €',
                  b1A=f'$\\approx {eu(Z)}$ €', b1B=f'$\\approx {eu((Z0 - E) / 2)}$ €', b1C=f'$\\approx {eu((Z0 / q ** n - E) / (q ** -u1 + q ** -u2) * q)}$ €', b1D=f'$\\approx {eu((Z0 - E * q ** n) / 2)}$ €',
                  c1A=f'$\\approx {eu(R_)}$ €', c1B=f'$\\approx {eu(R_ * q)}$ €', c1C=f'$\\approx {eu(Z0 / n)}$ €', c1D=f'$\\approx {eu(Z0 * (q - 1) / (q ** n - 1) / q ** 2)}$ €',
                  c2A='Nein, kürzere Verzinsung', c2B='Ja, sogar früher', c2C='Ja, genau rechtzeitig', c2D='Nein, weil der Zinssatz monatlich sinkt'))
T.write(V)

# ---------------------------------------------------------------- HUM 9 Verkehrsbetriebe
T = Alt('bhs-2018-PT3-B-HUM-verkehrsbetriebe', 'verkehrsbetriebe-erloes-preisfunktion', 'Verkehrsbetriebe: Erlös, Preisfunktion und Höchstpreis', ['teil b', 'erloesfunktion', 'preisfunktion', 'hoechstpreis', 'gleichungssystem'],
        grade=11, diff=3, mins=25)
T.context = 'Städtische Verkehrsbetriebe analysieren ihre Einnahmen ($x$ verkaufte Einzelfahrscheine in Millionen).'
T.mc('a1', 'B-HUM 4.2', 'In Stadt A gilt $E(x) = -[[o.a]] x^2 + [[o.b]] x$ ($E$ in Millionen Euro). Wie groß sind der maximale Erlös und der zugehörige Fahrscheinpreis?', '$p(x) = \\frac{E(x)}{x}$; Scheitel der Parabel.',
     '$E_{max} = E([[o.xm]]) = [[o.Em]]$ Mio. €; $p([[o.xm]]) = [[o.pm]]$ €')
T.mc('b1', 'B-HUM 4.2', 'In Stadt B werden zum Preis von € [[o.P1t]] insgesamt [[o.m1]] Mio. Fahrscheine nachgefragt, zum Preis von € [[o.P2t]] nur [[o.m2]] Mio. (linearer Zusammenhang). Wie groß sind Höchstpreis und Sättigungsmenge?',
     'Preisfunktion $p(x) = k x + d$ aufstellen.', 'Höchstpreis $[[o.hp]]$ €; Sättigungsmenge $[[o.sm]]$ Mio. (so viele Fahrscheine würden bei Preis 0 nachgefragt)')
T.mc('c1', 'B-HUM 4.1', 'In Stadt C gilt $p(x) = a x^2 + b x + c$: Zum Preis von € [[o.c1t]] werden [[o.cx1]] Mio. nachgefragt, zum Preis von € [[o.c2t]] nur [[o.cx2]] Mio.; der Höchstpreis ist € [[o.c0t]]. Wie lauten die Koeffizienten?',
     '$p([[o.cx1]]) = [[o.c1]]$, $p([[o.cx2]]) = [[o.c2]]$, $p(0) = [[o.c0]]$.', '$a \\approx [[o.ca]]$, $b \\approx [[o.cb]]$, $c = [[o.c0]]$')
V = []
for (a, b), (P1, m1, P2, m2), (c1, x1, c2, x2, c0) in grid([(0.1, 6.6), (0.2, 8), (0.05, 4.5), (0.15, 9), (0.08, 5.6)], [(2, 40, 3, 30), (1.5, 45, 2.5, 35), (2.4, 30, 3.6, 20), (1, 50, 2, 40)],
                                                         [(1.6, 50, 1.8, 48, 7.8), (2, 40, 2.4, 36, 8), (1.2, 60, 1.5, 55, 6.5), (2.2, 30, 2.6, 27, 9)]):
    xm = b / (2 * a)
    Em = b * b / (4 * a)
    k = (P2 - P1) / (m2 - m1)
    hp = P1 - k * m1
    sm = -hp / k
    ca, cb = gauss([[x1 * x1, x1], [x2 * x2, x2]], [c1 - c0, c2 - c0])
    V.append(dict(a=dm(a), b=dm(b), xm=r2(xm), Em=r2(Em), pm=r2(b / 2), P1t=de(P1), P2t=de(P2), m1=m1, m2=m2, hp=r2(hp), sm=r2(sm), c1t=f'{c1:.2f}'.replace('.', ','), c2t=f'{c2:.2f}'.replace('.', ','),
                  c0t=f'{c0:.2f}'.replace('.', ','), cx1=x1, cx2=x2, c1=dm(c1), c2=dm(c2), c0=dm(c0), ca=r4(ca), cb=r4(cb),
                  a1A=f'${r2(Em)}$ Mio. €; ${r2(b / 2)}$ €', a1B=f'${r2(Em)}$ Mio. €; ${r2(xm)}$ €', a1C=f'${r2(b * b / (2 * a))}$ Mio. €; ${r2(b / 2)}$ €', a1D=f'${r2(xm * b)}$ Mio. €; ${r2(b)}$ €',
                  b1A=f'${r2(hp)}$ €; ${r2(sm)}$ Mio.', b1B=f'${r2(sm)}$ €; ${r2(hp)}$ Mio.', b1C=f'${r2(hp)}$ €; ${r2(sm / 2)}$ Mio.', b1D=f'${r2(P2)}$ €; ${r2(sm)}$ Mio.',
                  c1A=f'$a \\approx {r4(ca)}$, $b \\approx {r4(cb)}$', c1B=f'$a \\approx {r4(-ca)}$, $b \\approx {r4(-cb)}$', c1C=f'$a \\approx {r4(cb)}$, $b \\approx {r4(ca)}$',
                  c1D=f'$a \\approx {r4(gauss([[x1 * x1, x1], [x2 * x2, x2]], [c1, c2])[0])}$, $b \\approx {r4(gauss([[x1 * x1, x1], [x2 * x2, x2]], [c1, c2])[1])}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Flugbahn und Bewegungsgleichung
T = Alt('bhs-2018-PT3-B-HTL-flugbahn und bewegungsgleichung', 'flugbahn-abschusswinkel-ausrollen', 'Flugbahn und Bewegungsgleichung: Abschusswinkel und Ausrollen', ['teil b', 'quadratische-funktion', 'winkelfunktionen', 'ableitung', 'exponentialfunktion'],
        grade=12, diff=3, mins=20)
T.context = 'Die Flugbahn eines Geschoßes ist $y = x \\tan(\\alpha) - \\frac{g}{2 v^2 \\cos^2(\\alpha)} x^2$ ($x$, $y$ in m, $g = 9{,}81$ m/s²).'
T.mc('a1', 'B-HTL 3.3', 'Die Gleichung $y = [[o.h]]$ hat für bestimmte $v$ und $\\alpha$ die Doppellösung $x_1 = x_2 = [[o.x0]]$. Wie groß ist der Abschusswinkel $\\alpha$?',
     '$([[o.x0]] \\mid [[o.h]])$ ist der Scheitel; die Bahn geht durch $(0 \\mid 0)$ und $([[o.x2]] \\mid 0)$.', '$y = [[o.a]] x^2 + [[o.b]] x$, also $\\tan \\alpha = [[o.b]]$ und $\\alpha \\approx [[o.al]]°$')
T.mc('b1', 'B-HTL 4.1', 'Ein ausrollendes Motorrad legt $s(t) = [[o.S]] \\cdot (1 - e^{-[[o.k]] t})$ m zurück ($t$ in s). Wie lauten $v(t)$ und die Geschwindigkeit beim Auskuppeln?', '$v(t) = s\'(t)$.',
     '$v(t) = [[o.v0]] \\cdot e^{-[[o.k]] t}$; $v(0) = [[o.v0]]$ m/s')
V = []
for (x0, h), (S, k) in grid([(15, 10), (20, 12), (25, 8), (30, 18), (12, 9), (40, 15)], [(250, 0.04), (200, 0.05), (300, 0.03), (150, 0.08), (400, 0.02)]):
    b = 2 * h / x0
    a = -h / x0 ** 2
    al = math.degrees(math.atan(b))
    v0 = S * k
    V.append(dict(h=h, x0=x0, x2=2 * x0, a=r4(a), b=r4(b), al=r2(al), S=S, k=dm(k), v0=dm(round(v0, 2)),
                  a1A=f'$\\approx {r2(al)}°$', a1B=f'$\\approx {r2(math.degrees(math.atan(h / x0)))}°$', a1C=f'$\\approx {r2(90 - al)}°$', a1D=f'$\\approx {r2(math.degrees(math.atan(h / (2 * x0))))}°$',
                  b1A=f'$v(t) = {dm(round(v0, 2))} e^{{-{dm(k)} t}}$; ${dm(round(v0, 2))}$ m/s', b1B=f'$v(t) = {S} e^{{-{dm(k)} t}}$; ${S}$ m/s',
                  b1C=f'$v(t) = -{dm(round(v0, 2))} e^{{-{dm(k)} t}}$; $-{dm(round(v0, 2))}$ m/s', b1D=f'$v(t) = {dm(round(v0, 2))} e^{{-{dm(k)} t}}$; $0$ m/s'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Tauchgang
T = Alt('bhs-2018-PT3-B-HTL-tauchgang', 'tauchgang-brechung-sinussatz', 'Tauchgang: Lichtbrechung an der Taucherbrille', ['teil b', 'winkelfunktionen', 'sinussatz', 'cosinussatz', 'brechungsgesetz'],
        grade=11, diff=3, mins=20)
T.context = 'Ein Lichtstrahl trifft aus dem Wasser auf die Plexiglasscheibe einer Taucherbrille. Für die Winkel zum Lot gilt $\\sin \\alpha : \\sin \\beta = 1{,}49 : 1{,}33$ ($\\alpha$ im Wasser, $\\beta$ im Plexiglas).'
T.mc('a1', 'B-HTL 2.1', 'Wie groß ist $\\beta$ für $\\alpha = [[o.al]]°$, und wie lang ist der Weg $s$ im Plexiglas bei der Dicke $d = [[o.d]]$ mm?', '$s = \\frac{d}{\\cos \\beta}$.',
     '$\\beta \\approx [[o.be]]°$; $s \\approx [[o.s]]$ mm')
T.mc('b1', 'B-HTL 2.1', 'Im Dreieck aus dem Weg $s = [[o.s1]]$ mm, dem unabgelenkten Weg $s\' = [[o.s2]]$ mm und der Strecke $m$ liegt $\\gamma = [[o.ga]]°$ gegenüber $s$ und der stumpfe Winkel $\\delta$ gegenüber $s\'$. Wie groß sind $\\delta$ und $m$?',
     'Sinussatz für $\\delta$ (stumpfe Lösung), dann Cosinussatz mit dem Winkel zwischen $s$ und $s\'$.', '$\\delta \\approx [[o.de]]°$; eingeschlossener Winkel $\\approx [[o.ep]]°$; $m \\approx [[o.m]]$ mm')
T.mc('c1', 'A3 3.8', 'Beim Auftauchen gibt es waagrechte Abschnitte im Tiefe-Zeit-Diagramm. Was bedeuten sie?', 'Die Tiefe ändert sich nicht.', 'Der Taucher verharrt eine Zeit lang in gleicher Tiefe (Dekompressionsstopp).')
V = []
for (al, d), (s1, s2, ga) in grid([(35, 3), (40, 4), (30, 5), (45, 3.5), (25, 6), (50, 2.5)], [(4.52, 4.77, 57), (4.2, 4.5, 55), (5, 5.3, 60), (3.8, 4.0, 52)]):
    be = math.degrees(math.asin(math.sin(math.radians(al)) * 1.33 / 1.49))
    s = d / math.cos(math.radians(be))
    dl = 180 - math.degrees(math.asin(s2 * math.sin(math.radians(ga)) / s1))
    ep = 180 - dl - ga
    if ep <= 0:
        continue
    m = math.sqrt(s1 ** 2 + s2 ** 2 - 2 * s1 * s2 * math.cos(math.radians(ep)))
    V.append(dict(al=al, d=dm(d), be=r1(be), s=r2(s), s1=dm(s1), s2=dm(s2), ga=ga, de=r2(dl), ep=r2(ep), m=r3(m),
                  a1A=f'$\\approx {r1(be)}°$; $\\approx {r2(s)}$ mm', a1B=f'$\\approx {r1(math.degrees(math.asin(min(1, math.sin(math.radians(al)) * 1.49 / 1.33))))}°$; $\\approx {r2(s)}$ mm',
                  a1C=f'$\\approx {r1(be)}°$; $\\approx {r2(d * math.cos(math.radians(be)))}$ mm', a1D=f'$\\approx {r1(be)}°$; $\\approx {r2(d / math.sin(math.radians(be)))}$ mm',
                  b1A=f'$\\approx {r2(dl)}°$; $\\approx {r3(m)}$ mm', b1B=f'$\\approx {r2(180 - dl)}°$; $\\approx {r3(m)}$ mm', b1C=f'$\\approx {r2(dl)}°$; $\\approx {r3(s2 - s1)}$ mm',
                  b1D=f'$\\approx {r2(dl)}°$; $\\approx {r3(math.sqrt(s1 ** 2 + s2 ** 2))}$ mm',
                  c1A='Verweilen in gleicher Tiefe', c1B='Auftauchen mit konstanter Geschwindigkeit', c1C='Abtauchen', c1D='Auftauchen mit maximaler Geschwindigkeit'))
T.write(V)
