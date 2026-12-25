"""Altmatura AHS, Haupttermin 2017 (2017-PT1) – Teil 2 (Aufgaben 1–4). Skizzen (Quadratische Funktion a1/c1,
Tropenwald Graph von f2) entfallen; Ablesungen aus Abbildungen (Muskelkraft, Tropenwald c) werden mit
gegebenen Funktionsgleichungen gerechnet."""
import itertools, math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2018)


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


def co(q, var):
    return var if q == 1 else f'{fr(q)} {var}'


# ---------------------------------------------------------------- 1 Quadratische Funktion
T = Alt('ahs-2017-PT1-2-01', 'quadratische-funktion-koeffizienten-flaeche', 'Quadratische Funktion: Koeffizienten und Flächen',
        ['typ 2', 'quadratische-funktion', 'nullstelle', 'integral', 'flaecheninhalt', 'ableitung'], grade=12, diff=3, mins=20)
T.context = ('Betrachtet werden quadratische Funktionen $x \\mapsto a \\cdot x^2 + b \\cdot x + c$ mit $a, b, c \\in \\mathbb{R}$ und $a \\neq 0$. '
             'Die Koeffizienten beeinflussen Monotonie, Symmetrie und die Schnittpunkte mit den Achsen.')
T.mc('a1', 'FA 4.3', 'Der Graph einer quadratischen Funktion $f$ ist symmetrisch zur senkrechten Achse und schneidet die $x$-Achse an den Stellen $x_1 < x_2$. '
     'Es gilt $\\int_{x_1}^{x_2} f(x)\\,\\mathrm{d}x = d$ mit $d > 0$. Was gilt für die Koeffizienten von $f$?',
     'Achsensymmetrie zur senkrechten Achse: kein lineares Glied. Ein positives Integral zwischen den Nullstellen: Parabel nach unten offen.',
     'Die Parabel ist nach unten offen ($a < 0$), achsensymmetrisch ($b = 0$) und hat ihren Scheitel oberhalb der $x$-Achse ($c > 0$).')
T.mc('a2', 'AN 4.3', 'Für $f(x) = -[[o.pc]]x^2 + [[o.q]]$: Wie groß ist $d = \\int_{x_1}^{x_2} f(x)\\,\\mathrm{d}x$?',
     'Nullstellen $\\pm\\sqrt{\\frac{c}{|a|}}$ bestimmen, dann integrieren.',
     '$x_{1,2} = \\pm [[o.r]]$; $d = \\left[-\\frac{[[o.p]]}{3} x^3 + [[o.q]] x\\right]_{-[[o.r]]}^{[[o.r]]} = [[o.d]]$')
T.mc('b1', 'FA 4.3', 'Der Graph von $g(x) = [[o.gac]]x^2 [[o.gb]] x$ hat einen Tiefpunkt und schneidet die $x$-Achse bei $x_1 = 0$ und $x_2 > 0$. Wie lässt sich $x_2$ berechnen?',
     '$g(x) = x \\cdot (a x + b) = 0$.', '$x_2 = -\\frac{b}{a} = [[o.x2]]$')
T.mc('b2', 'AN 4.3', 'Wie groß ist die endliche Fläche, die der Graph von $g(x) = [[o.gac]]x^2 [[o.gb]] x$ mit der $x$-Achse einschließt?',
     'Zwischen $0$ und $x_2$ liegt der Graph unterhalb der $x$-Achse: Das Integral ist negativ.',
     '$A = -\\int_0^{[[o.x2]]} g(x)\\,\\mathrm{d}x = [[o.A]]$')
T.mc('c1', 'AN 3.3', 'Für eine Stelle $k = [[o.k]]$ gelten $h(k) = 0$ und $h\'(k) = 0$. Welche Funktion erfüllt beide Bedingungen?',
     'Der Graph berührt die $x$-Achse bei $k$: doppelte Nullstelle.', '$h(x) = x^2 - 2 \\cdot k \\cdot x + k^2 = (x - k)^2$: [[o.c1A]]')
V = []
PQ = [(1, 4), (1, 9), (2, 8), (Fr(1, 2), 2), (3, 12), (1, 16), (2, 18), (Fr(1, 2), 8), (4, 4)]
AB = [(Fr(1, 2), -2), (1, -3), (2, -4), (1, -6), (3, -6), (Fr(1, 2), -3), (2, -8), (1, -4)]
for (p, q), (ga, gb), k in grid(PQ, AB, [2, 3, -2, 4, -3, 5]):
    p, q, ga, gb = Fr(p), Fr(q), Fr(ga), Fr(gb)
    r = Fr(int(math.isqrt(int(q / p))))
    d = Fr(4, 3) * q * r
    x2 = -gb / ga
    A = abs(gb) ** 3 / (6 * ga ** 2)
    kk = f'{k}' if k > 0 else f'({k})'
    hm = (lambda s: f'x^2 {s} {2 * abs(k)} x + {k * k}')
    V.append(dict(p=fr(p), p3=fr(p / 3), pc=('' if p == 1 else fr(p) + ' '), gac=('' if ga == 1 else fr(ga) + ' '), q=fr(q), r=fr(r), d=fr(d), gb=f'- {fr(-gb)}', x2=fr(x2), A=fr(A), k=kk,
                  a1A='$a < 0$, $b = 0$, $c > 0$', a1B='$a > 0$, $b = 0$, $c < 0$', a1C='$a < 0$, $b > 0$, $c > 0$', a1D='$a < 0$, $b = 0$, $c = 0$',
                  a2A=f'$d = {fr(d)}$', a2B=f'$d = {fr(2 * q * r)}$', a2C=f'$d = {fr(Fr(2, 3) * q * r)}$', a2D=f'$d = {fr(Fr(4, 3) * q * r + 1)}$',
                  b1A=f'$x_2 = -\\frac{{b}}{{a}} = {fr(x2)}$', b1B=f'$x_2 = \\frac{{b}}{{a}} = {fr(-x2)}$', b1C=f'$x_2 = -\\frac{{a}}{{b}} = {fr(-ga / gb)}$',
                  b1D=f'$x_2 = -\\frac{{b}}{{2a}} = {fr(x2 / 2)}$',
                  c1A=f'$h(x) = {hm("-" if k > 0 else "+")}$', c1B=f'$h(x) = {hm("+" if k > 0 else "-")}$', c1C=f'$h(x) = x^2 - {k * k}$',
                  c1D=f'$h(x) = {hm("-" if k > 0 else "+")} + 1$',
                  b2A=f'$A = {fr(A)}$', b2B=f'$A = {fr(-A)}$', b2C=f'$A = {fr(A * 2)}$', b2D=f'$A = {fr(abs(gb) ** 2 / (2 * ga))}$'))
T.write(V)

# ---------------------------------------------------------------- 2 Muskelkraft
T = Alt('ahs-2017-PT1-2-02', 'muskelkraft-hill-gleichung', 'Muskelkraft (Hill-Gleichung)',
        ['typ 2', 'gebrochen-rationale-funktion', 'indirekte-proportionalitaet', 'extremwert', 'ableitung', 'modellieren'], grade=12, diff=4, mins=20)
T.context = ('Die Muskelkraft hängt von der Geschwindigkeit ab, mit der ein Muskel kontrahiert wird. Modellhaft gilt $F(v) = \\frac{c}{v + b} - a$ '
             '($F(v)$ … Kraft in N, $v$ … Kontraktionsgeschwindigkeit in m/s). Für einen bestimmten Muskel ist $a = [[o.a]]$ N, $b = [[o.b]]$ m/s und $c = [[o.c]]$ W.')
T.mc('a1', 'FA 1.4', 'Welchen Wert hat $F(0)$, und was bedeutet er?', '$v = 0$ einsetzen.',
     '$F(0) = \\frac{[[o.c]]}{[[o.b]]} - [[o.a]] = [[o.F0]]$ N: die Kraft, die der Muskel ohne Kontraktionsbewegung ($v = 0$) aufbringt.')
T.mc('a2', 'FA 3.4', 'Beschreibt $F$ eine indirekte Proportionalität zwischen $F$ und $v$?', 'Bei indirekter Proportionalität ist das Produkt $F(v) \\cdot v$ konstant.',
     'Nein: $F([[o.v0]]) \\cdot [[o.v0]] \\approx [[o.Fv0]]$, aber $F([[o.v20]]) \\cdot [[o.v20]] \\approx [[o.Fv2]]$ – das Produkt ist nicht konstant.')
T.mc('b1', 'AN 3.3', 'Die Leistung ist $P(v) = F(v) \\cdot v$. Bei welcher Geschwindigkeit $v_1$ gilt $P\'(v_1) = 0$?',
     '$P(v) = \\frac{c \\cdot v}{v + b} - a \\cdot v$ ableiten: $P\'(v) = \\frac{c \\cdot b}{(v + b)^2} - a$.',
     '$(v_1 + b)^2 = \\frac{c \\cdot b}{a} \\Rightarrow v_1 = \\sqrt{\\frac{c \\cdot b}{a}} - b \\approx [[o.v1]]$ m/s')
T.mc('b2', 'AN 3.3', 'Bei welcher Kraft erreicht der Muskel seine maximale Leistung, und wie groß ist diese?', '$v_1$ in $F$ und $P$ einsetzen.',
     '$F(v_1) \\approx [[o.F1]]$ N, $P(v_1) = F(v_1) \\cdot v_1 \\approx [[o.P1]]$ W')
V = []
for a, b, c in grid([300, 350, 400, 450, 500], [Fr(3, 10), Fr(2, 5), Fr(1, 2), Fr(1, 4)], [900, 1000, 1200, 1320, 1500]):
    bf = float(b)
    F = lambda v: c / (v + bf) - a
    F0 = F(0)
    if not 1500 <= F0 <= 5000:
        continue
    v1 = math.sqrt(c * bf / a) - bf
    F1, P1 = F(v1), F(v1) * v1
    v0 = 0.1
    V.append(dict(a=a, b=dm(bf), c=dm(c), F0=dm(round(F0, 1)), v0=dm(v0), v20=dm(2 * v0), Fv0=dm(round(F(v0) * v0, 1)), Fv2=dm(round(F(2 * v0) * 2 * v0, 1)),
                  v1=dm(round(v1, 3)), F1=dm(round(F1, 1)), P1=dm(round(P1, 1)),
                  a1A=f'$F(0) = {dm(round(F0))}$ N: Kraft bei $v = 0$', a1B=f'$F(0) = {dm(round(c / bf))}$ N: Kraft bei $v = 0$',
                  a1C=f'$F(0) = {dm(round(F0))}$ N: größtmögliche Kontraktionsgeschwindigkeit', a1D=f'$F(0) = {dm(round(c - a))}$ N: Kraft bei $v = 0$',
                  a2A=f'Nein, $F(v) \\cdot v$ ist nicht konstant: ${dm(round(F(v0) * v0))}$ bei $v = {dm(v0)}$, ${dm(round(F(2 * v0) * 2 * v0))}$ bei $v = {dm(2 * v0)}$',
                  a2B='Ja, weil $F$ mit wachsendem $v$ abnimmt.', a2C='Ja, weil $v$ im Nenner des Bruchs steht.',
                  a2D=f'Nein, weil $F({dm(2 * v0)}) > F({dm(v0)})$ gilt.',
                  b1A=f'$v_1 \\approx {dm(round(v1, 2))}$ m/s', b1B=f'$v_1 \\approx {dm(round(math.sqrt(c * bf / a), 2))}$ m/s',
                  b1C=f'$v_1 \\approx {dm(round(c / a - bf, 2))}$ m/s', b1D=f'$v_1 \\approx {dm(round((c / a - bf) / 2, 2))}$ m/s',
                  b2A=f'$F \\approx {dm(round(F1))}$ N, $P_{{\\max}} \\approx {dm(round(P1))}$ W', b2B=f'$F \\approx {dm(round(F0 / 2))}$ N, $P_{{\\max}} \\approx {dm(round(F0 / 2 * v1))}$ W',
                  b2C=f'$F \\approx {dm(round(F0))}$ N, $P_{{\\max}} \\approx {dm(round(F0 * v1))}$ W', b2D=f'$F \\approx {dm(round(F1))}$ N, $P_{{\\max}} \\approx {dm(round(F1 / v1))}$ W'))
T.write(V)

# ---------------------------------------------------------------- 3 Zerstörung des Tropenwaldes
T = Alt('ahs-2017-PT1-2-03', 'zerstoerung-des-tropenwaldes', 'Zerstörung des Tropenwaldes',
        ['typ 2', 'exponentialfunktion', 'lineare-funktion', 'integral', 'aenderungsrate', 'modellieren'], grade=12, diff=4, mins=25)
T.context = ('Eine Studie beziffert den Tropenwaldbestand Ende 1990 mit [[o.B]] Millionen Hektar; 1990 wurden etwa [[o.C]] Millionen Hektar gerodet. Drei Szenarien:\n\n'
             '- Szenario 1: Die jährliche relative Abnahme von $[[o.rp]] \\%$ bleibt konstant (Funktion $f_1$).\n'
             '- Szenario 2: Die Abholzung von [[o.C]] Millionen Hektar jährlich bleibt konstant (Funktion $f_2$).\n'
             '- Szenario 3: Der Betrag der Abholzungsrate wächst exponentiell: $f_3\'(t) = -[[o.C]] \\cdot e^{[[o.k]] t}$ (in Millionen Hektar pro Jahr, Funktion $f_3$).\n\n'
             '$t$ ist die Zeit in Jahren nach 1990.')
T.mc('a1', 'FA 5.2', 'Welche Funktionsgleichung hat $f_1$?', 'Konstante relative Abnahme: Wachstumsfaktor $1 - p$.', '$f_1(t) = [[o.B]] \\cdot [[o.q]]^t$')
T.mc('a2', 'FA 5.2', 'Nach wie vielen Jahren ist der Bestand gemäß Szenario 1 auf weniger als [[o.S]] Millionen Hektar gesunken?', '$[[o.B]] \\cdot [[o.q]]^t < [[o.S]]$ logarithmieren.',
     '$t > \\frac{\\ln([[o.S]] / [[o.B]])}{\\ln([[o.q]])} \\approx [[o.ta]]$')
T.mc('b1', 'FA 2.2', 'Welche Gleichung hat $f_2$, und nach wie vielen Jahren wäre der Tropenwald gemäß Szenario 2 verschwunden?', 'Lineare Abnahme; Nullstelle von $f_2$.',
     '$f_2(t) = [[o.B]] - [[o.C]] t$; $f_2(t) = 0 \\Rightarrow t = \\frac{[[o.B]]}{[[o.C]]} \\approx [[o.tb]]$')
T.mc('c1', 'AN 1.3', 'Zu welchem Zeitpunkt $t_1$ ist die momentane Abholzungsrate in Szenario 3 auf [[o.X]] Millionen Hektar pro Jahr angewachsen?', '$[[o.C]] \\cdot e^{[[o.k]] t} = [[o.X]]$.',
     '$t_1 = \\frac{\\ln([[o.X]] / [[o.C]])}{[[o.k]]} \\approx [[o.t1]]$')
T.mc('c2', 'AN 4.3', 'Welchen Wert hat $\\int_0^{t_1} f_3\'(t)\\,\\mathrm{d}t$, und was bedeutet er?', '$\\int_0^{t_1} f_3\'(t)\\,\\mathrm{d}t = f_3(t_1) - f_3(0)$.',
     '$-\\frac{[[o.C]]}{[[o.k]]}\\left(e^{[[o.k]] t_1} - 1\\right) = -\\frac{[[o.X]] - [[o.C]]}{[[o.k]]} \\approx [[o.I]]$: In den ersten $t_1$ Jahren nach 1990 werden rund [[o.Ia]] Millionen Hektar gerodet.')
T.mc('d1', 'AN 1.3', 'Satellitenbilder zeigen: Jedes Jahr wurden durchschnittlich um $a$ Millionen Hektar ($a > 0$) mehr abgeholzt als im Jahr davor. Welchem Szenario entspricht das am ehesten?',
     'Bei welchem Szenario nimmt die Abholzungsrate zu?', 'Szenario 3: Nur dort nimmt die jährliche Abholzung zu.')
T.mc('d2', 'AN 1.3', 'Beobachtet wurde $a = 0{,}2101$ Millionen Hektar pro Jahr (2000 bis 2012, also $t \\in \\lbrack 10; 22 \\rbrack$). Wie verhält sich die in Szenario 3 vorhergesagte Änderung der Abholzungsrate dazu?',
     'Die Änderung der Abholzungsrate ist $|f_3\'\'(t)| = [[o.C]] \\cdot [[o.k]] \\cdot e^{[[o.k]] t}$.', '$|f_3\'\'(10)| \\approx [[o.f10]]$, $|f_3\'\'(22)| \\approx [[o.f22]]$: [[o.d2A]]')
V = []
for B, rp, C, S, (k, X) in grid([800, 750, 900], [Fr(21, 10), Fr(18, 10), Fr(25, 10), Fr(3)], [17, 15, 20], [100, 200, 300],
                                [(0.023, 24), (0.02, 25), (0.03, 30), (0.025, 28), (0.015, 22)]):
    r = float(rp) / 100
    q = 1 - r
    ta = math.log(S / B) / math.log(q)
    tb = B / C
    if X <= C * 1.1:
        continue
    t1 = math.log(X / C) / k
    I = -(X - C) / k
    f10, f22 = C * k * math.exp(10 * k), C * k * math.exp(22 * k)
    big = f10 > 0.2101
    qs = dm(round(q, 4))
    V.append(dict(B=B, C=C, rp=dm(float(rp)), k=dm(k), S=S, X=X, q=qs, ta=dm(round(ta, 2)), tb=dm(round(tb, 2)), t1=dm(round(t1, 2)), I=dm(round(I, 1)), Ia=de(round(-I)),
                  f10=dm(round(f10, 3)), f22=dm(round(f22, 3)),
                  a1A=f'$f_1(t) = {B} \\cdot {qs}^t$', a1B=f'$f_1(t) = {B} \\cdot {dm(round(r, 4))}^t$', a1C=f'$f_1(t) = {B} - {dm(round(r * B, 1))} \\cdot t$',
                  a1D=f'$f_1(t) = {B} \\cdot {dm(round(1 + r, 4))}^t$',
                  a2A=f'nach rund {math.ceil(ta)} Jahren', a2B=f'nach rund {math.ceil((B - S) / (r * B))} Jahren', a2C=f'nach rund {math.ceil(ta * 0.5)} Jahren',
                  a2D=f'nach rund {math.ceil(math.log(B / S) / r) + 3} Jahren',
                  b1A=f'$f_2(t) = {B} - {C} t$, nach rund {round(tb)} Jahren', b1B=f'$f_2(t) = {B} \\cdot {dm(round(1 - C / B, 4))}^t$, nie ganz',
                  b1C=f'$f_2(t) = {C} t - {B}$, nach rund {round(tb)} Jahren', b1D=f'$f_2(t) = {B} - {C} t$, nach rund {round(tb) + 7} Jahren',
                  c1A=f'$t_1 \\approx {dm(round(t1, 1))}$', c1B=f'$t_1 \\approx {dm(round(math.log(X - C) / k, 1))}$', c1C=f'$t_1 \\approx {dm(round((X - C) / (C * k), 1) + 0.5)}$',
                  c1D=f'$t_1 \\approx {dm(round(t1 / 2, 1))}$',
                  c2A=f'rund ${dm(round(I))}$: Abnahme des Bestands bis $t_1$', c2B=f'rund ${dm(round(-I))}$: Zunahme des Bestands bis $t_1$',
                  c2C=f'rund ${dm(X - C)}$: Zunahme der Abholzungsrate bis $t_1$', c2D=f'rund ${dm(round(-X * t1))}$: Abnahme des Bestands bis $t_1$',
                  d1A='Szenario 3, weil nur dort die jährlich abgeholzte Fläche zunimmt.', d1B='Szenario 1, weil dort die relative Abnahme konstant ist.',
                  d1C='Szenario 2, weil dort jedes Jahr gleich viel abgeholzt wird.', d1D='Keinem, weil alle Szenarien eine abnehmende Abholzungsrate annehmen.',
                  d2A=('Szenario 3 sagt eine größere Änderung als die beobachteten $0{,}2101$ voraus.' if big else 'Szenario 3 sagt eine kleinere Änderung als die beobachteten $0{,}2101$ voraus.'),
                  d2B=('Szenario 3 sagt eine kleinere Änderung als die beobachteten $0{,}2101$ voraus.' if big else 'Szenario 3 sagt eine größere Änderung als die beobachteten $0{,}2101$ voraus.'),
                  d2C='Beide stimmen genau überein, da beide von einer Zunahme ausgehen.',
                  d2D='Ein Vergleich ist nicht möglich, da Szenario 3 keine Änderung der Abholzungsrate kennt.'))
T.write(V)

# ---------------------------------------------------------------- 4 Buccolam
T = Alt('ahs-2017-PT1-2-04', 'buccolam-nebenwirkungen-konfidenzintervall', 'Buccolam (Dosierung, Nebenwirkungen, Wirksamkeit)',
        ['typ 2', 'direkte-proportionalitaet', 'relative-haeufigkeit', 'binomialverteilung', 'konfidenzintervall', 'interpretieren'], grade=12, diff=3, mins=20)
T.context = ('Buccolam ist ein flüssiges Arzneimittel gegen akute Krampfanfälle bei Kindern. In einer klinischen Studie wurde es [[o.n]] Kindern verabreicht. '
             'Bei [[o.s]] Kindern traten Übelkeit und Erbrechen auf, bei [[o.m]] Kindern verschwanden die sichtbaren Zeichen der Krampfanfälle innerhalb von 10 Minuten.\n\n'
             '| Altersbereich | Dosis | Etikett |\n|---|---|---|\n| bis < 1 Jahr | $2{,}5$ mg | Gelb |\n| 1 Jahr bis < 5 Jahre | 5 mg | Blau |\n'
             '| 5 Jahre bis < 10 Jahre | $7{,}5$ mg | Violett |\n| 10 Jahre bis < 18 Jahre | 10 mg | Orange |\n\n'
             'Die Spritze mit gelbem Etikett enthält $[[o.vol]]$ ml Lösung; Volumen $V$ (in ml) und Dosis $D$ (in mg) sind direkt proportional.\n\n'
             'Klassifikation der relativen Häufigkeit $H$ einer Nebenwirkung: häufig $0{,}01 \\le H < 0{,}1$; gelegentlich $0{,}001 \\le H < 0{,}01$; '
             'selten $0{,}0001 \\le H < 0{,}001$; sehr selten $H < 0{,}0001$.')
T.mc('a1', 'FA 2.5', 'Welche Gleichung beschreibt den Zusammenhang zwischen $V$ und $D$?', '$V = k \\cdot D$; $k$ aus der gelben Spritze.', '$k = \\frac{[[o.vol]]}{2{,}5} = [[o.kk]]$, also $V = [[o.kk]] \\cdot D$')
T.mc('a2', 'FA 2.2', 'Besteht ein linearer Zusammenhang zwischen dem Alter und der Dosis?', 'Bekommt ein 4-jähriges Kind mehr als ein 3-jähriges?',
     'Nein: Die Dosis ist innerhalb eines Altersbereichs konstant und springt an den Grenzen – das ist keine lineare Funktion des Alters.')
T.mc('b1', 'WS 2.2', 'Wie ist die Nebenwirkung „Übelkeit und Erbrechen“ gemäß der Studie zu klassifizieren?', 'Relative Häufigkeit berechnen und einordnen.',
     '$H = \\frac{[[o.s]]}{[[o.n]]} \\approx [[o.H]]$: [[o.b1A]]')
T.mc('b2', 'WS 3.2', 'Die Anzahl $X$ der Kinder mit Hautausschlag ist binomialverteilt mit $n = [[o.n]]$ und $p = 0{,}01$. Wie viele Kinder dürfen betroffen sein, damit $X \\in \\lbrack \\mu - \\sigma; \\mu + \\sigma \\rbrack$?',
     '$\\mu = n \\cdot p$, $\\sigma = \\sqrt{n \\cdot p \\cdot (1 - p)}$.', '$\\mu = [[o.mu]]$, $\\sigma \\approx [[o.sg]]$ ⇒ $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$: [[o.b2A]]')
T.mc('c1', 'WS 4.1', 'Welches symmetrische 95-%-Konfidenzintervall ergibt sich für den Anteil $p$ der Kinder, bei denen die Anfälle innerhalb von 10 Minuten aufhören?',
     '$h \\pm 1{,}96 \\sqrt{\\frac{h(1-h)}{n}}$.', '$h = [[o.h]]$; [[o.c1A]]')
T.mc('c2', 'WS 4.1', 'Eine andere Studie ergab das Intervall $\\lbrack [[o.L1]]; [[o.U1]] \\rbrack$. Warum können $n_1 < 400$ und $\\gamma_1 = 0{,}99$ nicht die Grundlage gewesen sein?',
     'Wie wirken kleineres $n$ und höheres Konfidenzniveau auf die Breite?', 'Beides vergrößert die Breite; das Intervall wäre deutlich breiter als $[[o.wd]]$.')
CL = ['häufig', 'gelegentlich', 'selten', 'sehr selten']


def klass(H):
    return 0 if H >= 0.01 else 1 if H >= 0.001 else 2 if H >= 0.0001 else 3


V = []
for n, sr, mr, vol in grid([440, 400, 500, 480, 360, 520], [0.05, 0.03, 0.005, 0.0025, 0.07], [0.7, 0.65, 0.75, 0.8], ['0{,}5', '0{,}25', '1', '0{,}75']):
    s = max(1, round(n * sr))
    m = round(n * mr)
    H = s / n
    ci = klass(H)
    others = [c for c in CL if c != CL[ci]]
    mu = n * 0.01
    sg = math.sqrt(n * 0.01 * 0.99)
    lo, hi = mu - sg, mu + sg
    L, U = math.ceil(lo), math.floor(hi)
    h = m / n
    e = 1.96 * math.sqrt(h * (1 - h) / n)
    volf = float(vol.replace('{,}', '.'))
    kk = volf / 2.5
    L1, U1 = round(h - 0.03, 2), round(h + 0.03, 2)
    iv = lambda a_, b_: f'$\\lbrack {dm(round(a_, 3))}; {dm(round(b_, 3))} \\rbrack$'
    V.append(dict(n=n, s=s, m=m, vol=vol, kk=dm(round(kk, 3)), H=dm(round(H, 4)), mu=dm(round(mu, 2)), sg=dm(round(sg, 2)), lo=dm(round(lo, 2)), hi=dm(round(hi, 2)),
                  h=dm(round(h, 4)), L1=dm(L1), U1=dm(U1), wd=dm(round(U1 - L1, 2)),
                  a1A=f'$V = {dm(round(kk, 3))} \\cdot D$', a1B=f'$V = {dm(round(1 / kk, 3))} \\cdot D$', a1C=f'$V = D - {dm(round(2.5 - volf, 2))}$',
                  a1D=f'$V = \\frac{{{dm(round(kk, 3))}}}{{D}}$',
                  a2A='Nein, die Dosis ist in jedem Altersbereich konstant und springt an den Grenzen.', a2B='Ja, pro Altersstufe kommen immer $2{,}5$ mg dazu.',
                  a2C='Ja, weil die Dosis mit dem Alter zunimmt.', a2D='Nein, weil die Dosis mit dem Alter abnimmt.',
                  b1A=CL[ci], b1B=others[0], b1C=others[1], b1D=others[2],
                  b2A=f'mindestens {L} und höchstens {U} Kinder', b2B=f'mindestens {L - 1} und höchstens {U + 1} Kinder', b2C=f'mindestens {max(0, L - 2)} und höchstens {U - 1} Kinder',
                  b2D=f'genau {round(mu)} Kinder',
                  c1A=iv(h - e, h + e), c1B=iv(h - e / 1.96, h + e / 1.96), c1C=iv(h - 2.576 * e / 1.96, h + 2.576 * e / 1.96), c1D=iv(h - 1.96 * h * (1 - h) / math.sqrt(n), h + 1.96 * h * (1 - h) / math.sqrt(n)),
                  c2A='Kleineres $n$ und höheres Konfidenzniveau führen beide zu einem breiteren Intervall.', c2B='Kleineres $n$ führt zu einem schmäleren Intervall.',
                  c2C='Ein höheres Konfidenzniveau führt zu einem schmäleren Intervall.', c2D='Das Konfidenzniveau hat keinen Einfluss auf die Breite.'))
T.write(V)
