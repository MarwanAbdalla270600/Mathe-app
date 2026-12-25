"""Altmatura BHS – Teil B HAK 2016/2017: Staatseinnahmen und -ausgaben (2016-PT1), Konten (2016-PT2),
Druckmaschine (2016-PT3), Spam (2017-PT1). Tabellen- und Zeichenteile werden als Auswahlaufgaben umgesetzt."""
import math, sys, pathlib, statistics
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, linreg, r0, r1, r2, r3, r4

seed(25125)


def eur(x):
    return '€ ' + et(x)


def binom_ge(n, p, k):
    return 1 - sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k))


def corr(xs, ys):
    mx, my = statistics.mean(xs), statistics.mean(ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))


def pct(p):
    return ('+' if p > 0 else '') + de(p)


# ---------------------------------------------------------------- HAK 9 Staatseinnahmen und -ausgaben (2016-PT1)
T = Alt('bhs-2016-PT1-B-HAK-staatseinnahmen und ausgaben', 'staatsausgaben-regression-geometrisches-mittel', 'Staatseinnahmen und -ausgaben: Regression, Korrelation, mittlere Änderung und Integral',
        ['teil b', 'lineare-regression', 'korrelation', 'geometrisches-mittel', 'quadratische-funktion', 'integral'], grade=12, diff=3, mins=25)
T.context = 'Die Statistik Austria veröffentlicht Einnahmen und Ausgaben des Staates.'
T.mc('a1', ['B-HAK 5.2', 'B-HAK 5.3'], 'Ausgaben in Mrd. Euro ($t = 0$ für [[o.y0]]): [[o.tab]]. Welche Regressionsgerade und welcher Korrelationskoeffizient ergeben sich, und welche Ausgaben prognostiziert das Modell für [[o.yp]]?',
     'Lineare Regression mit Technologie; $f([[o.tp]])$ berechnen.', '$f(t) \\approx [[o.k]] t + [[o.d]]$, $r \\approx [[o.r]]$; Prognose $\\approx [[o.fp]]$ Mrd. Euro')
T.mc('b1', 'B-HAK 5.5', 'Die Einnahmen aus Einkommen- und Vermögensteuern änderten sich gegenüber dem Vorjahr um [[o.ch]]. Wie groß ist die mittlere prozentuelle Änderung pro Jahr?', 'Geometrisches Mittel der Änderungsfaktoren.', '$\\approx [[o.gm]] \\%$')
T.mc('c1', 'A4 4.4', 'Für das Vermögenseinkommen gilt $V(t) = -[[o.a]] t^2 + [[o.b]] t + [[o.c]]$ ($t$ in Jahren ab [[o.yv]], $V$ in Mrd. Euro). Wo liegt das Maximum, und was beschreibt $\\int_0^{[[o.T]]} V(t) \\, dt \\approx [[o.I]]$?',
     '$V\'(t) = 0$; das Integral summiert jährliche Werte näherungsweise auf.', 'Maximum bei $t \\approx [[o.tm]]$; das Integral beschreibt näherungsweise die Summe der Vermögenseinkommen über [[o.T]] Jahre (in Mrd. Euro).')
DATA = [(2006, [127.293, 133.180, 139.494, 145.333, 150.593, 151.881, 158.735], 2015), (2005, [98.4, 101.2, 105.9, 108.1, 112.6, 114.0, 118.8], 2014),
        (2008, [64.2, 66.0, 69.1, 70.4, 73.8, 74.9], 2016), (2010, [210.5, 214.8, 221.6, 223.9, 230.2, 236.4, 238.1], 2019)]
CH = [(6.0, 10.0, 8.1, -11.1), (4.5, -3.2, 7.8, 2.1), (-5.0, 12.0, 3.5, 6.0), (8.0, 6.5, -9.0, 4.0), (2.0, 3.0, -1.5, 9.5)]
V = []
for (y0, ys, yp), ch, (a, b, c, yv) in grid(DATA, CH, [(0.0027, 0.1732, 0.8381, 1976), (0.004, 0.22, 1.2, 1980), (0.0035, 0.19, 0.9, 1978), (0.005, 0.3, 2.0, 1985), (0.003, 0.15, 1.1, 1975)]):
    ts = list(range(len(ys)))
    k, d = linreg(ts, ys)
    r = corr(ts, ys)
    tp = yp - y0
    gm = math.prod(1 + p / 100 for p in ch) ** (1 / len(ch)) - 1
    tm = b / (2 * a)
    T_ = 36
    I = -a * T_ ** 3 / 3 + b * T_ ** 2 / 2 + c * T_
    V.append(dict(y0=y0, tab='; '.join(f'{y0 + t}: {de(y)}' for t, y in zip(ts, ys)), yp=yp, tp=tp, k=r2(k), d=r2(d), r=r3(r), fp=r1(k * tp + d), ch=', '.join(pct(p) + ' %' for p in ch), gm=r2(gm * 100),
                  a=dm(a), b=dm(b), c=dm(c), yv=yv, T=T_, I=r2(I), tm=r1(tm),
                  a1A=f'$f(t) \\approx {r2(k)} t + {r2(d)}$, $r \\approx {r3(r)}$; $\\approx {r1(k * tp + d)}$', a1B=f'$f(t) \\approx {r2(k)} t + {r2(d)}$, $r \\approx {r3(r)}$; $\\approx {r1(k * (tp - 1) + d)}$',
                  a1C=f'$f(t) \\approx {r2(d)} t + {r2(k)}$, $r \\approx {r3(r)}$; $\\approx {r1(d * tp + k)}$', a1D=f'$f(t) \\approx {r2(k)} t + {r2(d)}$, $r \\approx {r3(r * r)}$; $\\approx {r1(k * tp + d + k)}$',
                  b1A=f'$\\approx {r2(gm * 100)} \\%$', b1B=f'$\\approx {r2(sum(ch) / len(ch))} \\%$', b1C=f'$\\approx {r2((math.prod(1 + p / 100 for p in ch) - 1) * 100)} \\%$', b1D=f'$\\approx {r2(sum(abs(p) for p in ch) / len(ch))} \\%$',
                  c1A=f'Maximum bei $t \\approx {r1(tm)}$; das Integral beschreibt näherungsweise die Summe der Vermögenseinkommen über {T_} Jahre (in Mrd. Euro).',
                  c1B=f'Maximum bei $t \\approx {r1(tm)}$; das Integral beschreibt das durchschnittliche jährliche Vermögenseinkommen.',
                  c1C=f'Maximum bei $t \\approx {r1(b / a)}$; das Integral beschreibt näherungsweise die Summe der Vermögenseinkommen über {T_} Jahre (in Mrd. Euro).',
                  c1D=f'Maximum bei $t \\approx {r1(tm)}$; das Integral beschreibt die Änderung des Vermögenseinkommens in {T_} Jahren.'))
T.write(V)

# ---------------------------------------------------------------- HAK 9 Konten (2016-PT2)
T = Alt('bhs-2016-PT2-B-HAK-konten', 'konten-vierfeldertafel-unabhaengigkeit', 'Konten: Vierfeldertafel, Binomialverteilung und Unabhängigkeit',
        ['teil b', 'vierfeldertafel', 'binomialverteilung', 'unabhaengigkeit', 'wahrscheinlichkeit'], grade=11, diff=2, mins=15)
T.context = 'Von den Kunden einer Bankfiliale besitzen [[o.g]] % ein Gehaltskonto ($G$) und [[o.s]] % ein Sparkonto ($S$); [[o.gs]] % besitzen beide.'
T.mc('a1', 'B-HAK 5.4', 'Wie viel Prozent der Kunden besitzen weder ein Gehalts- noch ein Sparkonto?', 'Vierfeldertafel: $100 \\% - (g + s - gs)$.', '[[o.w]] %')
T.mc('a2', 'A5 5.3', 'Mit welcher Wahrscheinlichkeit besitzen von [[o.n]] zufällig ausgewählten Kunden mindestens [[o.k]] weder ein Gehalts- noch ein Sparkonto?', 'Binomialverteilung mit $n = [[o.n]]$, $p = [[o.p]]$.', '$\\approx [[o.P]]$')
T.mc('b1', 'B-HAK 5.4', 'Sind die Ereignisse $G$ und $S$ voneinander unabhängig?', 'Unabhängig $\\Leftrightarrow P(G \\cap S) = P(G) \\cdot P(S)$.', '[[o.ua]]')
V = []
for (g, s, gs), (n, k) in grid([(80, 40, 25), (70, 50, 35), (60, 30, 20), (75, 40, 30), (85, 45, 35), (65, 50, 30), (90, 30, 27), (55, 40, 22)], [(10, 2), (12, 2), (15, 3), (20, 2), (8, 1)]):
    w = 100 - (g + s - gs)
    if w <= 0:
        continue
    p = w / 100
    P = binom_ge(n, p, k)
    prod = g * s / 100
    ind = abs(prod - gs) < 1e-9
    ua = f'Ja: $P(G) \\cdot P(S) = {dm(prod / 100)} = P(G \\cap S)$.' if ind else f'Nein: $P(G) \\cdot P(S) = {dm(prod / 100)} \\ne {dm(gs / 100)} = P(G \\cap S)$.'
    V.append(dict(g=g, s=s, gs=gs, w=w, n=n, k=k, p=dm(p), P=r4(P), ua=ua,
                  a1A=f'{w} %', a1B=f'{100 - g - s + 2 * gs} %' if 100 - g - s + 2 * gs != w else f'{w + 5} %', a1C=f'{100 - gs} %', a1D=f'{g - gs} %',
                  a2A=f'$\\approx {r4(P)}$', a2B=f'$\\approx {r4(math.comb(n, k) * p ** k * (1 - p) ** (n - k))}$', a2C=f'$\\approx {r4(binom_ge(n, p, k + 1))}$', a2D=f'$\\approx {r4(1 - binom_ge(n, p, k))}$',
                  b1A=ua, b1B=(f'Ja: $P(G) \\cdot P(S) = {dm(prod / 100)} = P(G \\cap S)$.' if not ind else f'Nein: $P(G) \\cdot P(S) \\ne P(G \\cap S)$.'),
                  b1C=f'Ja: $P(G) + P(S) = {dm((g + s) / 100)}$ ist größer als $P(G \\cap S)$.', b1D=f'Nein: $P(G \\cap S) = {dm(gs / 100)}$ ist nicht 0.'))
T.write(V)

# ---------------------------------------------------------------- HAK 7 Druckmaschine (2016-PT3)
T = Alt('bhs-2016-PT3-B-HAK-druckmaschine', 'druckmaschine-rueckfluesse-kapitalwert-mirr', 'Druckmaschine: Rückflüsse, Kapitalwert und modifizierter interner Zinssatz',
        ['teil b', 'kapitalwert', 'investitionsrechnung', 'modifizierter-interner-zinssatz', 'zeitachse'], grade=12, diff=3, mins=25)
T.context = 'Eine Druckerei überlegt die Anschaffung einer neuen Druckmaschine.'
T.mc('a1', 'B-HAK 3.6', 'Maschine A kostet [[o.IAt]], Nutzungsdauer 4 Jahre; jährlich werden [[o.st]] Bücher zu [[o.pr]] € verkauft, Herstellungskosten [[o.hk]] € pro Buch, Wartung [[o.Wt]] pro Jahr. Welche Aussage trifft zu?',
     'Rückfluss = Einnahmen − Ausgaben; Summe der Rückflüsse mit den Anschaffungskosten vergleichen.', '[[o.a1s]]')
T.mc('b1', 'B-HAK 3.6', 'Für Maschine B gilt $C_0 = -[[o.IB]] + \\frac{[[o.R]]}{[[o.q]]} + \\frac{[[o.R]]}{[[o.q]]^2} + \\frac{[[o.R]]}{[[o.q]]^3} + \\frac{[[o.R4]]}{[[o.q]]^4}$. Wie groß sind der kalkulatorische Zinssatz und $C_0$, und ist die Investition vorteilhaft?',
     'Aufzinsungsfaktor $q = 1 + i$; $C_0 > 0$ bedeutet vorteilhaft.', '$i = [[o.iB]] \\%$; $C_0 \\approx$ [[o.C0t]] – [[o.vb]]')
T.mc('d1', 'B-HAK 3.6', 'Maschine D kostet [[o.IDt]]; Rückflüsse je [[o.RDt]] in den Jahren 1–3 und [[o.RD4t]] im Jahr 4, Wiederveranlagung zu [[o.iw]] % p.a. Wie groß ist der modifizierte interne Zinssatz?',
     '$E = R q^3 + R q^2 + R q + R_4$; $i_{mod} = \\sqrt[4]{\\frac{E}{I}} - 1$.', '$i_{mod} \\approx [[o.im]] \\%$ – [[o.vd]]')
V = []
for (IA, st, pr, hk, W), (IB, Rb, R4, iB), (ID, RD, RD4, iw) in grid([(1200000, 20000, 18, 4, 8000), (900000, 15000, 20, 5, 6000), (1500000, 25000, 16, 3, 10000), (800000, 12000, 22, 6, 5000)],
                                                                    [(900000, 260000, 350000, 7.5), (700000, 200000, 260000, 6), (1000000, 300000, 320000, 8), (600000, 170000, 230000, 5.5)],
                                                                    [(800000, 220000, 280000, 3.5), (600000, 170000, 200000, 3), (1000000, 270000, 330000, 2.5), (500000, 140000, 170000, 4)]):
    CF = st * (pr - hk) - W
    ok = 4 * CF > IA
    a1s = (f'Die Summe der Rückflüsse ({eur(4 * CF)}) ist kleiner als die Anschaffungskosten, daher ist die Investition auch bei 0 % nicht vorteilhaft.' if not ok else
           f'Die Summe der Rückflüsse ({eur(4 * CF)}) übersteigt die Anschaffungskosten, daher ist die Investition bei 0 % vorteilhaft.')
    a1w = (f'Die Summe der Rückflüsse ({eur(4 * CF)}) übersteigt die Anschaffungskosten, daher ist die Investition bei 0 % vorteilhaft.' if not ok else
           f'Die Summe der Rückflüsse ({eur(4 * CF)}) ist kleiner als die Anschaffungskosten, daher ist die Investition auch bei 0 % nicht vorteilhaft.')
    q = 1 + iB / 100
    C0 = -IB + Rb / q + Rb / q ** 2 + Rb / q ** 3 + R4 / q ** 4
    vb = 'vorteilhaft' if C0 > 0 else 'nicht vorteilhaft'
    qw = 1 + iw / 100
    E = RD * (qw ** 3 + qw ** 2 + qw) + RD4
    im = (E / ID) ** 0.25 - 1
    vd = 'vorteilhaft' if im > iw / 100 else 'nicht vorteilhaft'
    V.append(dict(IAt=eur(IA), st=et(st, 0), pr=pr, hk=hk, Wt=eur(W), a1s=a1s, IB=eu(IB, 0), R=eu(Rb, 0), R4=eu(R4, 0), q=dm(q), iB=dm(iB), C0t=eur(C0), vb=vb, IDt=eur(ID), RDt=eur(RD), RD4t=eur(RD4), iw=de(iw), im=r2(im * 100), vd=vd,
                  a1A=a1s, a1B=a1w, a1C=f'Der jährliche Rückfluss beträgt {eur(st * pr - W)}, daher ist die Investition vorteilhaft.', a1D=f'Der jährliche Rückfluss beträgt {eur(st * (pr - hk))}, daher amortisiert sich die Investition im 3. Jahr.',
                  b1A=f'$i = {dm(iB)} \\%$; $C_0 \\approx$ {eur(C0)} – {vb}', b1B=f'$i = {dm(round(q, 3))} \\%$; $C_0 \\approx$ {eur(C0)} – {vb}', b1C=f'$i = {dm(iB)} \\%$; $C_0 \\approx$ {eur(-IB + 3 * Rb + R4)} – vorteilhaft',
                  b1D=f'$i = {dm(iB)} \\%$; $C_0 \\approx$ {eur(C0)} – ' + ('nicht vorteilhaft' if C0 > 0 else 'vorteilhaft'),
                  d1A=f'$i_{{mod}} \\approx {r2(im * 100)} \\%$ – {vd}', d1B=f'$i_{{mod}} \\approx {r2(((3 * RD + RD4) / ID) ** 0.25 * 100 - 100)} \\%$ – {vd}',
                  d1C=f'$i_{{mod}} \\approx {r2((E / ID - 1) * 100)} \\%$ – vorteilhaft', d1D=f'$i_{{mod}} \\approx {r2(im * 100)} \\%$ – ' + ('nicht vorteilhaft' if vd == 'vorteilhaft' else 'vorteilhaft')))
T.write(V)

# ---------------------------------------------------------------- HAK 6 Spam (2017-PT1)
T = Alt('bhs-2017-PT1-B-HAK-spam', 'spam-exponentialmodell-vierfeldertafel', 'Spam: Exponentialmodell, Vierfeldertafel und mittlere Kursänderung',
        ['teil b', 'exponentialfunktion', 'relative-aenderung', 'vierfeldertafel', 'bedingte-wahrscheinlichkeit', 'geometrisches-mittel'], grade=12, diff=3, mins=20)
T.context = 'Die Anzahl der weltweit täglich versendeten Spam-Mails (in Mrd.) wird durch $S(t) = [[o.A]] \\cdot [[o.b]]^t + [[o.c]]$ beschrieben ($t$ in Jahren ab Beginn [[o.y0]]).'
T.mc('a1', 'B-HAK 3.5', 'Die Funktion kann auch als $S(t) = [[o.A]] \\cdot e^{k t} + [[o.c]]$ geschrieben werden. Wie groß ist $k$, und was bedeutet $\\frac{S([[o.t2]]) - S([[o.t1]])}{S([[o.t1]])} \\approx [[o.rel]]$?',
     '$e^k = [[o.b]]$; relative Änderung.', '$k = \\ln([[o.b]]) \\approx [[o.k]]$; von Beginn [[o.y1]] bis Beginn [[o.y2]] sinkt die Anzahl um rund [[o.relp]] %.')
T.mc('b1', 'B-HAK 5.4', '[[o.ps]] % aller E-Mails sind Spam ($S$), in [[o.pk]] % kommt das Wort „Konto“ vor ($K$), [[o.psk]] % enthalten „Konto“ und sind Spam. Wie groß ist $P(\\overline{S} \\cap K)$, und was beschreibt $\\frac{[[o.psk2]]}{[[o.pk2]]}$?',
     'Vierfeldertafel; Quotient = bedingte Wahrscheinlichkeit.', '$P(\\overline{S} \\cap K) = [[o.pnk]]$; $P(S \\mid K)$: ein E-Mail mit „Konto“ ist Spam.')
T.mc('c1', 'B-HAK 5.5', 'Eine beworbene Aktie hatte in 4 Quartalen die Kursänderungen [[o.ch]]. Wie groß ist die mittlere prozentuelle Kursänderung pro Quartal?', 'Geometrisches Mittel der Faktoren.', '$\\approx [[o.gm]] \\%$')
CHQ = [(5, 20, 25, -50), (10, 15, -20, -30), (8, 30, -10, -40), (12, -5, 25, -35), (3, 18, 22, -45)]
V = []
for (A, b, c, y0), (t1, t2), (ps, pk, psk), ch in grid([(50, 0.6, 12, 2010), (40, 0.7, 10, 2011), (60, 0.65, 15, 2009), (45, 0.55, 8, 2012)], [(3, 5), (2, 4), (1, 3), (2, 5)],
                                                       [(80, 8, 7), (70, 10, 8), (85, 6, 5), (75, 12, 9), (60, 9, 6)], CHQ):
    S = lambda t: A * b ** t + c
    rel = (S(t2) - S(t1)) / S(t1)
    gm = math.prod(1 + p / 100 for p in ch) ** 0.25 - 1
    pnk = (pk - psk) / 100
    V.append(dict(A=A, b=dm(b), c=c, y0=y0, t1=t1, t2=t2, y1=y0 + t1, y2=y0 + t2, rel=r2(rel), relp=r0(-rel * 100), k=r3(math.log(b)), ps=ps, pk=pk, psk=psk, psk2=dm(psk / 100), pk2=dm(pk / 100), pnk=dm(pnk),
                  ch=', '.join(pct(p) + ' %' for p in ch), gm=r2(gm * 100),
                  a1A=f'$k \\approx {r3(math.log(b))}$; von Beginn {y0 + t1} bis Beginn {y0 + t2} sinkt die Anzahl um rund {r0(-rel * 100)} %.',
                  a1B=f'$k \\approx {r3(math.log(b))}$; von Beginn {y0 + t1} bis Beginn {y0 + t2} sinkt die Anzahl um rund {r0(-rel * 100 / (t2 - t1))} % pro Jahr.',
                  a1C=f'$k \\approx {r3(math.log10(b))}$; von Beginn {y0 + t1} bis Beginn {y0 + t2} sinkt die Anzahl um rund {r0(-rel * 100)} %.',
                  a1D=f'$k \\approx {r3(1 - b)}$; von Beginn {y0 + t1} bis Beginn {y0 + t2} sinkt die Anzahl um {r0(-rel * 100)} Mrd.',
                  b1A=f'$P(\\overline{{S}} \\cap K) = {dm(pnk)}$; $P(S \\mid K)$: ein E-Mail mit „Konto“ ist Spam.', b1B=f'$P(\\overline{{S}} \\cap K) = {dm(pnk)}$; $P(K \\mid S)$: ein Spam-Mail enthält „Konto“.',
                  b1C=f'$P(\\overline{{S}} \\cap K) = {dm((100 - ps) / 100 * pk / 100)}$; $P(S \\mid K)$: ein E-Mail mit „Konto“ ist Spam.' if abs((100 - ps) * pk / 10000 - pnk) > 1e-9 else f'$P(\\overline{{S}} \\cap K) = {dm(pnk + 0.01)}$; $P(S \\mid K)$: ein E-Mail mit „Konto“ ist Spam.',
                  b1D=f'$P(\\overline{{S}} \\cap K) = {dm((100 - ps - pk + psk) / 100)}$; $P(S \\cap K)$: ein E-Mail ist Spam und enthält „Konto“.',
                  c1A=f'$\\approx {r2(gm * 100)} \\%$', c1B=f'$\\approx {r2(sum(ch) / 4)} \\%$', c1C=f'$\\approx {r2((math.prod(1 + p / 100 for p in ch) - 1) * 100)} \\%$', c1D=f'$\\approx {r2(math.prod(1 + p / 100 for p in ch) ** 0.25 * 100)} \\%$'))
T.write(V)
