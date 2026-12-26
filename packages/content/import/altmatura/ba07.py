"""Altmatura BHS – Teil A (alle Cluster) 2024–2025: Judo (2024-PT1), Straßenbeleuchtung (2024-PT3), Fahrzeiten, Swimmingpools (2025-PT1),
Orchideen, Seepocken, Nachhaltige Entwicklungsziele (2025-PT2). Zeichen- und Ableseteile werden weggelassen oder durch Zahlen ersetzt."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, zq, Phi, r0, r1, r2, r3, r4

seed(40707)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def fr(q):
    q = Fr(q).limit_denominator(10000)
    return str(q.numerator) if q.denominator == 1 else f'\\frac{{{q.numerator}}}{{{q.denominator}}}'


# ---------------------------------------------------------------- Judo (2024-PT1)
T = Alt('bhs-2024-PT1-A-judo', 'judo-spannweite-wettkampfflaeche-term', 'Judo: Spannweite und Flächenterm der Wettkampffläche',
        ['teil a', 'spannweite', 'term', 'flaecheninhalt'], grade=9, diff=1)
T.context = 'Judo ist eine japanische Kampfsportart.'
T.mc('a1', 'A5 5.2', 'Die Anzahl der Mitglieder eines Judoverbands betrug jeweils zum Jahresende in ausgewählten Jahren: [[o.data]]. Wie groß ist die Spannweite?',
     'Spannweite = größter Wert − kleinster Wert.', '[[o.a1A]]')
T.mc('b1', 'A2 2.5', 'Die quadratische Wettkampffläche besteht aus einer quadratischen Kampffläche mit der Seitenlänge $y$ und einer rundherum gleich breiten Sicherheitsfläche der Breite $x$. Welche Fläche hat den Inhalt $A = [[o.expr]]$?',
     'Seitenlänge der gesamten Fläche: $2 x + y$.', '[[o.b1A]]')
V = []
base = [16177, 16277, 15726, 22209, 24982, 24992, 25621, 25075]
areas = [('(2 \\cdot x + y)^2 - y^2', 'die Sicherheitsfläche'), ('(2 \\cdot x + y)^2', 'die gesamte Wettkampffläche (Kampf- und Sicherheitsfläche)'), ('y^2', 'die Kampffläche'),
         ('x \\cdot (x + y)', 'ein Viertel der Sicherheitsfläche'), ('4 \\cdot x \\cdot (x + y)', 'die Sicherheitsfläche')]
names = ['die Sicherheitsfläche', 'die gesamte Wettkampffläche (Kampf- und Sicherheitsfläche)', 'die Kampffläche', 'ein Viertel der Sicherheitsfläche', 'die Hälfte der Sicherheitsfläche', 'ein Streifen der Sicherheitsfläche entlang einer Seite']
for sh, (expr, nm) in grid([0, 812, -1350, 2400, -3100, 1720], areas):
    data = [x + sh + (37 * i if sh else 0) for i, x in enumerate(base)]
    years = list(range(2005, 2021, 2))
    o = dict(data='; '.join(f'{y}: {et(d, 0)}' for y, d in zip(years, data)), expr=expr)
    o.update(four('a1', f'{et(max(data) - min(data), 0)} Mitglieder', [f'{et(data[-1] - data[0], 0)} Mitglieder', f'{et(max(data) - data[0], 0)} Mitglieder', f'{et(round(sum(data) / len(data)), 0)} Mitglieder', f'{et(sorted(data)[-2] - sorted(data)[1], 0)} Mitglieder']))
    o.update(four('b1', nm, [n for n in names if n != nm]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Straßenbeleuchtung (2024-PT3)
T = Alt('bhs-2024-PT3-A-straßenbeleuchtung', 'strassenbeleuchtung-led-ausfall-binomialsummen', 'Straßenbeleuchtung: Ausfallwahrscheinlichkeiten von LED-Lampen als Summenterme',
        ['teil a', 'binomialverteilung', 'summenzeichen', 'gegenwahrscheinlichkeit'], grade=11, diff=3)
T.context = 'In einer Gemeinde wird die Straßenbeleuchtung auf LED-Lampen umgestellt.'
T.mc('b1', 'A5 5.5', 'Eine LED-Lampe fällt im ersten Jahr mit [[o.p]] % Wahrscheinlichkeit aus, unabhängig von den anderen. Die Gemeinde verwendet $n$ LED-Lampen. Welcher Term gibt die Wahrscheinlichkeit des Ereignisses „[[o.ev]]“ an?',
     '$X$ = Anzahl der ausgefallenen Lampen ist binomialverteilt mit $p = [[o.pd]]$. „Nicht ausfallen“ betrifft die Gegenanzahl $n - X$.', '[[o.b1A]]')
V = []
for p, k, ev in grid([0.2, 0.5, 0.1, 0.3, 0.4, 0.25], [2, 3, 4, 5], ['min', 'minnot', 'max', 'exact']):
    pd, qd = dm(round(p / 100, 4)), dm(round(1 - p / 100, 4))
    S = lambda lo, hi: f'\\sum_{{a = {lo}}}^{{{hi}}} \\binom{{n}}{{a}} \\cdot {pd}^a \\cdot {qd}^{{n - a}}'
    ex = {'min': f'$1 - {S(0, k - 1)}$', 'minnot': f'${S(0, "n - " + str(k))}$', 'max': f'${S(0, k)}$', 'exact': f'$\\binom{{n}}{{{k}}} \\cdot {pd}^{{{k}}} \\cdot {qd}^{{n - {k}}}$'}
    txt = {'min': f'Mindestens {k} LED-Lampen fallen aus.', 'minnot': f'Mindestens {k} LED-Lampen fallen nicht aus.', 'max': f'Höchstens {k} LED-Lampen fallen aus.', 'exact': f'Genau {k} LED-Lampen fallen aus.'}
    wr = [v for kk, v in ex.items() if kk != ev] + [f'$1 - {S(0, k)}$', f'${S(0, k - 1)}$']
    o = dict(p=de(p), pd=pd, ev=txt[ev])
    o.update(four('b1', ex[ev], wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Fahrzeiten (2025-PT1)
T = Alt('bhs-2025-PT1-A-fahrzeiten', 'fahrzeiten-normalverteilung-integralgrenzen-intervall', 'Fahrzeiten: Normalverteilung, Integralgrenzen und symmetrisches Intervall',
        ['teil a', 'normalverteilung', 'dichtefunktion', 'intervall'], grade=12, diff=2)
T.context = 'Zwei Personen pendeln täglich zum Arbeitsplatz. Ihre Fahrzeiten werden als normalverteilt angenommen.'
T.mc('a1', 'A5 5.6', 'Die Fahrzeit $X$ von [[o.n1]] ist normalverteilt mit $\\mu = [[o.mu1]]$ min und Dichtefunktion $f$. Ereignis $E$: Die Fahrzeit ist um mindestens [[o.d1]] min und um höchstens [[o.d2]] min [[o.dir]] als $\\mu$. Welche Formel gilt für $P(E)$?',
     'Grenzen in Minuten angeben: $\\mu \\pm$ Abweichung.', '[[o.a1A]]')
T.mc('b1', 'A5 5.6', 'Die Fahrzeit von [[o.n2]] ist normalverteilt mit $\\mu = [[o.mu2]]$ min und $\\sigma = [[o.sg]]$ min. In welchem um $\\mu$ symmetrischen Intervall liegt eine zufällig ausgewählte Fahrzeit mit [[o.P]] % Wahrscheinlichkeit?',
     '$[\\mu - z \\sigma; \\mu + z \\sigma]$ mit $\\Phi(z) = \\frac{1 + P}{2}$.', '[[o.b1A]]')
V = []
for (n1, mu1, d1, d2, dir_), (n2, mu2, sg, P) in grid([('Sophie', 40, 5, 10, 'länger'), ('Paul', 35, 3, 8, 'kürzer'), ('Lea', 52, 4, 6, 'länger'), ('Max', 28, 2, 5, 'kürzer'), ('Ida', 45, 6, 12, 'länger')],
                                                    [('Anna', 37, 3.5, 90), ('Tim', 42, 4, 95), ('Mira', 30, 2.5, 80), ('Jan', 55, 5, 90), ('Zoe', 25, 1.8, 95)]):
    lo, hi = (mu1 + d1, mu1 + d2) if dir_ == 'länger' else (mu1 - d2, mu1 - d1)
    z = zq((1 + P / 100) / 2)
    o = dict(n1=n1, mu1=mu1, d1=d1, d2=d2, dir=dir_, n2=n2, mu2=mu2, sg=dm(sg), P=P)
    I = lambda a, b: f'$P(E) = \\int_{{{a}}}^{{{b}}} f(x)\\,\\mathrm{{d}}x$'
    o.update(four('a1', I(lo, hi), [I(d1, d2), I(mu1 - d2, mu1 + d2) if dir_ == 'länger' else I(mu1 + d1, mu1 + d2), I(mu1 + d1, mu1 + d2) if dir_ == 'kürzer' else I(mu1 - d2, mu1 - d1), I(0, hi), I(lo, mu1 + 100)]))
    o.update(four('b1', f'$[{r2(mu2 - z * sg)}; {r2(mu2 + z * sg)}]$', [f'$[{r2(mu2 - zq(P / 100) * sg)}; {r2(mu2 + zq(P / 100) * sg)}]$', f'$[{r2(mu2 - P / 100 * sg)}; {r2(mu2 + P / 100 * sg)}]$', f'$[{r2(mu2 - sg)}; {r2(mu2 + sg)}]$', f'$[{r2(mu2 - z * sg / 2)}; {r2(mu2 + z * sg / 2)}]$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Swimmingpools (2025-PT1)
T = Alt('bhs-2025-PT1-A-swimmingpools', 'swimmingpools-zylindervolumen-liter-formel-prozent', 'Swimmingpools: Wasservolumen in Litern und prozentuelle Änderungen in einer Formel',
        ['teil a', 'zylinder', 'einheiten', 'formel', 'prozent'], grade=10, diff=2)
T.context = 'Private Swimmingpools werden befüllt und mit Pumpe und Sandfilter gereinigt.'
T.mc('a1', ['A2 2.5', 'A1 1.3'], '[[o.who]]s Pool hat die Form eines Drehzylinders mit Innendurchmesser [[o.d]] m und Höhe [[o.h]] cm. Er ist zu [[o.f]] % mit Wasser befüllt. Wie viele Liter Wasser sind im Pool?',
     '$V = r^2 \\pi \\cdot h$ mit einheitlichen Längen; 1 m³ = 1000 L.', '[[o.a1A]]')
T.mc('c1', 'A2 2.6', 'Für die Durchflussgeschwindigkeit gilt $v = \\frac{P}{r^2 \\cdot \\pi}$ ($P$ … Pumpleistung, $r$ … Radius des Sandfilters). Wie ändert sich $v$, wenn $P$ bei konstantem $r$ um [[o.p]] % erhöht wird bzw. wenn $r$ bei konstantem $P$ um [[o.s]] % verringert wird?',
     '$v$ ist direkt proportional zu $P$ und indirekt proportional zu $r^2$.', '[[o.c1A]]')
V = []
for (who, d, h, f), (p, s) in grid([('Laura', 4, 130, 90), ('Martin', 3.6, 120, 85), ('Selin', 5, 150, 80), ('Noah', 3, 100, 95), ('Klara', 4.5, 132, 88)], [(20, 20), (10, 10), (25, 20), (15, 10), (30, 25)]):
    L = (d / 2) ** 2 * math.pi * h / 100 * f / 100 * 1000
    inc = (1 / (1 - s / 100) ** 2 - 1) * 100
    o = dict(who=who, d=de(d), h=h, f=f, p=p, s=s)
    o.update(four('a1', f'rund {et(round(L), 0)} L', [f'rund {et(round(L * 4), 0)} L', f'rund {et(round(L / 1000), 0)} L', f'rund {et(round(L / (f / 100)), 0)} L', f'rund {et(round(L * 100), 0)} L']))
    o.update(four('c1', f'$v$ nimmt um {p} % zu bzw. um rund {de(round(inc, 1))} % zu.', [f'$v$ nimmt um {p} % zu bzw. um {s} % zu.', f'$v$ nimmt um {p} % zu bzw. um rund {de(round((1 - (1 - s / 100) ** 2) * 100, 1))} % ab.',
                                                                                       f'$v$ nimmt um {p} % ab bzw. um rund {de(round(inc, 1))} % zu.', f'$v$ nimmt um rund {de(round(((1 + p / 100) ** 2 - 1) * 100, 1))} % zu bzw. um rund {de(round(inc, 1))} % zu.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Orchideen (2025-PT2)
T = Alt('bhs-2025-PT2-A-orchideen', 'orchideen-blattflaeche-integral-rabattformel', 'Orchideen: Blattfläche mit Integral und Formel mit zwei Rabatten',
        ['teil a', 'integral', 'flaecheninhalt', 'symmetrie', 'prozent', 'formel'], grade=12, diff=2)
T.context = 'Orchideen sind beliebte Zimmerpflanzen.'
T.mc('a1', ['A4 4.8', 'A3 3.1'], 'Die obere Begrenzungslinie eines Orchideenblatts wird durch $f(x) = -[[o.a]] \\cdot x^2 + [[o.bx]]$ mit $0 \\leq x \\leq [[o.L]]$ beschrieben ($x$, $f(x)$ in cm). Das Blatt ist symmetrisch zur $x$-Achse. Welche Gleichung hat die untere Begrenzungslinie $g$, und wie groß ist der Flächeninhalt des Blattes?',
     'Spiegelung an der $x$-Achse: $g(x) = -f(x)$. Fläche $= 2 \\cdot \\int_0^{[[o.L]]} f(x)\\,\\mathrm{d}x$.', '[[o.a1A]]')
T.mc('b1', 'A2 2.6', 'Eine Orchidee der Art A kostet € [[o.pA]], eine der Art B € [[o.pB]]. Am Valentinstag gibt es [[o.r1]] % Preisnachlass, bei einem Kauf von mehr als 5 Orchideen auf den reduzierten Preis weitere [[o.r2]] %. Jemand kauft $n_A$ Orchideen der Art A und $n_B$ der Art B (zusammen mehr als 5) und bezahlt $K$ Euro. Welche Formel gilt?',
     'Rabatte nacheinander: Faktoren $(1 - \\frac{r_1}{100})$ und $(1 - \\frac{r_2}{100})$ multiplizieren.', '[[o.b1A]]')
V = []
for (L, h), (pA, pB, r1_, r2_) in grid([(22, 4.5), (20, 4), (18, 3), (24, 6), (16, 4), (30, 5)], [(20, 40, 30, 5), (15, 35, 20, 10), (25, 45, 30, 10), (18, 32, 25, 5)]):
    a = Fr(4) * Fr(h).limit_denominator(10) / L ** 2
    b = Fr(4) * Fr(h).limit_denominator(10) / L
    A = Fr(4, 3) * L * Fr(h).limit_denominator(10)
    bx = 'x' if b == 1 else f'{fr(b)} \\cdot x'
    o = dict(L=L, a=fr(a), bx=bx, pA=pA, pB=pB, r1=r1_, r2=r2_)
    o.update(four('a1', f'$g(x) = {fr(a)} \\cdot x^2 - {bx}$; $A = {dm(round(float(A), 2))}$ cm²', [f'$g(x) = {fr(a)} \\cdot x^2 - {bx}$; $A = {dm(round(float(A) / 2, 2))}$ cm²',
                                                                                                         f'$g(x) = -{fr(a)} \\cdot x^2 + {bx}$; $A = {dm(round(float(A), 2))}$ cm²', f'$g(x) = {fr(a)} \\cdot x^2 + {bx}$; $A = {dm(round(float(A), 2))}$ cm²',
                                                                                                         f'$g(x) = {fr(a)} \\cdot x^2 - {bx}$; $A = {dm(round(2 * L * h, 2))}$ cm²']))
    f1, f2 = dm(round(1 - r1_ / 100, 2)), dm(round(1 - r2_ / 100, 2))
    o.update(four('b1', f'$K = ({pA} \\cdot n_A + {pB} \\cdot n_B) \\cdot {f1} \\cdot {f2}$', [f'$K = ({pA} \\cdot n_A + {pB} \\cdot n_B) \\cdot {dm(round(1 - (r1_ + r2_) / 100, 2))} \\cdot {f2}$', f'$K = {pA} \\cdot n_A + {pB} \\cdot n_B \\cdot {f1} \\cdot {f2}$',
                                                                                              f'$K = ({pA} \\cdot n_A + {pB} \\cdot n_B) \\cdot {dm(r1_ / 100)} \\cdot {dm(r2_ / 100)}$', f'$K = ({pA} + {pB}) \\cdot (n_A + n_B) \\cdot {f1} \\cdot {f2}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Seepocken (2025-PT2)
T = Alt('bhs-2025-PT2-A-seepocken', 'seepocken-lineares-modell-ableitung-potenzschreibweise', 'Seepocken: lineares Modell aus Funktionswert und Ableitung, Potenzschreibweise',
        ['teil a', 'lineare-funktion', 'ableitung', 'potenzen'], grade=11, diff=1)
T.context = 'Seepocken sind Krebstiere, die im Meer leben und mehrere Larvenstadien durchlaufen.'
T.mc('a1', ['A3 3.2', 'A4 4.2'], 'Die Dauer $L(T)$ des letzten Larvenstadiums (in Tagen) hängt linear von der Wassertemperatur $T$ (in °C) ab. Es gilt $L([[o.T0]]) = [[o.D]]$ und $L\'([[o.T0]]) = [[o.m]]$. Wie lange dauert das letzte Larvenstadium bei [[o.T1]] °C etwa?',
     'Bei einer linearen Funktion ist $L\'$ die Steigung: pro 1 °C ändert sich die Dauer um $L\'$ Tage.', '[[o.a1A]]')
T.mc('b1', 'A2 2.2', 'Für andere Seepockenarten gilt $L = \\frac{a}{T^{[[o.b]]}}$ mit positiven Parametern. Welche Schreibweise ist äquivalent?',
     '$\\frac{1}{T^b} = T^{-b}$.', '[[o.b1A]]')
V = []
for (T0, D, m), dt, b in grid([(10, 16, -1), (12, 20, -1.5), (8, 25, -2), (15, 12, -0.5), (14, 18, -1.2)], [1, 2, 3, -1, -2], ['b', '2', '1{,}5', '3', '0{,}8']):
    T1 = T0 + dt
    o = dict(T0=T0, D=D, m=dm(m), T1=T1, b=b)
    val = D + m * dt
    o.update(four('a1', f'rund {de(val)} Tage', [f'rund {de(D - m * dt)} Tage', f'rund {de(D + dt)} Tage', f'rund {de(D + m * T1)} Tage' if D + m * T1 > 0 else f'rund {de(D)} Tage', f'rund {de(round(D * T0 / T1, 1))} Tage']))
    o.update(four('b1', f'$L = a \\cdot T^{{-{b}}}$', [f'$L = a \\cdot T^{{{b}}}$', f'$L = a \\cdot T^{{\\frac{{1}}{{{b}}}}}$', f'$L = a \\cdot (-T)^{{{b}}}$', f'$L = -a \\cdot T^{{{b}}}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Nachhaltige Entwicklungsziele (2025-PT2)
T = Alt('bhs-2025-PT2-A-nachhaltige entwicklungsziele', 'nachhaltige-entwicklungsziele-armut-linear-zehnerpotenz-exponentiell', 'Nachhaltige Entwicklungsziele: lineares Modell, Zehnerpotenzen und Exponentialfunktion',
        ['teil a', 'lineare-funktion', 'nullstelle', 'zehnerpotenzen', 'exponentialfunktion'], grade=10, diff=2)
T.context = 'Die Vereinten Nationen haben im Jahr 2015 Ziele für eine weltweite nachhaltige Entwicklung vorgegeben.'
T.mc('a1', ['A3 3.2', 'A3 3.7'], 'Zu Beginn des Jahres [[o.y0]] lebten [[o.A0]] Millionen Menschen in extremer Armut, zu Beginn des Jahres [[o.y1]] [[o.A1]] Millionen. Die Entwicklung wird durch eine lineare Funktion $A$ beschrieben ($t = 0$ für [[o.y0]], $A(t)$ in Millionen). Welche Gleichung hat $A$, und wird nach diesem Modell das Ziel „keine extreme Armut“ vor Beginn des Jahres [[o.Z]] erreicht?',
     'Steigung aus den Daten; Nullstelle von $A$ berechnen und mit $t = [[o.Z]] - [[o.y0]]$ vergleichen.', '[[o.a1A]]')
T.mc('b1', 'A1 1.2', 'Jährlich werden weltweit rund [[o.m]] [[o.unit]] Tonnen Lebensmittel weggeworfen. Wie viele Kilogramm sind das?',
     '1 Tonne = $10^3$ kg; 1 Million = $10^6$, 1 Milliarde = $10^9$.', '[[o.b1A]]')
T.mc('c1', 'A3 3.5', 'Die Kindersterblichkeit konnte in [[o.n]] Jahren auf [[o.frtxt]] des Anfangswerts gesenkt werden. Sie wird durch $K(t) = a \\cdot b^t$ beschrieben ($t$ in Jahren). Wie groß ist $b$?',
     '$b^{[[o.n]]} = [[o.frm]]$, also $b = ([[o.frm]])^{\\frac{1}{[[o.n]]}}$.', '[[o.c1A]]')
V = []
for (y0, A0, y1, A1, Z), (m, unit, e), (n, frtxt, frv, frm) in grid([(1993, 1900, 2017, 689, 2030), (1990, 2000, 2015, 750, 2030), (1995, 1700, 2019, 650, 2035), (1999, 1750, 2015, 730, 2030), (1993, 1900, 2017, 689, 2040)],
                                                                 [('1,3', 'Milliarden', 9), ('2,5', 'Milliarden', 9), ('931', 'Millionen', 6), ('88', 'Millionen', 6), ('1,05', 'Milliarden', 9)],
                                                                 [(25, 'ein Drittel', 1 / 3, '\\frac{1}{3}'), (20, 'die Hälfte', 0.5, '\\frac{1}{2}'), (30, 'ein Viertel', 0.25, '\\frac{1}{4}'), (15, '60 %', 0.6, '0{,}6')]):
    k = (A1 - A0) / (y1 - y0)
    t0 = -A0 / k
    reached = t0 < Z - y0
    o = dict(y0=y0, A0=et(A0, 0), y1=y1, A1=A1, Z=Z, m=m, unit=unit, n=n, frtxt=frtxt, frm=frm)
    eq = f'$A(t) = {r2(k)} \\cdot t + {eu(A0, 0)}$'
    yes = f'{eq}; ja, $A(t) = 0$ für $t \\approx {r2(t0)}$, also vor {Z}.'
    no = f'{eq}; nein, $A(t) = 0$ erst für $t \\approx {r2(t0)}$, also nach Beginn von {Z}.'
    o.update(four('a1', yes if reached else no, [no if reached else yes, f'$A(t) = {r2(k)} \\cdot t + {eu(A1, 0)}$; ' + ('ja' if reached else 'nein') + f', $A(t) = 0$ für $t \\approx {r2(-A1 / k)}$.',
                                                f'$A(t) = {eu(A1 - A0, 0)} \\cdot t + {eu(A0, 0)}$; ja, $A(t) = 0$ für $t \\approx {r2(-A0 / (A1 - A0))}$.', f'{eq}; ' + ('nein' if reached else 'ja') + f', $A(t) = 0$ für $t \\approx {r2(t0 / 2)}$.']))
    mm = float(m.replace(',', '.'))
    E = math.floor(math.log10(mm)) + e + 3
    man = mm / 10 ** math.floor(math.log10(mm))
    o.update(four('b1', f'${dm(round(man, 3))} \\cdot 10^{{{E}}}$ kg', [f'${dm(round(man, 3))} \\cdot 10^{{{E - 3}}}$ kg', f'${dm(round(man, 3))} \\cdot 10^{{{E + 3}}}$ kg', f'${dm(round(man, 3))} \\cdot 10^{{{E - 1}}}$ kg', f'${dm(round(man, 3))} \\cdot 10^{{{E + 1}}}$ kg']))
    o.update(four('c1', f'$b \\approx {r4(frv ** (1 / n))}$', [f'$b \\approx {r4(1 - (1 - frv) / n)}$', f'$b \\approx {r4(frv / n)}$', f'$b \\approx {r4(frv ** n)}$' if frv ** n > 5e-5 else f'$b \\approx {r4(math.exp(-frv * n / 10))}$', f'$b \\approx {r4((1 / frv) ** (1 / n))}$']))
    V.append(o)
T.write(V)
