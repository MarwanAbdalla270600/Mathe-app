"""Altmatura AHS, 1. Nebentermin 2022 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2
from t1lib import frac, col, poly

seed(22021)
P = 'ahs-2022-PT2-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))
nm = lambda x: int(x) if Fr(x).denominator == 1 else float(x)

# ---------------------------------------------------------------- 01 Zahlenmengen
T = Alt(P + '01', 'zahlenmengen-teilmengen-aussagen', 'Zahlenmengen', ['typ 1', 'zahlenmengen', 'teilmenge', 'reelle-zahlen'], grade=9, diff=1)
T.mc2('a1', 'AG 1.1', 'Nachstehend sind Aussagen über Zahlenmengen angeführt.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.', 'Es gilt $\\mathbb{N} \\subset \\mathbb{Z} \\subset \\mathbb{Q} \\subset \\mathbb{R} \\subset \\mathbb{C}$; irrationale Zahlen sind reell, aber nicht rational.', '[[o.a1R1]] und [[o.a1R2]]')
TR = ['Die Menge der rationalen Zahlen enthält alle ganzen Zahlen.', 'Alle irrationalen Zahlen sind in der Menge der reellen Zahlen enthalten.', 'Die Menge der natürlichen Zahlen ist eine Teilmenge der Menge der ganzen Zahlen.',
      'Die Menge der reellen Zahlen ist eine Teilmenge der Menge der komplexen Zahlen.', 'Jede rationale Zahl ist auch eine reelle Zahl.', 'Es gibt reelle Zahlen, die nicht rational sind.']
FA = ['Die Menge der ganzen Zahlen ist eine Teilmenge der Menge der natürlichen Zahlen.', 'Die Menge der rationalen Zahlen enthält alle reellen Zahlen.', 'Die Menge der komplexen Zahlen ist eine Teilmenge der Menge der reellen Zahlen.',
      'Es gibt rationale Zahlen, die keine reellen Zahlen sind.', 'Jede ganze Zahl ist auch eine natürliche Zahl.', 'Die Menge der irrationalen Zahlen ist eine Teilmenge der Menge der rationalen Zahlen.', 'Jede reelle Zahl ist auch eine ganze Zahl.']
V = [dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]) for t2, f3 in grid(list(itertools.combinations(TR, 2)), list(itertools.combinations(FA, 3)), n=120)]
T.write(V)

# ---------------------------------------------------------------- 02 Museumsbesuche
T = Alt(P + '02', 'museum-eintritt-gesamteinnahmen-formel', 'Museumsbesuche', ['typ 1', 'formel', 'prozent', 'text-in-term'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', 'Der Eintrittspreis eines bestimmten Museums beträgt für einen Erwachsenen $x$ Euro. Für [[o.gr]] ist dieser Eintrittspreis um [[o.p]] % ermäßigt. Kinder und Jugendliche bezahlen nichts.\n\n'
     'An einem bestimmten Wochenende bezahlen $E$ Personen den Eintrittspreis für Erwachsene und $[[o.S]]$ Personen den ermäßigten Eintrittspreis. Außerdem besuchen $K$ Kinder und $J$ Jugendliche das Museum.\n\n'
     'Kreuzen Sie die Formel an, mit der die Gesamteinnahmen $G$ des Museums aus Eintritten an diesem Wochenende berechnet werden können.', 'Der ermäßigte Preis beträgt $x \\cdot (1 - [[o.q]])$; Kinder und Jugendliche tragen nichts bei.', '[[o.a1A]]')
V = []
for (gr, S), p in grid([('Studierende', 'S'), ('Senior/inn/en', 'P'), ('Lehrlinge', 'L'), ('Präsenzdiener', 'D')], [20, 25, 30, 40, 50, 15, 10, 35]):
    q = dm(p / 100)
    f = dm(1 - p / 100)
    ops = [f'$G = E \\cdot x + {S} \\cdot {f} \\cdot x$', f'$G = E \\cdot x + {S} \\cdot {q} \\cdot x$', f'$G = (E + {S}) \\cdot {f} \\cdot x$', f'$G = E \\cdot x + {S} \\cdot {f} \\cdot x + (K + J) \\cdot x$']
    V.append(dict(gr=gr, S=S, p=p, q=q, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 03 Schulwechsel
T = Alt(P + '03', 'schulwechsel-gleichungen-aus-text', 'Schulwechsel', ['typ 1', 'gleichung', 'text-in-term', 'gleichungssystem'], grade=9, diff=2)
T.mc2('a1', 'AG 2.5', 'An einer bestimmten AHS beschließen gegen Ende der 8. Schulstufe $k$ Schüler/innen, an dieser Schule die Oberstufe zu besuchen. Alle übrigen $m$ Schüler/innen wechseln an eine BHS. Dabei gilt:\n\n'
      '- [[o.anteil]] der Schüler/innen dieser 8. Schulstufe wechselt an eine BHS.\n- Die Anzahl derjenigen, die an dieser Schule die Oberstufe besuchen, ist um $[[o.d]]$ größer als die Anzahl derer, die an eine BHS wechseln.\n\nKreuzen Sie die beiden zutreffenden Gleichungen an.',
      'Insgesamt sind es $k + m$ Schüler/innen; davon ist $m$ der Anteil [[o.anteil2]].', '[[o.a1R1]] und [[o.a1R2]]')
NAME = {3: ('Ein Drittel', 'ein Drittel'), 4: ('Ein Viertel', 'ein Viertel'), 5: ('Ein Fünftel', 'ein Fünftel')}
V = []
for r, d in grid([3, 4, 5], [47, 30, 52, 24, 61, 38]):
    tr = [f'$k + m = {r} \\cdot m$', f'$m = k - {d}$', f'$k = {r - 1} \\cdot m$', f'$k - m = {d}$']
    fa = [f'$k = {r - 1} \\cdot m - {d}$', f'$k = {r} \\cdot m$', f'${r} \\cdot k - m = {d}$', f'$m = k + {d}$', f'$k + m = {r} \\cdot k$']
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=3):
        V.append(dict(anteil=NAME[r][0], anteil2=NAME[r][1], d=d, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 04, 05 im SRDP-Pool
skip(P + '04', 'im-srdp-pool', 'srdp-ag-punkte-und-vektoren-parallelitaet')
skip(P + '05', 'im-srdp-pool', 'srdp-ag-vektoren-im-rechteck-aussagen')

# ---------------------------------------------------------------- 06 Normale Geraden
T = Alt(P + '06', 'normale-gerade-im-raum-durch-punkt', 'Normale Geraden', ['typ 1', 'gerade', 'normal', 'raum'], grade=10, diff=3)
T.mc('a1', 'AG 3.4', 'Gegeben ist die Gerade $g\\colon X = [[o.A]] + s \\cdot [[o.v]]$ mit $s \\in \\mathbb{R}$. Für eine Gerade $n$ gilt:\n\n- $n$ steht normal auf $g$.\n- $n$ schneidet $g$ im Punkt $P = ([[o.P]])$.\n\n'
     'Kreuzen Sie die Parameterdarstellung einer solchen Geraden $n$ an.', '$n$ muss durch $P$ gehen, und ihr Richtungsvektor muss mit $[[o.v]]$ das Skalarprodukt $0$ ergeben.', '$[[o.w]] \\cdot [[o.v]] = 0$, also [[o.a1A]]')
pt = lambda q: ' \\mid '.join(str(x) for x in q)
V = []
for A, v, s0 in grid([(-2, 0, 7), (1, 3, -2), (0, -1, 4), (3, 2, 0), (-1, 5, 1)], [(4, -4, 2), (2, 1, -2), (1, 3, 1), (3, 0, -1), (2, -2, 1)], [1, -1, 2]):
    Pp = tuple(a + s0 * x for a, x in zip(A, v))
    cand = [(v[1], -v[0], 0), (0, v[2], -v[1]), (v[2], 0, -v[0])]
    cand = [c for c in cand if any(c)]
    w = cand[s0 % len(cand)]
    wb = tuple(x + 1 for x in w) if sum(a * b for a, b in zip(tuple(x + 1 for x in w), v)) else tuple(x + 2 for x in w)
    n = lambda Q, d: f'$n\\colon X = {col(*Q)} + t \\cdot {col(*d)}$'
    ops = [n(Pp, w), n(Pp, v), n(A, w), n(Pp, wb)]
    if len(set(ops)) < 4 or A == Pp:
        continue
    V.append(dict(A=col(*A), v=col(*v), P=pt(Pp), w=col(*w), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 07 Zentripetalkraft
T = Alt(P + '07', 'formel-als-funktion-graph-und-wirkung', 'Zentripetalkraft', ['typ 1', 'formel', 'funktion', 'proportionalitaet'], grade=10, diff=2)
T.gap('a1', 'FA 1.8', '[[o.ctx]] Es gilt: $[[o.F]]$\n\nDabei wird [[o.var]] als unabhängige Variable betrachtet, alle anderen Größen sind konstant und positiv.\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Der Graph der Funktion $[[o.fn]]$ ist **(1)**; [[o.verb]] man $[[o.x]]$, so **(2)**.',
      'Überlegen Sie, mit welcher Potenz die Variable $[[o.x]]$ in der Formel vorkommt.', 'Der Graph ist [[o.a1g1a]]; [[o.a1g2a]].')
GRAPH = {'lin': 'eine Halbgerade, die im Ursprung beginnt', 'quad': 'ein im Ursprung beginnender Parabelast', 'inv': 'ein Hyperbelast, der sich beiden Achsen annähert'}
EFF = {'lin': {2: 'verdoppelt sich der Wert', 3: 'verdreifacht sich der Wert'}, 'quad': {2: 'vervierfacht sich der Wert', 3: 'verneunfacht sich der Wert'}, 'inv': {2: 'halbiert sich der Wert', 3: 'sinkt der Wert auf ein Drittel'}}
VERB = {2: 'verdoppelt', 3: 'verdreifacht'}
FORM = [('Bei der Bewegung eines Körpers auf einer Kreisbahn mit dem Radius $r$ und der konstanten Geschwindigkeit $v$ hängt der Betrag der Zentripetalkraft $F$ von der Masse $m$ ab.', 'F = \\frac{m \\cdot v^2}{r}', [('m', 'lin'), ('v', 'quad'), ('r', 'inv')], 'F'),
        ('Die kinetische Energie $E$ eines Körpers hängt von seiner Masse $m$ und seiner Geschwindigkeit $v$ ab.', 'E = \\frac{m \\cdot v^2}{2}', [('m', 'lin'), ('v', 'quad')], 'E'),
        ('Der Druck $p$ hängt von der Kraft $F$ und der Fläche $A$ ab, auf die sie wirkt.', 'p = \\frac{F}{A}', [('F', 'lin'), ('A', 'inv')], 'p'),
        ('Die Stromstärke $I$ hängt von der Spannung $U$ und dem Widerstand $R$ ab.', 'I = \\frac{U}{R}', [('U', 'lin'), ('R', 'inv')], 'I'),
        ('Die elektrische Leistung $P$ hängt von der Stromstärke $I$ und dem Widerstand $R$ ab.', 'P = I^2 \\cdot R', [('I', 'quad'), ('R', 'lin')], 'P')]
V = []
for (ctx, F, vars_, out), c in grid(FORM, [2, 3]):
    for x, typ in vars_:
        others = [t for t in GRAPH if t != typ]
        V.append(dict(ctx=ctx, F=F, var=f'${x}$', fn=out, x=x, verb=VERB[c], a1g1a=GRAPH[typ], a1g1b=GRAPH[others[0]], a1g1c=GRAPH[others[1]],
                      a1g2a=f'{EFF[typ][c]} von ${out}$', a1g2b=f'{EFF[others[0]][c]} von ${out}$', a1g2c=f'{EFF[others[1]][c]} von ${out}$'))
T.write(V)

# ---------------------------------------------------------------- 08 Funktionsgraphen
T = Alt(P + '08', 'funktionstypen-gleichungen-zuordnen', 'Funktionsgraphen', ['typ 1', 'funktionstypen', 'funktionsgleichung', 'zuordnen'], grade=10, diff=1)
T.match('a1', 'FA 1.2', 'Unten stehend sind vier Funktionstypen angegeben sowie sechs Funktionsgleichungen.\n\nOrdnen Sie den vier Funktionstypen jeweils die zugehörige Funktionsgleichung aus A bis F zu.',
        'Achten Sie darauf, wo die Variable $x$ steht: im Exponenten, im Argument einer Winkelfunktion, in einer Potenz oder im Nenner.', '[[o.sol]]')
V = []
for a, b, c in grid([2, 3, Fr(1, 2), 4], [Fr(3, 2), Fr(4, 5), 2, 3], [1, -2, 3, -1]):
    TYP = [('Exponentialfunktion', f'f(x) = {num(a)} \\cdot {num(b)}^x'), ('lineare Funktion', f'f(x) = {num(a)} \\cdot x {"+" if c > 0 else "-"} {abs(c)}'),
           ('Polynomfunktion vom Grad 2', f'f(x) = {num(a)} \\cdot x^2 {"+" if c > 0 else "-"} {abs(c)}'), ('Sinusfunktion', f'f(x) = {num(a)} \\cdot \\sin({num(b)} \\cdot x)'),
           ('Polynomfunktion vom Grad 3', f'f(x) = x^3 {"+" if c > 0 else "-"} ' + ('x' if abs(c) == 1 else f'{abs(c)} \\cdot x')), ('indirekte Proportionalität', f'f(x) = \\frac{{{num(a)}}}{{x}}')]
    for combo in [(0, 1, 2, 3), (0, 1, 2, 3), (0, 2, 3, 4), (1, 3, 4, 5), (0, 1, 3, 5)]:
        rest = [i for i in range(6) if i not in combo]
        d = dict(sol='; '.join(f'{TYP[i][0]}: ${TYP[i][1]}$' for i in combo))
        for n, i in enumerate(combo, 1):
            d[f'a1l{n}'], d[f'a1r{n}'] = TYP[i][0], f'${TYP[i][1]}$'
        d['a1r5'], d['a1r6'] = [f'${TYP[i][1]}$' for i in rest[:2]]
        V.append(d)
T.write(V)

# ---------------------------------------------------------------- 09 im SRDP-Pool
skip(P + '09', 'im-srdp-pool', 'srdp-fa-erloes-und-gewinn-preis-fixkosten')

# ---------------------------------------------------------------- 10 Abfüllmaschinen
T = Alt(P + '10', 'abfuellmaschinen-indirekte-proportionalitaet', 'Abfüllmaschinen', ['typ 1', 'indirekte-proportionalitaet', 'funktionsgleichung', 'kontext'], grade=10, diff=2)
T.mc('a1', 'FA 3.4', 'Werden $[[o.n0]]$ gleich schnell arbeitende [[o.ma]] gleichzeitig eingesetzt, so benötigen sie $[[o.t0]]$ Minuten für [[o.job]].\n\n'
     'Die Funktion $f$ ordnet einer Anzahl $n$ solcher gleichzeitig arbeitender Maschinen die Dauer $f(n)$ zu, die für diese Arbeit benötigt wird ($n \\in \\mathbb{N} \\setminus \\{0\\}$, $f(n)$ in Minuten).\n\nKreuzen Sie die zutreffende Funktionsgleichung an.',
     'Doppelt so viele Maschinen brauchen nur halb so lang: $n \\cdot f(n)$ ist konstant.', '$n \\cdot f(n) = [[o.n0]] \\cdot [[o.t0]] = [[o.c]]$, also [[o.a1A]]')
V = []
for (ma, job), n0, t0 in grid([('Abfüllmaschinen', 'das Befüllen von 6000 Flaschen'), ('Druckmaschinen', 'das Drucken einer Zeitungsauflage'), ('Erntemaschinen', 'das Abernten eines Feldes'), ('Pumpen', 'das Leeren eines Beckens')],
                              [4, 3, 5, 6, 2], [24, 30, 18, 40, 45]):
    c = n0 * t0
    ops = [f'$f(n) = \\frac{{{c}}}{{n}}$', f'$f(n) = {num(Fr(t0, n0))} \\cdot n$', f'$f(n) = \\frac{{{t0}}}{{n}}$', f'$f(n) = {c} \\cdot n$']
    V.append(dict(ma=ma, job=job, n0=n0, t0=t0, c=c, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 11 Grippeerkrankungen
T = Alt(P + '11', 'grippe-taeglicher-prozentsatz', 'Grippeerkrankungen', ['typ 1', 'exponentialfunktion', 'prozent', 'wachstumsfaktor'], grade=10, diff=3)
T.mc('a1', 'FA 5.1', 'Am Abend des [[o.d0]]. [[o.mon]] waren in einem bestimmten Land $[[o.N0]]$ Personen an Grippe erkrankt, am Abend des [[o.d1]]. [[o.mon]] waren es $[[o.N1]]$ Personen. '
     'Modellhaft wird angenommen, dass die Anzahl der Erkrankten von Tag zu Tag um den gleichen Prozentsatz gestiegen ist.\n\nKreuzen Sie diesen Prozentsatz an.', 'Zwischen den beiden Abenden liegen $[[o.n]]$ Tage: $b^{[[o.n]]} = \\frac{[[o.N1]]}{[[o.N0]]}$.',
     '$b = \\left(\\frac{[[o.N1]]}{[[o.N0]]}\\right)^{\\frac{1}{[[o.n]]}} \\approx [[o.b]]$, also [[o.a1A]]')
V = []
for (d0, d1), (N0, N1), mon in grid([(10, 21), (3, 17), (5, 12), (1, 15), (8, 28), (12, 20)], [(2000, 4000), (1500, 4500), (800, 2000), (3000, 5100), (1200, 3000)], ['Februar', 'Jänner', 'März']):
    n = d1 - d0
    q = N1 / N0
    b = q ** (1 / n)
    ops = [round((b - 1) * 100, 2), round((q - 1) / n * 100, 2), round((q ** (1 / (n + 1)) - 1) * 100, 2), round(math.log(q) / n * 100, 2)]
    if len(set(ops)) < 4:
        continue
    pc = lambda x: f'${dm(x)}\\,\\%$'
    V.append(dict(d0=d0, d1=d1, mon=mon, N0=N0, N1=N1, n=n, b=dm(round(b, 4)), a1A=pc(ops[0]), a1B=pc(ops[1]), a1C=pc(ops[2]), a1D=pc(ops[3])))
T.write(V)

# ---------------------------------------------------------------- 12–18 im SRDP-Pool
skip(P + '12', 'im-srdp-pool', 'srdp-fa-eigenschaften-sinusfunktion-parameteraenderung')
skip(P + '13', 'im-srdp-pool', 'srdp-an-relative-aenderung-graph')
skip(P + '14', 'im-srdp-pool', 'srdp-an-rueckgang-population')
skip(P + '15', 'im-srdp-pool', 'srdp-an-erste-ableitung-kettenregel-formel')
skip(P + '16', 'im-srdp-pool', 'srdp-an-ableitungs-und-stammfunktion-aussagen')
skip(P + '17', 'im-srdp-pool', 'srdp-an-ableitungsfunktion-polynom-dritten-grades-extremstellen')
skip(P + '18', 'im-srdp-pool', 'srdp-an-pilzsporen-interpretation')

# ---------------------------------------------------------------- 19 Geschwindigkeitskontrolle
T = Alt(P + '19', 'histogramm-flaeche-absolute-haeufigkeit', 'Geschwindigkeitskontrolle', ['typ 1', 'histogramm', 'absolute-haeufigkeit', 'klassenbreite'], grade=9, diff=2)
T.mc('a1', 'WS 1.1', 'Auf einem Autobahnabschnitt wurden die Geschwindigkeiten von Fahrzeugen gemessen und anschließend ein Histogramm erstellt. Der Flächeninhalt eines Rechtecks entspricht dabei der absoluten Häufigkeit der Geschwindigkeiten in der jeweiligen Klasse.\n\n'
     '| Klasse (in km/h) | [[o.k]] |\n|---|---|---|---|---|\n| Rechteckshöhe | [[o.h]] |\n\nKreuzen Sie die Anzahl derjenigen Fahrzeuge an, die für die Erstellung des Histogramms herangezogen wurden.',
     'Absolute Häufigkeit einer Klasse = Klassenbreite · Rechteckshöhe.', '[[o.calc]] $= [[o.N]]$, also [[o.a1A]]')
V = []
for bounds, hs in grid([(90, 100, 110, 120, 130), (80, 100, 110, 120, 140), (60, 80, 90, 100, 130), (100, 110, 120, 130, 150), (70, 90, 100, 110, 120)],
                       [(Fr(3, 2), 6, 4, Fr(1, 2)), (2, 7, 5, 1), (1, Fr(13, 2), Fr(9, 2), 2), (Fr(5, 2), 8, 3, Fr(3, 2)), (3, 5, 6, 1), (Fr(1, 2), 4, 7, Fr(5, 2)), (1, 3, 8, 2)]):
    ws = [b - a for a, b in zip(bounds, bounds[1:])]
    N = sum(w * h for w, h in zip(ws, hs))
    w1 = sum(hs)
    w2 = 10 * sum(hs)
    w3 = N - ws[0] * hs[0]
    ops = [N, w1, w2, w3]
    if len(set(ops)) < 4 or any(Fr(x).denominator != 1 for x in (N, w3)):
        continue
    k = ' | '.join(f'$\\lbrack {a}; {b})$' for a, b in zip(bounds, bounds[1:]))
    h = ' | '.join(f'${num(x)}$' for x in hs)
    calc = '$' + ' + '.join(f'{w} \\cdot {num(x)}' for w, x in zip(ws, hs)) + '$'
    V.append(dict(k=k, h=h, calc=calc, N=num(N), a1A=f'${num(N)}$ Fahrzeuge', a1B=f'${num(w1)}$ Fahrzeuge', a1C=f'${num(w2)}$ Fahrzeuge', a1D=f'${num(w3)}$ Fahrzeuge'))
T.write(V)

# ---------------------------------------------------------------- 20–24 im SRDP-Pool
skip(P + '20', 'im-srdp-pool', 'srdp-ws-schularbeitspunkte-gesamtmittel')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-median-und-mittel-aussagen')
skip(P + '22', 'im-srdp-pool', 'srdp-ws-weihnachtsgeschenke')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-binomialkoeffizienten-symmetrie')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-erwartungswerte-standardabweichungen-aus-graphen')
