"""Altmatura AHS, 1. Nebentermin 2023 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2
from t1lib import frac, col, poly

seed(23021)
P = 'ahs-2023-PT2-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))

# ---------------------------------------------------------------- 01 Ganze Zahlen und irrationale Zahlen
T = Alt(P + '01', 'zahlen-ganz-irrational-vorzeichen-zuordnen', 'Ganze Zahlen und irrationale Zahlen', ['typ 1', 'zahlenmengen', 'irrationale-zahlen', 'ganze-zahlen'], grade=9, diff=2)
T.match('a1', 'AG 1.1', 'Gegeben sind vier Eigenschaften von Zahlen sowie sechs Zahlen.\n\nOrdnen Sie den vier Eigenschaften jeweils die Zahl mit dieser Eigenschaft aus A bis F zu.',
        'Vereinfachen Sie jeden Term: Quadrate von Wurzeln sind ganzzahlig, eine Wurzel aus einer Nicht-Quadratzahl ist irrational.', '[[o.sol]]')
V = []
for n, m, k in grid([10, 5, 7, 3, 6, 11, 13], [10, 4, 6, 3, 5], [1, 2, 3]):
    if math.isqrt(n) ** 2 == n or k >= math.sqrt(n):
        continue
    cat = {'negative ganze Zahl': [f'$-\\sqrt{{{m * m}}}$', f'$-(\\sqrt{{{n}}})^2$'],
           'negative irrationale Zahl': [f'${k} - \\sqrt{{{n}}}$', f'$-\\frac{{\\sqrt{{{n}}}}}{{2}}$'],
           'positive ganze Zahl': [f'$(-\\sqrt{{{n}}})^2$', f'$\\sqrt{{{m * m}}}$'],
           'positive irrationale Zahl': [f'$\\sqrt{{{n}}} : 2$', f'$\\sqrt{{{n}}} - {k}$']}
    dis = [f'${m}^{{-2}}$', f'$2 : (-{m})$' if m % 2 else f'$3 : (-{m})$', f'$\\frac{{{m}}}{{{m + 3}}}$']
    for pick in range(2):
        d, sol = {}, []
        for i, (c, opts) in enumerate(cat.items(), 1):
            x = opts[(pick + i) % 2]
            d[f'a1l{i}'], d[f'a1r{i}'] = c, x
            sol.append(f'{c}: {x}')
        dd = R.sample(dis, 2)
        d['a1r5'], d['a1r6'] = dd
        d['sol'] = '; '.join(sol)
        V.append(d)
T.write(V)

# ---------------------------------------------------------------- 02 Taxifahrt
T = Alt(P + '02', 'taxi-nachtaufschlag-kostenformel', 'Taxifahrt', ['typ 1', 'formel', 'prozent', 'text-in-term'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', 'Bei einem bestimmten Taxiunternehmen setzt sich der Tagestarif aus einer Grundgebühr $G$ und einer Gebühr $K$ pro Kilometer zurückgelegter Strecke zusammen. '
     'Für eine Fahrt, die [[o.wann]] beginnt, ist ein Aufschlag von [[o.p]] % auf den Tagestarif zu entrichten.\n\nEin Fahrgast steigt [[o.bsp]] in ein Taxi dieses Unternehmens ein und fährt damit eine Strecke von $S$ Kilometern.\n\n'
     'Kreuzen Sie die Gleichung an, mit der die gesamten Fahrtkosten $F$ für diese Fahrt berechnet werden können.', 'Der Tagestarif ist $G + S \\cdot K$; ein Aufschlag von [[o.p]] % bedeutet Multiplikation mit $[[o.f]]$.', '[[o.a1A]]')
V = []
for (wann, bsp), p in grid([('nachts zwischen 20:00 Uhr und 6:00 Uhr', 'um 22:00 Uhr'), ('an einem Sonn- oder Feiertag', 'an einem Feiertag'), ('nachts zwischen 22:00 Uhr und 5:00 Uhr', 'um 23:30 Uhr'),
                            ('am Silvesterabend nach 18:00 Uhr', 'am Silvesterabend um 20:00 Uhr')], [30, 20, 25, 50, 40, 15]):
    f = dm(1 + p / 100)
    q = dm(p / 100)
    V.append(dict(wann=wann, bsp=bsp, p=p, f=f, a1A=f'$F = {f} \\cdot (G + S \\cdot K)$', a1B=f'$F = G + {f} \\cdot S \\cdot K$', a1C=f'$F = {q} \\cdot (G + S \\cdot K)$', a1D=f'$F = (G + S \\cdot K) + {p}$'))
T.write(V)

# ---------------------------------------------------------------- 03, 04 im SRDP-Pool
skip(P + '03', 'im-srdp-pool', 'srdp-ag-apfelsaft-orangensaft-gleichungssystem')
skip(P + '04', 'im-srdp-pool', 'srdp-ag-quader-vektor-zwischen-eckpunkten')

# ---------------------------------------------------------------- 05 Vektor und Gerade
T = Alt(P + '05', 'vektor-normal-auf-gerade-erkennen', 'Vektor und Gerade', ['typ 1', 'normalvektor', 'gerade', 'skalarprodukt'], grade=10, diff=2)
T.mc('a1', 'AG 3.5', 'Gegeben ist die Gerade $g\\colon [[o.g]]$ in $\\mathbb{R}^2$.\n\nKreuzen Sie diejenigen Punkte $A$ und $B$ an, für die der Vektor $\\overrightarrow{AB}$ normal auf die Gerade $g$ steht.',
     'Ein Richtungsvektor von $g$ ist $[[o.r]]$. $\\overrightarrow{AB}$ steht normal auf $g$, wenn das Skalarprodukt mit dem Richtungsvektor $0$ ist.', '$\\overrightarrow{AB} = [[o.ab]]$ und $[[o.ab]] \\cdot [[o.r]] = 0$, also [[o.a1A]]')
pt = lambda q: f'({q[0]} \\mid {q[1]})'
V = []
for (k, d), A, t in grid([(1, 0), (2, 1), (-1, 3), (Fr(1, 2), 2), (3, -1), (-2, 0), (Fr(-1, 3), 1)], [(1, 4), (-2, 1), (0, 3), (2, -1), (-1, -2)], [1, 2, -1, -2]):
    r = (k.denominator if isinstance(k, Fr) else 1, k.numerator if isinstance(k, Fr) else k)
    nv = (-r[1] * t, r[0] * t)
    g = f'y = {"" if k == 1 else ("-" if k == -1 else frac(k) + " \\cdot ")}x' + (f' + {d}' if d > 0 else (f' - {-d}' if d < 0 else ''))
    B = (A[0] + nv[0], A[1] + nv[1])
    W = [(r[0] * t, r[1] * t), (nv[0], -nv[1]) if nv[1] else (nv[0] + 1, 1), (nv[1], nv[0]) if (nv[1], nv[0]) != (r[0] * t, r[1] * t) else (nv[0] + 1, nv[1])]
    ops = [f'$A = {pt(A)}$, $B = {pt(B)}$'] + [f'$A = {pt(A)}$, $B = {pt((A[0] + w[0], A[1] + w[1]))}$' for w in W]
    if len(set(ops)) < 4 or any(w[0] * r[0] + w[1] * r[1] == 0 for w in W):
        continue
    V.append(dict(g=g, r=col(*r), ab=col(*nv), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 06 im SRDP-Pool
skip(P + '06', 'im-srdp-pool', 'srdp-ag-dreieck-winkelfunktionen-seitenverhaeltnisse')

# ---------------------------------------------------------------- 07 Exponentialfunktionen
T = Alt(P + '07', 'exponentialfunktion-eigenschaften-jedenfalls', 'Exponentialfunktionen', ['typ 1', 'exponentialfunktion', 'monotonie', 'kruemmung'], grade=10, diff=2)
T.mc2('a1', 'FA 5.3', 'Gegeben ist eine Exponentialfunktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ der Form $f(x) = a \\cdot b^x$ mit $a, b \\in \\mathbb{R}$ und [[o.cond]].\n\nKreuzen Sie die beiden Aussagen an, die auf jede Exponentialfunktion dieser Form zutreffen.',
      'Überlegen Sie, wie $a$ und $b$ Vorzeichen, Monotonie und Krümmung bestimmen. Testen Sie gegebenenfalls mit Beispielen wie $2^x$ und $0{,}5^x$.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
CASES = {'gen': '$a > 0$, $b > 0$ und $b \\neq 1$', 'up': '$a > 0$ und $b > 1$', 'down': '$a > 0$ und $0 < b < 1$', 'neg': '$a < 0$ und $b > 1$'}
for case, cond in CASES.items():
    S = {'f hat keine Nullstellen.': True, 'f hat mindestens eine lokale Extremstelle.': False, 'Der Graph von f hat einen Wendepunkt.': False,
         'Der Graph von f schneidet die senkrechte Achse im Punkt (0 | a).': True}
    S['f ist streng monoton steigend.'] = case == 'up'
    S['f ist streng monoton fallend.'] = case in ('down', 'neg')
    S['Der Graph von f ist positiv gekrümmt (linksgekrümmt).'] = case in ('gen', 'up', 'down')
    S['Der Graph von f ist negativ gekrümmt (rechtsgekrümmt).'] = case == 'neg'
    S['Der Graph von f nähert sich für x → ∞ der x-Achse.'] = case == 'down'
    S['Für alle x gilt f(x) > 0.'] = case != 'neg'
    tex = lambda s: s.replace(' f ', ' $f$ ').replace('f hat', '$f$ hat').replace('f ist', '$f$ ist').replace('(0 | a)', '$(0 \\mid a)$').replace('x → ∞', '$x \\to \\infty$').replace('f(x) > 0', '$f(x) > 0$').replace('alle x', 'alle $x$')
    tr = [tex(s) for s, v in S.items() if v]
    fa = [tex(s) for s, v in S.items() if not v]
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=12):
        V.append(dict(cond=cond, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 08 Beschleunigung
T = Alt(P + '08', 'gleichmaessige-beschleunigung-geschwindigkeitsgraph', 'Beschleunigung', ['typ 1', 'lineare-funktion', 'beschleunigung', 'geschwindigkeit'], grade=9, diff=1)
T.mc('a1', 'FA 2.2', 'Ein Fahrzeug bewegt sich mit einer Geschwindigkeit von $[[o.v0]]$ m/s auf einer geradlinigen Strecke vorwärts. Ab dem Zeitpunkt $t = 0$ [[o.verb]] es $[[o.T]]$ s lang gleichmäßig mit $[[o.a]]$ m/s². Die Richtung der Bewegung bleibt unverändert.\n\n'
     'Die Funktion $v$ beschreibt die Geschwindigkeit des Fahrzeugs (in m/s) nach $t$ Sekunden im Zeitintervall $\\lbrack 0; [[o.T]] \\rbrack$.\n\nKreuzen Sie die zutreffende Beschreibung des Graphen von $v$ an.',
     'Bei gleichmäßiger Beschleunigung ist $v$ linear: $v(t) = v_0 [[o.pm]] a \\cdot t$.', '$v(t) = [[o.v0]] [[o.pm]] [[o.a]] \\cdot t$, also [[o.a1A]]')
V = []
for v0, a, T_, br in grid([20, 15, 10, 25, 30, 12], [3, 2, 4, Fr(3, 2), Fr(5, 2)], [5, 4, 6, 3], [False, True]):
    sg = -1 if br else 1
    vT = v0 + sg * a * T_
    if vT <= 0:
        continue
    seg = lambda y0, y1: f'Strecke von $(0 \\mid {num(y0)})$ nach $({T_} \\mid {num(y1)})$'
    ops = [seg(v0, vT), seg(0, a * T_), seg(v0, v0 + sg * a), seg(v0, v0 - sg * a * T_)]
    if len(set(ops)) < 4 or v0 - sg * a * T_ < 0:
        ops[3] = seg(v0 + sg * a * T_, v0)
    if len(set(ops)) < 4:
        continue
    V.append(dict(v0=v0, a=num(a), T=T_, verb='bremst' if br else 'beschleunigt', pm='-' if br else '+', a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 09, 10 im SRDP-Pool
skip(P + '09', 'im-srdp-pool', 'srdp-fa-bedingung-zwei-nullstellen')
skip(P + '10', 'im-srdp-pool', 'srdp-fa-anzahl-nullstellen-luecken')

# ---------------------------------------------------------------- 11 Verdoppelungszeit
T = Alt(P + '11', 'verdoppelungen-pro-stunde-wachstumsfaktor-zuordnen', 'Verdoppelungszeit', ['typ 1', 'exponentialfunktion', 'verdopplungszeit', 'wachstumsfaktor'], grade=10, diff=2)
T.match('a1', 'FA 5.5', 'Die Anzahl der Bakterien von sechs Bakterienkulturen wächst jeweils exponentiell, die Verdoppelungszeiten sind unterschiedlich. Die Anzahl wird durch $N_i(t) = N_i(0) \\cdot b_i^t$ modelliert ($t$ in Stunden).\n\n'
        'Ordnen Sie den vier Aussagen über die Verdoppelungszeiten jeweils die zugehörige Funktionsgleichung aus A bis F zu.', 'Verdoppelt sich die Anzahl $k$-mal pro Stunde, so wird sie in einer Stunde mit $2^k$ multipliziert.', '[[o.sol]]')
KS = [(Fr(1, 2), 'verdoppelt sich alle 2 Stunden', '\\sqrt{2}'), (1, 'verdoppelt sich 1-mal pro Stunde', '2'), (2, 'verdoppelt sich 2-mal pro Stunde', '4'), (3, 'verdoppelt sich 3-mal pro Stunde', '8'),
      (4, 'verdoppelt sich 4-mal pro Stunde', '16'), (5, 'verdoppelt sich 5-mal pro Stunde', '32')]
DIS = ['1{,}5', '3', '6', '10', '12', '0{,}5']
V = []
for combo in itertools.combinations(range(len(KS)), 4):
    for order in range(3):
        sel = [KS[i] for i in combo]
        sel = sel[order:] + sel[:order]
        rest = [x[2] for i, x in enumerate(KS) if i not in combo] + DIS
        dd = R.sample(rest, 2)
        d = dict(sol='; '.join(f'{s[1]}: $b = {s[2]}$' for s in sel))
        for i, s in enumerate(sel, 1):
            d[f'a1l{i}'], d[f'a1r{i}'] = f'Die Anzahl der Bakterien {s[1]}.', f'$N(t) = N(0) \\cdot {s[2]}^t$'
        d['a1r5'], d['a1r6'] = [f'$N(t) = N(0) \\cdot {x}^t$' for x in dd]
        V.append(d)
T.write(V)

# ---------------------------------------------------------------- 12–19 im SRDP-Pool
skip(P + '12', 'im-srdp-pool', 'srdp-fa-periodenlaenge-parameter-c-bestimmen')
skip(P + '13', 'im-srdp-pool', 'srdp-an-bitcoin-relative-aenderung')
skip(P + '14', 'im-srdp-pool', 'srdp-an-mittlere-geschwindigkeit-parameter')
skip(P + '15', 'im-srdp-pool', 'srdp-an-stammfunktion-sinusfunktion-parameter-b')
skip(P + '16', 'im-srdp-pool', 'srdp-an-integral-aus-wertetabelle')
skip(P + '17', 'im-srdp-pool', 'srdp-an-eigenschaften-polynomfunktion-zwei-extremstellen')
skip(P + '18', 'im-srdp-pool', 'srdp-an-integral-und-flaecheninhalt-zuordnen')
skip(P + '19', 'im-srdp-pool', 'srdp-ws-datenliste-verschiebung-kennzahlen')

# ---------------------------------------------------------------- 20 Geburtenzahl
T = Alt(P + '20', 'wert-ueber-durchschnitt-folgerungen', 'Geburtenzahl', ['typ 1', 'arithmetisches-mittel', 'eigenschaften', 'interpretation'], grade=9, diff=3)
T.mc2('a1', 'WS 1.4', 'In einer Regionalzeitung ist folgender Satz zu lesen:\n\n„Im Jahr [[o.y]] lag [[o.was]] über dem durchschnittlichen Wert des [[o.n]]-jährigen Zeitraums von [[o.y0]] bis [[o.y1]].“\n\n'
      'Kreuzen Sie die beiden Aussagen an, die unter Verwendung dieses Satzes jedenfalls getroffen werden können.', 'Liegt ein Wert über dem Mittelwert von $n$ Werten, so ist die Summe dieser $n$ Werte kleiner als das $n$-Fache des Wertes. Mindestens ein Wert liegt unter dem Mittelwert.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for (was, kurz), n, y in grid([('die Anzahl der Geburten im Bezirk', 'die Anzahl der Geburten'), ('die Anzahl der Nächtigungen im Ort', 'die Anzahl der Nächtigungen'), ('die Niederschlagsmenge in der Stadt', 'die Niederschlagsmenge'),
                               ('die Anzahl der Unfälle im Bezirk', 'die Anzahl der Unfälle')], [4, 5, 3, 6], [2019, 2023, 2021]):
    y0, y1 = y - n, y - 1
    K = kurz[0].upper() + kurz[1:]
    tr = [f'Der Gesamtwert im Zeitraum von {y0} bis {y1} war niedriger als das {n}-Fache des Wertes im Jahr {y}.', f'{K} war in mindestens einem Jahr des Zeitraums von {y0} bis {y1} niedriger als im Jahr {y}.',
          f'{K} war in höchstens {n - 1} Jahren des Zeitraums von {y0} bis {y1} höher als im Jahr {y}.']
    fa = [f'{K} war im Jahr {y} höher als in jedem Jahr des Zeitraums von {y0} bis {y1}.', f'{K} war in mindestens einem Jahr des Zeitraums von {y0} bis {y1} höher als im Jahr {y}.',
          f'{K} war in mindestens zwei Jahren des Zeitraums von {y0} bis {y1} niedriger als im Jahr {y}.', f'Der Median der Werte von {y0} bis {y1} lag unter dem Wert des Jahres {y}.',
          f'{K} ist von {y0} bis {y} jedes Jahr gestiegen.']
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=3):
        V.append(dict(was=was, n=n, y=y, y0=y0, y1=y1, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 21, 22 im SRDP-Pool
skip(P + '21', 'im-srdp-pool', 'srdp-ws-gluecksspiel')
skip(P + '22', 'im-srdp-pool', 'srdp-ws-eissalon')

# ---------------------------------------------------------------- 23 Wahrscheinlichkeit eines Ereignisses
T = Alt(P + '23', 'wahrscheinlichkeit-mindestens-k-folgerungen', 'Wahrscheinlichkeit eines Ereignisses', ['typ 1', 'zufallsvariable', 'gegenereignis', 'wahrscheinlichkeit'], grade=11, diff=3)
T.mc2('a1', 'WS 3.1', 'Ein Zufallsexperiment wird $n$-mal durchgeführt ($n \\in \\mathbb{N}$ mit $n \\geq [[o.n0]]$). Die Zufallsvariable $X$ gibt an, wie oft ein bestimmtes Ereignis bei diesen $n$ Durchführungen eintritt. '
      'Die Wahrscheinlichkeit, dass dieses Ereignis mindestens $[[o.k]]$-mal eintritt, beträgt $[[o.p]]$ %.\n\nKreuzen Sie die beiden Aussagen an, die jedenfalls zutreffen.',
      'Es gilt $P(X \\geq [[o.k]]) = [[o.pd]]$. Das Gegenereignis ist $X \\leq [[o.km]]$.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for k, p in grid([10, 8, 5, 12, 6, 4], [35, 20, 40, 15, 30, 25]):
    q = 100 - p
    pd, qd = dm(p / 100), dm(q / 100)
    tr = [f'$P(X < {k}) = {qd}$', f'$P(X \\leq {k - 1}) = {qd}$', f'$P(X < {k - 1}) \\leq {qd}$', f'$P(X \\leq {k}) \\geq {qd}$', f'$P(X > {k - 1}) = {pd}$']
    fa = [f'$P(X \\leq {k}) = {pd}$', '$P(X = 0) = 0$', f'$P(X > {k + 1}) > {pd}$', f'$P(X \\geq {k + 1}) = {pd}$', f'$P(X \\leq {k - 1}) = {pd}$', f'$P(X < {k}) = {pd}$']
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=2):
        V.append(dict(n0=k + 2, k=k, p=p, pd=pd, km=k - 1, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 24 im SRDP-Pool
skip(P + '24', 'im-srdp-pool', 'srdp-ws-qualitaetssicherung-formel-mit-n')
