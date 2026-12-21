"""Altmatura AHS 2021 (Haupttermin, Herbst, Winter) – Teil 2. Nur die nicht durch SRDP-Aufgaben abgedeckten Teilaufgaben;
Zeichenaufträge als Auswahlaufgaben umgedeutet."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2109)
GT = 'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht.'


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


# ---------------------------------------------------------------- PT1 25 Koffein (b)
T = Alt('ahs-2021-PT1-2-25', 'koffein', 'Koffein', ['typ 2', 'exponentialfunktion', 'wachstumsfaktor', 'interpretation'], grade=11, diff=3, mins=10)
T.context = ('Die Löslichkeit von Koffein in Wasser (maximal lösbare Menge in g/L) hängt von der Temperatur ab:\n\n'
             '$f(T) = [[o.A]] \\cdot e^{[[o.k]] \\cdot T}$ mit $0 \\leq T \\leq 90$ ($T$ … Temperatur in °C, $f(T)$ … Löslichkeit in g/L).')
T.mc('b1', 'FA 5.3', 'Jemand behauptet: „Bei einem Anstieg der Temperatur um [[o.d]] °C nimmt die Löslichkeit etwa auf das [[o.cT]]-Fache zu.“ Welche Aussage ist richtig?',
     '$\\frac{f(T + [[o.d]])}{f(T)}$ berechnen – der Faktor hängt nicht von $T$ ab.', '$\\frac{f(T + [[o.d]])}{f(T)} = e^{[[o.k]] \\cdot [[o.d]]} \\approx [[o.q]]$ – [[o.verd]]')
T.mc('b2', 'FA 5.2', 'Die Gleichung $2 \\cdot [[o.A]] = [[o.A]] \\cdot e^{[[o.k]] \\cdot T}$ wird gelöst. Was gibt die Lösung im Sachzusammenhang an?',
     'Welche Bedeutung hat $[[o.A]] = f(0)$?', '$T = \\frac{\\ln 2}{[[o.k]]} \\approx [[o.Tv]]$: Bei dieser Temperatur ist die Löslichkeit doppelt so groß wie bei 0 °C.')
V = []
for A, k, d, ok in grid([6.42, 5.8, 7.1], [0.05, 0.04, 0.06, 0.045], [5, 10, 15, 20], [True, False]):
    q = math.exp(k * d)
    c = round(q, 2) if ok else round(q + (0.25 if q < 2 else 0.6), 2)
    Tv = math.log(2) / k
    rich = f'Die Behauptung ist richtig, denn $\\frac{{f(T + {d})}}{{f(T)}} = e^{{{dm(k * d)}}} \\approx {dm(round(q, 3))}$ für jedes $T$.'
    fal = f'Die Behauptung ist falsch, denn $\\frac{{f(T + {d})}}{{f(T)}} = e^{{{dm(k * d)}}} \\approx {dm(round(q, 3))}$.'
    V.append(dict(A=dm(A), k=dm(k), d=d, cT=de(c), q=dm(round(q, 3)), Tv=dm(round(Tv, 2)), verd='die Behauptung ist richtig.' if ok else 'die Behauptung ist falsch.',
                  b1A=rich if ok else fal, b1B=fal.replace('falsch', 'richtig') if not ok else fal,
                  b1C=f'Die Behauptung ist nur für $T = 0$ richtig, denn nur dort gilt $f({d}) = {dm(c)} \\cdot f(0)$.',
                  b1D=f'Die Löslichkeit nimmt pro {d} °C um ${dm(round(k * d * 100, 1))} \\, \\%$ zu, also auf das ${dm(round(1 + k * d, 2))}$-Fache.',
                  b2A=f'Bei rund {de(round(Tv, 2))} °C ist die Löslichkeit doppelt so groß wie bei 0 °C.',
                  b2B=f'Bei rund {de(round(Tv, 2))} °C beträgt die Löslichkeit 2 g/L.',
                  b2C=f'Pro Erhöhung um 1 °C verdoppelt sich die Löslichkeit.',
                  b2D=f'Bei rund {de(round(Tv, 2))} °C ist die Löslichkeit um 2 g/L größer als bei 0 °C.'))
T.write(V)

# ---------------------------------------------------------------- PT1 26 CO2 und Klimaschutz
T = Alt('ahs-2021-PT1-2-26', 'co2-und-klimaschutz', 'CO2 und Klimaschutz', ['typ 2', 'term-aufstellen', 'prozent', 'gewichtetes-mittel', 'mittelwert'],
        grade=10, diff=2, mins=18)
T.context = 'Für PKWs mit Benzinantrieb wird angenommen, dass pro Liter verbrauchten Benzins [[o.eT]] kg CO₂ ausgestoßen werden. Ein Baum nimmt in seiner Lebenszeit [[o.BT]] kg CO₂ auf.'
T.mc('a1', 'AG 2.1', 'PKW A fährt $s$ km mit einem durchschnittlichen Verbrauch von [[o.cT]] Litern pro 100 km. Um den CO₂-Ausstoß auszugleichen, sollen $b$ Bäume gepflanzt werden. '
     'Mit welcher Formel berechnet man $b$?', 'Verbrauch in Litern → CO₂ in kg → Anzahl Bäume.', '$b = \\frac{s}{100} \\cdot [[o.c]] \\cdot [[o.e]] : [[o.B]]$, also [[o.a1A]]')
T.mc('a2', 'AG 2.3', 'PKW B legt [[o.sBT]] km zurück; zum Ausgleich werden [[o.nb]] Bäume gepflanzt. Wie hoch war sein durchschnittlicher Verbrauch (in L pro 100 km)?',
     'Zuerst die ausgestoßene CO₂-Menge, dann den Benzinverbrauch bestimmen.',
     '$[[o.nb]] \\cdot [[o.B]] = [[o.co2]]$ kg CO₂ ⇒ $\\frac{[[o.co2]]}{[[o.e]]} \\approx [[o.lit]]$ L ⇒ [[o.a2A]] pro 100 km')
T.mc('b1', 'WS 1.3', 'Einwohnerzahl 2015 und CO₂-Äquivalente einiger EU-Staaten:\n\n| Staat | Einwohner (Mio.) | t CO₂-Äquivalent pro Person |\n|---|---|---|\n[[o.tab]]\n\n'
     'Wie groß sind die durchschnittlichen CO₂-Äquivalente $e$ (in t pro Person) für diese Staaten insgesamt?',
     'Gewichtetes Mittel: Gesamtausstoß : Gesamteinwohnerzahl.', '$e = \\frac{[[o.num]]}{[[o.den]]} \\approx [[o.ev]]$')
T.mc('b2', 'WS 1.3', 'Lukas kennt nur die Werte pro Person und berechnet deren arithmetisches Mittel $\\bar x = [[o.xb]]$. Warum ist $\\bar x$ größer als $e$?',
     'Welche Staaten haben besonders hohe Werte, und wie viele Einwohner haben sie?', '[[o.b2A]]')
DATA = [('Belgien', 11.2, 11.9), ('Frankreich', 66.4, 6.8), ('Italien', 60.8, 7.0), ('Luxemburg', 0.6, 18.5), ('Niederlande', 16.9, 12.3)]
V = []
for c, (e, B), (sB, nb), drop in grid([6.5, 7.2, 7.9, 8.4, 9.1], [(2.32, 500), (2.32, 400), (2.35, 600)], [(15000, 5), (12000, 4), (20000, 6), (18000, 5)], [None, 'Belgien', 'Italien', 'Frankreich']):
    rows = [r for r in DATA if r[0] != drop]
    num = sum(p * x for _, p, x in rows)
    den = sum(p for _, p, _ in rows)
    ev = num / den
    xb = sum(x for *_, x in rows) / len(rows)
    lit = nb * B / e
    cons = lit / sB * 100
    hi = ', '.join(n for n, p, x in rows if x > ev and p < 20)
    V.append(dict(eT=de(e), e=dm(e), BT=B, B=B, cT=de(c), c=dm(c),
                  a1A=f'$b = \\frac{{s \\cdot {dm(c)} \\cdot {dm(e)}}}{{100 \\cdot {B}}}$', a1B=f'$b = \\frac{{s \\cdot {dm(c)} \\cdot {B}}}{{100 \\cdot {dm(e)}}}$',
                  a1C=f'$b = \\frac{{s \\cdot {dm(c)} \\cdot {dm(e)}}}{{{B}}}$', a1D=f'$b = \\frac{{100 \\cdot {dm(c)} \\cdot {dm(e)}}}{{s \\cdot {B}}}$',
                  sBT=th(sB), nb=nb, co2=nb * B, lit=dm(round(lit, 1)),
                  a2A=f'rund {de(round(cons, 2))} L', a2B=f'rund {de(round(nb * B * e / sB * 100, 2))} L', a2C=f'rund {de(round(lit / sB * 1000, 2))} L',
                  a2D=f'rund {de(round(cons * e / 2, 2))} L',
                  tab='\n'.join(f'| {n} | {de(p)} | {de(x)} |' for n, p, x in rows), num=dm(round(num, 2)), den=dm(round(den, 1)), ev=dm(round(ev, 2)), xb=de(round(xb, 2)),
                  b1A=f'rund {de(round(ev, 2))} t', b1B=f'rund {de(round(xb, 2))} t', b1C=f'rund {de(round(num / len(rows), 2))} t', b1D=f'rund {de(round(den / len(rows) / 3, 2))} t',
                  b2A=f'Staaten mit hohen Werten ({hi}) haben wenige Einwohner; beim arithmetischen Mittel zählen sie gleich viel wie die bevölkerungsreichen Staaten mit niedrigen Werten.',
                  b2B='Das arithmetische Mittel ist immer größer als ein gewichtetes Mittel.',
                  b2C='Beim arithmetischen Mittel werden die Einwohnerzahlen doppelt berücksichtigt.',
                  b2D='Das arithmetische Mittel berücksichtigt den Median der Werte nicht.'))
T.write(V)

# ---------------------------------------------------------------- PT1 27 Zeit-Geschwindigkeit-Diagramm (a, c)
T = Alt('ahs-2021-PT1-2-27', 'zeit-geschwindigkeit-diagramm', 'Zeit-Geschwindigkeit-Diagramm', ['typ 2', 'bewegung', 'integral', 'weg', 'beschleunigung'],
        grade=12, diff=3, mins=15)
T.context = ('Zwei PKWs starten zum Zeitpunkt $t = 0$ aus dem Stillstand ($t$ in s, Geschwindigkeiten in m/s). Beide haben zum Zeitpunkt $t = 10$ die Geschwindigkeit [[o.V]] m/s. '
             'PKW A bewegt sich für $t \\in [0; 6]$ mit der Geschwindigkeit $v_1(t)$ und für $t \\in [6; 10]$ mit der konstanten Geschwindigkeit $v_2(t) = [[o.V]]$. '
             'PKW B bewegt sich für $t \\in [0; 10]$ mit $v_3(t) = [[o.c]] \\cdot t^2$.')
T.mc('a1', 'AN 4.3', 'Im Zeitintervall $[0; 6]$ legt PKW A [[o.D]] m zurück. Welche Strecke $d$ legt er im Zeitintervall $[0; t_1]$ mit $6 \\leq t_1 \\leq 10$ zurück?',
     'Ab $t = 6$ fährt PKW A mit konstanter Geschwindigkeit.', '$d = [[o.D]] + [[o.V]] \\cdot (t_1 - 6)$')
T.mc('a2', 'AN 4.3', 'Um wie viele Meter ist die Strecke, die PKW A im Zeitintervall $[0; 10]$ zurücklegt, länger als jene von PKW B?',
     'Weg von B: $\\int_0^{10} v_3(t)\\,\\mathrm{d}t$.', 'A: $[[o.D]] + 4 \\cdot [[o.V]] = [[o.sA]]$ m, B: $[[o.c]] \\cdot \\frac{1000}{3} \\approx [[o.sB]]$ m, Differenz [[o.a2A]]')
T.mc('c1', 'AN 1.3', 'Die Beschleunigung von PKW B wird im Zeitintervall $[0; 10]$ durch $a_3$ beschrieben. Welche Beschreibung des Graphen von $a_3$ ist richtig?',
     '$a_3 = v_3\'$.', '$a_3(t) = [[o.c2]] \\cdot t$: eine Halbgerade vom Ursprung bis $(10 \\mid [[o.a10]])$.')
V = []
for Vv, D in grid([10, 12, 14, 15, 16, 18], [27, 30, 33, 36, 40]):
    c = Vv / 100
    sA = D + 4 * Vv
    sB = 10 * Vv / 3
    diff = sA - sB
    V.append(dict(V=Vv, c=dm(c), D=D, sA=sA, sB=dm(round(sB, 2)), c2=dm(2 * c), a10=dm(20 * c),
                  a1A=f'$d = {D} + {Vv} \\cdot (t_1 - 6)$', a1B=f'$d = {D} + {Vv} \\cdot t_1$', a1C=f'$d = {Vv} \\cdot t_1$', a1D=f'$d = {D} \\cdot t_1 + {Vv}$',
                  a2A=f'rund {de(round(diff, 2))} m', a2B=f'rund {de(round(sA, 2))} m', a2C=f'rund {de(round(sB, 2))} m',
                  a2D=f'rund {de(round(D - sB / 3, 2))} m',
                  c1A=f'eine Strecke vom Ursprung zum Punkt $(10 \\mid {dm(20 * c)})$', c1B=f'eine Parabel durch den Ursprung und $(10 \\mid {Vv})$',
                  c1C=f'eine waagrechte Strecke in der Höhe ${dm(2 * c)}$', c1D=f'eine Strecke vom Ursprung zum Punkt $(10 \\mid {dm(10 * c)})$'))
T.write(V)

# ---------------------------------------------------------------- PT2 25 Maturaball (b, c)
T = Alt('ahs-2021-PT2-2-25', 'maturaball', 'Maturaball', ['typ 2', 'binomialverteilung', 'ziehen-ohne-zuruecklegen', 'wahrscheinlichkeit'], grade=11, diff=2, mins=12)
T.mc('b1', 'WS 3.2', 'Beim Glücksrad gewinnt man bei jedem Spiel unabhängig mit der Wahrscheinlichkeit [[o.pp]] %. Katja spielt [[o.n]]-mal. '
     'Wie groß ist die Wahrscheinlichkeit, dass sie genau [[o.k]]-mal gewinnt?', 'Binomialverteilung mit $n = [[o.n]]$, $p = [[o.p]]$.',
     '$\\binom{[[o.n]]}{[[o.k]]} \\cdot [[o.p]]^{[[o.k]]} \\cdot [[o.q]]^{[[o.nk]]} \\approx [[o.Pv]]$')
T.mc('c1', 'WS 2.3', 'Von [[o.N]] Badeenten sind [[o.M]] markiert. Eine Person wählt zufällig und ohne Zurücklegen 2 Enten; $X$ ist die Anzahl der markierten unter ihnen. '
     'Für welches Ereignis gilt $P(\\ldots) = \\frac{[[o.M]]}{[[o.N]]} \\cdot \\frac{[[o.NM]]}{[[o.N1]]} + \\frac{[[o.NM]]}{[[o.N]]} \\cdot \\frac{[[o.M]]}{[[o.N1]]}$?',
     'Jeder Summand beschreibt einen Pfad im Baumdiagramm.', 'Pfade „markiert – nicht markiert“ und „nicht markiert – markiert“: genau eine markierte Ente, also $X = 1$.')
T.mc('c2', 'WS 3.2', 'Martin behauptet: „Die Zufallsvariable $X$ ist binomialverteilt.“ Warum ist das falsch?',
     'Voraussetzungen der Binomialverteilung prüfen.', 'Beim Ziehen ohne Zurücklegen ändert sich die Wahrscheinlichkeit für „markiert“ von Zug zu Zug; die Züge sind nicht unabhängig.')
V = []
for n, k, pp, (N, M) in grid([3, 4, 5], [1, 2, 3], [20, 25, 30, 40], [(50, 5), (40, 4), (60, 6), (30, 3), (45, 9)]):
    if k >= n:
        continue
    p = pp / 100
    Pv = math.comb(n, k) * p ** k * (1 - p) ** (n - k)
    V.append(dict(n=n, k=k, nk=n - k, pp=pp, p=dm(p), q=dm(1 - p), Pv=dm(round(Pv, 4)),
                  b1A=f'rund {de(round(Pv * 100, 2))} %', b1B=f'rund {de(round(p ** k * (1 - p) ** (n - k) * 100, 2))} %', b1C=f'rund {de(round(p ** k * 100, 2))} %',
                  b1D=f'rund {de(round((1 - Pv) * 100, 2))} %',
                  N=N, M=M, NM=N - M, N1=N - 1,
                  c1A='$X = 1$', c1B='$X = 2$', c1C='$X = 0$', c1D='$X \\geq 1$',
                  c2A='Die Züge sind nicht unabhängig: Beim Ziehen ohne Zurücklegen ändert sich die Wahrscheinlichkeit für eine markierte Ente.',
                  c2B=f'Es gibt mehr als zwei mögliche Ergebnisse, weil {N} Enten zur Auswahl stehen.',
                  c2C='Eine binomialverteilte Zufallsvariable kann nie den Wert 0 annehmen.',
                  c2D=f'Die Wahrscheinlichkeit für eine markierte Ente ist mit {de(round(M / N, 2))} zu klein.'))
T.write(V)

# ---------------------------------------------------------------- PT2 26 Temperaturveränderungen
T = Alt('ahs-2021-PT2-2-26', 'temperaturveraenderungen', 'Temperaturveränderungen', ['typ 2', 'exponentialfunktion', 'abkuehlung', 'aenderungsrate', 'differenzengleichung'],
        grade=12, diff=3, mins=20)
T.context = 'Das Abkühlen bzw. Erwärmen eines Getränks wird durch Funktionen modelliert; der Zeit $t$ in Minuten wird die Temperatur des Getränks in °C zugeordnet.'
T.mc('a1', 'FA 5.2', 'Das Abkühlen von Tee wird durch $g(t) = [[o.A]] \\cdot e^{-[[o.k]] \\cdot t} + [[o.U]]$ beschrieben. Zum Zeitpunkt $t^*$ ist der Tee auf [[o.Ts]] °C abgekühlt. '
     'Wie groß ist $t^*$?', '$g(t^*) = [[o.Ts]]$ nach $t^*$ lösen (Logarithmus).', '$e^{-[[o.k]] t^*} = \\frac{[[o.Ts]] - [[o.U]]}{[[o.A]]} \\Rightarrow t^* \\approx [[o.tsv]]$ min')
T.mc('a2', 'AN 1.3', 'Wie groß ist die mittlere Änderungsrate von $g$ im Intervall $\\lbrack [[o.t1]]; [[o.t2]] \\rbrack$, und was bedeutet sie?', '$\\frac{g([[o.t2]]) - g([[o.t1]])}{[[o.t2]] - [[o.t1]]}$',
     '$\\frac{g([[o.t2]]) - g([[o.t1]])}{[[o.dt]]} \\approx [[o.mr]]$ °C/min')
T.mc('b1', 'FA 5.4', 'Ein gekühlter Wein hat die Anfangstemperatur $T_0 = [[o.W0]]$ °C, die Umgebungstemperatur beträgt konstant [[o.UW]] °C. Pro Minute nimmt die Temperatur um [[o.r]] % '
     'der Differenz zwischen Umgebungstemperatur und Weintemperatur $T_t$ zu. Welche Differenzengleichung beschreibt den Vorgang?',
     'Zunahme pro Minute = Prozentsatz · (Umgebung − aktuelle Temperatur).', '$T_{t+1} = T_t + [[o.rd]] \\cdot ([[o.UW]] - T_t)$')
T.mc('b2', 'FA 5.4', 'Welche Temperatur hat der Wein nach 3 Minuten?', 'Die Differenzengleichung dreimal anwenden.', '$T_1 \\approx [[o.T1]]$, $T_2 \\approx [[o.T2]]$, $T_3 \\approx [[o.T3]]$ °C')
V = []
for (A, k, U, Ts), (t1, t2), (W0, UW, r) in grid([(70, 0.045, 18, 37), (75, 0.05, 20, 40), (65, 0.04, 21, 45), (80, 0.06, 19, 35), (72, 0.035, 22, 50)],
                                                 [(10, 12), (5, 8), (15, 20), (0, 4), (8, 10)], [(5, 25, 8), (6, 22, 10), (4, 24, 12), (8, 26, 6), (7, 20, 15)]):
    ts = -math.log((Ts - U) / A) / k
    g = lambda t: A * math.exp(-k * t) + U
    mr = (g(t2) - g(t1)) / (t2 - t1)
    Tt = [W0]
    for _ in range(3):
        Tt.append(Tt[-1] + r / 100 * (UW - Tt[-1]))
    V.append(dict(A=A, k=dm(k), U=U, Ts=Ts, tsv=dm(round(ts, 2)), t1=t1, t2=t2, dt=t2 - t1, mr=dm(round(mr, 3)),
                  a1A=f'rund {de(round(ts, 2))} min', a1B=f'rund {de(round(-math.log(Ts / A) / k, 2))} min', a1C=f'rund {de(round((A + U - Ts) / (A * k), 2))} min',
                  a1D=f'rund {de(round(math.log(A / (Ts - U)) * k * 100, 2))} min',
                  a2A=f'{de(round(mr, 3))} °C/min: Im Intervall kühlt der Tee pro Minute im Mittel um rund {de(round(-mr, 3))} °C ab.',
                  a2B=f'{de(round(mr, 3))} °C/min: Zum Zeitpunkt {t2} min kühlt der Tee um rund {de(round(-mr, 3))} °C pro Minute ab.',
                  a2C=f'{de(round(mr * (t2 - t1), 3))} °C/min: Im Intervall kühlt der Tee pro Minute im Mittel um rund {de(round(-mr * (t2 - t1), 3))} °C ab.',
                  a2D=f'{de(round(-mr, 3))} °C/min: Im Intervall erwärmt sich der Tee pro Minute im Mittel um rund {de(round(-mr, 3))} °C.',
                  W0=W0, UW=UW, r=r, rd=dm(r / 100), T1=dm(round(Tt[1], 2)), T2=dm(round(Tt[2], 2)), T3=dm(round(Tt[3], 2)),
                  b1A=f'$T_{{t+1}} = T_t + {dm(r / 100)} \\cdot ({UW} - T_t)$', b1B=f'$T_{{t+1}} = T_t + {dm(r / 100)} \\cdot T_t$',
                  b1C=f'$T_{{t+1}} = T_t + {dm(r / 100)} \\cdot ({UW} - {W0})$', b1D=f'$T_{{t+1}} = {dm(1 + r / 100)} \\cdot ({UW} - T_t)$',
                  b2A=f'rund {de(round(Tt[3], 2))} °C', b2B=f'rund {de(round(W0 + 3 * r / 100 * (UW - W0), 2))} °C', b2C=f'rund {de(round(W0 * (1 + r / 100) ** 3, 2))} °C',
                  b2D=f'rund {de(round(Tt[2], 2))} °C'))
T.write(V)

# ---------------------------------------------------------------- PT2 27 Satelliten und ihre Umlaufbahnen
T = Alt('ahs-2021-PT2-2-27', 'satelliten-umlaufbahnen', 'Satelliten und ihre Umlaufbahnen', ['typ 2', 'formel-umformen', 'potenzen', 'kreis', 'trigonometrie'],
        grade=11, diff=3, mins=20)
T.context = ('Ein Satellit bewegt sich auf einer annähernd kreisförmigen Umlaufbahn mit dem Radius $r$ um die Erde. Die Erde wird als Kugel mit dem Radius '
             '$R = 6{,}37 \\cdot 10^6$ m angenommen.')
T.mc('a1', 'AG 2.1', 'Ein Satellit bewegt sich mit $v = [[o.v]]$ m/s. Es gilt $v = \\sqrt{\\frac{G \\cdot M}{r}}$ mit $G = 6{,}67 \\cdot 10^{-11}$ m³/(kg·s²) und '
     '$M = 5{,}97 \\cdot 10^{24}$ kg ($r$ in m). Wie groß ist $r$?', 'Quadrieren und nach $r$ umformen.', '$r = \\frac{G \\cdot M}{v^2} \\approx [[o.rv]]$ m')
T.mc('a2', 'AG 4.1', 'Wie lange (in s) braucht dieser Satellit für einen Umlauf um die Erde?', 'Kreisumfang : Geschwindigkeit.', '$t = \\frac{2 \\pi r}{v} \\approx [[o.tv]]$ s')
T.mc('b1', 'AG 4.1', 'Die Satellitenschüssel einer Forschungsstation zeigt tangential zur Erdoberfläche auf einen anderen Satelliten. Im rechtwinkeligen Dreieck Erdmittelpunkt – '
     'Station – Satellit (rechter Winkel bei der Station) beträgt der Winkel beim Erdmittelpunkt [[o.alT]]°. Wie groß ist der Bahnradius $r$?',
     'Der Erdradius $R$ ist die Ankathete, $r$ die Hypotenuse.', '$\\cos([[o.al]]°) = \\frac{R}{r} \\Rightarrow r \\approx [[o.r2]]$ m')
T.mc('b2', 'AG 4.1', 'Funksignale breiten sich mit $3 \\cdot 10^8$ m/s aus. Wie lange braucht ein Signal von der Station zu diesem Satelliten?',
     'Die Strecke Station – Satellit ist die Gegenkathete.', '$d = r \\cdot \\sin([[o.al]]°) \\approx [[o.dd]]$ m, $t = \\frac{d}{3 \\cdot 10^8} \\approx [[o.ts]]$ s')
GM = 6.67e-11 * 5.97e24
Rr = 6.37e6


def sci(x, p=3):
    e = math.floor(math.log10(abs(x)))
    m = round(x / 10 ** e, p)
    if m >= 10:
        m, e = m / 10, e + 1
    return f'{dm(m)} \\cdot 10^{{{e}}}'


V = []
for v, al in grid([7500, 7000, 6800, 7200, 7700, 6500, 3070, 5500], [81.32, 75.0, 78.5, 70.0, 80.0, 72.5]):
    r = GM / v ** 2
    tu = 2 * math.pi * r / v
    r2 = Rr / math.cos(math.radians(al))
    d = r2 * math.sin(math.radians(al))
    V.append(dict(v=v, rv=sci(r), tv=dm(round(tu)), alT=de(al), al=dm(al), r2=sci(r2), dd=sci(d), ts=dm(round(d / 3e8, 3)),
                  a1A=f'$r \\approx {sci(r)}$ m', a1B=f'$r \\approx {sci(GM / v)}$ m', a1C=f'$r \\approx {sci(math.sqrt(GM) / v)}$ m', a1D=f'$r \\approx {sci(r - Rr)}$ m',
                  a2A=f'rund {th(round(tu))} s', a2B=f'rund {th(round(math.pi * r / v))} s', a2C=f'rund {th(round(2 * math.pi * (r - Rr) / v))} s',
                  a2D=f'rund {th(round(r / v))} s',
                  b1A=f'$r \\approx {sci(r2)}$ m', b1B=f'$r \\approx {sci(Rr * math.cos(math.radians(al)))}$ m', b1C=f'$r \\approx {sci(Rr / math.sin(math.radians(al)))}$ m',
                  b1D=f'$r \\approx {sci(Rr * math.tan(math.radians(al)))}$ m',
                  b2A=f'rund {de(round(d / 3e8, 3))} s', b2B=f'rund {de(round(r2 / 3e8, 3))} s', b2C=f'rund {de(round((r2 - Rr) / 3e8 * 0.9, 3))} s',
                  b2D=f'rund {de(round(d / 3e8 * 2, 3))} s'))
T.write(V)

# ---------------------------------------------------------------- PT2 28 Speichermedien
T = Alt('ahs-2021-PT2-2-28', 'speichermedien', 'Speichermedien', ['typ 2', 'indirekte-proportionalitaet', 'wahrscheinlichkeit', 'binomialverteilung', 'exponentialfunktion'],
        grade=11, diff=3, mins=20)
T.mc('a1', 'FA 1.7', 'Es gilt 1 Megabyte = 1024 Kilobyte und 1 Gigabyte = 1024 Megabyte. Eine Speicherkarte hat [[o.C]] Gigabyte; alle Fotos brauchen gleich viel Speicherplatz. '
     '$N(F)$ ist die größtmögliche Anzahl speicherbarer Fotos, wenn ein Foto $F$ Kilobyte braucht. Welche Funktionsgleichung hat $N$?',
     'Kapazität zuerst in Kilobyte umrechnen.', '$[[o.C]] \\cdot 1024 \\cdot 1024 = [[o.KB]]$ Kilobyte, also $N(F) = \\frac{[[o.KB]]}{F}$')
T.mc('b1', 'WS 2.3', 'Michael speichert alle Fotos auf USB-Stick A und zur Sicherung jeweils genau ein Drittel davon auf B, C und D (jedes Foto auf genau einem davon). '
     'Jeder Stick bleibt unabhängig mit [[o.pp]] % Wahrscheinlichkeit 5 Jahre lang funktionstüchtig. Wie groß ist die Wahrscheinlichkeit, dass nach 5 Jahren jedes Foto noch verfügbar ist?',
     'Fallunterscheidung: A funktioniert – oder A fällt aus und B, C, D funktionieren alle.', '$[[o.p]] + [[o.q]] \\cdot [[o.p]]^3 \\approx [[o.P1]]$')
T.mc('b2', 'WS 3.2', 'Stick A funktioniert nach 5 Jahren nicht mehr. Wie groß ist die Wahrscheinlichkeit, dass mindestens 2 der 3 Sticks B, C und D funktionstüchtig sind?',
     '$P(Y \\geq 2) = P(Y = 2) + P(Y = 3)$ mit $n = 3$.', '$3 \\cdot [[o.p]]^2 \\cdot [[o.q]] + [[o.p]]^3 \\approx [[o.P2]]$')
T.mc('c1', 'FA 5.1', 'Der durchschnittliche Preis einer Film-DVD betrug 2002 [[o.P0T]] € und 2011 [[o.P9T]] €. Er wird modelliert durch $P(t) = a \\cdot b^t + [[o.c]]$ '
     '($t$ in Jahren ab 2002, $P(t)$ in €, $a, b > 0$). Welche Werte haben $a$ und $b$?', '$P(0) = a + [[o.c]]$; dann $P(9)$ einsetzen.',
     '$a = [[o.P0]] - [[o.c]] = [[o.av]]$, $b = \\left(\\frac{[[o.P9]] - [[o.c]]}{[[o.av]]}\\right)^{\\frac{1}{9}} \\approx [[o.bv]]$')
V = []
for C, pp, (P0, P9, cc) in grid([8, 16, 32, 64, 4], [70, 75, 80, 85, 90], [(20.1, 11.1, 11), (19.5, 10.8, 10), (21.4, 12.2, 12), (18.9, 9.6, 9)]):
    p = pp / 100
    a = P0 - cc
    b = ((P9 - cc) / a) ** (1 / 9)
    P1 = p + (1 - p) * p ** 3
    P2 = 3 * p ** 2 * (1 - p) + p ** 3
    KB = C * 1024 * 1024
    V.append(dict(C=C, KB=KB, pp=pp, p=dm(p), q=dm(1 - p), P1=dm(round(P1, 4)), P2=dm(round(P2, 4)),
                  a1A=f'$N(F) = \\frac{{{KB}}}{{F}}$', a1B=f'$N(F) = {KB} \\cdot F$', a1C=f'$N(F) = \\frac{{{C * 1000}}}{{F}}$', a1D=f'$N(F) = \\frac{{F}}{{{KB}}}$',
                  b1A=f'rund {de(round(P1 * 100, 2))} %', b1B=f'rund {de(round(p ** 4 * 100, 2))} %', b1C=f'rund {de(round((p + p ** 3) / 2 * 100, 2))} %',
                  b1D=f'rund {de(round((1 - (1 - p) ** 4) * 100, 2))} %',
                  b2A=f'rund {de(round(P2 * 100, 2))} %', b2B=f'rund {de(round(3 * p ** 2 * (1 - p) * 100, 2))} %', b2C=f'rund {de(round(p ** 2 * 100, 2))} %',
                  b2D=f'rund {de(round((1 - (1 - p) ** 3) * 100, 2))} %',
                  P0T=de(P0), P9T=de(P9), P0=dm(P0), P9=dm(P9), c=cc, av=dm(round(a, 2)), bv=dm(round(b, 4)),
                  c1A=f'$a = {dm(round(a, 2))}$, $b \\approx {dm(round(b, 4))}$', c1B=f'$a = {dm(P0)}$, $b \\approx {dm(round((P9 / P0) ** (1 / 9), 4))}$',
                  c1C=f'$a = {dm(round(a, 2))}$, $b \\approx {dm(round((P9 - cc) / a / 9, 4))}$', c1D=f'$a = {dm(round(a, 2))}$, $b \\approx {dm(round(((P9 - cc) / a) ** (1 / 10), 4))}$'))
T.write(V)

# ---------------------------------------------------------------- PT3 26 Hurrikans (a, b)
T = Alt('ahs-2021-PT3-2-26', 'hurrikans', 'Hurrikans – tropische Wirbelstürme', ['typ 2', 'lineare-funktion', 'exponentialfunktion', 'relativer-anteil', 'mittelwert', 'klassen'],
        grade=11, diff=2, mins=15)
T.context = 'Die Saffir-Simpson-Skala teilt Hurrikans anhand ihrer Windgeschwindigkeit in die Kategorien 1 (schwach) bis 5 (verwüstend) ein.'
T.mc('a1', 'FA 2.1', 'Den Kategorien sind Schadenspotenziale zugeordnet:\n\n| Kategorie | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n| Schadenspotenzial | [[o.sp]] |\n\n'
     'Mit welcher Begründung ist der Zusammenhang weder linear noch exponentiell?', 'Linear: konstante Differenzen. Exponentiell: konstante Quotienten.', '[[o.a1A]]')
T.mc('b1', 'WS 1.3', 'Im [[o.J]]-jährigen Zeitraum von [[o.y0]] bis [[o.y1]] traten [[o.G]] Große Hurrikans (Kategorien 3 bis 5) auf. $\\bar x$ ist das arithmetische Mittel der Anzahl aller '
     'Hurrikans pro Jahr. Mit welcher Formel berechnet man den relativen Anteil $h$ der Großen Hurrikans an allen Hurrikans dieses Zeitraums?',
     'Gesamtzahl aller Hurrikans = Anzahl der Jahre · Mittelwert pro Jahr.', '$h = \\frac{[[o.G]]}{[[o.J]] \\cdot \\bar x}$')
T.mc('b2', 'WS 1.3', 'Anzahl aller Hurrikans pro Jahr in diesem Zeitraum:\n\n| Hurrikans pro Jahr | 0 bis 2 | 3 bis 5 | 6 bis 8 | 9 bis 11 | 12 bis 14 | 15 bis 17 |\n'
     '|---|---|---|---|---|---|---|\n| Anzahl der Jahre | [[o.hf]] |\n\nWelcher Näherungswert für $\\bar x$ ergibt sich mit den Klassenmitten (z. B. 10 für „9 bis 11“)?',
     'Gewichtetes Mittel der Klassenmitten 1, 4, 7, 10, 13, 16.', '$\\bar x \\approx \\frac{[[o.sum]]}{[[o.J]]} \\approx [[o.xv]]$')
SPS = [(1, 10, 50, 250, 500), (1, 8, 40, 200, 450), (2, 12, 60, 240, 480), (1, 6, 45, 220, 400)]
FREQ = [(2, 20, 14, 7, 1, 1), (3, 18, 15, 6, 2, 1), (1, 22, 13, 6, 2, 1), (2, 17, 16, 8, 1, 1), (4, 19, 12, 7, 2, 1)]
V = []
for sp, hf, (y0, G) in grid(SPS, FREQ, [(1972, 110), (1972, 104), (1972, 118), (1972, 97)]):
    J = sum(hf)
    y1 = y0 + J - 1
    s = sum(m * f for m, f in zip((1, 4, 7, 10, 13, 16), hf))
    xv = s / J
    dif = [b - a for a, b in zip(sp, sp[1:])]
    quo = [b / a for a, b in zip(sp, sp[1:])]
    V.append(dict(sp=' | '.join(map(str, sp)), J=J, y0=y0, y1=y1, G=G, hf=' | '.join(map(str, hf)), sum=s, xv=dm(round(xv, 2)),
                  a1A=f'Die Differenzen ({", ".join(map(str, dif[:2]))}, …) sind nicht konstant und die Quotienten ({", ".join(de(round(q, 2)) for q in quo[:2])}, …) auch nicht.',
                  a1B=f'Die Differenzen ({", ".join(map(str, dif[:2]))}, …) sind nicht konstant; daher ist der Zusammenhang weder linear noch exponentiell.',
                  a1C=f'Die Quotienten ({", ".join(de(round(q, 2)) for q in quo[:2])}, …) sind nicht konstant; daher ist der Zusammenhang weder linear noch exponentiell.',
                  a1D='Das Schadenspotenzial wächst schneller als die Kategorie; daher ist der Zusammenhang weder linear noch exponentiell.',
                  b1A=f'$h = \\frac{{{G}}}{{{J} \\cdot \\bar x}}$', b1B=f'$h = \\frac{{{G} \\cdot \\bar x}}{{{J}}}$', b1C=f'$h = \\frac{{{G}}}{{\\bar x}}$',
                  b1D=f'$h = \\frac{{{J} \\cdot \\bar x}}{{{G}}}$',
                  b2A=f'$\\bar x \\approx {dm(round(xv, 2))}$', b2B=f'$\\bar x \\approx {dm(round(J / 6, 2))}$', b2C=f'$\\bar x \\approx {dm(round(sum(hf[i] * (1 + 3 * i - 1) for i in range(6)) / J, 2))}$',
                  b2D=f'$\\bar x \\approx {dm(round(s / 6 / 10, 2))}$'))
T.write(V)

# ---------------------------------------------------------------- PT3 27 Auslastung von Flügen (b)
T = Alt('ahs-2021-PT3-2-27', 'auslastung-von-fluegen', 'Auslastung von Flügen', ['typ 2', 'extremstelle', 'exponentialfunktion', 'technologie'], grade=12, diff=3, mins=12)
T.context = ('Für einen bestimmten Flug eines voll besetzten Flugzeugs gilt für den Treibstoffverbrauch näherungsweise\n\n'
             '$V(s) = 4 + \\left(\\frac{s}{[[o.K]]} - \\frac{1}{4}\\right) \\cdot \\frac{s}{1000} \\cdot e^{-\\frac{s}{[[o.L]]}}$ mit $2000 \\leq s \\leq 10000$\n\n'
             '($s$ … Flugdistanz in km, $V(s)$ … Treibstoffverbrauch in Litern pro Fluggast pro 100 km).')
T.mc('b1', 'AN 3.3', 'Bei welcher Flugdistanz $d$ ist der Treibstoffverbrauch am geringsten?', '$V\'(s) = 0$ mit Technologie lösen und Randwerte vergleichen.',
     'Minimum bei $d \\approx [[o.d]]$ km mit $V(d) \\approx [[o.Vd]]$ L pro Fluggast pro 100 km')
T.mc('b2', 'AN 1.3', 'Wie viel Treibstoff (in L) benötigt das Flugzeug für die Flugdistanz $d$, wenn es mit [[o.n]] Fluggästen voll besetzt ist?',
     'Verbrauch pro Fluggast pro 100 km · Anzahl der 100-km-Abschnitte · Fluggäste.', '$[[o.Vd]] \\cdot \\frac{[[o.d]]}{100} \\cdot [[o.n]] \\approx [[o.tot]]$ L')
V = []
for K, L, n in grid([128000, 120000, 136000, 144000], [4000, 3800, 4200, 4500], [271, 220, 300, 350, 180]):
    Vf = lambda s: 4 + (s / K - 0.25) * s / 1000 * math.exp(-s / L)
    ss = [2000 + i for i in range(0, 8001)]
    d = min(ss, key=Vf)
    if d in (2000, 10000):
        continue
    Vd = Vf(d)
    tot = Vd * d / 100 * n
    V.append(dict(K=K, L=L, n=n, d=d, Vd=dm(round(Vd, 3)), tot=dm(round(tot)),
                  b1A=f'rund {th(int(round(d, -1)))} km', b1B=f'rund {th(int(round(L, -1)))} km', b1C='rund 10.000 km', b1D=f'rund {th(int(round(d / 2, -1)))} km',
                  b2A=f'rund {th(int(round(tot, -2)))} L', b2B=f'rund {th(int(round(Vd * d * n, -2)))} L', b2C=f'rund {th(int(round(Vd * d / 100, -1)))} L',
                  b2D=f'rund {th(int(round(Vd * n * 100, -2)))} L'))
T.write(V)

# ---------------------------------------------------------------- PT3 28 Atemstromstärke (a2, b)
T = Alt('ahs-2021-PT3-2-28', 'atemstromstaerke', 'Atemstromstärke', ['typ 2', 'winkelfunktion', 'integral', 'stammfunktion', 'interpretation'], grade=12, diff=3, mins=15)
T.context = ('Die Atemstromstärke (pro Zeiteinheit ein- bzw. ausgeatmete Luftmenge) von Mathias wird modellhaft beschrieben durch $f(t) = [[o.A]] \\cdot \\sin([[o.k]] \\cdot t)$ '
             '($t$ in s, $f(t)$ in L/s). Ein Atemzyklus besteht aus einer vollständigen Einatmungsphase ($f > 0$) und einer vollständigen Ausatmungsphase ($f < 0$); '
             'die Beobachtung beginnt bei $t = 0$.')
T.mc('a2', 'AN 3.3', 'Zu welchem Zeitpunkt $t_2 > 0$ ist das Luftvolumen in der Lunge erstmals nach Beginn des Atemzyklus minimal?',
     'Das Volumen nimmt ab, solange $f < 0$ ist – also bis zum Ende der Ausatmungsphase.', '$t_2 = \\frac{2\\pi}{[[o.k]]} \\approx [[o.t2]]$ s')
T.mc('b1', 'AN 4.3', 'Zu Beginn einer Einatmungsphase befinden sich [[o.V0T]] L Luft in der Lunge. Was gibt $\\int_0^{[[o.tb]]} f(t)\\,\\mathrm{d}t + [[o.V0]] \\approx [[o.Vb]]$ an?',
     'Das Integral der Atemstromstärke ist die Änderung des Luftvolumens.', 'Nach [[o.tbT]] s befinden sich rund [[o.VbT]] L Luft in der Lunge.')
T.mc('b2', 'AN 4.2', '$V(t)$ ist das Volumen der eingeatmeten Luft während einer Einatmungsphase ($V(0) = 0$, $t$ in s, $V(t)$ in L). Welche Funktionsgleichung hat $V$?',
     'Stammfunktion von $f$ mit $V(0) = 0$.', '$V(t) = -[[o.Ak]] \\cdot \\cos([[o.k]] \\cdot t) + [[o.Ak]]$')
V = []
for A, k, V0, tb in grid([0.4, 0.5, 0.6, 0.45], [1.25, 1.0, 1.5, 0.8], [3.0, 3.5, 4.0], [1.0, 1.5, 2.0, 2.5]):
    if tb >= math.pi / k:
        continue
    Ak = A / k
    Vb = V0 + Ak * (1 - math.cos(k * tb))
    V.append(dict(A=dm(A), k=dm(k), t2=dm(round(2 * math.pi / k, 2)), V0=dm(V0), V0T=de(V0), tb=dm(tb), tbT=de(tb), Vb=dm(round(Vb, 2)), VbT=de(round(Vb, 2)), Ak=dm(round(Ak, 3)),
                  a2A=f'$t_2 \\approx {dm(round(2 * math.pi / k, 2))}$ s', a2B=f'$t_2 \\approx {dm(round(math.pi / k, 2))}$ s', a2C=f'$t_2 \\approx {dm(round(1.5 * math.pi / k, 2))}$ s',
                  a2D=f'$t_2 \\approx {dm(round(0.5 * math.pi / k, 2))}$ s',
                  b1A=f'Nach {de(tb)} s befinden sich rund {de(round(Vb, 2))} L Luft in der Lunge.', b1B=f'In den ersten {de(tb)} s werden rund {de(round(Vb, 2))} L Luft eingeatmet.',
                  b1C=f'Nach {de(tb)} s beträgt die Atemstromstärke rund {de(round(Vb, 2))} L/s.', b1D=f'Im Mittel werden pro Sekunde rund {de(round(Vb, 2))} L Luft eingeatmet.',
                  b2A=f'$V(t) = -{dm(round(Ak, 3))} \\cdot \\cos({dm(k)} \\cdot t) + {dm(round(Ak, 3))}$', b2B=f'$V(t) = -{dm(round(A * k, 3))} \\cdot \\cos({dm(k)} \\cdot t) + {dm(round(A * k, 3))}$',
                  b2C=f'$V(t) = {dm(round(Ak, 3))} \\cdot \\cos({dm(k)} \\cdot t) - {dm(round(Ak, 3))}$', b2D=f'$V(t) = -{dm(round(Ak, 3))} \\cdot \\cos({dm(k)} \\cdot t)$'))
T.write(V)
