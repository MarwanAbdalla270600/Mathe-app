"""Altmatura BHS – Teil B HAK: Hotelerweiterung (2018-PT1), Kaffeeautomat (2018-PT2), Parkgarage (2020-PT1),
Seifenherstellung (2020-PT2). Gozinto-Graphen und Kapitalwertkurven werden durch Tabellen bzw. Werte ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, r0, r1, r2, r3, r4

seed(24124)


def mat(rows):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(' & '.join(dm(round(x, 4)) for x in r) for r in rows) + ' \\end{pmatrix}'


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def eur(x):
    return '€ ' + et(x)


def ann(q, n):
    return (q ** n - 1) / (q - 1) / q ** n


# ---------------------------------------------------------------- HAK 6 Seifenherstellung (2020-PT2)
T = Alt('bhs-2020-PT2-B-HAK-seifenherstellung', 'seifen-zweistufige-produktion-lager', 'Seifenherstellung: zweistufige Produktion und Lagerbestand',
        ['teil b', 'matrizen', 'gozinto', 'bedarfsrechnung', 'verflechtung'], grade=12, diff=3, mins=25)
T.context = ('Aus Sheabutter (R1), Ölen (R2) und Natronlauge (R3) werden die Seifen S1 und S2 hergestellt: Für 1 ME S1 braucht man [[o.a1]] ME R1, [[o.a2]] ME R2 und [[o.a3]] ME R3, '
             'für 1 ME S2 [[o.b2]] ME R2 und [[o.b3]] ME R3. Eine Packung P1 enthält [[o.p11]] ME S1 und [[o.p21]] ME S2, eine Packung P2 [[o.p12]] ME S1 und [[o.p22]] ME S2.')
T.mc('a1', 'B-HAK 2.3', 'Wie lautet die Matrix $A$, die den Rohstoffbedarf für die Packungen beschreibt (Zeilen R1, R2, R3; Spalten P1, P2)?', '$A = M_1 \\cdot M_2$ (Rohstoffe–Seifen mal Seifen–Packungen).', '$A = [[o.A]]$')
T.mc('a2', 'B-HAK 2.2', 'Ein Kunde bestellt [[o.n1]] Packungen P1 und [[o.n2]] Packungen P2. Welcher Rohstoffbedarf ergibt sich?', '$A \\cdot \\begin{pmatrix} [[o.n1]] \\\\ [[o.n2]] \\end{pmatrix}$.', '$[[o.req]]$')
T.mc('b1', 'B-HAK 2.1', 'In einer Verflechtungstabelle (Zeilen R1, R2, R3, S3, S4, P) stehen in der Zeile R3 die Einträge [[o.c3]] (Spalte S3) und [[o.d3]] (Spalte S4), sonst 0. Was gibt die Zeilensumme [[o.s3]] an?',
     'Zeile = Verbrauch des Rohstoffs je ME der Spaltenprodukte.', 'Für 1 ME S3 und 1 ME S4 benötigt man zusammen [[o.s3]] ME R3.')
T.mc('b2', 'B-HAK 2.1', 'Für 1 ME S3 bzw. S4 braucht man [[o.c1]] bzw. [[o.d1]] ME R1 und [[o.c2]] bzw. [[o.d2]] ME R2. Im Lager sind [[o.L1]] ME R1 und [[o.L2]] ME R2. Können je [[o.m]] ME S3 und S4 hergestellt werden?',
     'Bedarf berechnen und mit dem Lagerstand vergleichen.', '[[o.verd]]')
V = []
for (a1, a2, a3, b2, b3), (p11, p21, p12, p22), (n1, n2), (c1, d1, c2, d2, c3, d3, m, L1, L2) in grid(
        [(35, 80, 15, 50, 6), (30, 70, 12, 45, 5), (40, 90, 18, 55, 8), (25, 60, 10, 40, 4)], [(2, 1, 2, 3), (1, 2, 3, 1), (2, 2, 1, 3), (3, 1, 1, 2)], [(20, 30), (15, 25), (40, 10), (30, 30)],
        [(15, 10, 75, 52, 9.6, 8.5, 50, 1260, 6340), (12, 8, 70, 50, 8, 7.5, 40, 820, 4800), (14, 11, 80, 55, 9, 9, 60, 1500, 8100), (16, 9, 72, 48, 10, 8, 30, 760, 3500)]):
    M1 = [[a1, 0], [a2, b2], [a3, b3]]
    M2 = [[p11, p12], [p21, p22]]
    A = mul(M1, M2)
    req = [A[i][0] * n1 + A[i][1] * n2 for i in range(3)]
    need1, need2 = m * (c1 + d1), m * (c2 + d2)
    ok1, ok2 = need1 <= L1, need2 <= L2
    if ok1 and ok2:
        verd = f'Ja: benötigt werden {need1} ME R1 und {need2} ME R2.'
    else:
        verd = f'Nein: benötigt werden {need1} ME R1 und {need2} ME R2; ' + ('R1' if not ok1 else 'R2') + ' reicht nicht.'
    wrong = f'Ja: benötigt werden {m * c1 + d1} ME R1 und {m * c2 + d2} ME R2.' if not (ok1 and ok2) else f'Nein: benötigt werden {need1} ME R1 und {need2} ME R2; R2 reicht nicht.'
    vec = lambda v: '\\begin{pmatrix} ' + ' \\\\ '.join(str(x) for x in v) + ' \\end{pmatrix}'
    V.append(dict(a1=a1, a2=a2, a3=a3, b2=b2, b3=b3, p11=p11, p21=p21, p12=p12, p22=p22, A=mat(A), n1=n1, n2=n2, req=vec(req), c1=c1, d1=d1, c2=c2, d2=d2, c3=de(c3), d3=de(d3), s3=de(round(c3 + d3, 2)), m=m, L1=L1, L2=L2, verd=verd,
                  a1A=f'$A = {mat(A)}$', a1B=f'$A = {mat(mul(M1, [[p11, p21], [p12, p22]]))}$' if mul(M1, [[p11, p21], [p12, p22]]) != A else f'$A = {mat([[x + 1 for x in r] for r in A])}$',
                  a1C=f'$A = {mat([[a1 * p11, a1 * p12], [a2 * p11, b2 * p22], [a3 * p11, b3 * p22]])}$', a1D=f'$A = {mat([[a1 + p11, a1 + p12], [a2 + b2, a2 + b2], [a3 + b3, a3 + b3]])}$',
                  a2A=f'${vec(req)}$', a2B=f'${vec([A[i][0] * n2 + A[i][1] * n1 for i in range(3)])}$', a2C=f'${vec([M1[i][0] * n1 + M1[i][1] * n2 for i in range(3)])}$', a2D=f'${vec([(A[i][0] + A[i][1]) * (n1 + n2) for i in range(3)])}$',
                  b1A=f'Für 1 ME S3 und 1 ME S4 benötigt man zusammen {de(round(c3 + d3, 2))} ME R3.', b1B=f'In einer Geschenkpackung sind {de(round(c3 + d3, 2))} ME R3 enthalten.',
                  b1C=f'Aus 1 ME R3 entstehen {de(round(c3 + d3, 2))} ME Seife.', b1D=f'Für 1 ME S3 benötigt man {de(round(c3 + d3, 2))} ME R3.',
                  b2A=verd, b2B=wrong, b2C=f'Ja: der Lagerstand übersteigt {L1 + L2 - 1} ME.', b2D=f'Nein: benötigt werden {2 * need1} ME R1 und {2 * need2} ME R2.'))
T.write(V)

# ---------------------------------------------------------------- HAK 8 Parkgarage (2020-PT1)
T = Alt('bhs-2020-PT1-B-HAK-parkgarage', 'parkgarage-barwert-wartung-auslastung', 'Parkgarage: Barwert von Betriebs- und Wartungskosten, Auslastung und Kapitalwert',
        ['teil b', 'barwert', 'rentenrechnung', 'kapitalwert', 'interner-zinssatz', 'prozentrechnung'], grade=12, diff=3, mins=25)
T.context = 'Eine Baugesellschaft errichtet eine Parkgarage; Nutzungsdauer [[o.n]] Jahre, kalkulatorischer Zinssatz [[o.i]] % p.a.'
T.mc('a1', 'B-HAK 3.3', 'Die jährlich nachschüssigen Betriebskosten betragen [[o.Bt]]. Wie groß ist ihr Barwert für die gesamte Nutzungsdauer?', '$B = [[o.B]] \\cdot \\frac{q^{[[o.n]]} - 1}{q - 1} \\cdot \\frac{1}{q^{[[o.n]]}}$.', '[[o.BWt]]')
T.mc('b1', 'B-HAK 3.2', 'Wartungskosten fallen nach 10, 20 und 30 Jahren an: $W_1 = W_2 =$ [[o.Wt]]; der Barwert aller Wartungskosten beträgt [[o.WBt]]. Wie hoch ist $W_3$?',
     '$B = \\frac{W_1}{q^{10}} + \\frac{W_2}{q^{20}} + \\frac{W_3}{q^{30}}$.', '$W_3 \\approx$ [[o.W3t]]')
T.mc('c1', 'B-HAK 3.5', 'Die Monatsmiete beträgt [[o.Mt]] pro Platz, die Garage hat [[o.P]] Plätze, erwartet werden monatliche Mieteinnahmen von [[o.Et]]. Mit welchem Auslastungsgrad wird gerechnet?', 'Einnahmen = Miete · Plätze · Auslastung.', '[[o.au]] %')
T.mc('d1', 'B-HAK 3.6', 'Beim kalkulatorischen Zinssatz von [[o.ix]] % ist der Kapitalwert $-$[[o.Cxt]]. Die Anschaffungskosten werden um [[o.dt]] gesenkt. Welche Aussage über den internen Zinssatz trifft zu?',
     'Geringere Anschaffungskosten verschieben die Kapitalwertkurve nach oben.', '[[o.d1s]]')
V = []
for (n, i), B, (W, W3), (Mi, P, au), (ix, Cx, dd) in grid([(40, 4), (30, 3.5), (35, 3), (40, 5), (25, 4.5)], [64000, 50000, 72000, 45000], [(60000, 80000), (50000, 75000), (40000, 60000), (70000, 90000)],
                                                    [(105, 120, 80), (90, 150, 85), (120, 100, 75), (80, 200, 90)], [(10, 150000, 200000), (8, 80000, 100000), (12, 120000, 150000), (9, 60000, 120000)]):
    q = 1 + i / 100
    BW = B * ann(q, n)
    WB = W / q ** 10 + W / q ** 20 + W3 / q ** 30
    E = Mi * P * au / 100
    up = dd > Cx
    d1s = f'Der interne Zinssatz steigt auf über {ix} %.' if up else f'Der interne Zinssatz steigt, bleibt aber unter {ix} %.'
    d1w = f'Der interne Zinssatz steigt, bleibt aber unter {ix} %.' if up else f'Der interne Zinssatz steigt auf über {ix} %.'
    V.append(dict(n=n, i=de(i), B=B, Bt=eur(B), BWt=eur(BW), Wt=eur(W), WBt=eur(WB), W3t=eur(W3), Mt=eur(Mi), P=P, Et=eur(E), au=au, ix=ix, Cxt=eur(Cx), dt=eur(dd), d1s=d1s,
                  a1A=eur(BW), a1B=eur(B * n), a1C=eur(B * (q ** n - 1) / (q - 1)), a1D=eur(B * ann(q, n) * q),
                  b1A=f'$W_3 \\approx$ {eur(W3)}', b1B=f'$W_3 \\approx$ {eur(WB - W / q ** 10 - W / q ** 20)}', b1C=f'$W_3 \\approx$ {eur((WB - 2 * W / q ** 15) * q ** 30)}', b1D=f'$W_3 \\approx$ {eur(WB * q ** 30 - 2 * W)}',
                  c1A=f'{au} %', c1B=f'{r1(E / (Mi * P) * 100 * 1.25)} %'.replace('{,}', ','), c1C=f'{100 - au} %', c1D=f'{r1(E / Mi)} %'.replace('{,}', ','),
                  d1A=d1s, d1B=d1w, d1C=f'Der interne Zinssatz bleibt gleich ({ix} %), nur der Kapitalwert ändert sich.', d1D='Der interne Zinssatz sinkt, weil die Rückflüsse kleiner werden.'))
T.write(V)

# ---------------------------------------------------------------- HAK 7 Kaffeeautomat (2018-PT2)
T = Alt('bhs-2018-PT2-B-HAK-kaffeeautomat', 'kaffeeautomat-leasing-kapitalwert-bayes', 'Kaffeeautomat: Leasing, Kapitalwert und bedingte Wahrscheinlichkeit',
        ['teil b', 'effektivzinssatz', 'leasing', 'kapitalwert', 'baumdiagramm', 'bedingte-wahrscheinlichkeit'], grade=12, diff=3, mins=25)
T.context = 'Ein Elternverein schafft einen Kaffeeautomaten um [[o.Kt]] an.'
T.mc('a1', 'B-HAK 3.4', 'Leasingangebot: Anzahlung [[o.At]], [[o.n]] Monatsraten zu [[o.Rt]] (ab einem Monat nach Vertragsabschluss), Restwert [[o.RWt]] mit der letzten Rate. Wie hoch ist der effektive Jahreszinssatz?',
     '$[[o.K]] = [[o.A]] + [[o.R]] \\cdot \\frac{q_{12}^{[[o.n]]} - 1}{q_{12} - 1} \\cdot \\frac{1}{q_{12}^{[[o.n]]}} + \\frac{[[o.RW]]}{q_{12}^{[[o.n]]}}$; $i = q_{12}^{12} - 1$.', '$i \\approx [[o.ie]] \\%$')
T.mc('b1', 'B-HAK 3.6', 'Annahmen: [[o.cups]] Becher pro Tag an [[o.days]] Tagen pro Jahr, Wareneinsatz [[o.wc]] Cent, Verkaufspreis [[o.vp]] Cent, Wartung [[o.Wt]] pro Jahr; nach 4 Jahren Verkauf um [[o.RWt]]. Wie groß ist der Kapitalwert bei [[o.ik]] % p.a.?',
     'Rückfluss = Einnahmen − Ausgaben; im 4. Jahr plus Verkaufserlös.', 'jährlicher Rückfluss [[o.CFt]]; $C_0 \\approx$ [[o.C0t]]')
T.mc('c1', 'B-HAK 5.4', 'An [[o.d1]] von [[o.dT]] Schultagen hat Chiara Nachmittagsunterricht; dann trinkt sie mit [[o.pa]] % Kaffee, sonst mit [[o.pb]] %. Mit welcher Wahrscheinlichkeit hat sie Nachmittagsunterricht, wenn sie Kaffee getrunken hat?',
     'Satz von Bayes.', '$\\approx [[o.P]]$')
T.mc('c2', 'B-HAK 5.4', 'Welches Ereignis hat die Wahrscheinlichkeit $\\frac{[[o.d0]]}{[[o.dT]]} \\cdot [[o.qb]]$?', 'Pfad „kein Nachmittagsunterricht“ – „kein Kaffee“.', 'Chiara hat keinen Nachmittagsunterricht und trinkt keinen Kaffee.')
V = []
for (K, A, n, Rm, RW), (cups, days, wc, vp, W, ik), (d1, dT, pa, pb) in grid([(5500, 1000, 48, 100, 900), (6000, 1200, 36, 130, 1000), (4800, 800, 48, 85, 700), (7000, 1500, 60, 95, 1200), (5000, 500, 48, 105, 600)],
                                                                         [(150, 200, 30, 45, 1400, 1.8), (120, 190, 25, 40, 1200, 2), (180, 200, 35, 50, 1600, 1.5), (100, 180, 30, 50, 1000, 2.5)],
                                                                         [(80, 200, 90, 20), (60, 180, 85, 25), (100, 200, 80, 30), (50, 190, 95, 15)]):
    q12 = solve(lambda x: A + Rm * ann(x, n) + RW / x ** n - K, 1.0000001, 1.1)
    ie = q12 ** 12 - 1
    ie_wrong = (q12 - 1) * 12
    E = cups * days * vp / 100
    Aus = cups * days * wc / 100 + W
    CF = E - Aus
    qk = 1 + ik / 100
    C0 = -K + sum(CF / qk ** t for t in range(1, 5)) + RW / qk ** 4
    P = d1 / dT * pa / 100 / (d1 / dT * pa / 100 + (dT - d1) / dT * pb / 100)
    V.append(dict(K=K, Kt=eur(K), A=A, At=eur(A), n=n, R=Rm, Rt=eur(Rm), RW=RW, RWt=eur(RW), ie=r2(ie * 100), cups=cups, days=days, wc=wc, vp=vp, Wt=eur(W), ik=de(ik), CFt=eur(CF), C0t=eur(C0),
                  d1=d1, dT=dT, d0=dT - d1, pa=pa, pb=pb, qb=dm(1 - pb / 100), P=r4(P),
                  a1A=f'$\\approx {r2(ie * 100)} \\%$', a1B=f'$\\approx {r2(ie_wrong * 100)} \\%$', a1C=f'$\\approx {r2((q12 - 1) * 100)} \\%$', a1D=f'$\\approx {r2(((A + Rm * n + RW) / K - 1) * 100)} \\%$',
                  b1A=f'{eur(CF)}; $C_0 \\approx$ {eur(C0)}', b1B=f'{eur(CF)}; $C_0 \\approx$ {eur(-K + sum(CF / qk ** t for t in range(1, 5)))}', b1C=f'{eur(E)}; $C_0 \\approx$ {eur(-K + sum(E / qk ** t for t in range(1, 5)) + RW / qk ** 4)}',
                  b1D=f'{eur(CF)}; $C_0 \\approx$ {eur(-K + 4 * CF + RW)}',
                  c1A=f'$\\approx {r4(P)}$', c1B=f'$\\approx {r4(d1 / dT * pa / 100)}$', c1C=f'$\\approx {r4(pa / 100)}$', c1D=f'$\\approx {r4(1 - P)}$',
                  c2A='Chiara hat keinen Nachmittagsunterricht und trinkt keinen Kaffee.', c2B='Chiara hat keinen Nachmittagsunterricht und trinkt Kaffee.',
                  c2C='Chiara hat Nachmittagsunterricht und trinkt keinen Kaffee.', c2D='Chiara trinkt keinen Kaffee.'))
T.write(V)

# ---------------------------------------------------------------- HAK 9 Hotelerweiterung (2018-PT1)
T = Alt('bhs-2018-PT1-B-HAK-hotelerweiterung', 'hotelerweiterung-kapitalwert-mirr-kredit', 'Hotelerweiterung: Einnahmen, Kapitalwert, modifizierter interner Zinssatz und Kredit',
        ['teil b', 'kapitalwert', 'modifizierter-interner-zinssatz', 'endwert', 'effektivzinssatz'], grade=12, diff=3, mins=25)
T.context = 'Ein Hotel plant mit einer Investitionssumme von [[o.It]] die Errichtung von [[o.z]] zusätzlichen Zimmern.'
T.mc('a1', 'B-HAK 3.1', 'Je Zimmer wird im 1. Jahr mit [[o.nn]] Nächtigungen zu [[o.pr]] € gerechnet; [[o.p1]] % des Erlöses entfallen auf Warenverbrauch, [[o.p2]] % auf Personal und [[o.p3]] % auf Betriebskosten. Wie hoch sind Einnahmen und Ausgaben im 1. Jahr?',
     'Einnahmen = Zimmer · Nächtigungen · Preis; Ausgaben = Summe der Prozentsätze davon.', 'Einnahmen [[o.Et]], Ausgaben [[o.At]]')
T.mc('b1', 'B-HAK 3.6', 'Bei gleich hohen jährlichen Rückflüssen über 20 Jahre beträgt der Kapitalwert bei einem kalkulatorischen Zinssatz von 0 % [[o.C0t]]. Wie hoch sind die jährlichen Rückflüsse?',
     'Bei 0 % werden die Rückflüsse nicht abgezinst: $C_0 = -I + 20 \\cdot R$.', '$R =$ [[o.Rt]]')
T.mc('c1', 'B-HAK 3.6', 'Erwartet werden 20 Jahre lang jährliche Rückflüsse von [[o.Rct]], wiederveranlagt zu [[o.iw]] % p.a. Wie groß ist der modifizierte interne Zinssatz, und ist die Investition (gemessen am Wiederveranlagungszinssatz) vorteilhaft?',
     '$E = R \\cdot \\frac{q^{20} - 1}{q - 1}$; $I \\cdot (1 + i_{mod})^{20} = E$.', '$i_{mod} \\approx [[o.im]] \\%$ – [[o.verd]]')
T.mc('d1', 'B-HAK 3.4', 'Ein Kredit über [[o.Kt]] wird in [[o.ny]] Jahren mit nachschüssigen Semesterraten von [[o.SRt]] zurückgezahlt. Wie hoch ist der effektive Jahreszinssatz?', '$K = R \\cdot \\frac{q_2^{n} - 1}{q_2 - 1} \\cdot \\frac{1}{q_2^{n}}$; $i = q_2^2 - 1$.', '$i \\approx [[o.ie]] \\%$')
V = []
for (I, z, nn, pr, p1, p2, p3), (rq, iw), (Kk, ny, SR) in grid([(1650000, 15, 165, 87, 13, 31, 28), (1200000, 12, 180, 95, 15, 30, 25), (2000000, 20, 150, 80, 12, 32, 26), (900000, 8, 200, 110, 14, 28, 30)],
                                                              [(0.0473, 1.5), (0.055, 2), (0.052, 1), (0.06, 2.5)], [(800000, 15, 38100), (600000, 10, 36000), (1000000, 20, 39000), (500000, 12, 26000)]):
    Rc = round(I * rq, -3)
    E = z * nn * pr
    Aus = E * (p1 + p2 + p3) / 100
    C0 = 350000 if I == 1650000 else round(I * 0.2, -4)
    Rr = (C0 + I) / 20
    qw = 1 + iw / 100
    EW = Rc * (qw ** 20 - 1) / (qw - 1)
    im = (EW / I) ** (1 / 20) - 1
    vor = im > iw / 100
    verd = 'vorteilhaft' if vor else 'nicht vorteilhaft'
    q2 = solve(lambda x: SR * ann(x, 2 * ny) - Kk, 1.0000001, 1.2)
    ie = q2 ** 2 - 1
    V.append(dict(It=eur(I), z=z, nn=nn, pr=pr, p1=p1, p2=p2, p3=p3, Et=eur(E), At=eur(Aus), C0t=eur(C0), Rt=eur(Rr), Rct=eur(Rc), iw=de(iw), im=r2(im * 100), verd=verd, Kt=eur(Kk), ny=ny, SRt=eur(SR), ie=r2(ie * 100),
                  a1A=f'Einnahmen {eur(E)}, Ausgaben {eur(Aus)}', a1B=f'Einnahmen {eur(E)}, Ausgaben {eur(E - Aus)}', a1C=f'Einnahmen {eur(nn * pr)}, Ausgaben {eur(nn * pr * (p1 + p2 + p3) / 100)}',
                  a1D=f'Einnahmen {eur(E)}, Ausgaben {eur(E * (p1 + p2 + p3) / 100 + I / 20)}',
                  b1A=f'$R =$ {eur(Rr)}', b1B=f'$R =$ {eur(C0 / 20)}', b1C=f'$R =$ {eur(I / 20)}', b1D=f'$R =$ {eur((I - C0) / 20)}',
                  c1A=f'$i_{{mod}} \\approx {r2(im * 100)} \\%$ – {verd}', c1B=f'$i_{{mod}} \\approx {r2(im * 100)} \\%$ – ' + ('nicht vorteilhaft' if vor else 'vorteilhaft'),
                  c1C=f'$i_{{mod}} \\approx {r2(((Rc * 20 / I) ** (1 / 20) - 1) * 100)} \\%$ – {verd}', c1D=f'$i_{{mod}} \\approx {r2((EW / I - 1) * 100)} \\%$ – vorteilhaft',
                  d1A=f'$i \\approx {r2(ie * 100)} \\%$', d1B=f'$i \\approx {r2((q2 - 1) * 200)} \\%$', d1C=f'$i \\approx {r2((q2 - 1) * 100)} \\%$', d1D=f'$i \\approx {r2(((SR * 2 * ny / Kk) - 1) / ny * 100)} \\%$'))
T.write(V)
