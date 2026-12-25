"""Altmatura BHS, Nebentermin 1 2018 (2018-PT2) – Teil B: HUM (Erbschaft, Marmelade, Mixer) und HTL (Qualitätstest bei
Objektiven, Papierflieger, Gebäudetechnik). Einzeichnen in Grafiken entfällt bzw. wird als Auswahl gestellt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import seed, grid, eu, et, solve, roots, gauss, zq, r1, r2, r3, r4

seed(18021)

# ---------------------------------------------------------------- HUM 6 Erbschaft
T = Alt('bhs-2018-PT2-B-HUM-erbschaft', 'erbschaft-auszahlungen-monatsrate', 'Erbschaft: Auszahlungen, Monatsraten und Barwertvergleich', ['teil b', 'finanzmathematik', 'aequivalenzprinzip', 'rentenrechnung', 'barwert'],
        grade=12, diff=3, mins=25)
T.context = 'Eine Erbschaft wird in Raten ausbezahlt bzw. angelegt und schrittweise abgehoben.'
T.mc('a1', 'B-HUM 3.2', 'Für die Auszahlungen gilt $[[o.S]] = \\frac{[[o.A]]}{[[o.q]]} + \\frac{Z}{[[o.q]]^{[[o.t2]]}} + \\frac{Z}{[[o.q]]^{[[o.t3]]}}$. Welcher Zinssatz liegt zugrunde, und wie groß ist $Z$?',
     'Zinssatz aus dem Aufzinsungsfaktor ablesen, dann nach $Z$ auflösen.', '$i = [[o.p]] \\%$; $Z \\approx [[o.Z]]$ €')
T.mc('b1', 'B-HUM 3.4', '€ [[o.Kt]] werden mit $[[o.ib]] \\%$ p. a. angelegt. [[o.n]] Jahre lang wird am Monatsende ein gleicher Betrag abgehoben, danach sollen € [[o.Rt]] übrig bleiben. Wie groß sind äquivalenter Monatszinssatz und Monatsrate?',
     '$i_{12} = \\sqrt[12]{1 + i} - 1$; Barwert der Raten $= [[o.K]] - [[o.Rest]] \\cdot q_{12}^{-[[o.m]]}$.', '$i_{12} \\approx [[o.i12]] \\%$; Rate $\\approx [[o.Rm]]$ € (mehr als $[[o.naiv]]$ €, weil das Restguthaben weiter Zinsen bringt)')
T.mc('c1', 'B-HUM 3.2', 'Welche Auszahlungsvariante (je € [[o.Gt]] insgesamt) hat bei positivem Zinssatz den größten Barwert?', 'Je früher gezahlt wird, desto größer der Barwert.', '[[o.c1A]]')
V = []
for (S, A, p, t2, t3), (K, ib, n, Rr), Gt in grid([(50000, 20000, 3, 3, 5), (60000, 25000, 2.5, 2, 4), (40000, 10000, 4, 3, 6), (80000, 30000, 2, 4, 6), (70000, 20000, 3.5, 2, 5)],
                                                  [(50000, 3, 5, 20000), (40000, 2.5, 4, 10000), (60000, 2, 6, 15000), (80000, 3.5, 5, 30000)], [40000, 60000, 80000]):
    q = 1 + p / 100
    Z = (S - A / q) / (q ** -t2 + q ** -t3)
    q12 = (1 + ib / 100) ** (1 / 12)
    m = 12 * n
    Rm = (K - Rr * q12 ** -m) * (q12 - 1) / (1 - q12 ** -m)
    naiv = (K - Rr) / m
    h, qq = Gt // 2, Gt // 4
    V.append(dict(S=eu(S, 0), A=eu(A, 0), q=dm(q), t2=t2, t3=t3, p=dm(p), Z=eu(Z), Kt=et(K, 0), ib=dm(ib), n=n, Rt=et(Rr, 0), K=eu(K, 0), Rest=eu(Rr, 0), m=m, i12=r4((q12 - 1) * 100), Rm=eu(Rm), naiv=eu(naiv),
                  Gt=et(Gt, 0),
                  a1A=f'${dm(p)} \\%$; $\\approx {eu(Z)}$ €', a1B=f'${dm(p)} \\%$; $\\approx {eu((S - A) / 2)}$ €', a1C=f'${dm(q)} \\%$; $\\approx {eu(Z)}$ €', a1D=f'${dm(p)} \\%$; $\\approx {eu((S * q ** t3 - A) / 2)}$ €',
                  b1A=f'$\\approx {r4((q12 - 1) * 100)} \\%$; $\\approx {eu(Rm)}$ €', b1B=f'$\\approx {r4(ib / 12)} \\%$; $\\approx {eu(naiv)}$ €',
                  b1C=f'$\\approx {r4((q12 - 1) * 100)} \\%$; $\\approx {eu(K * (q12 - 1) / (1 - q12 ** -m))}$ €', b1D=f'$\\approx {r4(ib / 12)} \\%$; $\\approx {eu(Rm * 0.9)}$ €',
                  c1A=f'€ {et(h, 0)} nach 1 und nach 2 Jahren', c1B=f'€ {et(h, 0)} nach 3 und nach 4 Jahren', c1C=f'€ {et(qq, 0)} jeweils nach 2, 4, 6 und 8 Jahren', c1D=f'€ {et(Gt, 0)} nach 5 Jahren'))
T.write(V)

# ---------------------------------------------------------------- HUM 7 Marmelade
T = Alt('bhs-2018-PT2-B-HUM-marmelade', 'marmelade-ungleichungssystem', 'Marmelade: Ungleichungssystem und Zielfunktion', ['teil b', 'lineare-optimierung', 'ungleichungen', 'zielfunktion', 'eckpunkte'],
        grade=11, diff=3, mins=20)
T.context = 'Es werden $x$ Gläser Erdbeermarmelade und $y$ Gläser Mehrfruchtmarmelade abgefüllt.'
T.mc('a1', 'B-HUM 2.1', 'Ein Glas Erdbeermarmelade braucht [[o.e1]] g Erdbeeren, ein Glas Mehrfrucht [[o.e2]] g Erdbeeren, [[o.h2]] g Himbeeren und [[o.b2]] g Heidelbeeren. Vorrat: [[o.E]] kg Erdbeeren, [[o.H]] kg Himbeeren, [[o.B]] kg Heidelbeeren; mindestens [[o.xm]] Gläser Erdbeer. Welches System stimmt?',
     'Gramm und Kilogramm angleichen.', '[[o.a1A]]')
T.mc('b1', 'B-HUM 2.1', 'Was bedeuten die Ungleichungen $y \\ge [[o.yl]]$ und $y \\le [[o.yu]]$?', 'Nur $y$ kommt vor.', 'Es werden mindestens [[o.yl]] und höchstens [[o.yu]] Gläser Mehrfruchtmarmelade produziert.')
T.mc('c1', 'B-HUM 2.2', 'Der Lösungsbereich hat die Eckpunkte [[o.ecken]]. Die Kosten sind $Z = [[o.c1]] x + [[o.c2]] y$. Wo sind sie minimal, und ändert sich das bei $Z_1 = [[o.c1]] x + [[o.c3]] y$?',
     'Zielfunktion in allen Eckpunkten auswerten.', '[[o.c1A]]')
V = []
for (e1, e2, h2, b2, E, H, B, xm), (P, c1, c2, c3) in grid([(160, 60, 60, 40, 15, 4, 2, 70), (150, 50, 80, 30, 12, 5, 3, 60), (200, 80, 50, 50, 20, 3, 2.5, 50), (120, 40, 70, 20, 10, 6, 1.5, 40), (180, 70, 40, 60, 16, 3.5, 4, 80), (140, 60, 90, 25, 14, 7, 2, 55)],
                                                           [(((50, 50), (100, 0), (40, 60), (80, 60)), 2.5, 3, 2.5), (((30, 70), (60, 40), (90, 40), (90, 70)), 2, 3, 1.5), (((20, 80), (70, 30), (100, 30), (100, 80)), 3, 2, 3.5),
                                                            (((40, 60), (80, 20), (120, 20), (120, 60)), 2.5, 2, 3.5), (((10, 90), (60, 40), (110, 40), (60, 90)), 2, 2.5, 1.5),
                                                            (((50, 70), (90, 30), (130, 30), (130, 70)), 3, 2.5, 3.5)]):
    sy = f'$x \\ge {xm}$'
    good = f'${e1} x + {e2} y \\le {round(E * 1000)}$, ${h2} y \\le {round(H * 1000)}$, ${b2} y \\le {round(B * 1000)}$, {sy}'
    Zs = {p: c1 * p[0] + c2 * p[1] for p in P}
    Z1 = {p: c1 * p[0] + c3 * p[1] for p in P}
    best, best1 = min(Zs, key=Zs.get), min(Z1, key=Z1.get)
    if list(Zs.values()).count(Zs[best]) > 1 or list(Z1.values()).count(Z1[best1]) > 1:
        continue
    pt = lambda p: f'$({p[0]} \\mid {p[1]})$'
    same = best == best1
    worst = max(Zs, key=Zs.get)
    other = [p for p in P if p not in (best, worst)][0]
    ans = f'Minimum in {pt(best)}; ' + ('keine Änderung nötig' if same else f'neu in {pt(best1)}')
    wrong = [f'Minimum in {pt(best)}; ' + (f'neu in {pt(other)}' if same else 'keine Änderung nötig'),
             f'Minimum in {pt(worst)}; keine Änderung nötig', f'Minimum in {pt(other)}; neu in {pt(best)}']
    V.append(dict(e1=e1, e2=e2, h2=h2, b2=b2, E=de(E), H=de(H), B=de(B), xm=xm, yl=min(p[1] for p in P), yu=max(p[1] for p in P), ecken=', '.join(pt(p) for p in P),
                  c1=dm(c1), c2=dm(c2), c3=dm(c3),
                  a1A=good, a1B=f'${e1} x + {e2} y \\ge {round(E * 1000)}$, ${h2} y \\le {round(H * 1000)}$, ${b2} y \\le {round(B * 1000)}$, {sy}',
                  a1C=f'${e1} x + {e2} y \\le {de(E)}$, ${h2} y \\le {de(H)}$, ${b2} y \\le {de(B)}$, {sy}', a1D=f'${e1} x + {e2} y \\le {round(E * 1000)}$, ${h2} x \\le {round(H * 1000)}$, ${b2} x \\le {round(B * 1000)}$, {sy}',
                  b1A='Mindest- und Höchstanzahl Mehrfrucht', b1B='Mindest- und Höchstanzahl Erdbeer', b1C='Mindest- und Höchstanzahl aller Gläser', b1D='Höchstmenge an Himbeeren',
                  c1A=ans, c1B=wrong[0], c1C=wrong[1], c1D=wrong[2]))
T.write(V, minv=16)

# ---------------------------------------------------------------- HUM 8 Mixer
T = Alt('bhs-2018-PT2-B-HUM-mixer', 'mixer-erloes-gewinn-betriebsoptimum', 'Mixer: Erlösfunktion, Gewinngrenzen und Betriebsoptimum', ['teil b', 'erloesfunktion', 'gewinnfunktion', 'gewinngrenzen', 'betriebsoptimum'],
        grade=12, diff=3, mins=25)
T.context = 'Ein Unternehmen stellt verschiedene Mixer her.'
T.mc('a1', 'B-HUM 4.2', 'Bei einem Stückpreis von € [[o.p1]] werden [[o.x1t]] Stabmixer verkauft; bei [[o.x2t]] Stück beträgt der Erlös € [[o.E2t]]. Für $E(x) = a x^2 + b x$: Wie lauten $a$, $b$ und die Sättigungsmenge?',
     '$E([[o.x1]]) = [[o.E1]]$, $E([[o.x2]]) = [[o.E2]]$; Sättigungsmenge $= -\\frac{b}{a}$.', '$a = [[o.a]]$, $b = [[o.b]]$; Sättigungsmenge [[o.xs]] Stück')
T.mc('b1', 'B-HUM 4.2', 'Für Handmixer gilt $G(x) = -[[o.g3]] x^3 - [[o.g2]] x^2 + [[o.g1]] x - [[o.g0]]$. Wie lauten die Gewinngrenzen und der maximale Gewinn?', '$G(x) = 0$ bzw. $G\'(x) = 0$ mit Technologie.',
     'Gewinngrenzen $\\approx [[o.u]]$ und $\\approx [[o.o]]$ ME; $G_{max} \\approx [[o.Gm]]$ GE')
T.mc('c1', 'B-HUM 4.3', 'Für Standmixer gilt $K(x) = [[o.k3]] x^3 - [[o.k2]] x^2 + [[o.k1]] x + [[o.k0]]$. Ist der Kostenverlauf bei [[o.xt]] ME progressiv oder degressiv?', 'Vorzeichen von $K\'\'([[o.xt]])$.',
     '$K\'\'([[o.xt]]) = [[o.Kdd]]$: [[o.c1A]]')
T.mc('c2', 'B-HUM 4.4', 'Welche Gleichung hat das Betriebsoptimum als Lösung?', '$\\overline{K}\'(x) = 0$.', '[[o.c2A]]')
V = []
for (p1, x1, x2, E2), (g3, g2, g1, g0), (k3, k2, k1, k0), xt in grid([(65, 2000, 2500, 131250), (40, 1000, 1500, 52500), (80, 3000, 4000, 256000), (50, 1200, 2000, 80000)],
                                                                    [(0.1, 1.9, 200, 940), (0.2, 1.2, 150, 600), (0.05, 2, 180, 1200), (0.1, 1.5, 160, 800)],
                                                                    [(0.04, 2.4, 63, 940), (0.02, 1.8, 70, 500), (0.05, 3, 80, 700)], [25, 10, 15, 30]):
    E1 = p1 * x1
    a, b = gauss([[x1 * x1, x1], [x2 * x2, x2]], [E1, E2])
    if a >= 0:
        continue
    xs = -b / a
    G = lambda x: -g3 * x ** 3 - g2 * x ** 2 + g1 * x - g0
    rr = roots(G, 0.01, 100)
    if len(rr) != 2:
        continue
    xm = solve(lambda x: -3 * g3 * x * x - 2 * g2 * x + g1, 0.01, 100)
    Kdd = 6 * k3 * xt - 2 * k2
    if abs(Kdd) < 1e-9:
        continue
    eqs = [f'$0 = {dm(round(2 * k3, 3))} x - {dm(k2)} - \\frac{{{k0}}}{{x^2}}$', f'$0 = {dm(round(3 * k3, 3))} x^2 - {dm(round(2 * k2, 2))} x + {k1}$', f'$0 = {dm(round(6 * k3, 3))} x - {dm(round(2 * k2, 2))}$',
           f'$0 = {dm(k3)} x^2 - {dm(k2)} x + {k1} + \\frac{{{k0}}}{{x}}$']
    V.append(dict(p1=p1, x1t=et(x1, 0), x2t=et(x2, 0), E2t=et(E2, 0), x1=x1, x2=x2, E1=eu(E1, 0), E2=eu(E2, 0), a=dm(round(a, 6)), b=dm(round(b, 3)), xs=round(xs), g3=dm(g3), g2=dm(g2), g1=g1, g0=g0,
                  u=r2(rr[0]), o=r2(rr[1]), Gm=r2(G(xm)), k3=dm(k3), k2=dm(k2), k1=k1, k0=k0, xt=xt, Kdd=dm(round(Kdd, 3)),
                  a1A=f'$a = {dm(round(a, 6))}$, $b = {dm(round(b, 3))}$; ${round(xs)}$', a1B=f'$a = {dm(round(a, 6))}$, $b = {dm(round(b, 3))}$; ${round(xs / 2)}$',
                  a1C=f'$a = {dm(round(-a, 6))}$, $b = {dm(round(-b, 3))}$; ${round(xs)}$', a1D=f'$a = {dm(round(a * 2, 6))}$, $b = {dm(round(b, 3))}$; ${round(xs / 2)}$',
                  b1A=f'$\\approx {r2(rr[0])}$ und $\\approx {r2(rr[1])}$; $\\approx {r2(G(xm))}$', b1B=f'$\\approx {r2(rr[0])}$ und $\\approx {r2(rr[1])}$; $\\approx {r2(G(xm) + g0)}$',
                  b1C=f'$\\approx {r2(xm)}$ und $\\approx {r2(rr[1])}$; $\\approx {r2(G(xm))}$', b1D=f'$0$ und $\\approx {r2(rr[1])}$; $\\approx {r2(G(xm))}$',
                  c1A='progressiv' if Kdd > 0 else 'degressiv', c1B='degressiv' if Kdd > 0 else 'progressiv', c1C='linear', c1D='weder noch, da $K\'(x) > 0$',
                  c2A=eqs[0], c2B=eqs[1], c2C=eqs[2], c2D=eqs[3]))
T.write(V)

# ---------------------------------------------------------------- HTL 6 Qualitätstest bei Objektiven
T = Alt('bhs-2018-PT2-B-HTL-qualitätstest bei objektiven', 'objektive-cosinussatz-normalverteilung', 'Qualitätstest bei Objektiven: Dreiecke und Normalverteilung', ['teil b', 'cosinussatz', 'sinussatz', 'flaecheninhalt', 'normalverteilung'],
        grade=11, diff=3, mins=20)
T.context = 'Im Dreieck aus Kamera, Test-Chart und Scheinwerfer liegt der Winkel $\\alpha$ zwischen den Seiten $y$ und $z$, die Seite $x$ liegt $\\alpha$ gegenüber.'
T.mc('a1', 'B-HTL 2.1', 'Es gilt $\\alpha = [[o.al]]°$, $x = [[o.x]]$ cm und $z = [[o.z]]$ cm. Wie lang ist $y$?', 'Sinussatz: zuerst den Winkel gegenüber $z$, dann den Winkel gegenüber $y$.',
     '$\\gamma \\approx [[o.ga]]°$, $\\beta \\approx [[o.be]]°$, $y \\approx [[o.y]]$ cm')
T.mc('b1', 'B-HTL 2.1', 'Ein Siemensstern besteht aus [[o.n]] weißen und [[o.n]] schwarzen Abschnitten (gleichschenkelige Dreiecke mit Schenkel $a = [[o.a]]$ cm, Spitzenwinkel $\\alpha$). Wie groß sind $\\alpha$ und der Flächeninhalt eines Abschnitts?',
     '$\\alpha = \\frac{360°}{2n}$; $A = \\frac{a^2 \\sin \\alpha}{2}$.', '$\\alpha = [[o.asn]]°$; $A \\approx [[o.A]]$ cm²')
T.mc('c1', 'B-HTL 5.2', 'Die Linienpaare pro Bildhöhe sind normalverteilt mit $\\mu = [[o.mu]]$. Mit $[[o.pc]] \\%$ Wahrscheinlichkeit werden mindestens [[o.xc]] LP/BH erreicht. Wie groß ist $\\sigma$?',
     '$P(X \\ge [[o.xc]]) = [[o.pd]]$, $z$-Wert verwenden.', '$\\sigma \\approx [[o.sg]]$ LP/BH')
V = []
for (al, x, z), (n, a), (mu, pc, xc) in grid([(45, 121, 70), (50, 130, 80), (40, 110, 60), (55, 140, 90), (35, 100, 55)], [(18, 5), (24, 6), (12, 8), (36, 10), (20, 4)],
                                             [(1950, 97.7, 1900), (2000, 95, 1950), (1800, 90, 1760), (2100, 99, 2040)]):
    ga = math.degrees(math.asin(z * math.sin(math.radians(al)) / x))
    be = 180 - al - ga
    y = x * math.sin(math.radians(be)) / math.sin(math.radians(al))
    asn = 360 / (2 * n)
    A = a * a * math.sin(math.radians(asn)) / 2
    sg = (mu - xc) / zq(pc / 100)
    V.append(dict(al=al, x=x, z=z, ga=r1(ga), be=r1(be), y=r1(y), n=n, a=a, asn=dm(asn), A=r3(A), mu=mu, pc=dm(pc), xc=xc, pd=dm(pc / 100), sg=r1(sg),
                  a1A=f'$\\approx {r1(y)}$ cm', a1B=f'$\\approx {r1(x * math.sin(math.radians(ga)) / math.sin(math.radians(al)))}$ cm', a1C=f'$\\approx {r1(math.sqrt(x * x - z * z))}$ cm',
                  a1D=f'$\\approx {r1(math.sqrt(x * x + z * z - 2 * x * z * math.cos(math.radians(al))))}$ cm',
                  b1A=f'${dm(asn)}°$; $\\approx {r3(A)}$ cm²', b1B=f'${dm(360 / n)}°$; $\\approx {r3(a * a * math.sin(math.radians(360 / n)) / 2)}$ cm²', b1C=f'${dm(asn)}°$; $\\approx {r3(a * a * math.sin(math.radians(asn)))}$ cm²',
                  b1D=f'${dm(asn)}°$; $\\approx {r3(a * a * math.cos(math.radians(asn)) / 2)}$ cm²',
                  c1A=f'$\\approx {r1(sg)}$', c1B=f'$\\approx {r1((mu - xc) * zq(pc / 100))}$', c1C=f'$\\approx {r1((mu - xc) / zq(0.5 + pc / 200))}$', c1D=f'$\\approx {r1((mu - xc) / 2)}$' if abs((mu - xc) / 2 - sg) > 0.2 else f'$\\approx {r1(sg * 2)}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Papierflieger
T = Alt('bhs-2018-PT2-B-HTL-papierflieger', 'papierflieger-formel-din-format', 'Papierflieger: Strömungswiderstand und DIN-Format', ['teil b', 'formeln', 'umformen', 'funktionsbegriff', 'flaecheninhalt'],
        grade=10, diff=2, mins=20)
T.context = 'Für den Strömungskoeffizienten gilt $c = \\frac{F_W}{\\frac{1}{2} \\varrho v^2 A}$. DIN-Papier hat die Seitenlängen $a$ und $\\sqrt{2} \\cdot a$.'
T.mc('a1', 'A3 3.8', 'Wie lautet $F_W$, und wie ändert sich $F_W$, wenn $v$ [[o.kw]] wird?', 'Nach $F_W$ umformen; $F_W \\sim v^2$.', '$F_W = \\frac{1}{2} c \\varrho v^2 A$; $F_W$ wird [[o.k2w]].')
T.mc('b1', 'A3 3.1', 'Warum kann die Flugbahn eines Loopings nicht als Graph einer Funktion (Höhe abhängig von der horizontalen Entfernung) aufgefasst werden?', 'Eindeutigkeit der Zuordnung.',
     'Manchen horizontalen Entfernungen sind mehrere Höhen zugeordnet.')
T.mc('d1', 'B-HTL 2.1', 'Nach der ersten Faltung (beide oberen Ecken zur Mittellinie) entsteht ein Fünfeck mit $A = \\sqrt{2} a^2 - \\frac{a^2}{4}$. Wie groß ist $A$ für die kürzere Seite $a = [[o.a]]$ cm?',
     'Rechteck minus zwei rechtwinkelig-gleichschenkelige Dreiecke mit Kathete $\\frac{a}{2}$.', '$A \\approx [[o.A]]$ cm²')
V = []
for (kw, k2w, w2), (a, nm) in grid([('verdoppelt', 'vervierfacht', 'verdoppelt'), ('verdreifacht', 'verneunfacht', 'verdreifacht'), ('halbiert', 'geviertelt', 'halbiert'), ('vervierfacht', 'versechzehnfacht', 'vervierfacht')],
                                   [(21, 'A4'), (14.8, 'A5'), (29.7, 'A3'), (10.5, 'A6'), (42, 'A2'), (18.2, 'B5'), (25, 'B4')]):
    A = math.sqrt(2) * a * a - a * a / 4
    V.append(dict(kw=kw, k2w=k2w, a=dm(a), A=r2(A),
                  a1A=f'$F_W = \\frac{{1}}{{2}} c \\varrho v^2 A$; {k2w}', a1B=f'$F_W = \\frac{{1}}{{2}} c \\varrho v^2 A$; {w2}', a1C=f'$F_W = \\frac{{c}}{{\\frac{{1}}{{2}} \\varrho v^2 A}}$; {k2w}',
                  a1D=f'$F_W = \\frac{{2 c}}{{\\varrho v^2 A}}$; {w2}',
                  b1A='einer Entfernung mehrere Höhen', b1B='eine Höhe mehreren Entfernungen', b1C='die Bahn ist nicht stetig', b1D='die Höhe wird negativ',
                  d1A=f'$\\approx {r2(A)}$ cm²', d1B=f'$\\approx {r2(math.sqrt(2) * a * a)}$ cm²', d1C=f'$\\approx {r2(math.sqrt(2) * a * a - a * a / 2)}$ cm²', d1D=f'$\\approx {r2(math.sqrt(2) * a * a - a * a / 8)}$ cm²'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Gebäudetechnik
T = Alt('bhs-2018-PT2-B-HTL-gebäudetechnik', 'gebaeudetechnik-schalldaemmung-co2-dgl', 'Gebäudetechnik: Temperaturpolynom, Schalldämmung und CO₂-Lüftung', ['teil b', 'gleichungssystem', 'logarithmus', 'differentialgleichung', 'exponentialfunktion'],
        grade=12, diff=4, mins=30)
T.context = 'In der Gebäudetechnik spielen Temperatur, Schalldämmung und CO₂-Gehalt der Luft eine Rolle.'
T.mc('a1', 'B-HTL 3.2', 'Für $T(t) = a t^3 + b t^2 + c t + d$ gilt: $T(0) = [[o.T0]]$, bei $t = [[o.tw]]$ liegt ein Wendepunkt mit $T = [[o.Tw]]$, und $T([[o.te]]) = [[o.Te]]$. Welches Gleichungssystem stimmt?',
     'Wendepunkt: $T\'\'(t) = 0$.', '[[o.a1A]]')
T.mc('b1', 'A2 2.3', 'Für $R_{Ges} = -10 \\lg(f_F \\cdot 10^{-R_F/10} + (1 - f_F) \\cdot 10^{-R_Z/10})$ mit $R_F = [[o.RF]]$ dB und $R_Z = [[o.RZ]]$ dB wird $R_{Ges} \\ge [[o.Rg]]$ dB gefordert. Wie groß darf das Fenster in einer $[[o.W]]$-m²-Wand höchstens sein?',
     'Gleichung für $R_{Ges} = [[o.Rg]]$ nach $f_F$ lösen.', '$f_F \\approx [[o.fF]]$; Fensterfläche $\\approx [[o.AF]]$ m²')
T.mc('c1', 'B-HTL 4.7', 'In einem Zimmer mit $[[o.VR]]$ m³ Luft beträgt der CO₂-Gehalt anfangs $[[o.c0]]$ Vol.-%. Es gilt $\\frac{dV}{dt} = [[o.r]] - \\frac{V}{[[o.k]]}$ ($t$ in min). Nach welcher Zeit ist der CO₂-Gehalt halbiert?',
     '$V(t) = C e^{-t/[[o.k]]} + [[o.Vs]]$.', '$V(0) = [[o.V0]]$; $V(t) = [[o.C]] e^{-t/[[o.k]]} + [[o.Vs]]$; halbiert nach $\\approx [[o.th]]$ min')
V = []
for (T0, tw, Tw, te, Te), (RF, RZ, Rg, W), (VR, c0, r, k) in grid([(-5, 98, 8, 210, 20), (-3, 90, 9, 200, 21), (-6, 100, 7, 220, 19), (-2, 85, 10, 190, 22), (-4, 95, 6, 205, 18)],
                                                                   [(43, 65, 55, 50), (40, 60, 52, 40), (45, 68, 57, 60), (38, 62, 50, 30)], [(45, 0.2, 0.006, 3), (30, 0.25, 0.004, 4), (60, 0.15, 0.009, 2), (50, 0.3, 0.005, 5)]):
    eqs = lambda w1, w2: (f'$d = {T0}$, $a \\cdot {tw}^3 + b \\cdot {tw}^2 + c \\cdot {tw} + d = {Tw}$, $a \\cdot {te}^3 + b \\cdot {te}^2 + c \\cdot {te} + d = {Te}$, ${w1}$')
    good = eqs('6 a \\cdot ' + str(tw) + ' + 2 b = 0', '')
    b1 = eqs('3 a \\cdot ' + str(tw) + '^2 + 2 b \\cdot ' + str(tw) + ' + c = 0', '')
    b2 = f'$d = {T0}$, $a \\cdot {tw}^3 + b \\cdot {tw}^2 + c \\cdot {tw} + d = {Tw}$, $a \\cdot {te}^3 + b \\cdot {te}^2 + c \\cdot {te} + d = {Te}$, $6 a \\cdot {te} + 2 b = 0$'
    b3 = f'$d = 0$, $a \\cdot {tw}^3 + b \\cdot {tw}^2 + c \\cdot {tw} + d = {Tw}$, $a \\cdot {te}^3 + b \\cdot {te}^2 + c \\cdot {te} + d = {Te}$, $6 a \\cdot {tw} + 2 b = 0$'
    fF = solve(lambda f: -10 * math.log10(f * 10 ** (-RF / 10) + (1 - f) * 10 ** (-RZ / 10)) - Rg, 0, 1)
    V0 = VR * c0 / 100
    Vs = r * k
    if V0 / 2 <= Vs:
        continue
    th = k * math.log((V0 - Vs) / (V0 / 2 - Vs))
    V.append(dict(T0=T0, tw=tw, Tw=Tw, te=te, Te=Te, RF=RF, RZ=RZ, Rg=Rg, W=W, fF=r4(fF), AF=r2(fF * W), VR=VR, c0=dm(c0), r=dm(r), k=k, Vs=dm(round(Vs, 4)), V0=dm(round(V0, 4)), C=dm(round(V0 - Vs, 4)), th=r2(th),
                  a1A=good, a1B=b1, a1C=b2, a1D=b3,
                  b1A=f'$\\approx {r2(fF * W)}$ m²', b1B=f'$\\approx {r2((1 - fF) * W)}$ m²', b1C=f'$\\approx {r2(fF * W * 10)}$ m²', b1D=f'$\\approx {r2(W * (RZ - Rg) / (RZ - RF))}$ m²',
                  c1A=f'$\\approx {r2(th)}$ min', c1B=f'$\\approx {r2(k * math.log(2))}$ min', c1C=f'$\\approx {r2(k * math.log((V0 - Vs) / (V0 / 2)))}$ min', c1D=f'$\\approx {r2(th * 2)}$ min'))
T.write(V)
