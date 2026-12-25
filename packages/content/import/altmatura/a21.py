"""Altmatura AHS, Haupttermin 2016 (2016-PT1) – Teil 2 (Aufgaben 1–4). Ablesungen aus dem Zeit-Geschwindigkeit-Diagramm (ICE a)
und der Steuergrafik werden durch angegebene Werte ersetzt."""
import itertools, math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2021)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def fr(q):
    q = Fr(q).limit_denominator(1000)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def eu(x):
    """Eurobetrag im Text: € 16.715"""
    return '€ ' + f'{round(x):,}'.replace(',', '.')


def Phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


# ---------------------------------------------------------------- 1 Intercity-Express
T = Alt('ahs-2016-PT1-2-01', 'intercity-express-beschleunigung-bremsweg', 'Intercity-Express: Beschleunigung und Bremsweg',
        ['typ 2', 'aenderungsrate', 'integral', 'weg-zeit-funktion', 'geschwindigkeit', 'bewegung'], grade=12, diff=3, mins=20)
T.context = ('Ein ICE erreicht bis zu $[[o.vm]]$ m/s. Bei einem Beschleunigungstest wird er vom Stillstand in [[o.T]] s auf diese Höchstgeschwindigkeit gebracht ($v_1(t)$ in m/s, $t$ in s). '
             'Bei einem Bremstest gilt für den Weg ab Bremsbeginn $s(t) = [[o.v0]] t - [[o.r2]] t^2$ ($t$ in s, $s(t)$ in m).')
T.mc('a1', 'AN 1.3', 'Wie groß ist die mittlere Änderungsrate der Geschwindigkeit im Intervall $\\lbrack 0; [[o.T]] \\rbrack$?', 'Differenzenquotient der Geschwindigkeit.',
     '$\\frac{[[o.vm]] - 0}{[[o.T]]} \\approx [[o.ma]]$ m/s²')
T.mc('a2', 'AN 4.3', 'Was gibt $\\int_0^{[[o.T]]} v_1(t)\\,\\mathrm{d}t$ an?', 'Integral der Geschwindigkeit.', 'Den im Zeitintervall $\\lbrack 0; [[o.T]] \\rbrack$ zurückgelegten Weg in Metern.')
T.mc('b1', 'AN 1.3', 'Welche Zeit-Geschwindigkeit-Funktion $v_2(t) = k \\cdot t + d$ gehört zum Bremstest, und was bedeutet $k$?', '$v_2 = s\'$.',
     '$v_2(t) = [[o.v0]] - [[o.r]] t$: Die Geschwindigkeit nimmt pro Sekunde um $[[o.r]]$ m/s ab; $d = [[o.v0]]$ m/s ist die Geschwindigkeit bei Bremsbeginn.')
T.mc('b2', 'AN 1.3', 'Wie lang ist der Bremsweg bis zum Stillstand?', '$v_2(t) = 0$ lösen und in $s$ einsetzen.', '$t = [[o.ts]]$ s, $s([[o.ts]]) = [[o.sb]]$ m')
V = []
for (vm, Tt), v0, r in grid([(91.7, 700), (83.3, 600), (88.9, 650), (77.8, 500), (91.7, 800)], [70, 60, 80, 75, 65, 50], [Fr(1, 2), Fr(2, 5), Fr(3, 5), Fr(4, 5), Fr(1)]):
    ma = vm / Tt
    ts = Fr(v0) / r
    sb = Fr(v0) * ts - r / 2 * ts ** 2
    rf = float(r)
    V.append(dict(vm=dm(vm), T=Tt, v0=v0, r=dm(rf), r2=dm(rf / 2), ma=dm(round(ma, 3)), ts=dm(round(float(ts), 2)), sb=dm(round(float(sb), 1)),
                  a1A=f'$\\approx {dm(round(ma, 3))}$ m/s²', a1B=f'$\\approx {dm(round(vm * 3.6 / Tt, 3))}$ m/s²', a1C=f'$\\approx {dm(round(Tt / vm, 2))}$ m/s²',
                  a1D=f'$\\approx {dm(round(vm / Tt / 2, 3))}$ m/s²',
                  a2A='den zurückgelegten Weg in m', a2B='die mittlere Geschwindigkeit in m/s', a2C='die Beschleunigung in m/s²', a2D='die Höchstgeschwindigkeit in m/s',
                  b1A=f'$v_2(t) = {v0} - {dm(rf)} t$; $k$: Geschwindigkeitsabnahme pro Sekunde', b1B=f'$v_2(t) = {v0} - {dm(rf / 2)} t$; $k$: Geschwindigkeitsabnahme pro Sekunde',
                  b1C=f'$v_2(t) = {v0} - {dm(rf)} t$; $k$: Bremsweg pro Sekunde', b1D=f'$v_2(t) = {dm(rf)} t - {v0}$; $k$: Geschwindigkeitszunahme pro Sekunde',
                  b2A=f'${dm(round(float(sb), 1))}$ m', b2B=f'${dm(round(float(sb) * 2, 1))}$ m', b2C=f'${dm(round(float(ts), 1))}$ m', b2D=f'${dm(round(v0 * float(ts) / 4, 1))}$ m'))
T.write(V)

# ---------------------------------------------------------------- 2 ZAMG-Wetterballon
T = Alt('ahs-2016-PT1-2-02', 'wetterballon-luftdruck-temperatur', 'Wetterballon: Luftdruck, Temperatur, Volumen',
        ['typ 2', 'exponentialfunktion', 'lineare-funktion', 'indirekte-proportionalitaet', 'prozentrechnung', 'tabelle'], grade=11, diff=3, mins=20)
T.context = ('Bei einem Aufstieg eines Wetterballons wurden gemessen:\n\n| Höhe $h$ (m) | 1000 | 2000 | 3000 | 4000 | 5000 | 6000 | 7000 | 8000 |\n|---|---|---|---|---|---|---|---|---|\n'
             '| Luftdruck $p$ (hPa) | 906 | 800 | 704 | 618 | 544 | 479 | 421 | 370 |\n| Temperatur (°C) | $1{,}9$ | $-3{,}3$ | $-8{,}3$ | $-14{,}5$ | $-21{,}9$ | $-30{,}7$ | $-39{,}5$ | $-48{,}3$ |')
T.mc('a1', 'FA 5.2', 'Um wie viel Prozent ändert sich der Luftdruck beim Anstieg von [[o.h1]] m auf [[o.h2]] m?', '$\\frac{p_2 - p_1}{p_1}$.', '$\\frac{[[o.p2]] - [[o.p1]]}{[[o.p1]]} \\approx [[o.rc]]$: [[o.a1A]]')
T.mc('a2', 'FA 5.2', 'Woran erkennt man in der Tabelle, dass der Luftdruck näherungsweise exponentiell von der Höhe abhängt?', 'Exponentiell: konstante relative Änderung.',
     'Pro 1000 m Höhenzunahme nimmt der Luftdruck jeweils um annähernd den gleichen Prozentsatz (rund 12 %) ab.')
T.mc('b1', 'FA 2.2', 'Im Intervall $\\lbrack 5000; 8000 \\rbrack$ gilt $T(h) = k \\cdot h + d$. Welche Temperatur liefert dieses Modell für $h = [[o.hx]]$ m?',
     'Pro 1000 m nimmt die Temperatur um $8{,}8$ °C ab: $k = -0{,}0088$, $d = 22{,}1$.', '$T([[o.hx]]) = -0{,}0088 \\cdot [[o.hx]] + 22{,}1 = [[o.Tx]]$ °C')
T.mc('c1', 'FA 3.4', 'Das Volumen des Ballons ist indirekt proportional zum Luftdruck; in [[o.ha]] m Höhe beträgt es $[[o.Va]]$ m³. Welche Gleichung beschreibt $V(p)$?',
     '$V = \\frac{c}{p}$; $c$ aus dem gegebenen Wertepaar.', '$c = [[o.Va]] \\cdot [[o.pa]] = [[o.c]]$, also $V(p) = \\frac{[[o.c]]}{p}$')
T.mc('c2', 'FA 3.4', 'Um wie viel ändert sich das Volumen absolut zwischen [[o.ha]] m und [[o.hb]] m Höhe?', '$V(p_b) - V(p_a)$.', '$\\frac{[[o.c]]}{[[o.pb]]} - [[o.Va]] \\approx [[o.dV]]$ m³')
P = {1000: 906, 2000: 800, 3000: 704, 4000: 618, 5000: 544, 6000: 479, 7000: 421, 8000: 370}
V = []
for h1, hx, (ha, hb), Va in grid([1000, 2000, 3000, 4000, 5000, 6000, 7000], [5500, 6500, 7500, 7200, 5200, 6800], [(1000, 2000), (2000, 4000), (1000, 3000), (3000, 5000), (4000, 6000)],
                                 [3, 2, 4, Fr(5, 2)]):
    h2 = h1 + 1000
    rc = (P[h2] - P[h1]) / P[h1]
    Tx = -0.0088 * hx + 22.1
    c = Fr(Va) * P[ha]
    dV = float(c) / P[hb] - float(Va)
    V.append(dict(h1=h1, h2=h2, p1=P[h1], p2=P[h2], rc=dm(round(rc, 4)), hx=hx, Tx=dm(round(Tx, 2)), ha=ha, hb=hb, Va=dm(float(Va)), pa=P[ha], pb=P[hb], c=dm(float(c)), dV=dm(round(dV, 3)),
                  a1A=f'Abnahme um rund ${dm(round(-rc * 100, 1))} \\%$', a1B=f'Abnahme um rund ${dm(round((P[h1] - P[h2]) / P[h2] * 100, 1))} \\%$',
                  a1C=f'Abnahme um rund ${P[h1] - P[h2]} \\%$', a1D=f'Zunahme um rund ${dm(round(-rc * 100, 1))} \\%$',
                  a2A='gleiche Höhenzunahme ↔ annähernd gleiche prozentuelle Abnahme', a2B='gleiche Höhenzunahme ↔ annähernd gleiche absolute Abnahme',
                  a2C='der Luftdruck halbiert sich alle 1000 m', a2D='der Luftdruck wird nie negativ',
                  b1A=f'${dm(round(Tx, 2))}$ °C', b1B=f'${dm(round(-0.0088 * hx - 22.1, 2))}$ °C', b1C=f'${dm(round(-0.088 * hx / 10 + 2.21, 2))}$ °C', b1D=f'${dm(round(-0.0074 * hx + 22.1, 2))}$ °C',
                  c1A=f'$V(p) = \\frac{{{dm(float(c))}}}{{p}}$', c1B=f'$V(p) = {dm(round(float(Va) / P[ha], 5))} \\cdot p$', c1C=f'$V(p) = \\frac{{{P[ha]}}}{{p}}$',
                  c1D=f'$V(p) = \\frac{{p}}{{{dm(float(c))}}}$',
                  c2A=f'um rund ${dm(round(dV, 3))}$ m³ mehr', c2B=f'um rund ${dm(round(dV, 3))}$ m³ weniger', c2C=f'um rund ${dm(round(float(Va) * (P[ha] - P[hb]) / P[ha], 3))}$ m³ mehr' if abs(float(Va) * (P[ha] - P[hb]) / P[ha] - dV) > 0.001 else f'um rund ${dm(round(dV * 2, 3))}$ m³ mehr',
                  c2D=f'um rund ${dm(round(float(c) / P[hb], 3))}$ m³ mehr'))
T.write(V)

# ---------------------------------------------------------------- 3 Einkommensteuer
T = Alt('ahs-2016-PT1-2-03', 'einkommensteuer-2015-2016', 'Einkommensteuer 2015 und 2016', ['typ 2', 'prozentrechnung', 'lineare-funktion', 'prozentpunkte', 'stueckweise-funktion', 'interpretieren'],
        grade=11, diff=3, mins=25)
T.context = ('Modellhaft gilt: Jahresnettoeinkommen $=$ steuerpflichtiges Jahreseinkommen $-$ Einkommensteuer.\n\n'
             '| Einkommensteile | Steuersatz 2015 | | Einkommensteile | Steuersatz ab 2016 |\n|---|---|---|---|---|\n'
             '| bis € 11.000 | 0 % | | bis € 11.000 | 0 % |\n| über € 11.000 bis € 25.000 | $36{,}5 \\%$ | | über € 11.000 bis € 18.000 | 25 % |\n'
             '| über € 25.000 bis € 60.000 | $43\\tfrac{3}{14} \\% \\approx 43{,}2 \\%$ | | über € 18.000 bis € 31.000 | 35 % |\n'
             '| über € 60.000 | 50 % | | über € 31.000 bis € 60.000 | 42 % |\n| | | | über € 60.000 bis € 90.000 | 48 % |\n| | | | über € 90.000 bis € 1 Mio. | 50 % |\n\n'
             'Jeder Steuersatz gilt nur für den Einkommensteil im jeweiligen Bereich.')
T.mc('a1', 'FA 2.2', 'Wie hoch ist 2015 das Jahresnettoeinkommen bei einem steuerpflichtigen Jahreseinkommen von [[o.E1]]?', 'Nur der Teil über € 11.000 wird mit $36{,}5 \\%$ besteuert.',
     '$[[o.E1m]] - ([[o.E1m]] - 11\\,000) \\cdot 0{,}365 = [[o.N1]]$')
T.mc('a2', 'FA 2.2', 'Welche Formel gilt 2015 für das Jahresnettoeinkommen $N$ bei einem steuerpflichtigen Jahreseinkommen $E$ zwischen € 11.000 und € 25.000?', 'Steuer nur auf $E - 11\\,000$.',
     '$N = E - (E - 11\\,000) \\cdot 0{,}365$')
T.mc('b1', 'FA 2.2', 'Wie groß ist 2015 der Durchschnittssteuersatz (gezahlte Steuer : steuerpflichtiges Einkommen) bei [[o.E2]]?', 'Steuer stufenweise berechnen.',
     '$\\frac{14\\,000 \\cdot 0{,}365 + ([[o.E2m]] - 25\\,000) \\cdot \\frac{15\\,125}{35\\,000}}{[[o.E2m]]} \\approx [[o.ds]]$')
T.mc('c1', 'FA 2.2', '„Der Steuersatz für Einkommensteile über € 11.000 bis € 18.000 ändert sich um $11{,}5$ Prozent.“ Stimmt das?', 'Prozentpunkte und Prozent unterscheiden.',
     'Nein: Er sinkt um $11{,}5$ Prozentpunkte, das sind $\\frac{11{,}5}{36{,}5} \\approx 31{,}5 \\%$.')
T.mc('d1', 'FA 2.2', 'Das Finanzministerium rechnet 2015 für Einkommen über € 25.000 bis € 60.000 mit $\\text{ESt} = (E - 25\\,000) \\cdot \\frac{15\\,125}{35\\,000} + 5110$. Was bedeuten $\\frac{15\\,125}{35\\,000}$ und 5110?',
     'Steuer auf die ersten € 25.000 berechnen.', '$\\frac{15\\,125}{35\\,000} \\approx 0{,}432$ ist der Steuersatz dieser Stufe; 5110 ist die Steuer auf die ersten € 25.000 ($14\\,000 \\cdot 0{,}365$).')
T.mc('d2', 'FA 2.2', 'Wie hoch ist die Einkommensteuer ab 2016 bei einem steuerpflichtigen Jahreseinkommen von [[o.E3]]?', 'Steuer bis € 31.000: $7000 \\cdot 0{,}25 + 13\\,000 \\cdot 0{,}35 = 6300$.',
     '$\\text{ESt}_{\\text{neu}} = ([[o.E3m]] - 31\\,000) \\cdot 0{,}42 + 6300 = [[o.St3]]$')
V = []
for E1, E2, E3 in grid([20000, 15000, 18000, 22000, 24000, 13000], [40000, 30000, 50000, 35000, 45000, 55000], [40000, 35000, 50000, 45000, 58000, 33000]):
    N1 = E1 - (E1 - 11000) * 0.365
    S2 = 14000 * 0.365 + (E2 - 25000) * 15125 / 35000
    ds = S2 / E2
    St3 = (E3 - 31000) * 0.42 + 6300
    tm = lambda x: f'{x:,}'.replace(',', '\\,')
    V.append(dict(E1=eu(E1), E1m=tm(E1), N1=tm(round(N1)), E2=eu(E2), E2m=tm(E2), ds=dm(round(ds, 4)), E3=eu(E3), E3m=tm(E3), St3=tm(round(St3)),
                  a1A=eu(N1), a1B=eu(E1 * 0.635), a1C=eu(E1 - 11000 * 0.365), a1D=eu((E1 - 11000) * 0.635),
                  a2A='$N = E - (E - 11\\,000) \\cdot 0{,}365$', a2B='$N = E \\cdot 0{,}635$', a2C='$N = E - 11\\,000 \\cdot 0{,}365$', a2D='$N = (E - 11\\,000) \\cdot 0{,}635$',
                  b1A=f'rund ${dm(round(ds * 100, 1))} \\%$', b1B=f'rund ${dm(round(15125 / 35000 * 100, 1))} \\%$', b1C=f'rund ${dm(round(S2 / (E2 - 11000) * 100, 1))} \\%$',
                  b1D=f'rund ${dm(round((0.365 + 15125 / 35000) / 2 * 100, 1))} \\%$',
                  c1A='Nein, um $11{,}5$ Prozentpunkte, das sind rund $31{,}5 \\%$.', c1B='Ja, von $36{,}5 \\%$ auf 25 % sind es $11{,}5 \\%$.',
                  c1C='Nein, um $11{,}5$ Prozentpunkte, das sind rund $46 \\%$.', c1D='Nein, der Steuersatz ändert sich in diesem Bereich nicht.',
                  d1A='Steuersatz der Stufe; Steuer auf die ersten € 25.000', d1B='Steuer auf die ersten € 25.000; Steuersatz der Stufe',
                  d1C='Durchschnittssteuersatz; steuerfreier Betrag', d1D='Steuersatz der Stufe; steuerfreier Betrag',
                  d2A=eu(St3), d2B=eu(E3 * 0.42), d2C=eu((E3 - 31000) * 0.42), d2D=eu((E3 - 11000) * 0.42)))
T.write(V)

# ---------------------------------------------------------------- 4 Würfel mit unterschiedlichen Zahlen
T = Alt('ahs-2016-PT1-2-04', 'wuerfel-mit-unterschiedlichen-zahlen', 'Würfel mit unterschiedlichen Zahlen',
        ['typ 2', 'wahrscheinlichkeit', 'zufallsvariable', 'erwartungswert', 'binomialverteilung', 'normalverteilung'], grade=12, diff=4, mins=25)
T.context = ('Drei faire Würfel sind so beschriftet: Würfel A: 1, 1, 2, 2, 3, 3; Würfel B: $-1$, $-1$, 2, 2, 5, 5; Würfel C: 0, 0, 0, 6, 6, 6.')
T.mc('a1', 'WS 3.1', 'Herr Fischer wirft Würfel A zweimal ($X$ … Augensumme), Frau Fischer wirft A und B ($Y$ … Augensumme). Welche Werte kann $Y$ annehmen?', 'Alle Kombinationen bilden.',
     '$Y \\in \\{0, 1, 2, 3, 4, 5, 6, 7, 8\\}$')
T.mc('a2', 'WS 2.3', 'Bei welchem Wert ist $P(X = w) - P(Y = w)$ am größten, und wie groß ist dieser Unterschied?', 'Bei $Y$ hat jeder Wert die Wahrscheinlichkeit $\\frac{1}{9}$.',
     '$P(X = 4) = \\frac{3}{9}$, $P(Y = 4) = \\frac{1}{9}$: Unterschied $\\frac{2}{9}$ bei $w = 4$')
T.mc('b1', 'WS 3.2', 'Würfel B wird dreimal geworfen. Ein Spieler spielt das Spiel [[o.n]]-mal. Wie groß ist die Wahrscheinlichkeit, dass genau [[o.k]]-mal die Summe der drei Zahlen null ist?',
     'Summe null nur mit $-1$, $-1$, 2 in beliebiger Reihenfolge: $p = 3 \\cdot \\left(\\frac{1}{3}\\right)^3 = \\frac{1}{9}$.',
     '$\\binom{[[o.n]]}{[[o.k]]} \\cdot \\left(\\frac{1}{9}\\right)^{[[o.k]]} \\cdot \\left(\\frac{8}{9}\\right)^{[[o.nk]]} \\approx [[o.Pb]]$')
T.mc('b2', 'WS 3.1', 'Einsatz € [[o.s]]; Auszahlung: Summe positiv € 0, Summe null € [[o.z]], Summe negativ € $x$. Wie groß darf $x$ höchstens sein, damit der Anbieter langfristig keinen Verlust macht?',
     'Negativ nur bei $-1$, $-1$, $-1$: $p = \\frac{1}{27}$. Erwartete Auszahlung $\\le$ Einsatz.', '$[[o.z]] \\cdot \\frac{1}{9} + x \\cdot \\frac{1}{27} \\le [[o.sm]] \\Rightarrow x \\le [[o.xm]]$')
T.mc('c1', 'WS 3.2', 'Peter wirft Würfel C [[o.N]]-mal; $Z$ ist die Anzahl der Sechser. Wie groß sind Erwartungswert und Standardabweichung von $Z$?', 'Binomialverteilung mit $p = 0{,}5$.',
     '$E(Z) = [[o.mu]]$, $\\sigma = \\sqrt{[[o.N]] \\cdot 0{,}25} = [[o.sg]]$')
T.mc('c2', 'WS 3.4', 'Wie groß ist (Normalverteilung ohne Stetigkeitskorrektur) die Wahrscheinlichkeit, dass die Augensumme größer als [[o.S]] ist?', 'Summe $= 6 Z$; Mindestanzahl Sechser bestimmen.',
     '$6 Z > [[o.S]] \\Rightarrow Z \\ge [[o.m]]$; $P(Z \\ge [[o.m]]) \\approx 1 - \\Phi\\left(\\frac{[[o.m]] - [[o.mu]]}{[[o.sg]]}\\right) \\approx [[o.Pc]]$')
V = []
for (n, k), (s, z), (N, S) in grid([(5, 2), (4, 1), (6, 2), (8, 3), (5, 1), (6, 1)], [(2, 2), (3, 2), (2, 1), (3, 3), (Fr(5, 2), 2)],
                                   [(100, 350), (64, 216), (144, 468), (100, 330), (196, 630)]):
    Pb = math.comb(n, k) * (1 / 9) ** k * (8 / 9) ** (n - k)
    xm = 27 * Fr(s) - 3 * z
    if xm <= 0:
        continue
    mu, sg = N / 2, math.sqrt(N) / 2
    m = S // 6 + 1
    Pc = 1 - Phi((m - mu) / sg)
    sd = de(float(s)) if Fr(s).denominator != 1 else str(s)
    smm = dm(float(s)) if Fr(s).denominator != 1 else str(s)
    V.append(dict(n=n, k=k, nk=n - k, Pb=dm(round(Pb, 4)), s=sd, sm=smm, z=z, xm=dm(float(xm)), N=N, mu=dm(mu), sg=dm(sg), S=S, m=m, Pc=dm(round(Pc, 4)),
                  a1A='$\\{0, 1, 2, 3, 4, 5, 6, 7, 8\\}$', a1B='$\\{2, 3, 4, 5, 6\\}$', a1C='$\\{0, 1, 3, 4, 6, 7, 8\\}$', a1D='$\\{-1, 0, 1, 2, 3, 4, 5, 6, 7, 8\\}$',
                  a2A='bei $4$, Unterschied $\\frac{2}{9}$', a2B='bei $4$, Unterschied $\\frac{1}{3}$', a2C='bei $2$, Unterschied $\\frac{1}{9}$', a2D='bei $6$, Unterschied $\\frac{2}{9}$',
                  b1A=f'$\\approx {dm(round(Pb, 4))}$', b1B=f'$\\approx {dm(round((1 / 9) ** k * (8 / 9) ** (n - k), 4))}$', b1C=f'$\\approx {dm(round(math.comb(n, k) * (1 / 27) ** k * (26 / 27) ** (n - k), 4))}$',
                  b1D=f'$\\approx {dm(round(math.comb(n, k) * (1 / 9) ** k, 4))}$',
                  b2A=f'€ ${dm(float(xm))}$', b2B=f'€ ${dm(float(9 * Fr(s) - z))}$', b2C=f'€ ${dm(float(27 * Fr(s)))}$', b2D=f'€ ${dm(float(27 * Fr(s) - z))}$',
                  c1A=f'$E(Z) = {dm(mu)}$, $\\sigma = {dm(sg)}$', c1B=f'$E(Z) = {dm(mu)}$, $\\sigma = {dm(N / 4)}$', c1C=f'$E(Z) = {dm(N / 6)}$, $\\sigma = {dm(round(math.sqrt(N * 5 / 36), 3))}$',
                  c1D=f'$E(Z) = {dm(3 * N)}$, $\\sigma = {dm(sg)}$',
                  c2A=f'$\\approx {dm(round(Pc, 4))}$', c2B=f'$\\approx {dm(round(1 - Pc, 4))}$', c2C=f'$\\approx {dm(round(1 - Phi((S / 6 - mu) / sg), 4))}$' if abs(Phi((S / 6 - mu) / sg) - Phi((m - mu) / sg)) > 0.002 else f'$\\approx {dm(round(Pc / 2, 4))}$',
                  c2D=f'$\\approx {dm(round(1 - Phi((m - mu) / (sg * sg)), 4))}$'))
T.write(V)
