"""Altmatura AHS, 2. Nebentermin 2024 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Koordinaten als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2
from t1lib import frac, col, poly

seed(24031)
P = 'ahs-2024-PT3-1-'

# ---------------------------------------------------------------- 01 Zahlenmengen
T = Alt(P + '01', 'zahlenmengen-intervalle-reell-rational', 'Zahlenmengen', ['typ 1', 'zahlenmengen', 'rationale-zahlen', 'reelle-zahlen'], grade=9, diff=2)
T.mc2('a1', 'AG 1.1', 'Gegeben sind die Mengen $A = \\{x \\in \\mathbb{R} \\mid [[o.a]] < x < [[o.b]]\\}$ und $B = \\{y \\in \\mathbb{Q} \\mid [[o.a]] < y < [[o.b]]\\}$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Jede rationale Zahl ist reell, aber nicht umgekehrt. Prüfen Sie Summen, Produkte und Quadrate mit Zahlen nahe an den Intervallgrenzen.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for (a, b), pick in grid([(-1, 0), (0, 1), (-1, 1), (1, 2), (-2, -1), (-2, 0), (0, 3), (-3, -1)], range(6)):
    hasint = any(a < z < b for z in range(a, b + 1))
    prod = (a, b) in [(0, 1), (-1, 1)]
    sq = (a, b) in [(0, 1), (-1, 1)]
    S = [('Jedes Element von $B$ ist auch Element von $A$.', True), ('$A$ und $B$ sind jeweils eine Teilmenge der komplexen Zahlen.', True),
         ('$B$ enthält unendlich viele Elemente.', True),
         ('$A$ und $B$ enthalten jeweils ganze Zahlen.', hasint), ('Das Produkt zweier Elemente aus $B$ liegt in jedem Fall in $A$.', prod),
         ('Das Quadrat jedes Elements von $A$ liegt in $A$.', sq), ('Die Summe zweier Elemente aus $B$ liegt in jedem Fall in $A$.', False),
         ('Jedes Element von $A$ ist auch Element von $B$.', False), ('$A$ enthält nur rationale Zahlen.', False), ('$A$ und $B$ enthalten gleich viele Elemente, die irrational sind.', False)]
    tr = [s for s, v in S if v]
    fa = [s for s, v in S if not v]
    R.shuffle(tr)
    R.shuffle(fa)
    V.append(dict(a=a, b=b, a1R1=tr[0], a1R2=tr[1], a1F1=fa[0], a1F2=fa[1], a1F3=fa[2]))
T.write(V)

# ---------------------------------------------------------------- 02 Kasten kippen
T = Alt(P + '02', 'kasten-kippen-maximale-hoehe-term', 'Kasten kippen', ['typ 1', 'formel', 'pythagoras', 'term'], grade=9, diff=3)
T.mc('a1', 'AG 2.1', 'Ein Kasten mit der Höhe $h$ (in cm) und einer Tiefe von [[o.d]] cm soll in einem Zimmer mit der Raumhöhe $H$ (in cm) durch Hochkippen aufgestellt werden. '
     'Beim Kippen dreht sich der Kasten um eine untere Kante; dabei soll ein Abstand zur Zimmerdecke von [[o.a]] cm eingehalten werden.\n\nKreuzen Sie den Term an, mit dem die maximale Höhe $h$ des Kastens für jede Raumhöhe $H \\geq [[o.Hmin]]$ cm berechnet werden kann.',
     'Beim Kippen ist die Diagonale der Seitenfläche (Höhe $h$, Tiefe [[o.d]] cm) am höchsten aufgerichtet. Sie darf höchstens $H - [[o.a]]$ lang sein.', '$h^2 + [[o.d]]^2 = (H - [[o.a]])^2$, also [[o.a1A]]')
V = []
for d, a, form in grid([50, 40, 60, 45, 55, 35, 65], [2, 3, 5, 4], range(2)):
    ok = f'$h = \\sqrt{{(H - {a})^2 - {d}^2}}$' if form == 0 else f'$h = \\sqrt{{(H - {a})^2 - {d * d}}}$'
    V.append(dict(d=d, a=a, Hmin=d + a, a1A=ok, a1B=f'$h = \\sqrt{{H^2 - {d}^2}} - {a}$', a1C=f'$h = \\sqrt{{(H - {a})^2 + {d}^2}}$', a1D=f'$h = H - {a} - {d}$'))
T.write(V)

# ---------------------------------------------------------------- 03 Vektoren im Drehzylinder
T = Alt(P + '03', 'vektor-drehzylinder-punkte-mantel', 'Vektoren im Drehzylinder', ['typ 1', 'vektor', 'raum', 'koordinaten'], grade=10, diff=2)
T.mc('a1', 'AG 3.2', 'Gegeben ist ein [[o.h]] cm hoher Drehzylinder. Der Durchmesser der Grundfläche beträgt [[o.dm]] cm, der Mittelpunkt der Grundfläche liegt im Koordinatenursprung, die Grundfläche liegt in der $xy$-Ebene, der Zylinder liegt oberhalb davon.\n\n'
     'Der Punkt $A$ liegt auf dem Rand der Grundfläche [[o.Atxt]]. Der Punkt $B$ liegt auf dem Rand der Deckfläche [[o.Btxt]].\n\nKreuzen Sie den Vektor $\\overrightarrow{AB}$ an.',
     'Bestimmen Sie zuerst die Koordinaten von $A$ und $B$ (Radius $= [[o.r]]$ cm, Deckfläche in der Höhe [[o.h]] cm). Dann gilt $\\overrightarrow{AB} = B - A$.', '$A = ([[o.A]])$, $B = ([[o.B]])$, also [[o.a1A]]')
pos = {'xp': ('auf der positiven $x$-Achse', (1, 0)), 'xm': ('auf der negativen $x$-Achse', (-1, 0)), 'yp': ('auf der positiven $y$-Achse', (0, 1)), 'ym': ('auf der negativen $y$-Achse', (0, -1))}
posB = {'xp': 'senkrecht über der positiven $x$-Achse', 'xm': 'senkrecht über der negativen $x$-Achse', 'yp': 'senkrecht über der positiven $y$-Achse', 'ym': 'senkrecht über der negativen $y$-Achse'}
pt = lambda v: ' \\mid '.join(str(x) for x in v)
V = []
for (r, h), pa, pb in grid([(2, 6), (3, 5), (2, 7), (4, 5), (3, 8), (1, 4)], list(pos), list(pos)):
    if pa == pb:
        continue
    A = (pos[pa][1][0] * r, pos[pa][1][1] * r, 0)
    B = (pos[pb][1][0] * r, pos[pb][1][1] * r, h)
    v = tuple(b - a for a, b in zip(A, B))
    w1 = tuple(a - b for a, b in zip(A, B))
    w2 = tuple(a + b for a, b in zip(A, B))
    w3 = (v[0], v[1], 2 * r) if 2 * r != h else (v[0], v[1], h + r)
    V.append(dict(h=h, dm=2 * r, r=r, Atxt=pos[pa][0], Btxt=posB[pb], A=pt(A), B=pt(B),
                  a1A=f'$\\overrightarrow{{AB}} = {col(*v)}$', a1B=f'$\\overrightarrow{{AB}} = {col(*w1)}$', a1C=f'$\\overrightarrow{{AB}} = {col(*w2)}$', a1D=f'$\\overrightarrow{{AB}} = {col(*w3)}$'))
T.write(V)

# ---------------------------------------------------------------- 04 Koordinaten zweier Punkte
skip(P + '04', 'im-srdp-pool', 'srdp-ag-koordinaten-zweier-punkte-aus-vektor')

# ---------------------------------------------------------------- 05 Geradengleichungen
T = Alt(P + '05', 'identische-geraden-punkt-richtungsvektor', 'Geradengleichungen', ['typ 1', 'gerade', 'parameterdarstellung', 'lagebeziehung'], grade=10, diff=2)
T.gap('a1', 'AG 3.4', 'Gegeben sind die zwei Geraden $g$ und $h$ in $\\mathbb{R}^3$:\n\n$g\\colon X = [[o.P]] + t \\cdot [[o.v]]$ mit $t \\in \\mathbb{R}$\n\n$h\\colon X = B + u \\cdot \\vec{h}$ mit $u \\in \\mathbb{R}$\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Für **(1)** und **(2)** sind $g$ und $h$ ident.',
      '$h$ ist ident mit $g$, wenn $B$ auf $g$ liegt und $\\vec{h}$ ein Vielfaches des Richtungsvektors von $g$ ist.', 'Es gilt [[o.a1g1a]] (mit $t = [[o.t]]$) und [[o.a1g2a]] (das $[[o.k]]$-Fache des Richtungsvektors).')
V = []
for Pp, vv, t, k in grid([(2, 5, 1), (1, -2, 3), (0, 4, -1), (3, 0, 2), (-1, 1, 4)], [(6, 0, -4), (2, 1, -3), (4, -2, 2), (3, 3, 0), (-2, 4, 1)], [1, -2, 2, 3], [Fr(-3, 2), Fr(1, 2), -1, 2, Fr(3, 2)]):
    B = tuple(p + t * x for p, x in zip(Pp, vv))
    hv = tuple(x * k for x in vv)
    if any(Fr(x).denominator != 1 for x in hv):
        continue
    hv = tuple(int(x) for x in hv)
    Bw1 = tuple(x * t for x in vv)  # nur Vielfaches des Richtungsvektors
    Bw2 = tuple(p - x for p, x in zip(Pp, vv[::-1]))
    hw1 = (hv[0], hv[1] + 1, hv[2]) if hv[1] + 1 != 0 or hv[0] or hv[2] else (hv[0], 1, hv[2] + 1)
    hw2 = tuple(-x for x in vv[::-1]) if vv[::-1] != vv else (vv[0] + 1, vv[1], vv[2])
    par = lambda u, w: all(u[i] * w[j] == u[j] * w[i] for i in range(3) for j in range(3))
    if any(par(tuple(b - p for b, p in zip(Bw, Pp)), vv) for Bw in (Bw1, Bw2)) or par(hw1, vv) or par(hw2, vv):
        continue
    V.append(dict(P=col(*Pp), v=col(*vv), t=t, k=frac(k), a1g1a=f'$B = {col(*B)}$', a1g1b=f'$B = {col(*Bw1)}$', a1g1c=f'$B = {col(*Bw2)}$',
                  a1g2a=f'$\\vec{{h}} = {col(*hv)}$', a1g2b=f'$\\vec{{h}} = {col(*hw1)}$', a1g2c=f'$\\vec{{h}} = {col(*hw2)}$'))
T.write(V)

# ---------------------------------------------------------------- 06 Hochstein
skip(P + '06', 'im-srdp-pool', 'srdp-ag-hochstein-steigungswinkel')

# ---------------------------------------------------------------- 07 Leistung von Windkraftanlagen
T = Alt(P + '07', 'windkraft-leistung-formel-faktoren', 'Leistung von Windkraftanlagen', ['typ 1', 'formel', 'potenzfunktion', 'mehrere-veraenderliche'], grade=10, diff=3)
T.mc2('a1', 'FA 1.8', 'Die Leistung $P$ von Windkraftanlagen hängt von der Dichte $\\varrho$ der Luft, vom Radius $r$ der Rotorblätter und von der Windgeschwindigkeit $v$ ab. Es gilt:\n\n'
      '$P = \\frac{\\varrho \\cdot r^2 \\cdot \\pi \\cdot v^3}{2}$ mit $\\varrho, r, v \\in \\mathbb{R}^+$\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Die Leistung ändert sich um den Faktor $a \\cdot b^2 \\cdot c^3$, wenn $\\varrho$ mit $a$, $r$ mit $b$ und $v$ mit $c$ multipliziert wird.', '[[o.a1R1]] und [[o.a1R2]]')
FR = {Fr(1, 2): 'halb so hoher', 2: 'doppelter', 3: '3-facher', Fr(3, 4): 'um 25 % geringerer'}


def stmt(a, b, c, claim):
    parts = []
    if a != 1:
        parts.append(f'{FR[a]} Dichte')
    if b != 1:
        parts.append(f'{FR[b]} Radius')
    if c != 1:
        parts.append(f'{FR[c]} Windgeschwindigkeit')
    same = [n for n, f in (('Dichte', a), ('Radius', b), ('Windgeschwindigkeit', c)) if f == 1]
    pre = 'Bei ' + ' und '.join(parts).replace('doppelter Radius', 'doppeltem Radius').replace('3-facher Radius', '3-fachem Radius').replace('halb so hoher Radius', 'halb so großem Radius').replace('um 25 % geringerer Radius', 'um 25 % kleinerem Radius')
    tail = ' bei gleicher ' + ' und gleichem '.join(same) if same else ''
    tail = tail.replace('gleicher Radius', 'gleichem Radius').replace('gleichem Windgeschwindigkeit', 'gleicher Windgeschwindigkeit').replace('gleichem Dichte', 'gleicher Dichte')
    if claim == 1:
        word = 'gleich hoch'
    elif claim > 1:
        word = f'${frac(claim)}$-mal so hoch' if Fr(claim).denominator == 1 else f'${dm(float(claim))}$-mal so hoch'
    else:
        word = f'nur das ${frac(claim)}$-Fache'
    return f'{pre} ist die Leistung{tail} {word}.'


cands = []
for a in [1, Fr(1, 2), 2, Fr(3, 4)]:
    for b in [1, 2, 3, Fr(1, 2)]:
        for c in [1, 2, 3, Fr(1, 2)]:
            if (a, b, c).count(1) == 3 or (a, b, c).count(1) == 0:
                continue
            f = Fr(a) * Fr(b) ** 2 * Fr(c) ** 3
            cands.append((a, b, c, f))
V = []
for i in range(400):
    tr = R.sample(cands, 2)
    fa = R.sample([x for x in cands if x not in tr], 3)
    S_t = [stmt(a, b, c, f) for a, b, c, f in tr]
    S_f = []
    for a, b, c, f in fa:
        wrong = R.choice([Fr(a) * Fr(b) * Fr(c), Fr(a) * Fr(b) ** 2 * Fr(c) ** 2, Fr(a) * Fr(b) * Fr(c) ** 3, Fr(a) * Fr(b) ** 3 * Fr(c) ** 2])
        if wrong == f or Fr(wrong).denominator not in (1, 2, 4, 8):
            break
        S_f.append(stmt(a, b, c, wrong))
    if len(S_f) < 3:
        continue
    V.append(dict(a1R1=S_t[0], a1R2=S_t[1], a1F1=S_f[0], a1F2=S_f[1], a1F3=S_f[2]))
T.write(V)

# ---------------------------------------------------------------- 08 Eigenschaften von Funktionen
T = Alt(P + '08', 'funktionstypen-f-von-x-plus-h-zuordnen', 'Eigenschaften von Funktionen', ['typ 1', 'funktionstypen', 'exponentialfunktion', 'lineare-funktion'], grade=10, diff=3)
T.match('a1', 'FA 1.9', 'Gegeben sind eine Zahl $[[o.p]] > 1$ und vier Funktionsgleichungen.\n\nOrdnen Sie den vier Funktionsgleichungen jeweils die für alle $x, h \\in \\mathbb{R}$ geltende Gleichung aus A bis F zu.',
        'Setzen Sie $x + h$ in die Funktionsgleichung ein und formen Sie so um, dass $f(x)$ sichtbar wird.', '[[o.sol]]')
V = []
for p in ['a', 'b', 'c', 'k']:
    pool = [(f'f(x) = x + {p}', 'f(x + h) = f(x) + h'), (f'f(x) = {p}^x', f'f(x + h) = f(x) \\cdot {p}^h'), (f'f(x) = {p} \\cdot x', f'f(x + h) = f(x) + {p} \\cdot h'),
            (f'f(x) = {p}', 'f(x + h) = f(x)'), (f'f(x) = {p} - x', 'f(x + h) = f(x) - h'), (f'f(x) = -{p} \\cdot x', f'f(x + h) = f(x) - {p} \\cdot h'),
            (f'f(x) = {p}^{{-x}}', f'f(x + h) = f(x) \\cdot {p}^{{-h}}'), (f'f(x) = 2 \\cdot {p}^x', f'f(x + h) = f(x) \\cdot {p}^h')]
    extra = ['f(x + h) = f(x) \\cdot h', f'f(x + h) = f(x) + {p}', f'f(x + h) = f(x) + {p}^h', 'f(x + h) = f(x) + 2 \\cdot h']
    for combo in itertools.combinations(range(len(pool)), 4):
        sel = [pool[i] for i in combo]
        rights = [s[1] for s in sel]
        if len(set(rights)) < 4:
            continue
        rest = [pool[i][1] for i in range(len(pool)) if i not in combo and pool[i][1] not in rights] + extra
        rest = list(dict.fromkeys(rest))
        R.shuffle(rest)
        d = dict(p=p, sol='; '.join(f'${l}$: ${r}$' for l, r in sel))
        for i, (l, r) in enumerate(sel, 1):
            d[f'a1l{i}'] = f'${l}$'
            d[f'a1r{i}'] = f'${r}$'
        d['a1r5'], d['a1r6'] = f'${rest[0]}$', f'${rest[1]}$'
        V.append(d)
T.write(V)

# ---------------------------------------------------------------- 09–15 im SRDP-Pool
skip(P + '09', 'im-srdp-pool', 'srdp-fa-eigenschaften-linearer-funktionen-steigungsvergleich')
skip(P + '10', 'im-srdp-pool', 'srdp-fa-nullstellen-extremstellen-moeglich')
skip(P + '11', 'im-srdp-pool', 'srdp-fa-brutpaare-verdopplungszeit')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-parameter-einer-winkelfunktion-lueckentext')
skip(P + '13', 'im-srdp-pool', 'srdp-an-kontostand-prozentuelle-abnahme')
skip(P + '14', 'im-srdp-pool', 'srdp-an-differenzenquotient-punkt-q')
skip(P + '15', 'im-srdp-pool', 'srdp-an-differenzieren-summenregel')

# ---------------------------------------------------------------- 16 Ableitungsfunktion und Stammfunktion
T = Alt(P + '16', 'funktion-ableitung-stammfunktion-zuordnen', 'Ableitungsfunktion und Stammfunktion', ['typ 1', 'ableitungsfunktion', 'stammfunktion', 'zusammenhang'], grade=11, diff=2)
T.mc('a1', 'AN 3.2', 'Von den drei Funktionen $p$, $q$ und $r$ mit\n\n$p(x) = [[o.p]]$, $q(x) = [[o.q]]$, $r(x) = [[o.r]]$\n\nist eine die differenzierbare Funktion $f$, eine ihre Ableitungsfunktion $f\'$ und eine eine Stammfunktion $F$ von $f$.\n\nKreuzen Sie die zutreffende Zuordnung an.',
     'Gesucht ist eine Kette $F \\to f \\to f\'$, bei der jede Funktion die Ableitung der vorherigen ist.', '[[o.a1A]], denn $F\' = f$ und $(f)\' = f\'$.')
fam = []
for k in [1, 2, 3]:
    ks = '' if k == 1 else f'{k}'
    fam.append((f'-\\cos({ks}x)' if k == 1 else f'-\\frac{{1}}{{{k}}} \\cdot \\cos({k}x)', f'\\sin({ks}x)', f'{ks}{" \\cdot " if ks else ""}\\cos({ks}x)'))
    fam.append((f'\\sin({ks}x)' if k == 1 else f'\\frac{{1}}{{{k}}} \\cdot \\sin({k}x)', f'\\cos({ks}x)', f'-{ks}{" \\cdot " if ks else ""}\\sin({ks}x)'))
for k in [2, 3, 4]:
    fam.append((f'\\frac{{1}}{{{k}}} \\cdot e^{{{k}x}}', f'e^{{{k}x}}', f'{k} \\cdot e^{{{k}x}}'))
for cs in [(1, 0, -3, 1), (2, -3, 0, 4), (1, -6, 0, 0), (-1, 3, 2, 0)]:
    f = [c * (3 - i) for i, c in enumerate(cs[:3])]
    d = [c * (2 - i) for i, c in enumerate(f[:2])]
    fam.append((poly(list(cs)), poly(f), poly(d)))
V = []
names = ['p', 'q', 'r']
for (F, f, d), perm in grid(fam, list(itertools.permutations(range(3)))):
    funcs = [None] * 3
    for role, slot in zip((F, f, d), perm):
        funcs[slot] = role
    iF, i_f, id_ = perm
    opt = lambda a, b, c: f'$f = {names[b]}$, $f\' = {names[c]}$, $F = {names[a]}$'
    wrong = [p3 for p3 in itertools.permutations(range(3)) if p3 != perm]
    R.shuffle(wrong)
    V.append(dict(p=funcs[0], q=funcs[1], r=funcs[2], a1A=opt(iF, i_f, id_), a1B=opt(*wrong[0]), a1C=opt(*wrong[1]), a1D=opt(*wrong[2])))
T.write(V)

# ---------------------------------------------------------------- 17, 18 im SRDP-Pool
skip(P + '17', 'im-srdp-pool', 'srdp-an-ableitungsfunktion-vierten-grades-sattelpunkt')
skip(P + '18', 'im-srdp-pool', 'srdp-an-integral-abschnittsweise-linear-ergaenzen')

# ---------------------------------------------------------------- 19 Produktbeurteilung
T = Alt(P + '19', 'produktbeurteilung-anteile-zweier-tabellen', 'Produktbeurteilung', ['typ 1', 'prozent', 'tabelle', 'gewichtetes-mittel'], grade=9, diff=3)
T.mc('a1', 'WS 1.3', 'Im Zuge der Einführung eines neuen Produkts wurden in [[o.o1]] und [[o.o2]] Personen im Alter von 20 bis 60 Jahren über ihre Meinung zu diesem Produkt befragt.\n\n'
     'Tabelle 1 gibt die Aufteilung aller befragten Personen nach Alter und Ort an:\n\n| | 20- bis unter 40-Jährige | 40- bis 60-Jährige |\n|---|---|---|\n| [[o.o1]] | [[o.s11]] % | [[o.s12]] % |\n| [[o.o2]] | [[o.s21]] % | [[o.s22]] % |\n\n'
     'Tabelle 2 gibt an, welcher Anteil der jeweiligen Gruppe das Produkt mit „Sehr gut“ beurteilt hat (z. B. haben [[o.q11]] % aller befragten 20- bis unter 40-Jährigen aus [[o.o1]] das Produkt mit „Sehr gut“ beurteilt):\n\n'
     '| | 20- bis unter 40-Jährige | 40- bis 60-Jährige |\n|---|---|---|\n| [[o.o1]] | [[o.q11]] % | [[o.q12]] % |\n| [[o.o2]] | [[o.q21]] % | [[o.q22]] % |\n\n'
     'Kreuzen Sie an, wie viel Prozent aller befragten Personen das Produkt mit „Sehr gut“ beurteilt haben.',
     'Gewichten Sie jeden Anteil aus Tabelle 2 mit dem Anteil der Gruppe aus Tabelle 1 und addieren Sie.', '[[o.calc]] $= [[o.res]]$, also [[o.a1A]]')
V = []
orte = [('Wien', 'Linz'), ('Graz', 'Salzburg'), ('Innsbruck', 'Klagenfurt'), ('Linz', 'St. Pölten')]
for (o1, o2), sh, qs in grid(orte, [(26, 25, 27, 22), (30, 20, 28, 22), (24, 26, 21, 29), (35, 15, 30, 20), (22, 28, 25, 25)],
                             [(15, 12, 18, 32), (20, 10, 14, 30), (12, 24, 16, 8), (25, 15, 10, 40), (18, 22, 30, 12)]):
    res = sum(s * q for s, q in zip(sh, qs)) / 100
    w1 = sum(qs) / 4
    w2 = sum(s * q for s, q in zip(sh, qs[::-1])) / 100
    w3 = (sh[0] * qs[0] + sh[1] * qs[1]) / (sh[0] + sh[1])
    opts = [res, w1, w2, w3]
    if len({round(x, 2) for x in opts}) < 4:
        continue
    pc = lambda x: f'$' + dm(round(x, 2)) + '\\,\\%$'
    calc = '$' + ' + '.join(f'{dm(s / 100)} \\cdot {dm(q / 100)}' for s, q in zip(sh, qs)) + '$'
    V.append(dict(o1=o1, o2=o2, s11=sh[0], s12=sh[1], s21=sh[2], s22=sh[3], q11=qs[0], q12=qs[1], q21=qs[2], q22=qs[3], calc=calc, res=dm(round(res / 100, 4)),
                  a1A=pc(res), a1B=pc(w1), a1C=pc(w2), a1D=pc(w3)))
T.write(V)

# ---------------------------------------------------------------- 20–24 im SRDP-Pool
skip(P + '20', 'im-srdp-pool', 'srdp-ws-kennzahlen-terme-zuordnen')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-temperaturen-boxplot-kennzahlen')
skip(P + '22', 'im-srdp-pool', 'srdp-ws-lieblingslied')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-wahrscheinlichkeitsverteilung-summe-ungleich-eins')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-medikament-ereignis-beschreiben')
