"""Altmatura AHS, 2. Nebentermin 2020 (Jänner 2021) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu, Phi
from t1lib import frac, col, poly

seed(20031)
P = 'ahs-2020-PT3-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))
fr = lambda q: frac(Fr(q).limit_denominator(1000))

# ---------------------------------------------------------------- 01 im SRDP-Pool
skip(P + '01', 'im-srdp-pool', 'srdp-ag-dreieck-verschieben-bildpunkt')

# ---------------------------------------------------------------- 02 Lösung einer Gleichung
T = Alt(P + '02', 'lineare-gleichung-parameter-loesungsintervall', 'Lösung einer Gleichung', ['typ 1', 'lineare-gleichung', 'parameter', 'intervall'], grade=9, diff=2)
T.mc('a1', 'AG 2.2', 'Nachstehend ist eine Gleichung in $x \\in \\mathbb{R}$ gegeben:\n\n$[[o.eq]] = a$ mit $[[o.dom]]$\n\nKreuzen Sie dasjenige Intervall an, das für alle zulässigen Werte von $a$ die Lösung der gegebenen Gleichung enthält.',
     'Lösen Sie die Gleichung nach $x$ und überlegen Sie, welche Werte $x$ annimmt, wenn $a$ alle zulässigen Werte durchläuft.', '$x = [[o.xs]]$, also [[o.a1A]]', keys='ABCDE')
V = []
for m, c, apos in grid([2, 3, 4, 5, -2, -3], [6, 12, -6, 8, -12, 10], [True, False]):
    if Fr(c, m).denominator != 1:
        continue
    b = Fr(c, m)  # Lösung für a = 0: m x - c = 0  ->  x = c/m
    up = (apos and m > 0) or (not apos and m < 0)
    ok = f'$\\lbrack {fr(b)}; \\infty)$' if up else f'$(-\\infty; {fr(b)} \\rbrack$'
    wr = [f'$(-\\infty; {fr(b)} \\rbrack$' if up else f'$\\lbrack {fr(b)}; \\infty)$', f'$\\lbrack {fr(-b)}; \\infty)$' if up else f'$(-\\infty; {fr(-b)} \\rbrack$',
          f'$\\lbrack {fr(min(b, 2 * b))}; {fr(max(b, 2 * b))} \\rbrack$', f'$\\lbrack {fr(min(-b, 0))}; {fr(max(-b, 0))})$']
    eq = f'{m} \\cdot x {"-" if c > 0 else "+"} {abs(c)}'
    xs = f'\\frac{{a {"+" if c > 0 else "-"} {abs(c)}}}{{{m}}}' if m > 0 else f'-\\frac{{a {"+" if c > 0 else "-"} {abs(c)}}}{{{-m}}}'
    V.append(dict(eq=eq, dom='a \\in \\mathbb{R}_0^+' if apos else 'a \\in \\mathbb{R}_0^-', xs=xs, a1A=ok, a1B=wr[0], a1C=wr[1], a1D=wr[2], a1E=wr[3]))
T.write(V)

# ---------------------------------------------------------------- 03 Radfahrer
T = Alt(P + '03', 'begegnung-gleichung-deuten-radfahrer', 'Radfahrer', ['typ 1', 'lineare-gleichung', 'bewegung', 'kontext'], grade=9, diff=3)
T.mc2('a1', 'AG 2.2', 'Die Schule von [[o.A]] und die Schule von [[o.B]] sind durch eine $[[o.L]]$ km lange geradlinige Straße verbunden. An einem bestimmten Tag fahren beide von ihrer jeweiligen Schule aus mit dem Fahrrad entlang dieser Straße einander entgegen. '
      'Sie starten zu unterschiedlichen Zeitpunkten und begegnen einander $t$ Stunden nach der Abfahrt von [[o.A]]. Bis zur Begegnung fährt [[o.A]] mit durchschnittlich $[[o.v1]]$ km/h, [[o.B]] mit durchschnittlich $[[o.v2]]$ km/h.\n\n'
      'Im gegebenen Kontext wird die Gleichung $[[o.v1]] \\cdot t + [[o.v2]] \\cdot (t - [[o.d]]) = [[o.L]]$ aufgestellt und gelöst; sie hat die Lösung $t = [[o.t]]$.\n\nKreuzen Sie die beiden Aussagen an, die im gegebenen Kontext zutreffend sind.',
      '$t$ ist die Fahrzeit von [[o.A]] (in h), $t - [[o.d]]$ jene von [[o.B]]. Die beiden Summanden sind die bis zur Begegnung zurückgelegten Wege.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for (A, B), v1, v2, t, d in grid([('Alexander', 'Bernhard'), ('Lena', 'Mira'), ('Jonas', 'Sophie'), ('Emil', 'Clara')], [18, 15, 12, 20], [24, 21, 16, 30], [Fr(1), Fr(1, 2), Fr(3, 4), Fr(3, 2)], [Fr(1, 3), Fr(1, 4), Fr(1, 6), Fr(1, 2)]):
    if d >= t or v1 == v2:
        continue
    L = v1 * t + v2 * (t - d)
    if L.denominator != 1:
        continue
    sA, sB = v1 * t, v2 * (t - d)
    mi = lambda x: int(x * 60)
    tr = [f'{A} fährt um ${mi(d)}$ Minuten früher ab als {B}.', f'{A} ist bis zur Begegnung ${mi(t)}$ Minuten unterwegs.', f'{B} ist bis zur Begegnung ${mi(t - d)}$ Minuten unterwegs.',
          f'{A} legt bis zur Begegnung ${num(sA)}$ km zurück.', f'Bei ihrer Begegnung sind die beiden von der Schule von {B if sA > sB else A} weniger weit entfernt als von der Schule von {A if sA > sB else B}.']
    fa = [f'{A} fährt um ${mi(d)}$ Minuten später ab als {B}.', f'{A} ist bis zur Begegnung ${mi(t - d)}$ Minuten unterwegs.', f'{B} ist bis zur Begegnung ${mi(t)}$ Minuten unterwegs.',
          f'{A} legt bis zur Begegnung ${num(sB)}$ km zurück.', f'Bei ihrer Begegnung sind die beiden von der Schule von {A if sA > sB else B} weniger weit entfernt als von der Schule von {B if sA > sB else A}.']
    if sA == sB or mi(t - d) == mi(d):
        continue
    idx = R.sample(range(5), 2)
    t2 = [tr[i] for i in idx]
    f3 = R.sample([fa[i] for i in range(5) if i not in idx] + [fa[idx[0]]], 3)
    V.append(dict(A=A, B=B, L=int(L), v1=v1, v2=v2, d=fr(d), t=fr(t), a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 04 Quadratische Gleichung
T = Alt(P + '04', 'quadratische-gleichung-klammer-quadrat-parameter', 'Quadratische Gleichung', ['typ 1', 'quadratische-gleichung', 'parameter', 'lösung'], grade=9, diff=2)
T.mc('a1', 'AG 2.3', 'Für $a \\in \\mathbb{R} \\setminus \\{0\\}$ ist die quadratische Gleichung $(a \\cdot x [[o.bs]])^2 = [[o.c2]]$ in $x \\in \\mathbb{R}$ gegeben.\n\nKreuzen Sie an, für welche Werte von $a$ die Zahl $x = [[o.x0]]$ eine Lösung dieser Gleichung ist.',
     'Setzen Sie $x = [[o.x0]]$ ein. Aus $u^2 = [[o.c2]]$ folgt $u = [[o.c]]$ oder $u = -[[o.c]]$.', '$[[o.x0]] \\cdot a [[o.bs]] = \\pm [[o.c]]$, also [[o.a1A]]')
V = []
for b, c, x0 in grid([7, 3, -5, 4, -2, 9, 1], [5, 3, 2, 4, 6, 1], [-4, 2, -2, 3, 4, -3, 5]):
    a1, a2 = Fr(c - b, x0), Fr(-c - b, x0)
    if 0 in (a1, a2) or b == c:
        continue
    pr = lambda u, v: f'$a_1 = {fr(min(u, v))}$, $a_2 = {fr(max(u, v))}$'
    ops = [pr(a1, a2), pr(-a1, -a2), pr(a1, -a1), pr(Fr(c * c - b, x0), Fr(-c * c - b, x0))]
    if len(set(ops)) < 4:
        continue
    V.append(dict(bs=f'{"+" if b > 0 else "-"} {abs(b)}', c=c, c2=c * c, x0=x0, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 05 Parameterdarstellung
T = Alt(P + '05', 'parameterdarstellung-gerade-parameterwert-punkt', 'Parameterdarstellung', ['typ 1', 'vektoren', 'gerade', 'parameterdarstellung'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Gegeben sind zwei verschiedene Punkte $A$ und $B$ sowie die Gerade $g$ mit der Parameterdarstellung $g\\colon X = [[o.P0]] + t \\cdot [[o.d]]$ mit $t \\in \\mathbb{R}$.\n\n[[o.tgt]]\n\nKreuzen Sie den Wert von $t$ an, für den $X = [[o.Z]]$ gilt.',
     'Stellen Sie $[[o.Z]]$ als Startpunkt plus ein Vielfaches des Richtungsvektors dar: $\\overrightarrow{AB}$ führt von $A$ nach $B$, $\\overrightarrow{BA}$ in die Gegenrichtung.', '$t = [[o.tv]]$')
TG = [('B', 'Es soll $X = B$ gelten.', 1), ('A', 'Es soll $X = A$ gelten.', 0), ('M', 'Der Punkt $M$ ist der Mittelpunkt der Strecke $AB$.', Fr(1, 2)),
      ('C', 'Der Punkt $C$ liegt so auf $g$, dass $B$ der Mittelpunkt der Strecke $AC$ ist.', 2), ('D', 'Der Punkt $D$ liegt so auf $g$, dass $A$ der Mittelpunkt der Strecke $BD$ ist.', -1)]
DR = [('A', '\\overrightarrow{AB}', 0, 1), ('B', '\\overrightarrow{AB}', 1, 1), ('A', '\\overrightarrow{BA}', 0, -1), ('B', '\\overrightarrow{BA}', 1, -1), ('A', '2 \\cdot \\overrightarrow{AB}', 0, 2), ('B', '2 \\cdot \\overrightarrow{BA}', 1, -2)]
V = []
for (Z, tgt, z), (P0, d, p0, dd) in itertools.product(TG, DR):
    if Z == P0:
        continue
    tv = Fr(z - p0) / dd
    pool = [Fr(x) for x in [0, 1, -1, 2, -2, Fr(1, 2), Fr(-1, 2), Fr(3, 2)] if Fr(x) != tv]
    for w in [R.sample(pool, 3) for _ in range(2)]:
        V.append(dict(P0=P0, d=d, tgt=tgt, Z=Z, tv=fr(tv), a1A=f'$t = {fr(tv)}$', a1B=f'$t = {fr(w[0])}$', a1C=f'$t = {fr(w[1])}$', a1D=f'$t = {fr(w[2])}$'))
T.write(V)

# ---------------------------------------------------------------- 06 Leiter
T = Alt(P + '06', 'leiter-laenge-winkelfunktion-berechnen', 'Leiter', ['typ 1', 'trigonometrie', 'rechtwinkeliges-dreieck', 'winkelfunktionen'], grade=10, diff=2)
T.mc('a1', 'AG 4.1', 'Eine Leiter lehnt an einer senkrechten Mauer auf waagrechtem Boden. [[o.info]]\n\nKreuzen Sie die Länge der Leiter an (auf zwei Dezimalstellen gerundet).',
     'Skizzieren Sie das rechtwinkelige Dreieck aus Mauer, Boden und Leiter. Die Leiter ist die Hypotenuse.', '[[o.calc]], also [[o.a1A]]')
V = []
for h, ang, kind in grid([6, 4.5, 5, 7.2, 3.8, 8], [20, 15, 25, 18, 30, 12], range(3)):
    r = math.radians(ang)
    if kind == 0:
        info = f'Die Leiter liegt in ${dm(h)}$ m Höhe an der Mauer an und schließt mit der Mauer einen Winkel von ${ang}^\\circ$ ein.'
        L = h / math.cos(r); calc = f'$\\ell = \\frac{{{dm(h)}}}{{\\cos({ang}^\\circ)}}$'
        w = [h * math.cos(r), h / math.sin(r), h * math.tan(r) + h]
    elif kind == 1:
        info = f'Die Leiter liegt in ${dm(h)}$ m Höhe an der Mauer an und schließt mit dem Boden einen Winkel von ${90 - ang}^\\circ$ ein.'
        L = h / math.sin(math.radians(90 - ang)); calc = f'$\\ell = \\frac{{{dm(h)}}}{{\\sin({90 - ang}^\\circ)}}$'
        w = [h * math.sin(math.radians(90 - ang)), h / math.cos(math.radians(90 - ang)), h / math.tan(math.radians(90 - ang))]
    else:
        g = round(h / 4, 2)
        info = f'Der Fußpunkt der Leiter ist ${dm(g)}$ m von der Mauer entfernt; die Leiter schließt mit der Mauer einen Winkel von ${ang}^\\circ$ ein.'
        L = g / math.sin(r); calc = f'$\\ell = \\frac{{{dm(g)}}}{{\\sin({ang}^\\circ)}}$'
        w = [g / math.cos(r), g * math.sin(r), g / math.tan(r)]
    vals = [round(v, 2) for v in [L] + w]
    if len(set(vals)) < 4:
        continue
    V.append(dict(info=info, calc=calc, a1A=f'${dm(vals[0], 2)}$ m', a1B=f'${dm(vals[1], 2)}$ m', a1C=f'${dm(vals[2], 2)}$ m', a1D=f'${dm(vals[3], 2)}$ m'))
T.write(V)

# ---------------------------------------------------------------- 07 Geografische Breite
T = Alt(P + '07', 'breitenkreis-radius-cosinus-wertebereich', 'Geografische Breite', ['typ 1', 'winkelfunktionen', 'cosinus', 'wertebereich'], grade=10, diff=2)
T.mc('a1', 'AG 4.2', 'Die Erde hat annähernd die Gestalt einer Kugel mit dem Radius $6\\,370$ km. Die geografische Breite $\\varphi$ wird vom Äquator aus gemessen. Für den Radius $r$ (in km) des Breitenkreises zur geografischen Breite $\\varphi$ gilt:\n\n$r = 6\\,370 \\cdot \\cos(\\varphi)$\n\n'
     'Betrachtet werden alle Breitenkreise mit $[[o.lo]]^\\circ \\leq \\varphi \\leq [[o.hi]]^\\circ$.\n\nKreuzen Sie das kleinstmögliche Intervall $W$ an, das alle zugehörigen Werte von $r$ enthält (Grenzen auf ganze km gerundet).',
     'Im Bereich $0^\\circ \\leq \\varphi \\leq 90^\\circ$ ist $\\cos$ streng monoton fallend: der größte Radius gehört zur kleinsten Breite.', '[[o.a1A]]')
RAD = 6370
V = []
for lo, hi in [(0, 90), (0, 60), (60, 90), (30, 60), (0, 30), (30, 90), (45, 90), (0, 45), (20, 70), (40, 80), (10, 50), (50, 90), (15, 75), (35, 65), (25, 55), (5, 85), (10, 80), (0, 75), (15, 60), (45, 60), (60, 80), (70, 90), (0, 20), (20, 40)]:
    c = lambda a: round(RAD * math.cos(math.radians(a)))
    iv = lambda u, v: f'$W = \\lbrack {eu(u, 0)}; {eu(v, 0)} \\rbrack$'
    cand = [iv(round(RAD * math.sin(math.radians(lo))), round(RAD * math.sin(math.radians(hi)))), iv(0, RAD), iv(c(hi), RAD), iv(0, c(lo)), iv(c(hi) // 2, c(lo) // 2), iv(-RAD, RAD), iv(RAD // 2, RAD), iv(0, RAD // 2)]
    ops = [iv(c(hi), c(lo))]
    for x in cand:
        if x not in ops and len(ops) < 4:
            ops.append(x)
    V.append(dict(lo=lo, hi=hi, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 08 Eigenschaften von Funktionen
T = Alt(P + '08', 'funktionsgleichungen-eigenschaftslisten-zuordnen', 'Eigenschaften von Funktionen', ['typ 1', 'funktionstypen', 'eigenschaften', 'zuordnen'], grade=11, diff=3)
T.match('a1', 'FA 1.5', 'Gegeben sind vier Funktionsgleichungen reeller Funktionen (mit $a, b \\in \\mathbb{R}^+$ und $b < 1$) und sechs Listen mit Eigenschaften von Funktionen.\n\nOrdnen Sie den vier Funktionsgleichungen jeweils die zugehörige Liste aus A bis F zu.',
        'Überlegen Sie für jeden Typ: Monotonie, Krümmung, Extrem- und Wendestellen, Asymptoten, Symmetrie.', '[[o.sol]]')
TY = [(['f(x) = a \\cdot b^x', 'f(x) = a \\cdot e^{-b \\cdot x}'], 'kein Monotoniewechsel; die $x$-Achse ist Asymptote; kein Krümmungswechsel'),
      (['f(x) = a \\cdot x + b', 'f(x) = -a \\cdot x + b'], 'kein Monotoniewechsel; konstante Steigung; kein Krümmungswechsel'),
      (['f(x) = a \\cdot \\sin(b \\cdot x)', 'f(x) = a \\cdot \\cos(b \\cdot x)'], 'unendlich viele lokale Extremstellen; unendlich viele Wendestellen; keine Asymptote'),
      (['f(x) = a \\cdot x^3 + b', 'f(x) = -a \\cdot x^3 + b'], 'keine lokale Extremstelle; genau eine Nullstelle; genau eine Wendestelle'),
      (['f(x) = a \\cdot (x - b)^2', 'f(x) = -a \\cdot x^2 + b'], 'genau eine lokale Extremstelle $x_0$; symmetrisch zur Geraden $x = x_0$; maximal zwei Nullstellen'),
      (['f(x) = a \\cdot \\sqrt{x}', 'f(x) = a \\cdot x^{b}'], 'nur für $x \\in [0; \\infty)$ definierbar; überall rechtsgekrümmt (negativ gekrümmt); keine lokalen Extrem- oder Wendestellen')]
V = []
for combo in itertools.permutations(range(6), 4):
    if R.random() > 0.12:
        continue
    rest = [i for i in range(6) if i not in combo]
    pick = [R.randrange(2) for _ in range(6)]
    d = dict(sol='; '.join(f'${TY[i][0][pick[i]]}$: {TY[i][1]}' for i in combo))
    for n_, i in enumerate(combo, 1):
        d[f'a1l{n_}'], d[f'a1r{n_}'] = f'${TY[i][0][pick[i]]}$', TY[i][1]
    d['a1r5'], d['a1r6'] = TY[rest[0]][1], TY[rest[1]][1]
    V.append(d)
T.write(V)

# ---------------------------------------------------------------- 09–12 im SRDP-Pool
skip(P + '09', 'im-srdp-pool', 'srdp-fa-verlauf-graph-quadranten')
skip(P + '10', 'im-srdp-pool', 'srdp-fa-jede-polynomfunktion-luecken')
skip(P + '11', 'im-srdp-pool', 'srdp-fa-halbwertszeit-prozent-ausgangsmenge')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-winkelfunktion-cos-als-sin-darstellen')

# ---------------------------------------------------------------- 13 Messung der Geschwindigkeit (SRDP nur BHS-A)
T = Alt(P + '13', 'differenzialquotient-grenzwert-kontext-deuten', 'Messung der Geschwindigkeit', ['typ 1', 'differenzialquotient', 'grenzwert', 'interpretation'], grade=11, diff=2)
T.mc2('a1', 'AN 1.3', '[[o.ctx]] Die Messung beginnt zum Zeitpunkt $t = 0$.\n\nBetrachtet wird der Grenzwert $\\lim\\limits_{t \\to [[o.t0]]} \\frac{[[o.f]](t) - [[o.f]]([[o.t0]])}{t - [[o.t0]]}$.\n\nKreuzen Sie die beiden Aussagen an, die den betrachteten Grenzwert richtig beschreiben.',
      'Der Grenzwert des Differenzenquotienten ist der Differenzialquotient $[[o.f]]\'([[o.t0]])$, also die momentane Änderungsrate zum Zeitpunkt $[[o.t0]]$.', '[[o.a1R1]] und [[o.a1R2]]')
CX = [('v', 'Die Geschwindigkeit eines bewegten Körpers wird in Abhängigkeit von der Zeit $t$ durch eine differenzierbare Funktion $v$ modelliert ($t$ in s, $v(t)$ in m/s).', 'Sekunden',
       ['die momentane Änderungsrate der Geschwindigkeit des Körpers', 'die momentane Beschleunigung des Körpers', 'die Steigung der Tangente an den Graphen von $v$'],
       ['die durchschnittliche Geschwindigkeit des Körpers im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$', 'die relative Änderung der Geschwindigkeit des Körpers im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$', 'den vom Körper in den ersten $[[t0]]$ Sekunden zurückgelegten Weg', 'die mittlere Beschleunigung des Körpers im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$', 'die Geschwindigkeit des Körpers']),
      ('s', 'Der zurückgelegte Weg eines bewegten Körpers wird in Abhängigkeit von der Zeit $t$ durch eine differenzierbare Funktion $s$ modelliert ($t$ in s, $s(t)$ in m).', 'Sekunden',
       ['die momentane Geschwindigkeit des Körpers', 'die momentane Änderungsrate des zurückgelegten Weges', 'die Steigung der Tangente an den Graphen von $s$'],
       ['die durchschnittliche Geschwindigkeit des Körpers im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$', 'die momentane Beschleunigung des Körpers', 'den vom Körper in den ersten $[[t0]]$ Sekunden zurückgelegten Weg', 'die relative Änderung des Weges im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$', 'die mittlere Änderungsrate des Weges im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$']),
      ('V', 'Die Wassermenge in einem Behälter wird in Abhängigkeit von der Zeit $t$ durch eine differenzierbare Funktion $V$ modelliert ($t$ in min, $V(t)$ in L).', 'Minuten',
       ['die momentane Änderungsrate der Wassermenge im Behälter', 'die momentane Änderungsgeschwindigkeit der Wassermenge (in L/min)', 'die Steigung der Tangente an den Graphen von $V$'],
       ['die durchschnittliche Änderungsrate der Wassermenge im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$', 'die Wassermenge im Behälter', 'die in den ersten $[[t0]]$ Minuten zugeflossene Wassermenge', 'die relative Änderung der Wassermenge im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$', 'die mittlere Wassermenge im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$']),
      ('T', 'Die Temperatur eines Werkstücks wird in Abhängigkeit von der Zeit $t$ durch eine differenzierbare Funktion $T$ modelliert ($t$ in min, $T(t)$ in °C).', 'Minuten',
       ['die momentane Änderungsrate der Temperatur des Werkstücks', 'die momentane Änderungsgeschwindigkeit der Temperatur (in °C/min)', 'die Steigung der Tangente an den Graphen von $T$'],
       ['die durchschnittliche Temperaturänderung pro Minute im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$', 'die Temperatur des Werkstücks', 'die gesamte Temperaturänderung in den ersten $[[t0]]$ Minuten', 'die relative Änderung der Temperatur im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$', 'die mittlere Temperatur im Zeitintervall $\\lbrack 0; [[t0]] \\rbrack$'])]
V = []
for (f, ctx, un, tr, fa), t0 in grid(CX, [3, 2, 5, 10, 4]):
    at = f'{t0} {un} nach Beginn der Messung'
    trs = [f'Der Grenzwert gibt {x} {"an der Stelle $" + str(t0) + "$" if "Tangente" in x else at} an.' for x in tr]
    fas = [f'Der Grenzwert gibt {x.replace("[[t0]]", str(t0))}{" " + at if not "ntervall" in x and not "ersten" in x else ""} an.' for x in fa]
    for t2, f3 in grid(list(itertools.combinations(trs, 2)), list(itertools.combinations(fas, 3)), n=3):
        V.append(dict(f=f, ctx=ctx, t0=t0, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 14 im SRDP-Pool
skip(P + '14', 'im-srdp-pool', 'srdp-an-experiment-temperatur-mittlere-aenderungsrate')

# ---------------------------------------------------------------- 15 Wachstum einer Sonnenblume
T = Alt(P + '15', 'wachstumstabelle-differenzengleichung-modell-waehlen', 'Wachstum einer Sonnenblume', ['typ 1', 'differenzengleichung', 'wachstumsmodelle', 'tabelle'], grade=11, diff=2)
T.gap('a1', 'AN 1.4', 'Die Höhe [[o.obj]] wurde über einige Wochen jeweils zu Wochenbeginn gemessen. $H_t$ gibt die Höhe zum Zeitpunkt $t$ an ($t$ in Wochen nach Messbeginn, $H_t$ in cm, gerundet).\n\n[[o.tab]]\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Die absolute wöchentliche Zunahme der Höhe ist **(1)**; die Höhe $H_t$ kann daher näherungsweise durch eine Differenzengleichung der Form **(2)** beschrieben werden.',
      'Berechnen Sie die Differenzen $H_{t+1} - H_t$ aufeinanderfolgender Wochen.', 'Zunahmen: [[o.diffs]]; [[o.a1g1a]], [[o.a1g2a]]')
G1 = ['annähernd konstant', 'immer größer als jene in der jeweils vorangegangenen Woche', 'immer geringer als jene in der jeweils vorangegangenen Woche']
G2 = ['$H_{t+1} = H_t + k$ mit $k \\in \\mathbb{R}$', '$H_{t+1} = H_t \\cdot (1 + k)$ mit $k \\in \\mathbb{R}$', '$H_{t+1} = H_t + r \\cdot (k - H_t)$ mit $k, r \\in \\mathbb{R}$ und $0 < r < 1$']
V = []
for obj, H0, typ, par in grid(['einer bestimmten Sonnenblume', 'einer bestimmten Bambuspflanze', 'einer bestimmten Maispflanze', 'eines bestimmten Hopfentriebs'], [5, 4, 8, 10, 6], range(3), [0, 1, 2]):
    if typ == 0:
        k = [7, 12, 9][par]; H = [H0 + k * t for t in range(6)]
        H = [round(h + (0.4 if t % 2 else -0.3) * (t > 0)) for t, h in enumerate(H)]
    elif typ == 1:
        q = [1.5, 1.4, 1.6][par]; H = [round(H0 * q ** t) for t in range(6)]
    else:
        S, r = [150, 120, 200][par], [0.3, 0.35, 0.25][par]; H = [H0]
        for _ in range(5):
            H.append(H[-1] + r * (S - H[-1]))
        H = [round(h) for h in H]
    D = [H[i + 1] - H[i] for i in range(5)]
    if typ == 1 and not all(D[i + 1] > D[i] for i in range(4)) or typ == 2 and not all(D[i + 1] < D[i] for i in range(4)):
        continue
    if typ == 0 and (max(D) - min(D) > 2 or max(D) - min(D) == 0):
        continue
    tab = '| $t$ | ' + ' | '.join(f'${t}$' for t in range(6)) + ' |\n|' + '---|' * 7 + '\n| $H_t$ | ' + ' | '.join(f'${h}$' for h in H) + ' |'
    g1 = [G1[typ]] + [G1[i] for i in range(3) if i != typ]
    g2 = [G2[typ]] + [G2[i] for i in range(3) if i != typ]
    V.append(dict(obj=obj, tab=tab, diffs=', '.join(f'${x}$' for x in D), a1g1a=g1[0], a1g1b=g1[1], a1g1c=g1[2], a1g2a=g2[0], a1g2b=g2[1], a1g2c=g2[2]))
T.write(V)

# ---------------------------------------------------------------- 16 im SRDP-Pool
skip(P + '16', 'im-srdp-pool', 'srdp-an-weitere-stammfunktionen')

# ---------------------------------------------------------------- 17 Fläche zwischen Graph und x-Achse
T = Alt(P + '17', 'untersumme-bessere-naeherung-flaecheninhalt', 'Fläche zwischen Graph und x-Achse', ['typ 1', 'integral', 'untersumme', 'näherung'], grade=12, diff=3)
T.mc2('a1', 'AN 4.1', 'Gegeben ist eine streng monoton [[o.mono]] Funktion $f\\colon [0; [[o.L]]] \\to \\mathbb{R}^+$. Der Inhalt $A$ der Fläche, die vom Graphen von $f$, von der $x$-Achse und den Geraden $x = 0$ und $x = [[o.L]]$ begrenzt wird, wird durch den Ausdruck\n\n'
      '$U = [[o.U]]$\n\nnäherungsweise berechnet ([[o.kind]]).\n\nKreuzen Sie die beiden Ausdrücke an, mit denen der Flächeninhalt $A$ auf jeden Fall besser als mit $U$ angenähert werden kann.',
      'Bei einer streng monoton steigenden Funktion liegt jede Untersumme unter $A$; feinere Untersummen liegen näher an $A$, das bestimmte Integral liefert den exakten Wert. Ausdrücke, die kleiner als $U$ sind, sind schlechter.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for L, n, inc in grid([15, 12, 20, 8, 6, 24, 30, 18], [3, 4], [True]):
    h = Fr(L, n); h2 = h / 2
    xs = [h * i for i in range(n)]
    xs2 = [h2 * i for i in range(2 * n)]
    S = lambda w, pts: f'{num(w)} \\cdot (' + ' + '.join(f'f({num(x)})' for x in pts) + ')'
    U = S(h, xs)
    tr = [f'${S(h2, xs2)}$', f'$\\int_0^{{{L}}} f(x) \\,\\mathrm{{d}}x$']
    fa = [f'$f(0) \\cdot {L}$', f'${S(h, xs[:-1])}$', f'${S(h2, xs)}$', f'$f(0) \\cdot {num(h)}$']
    for f3 in itertools.combinations(fa, 3):
        V.append(dict(mono='steigende' if inc else 'fallende', L=L, U=U, kind='Untersumme mit Rechtecken der Breite $' + num(h) + '$' if inc else 'Obersumme mit Rechtecken der Breite $' + num(h) + '$',
                      a1R1=tr[0], a1R2=tr[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 18 Arbeit bei der Dehnung einer Schraubenfeder
T = Alt(P + '18', 'federarbeit-integral-berechnen', 'Arbeit bei der Dehnung einer Schraubenfeder', ['typ 1', 'integral', 'arbeit', 'physik'], grade=12, diff=2)
T.mc('a1', 'AN 4.2', 'Eine Schraubenfeder mit der Federkonstanten $k = [[o.k]]$ N/m wird aus der Lage $s_0 = [[o.s0]]$ m um $h = [[o.h]]$ m gedehnt. Die dabei verrichtete Arbeit $W$ (in Joule) wird mithilfe des Ausdrucks\n\n'
     '$W = \\int_{s_0}^{s_0 + h} k \\cdot s \\,\\mathrm{d}s$\n\nberechnet.\n\nKreuzen Sie die bei dieser Dehnung verrichtete Arbeit an.', 'Eine Stammfunktion von $k \\cdot s$ ist $\\frac{k}{2} \\cdot s^2$.', '$W = \\frac{[[o.k]]}{2} \\cdot ([[o.s1]]^2 - [[o.s0]]^2) = [[o.W]]$, also [[o.a1A]]')
V = []
for k, h, s0 in grid([40, 25, 60, 100, 250, 80], [0.08, 0.05, 0.1, 0.2, 0.04], [0, 0.02, 0.05, 0.1]):
    s1 = s0 + h
    W = k / 2 * (s1 ** 2 - s0 ** 2)
    vals = [W, k * h, k * (s1 ** 2 - s0 ** 2), k / 2 * h ** 2 if s0 else k * h * s1]
    vals = [round(v, 5) for v in vals]
    if len(set(vals)) < 4:
        continue
    o = [f'$W = {num(v)}$ J' for v in vals]
    V.append(dict(k=k, h=num(h), s0=num(s0), s1=num(round(s1, 4)), W=num(vals[0]), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 19 Boxplot und statistische Kennzahlen
T = Alt(P + '19', 'boxplot-ablesbare-kennzahlen', 'Boxplot und statistische Kennzahlen', ['typ 1', 'boxplot', 'kennzahlen', 'statistik'], grade=10, diff=1)
T.mc2('a1', 'WS 1.3', 'Aus einem Boxplot (Kastenschaubild) können bestimmte statistische Kennzahlen ermittelt werden.\n\nKreuzen Sie die beiden statistischen Kennzahlen an, die aus einem Boxplot im Allgemeinen [[o.mode]] ermittelt werden können.',
      'Ein Boxplot zeigt genau fünf Werte: Minimum, 1. Quartil, Median, 3. Quartil und Maximum.', '[[o.a1R1]] und [[o.a1R2]]')
CAN = ['Median', 'Spannweite', 'Maximum', 'Minimum', 'Quartilsabstand', '1. Quartil', '3. Quartil']
CANT = ['arithmetisches Mittel', 'Modus', 'Standardabweichung', 'Varianz', 'Anzahl der Daten', 'Summe aller Daten']
V = []
for mode in ['nicht', '']:
    tp, fp = (CANT, CAN) if mode else (CAN, CANT)
    for t2, f3 in grid(list(itertools.combinations(tp, 2)), list(itertools.combinations(fp, 3)), n=40):
        V.append(dict(mode=mode, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 20 im SRDP-Pool
skip(P + '20', 'im-srdp-pool', 'srdp-ws-wuerfel-schaetzwert')

# ---------------------------------------------------------------- 21 Wahrscheinlichkeiten
T = Alt(P + '21', 'zufallsvariable-teilwahrscheinlichkeiten-aussagen', 'Wahrscheinlichkeiten', ['typ 1', 'wahrscheinlichkeitsverteilung', 'zufallsvariable', 'gegenereignis'], grade=11, diff=2)
T.mc2('a1', 'WS 3.1', 'Die Zufallsvariable $X$ kann ausschließlich die Werte $0$, $1$, $2$ und $3$ annehmen. Es gilt: $P(X = [[o.k]]) = [[o.pk]]$ und $P(X [[o.rel]]) = [[o.q]]$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Die Wahrscheinlichkeiten aller Werte ergeben zusammen $1$. Nutzen Sie Gegenereignisse.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for pk, q, form in grid([0.1, 0.2, 0.15, 0.25, 0.3], [0.6, 0.5, 0.4, 0.55], range(2)):
    if pk + q >= 1:
        continue
    if form == 0:  # P(X=1)=pk, P(X>1)=q -> P(X=0)=1-pk-q
        k, rel = 1, '> 1'
        known = {'P(X \\leq 1)': 1 - q, 'P(X < 2)': 1 - q, 'P(X = 0)': 1 - pk - q, 'P(X \\geq 1)': pk + q, 'P(X \\geq 0)': 1, 'P(X > 0)': pk + q}
    else:  # P(X=2)=pk, P(X<2)=q -> P(X=3)=1-pk-q
        k, rel = 2, '< 2'
        known = {'P(X \\geq 2)': 1 - q, 'P(X > 1)': 1 - q, 'P(X = 3)': 1 - pk - q, 'P(X \\leq 2)': pk + q, 'P(X \\leq 3)': 1, 'P(X < 3)': pk + q}
    wrong = lambda v: round(v + R.choice([-0.1, 0.1, 0.2]), 2) if 0 < round(v + 0.1, 2) < 1 else round(v - 0.1, 2)
    st = [(f'${e} = {dm(round(v, 2))}$', True) for e, v in known.items()] + [(f'${e} = {dm(w)}$', False) for e, v in known.items() for w in [wrong(v)] if 0 <= w <= 1 and abs(w - v) > 1e-9]
    tr = [s for s, b in st if b]; fa = [s for s, b in st if not b]
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=3):
        V.append(dict(k=k, pk=dm(pk), rel=rel, q=dm(q), a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 22 im SRDP-Pool
skip(P + '22', 'im-srdp-pool', 'srdp-ws-defekte-geraete-stichprobenumfang')

# ---------------------------------------------------------------- 23 Schokoladefiguren
T = Alt(P + '23', 'binomialverteilung-hoechstens-k-fehlerhaft', 'Schokoladefiguren', ['typ 1', 'binomialverteilung', 'wahrscheinlichkeit', 'qualitätskontrolle'], grade=11, diff=2)
T.mc('a1', 'WS 3.2', 'Erfahrungsgemäß sind $[[o.p]]$ % der in einem bestimmten Betrieb produzierten [[o.obj]] fehlerhaft. Bei einer Qualitätskontrolle werden $[[o.n]]$ Stück zufällig ausgewählt, wobei jedes Stück unabhängig von den anderen mit der gleichen Wahrscheinlichkeit fehlerhaft ist.\n\n'
     'Kreuzen Sie die Wahrscheinlichkeit dafür an, dass bei dieser Kontrolle [[o.what]] Stück fehlerhaft sind (auf vier Dezimalstellen gerundet).', 'Die Anzahl der fehlerhaften Stück ist binomialverteilt mit $n = [[o.n]]$ und $p = [[o.pp]]$.', '[[o.a1A]]')
V = []
B = lambda n, p, k: math.comb(n, k) * p ** k * (1 - p) ** (n - k)
for obj, n, p, k, mode in grid(['Schokoladefiguren', 'Glaskugeln', 'Keramiktassen', 'Kerzen'], [500, 200, 300, 100, 400], [1, 2, 0.5, 3], [2, 1, 3], ['höchstens', 'mindestens']):
    pp = p / 100
    le = sum(B(n, pp, i) for i in range(k + 1))
    lt = le - B(n, pp, k)
    val = {'höchstens': le, 'mindestens': 1 - lt}[mode]
    w = [B(n, pp, k), lt if mode == 'höchstens' else 1 - le, 1 - le if mode == 'höchstens' else le]
    vals = [round(v, 4) for v in [val] + w]
    if len(set(vals)) < 4 or min(vals) < 0.0005:
        continue
    o = [f'${dm(v, 4)}$' for v in vals]
    V.append(dict(obj=obj, n=n, p=dm(p), pp=dm(pp), what=f'{mode} ${k}$', a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 24 Wahlprognose
T = Alt(P + '24', 'konfidenzniveau-aus-intervall-ermitteln', 'Wahlprognose', ['typ 1', 'konfidenzintervall', 'sicherheit', 'normalverteilung'], grade=12, diff=3)
T.mc('a1', 'WS 4.1', 'Vor einer bestimmten Wahl nahmen $[[o.n]]$ zufällig und unabhängig voneinander ausgewählte Personen an einer Umfrage teil. Von diesen gaben $[[o.hp]]$ % an, dass sie Partei [[o.par]] wählen werden. '
     'Als Ergebnis wurde das um diesen relativen Anteil symmetrische $\\gamma$-Konfidenzintervall $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$ angegeben (berechnet mit der die Binomialverteilung approximierenden Normalverteilung).\n\nKreuzen Sie den zutreffenden Wert von $\\gamma$ an (auf ganze Prozent gerundet).',
     'Aus der halben Intervallbreite $\\varepsilon = z \\cdot \\sqrt{\\frac{h \\cdot (1 - h)}{n}}$ folgt $z$; dann gilt $\\gamma = 2 \\cdot \\Phi(z) - 1$.', '$z = [[o.z]]$, $\\gamma = 2 \\cdot \\Phi([[o.z]]) - 1 \\approx [[o.g]]$ %, also [[o.a1A]]')
V = []
for n, hp, g0, par in grid([500, 400, 1000, 800, 600], [35, 30, 42, 25, 20, 48], [0.90, 0.95, 0.99, 0.80], ['A', 'B', 'C']):
    h = hp / 100
    se = math.sqrt(h * (1 - h) / n)
    zg = {0.9: 1.645, 0.95: 1.96, 0.99: 2.576, 0.8: 1.282}[g0]
    e = round(zg * se, 3)
    z = e / se
    g = round((2 * Phi(z) - 1) * 100)
    cand = [g] + [x for x in [80, 90, 95, 99, round(Phi(z) * 100)] if x != g]
    cand = list(dict.fromkeys(cand))[:4]
    if len(cand) < 4:
        continue
    V.append(dict(n=n, hp=hp, par=par, lo=dm(round(h - e, 3), 3), hi=dm(round(h + e, 3), 3), z=dm(round(z, 2)), g=g, a1A=f'$\\gamma \\approx {cand[0]}$ %', a1B=f'$\\gamma \\approx {cand[1]}$ %', a1C=f'$\\gamma \\approx {cand[2]}$ %', a1D=f'$\\gamma \\approx {cand[3]}$ %'))
T.write(V)
