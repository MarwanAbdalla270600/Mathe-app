"""Altmatura BHS – Teil B HAK 2016/2017: Taxi (2016-PT2), Lampenproduktion (2017-PT1), Wohnungen (2017-PT2),
Epidemie (2017-PT3, wortgleich auch BAfEP), Liftgesellschaft (2017-PT3). Grafik- und Tabellenteile als Auswahlaufgaben."""
import math, sys, pathlib, statistics
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, linreg, r0, r1, r2, r3, r4

seed(27127)


def eur(x, d=2):
    return '€ ' + et(x, d)


# ---------------------------------------------------------------- HAK 8 Taxi (2016-PT2)
T = Alt('bhs-2016-PT2-B-HAK-taxi', 'taxi-kapitalwert-foerderung', 'Taxi: Kapitalwert mit Förderung und interner Zinssatz',
        ['teil b', 'kapitalwert', 'interner-zinssatz', 'investitionsrechnung'], grade=12, diff=2, mins=15)
T.context = 'Ein Taxiunternehmen möchte seinen PKW-Park um einen Kleinbus erweitern.'
T.mc('a1', 'B-HAK 3.6', 'Der Kleinbus kostet [[o.It]]. In den ersten 3 Jahren gibt es jährlich eine nicht rückzahlbare Förderung von [[o.f]] % des Anschaffungswerts. Ausgaben/Einnahmen ohne Förderung: [[o.tab]]. Wie groß ist der Kapitalwert bei [[o.i]] % p.a.?',
     'Rückfluss = Einnahmen − Ausgaben + Förderung; abzinsen und Anschaffungswert abziehen.', '$C_0 \\approx$ [[o.C0]]')
T.mc('b1', 'B-HAK 3.6', 'Wie groß ist der interne Zinssatz dieser Investition (mit Förderung), und wie ändert er sich, wenn der Anschaffungswert sinkt?',
     'Interner Zinssatz: $C_0(i) = 0$; ein kleinerer Anschaffungswert verschiebt die Kapitalwertkurve nach oben.', '$i_{int} \\approx [[o.irr]] \\%$; er wird größer.')
V = []
for (I, f, i), flows in grid([(90000, 10, 4), (80000, 12, 3.5), (120000, 8, 5), (100000, 10, 3), (70000, 15, 4.5), (110000, 9, 2.5), (60000, 10, 6)],
                             [((2000, 30000), (5000, 32000), (7000, 33000)), ((3000, 28000), (4000, 30000), (6000, 31000)), ((1500, 35000), (4500, 36000), (8000, 36500)),
                              ((2500, 26000), (3500, 29000), (6500, 33000)), ((1000, 31000), (6000, 33000), (9000, 34000))]):
    F = I * f / 100
    cf = [e - a + F for a, e in flows]
    C0 = lambda r: -I + sum(c / (1 + r) ** (t + 1) for t, c in enumerate(cf))
    if C0(0) <= 0:
        continue
    irr = solve(C0, 0.0, 1.0)
    c0 = C0(i / 100)
    c0n = -I + sum((e - a) / (1 + i / 100) ** (t + 1) for t, (a, e) in enumerate(flows))
    V.append(dict(It=eur(I, 0), f=f, i=de(i), tab='; '.join(f'Jahr {t + 1}: {eur(a, 0)} / {eur(e, 0)}' for t, (a, e) in enumerate(flows)), C0=eur(c0), irr=r1(irr * 100),
                  a1A=f'$C_0 \\approx$ {eur(c0)}', a1B=f'$C_0 \\approx$ {eur(c0n)}', a1C=f'$C_0 \\approx$ {eur(-I + sum(cf))}', a1D=f'$C_0 \\approx$ {eur(-I + sum(c / (1 + i / 100) ** t for t, c in enumerate(cf)))}',
                  b1A=f'$i_{{int}} \\approx {r1(irr * 100)} \\%$; er wird größer.', b1B=f'$i_{{int}} \\approx {r1(irr * 100)} \\%$; er wird kleiner.',
                  b1C=f'$i_{{int}} \\approx {r1(irr * 50)} \\%$; er wird größer.', b1D=f'$i_{{int}} \\approx {r1(irr * 100)} \\%$; er bleibt gleich.'))
T.write(V)

# ---------------------------------------------------------------- HAK 7 Lampenproduktion (2017-PT1)
T = Alt('bhs-2017-PT1-B-HAK-lampenproduktion', 'lampenproduktion-grenzkosten-elastizitaet-gewinn', 'Lampenproduktion: Grenzkosten, Elastizität und Gewinngrenzen',
        ['teil b', 'grenzkosten', 'betriebsoptimum', 'nachfragefunktion', 'elastizitaet', 'gewinnfunktion'], grade=12, diff=3, mins=25)
T.context = 'Ein Unternehmen produziert verschiedene Lampen.'
T.mc('a1', ['B-HAK 4.4', 'B-HAK 4.3'], 'Für die Leuchte Credas gilt $K\'(x) = [[o.m]] x + [[o.c0]]$; das Betriebsoptimum liegt bei [[o.xo]] ME. Wie lautet die Kostenfunktion, und wie hoch sind die Fixkosten?',
     'Stammfunktion bilden; im Betriebsoptimum gilt $\\bar{K}(x_{opt}) = K\'(x_{opt})$.', '$K(x) = [[o.h]] x^2 + [[o.c0]] x + [[o.F]]$; Fixkosten $[[o.F]]$ GE')
T.mc('b1', 'B-HAK 4.5', 'Medilux: Bei [[o.p1]] GE/ME werden [[o.x1]] ME abgesetzt, bei [[o.p2]] GE/ME nur [[o.x2]] ME. Wie lautet die lineare Preisfunktion der Nachfrage, und was bedeutet eine Punktelastizität von $[[o.el]]$ bei $[[o.pe]]$ GE/ME?',
     'Gerade durch die zwei Punkte; $\\varepsilon$: relative Mengenänderung bei 1 % Preisänderung.', '$p(x) = -[[o.a]] x + [[o.b]]$; eine Preissenkung um 10 % bewirkt einen Absatzzuwachs um rund [[o.zu]] %.')
T.mc('c1', 'B-HAK 4.2', 'Für die Pendelleuchte gilt $K(x) = [[o.ka]] x^2 + [[o.kb]] x + [[o.kc]]$, Verkaufspreis [[o.pv]] GE/ME. Wie lauten die Gewinngrenzen und der maximale Gewinn?',
     '$G(x) = [[o.pv]] x - K(x)$; $G(x) = 0$ und $G\'(x) = 0$.', 'Gewinngrenzen $\\approx [[o.u]]$ ME und $\\approx [[o.o]]$ ME; maximaler Gewinn $\\approx [[o.gm]]$ GE')
V = []
for (m, c0, xo), (p1, x1, p2, x2, el), (ka, kb, kc, pv) in grid([(0.5, 5, 20), (0.4, 6, 25), (0.6, 4, 15), (0.8, 3, 10), (0.2, 8, 30)],
                                                                 [(4, 120, 5, 100, -1.5), (6, 200, 8, 150, -2), (3, 90, 4, 70, -1.2), (10, 400, 12, 300, -0.8), (5, 150, 6, 120, -2.5)],
                                                                 [(0.05, 3, 155, 9), (0.1, 2, 80, 8), (0.04, 4, 200, 10), (0.08, 5, 60, 9), (0.02, 3, 250, 7)]):
    h = m / 2
    F = h * xo ** 2
    a = (p2 - p1) / (x1 - x2)
    b = p1 + a * x1
    zu = -el * 10
    g2, g1, g0 = -ka, pv - kb, -kc
    disc = g1 ** 2 - 4 * g2 * g0
    if disc <= 0:
        continue
    u, o = sorted([(-g1 + math.sqrt(disc)) / (2 * g2), (-g1 - math.sqrt(disc)) / (2 * g2)])
    xm = -g1 / (2 * g2)
    gm = g2 * xm ** 2 + g1 * xm + g0
    V.append(dict(m=dm(m), c0=dm(c0), xo=xo, h=dm(h), F=dm(F), p1=p1, x1=x1, p2=p2, x2=x2, el=dm(el), pe=dm(round(b * 0.6)), a=dm(round(a, 4)), b=dm(round(b, 2)), zu=de(zu),
                  ka=dm(ka), kb=dm(kb), kc=dm(kc), pv=pv, u=r2(u), o=r2(o), gm=r2(gm),
                  a1A=f'$K(x) = {dm(h)} x^2 + {dm(c0)} x + {dm(F)}$; Fixkosten ${dm(F)}$ GE', a1B=f'$K(x) = {dm(m)} x^2 + {dm(c0)} x + {dm(m * xo ** 2)}$; Fixkosten ${dm(m * xo ** 2)}$ GE',
                  a1C=f'$K(x) = {dm(h)} x^2 + {dm(c0)} x + {dm(F / 2)}$; Fixkosten ${dm(F / 2)}$ GE', a1D=f'$K(x) = {dm(h)} x^2 + {dm(c0)} x + {dm(xo * (m * xo + c0))}$; Fixkosten ${dm(xo * (m * xo + c0))}$ GE',
                  b1A=f'$p(x) = -{dm(round(a, 4))} x + {dm(round(b, 2))}$; eine Preissenkung um 10 % bewirkt einen Absatzzuwachs um rund {de(zu)} %.',
                  b1B=f'$p(x) = -{dm(round(a, 4))} x + {dm(round(b, 2))}$; eine Preissteigerung um 10 % bewirkt einen Absatzzuwachs um rund {de(zu)} %.',
                  b1C=f'$p(x) = -{dm(round(1 / a, 4))} x + {dm(round(b, 2))}$; eine Preissenkung um 10 % bewirkt einen Absatzzuwachs um rund {de(zu)} %.',
                  b1D=f'$p(x) = -{dm(round(a, 4))} x + {dm(round(b, 2))}$; eine Preissenkung um 1 GE/ME bewirkt einen Absatzzuwachs um {de(-el)} ME.',
                  c1A=f'Gewinngrenzen $\\approx {r2(u)}$ ME und $\\approx {r2(o)}$ ME; maximaler Gewinn $\\approx {r2(gm)}$ GE',
                  c1B=f'Gewinngrenzen $\\approx {r2(u)}$ ME und $\\approx {r2(o)}$ ME; maximaler Gewinn $\\approx {r2(xm * pv - kc)}$ GE',
                  c1C=f'Gewinngrenzen $\\approx 0$ ME und $\\approx {r2(2 * xm)}$ ME; maximaler Gewinn $\\approx {r2(gm)}$ GE',
                  c1D=f'Gewinngrenzen $\\approx {r2(u)}$ ME und $\\approx {r2(o)}$ ME; maximaler Gewinn $\\approx {r2(gm + kc)}$ GE'))
T.write(V)

# ---------------------------------------------------------------- HAK 7 Wohnungen (2017-PT2)
T = Alt('bhs-2017-PT2-B-HAK-wohnungen', 'wohnungen-regression-mittelwert-vierfeldertafel', 'Wohnungen: Regression, Mittelwerte, mittlere Steigerung und Vierfeldertafel',
        ['teil b', 'lineare-regression', 'exponentialfunktion', 'geometrisches-mittel', 'vierfeldertafel', 'bedingte-wahrscheinlichkeit'], grade=12, diff=3, mins=25)
T.context = 'Statistiken zum Immobilienmarkt erfassen Kaufpreise und Mieten von Wohnungen.'
T.mc('a1', 'B-HAK 5.2', 'Mietpreise in Euro pro m² (Jahresende; $t = 0$ für [[o.y0]]): [[o.tab]]. Wie lautet die Regressionsgerade, welche Prognose liefert sie für [[o.yp]], und was bedeutet der Faktor $[[o.q]]$ im Modell $B(t) = [[o.B0]] \\cdot [[o.q]]^t$?',
     'Lineare Regression mit Technologie; der Faktor $q$ beschreibt das jährliche Wachstum.', '$f(t) \\approx [[o.k]] t + [[o.d]]$; Prognose $\\approx [[o.fp]]$ €/m²; der Mietpreis steigt jährlich um [[o.qp]] %.')
T.mc('b1', 'B-HAK 5.2', 'In [[o.W]] Wohnungen leben [[o.P]] Personen. Was wird durch $\\frac{[[o.P2]]}{[[o.W2]]} \\approx [[o.pw]]$ berechnet, und was durch $\\frac{1 \\cdot n_1 + 2 \\cdot n_2 + \\ldots + 6 \\cdot n_6}{[[o.W2]]}$ ($n_k$ … Anzahl der Wohnungen mit $k$ Wohnräumen)?',
     'Gesamtzahl geteilt durch Anzahl der Wohnungen ergibt einen Durchschnitt pro Wohnung.', 'die durchschnittliche Anzahl der Personen pro Wohnung bzw. die durchschnittliche Anzahl der Wohnräume pro Wohnung')
T.mc('c1', 'B-HAK 5.5', 'Die Preise pro m² stiegen in 5 aufeinanderfolgenden Jahren um [[o.ch]]; am Ende des letzten Jahres kostete der m² [[o.Pe]]. Wie hoch war der Preis am Ende des 2. Jahres, und wie groß ist die mittlere jährliche Steigerung?',
     'Rückwärts durch die Faktoren der Jahre 3 bis 5 dividieren; geometrisches Mittel.', 'Preis $\\approx$ [[o.P2j]]; mittlere Steigerung $\\approx [[o.gm]] \\%$')
T.mc('d1', 'B-HAK 5.4', '[[o.pm]] % der Wohnungen haben mittleren Wohnwert ($M$), der Rest guten; [[o.ps]] % sind kleiner als 60 m² ($K$); [[o.pmk]] % sind kleiner als 60 m² und haben mittleren Wohnwert. Wie groß ist $P(K \\mid M)$, und sind die Merkmale unabhängig?',
     '$P(K \\mid M) = \\frac{P(K \\cap M)}{P(M)}$; Unabhängigkeit: $P(K) \\cdot P(M) = P(K \\cap M)$?', '$P(K \\mid M) \\approx [[o.pkm]]$; abhängig, da $P(K) \\cdot P(M) = [[o.prod]] \\ne [[o.pmk2]]$')
BASE = [8.10, 7.90, 8.20, 8.50, 8.80, 9.30, 9.60, 9.70, 10.30, 10.80]
V = []
for (y0, sc, yp), ch, (Pe, pm, ps, pmk), (W, P) in grid([(2003, 1.0, 2018), (2005, 1.12, 2020), (2008, 0.9, 2022), (2010, 1.25, 2025)],
                                                        [(5.5, 1.2, 7.1, 6.7, 5.4), (3.2, 4.5, 2.8, 6.1, 4.0), (6.0, 2.5, 3.5, 5.0, 7.2), (1.8, 3.9, 4.4, 2.2, 6.6)],
                                                        [(3362, 90, 20, 16), (4100, 85, 30, 24), (2850, 80, 25, 22), (3700, 70, 40, 25)],
                                                        [(303632, 661026), (215400, 498300), (410250, 846900)]):
    ys = [round(v * sc, 2) for v in BASE]
    ts = list(range(10))
    k, d = linreg(ts, ys)
    tp = yp - y0
    B0 = ys[0] * 0.96
    q = round(1 + (ys[-1] / B0) ** (1 / 9) - 1, 3)
    f = [1 + c / 100 for c in ch]
    P2 = Pe / (f[2] * f[3] * f[4])
    gm = math.prod(f) ** 0.2 - 1
    pkm = pmk / pm
    prod = pm * ps / 10000
    V.append(dict(y0=y0, yp=yp, tab='; '.join(f'{y0 + t}: {de(y)}' for t, y in zip(ts, ys)), k=r3(k), d=r2(d), fp=r2(k * tp + d), B0=dm(round(B0, 2)), q=dm(q), qp=de(round((q - 1) * 100, 1)),
                  W=et(W, 0), P=et(P, 0), W2=eu(W, 0), P2=eu(P, 0), pw=r2(P / W),
                  ch=', '.join(de(c) + ' %' for c in ch), Pe=eur(Pe, 0), P2j=eur(P2), gm=r2(gm * 100), pm=pm, ps=ps, pmk=pmk, pkm=r3(pkm), prod=dm(prod), pmk2=dm(pmk / 100),
                  a1A=f'$f(t) \\approx {r3(k)} t + {r2(d)}$; Prognose $\\approx {r2(k * tp + d)}$ €/m²; der Mietpreis steigt jährlich um {de(round((q - 1) * 100, 1))} %.',
                  a1B=f'$f(t) \\approx {r3(k)} t + {r2(d)}$; Prognose $\\approx {r2(k * (tp + 1) + d)}$ €/m²; der Mietpreis steigt jährlich um {de(round((q - 1) * 100, 1))} %.',
                  a1C=f'$f(t) \\approx {r3(k)} t + {r2(d)}$; Prognose $\\approx {r2(k * tp + d)}$ €/m²; der Mietpreis steigt jährlich um {de(q)} €.',
                  a1D=f'$f(t) \\approx {r2(d)} t + {r3(k)}$; Prognose $\\approx {r2(d * tp + k)}$ €/m²; der Mietpreis steigt jährlich um {de(round((q - 1) * 100, 1))} %.',
                  b1A='die durchschnittliche Anzahl der Personen pro Wohnung bzw. die durchschnittliche Anzahl der Wohnräume pro Wohnung',
                  b1B='die durchschnittliche Anzahl der Wohnräume pro Person bzw. die häufigste Anzahl der Wohnräume',
                  b1C='die durchschnittliche Anzahl der Personen pro Wohnung bzw. den Median der Anzahl der Wohnräume',
                  b1D='die durchschnittliche Anzahl der Personen pro Wohnraum bzw. die durchschnittliche Anzahl der Wohnräume pro Wohnung',
                  c1A=f'Preis $\\approx$ {eur(P2)}; mittlere Steigerung $\\approx {r2(gm * 100)} \\%$', c1B=f'Preis $\\approx$ {eur(Pe / (f[1] * f[2] * f[3] * f[4]))}; mittlere Steigerung $\\approx {r2(gm * 100)} \\%$',
                  c1C=f'Preis $\\approx$ {eur(P2)}; mittlere Steigerung $\\approx {r2(sum(ch) / 5)} \\%$', c1D=f'Preis $\\approx$ {eur(Pe * (1 - (ch[2] + ch[3] + ch[4]) / 100))}; mittlere Steigerung $\\approx {r2(gm * 100)} \\%$',
                  d1A=f'$P(K \\mid M) \\approx {r3(pkm)}$; abhängig, da $P(K) \\cdot P(M) = {dm(prod)} \\ne {dm(pmk / 100)}$',
                  d1B=f'$P(K \\mid M) \\approx {r3(pmk / ps)}$; abhängig, da $P(K) \\cdot P(M) = {dm(prod)} \\ne {dm(pmk / 100)}$',
                  d1C=f'$P(K \\mid M) \\approx {dm(pmk / 100)}$; abhängig, da $P(K) \\cdot P(M) = {dm(prod)} \\ne {dm(pmk / 100)}$',
                  d1D=f'$P(K \\mid M) \\approx {r3(pkm)}$; unabhängig, da $P(K) + P(M) > 1$'))
T.write(V)

# ---------------------------------------------------------------- HAK 7 Epidemie (2017-PT3)
T = Alt('bhs-2017-PT3-B-HAK-epidemie', 'epidemie-verdopplung-logistisch', 'Epidemie: Verdopplungszeit und logistisches Wachstum',
        ['teil b', 'exponentialfunktion', 'verdopplungszeit', 'logistisches-wachstum', 'wendepunkt'], grade=12, diff=3, mins=20,
        also=['bhs-2017-PT3-B-BAFEP-epidemie'])
T.context = 'In einem Land breitet sich eine Epidemie aus.'
T.mc('a1', 'B-HAK 3.5', 'Zu Beginn verdoppelt sich die Anzahl der Neuinfektionen etwa alle [[o.T]] Tage; zur Zeit $t = 0$ gab es den ersten Infektionsfall. Welche Funktion $N$ beschreibt das, und warum ist exponentielle Zunahme auf lange Sicht unrealistisch?',
     '$N(t) = N_0 \\cdot 2^{t/T}$ mit $N_0 = 1$.', '$N(t) = 2^{\\frac{t}{[[o.T]]}}$; die Anzahl der Personen ist begrenzt, daher kann die Zahl nicht unbeschränkt wachsen.')
T.mc('b1', 'B-HAK 3.5', 'Die Gesamtanzahl der Infizierten wird durch $I(t) = \\frac{[[o.Kt]]}{1 + b \\cdot e^{-[[o.k]] t}}$ beschrieben; nach [[o.t1]] Tagen waren es [[o.I1]] Personen. Wie groß ist $b$, und wann sind erstmals mehr als [[o.I2]] Personen infiziert?',
     '$I([[o.t1]]) = [[o.I1]]$ nach $b$ lösen; dann $I(t) = [[o.I2]]$ nach $t$ lösen.', '$b \\approx [[o.b]]$; nach rund $[[o.t2]]$ Tagen')
T.mc('c1', 'B-HAK 3.5', 'Was beschreibt $I([[o.tq]])$, und wie berechnet man den Zeitpunkt mit den meisten Neuinfektionen pro Tag?',
     'Die Neuinfektionen pro Tag entsprechen $I\'$; deren Maximum liegt an der Wendestelle von $I$.', '$I([[o.tq]])$ ist die Gesamtzahl der bis zum Tag [[o.tq]] infizierten Personen; man löst $I\'\'(t) = 0$ (Wendestelle von $I$).')
V = []
for T_, (K, k, t1, I1, I2), tq in grid([4, 3, 5, 6, 7], [(30000, 0.1739, 41, 1200, 17000), (50000, 0.15, 35, 900, 30000), (20000, 0.2, 30, 1500, 12000), (40000, 0.12, 50, 2000, 25000), (25000, 0.18, 28, 600, 15000)], [45, 30, 60]):
    b = (K / I1 - 1) * math.exp(k * t1)
    t2 = math.log(b / (K / I2 - 1)) / k
    V.append(dict(T=T_, Kt=eu(K, 0), k=dm(k), t1=t1, I1=et(I1, 0), I2=et(I2, 0), b=r1(b), t2=r1(t2), tq=tq,
                  a1A=f'$N(t) = 2^{{\\frac{{t}}{{{T_}}}}}$; die Anzahl der Personen ist begrenzt, daher kann die Zahl nicht unbeschränkt wachsen.',
                  a1B=f'$N(t) = 2^{{{T_} t}}$; die Anzahl der Personen ist begrenzt, daher kann die Zahl nicht unbeschränkt wachsen.',
                  a1C=f'$N(t) = 1 + 2 \\cdot \\frac{{t}}{{{T_}}}$; die Anzahl der Personen ist begrenzt, daher kann die Zahl nicht unbeschränkt wachsen.',
                  a1D=f'$N(t) = 2^{{\\frac{{t}}{{{T_}}}}}$; die Verdopplungszeit wird mit der Zeit immer kürzer.',
                  b1A=f'$b \\approx {r1(b)}$; nach rund ${r1(t2)}$ Tagen', b1B=f'$b \\approx {r1(K / I1 - 1)}$; nach rund ${r1(math.log((K / I1 - 1) / (K / I2 - 1)) / k)}$ Tagen',
                  b1C=f'$b \\approx {r1(b)}$; nach rund ${r1(math.log(b) / k)}$ Tagen', b1D=f'$b \\approx {r1(b)}$; nach rund ${r1(t2 + t1)}$ Tagen',
                  c1A=f'$I({tq})$ ist die Gesamtzahl der bis zum Tag {tq} infizierten Personen; man löst $I\'\'(t) = 0$ (Wendestelle von $I$).',
                  c1B=f'$I({tq})$ ist die Anzahl der Neuinfektionen am Tag {tq}; man löst $I\'\'(t) = 0$ (Wendestelle von $I$).',
                  c1C=f'$I({tq})$ ist die Gesamtzahl der bis zum Tag {tq} infizierten Personen; man löst $I\'(t) = 0$ (Extremstelle von $I$).',
                  c1D=f'$I({tq})$ ist die Gesamtzahl der bis zum Tag {tq} infizierten Personen; man löst $I(t) = \\frac{{1}}{{2}} I({tq})$.'))
T.write(V)

# ---------------------------------------------------------------- HAK 8 Liftgesellschaft (2017-PT3)
T = Alt('bhs-2017-PT3-B-HAK-liftgesellschaft', 'liftgesellschaft-kapitalwert-ruecklage', 'Liftgesellschaft: Kapitalwert einer Seilbahn und Rücklage mit wechselnden Zinssätzen',
        ['teil b', 'kapitalwert', 'investitionsrechnung', 'zinseszins', 'zeitachse'], grade=12, diff=3, mins=20)
T.context = 'Eine Liftgesellschaft plant die Errichtung einer neuen Seilbahn.'
T.mc('a1', 'B-HAK 3.6', 'Anschaffung [[o.It]], Nutzungsdauer [[o.n]] Jahre, jährliche Einnahmen [[o.Et]], jährliche Kosten [[o.Kt]], Wartung [[o.Wt]] in den Jahren [[o.wj]], Liquidationserlös [[o.L]] % der Anschaffungskosten. Wie groß ist der Kapitalwert bei [[o.i]] % p.a.?',
     'Alle Zahlungen auf den Zeitpunkt 0 abzinsen; Liquidationserlös im letzten Jahr.', '$C_0 \\approx$ [[o.C0]]')
T.mc('b1', 'B-HAK 3.2', 'Der Wert einer Rücklage nach [[o.N]] Jahren wird mit $([[o.A]] \\cdot [[o.q1]]^{[[o.n1]]} + [[o.B]]) \\cdot [[o.q2]]^{[[o.n2]]} + [[o.C]] \\cdot [[o.q2]]$ berechnet. Wie wird der Betrag [[o.At]] verzinst, und wann wurde [[o.Ct]] eingezahlt?',
     'Exponenten geben die Laufzeiten an; der letzte Betrag wird nur 1 Jahr verzinst.', '[[o.b1s]]')
V = []
for (I, n, E, K, W, wj, L, i), (A, B, C, i1, n1, i2, n2) in grid([(4500000, 8, 940000, 250000, 80000, (3, 6), 10, 4), (3200000, 10, 620000, 180000, 50000, (4, 8), 5, 3.5), (6000000, 8, 1250000, 380000, 120000, (3, 6), 8, 5),
                                                                   (2500000, 6, 700000, 210000, 40000, (2, 4), 12, 4.5), (5200000, 12, 900000, 260000, 90000, (5, 10), 6, 3), (3800000, 9, 760000, 200000, 60000, (3, 7), 9, 3.75)],
                                                                  [(50000, 30000, 80000, 3, 2, 3.5, 4), (40000, 25000, 60000, 2.5, 3, 3, 3), (60000, 20000, 70000, 2, 1, 2.75, 5), (35000, 45000, 50000, 4, 2, 3.25, 3), (70000, 15000, 40000, 1.5, 3, 2.5, 2)]):
    q = 1 + i / 100
    C0 = -I + sum((E - K - (W if t in wj else 0)) / q ** t for t in range(1, n + 1)) + I * L / 100 / q ** n
    C0b = -I + sum((E - K) / q ** t for t in range(1, n + 1)) + I * L / 100 / q ** n
    N = n1 + n2
    q1, q2 = 1 + i1 / 100, 1 + i2 / 100
    tC = N - 1
    b1s = f'{eur(A, 0)}: {n1} Jahre zu {de(i1)} % und danach {n2} Jahre zu {de(i2)} %; {eur(C, 0)} wurde zum Zeitpunkt $t = {tC}$ eingezahlt.'
    V.append(dict(It=eur(I, 0), n=n, Et=eur(E, 0), Kt=eur(K, 0), Wt=eur(W, 0), wj=f'{wj[0]} und {wj[1]}', L=L, i=de(i), C0=eur(C0), N=N, A=eu(A, 0), B=eu(B, 0), C=eu(C, 0), q1=dm(q1), q2=dm(q2), n1=n1, n2=n2,
                  At=eur(A, 0), Ct=eur(C, 0), b1s=b1s,
                  a1A=f'$C_0 \\approx$ {eur(C0)}', a1B=f'$C_0 \\approx$ {eur(C0b)}', a1C=f'$C_0 \\approx$ {eur(C0 - I * L / 100 / q ** n)}', a1D=f'$C_0 \\approx$ {eur(-I + n * (E - K) - 2 * W + I * L / 100)}',
                  b1A=b1s, b1B=f'{eur(A, 0)}: {N} Jahre zu {de(i2)} %; {eur(C, 0)} wurde zum Zeitpunkt $t = {tC}$ eingezahlt.',
                  b1C=f'{eur(A, 0)}: {n1} Jahre zu {de(i1)} % und danach {n2} Jahre zu {de(i2)} %; {eur(C, 0)} wurde zum Zeitpunkt $t = 1$ eingezahlt.',
                  b1D=f'{eur(A, 0)}: {n2} Jahre zu {de(i1)} % und danach {n1} Jahre zu {de(i2)} %; {eur(C, 0)} wurde zum Zeitpunkt $t = {tC}$ eingezahlt.'))
T.write(V)
