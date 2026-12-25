"""Altmatura AHS Teil 1: Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen.
BHS-Teil-A-Aufgaben sind für AHS nicht sichtbar (school-types.py), daher hier eigene AHS-Fassungen.
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2
from t1lib import frac, col, poly

seed(29001)
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))

# ---------------------------------------------------------------- 2024-PT1-07 Beschleunigung
T = Alt('ahs-2024-PT1-1-07', 'konstante-beschleunigung-bis-stillstand-graphen', 'Beschleunigung', ['typ 1', 'bewegung', 'beschleunigung', 'geschwindigkeit'], grade=11, diff=2)
T.mc2('a1', 'AN 3.2', 'Ein Körper bewegt sich im Zeitintervall $\\lbrack 0; [[o.T]] \\rbrack$ geradlinig mit einer konstanten Beschleunigung und kommt zum Zeitpunkt $t = [[o.T]]$ zum Stillstand. Für die Beschleunigung gilt: $a(t) = [[o.a]]$\n\n'
      '$t$ … Zeit in s, $a(t)$ … Beschleunigung in m/s², $v(t)$ … Geschwindigkeit in m/s, $s(t)$ … zurückgelegter Weg in m (mit $s(0) = 0$)\n\nKreuzen Sie die beiden Beschreibungen an, die die Bewegung des Körpers richtig darstellen.',
      'Aus $v(t) = v_0 + a \\cdot t$ und $v([[o.T]]) = 0$ folgt $v_0$. Der Weg ist eine Stammfunktion von $v$.', '$v(t) = [[o.v0]] - [[o.ab]] \\cdot t$; zutreffend: [[o.a1R1]] und [[o.a1R2]]')
V = []
for a, T_ in grid([Fr(-2, 5), Fr(-1, 2), Fr(-4, 5), -1, Fr(-3, 5), Fr(-6, 5), -2], [5, 4, 3, 6, 2]):
    v0 = -a * T_
    sT = v0 * T_ / 2
    if v0.denominator not in (1, 2, 5, 10) or v0 == 1:
        continue
    tr = [f'Der Graph von $a$ ist eine waagrechte Strecke auf der Höhe ${num(a)}$.', f'Der Graph von $v$ ist eine fallende Strecke von $(0 \\mid {num(v0)})$ nach $({T_} \\mid 0)$.',
          f'Der Graph von $s$ ist ein steigender, negativ gekrümmter Parabelbogen von $(0 \\mid 0)$ nach $({T_} \\mid {num(sT)})$.']
    fa = [f'Der Graph von $a$ ist eine waagrechte Strecke auf der Höhe ${num(-a)}$.', f'Der Graph von $v$ ist eine steigende Strecke von $(0 \\mid 0)$ nach $({T_} \\mid {num(v0)})$.',
          f'Der Graph von $s$ ist eine steigende Strecke von $(0 \\mid 0)$ nach $({T_} \\mid {num(v0 * T_)})$.', f'Der Graph von $v$ ist eine waagrechte Strecke auf der Höhe ${num(v0)}$.',
          f'Der Graph von $a$ ist eine fallende Strecke von $(0 \\mid 0)$ nach $({T_} \\mid {num(a * T_)})$.']
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=4):
        V.append(dict(T=T_, a=num(a), ab=num(-a), v0=num(v0), a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 2024-PT1-08 Rennrad
T = Alt('ahs-2024-PT1-1-08', 'rennrad-lineare-funktion-aus-tabelle', 'Rennrad', ['typ 1', 'lineare-funktion', 'funktionsgleichung', 'tabelle'], grade=9, diff=1)
T.mc('a1', 'FA 2.2', 'Im Handbuch zu einem Rennrad sind folgende Werte angegeben:\n\n| Kurbelumdrehungen pro Minute | Geschwindigkeit in km/h |\n|---|---|\n| $[[o.x1]]$ | $[[o.v1]]$ |\n| $[[o.x2]]$ | $[[o.v2]]$ |\n\n'
     'Die Geschwindigkeit in Abhängigkeit von der Anzahl der Kurbelumdrehungen pro Minute kann durch die lineare Funktion $v$ modelliert werden ($x$ … Kurbelumdrehungen pro Minute, $v(x)$ … Geschwindigkeit in km/h).\n\nKreuzen Sie die zutreffende Funktionsgleichung an.',
     'Steigung $k = \\frac{v_2 - v_1}{x_2 - x_1}$, danach $d$ durch Einsetzen eines Punktes.', '$k = \\frac{[[o.v2]] - [[o.v1]]}{[[o.x2]] - [[o.x1]]} = [[o.k]]$, $d = [[o.d]]$, also [[o.a1A]]')
lin = lambda k, d: f'$v(x) = {num(k)} \\cdot x' + (f' + {num(d)}$' if d > 0 else (f' - {num(-d)}$' if d < 0 else '$'))
V = []
for k, d, (x1, x2) in grid([Fr(12, 25), Fr(2, 5), Fr(1, 2), Fr(11, 25), Fr(13, 25), Fr(9, 20)], [0, 0, 2, Fr(3, 2), -1], [(60, 85), (60, 80), (70, 90), (50, 75), (65, 95)]):
    v1, v2 = k * x1 + d, k * x2 + d
    if v1.denominator not in (1, 2, 5, 10) or v2.denominator not in (1, 2, 5, 10):
        continue
    ops = [lin(k, d), lin(1 / k, 0) if d == 0 else lin(k, 0), lin(k, v1), lin(Fr(v2 - v1), d) if v2 - v1 != k else lin(k + 1, d)]
    if len(set(ops)) < 4 or Fr(1 / k).denominator > 100:
        continue
    V.append(dict(x1=x1, x2=x2, v1=num(v1), v2=num(v2), k=num(k), d=num(d), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 2024-PT1-14 Bewegung eines Radfahrers
T = Alt('ahs-2024-PT1-1-14', 'weg-zeit-ausdruecke-geschwindigkeit-beschleunigung', 'Bewegung eines Radfahrers', ['typ 1', 'differenzenquotient', 'geschwindigkeit', 'beschleunigung'], grade=11, diff=2)
T.gap('a1', 'AN 1.3', 'Die Polynomfunktion $s$ beschreibt näherungsweise den zurückgelegten Weg eines [[o.wer]] in Abhängigkeit von der Zeit $t$ ($t$ in h, $s(t)$ in km).\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Der Ausdruck $[[o.e1]]$ beschreibt **(1)** und der Ausdruck $[[o.e2]]$ beschreibt **(2)**.',
      '$s\'$ ist die Geschwindigkeit, $s\'\'$ die Beschleunigung. Ein Differenzenquotient liefert einen Mittelwert, ein Grenzwert bzw. eine Ableitung einen Momentanwert.', 'Der erste Ausdruck beschreibt [[o.a1g1a]], der zweite [[o.a1g2a]].')
EXP = [('\\lim\\limits_{t \\to T} \\frac{s\'(t) - s\'(T)}{t - T}', 'die momentane Beschleunigung zum Zeitpunkt $t = T$', ['die momentane Geschwindigkeit zum Zeitpunkt $t = T$', 'den bis zum Zeitpunkt $t = T$ zurückgelegten Weg']),
       ('\\lim\\limits_{t \\to T} \\frac{s(t) - s(T)}{t - T}', 'die momentane Geschwindigkeit zum Zeitpunkt $t = T$', ['die momentane Beschleunigung zum Zeitpunkt $t = T$', 'den bis zum Zeitpunkt $t = T$ zurückgelegten Weg']),
       ('s\'\'(T)', 'die momentane Beschleunigung zum Zeitpunkt $t = T$', ['die momentane Geschwindigkeit zum Zeitpunkt $t = T$', 'die mittlere Beschleunigung im Zeitintervall $\\lbrack 0; T \\rbrack$']),
       ('\\frac{s(t_2) - s(t_1)}{t_2 - t_1}', 'die mittlere Geschwindigkeit im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$', ['die mittlere Beschleunigung im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$', 'den im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$ zurückgelegten Weg']),
       ('\\frac{s\'(t_2) - s\'(t_1)}{t_2 - t_1}', 'die mittlere Beschleunigung im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$', ['die mittlere Geschwindigkeit im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$', 'die momentane Beschleunigung zum Zeitpunkt $t_2$']),
       ('s(t_2) - s(t_1)', 'den im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$ zurückgelegten Weg', ['die mittlere Geschwindigkeit im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$', 'die Geschwindigkeitsänderung im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$']),
       ('s\'(t_2) - s\'(t_1)', 'die Geschwindigkeitsänderung im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$', ['den im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$ zurückgelegten Weg', 'die mittlere Beschleunigung im Zeitintervall $\\lbrack t_1; t_2 \\rbrack$'])]
V = []
for (i, j), T0, wer in grid([(i, j) for i in range(3) for j in range(3, 7)], [2, 1, 3], ['Radfahrers', 'Läufers', 'Autos']):
    e1, c1, w1 = EXP[i]
    e2, c2, w2 = EXP[j]
    sub = lambda x: x.replace('T', str(T0)).replace('\\lbrack 0; ' + str(T0), '\\lbrack 0; ' + str(T0))
    V.append(dict(wer=wer, e1=sub(e1), e2=e2, a1g1a=sub(c1), a1g1b=sub(w1[0]), a1g1c=sub(w1[1]), a1g2a=c2, a1g2b=w2[0], a1g2c=w2[1]))
T.write(V)

# ---------------------------------------------------------------- 2024-PT1-15 Fallschirmsprung
T = Alt('ahs-2024-PT1-1-15', 'fallschirmsprung-zeitpunkt-bestimmter-beschleunigung', 'Fallschirmsprung', ['typ 1', 'ableitung', 'beschleunigung', 'exponentialfunktion'], grade=11, diff=3)
T.mc('a1', 'AN 1.3', 'Die Geschwindigkeit einer Fallschirmspringerin lässt sich im Intervall $\\lbrack 0; 14 \\rbrack$ durch die Funktion $v$ mit $v(t) = [[o.c]] \\cdot (1 - e^{-[[o.k]] \\cdot t})$ modellieren ($t$ in s, $v(t)$ in m/s).\n\n'
     'Kreuzen Sie den Zeitpunkt $t_1$ an, zu dem die Beschleunigung der Fallschirmspringerin $[[o.a]]$ m/s² beträgt.', 'Die Beschleunigung ist $v\'(t) = [[o.c]] \\cdot [[o.k]] \\cdot e^{-[[o.k]] \\cdot t}$. Setzen Sie $v\'(t_1) = [[o.a]]$.',
     '$[[o.ck]] \\cdot e^{-[[o.k]] \\cdot t_1} = [[o.a]]$ ergibt $t_1 = \\frac{\\ln([[o.ck]] / [[o.a]])}{[[o.k]]} \\approx [[o.t1]]$ s, also [[o.a1A]]')
V = []
for c, k, a in grid([50, 45, 55, 60, 40], [Fr(1, 5), Fr(1, 4), Fr(3, 10), Fr(1, 10)], [5, 4, 3, 6, 2]):
    ck = c * k
    if ck <= a:
        continue
    t1 = math.log(float(ck) / a) / float(k)
    w1 = math.log(float(c) / a) / float(k)  # ohne Faktor k
    w2 = -math.log(1 - a / c) / float(k)  # v(t) = a gesetzt
    w3 = math.log(float(ck) / a) * float(k)
    ops = [round(t1, 2), round(w1, 2), round(w2, 2), round(w3, 2)]
    if len(set(ops)) < 4 or t1 > 14:
        continue
    V.append(dict(c=c, k=num(k), a=a, ck=num(ck), t1=dm(ops[0]), a1A=f'$t_1 \\approx {dm(ops[0])}$ s', a1B=f'$t_1 \\approx {dm(ops[1])}$ s', a1C=f'$t_1 \\approx {dm(ops[2])}$ s', a1D=f'$t_1 \\approx {dm(ops[3])}$ s'))
T.write(V)

# ---------------------------------------------------------------- 2025-PT1-14 Geschwindigkeit und Beschleunigung
T = Alt('ahs-2025-PT1-1-14', 'beschleunigung-geschwindigkeit-verlauf-zuordnen', 'Geschwindigkeit und Beschleunigung', ['typ 1', 'beschleunigung', 'geschwindigkeit', 'stammfunktion'], grade=11, diff=2)
T.match('a1', 'AN 3.2', 'Gegeben sind vier Beschreibungen von Beschleunigungsfunktionen $a$ in Abhängigkeit von der Zeit $t$ (jeweils im gleichen Zeitraum, $t \\geq 0$, mit $k > 0$).\n\n'
        'Ordnen Sie den vier Beschleunigungsfunktionen jeweils den zugehörigen Verlauf der Geschwindigkeitsfunktion $v$ aus A bis F zu.', '$v$ ist eine Stammfunktion von $a$: das Vorzeichen von $a$ bestimmt, ob $v$ steigt oder fällt, die Änderung von $a$ die Krümmung von $v$.', '[[o.sol]]')
PAIRS = [('$a(t) = 0$', 'Der Graph von $v$ ist eine waagrechte Gerade.'), ('$a(t) = k$', 'Der Graph von $v$ ist eine steigende Gerade.'), ('$a(t) = -k$', 'Der Graph von $v$ ist eine fallende Gerade.'),
         ('$a(t) = k \\cdot t$', 'Der Graph von $v$ steigt und ist positiv gekrümmt (linksgekrümmt).'), ('$a(t) = -k \\cdot t$', 'Der Graph von $v$ fällt und ist negativ gekrümmt (rechtsgekrümmt).'),
         ('$a(t) = k - k \\cdot t$ für $0 \\leq t \\leq 2$', 'Der Graph von $v$ ist ein nach unten offener Parabelbogen mit Hochpunkt bei $t = 1$.'),
         ('$a(t) = k \\cdot t - k$ für $0 \\leq t \\leq 2$', 'Der Graph von $v$ ist ein nach oben offener Parabelbogen mit Tiefpunkt bei $t = 1$.')]
V = []
for combo in itertools.permutations(range(len(PAIRS)), 6):
    if combo[4] > combo[5]:
        continue
    d = dict(sol='; '.join(f'{PAIRS[i][0]}: {PAIRS[i][1].rstrip(".")}' for i in combo[:4]))
    for n, i in enumerate(combo[:4], 1):
        d[f'a1l{n}'], d[f'a1r{n}'] = PAIRS[i]
    d['a1r5'], d['a1r6'] = PAIRS[combo[4]][1], PAIRS[combo[5]][1]
    V.append(d)
R.shuffle(V)
T.write(V[:300])

# ---------------------------------------------------------------- 2025-PT1-18 Beschleunigungsphase
T = Alt('ahs-2025-PT1-1-18', 'beschleunigungsphase-geschwindigkeit-integral', 'Beschleunigungsphase', ['typ 1', 'integral', 'beschleunigung', 'geschwindigkeit'], grade=12, diff=3)
T.mc('a1', 'AN 4.3', 'Ein fahrendes Auto hat zum Zeitpunkt $t = 0$ eine Geschwindigkeit von $[[o.v0]]$ m/s. Für die Beschleunigung $a$ des Autos zum Zeitpunkt $t$ gilt: $a(t) = [[o.a]]$ ($t$ in s, $a(t)$ in m/s²).\n\n'
     'Kreuzen Sie die Geschwindigkeit des Autos zum Zeitpunkt $t = [[o.T]]$ s an.', '$v([[o.T]]) = v(0) + \\int_0^{[[o.T]]} a(t)\\,\\mathrm{d}t$', '$v([[o.T]]) = [[o.v0]] + [[o.I]] = [[o.res]]$ m/s, also [[o.a1A]]')
V = []
for (p, q), v0, T_ in grid([(Fr(-1, 10), 1), (Fr(-1, 5), 2), (Fr(-1, 20), Fr(1, 2)), (Fr(-3, 10), 3), (Fr(-1, 10), Fr(3, 2))], [15, 10, 20, 12, 8], [5, 4, 6, 3]):
    if p * T_ + q < 0:
        continue
    I = p * Fr(T_) ** 3 / 3 + q * Fr(T_) ** 2 / 2
    res = v0 + I
    w1 = I
    w2 = v0 + p * T_ ** 2 + q * T_
    w3 = v0 + 2 * p * T_ + q
    ops = [res, w1, w2, w3]
    if len({round(float(x), 2) for x in ops}) < 4:
        continue
    fmt = lambda x: f'$v({T_}) \\approx {dm(round(float(x), 2))}$ m/s' if Fr(x * 100).denominator != 1 else f'$v({T_}) = {num(x)}$ m/s'
    V.append(dict(v0=v0, a=poly([float(p), int(q) if Fr(q).denominator == 1 else float(q), 0], 't'), T=T_, I=dm(round(float(I), 2)), res=dm(round(float(res), 2)), a1A=fmt(res), a1B=fmt(w1), a1C=fmt(w2), a1D=fmt(w3)))
T.write(V)

# ---------------------------------------------------------------- 2025-PT2-14 Zurückgelegter Weg (Differenzenquotient)
T = Alt('ahs-2025-PT2-1-14', 'weg-differenzenquotient-ableitung-vergleich', 'Zurückgelegter Weg', ['typ 1', 'differenzenquotient', 'momentangeschwindigkeit', 'mittlere-geschwindigkeit'], grade=11, diff=3)
T.mc('a1', 'AN 1.3', 'Die differenzierbare Funktion $s$ gibt den zurückgelegten Weg eines bestimmten Fahrzeugs in Abhängigkeit von der Zeit $t$ an. Für die zwei Zeitpunkte $[[o.a]]$ und $[[o.b]]$ mit $0 < [[o.a]] < [[o.b]]$ gilt:\n\n$[[o.ineq]]$\n\n'
     'Kreuzen Sie diejenige Aussage an, die auf jeden Fall zutrifft.', 'Der Differenzenquotient ist die mittlere Geschwindigkeit, $s\'$ an einer Stelle die Momentangeschwindigkeit.', '[[o.a1A]]', keys='ABCDEF')
V = []
for (a, b), at, rel in grid([('t_1', 't_2'), ('t_a', 't_b'), ('t_0', 't_1'), ('u', 'w')], ['a', 'b'], ['<', '>']):
    pt = a if at == 'a' else b
    dq = f'\\frac{{s({b}) - s({a})}}{{{b} - {a}}}'
    ineq = f'{dq} {rel} s\'({pt})'
    ok = f'Die Momentangeschwindigkeit des Fahrzeugs zum Zeitpunkt ${pt}$ ist {"größer" if rel == "<" else "kleiner"} als die mittlere Geschwindigkeit im Zeitintervall $\\lbrack {a}; {b} \\rbrack$.'
    wrong = [f'Die Momentangeschwindigkeit des Fahrzeugs zum Zeitpunkt ${pt}$ ist {"kleiner" if rel == "<" else "größer"} als die mittlere Geschwindigkeit im Zeitintervall $\\lbrack {a}; {b} \\rbrack$.',
             f'Das Fahrzeug beginnt zum Zeitpunkt ${a}$ zu bremsen.', f'Das Fahrzeug fährt im Zeitintervall $\\lbrack {a}; {b} \\rbrack$ mit konstanter Geschwindigkeit.',
             f'Die Momentangeschwindigkeit des Fahrzeugs ist zum Zeitpunkt ${b}$ größer als zum Zeitpunkt ${a}$.', f'Die Momentangeschwindigkeit des Fahrzeugs ist zum Zeitpunkt ${b}$ kleiner als zum Zeitpunkt ${a}$.',
             f'Die mittlere Beschleunigung im Zeitintervall $\\lbrack {a}; {b} \\rbrack$ ist kleiner als die Momentanbeschleunigung zum Zeitpunkt ${a}$.',
             f'Das Fahrzeug steht zum Zeitpunkt ${pt}$ still.']
    for sh in range(3):
        w = wrong[:1] + R.sample(wrong[1:], 4)
        V.append(dict(a=a, b=b, ineq=ineq, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2], a1E=w[3], a1F=w[4]))
T.write(V)

# ---------------------------------------------------------------- 2025-PT3-18 Zurückgelegter Weg (Integral)
T = Alt('ahs-2025-PT3-1-18', 'weg-bis-hoechstgeschwindigkeit-integral', 'Zurückgelegter Weg', ['typ 1', 'integral', 'geschwindigkeit', 'weg'], grade=12, diff=3)
T.mc('a1', 'AN 4.3', 'Die Geschwindigkeit eines bestimmten Fahrzeugs wird durch die Funktion $v$ mit $v(t) = [[o.v]]$ mit $0 \\leq t \\leq [[o.D]]$ modelliert ($t$ in s, $v(t)$ in m/s). Nach $[[o.T]]$ s erreicht das Fahrzeug seine Höchstgeschwindigkeit.\n\n'
     'Kreuzen Sie die Länge des Weges an, den das Fahrzeug bis zum Erreichen der Höchstgeschwindigkeit zurückgelegt hat.', 'Der zurückgelegte Weg ist $\\int_0^{[[o.T]]} v(t)\\,\\mathrm{d}t$.', '$\\int_0^{[[o.T]]} v(t)\\,\\mathrm{d}t \\approx [[o.res]]$ m, also [[o.a1A]]')
V = []
for lam, (T_, U) in grid([Fr(8, 10000), Fr(1, 1000), Fr(4, 10000), Fr(2, 1000), Fr(5, 10000)], [(15, 75), (10, 50), (20, 60), (12, 48), (15, 45), (10, 40)]):
    cs = [lam, -Fr(3, 2) * lam * (T_ + U), 3 * lam * T_ * U, 0]
    Fv = lambda t: cs[0] * Fr(t) ** 4 / 4 + cs[1] * Fr(t) ** 3 / 3 + cs[2] * Fr(t) ** 2 / 2
    vv = lambda t: cs[0] * t ** 3 + cs[1] * t ** 2 + cs[2] * t
    res = Fv(T_)
    w1 = vv(T_) * T_
    w2 = vv(T_)
    w3 = vv(T_) * T_ / 2
    ops = [res, w1, w2, w3]
    if len({round(float(x), 1) for x in ops}) < 4:
        continue
    D = min(U - T_ + T_ // 2 if U - T_ > T_ else U, 2 * T_ + 3)
    if vv(D) <= 0:
        continue
    V.append(dict(v=poly([float(c) if Fr(c).denominator != 1 else int(c) for c in cs], 't'), D=D, T=T_, res=dm(round(float(res), 1)),
                  a1A=f'$\\approx {dm(round(float(res), 1))}$ m', a1B=f'$\\approx {dm(round(float(w1), 1))}$ m', a1C=f'$\\approx {dm(round(float(w2), 1))}$ m', a1D=f'$\\approx {dm(round(float(w3), 1))}$ m'))
T.write(V)

# ---------------------------------------------------------------- 2026-PT1-08 Geschwindigkeit eines Körpers
T = Alt('ahs-2026-PT1-1-08', 'geschwindigkeit-lineare-funktion-zwischenwert', 'Geschwindigkeit eines Körpers', ['typ 1', 'lineare-funktion', 'geschwindigkeit', 'funktionswert'], grade=9, diff=1)
T.mc('a1', 'FA 2.2', 'Die Geschwindigkeit eines bestimmten Körpers kann modellhaft durch die lineare Funktion $v$ mit $v(t) = a \\cdot t + b$ beschrieben werden ($t$ in s mit $t = 0$ für den Beginn der Bewegung, $v(t)$ in m/s).\n\n'
     'Nach $[[o.t1]]$ s hat der Körper eine Geschwindigkeit von $[[o.v1]]$ m/s, nach $[[o.t2]]$ s eine Geschwindigkeit von $[[o.v2]]$ m/s.\n\nKreuzen Sie den Punkt $P = ([[o.t3]] \\mid v([[o.t3]]))$ an.',
     'Bestimmen Sie die Steigung $a$ aus den beiden Angaben und rechnen Sie von einem bekannten Punkt aus weiter.', '$a = [[o.a]]$, $b = [[o.b]]$, also [[o.a1A]]')
V = []
for a, b, (t1, t2), t3 in grid([2, 3, Fr(5, 2), 4, Fr(3, 2), -2], [10, 6, 8, 20, 5], [(2, 4), (1, 3), (2, 5), (1, 4)], [Fr(7, 2), Fr(5, 2), Fr(9, 2), 3, Fr(3, 2)]):
    if t3 in (t1, t2):
        continue
    v = lambda t: a * t + b
    if any(v(t) < 0 for t in (t1, t2, t3)):
        continue
    P_ = lambda y: f'$P = ({num(t3)} \\mid {num(y)})$'
    ops = [P_(v(t3)), P_(a * t3), P_(v(t1) + (v(t2) - v(t1)) * (t3 - t1) / 2) if t2 - t1 != 2 else P_(v(t3) + a), P_((v(t1) + v(t2)) / 2)]
    if len(set(ops)) < 4:
        continue
    V.append(dict(t1=t1, t2=t2, t3=num(t3), v1=num(v(t1)), v2=num(v(t2)), a=num(a), b=num(b), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 2026-PT1-15 Autofahrt
T = Alt('ahs-2026-PT1-1-15', 'autofahrt-weg-ableitungen-deuten', 'Autofahrt', ['typ 1', 'ableitung', 'beschleunigung', 'differenzenquotient'], grade=11, diff=2)
T.gap('a1', 'AN 1.3', '[[o.name]] fährt mit dem Auto. Der dabei im Zeitintervall $\\lbrack 0; 4 \\rbrack$ zurückgelegte Weg in Abhängigkeit von der Zeit kann näherungsweise durch eine Polynomfunktion $s$ beschrieben werden '
      '($t$ … Zeit in h mit $t = 0$ für den Beginn der Autofahrt, $s(t)$ … bis zum Zeitpunkt $t$ zurückgelegter Weg in km). Es gilt: $0 < t_1 < 4$\n\n'
      'Ergänzen Sie die Textlücken so, dass eine in jedem Fall richtige Aussage entsteht. Mit **(1)** wird [[o.q1]] zum Zeitpunkt $t_1$ ermittelt; mit $[[o.e2]]$ wird **(2)** im Zeitintervall $\\lbrack 0; t_1 \\rbrack$ ermittelt.',
      '$s\'$ ist die Geschwindigkeit, $s\'\'$ die Beschleunigung. Ein Differenzenquotient liefert einen Mittelwert.', '[[o.a1g1a]] und [[o.a1g2a]]')
V = []
Q1 = [('die Momentanbeschleunigung', "$s''(t_1)$", ["$s'(t_1)$", "$s'''(t_1)$"]), ('die Momentangeschwindigkeit', "$s'(t_1)$", ["$s''(t_1)$", '$s(t_1)$']),
      ('der bis dahin zurückgelegte Weg', '$s(t_1)$', ["$s'(t_1)$", "$s''(t_1)$"])]
E2 = [("\\frac{s'(t_1) - s'(0)}{t_1 - 0}", 'die mittlere Beschleunigung', ['die mittlere Geschwindigkeit', 'der zurückgelegte Weg']),
      ('\\frac{s(t_1) - s(0)}{t_1 - 0}', 'die mittlere Geschwindigkeit', ['die mittlere Beschleunigung', 'der zurückgelegte Weg']),
      ('s(t_1) - s(0)', 'der zurückgelegte Weg', ['die mittlere Geschwindigkeit', 'die Geschwindigkeitsänderung']),
      ("s'(t_1) - s'(0)", 'die Geschwindigkeitsänderung', ['die mittlere Beschleunigung', 'der zurückgelegte Weg'])]
for name, (q1, c1, w1), (e2, c2, w2) in grid(['Mara', 'Jonas', 'Elif', 'Tim'], Q1, E2):
    V.append(dict(name=name, q1=q1, e2=e2, a1g1a=c1, a1g1b=w1[0], a1g1c=w1[1], a1g2a=c2, a1g2b=w2[0], a1g2c=w2[1]))
T.write(V)

# ---------------------------------------------------------------- 2026-PT1-16 Rennwagen
T = Alt('ahs-2026-PT1-1-16', 'rennwagen-weg-aus-beschleunigung', 'Rennwagen', ['typ 1', 'stammfunktion', 'beschleunigung', 'weg'], grade=12, diff=3)
T.mc('a1', 'AN 3.1', 'Die Funktion $a$ beschreibt modellhaft die Beschleunigung eines Rennwagens: $a(t) = [[o.a]]$ mit $0 \\leq t \\leq [[o.D]]$ ($t$ in s, $a(t)$ in m/s²). Zu Beginn der Beobachtung beträgt die Geschwindigkeit $[[o.v0]]$ m/s.\n\n'
     'Die Funktion $s$ mit $s(0) = 0$ beschreibt den zurückgelegten Weg ($s(t)$ in m). Kreuzen Sie die zutreffende Gleichung von $s$ an.',
     '$v$ ist die Stammfunktion von $a$ mit $v(0) = [[o.v0]]$, $s$ die Stammfunktion von $v$ mit $s(0) = 0$.', '$v(t) = [[o.vt]]$, daher [[o.a1A]]')
V = []
for k, c, v0, D in grid([6, 3, 9, 12], [0, 2, 1], [35, 20, 40, 25, 30], [3, 4, 5]):
    acc = poly([k, c], 't') if c else poly([k, 0], 't')
    vcs = [Fr(k, 2), c, v0]
    scs = [Fr(k, 6), Fr(c, 2), v0, 0]
    s = lambda cs: '$s(t) = ' + poly([int(x) if Fr(x).denominator == 1 else float(x) for x in cs], 't') + '$'
    ops = [s(scs), s([Fr(k, 2), c + v0, 0]), s([Fr(k, 6), Fr(c, 2), 0, 0]), s([Fr(k, 3), c, v0, 0])]
    if len(set(ops)) < 4:
        continue
    V.append(dict(a=acc, D=D, v0=v0, vt=poly([int(x) if Fr(x).denominator == 1 else float(x) for x in vcs], 't'), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)
