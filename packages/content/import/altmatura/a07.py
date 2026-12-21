"""Altmatura AHS 2023 (Haupttermin, Herbst, Winter) – Teil 2.
Aufgaben, von denen nach Abzug der SRDP-Dubletten und grafikgebundenen Teile höchstens eine kurze Teilaufgabe übrig bleibt,
werden als im-srdp-pool markiert (die fehlende Teilaufgabe steht in der Notiz)."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip

R = random.Random(2307)
GT = 'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht.'


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


P = 'im-srdp-pool'
skip('ahs-2023-PT1-2-25', P, 'Schwimmbecken: b, c als SRDP-Aufgaben; nur a1 (Lückentext Funktionstypen) übrig')
skip('ahs-2023-PT1-2-28', P, 'Flugreisen (Fluggäste): a als srdp-bhs-a-flugreisen-parameter-abweichung, c grafikgebunden; nur b1 übrig')
skip('ahs-2023-PT2-2-25', P, 'Triathlon: a, b, d als SRDP-Aufgaben; nur c1 (Durchschnittsgeschwindigkeit) übrig')
skip('ahs-2023-PT2-2-27', P, 'Bienenhaltung: b, c als SRDP-Aufgaben; nur a1 (Interpretation Quotient) übrig')
skip('ahs-2023-PT3-2-25', P, 'Flugreisen (Parkgebühren): a, b als SRDP-Aufgaben; nur c1 (Lückentext Binomial) übrig')
skip('ahs-2023-PT3-2-27', P, 'Hunde in Österreich: c als srdp-bhs-a-labrador-masse-linear-und-beschraenkt, a und b grafikgebunden')
skip('ahs-2023-PT3-2-28', P, 'Wachstum von Tierpopulationen: a, b1, b3 als SRDP-Aufgaben; nur b2 (Interpretation) übrig')

# ---------------------------------------------------------------- PT1 26 Fitnessuhren
T = Alt('ahs-2023-PT1-2-26', 'fitnessuhren', 'Fitnessuhren', ['typ 2', 'steigung', 'trigonometrie', 'binomialverteilung', 'histogramm', 'median'],
        grade=11, diff=3, mins=20)
T.mc('a1', 'AG 4.1', 'Eine [[o.LT]] km lange Bergtour führt geradlinig mit konstanter Steigung vom Start auf [[o.h1T]] m Seehöhe zu einem Gipfelhaus auf [[o.h2T]] m Seehöhe. '
     'Der Weg weist eine Steigung von $a$ % auf. Wie groß ist $a$?',
     'Die Weglänge ist die Hypotenuse; Steigung = Höhenunterschied : waagrechte Entfernung.',
     'Höhenunterschied [[o.dhT]] m, waagrechte Entfernung $\\sqrt{[[o.L]]^2 - [[o.dh]]^2} \\approx [[o.x]]$ m, also $a \\approx [[o.av]]$')
T.gap('b1', 'WS 3.2', 'Eine Person besitzt mit Wahrscheinlichkeit $p$ eine Fitnessuhr Sporty. Die binomialverteilte Zufallsvariable $X$ gibt an, wie viele von [[o.n]] zufällig '
      f'ausgewählten Personen eine solche Uhr besitzen.\n\n{GT} Die Wahrscheinlichkeit, dass niemand der [[o.n]] Befragten eine Fitnessuhr Sporty besitzt, beträgt **(1)**; '
      'mit **(2)** wird die Wahrscheinlichkeit berechnet, dass mindestens 2 Befragte eine besitzen.',
      'Gegenereignis von „mindestens 2“ ist „0 oder 1“.', '$P(X = 0) = (1-p)^{[[o.n]]}$; $P(X \\geq 2) = 1 - P(X = 0) - P(X = 1)$.')
T.mc('c1', 'WS 1.1', 'Bei [[o.N]] Personen wird die prozentuelle Abweichung des tatsächlichen Kalorienverbrauchs vom Messwert der Fitnessuhr untersucht:\n\n'
     '| Abweichung in % | [0; 20) | [20; 30) | [30; 50] |\n|---|---|---|---|\n| absolute Häufigkeit | [[o.f1]] | [[o.f2]] | [[o.f3]] |\n\n'
     'In einem Histogramm sollen die relativen Häufigkeiten als Flächeninhalte von Rechtecken dargestellt werden. Welche Rechteckshöhen ergeben sich?',
     'Höhe = relative Häufigkeit : Klassenbreite (die Klassen sind verschieden breit).',
     '$\\frac{[[o.f1]]}{[[o.N]] \\cdot 20}$, $\\frac{[[o.f2]]}{[[o.N]] \\cdot 10}$, $\\frac{[[o.f3]]}{[[o.N]] \\cdot 20}$ – also [[o.c1A]]')
T.mc('c2', 'WS 1.3', 'Warum muss der Median der Datenliste, die der Tabelle zugrunde liegt, im Intervall $[20; 30)$ liegen?',
     'Der Median teilt die geordnete Liste in zwei gleich große Hälften.', '[[o.c2A]]')
V = []
for (L, h1, h2), n, (f1, f2, f3) in grid([(3.1, 680, 1820), (2.4, 950, 1720), (4.2, 1100, 2350), (3.6, 820, 1990), (2.8, 1240, 2060)], [120, 160, 200, 250],
                                         [(24, 30, 6), (18, 27, 5), (30, 36, 14), (21, 33, 6), (36, 42, 12), (27, 24, 9)]):
    dh = h2 - h1
    Lm = round(L * 1000)
    x = math.sqrt(Lm ** 2 - dh ** 2)
    a = dh / x * 100
    N = f1 + f2 + f3
    if not (f1 < N / 2 < f1 + f2):
        continue
    hs = lambda w1, w2, w3: '; '.join(dm(round(v, 4)) for v in (f1 / N / w1, f2 / N / w2, f3 / N / w3))
    V.append(dict(L=Lm, LT=de(L), h1T=th(h1), h2T=th(h2), dh=dh, dhT=th(dh), x=dm(round(x, 1)), av=dm(round(a, 2)),
                  a1A=f'$a \\approx {dm(round(a, 2))}$', a1B=f'$a \\approx {dm(round(dh / Lm * 100, 2))}$',
                  a1C=f'$a \\approx {dm(round(math.degrees(math.atan(dh / x)), 2))}$', a1D=f'$a \\approx {dm(round(x / Lm * 100, 2))}$',
                  n=n, b1g1a=f'$(1-p)^{{{n}}}$', b1g1b=f'$p^{{{n}}}$', b1g1c='$1 - p$',
                  b1g2a=f'$1 - \\left[\\binom{{{n}}}{{0}} \\cdot (1-p)^{{{n}}} + \\binom{{{n}}}{{1}} \\cdot p \\cdot (1-p)^{{{n - 1}}}\\right]$',
                  b1g2b=f'$\\binom{{{n}}}{{0}} \\cdot (1-p)^{{{n}}} + \\binom{{{n}}}{{1}} \\cdot p \\cdot (1-p)^{{{n - 1}}}$',
                  b1g2c=f'$\\binom{{{n}}}{{2}} \\cdot p^2 \\cdot (1-p)^{{{n - 2}}}$',
                  N=N, f1=f1, f2=f2, f3=f3,
                  c1A=f'${hs(20, 10, 20)}$', c1B=f'${hs(1, 1, 1)}$', c1C=f'${hs(10, 20, 10)}$', c1D=f'${hs(20, 20, 20)}$',
                  c2A=f'Unter 20 % liegen nur {f1} der {N} Werte (weniger als die Hälfte), unter 30 % liegen aber {f1 + f2} Werte (mehr als die Hälfte).',
                  c2B='Die Klasse $[20; 30)$ ist die schmalste Klasse.', c2C='Der Median ist immer die Mitte der mittleren Klasse.',
                  c2D='Die Klasse $[20; 30)$ liegt in der Mitte des gesamten Bereichs $[0; 50]$.'))
T.write(V)

# ---------------------------------------------------------------- PT1 27 Sauerstoffverbrauch von Säugetieren (a, c)
T = Alt('ahs-2023-PT1-2-27', 'sauerstoffverbrauch-saeugetiere', 'Sauerstoffverbrauch von Säugetieren', ['typ 2', 'potenzfunktion', 'prozent', 'integral', 'lineare-funktion'],
        grade=12, diff=3, mins=18)
T.mc('a1', 'FA 3.2', 'Für ein ruhendes Säugetier gilt annähernd $S(m) = a \\cdot m^{0{,}75}$ ($m$ … Körpermasse in kg, $S(m)$ … Sauerstoffverbrauch in L/h, $a > 0$). '
     'Ein Hund ist [[o.rT]]-mal so schwer wie eine Katze. Um wie viel Prozent ist der Sauerstoffverbrauch des Hundes höher als der der Katze?',
     '$\\frac{S(r \\cdot m)}{S(m)}$ bilden – $a$ und $m$ kürzen sich weg.', '$\\frac{S([[o.r]] m)}{S(m)} = [[o.r]]^{0{,}75} \\approx [[o.q]]$, also um rund [[o.a1A]] höher')
T.context = ''
T.mc('c1', 'AN 4.3', 'Bei einem sich bewegenden Säugetier wird die momentane Änderungsrate des Sauerstoffverbrauchs durch die lineare Funktion $u\\colon [0; t_1] \\to \\mathbb{R}$ '
     'beschrieben ($t$ in min, $u(t)$ in L/min) mit $u(0) = d > 0$ und $u(t_1) > d$. Welche Formel gilt für $\\int_0^{t_1} u(t)\\,\\mathrm{d}t$?',
     'Die Fläche unter dem Graphen ist ein Trapez.', 'Trapez mit den parallelen Seiten $d$ und $u(t_1)$ und der Höhe $t_1$: $\\frac{(d + u(t_1)) \\cdot t_1}{2}$')
T.mc('c2', 'AN 4.3', 'Was gibt $\\int_0^{t_1} u(t)\\,\\mathrm{d}t$ im Sachzusammenhang an?', 'Integral einer Änderungsrate = Gesamtänderung.',
     'Den Sauerstoffverbrauch (in L) im Zeitintervall $[0; t_1]$.')
T.mc('c3', 'AN 4.3', 'Es gilt $t_1 = [[o.t1]]$, $d = [[o.d]]$ und $u(t_1) = [[o.u1]]$. Wie groß ist $\\int_0^{t_1} u(t)\\,\\mathrm{d}t$?', 'Trapezformel verwenden.',
     '$\\frac{([[o.d]] + [[o.u1]]) \\cdot [[o.t1]]}{2} = [[o.Iv]]$')
V = []
for r, t1, d, u1 in grid([1.5, 2, 2.5, 3, 4, 5, 6], [5, 8, 10, 12, 15], [0.3, 0.4, 0.5, 0.6], [1.2, 1.5, 1.8, 2.4]):
    q = r ** 0.75
    I = (d + u1) * t1 / 2
    V.append(dict(r=dm(r), rT=de(r), q=dm(round(q, 4)),
                  a1A=f'{de(round((q - 1) * 100, 1))} %', a1B=f'{de(round((r - 1) * 75, 1))} %', a1C=f'{de(round((r ** 0.25 - 1) * 100, 1))} %',
                  a1D=f'{de(round(q * 100, 1))} %',
                  c1A='$\\frac{(d + u(t_1)) \\cdot t_1}{2}$', c1B='$(u(t_1) - d) \\cdot t_1$', c1C='$\\frac{u(t_1) - d}{t_1}$', c1D='$\\frac{u(t_1) \\cdot t_1}{2}$',
                  c2A='den Sauerstoffverbrauch (in L) im Zeitintervall $[0; t_1]$', c2B='den Sauerstoffverbrauch (in L/min) zum Zeitpunkt $t_1$',
                  c2C='die mittlere Änderung des Sauerstoffverbrauchs (in L/min²) in $[0; t_1]$', c2D='die Zunahme der Änderungsrate (in L/min) von $0$ bis $t_1$',
                  t1=t1, d=dm(d), u1=dm(u1), Iv=dm(round(I, 2)),
                  c3A=f'{de(round(I, 2))} L', c3B=f'{de(round(u1 * t1, 2))} L', c3C=f'{de(round((u1 - d) * t1 / 2, 2))} L', c3D=f'{de(round((u1 - d) / t1, 3))} L'))
T.write(V)

# ---------------------------------------------------------------- PT2 28 Teich (a, b)
T = Alt('ahs-2023-PT2-2-28', 'teich', 'Teich', ['typ 2', 'indirekte-proportionalitaet', 'arbeitsaufgabe', 'integral', 'aenderungsrate'], grade=12, diff=3, mins=15)
T.context = 'In einem künstlich angelegten Teich befinden sich [[o.V]] m³ Wasser.'
T.mc('a1', 'AG 2.1', 'Der Teich kann über zwei Abflüsse vollständig entleert werden. Mit nur dem einen Abfluss dauert die Entleerung [[o.T1]] h, mit nur dem anderen [[o.T2]] h '
     '(jeweils konstante Abflussgeschwindigkeit). Wie lange dauert die Entleerung, wenn beide Abflüsse gleichzeitig geöffnet sind?',
     'Die Abflussgeschwindigkeiten (Teich pro Stunde) addieren sich.', '$\\frac{1}{T} = \\frac{1}{[[o.T1]]} + \\frac{1}{[[o.T2]]} \\Rightarrow T = [[o.Tv]]$ h')
T.mc('b1', 'FA 1.7', 'Der leere Teich wird wieder mit [[o.V]] m³ Wasser befüllt. $d(z)$ ist die Fülldauer (in h) bei der konstanten Zuflussgeschwindigkeit $z$ (in m³/h). '
     'Welche Funktionsgleichung hat $d$?', 'Volumen = Zuflussgeschwindigkeit · Zeit.', '$z \\cdot d(z) = [[o.V]] \\Rightarrow d(z) = \\frac{[[o.V]]}{z}$')
T.mc('b2', 'AN 4.3', 'Bei der Zuflussgeschwindigkeit $z = [[o.z]]$ m³/h gilt für die momentane Änderungsrate der Höhe $h(t)$ der Wasseroberfläche (über dem tiefsten Punkt) '
     '$h\'(t) = \\frac{[[o.c]]}{\\sqrt{t}}$ ($t > 0$ in h, $h(t)$ in m). Um wie viele Meter steigt die Wasseroberfläche in den letzten [[o.L]] h der Befüllung?',
     'Zuerst die Fülldauer $d([[o.z]])$ bestimmen, dann $h\'$ über die letzten [[o.L]] h integrieren.',
     'Fülldauer $\\frac{[[o.V]]}{[[o.z]]} = [[o.Tf]]$ h; $\\int_{[[o.Ta]]}^{[[o.Tf]]} \\frac{[[o.c]]}{\\sqrt{t}}\\,\\mathrm{d}t = 2 \\cdot [[o.c]] \\cdot (\\sqrt{[[o.Tf]]} - \\sqrt{[[o.Ta]]}) \\approx [[o.Hv]]$ m')
V = []
for V0, (T1, T2), z, c, L in grid([96, 108, 129, 150, 168], [(10, 6), (12, 4), (8, 6), (15, 10), (9, 6), (12, 8)], [4, 6, 8], [0.12, 0.14, 0.16, 0.18], [5, 8, 10]):
    Tt = 1 / (1 / T1 + 1 / T2)
    Tf = V0 / z
    if Tf <= L + 1:
        continue
    Ta = Tf - L
    H = 2 * c * (math.sqrt(Tf) - math.sqrt(Ta))
    V.append(dict(V=V0, T1=T1, T2=T2, Tv=dm(round(Tt, 2)), z=z, c=dm(c), L=L, Tf=dm(round(Tf, 2)), Ta=dm(round(Ta, 2)), Hv=dm(round(H, 3)),
                  a1A=f'{de(round(Tt, 2))} h', a1B=f'{de((T1 + T2) / 2)} h', a1C=f'{T1 - T2} h' if T1 - T2 != Tt else f'{T1 + T2} h', a1D=f'{T1 + T2} h' if T1 - T2 != Tt else f'{T2 / 2} h',
                  b1A=f'$d(z) = \\frac{{{V0}}}{{z}}$', b1B=f'$d(z) = {V0} \\cdot z$', b1C=f'$d(z) = \\frac{{z}}{{{V0}}}$', b1D=f'$d(z) = {V0} - z$',
                  b2A=f'rund {de(round(H, 3))} m', b2B=f'rund {de(round(2 * c * math.sqrt(Tf), 3))} m', b2C=f'rund {de(round(c * (math.sqrt(Tf) - math.sqrt(Ta)), 3))} m',
                  b2D=f'rund {de(round(2 * c * math.sqrt(L), 3))} m'))
T.write(V)
