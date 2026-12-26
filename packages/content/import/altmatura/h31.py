"""Altmatura BHS – Teil B BAfEP 2023–2026: Klettern (2023-PT1), Heißer Draht (2024-PT3), Billard, Stadtbibliothek,
Hallgrímskirkja (2026-PT2). Grafikteile werden durch Koordinaten- bzw. Vektorangaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, linreg, r0, r1, r2, r3, r4

seed(31131)
_m = lambda v: v if isinstance(v, str) else dm(v)
vec = lambda x, y: f'\\begin{{pmatrix}} {_m(x)} \\\\ {_m(y)} \\end{{pmatrix}}'
sd = math.radians


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- BAfEP 6 Klettern (2023-PT1)
T = Alt('bhs-2023-PT1-B-BAFEP-klettern', 'klettern-dreiecksflaeche-vektoren-kreisdiagramm-energie', 'Klettern: Dreiecksfläche, Routenvektoren, Kreisdiagramm und Energie',
        ['teil b', 'trigonometrie', 'vektoren', 'kreisdiagramm', 'einheiten'], grade=10, diff=2, mins=20)
T.context = 'Rund ums Klettern in der Kletterhalle werden verschiedene Berechnungen angestellt.'
T.mc('a1', 'B-BAFEP 2.2', 'Eine Kletterwand wird in der Seitenansicht durch zwei Strecken $b = [[o.b]]$ m und $c = [[o.c]]$ m beschrieben, die den Winkel $\\beta = [[o.be]]°$ einschließen; die dritte Seite $f$ des Dreiecks erfüllt $f^2 = c^2 + b^2 - 2 \\cdot c \\cdot b \\cdot \\cos(\\beta)$. Mit welcher Formel berechnet man den Inhalt $A$ der von $f$, $b$ und $c$ begrenzten Fläche, und wie lang ist $f$?',
     'Flächeninhalt eines Dreiecks aus zwei Seiten und dem eingeschlossenen Winkel; $f$ mit dem angegebenen Cosinussatz.', '[[o.a1A]]')
T.mc('b1', 'B-BAFEP 2.1', 'Lilli plant eine Kletterroute vom Punkt $P$ über $Q$ und $R$ zum Punkt $S$ (Koordinaten in Längeneinheiten). Es gilt $\\overrightarrow{PQ} = [[o.pq]]$, $\\overrightarrow{QR} = [[o.qr]]$ und $\\overrightarrow{RS} = [[o.rs]]$. Wie groß sind $|\\overrightarrow{QR}|$ und $\\overrightarrow{PS}$?',
     '$\\overrightarrow{PS} = \\overrightarrow{PQ} + \\overrightarrow{QR} + \\overrightarrow{RS}$; Betrag mit dem Satz des Pythagoras.', '[[o.b1A]]')
T.mc('c1', 'A5 5.1', 'In Kletterhallen ereigneten sich in einem Jahr [[o.u1]] Seilkletterunfälle, [[o.u2]] Boulderunfälle und [[o.u3]] sonstige Unfälle. Wie groß sind die Mittelpunktswinkel der drei Sektoren eines Kreisdiagramms?',
     'Mittelpunktswinkel = Anteil an der Gesamtzahl · 360°.', '[[o.c1A]]')
T.mc('d1', 'A1 1.3', 'David verbraucht beim Klettern [[o.kc]] kcal in [[o.mi]] min. 1 cm³ eines Softdrinks führt dem Körper [[o.cal]] cal zu. David trinkt [[o.tage]] Tage lang jeden Tag [[o.L]] L dieses Softdrinks. Wie lange müsste er klettern, um diese Energiemenge zu verbrauchen?',
     '1 L = 1000 cm³ und 1 kcal = 1000 cal. Gesamtenergie in kcal bestimmen und durch den Verbrauch pro Minute dividieren.', '[[o.d1A]]')
V = []
for (b, c, be), (pq, qr, rs), (u1, u2, u3), (kc, mi, cal, tage, L) in grid([(4.2, 3.1, 128), (5.0, 3.6, 115), (3.8, 2.9, 135), (4.6, 4.0, 110), (5.4, 3.2, 122)],
                                                                        [((0, 1.8), (2, 1.2), (-1.5, 1.5)), ((1, 2), (1.5, 0.5), (-1, 2)), ((0.5, 1.5), (2.5, 1), (-2, 1.5)), ((0, 2.4), (1.8, 0.6), (-1.2, 1.8))],
                                                                        [(53, 119, 14), (48, 102, 20), (61, 130, 9), (40, 95, 25)], [(130, 15, 400, 7, 1.5), (150, 20, 420, 5, 1), (120, 15, 380, 7, 0.5), (140, 10, 450, 3, 2)]):
    f = math.sqrt(b * b + c * c - 2 * b * c * math.cos(sd(be)))
    A = lambda s: f'$A = \\frac{{b \\cdot c \\cdot \\{s}(\\beta)}}{{2}}$'
    ps = (round(pq[0] + qr[0] + rs[0], 2), round(pq[1] + qr[1] + rs[1], 2))
    tot = u1 + u2 + u3
    ang = [u * 360 / tot for u in (u1, u2, u3)]
    E = tage * L * 1000 * cal / 1000
    h = E / kc * mi / 60
    deg = lambda xs: '; '.join(f'{nm}: $\\approx {r1(x)}°$' for nm, x in zip(['Seilklettern', 'Bouldern', 'Sonstige'], xs))
    o = dict(b=dm(b), c=dm(c), be=be, pq=vec(*pq), qr=vec(*qr), rs=vec(*rs), u1=u1, u2=u2, u3=u3, kc=kc, mi=mi, cal=cal, tage=tage, L=de(L))
    o.update(four('a1', f'{A("sin")}; $f \\approx {r2(f)}$ m', [f'{A("cos")}; $f \\approx {r2(f)}$ m', f'$A = b \\cdot c \\cdot \\sin(\\beta)$; $f \\approx {r2(f)}$ m',
                                                                f'{A("sin")}; $f \\approx {r2(math.sqrt(b * b + c * c + 2 * b * c * math.cos(sd(be))))}$ m', f'{A("sin")}; $f \\approx {r2(math.sqrt(b * b + c * c))}$ m']))
    o.update(four('b1', f'$|\\overrightarrow{{QR}}| \\approx {r2(math.hypot(*qr))}$ LE; $\\overrightarrow{{PS}} = {vec(*ps)}$',
                  [f'$|\\overrightarrow{{QR}}| \\approx {r2(abs(qr[0]) + abs(qr[1]))}$ LE; $\\overrightarrow{{PS}} = {vec(*ps)}$', f'$|\\overrightarrow{{QR}}| \\approx {r2(math.hypot(*qr))}$ LE; $\\overrightarrow{{PS}} = {vec(-ps[0], -ps[1])}$',
                   f'$|\\overrightarrow{{QR}}| \\approx {r2(math.hypot(*qr))}$ LE; $\\overrightarrow{{PS}} = {vec(round(pq[0] + qr[0] - rs[0], 2), round(pq[1] + qr[1] - rs[1], 2))}$', f'$|\\overrightarrow{{QR}}| \\approx {r2(qr[0] ** 2 + qr[1] ** 2)}$ LE; $\\overrightarrow{{PS}} = {vec(*ps)}$']))
    o.update(four('c1', deg(ang), [deg([u * 100 / tot for u in (u1, u2, u3)]), deg([u * 180 / tot for u in (u1, u2, u3)]), deg([u * 360 / (u1 + u2) for u in (u1, u2, u3)])]))
    o.update(four('d1', f'rund {de(round(h, 2))} Stunden', [f'rund {de(round(h * 60, 2))} Stunden', f'rund {de(round(h / 1000, 3))} Stunden', f'rund {de(round(h / tage, 2))} Stunden', f'rund {de(round(E / kc / 60, 2))} Stunden']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- BAfEP 9 Heißer Draht (2024-PT3)
T = Alt('bhs-2024-PT3-B-BAFEP-heißer draht', 'heisser-draht-vektorkette-laenge-normalvektoren', 'Heißer Draht: Vektorkette, Drahtlänge und normale Vektoren',
        ['teil b', 'vektoren', 'betrag', 'skalarprodukt'], grade=10, diff=2, mins=15)
T.context = 'Beim Spiel „Heißer Draht“ muss man eine Schlaufe einen gebogenen Draht entlangführen, ohne ihn zu berühren. Im Werkunterricht biegen Kinder Drähte in verschiedene Formen (Angaben in cm).'
T.mc('a1', 'B-BAFEP 2.1', 'Timons Draht führt vom Punkt $A = [[o.A]]$ durch Aneinanderreihen der Vektoren [[o.ts]] (in dieser Reihenfolge) zum Punkt $B$. Wie lang ist das Drahtstück von $A$ nach $B$, und welche der Vektoren $\\vec{t}_1$ bis $\\vec{t}_5$ haben mit $\\vec{t}_6$ das Skalarprodukt $0$?',
     'Drahtlänge = Summe der Beträge aller Vektoren. Skalarprodukt $0$ bedeutet: die Vektoren stehen normal aufeinander.', '[[o.a1A]]')
T.mc('b1', 'B-BAFEP 2.1', 'Sabines Draht führt vom Punkt $P = [[o.P]]$ geradlinig zu einem Punkt $S$ und dann weiter zum Punkt $Q = [[o.Q]]$. Es gilt $\\vec{s}_1 = \\overrightarrow{PS}$ und $\\vec{s}_2 = \\overrightarrow{SQ}$. Welche Aussage trifft auf jeden Fall zu?',
     'Unabhängig von der Lage von $S$ führt der Weg $P \\to S \\to Q$ insgesamt von $P$ nach $Q$.', '[[o.b1A]]')
STEPS = [(0, 3), (3, 0), (0, -2), (4, 4), (2, 0), (0, -5), (3, 5), (2, 0), (1, -3), (0, 2), (-2, 0), (3, -3), (0, 4), (5, 0), (2, 2)]
V = []
for _ in range(60):
    ts = [R.choice(STEPS) for _ in range(9)]
    t6 = ts[5]
    perp = [i + 1 for i in range(5) if ts[i][0] * t6[0] + ts[i][1] * t6[1] == 0]
    if not perp or len(perp) == 5:
        continue
    A = (R.randint(0, 3), R.randint(1, 4))
    L = sum(math.hypot(*t) for t in ts)
    par = [i + 1 for i in range(5) if ts[i][0] * t6[1] - ts[i][1] * t6[0] == 0]
    nm = lambda ids: ', '.join(f'$\\vec{{t}}_{i}$' for i in ids) if ids else 'keiner'
    others = [i + 1 for i in range(5) if i + 1 not in perp]
    P = (R.randint(1, 4), R.randint(2, 6))
    dq = R.choice([4, 5, 6, 8])
    Q = (P[0] + dq, P[1])
    o = dict(A=f'({A[0]} \\mid {A[1]})', ts=', '.join(f'$\\vec{{t}}_{i + 1} = {vec(*t)}$' for i, t in enumerate(ts)), P=f'({P[0]} \\mid {P[1]})', Q=f'({Q[0]} \\mid {Q[1]})')
    o.update(four('a1', f'$\\approx {r2(L)}$ cm; {nm(perp)}', [f'$\\approx {r2(L)}$ cm; {nm(par)}' if par != perp else f'$\\approx {r2(L)}$ cm; {nm(others)}',
                                                                f'$\\approx {r2(math.hypot(sum(t[0] for t in ts), sum(t[1] for t in ts)))}$ cm; {nm(perp)}',
                                                                f'$\\approx {r2(sum(abs(t[0]) + abs(t[1]) for t in ts))}$ cm; {nm(perp)}' if abs(sum(abs(t[0]) + abs(t[1]) for t in ts) - L) > 0.01 else f'$\\approx {r2(L + 3)}$ cm; {nm(perp)}',
                                                                f'$\\approx {r2(L)}$ cm; {nm(others)}']))
    o.update(four('b1', f'$\\vec{{s}}_1 + \\vec{{s}}_2 = {vec(dq, 0)}$', [f'$|\\vec{{s}}_1| + |\\vec{{s}}_2| < {dq}$', f'$\\vec{{s}}_1 + \\vec{{s}}_2 = {vec(0, 0)}$', f'$\\vec{{s}}_1 - \\vec{{s}}_2 = {vec(dq, 0)}$', '$|\\vec{s}_1| = |\\vec{s}_2| = 1$']))
    if o.get('a1A'):
        V.append(o)
T.write(V)

# ---------------------------------------------------------------- BAfEP 7 Billard (2026-PT2)
T = Alt('bhs-2026-PT2-B-BAFEP-billard', 'billard-vektoren-winkel-reflexion', 'Billard: Streckenlänge, Winkel zwischen Vektoren und Reflexion',
        ['teil b', 'vektoren', 'betrag', 'winkel', 'skalarprodukt'], grade=10, diff=2, mins=15)
T.context = 'Auf einem rechteckigen Billardtisch werden Kugeln mit einem Queue gestoßen (Ansicht von oben, Koordinaten in cm). In den Eckpunkten $A$, $B$, $C$ und $D$ befinden sich Taschen.'
T.mc('a1', 'B-BAFEP 2.1', 'Es gilt $A = (0 \\mid 0)$ und $C = [[o.C]]$. Tarik stößt eine Kugel im Punkt $S$ an; sie bewegt sich geradlinig zum Eckpunkt $C$, wobei $\\overrightarrow{SC} = [[o.sc]]$ gilt. Wo liegt $S$, und welche Strecke legt die Kugel zurück?',
     '$S = C - \\overrightarrow{SC}$; Streckenlänge $= |\\overrightarrow{SC}|$.', '[[o.a1A]]')
T.mc('a2', 'B-BAFEP 2.1', 'Nach einem Stoß bewegen sich zwei Kugeln in Richtung der Vektoren $\\vec{a} = [[o.va]]$ und $\\vec{b} = [[o.vb]]$. Wie groß ist der Winkel $\\alpha$, den $\\vec{a}$ und $\\vec{b}$ einschließen?',
     '$\\cos(\\alpha) = \\frac{\\vec{a} \\cdot \\vec{b}}{|\\vec{a}| \\cdot |\\vec{b}|}$', '[[o.a2A]]')
T.mc('b1', 'B-BAFEP 2.1', 'Eine Kugel rollt in Richtung $\\vec{c}$ zum [[o.rand]] Rand des Tisches, prallt dort ab (Einfallswinkel = Ausfallswinkel) und bewegt sich in Richtung $\\vec{d} = \\begin{pmatrix} d_1 \\\\ d_2 \\end{pmatrix}$ weiter, wobei $|\\vec{c}| = |\\vec{d}|$. Wie lauten die Koordinaten von $\\vec{c}$?',
     'Beim Abprallen an einem Rand ändert sich nur die Koordinate normal zum Rand: Sie wechselt das Vorzeichen.', '[[o.b1A]]')
V = []
for (Cx, Cy), sc, (va, vb), rand in grid([(254, 127), (224, 112), (284, 142), (200, 100)], [(74, 107), (120, 60), (90, 95), (150, 40), (60, 100)],
                                         [((-13, -20), (25, -5)), ((10, 15), (-20, 8)), ((-8, 18), (12, 10)), ((15, -6), (5, 20)), ((-20, -5), (6, -18))], ['unteren', 'oberen', 'rechten', 'linken']):
    S = (Cx - sc[0], Cy - sc[1])
    if S[0] <= 0 or S[1] <= 0:
        continue
    ls = math.hypot(*sc)
    dot = va[0] * vb[0] + va[1] * vb[1]
    al = math.degrees(math.acos(dot / (math.hypot(*va) * math.hypot(*vb))))
    hor = rand in ('unteren', 'oberen')
    ok = '$\\vec{c} = \\begin{pmatrix} d_1 \\\\ -d_2 \\end{pmatrix}$' if hor else '$\\vec{c} = \\begin{pmatrix} -d_1 \\\\ d_2 \\end{pmatrix}$'
    wr = ['$\\vec{c} = \\begin{pmatrix} -d_1 \\\\ d_2 \\end{pmatrix}$' if hor else '$\\vec{c} = \\begin{pmatrix} d_1 \\\\ -d_2 \\end{pmatrix}$', '$\\vec{c} = \\begin{pmatrix} -d_1 \\\\ -d_2 \\end{pmatrix}$', '$\\vec{c} = \\begin{pmatrix} d_2 \\\\ d_1 \\end{pmatrix}$']
    o = dict(C=f'({Cx} \\mid {Cy})', sc=vec(*sc), va=vec(*va), vb=vec(*vb), rand=rand)
    o.update(four('a1', f'$S = ({S[0]} \\mid {S[1]})$; Strecke $\\approx {r2(ls)}$ cm', [f'$S = ({Cx + sc[0]} \\mid {Cy + sc[1]})$; Strecke $\\approx {r2(ls)}$ cm', f'$S = ({sc[0]} \\mid {sc[1]})$; Strecke $\\approx {r2(ls)}$ cm',
                                                                                    f'$S = ({S[0]} \\mid {S[1]})$; Strecke $= {sc[0] + sc[1]}$ cm', f'$S = ({S[0]} \\mid {S[1]})$; Strecke $\\approx {r2(math.hypot(Cx, Cy))}$ cm']))
    o.update(four('a2', f'$\\alpha \\approx {r2(al)}°$', [f'$\\alpha \\approx {r2(180 - al)}°$', f'$\\alpha \\approx {r2(math.degrees(math.acos(max(-1, min(1, dot / (math.hypot(*va) ** 2 + math.hypot(*vb) ** 2))))))}°$', f'$\\alpha \\approx {r2(abs(math.degrees(math.atan2(va[1], va[0]) + math.atan2(vb[1], vb[0]))) % 180)}°$', f'$\\alpha \\approx {r2(90 - al if al < 90 else al - 90)}°$']))
    o.update(four('b1', ok, wr))
    if all(o.get(k) for k in ('a1A', 'a2A', 'b1A')):
        V.append(o)
T.write(V)

# ---------------------------------------------------------------- BAfEP 8 Stadtbibliothek (2026-PT2)
T = Alt('bhs-2026-PT2-B-BAFEP-stadtbibliothek', 'stadtbibliothek-verlaengerungen-venn-exponentielle-regression', 'Stadtbibliothek: Verlängerungen, Venn-Diagramm und Regression',
        ['teil b', 'baumdiagramm', 'erwartungswert', 'mengen', 'exponentielle-regression'], grade=11, diff=3, mins=20)
T.context = 'In einer Stadtbibliothek können Bücher, Spiele und DVDs entlehnt werden.'
T.mc('a1', 'B-BAFEP 5.2', 'Die Entlehnfrist eines Buches kann höchstens 2-mal verlängert werden. Am Ende der 1. Frist wird mit [[o.p1]] % verlängert; wurde verlängert, so wird am Ende der 2. Frist mit [[o.p2]] % nochmals verlängert. $X$ ist die Anzahl der Verlängerungen. Wie groß sind $P(X = 1)$ und $E(X)$?',
     'Pfadregeln im Baumdiagramm: $P(X = 1) = p_1 \\cdot (1 - p_2)$, $P(X = 2) = p_1 \\cdot p_2$; $E(X) = \\sum x_i \\cdot P(X = x_i)$.', '[[o.a1A]]')
T.mc('b1', 'B-BAFEP 1.1', '$S$, $D$ und $B$ sind die Mengen der Personen, die Spiele, DVDs bzw. Bücher entlehnen. [[o.p1n]] entlehnt [[o.p1d]] [[o.p2n]] entlehnt [[o.p2d]] In welchen Mengen befinden sich die beiden Personen?',
     'Übersetzen Sie „sowohl … als auch“ in einen Durchschnitt, „aber nicht“ in eine Differenzmenge.', '[[o.b1A]]')
T.mc('c1', 'B-BAFEP 5.1', 'Anzahl der entlehnten Medien: [[o.tab]]. Die Entwicklung soll durch $f(t) = a \\cdot b^t$ ($t = 0$ für [[o.y0]]) beschrieben werden. Welche Gleichung liefert die exponentielle Regression, und welches Vorzeichen hat die Steigung einer linearen Regressionsfunktion für die Einnahmen, wenn deren Korrelationskoeffizient $r > 0$ ist?',
     'Exponentielle Regression mit Technologie; bei $r > 0$ ist die Steigung der Regressionsgeraden positiv (Einheit: GE pro Jahr).', '[[o.c1A]]')
PERS = [('Gustav', 'sowohl Bücher als auch Spiele, aber keine DVDs.', '(B \\cap S) \\setminus D'), ('Evelyn', 'Spiele, aber keine DVDs und keine Bücher.', 'S \\setminus (D \\cup B)'),
        ('Hanna', 'Bücher und DVDs, aber keine Spiele.', '(B \\cap D) \\setminus S'), ('Ali', 'DVDs oder Bücher, aber keine Spiele.', '(D \\cup B) \\setminus S'),
        ('Lena', 'alle drei Arten von Medien.', 'B \\cap D \\cap S'), ('Timo', 'nur Bücher.', 'B \\setminus (D \\cup S)')]
ALLS = [p[2] for p in PERS]
DATA = [(2015, [34000, 35500, 38000, 41300, 44100]), (2016, [21000, 22300, 23900, 25100, 27000]), (2017, [52000, 53800, 56900, 59000, 62500]), (2014, [12800, 13900, 14600, 15900, 17300])]
V = []
for (p1, p2), (pa, pb), (y0, ys) in grid([(43, 23), (38, 30), (50, 20), (35, 25), (45, 18)], [(a, b) for a in range(6) for b in range(6) if a != b], DATA):
    q1, q2 = p1 / 100, p2 / 100
    P1, P2 = q1 * (1 - q2), q1 * q2
    E = P1 + 2 * P2
    ts = list(range(5))
    k, d = linreg(ts, [math.log(y) for y in ys])
    a, b = math.exp(d), math.exp(k)
    kl, dl = linreg(ts, ys)
    A_, B_ = PERS[pa], PERS[pb]
    o = dict(p1=p1, p2=p2, p1n=A_[0], p1d=A_[1], p2n=B_[0], p2d=B_[1], tab='; '.join(f'{y0 + t}: {et(y, 0)}' for t, y in zip(ts, ys)), y0=y0)
    o.update(four('a1', f'$P(X = 1) = {r4(P1)}$; $E(X) = {r4(E)}$', [f'$P(X = 1) = {r4(q1)}$; $E(X) = {r4(q1 + 2 * q2)}$', f'$P(X = 1) = {r4(P1)}$; $E(X) = {r4(P1 + P2)}$', f'$P(X = 1) = {r4(q1 * q2)}$; $E(X) = {r4(q1 * q2 + 2 * P1)}$', f'$P(X = 1) = {r4(P1)}$; $E(X) = 1$']))
    o.update(four('b1', f'{A_[0]}: ${A_[2]}$; {B_[0]}: ${B_[2]}$', [f'{A_[0]}: ${B_[2]}$; {B_[0]}: ${A_[2]}$'] + [f'{A_[0]}: ${x}$; {B_[0]}: ${B_[2]}$' for x in R.sample([s for s in ALLS if s not in (A_[2], B_[2])], 2)]))
    o.update(four('c1', f'$f(t) \\approx {et(a, 0)} \\cdot {r4(b)}^t$; die Steigung ist positiv.', [f'$f(t) \\approx {et(a, 0)} \\cdot {r4(b)}^t$; die Steigung ist negativ.',
                                                                                                    f'$f(t) \\approx {et(dl, 0)} \\cdot {r4(1 + kl / dl)}^t$; die Steigung ist positiv.' if abs(dl - a) > 1 else f'$f(t) \\approx {et(a, 0)} \\cdot {r4(b + 0.01)}^t$; die Steigung ist positiv.',
                                                                                                    f'$f(t) \\approx {r1(kl)} \\cdot t + {et(dl, 0)}$; die Steigung ist positiv.']))
    if all(o.get(k_) for k_ in ('a1A', 'b1A', 'c1A')):
        o['c1A'] = o['c1A'].replace(f'{et(a, 0)}', f'{et(a, 0)}')
        V.append(o)
T.write(V)

# ---------------------------------------------------------------- BAfEP 9 Hallgrímskirkja (2026-PT2)
T = Alt('bhs-2026-PT2-B-BAFEP-hallgr mskirkja', 'hallgrimskirkja-wechselkurs-geometrische-folge', 'Hallgrímskirkja: Wechselkurs und geometrische Folgen',
        ['teil b', 'einheiten', 'geometrische-folge', 'rekursion'], grade=10, diff=2, mins=15)
T.context = 'Die Hallgrímskirkja in Reykjavík ist das größte Kirchengebäude Islands. Zu beiden Seiten des Kirchturms stehen je 32 Betonpfeiler, die an Basaltsäulen erinnern sollen.'
T.mc('a1', 'A1 1.3', 'Ein Ticket für den Aufzug auf den Kirchturm kostete [[o.pr]] Isländische Kronen (ISK); in einem Jahr wurden [[o.n]] Tickets verkauft. Es gilt 1 Euro = [[o.k]] ISK. Wie hoch waren die Einnahmen in Millionen Euro?',
     'Einnahmen in ISK berechnen, durch den Wechselkurs dividieren und in Millionen umrechnen.', '[[o.a1A]]')
T.mc('b1', 'B-BAFEP 3.2', 'Rechts vom Kirchturm ist der 1. Pfeiler [[o.h1]] m und der 32. Pfeiler [[o.h32]] m hoch. Die Höhen sollen durch eine monoton fallende geometrische Folge $(a_n)$ angenähert werden. Wie lautet ein rekursives Bildungsgesetz, und wie hoch ist der [[o.m]]. Pfeiler?',
     '$a_{32} = a_1 \\cdot q^{31}$, also $q = \\sqrt[31]{\\frac{a_{32}}{a_1}}$; rekursiv: $a_{n+1} = a_n \\cdot q$.', '[[o.b1A]]')
T.mc('b2', 'B-BAFEP 3.2', 'Die Pfeiler sind symmetrisch um den Turm angeordnet, sodass die Höhen links vom Turm durch die monoton steigende geometrische Folge $b_n = b_1 \\cdot q_b^{n-1}$ beschrieben werden (rechts: $a_n = a_1 \\cdot q_a^{n-1}$). Welche Zuordnung ist richtig?',
     'Links beginnt man beim niedrigsten Pfeiler; die Folge wird „rückwärts“ durchlaufen.', '[[o.b2A]]')
V = []
for (pr, n, k), (h1, h32), m in grid([(1000, 271000, 136), (1200, 254000, 140), (900, 310000, 132), (1100, 288000, 150), (1000, 265000, 145)], [(45, 5), (42, 6), (48, 4), (40, 5), (50, 8)], [10, 12, 20, 8, 15]):
    rev = pr * n / k / 1e6
    q = (h32 / h1) ** (1 / 31)
    am = h1 * q ** (m - 1)
    o = dict(pr=et(pr, 0), n=et(n, 0), k=k, h1=h1, h32=h32, m=m)
    o.update(four('a1', f'rund {de(round(rev, 2))} Millionen Euro', [f'rund {de(round(pr * n * k / 1e6, 2))} Millionen Euro', f'rund {de(round(rev * 1000, 2))} Millionen Euro', f'rund {de(round(pr * n / 1e6, 2))} Millionen Euro']))
    rec = lambda qq: f'$a_{{n+1}} = a_n \\cdot {r4(qq)}$, $a_1 = {h1}$'
    o.update(four('b1', f'{rec(q)}; Höhe $\\approx {r2(am)}$ m', [f'{rec(q)}; Höhe $\\approx {r2(h1 * q ** m)}$ m', f'{rec((h32 / h1) ** (1 / 32))}; Höhe $\\approx {r2(h1 * ((h32 / h1) ** (1 / 32)) ** (m - 1))}$ m',
                                                               f'$a_{{n+1}} = a_n - {r4((h1 - h32) / 31)}$, $a_1 = {h1}$; Höhe $\\approx {r2(h1 - (h1 - h32) / 31 * (m - 1))}$ m']))
    o.update(four('b2', '$b_1 = a_{32}$, $q_b = \\frac{1}{q_a}$', ['$b_1 = \\frac{1}{a_1}$, $q_b = \\frac{1}{q_a}$', '$b_1 = a_{32}$, $q_b = -q_a$', '$b_1 = \\frac{1}{a_1}$, $q_b = -q_a$']))
    V.append(o)
T.write(V)
