"""Altmatura AHS, Haupttermin 2024 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Koordinaten als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2
from t1lib import frac, col, poly

seed(24011)
P = 'ahs-2024-PT1-1-'

# ---------------------------------------------------------------- 01 Vergleich zweier Mengen
T = Alt(P + '01', 'mengen-natuerlich-rational-vergleich', 'Vergleich zweier Mengen', ['typ 1', 'zahlenmengen', 'teilmenge', 'rationale-zahlen'], grade=9, diff=2)
T.mc2('a1', 'AG 1.1', 'Die Menge $A = \\{x \\in \\mathbb{N} \\mid [[o.m]] < x < [[o.M]]\\}$ ist eine Teilmenge der natürlichen Zahlen und die Menge $B = \\{x \\in \\mathbb{Q} \\mid [[o.m]] < x < [[o.M]]\\}$ ist eine Teilmenge der rationalen Zahlen.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Schreiben Sie die Elemente von $A$ auf. Zwischen zwei verschiedenen rationalen Zahlen liegen immer unendlich viele weitere rationale Zahlen.', '$A = \\{[[o.Al]]\\}$; zutreffend sind: [[o.a1R1]] und [[o.a1R2]]')
V = []
for m, M in [(1, 8), (2, 9), (0, 6), (3, 10), (1, 5), (4, 12), (2, 7), (0, 9)]:
    n = M - m - 1
    tr = ['Beide Mengen $A$ und $B$ enthalten rationale Zahlen.', f'Die Menge $A$ enthält genau ${n}$ Zahlen, die auch in der Menge $B$ enthalten sind.',
          'Die Menge $A$ ist eine Teilmenge der Menge $B$.', 'Die Menge $B$ enthält unendlich viele Zahlen.']
    fa = ['Die Menge $B$ ist eine Teilmenge der Menge $A$.', 'Die zwei Mengen $A$ und $B$ enthalten gleich viele Zahlen.', f'Beide Mengen $A$ und $B$ enthalten Zahlen, die größer als ${M - 1}$ sind.',
          f'Die Menge $A$ enthält genau ${n + 2}$ Zahlen.', f'Die Zahl ${M}$ ist in der Menge $B$ enthalten.', 'Die Menge $B$ enthält nur ganze Zahlen.']
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=12):
        V.append(dict(m=m, M=M, Al=', '.join(str(x) for x in range(m + 1, M)), a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 02 Äpfel und Marillen
T = Alt(P + '02', 'preise-prozent-und-differenz-gleichungen', 'Äpfel und Marillen', ['typ 1', 'gleichung', 'prozent', 'text-in-term'], grade=9, diff=2)
T.mc2('a1', 'AG 2.1', 'Ein Obsthändler verkauft [[o.x]] und [[o.y]]. Der Preis für 1 kg [[o.x]] beträgt $a$ Euro, der Preis für 1 kg [[o.y]] beträgt $m$ Euro ($a, m \\in \\mathbb{R}^+$). Es gilt:\n\n'
      '- 1 kg [[o.y]] kostet um [[o.p]] % mehr als 1 kg [[o.x]].\n- 1 kg [[o.y]] kostet um € [[o.dt]] mehr als 1 kg [[o.x]].\n\nKreuzen Sie die beiden zutreffenden Gleichungen an.',
      '„Um [[o.p]] % mehr“ bedeutet: $m = a \\cdot [[o.f]]$. „Um € [[o.dt]] mehr“ bedeutet: $m = a + [[o.d]]$.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for (x, y), p, d in grid([('Äpfel', 'Marillen'), ('Birnen', 'Kirschen'), ('Kartoffeln', 'Tomaten'), ('Orangen', 'Erdbeeren')], [80, 50, 25, 60, 40, 120], [1.4, 0.9, 1.2, 2.1, 1.6]):
    f = 1 + p / 100
    F, Pp, D = dm(f), dm(p / 100), dm(d)
    tr = [f'$a \\cdot {F} = m$', f'$a = m - {D}$', f'$\\frac{{m}}{{a}} = {F}$', f'$m - a = {D}$', f'$a = \\frac{{m}}{{{F}}}$']
    fa = [f'$a \\cdot {Pp} = m$', f'$a + {F} = m$', f'$a = \\frac{{m}}{{{D}}}$', f'$\\frac{{m}}{{a}} = {Pp}$', f'$a \\cdot {D} = m$', f'$a = m \\cdot {dm(1 - p / 100) if p < 100 else dm(f - 2)}$']
    t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
    V.append(dict(x=x, y=y, p=p, dt=f'{d:.2f}'.replace('.', ','), f=F, d=D, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 03, 04 im SRDP-Pool
skip(P + '03', 'im-srdp-pool', 'srdp-ag-gleichungssystem-keine-loesung')
skip(P + '04', 'im-srdp-pool', 'srdp-ag-vektoren-beziehungen-zuordnen')

# ---------------------------------------------------------------- 05 Parameterdarstellung einer Geraden
T = Alt(P + '05', 'gerade-richtungsvektor-aus-zwei-punkten', 'Parameterdarstellung einer Geraden', ['typ 1', 'gerade', 'parameterdarstellung', 'richtungsvektor'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Die sechs Geraden $g_1, \\ldots, g_6$ in $\\mathbb{R}^2$ verlaufen jeweils durch die beiden angegebenen Punkte.\n\n'
     'Kreuzen Sie diejenige Gerade an, die eine Parameterdarstellung der Form $X = \\begin{pmatrix} a_1 \\\\ a_2 \\end{pmatrix} + t \\cdot [[o.v]]$ mit $t \\in \\mathbb{R}$ und $a_1, a_2 \\in \\mathbb{Z}$ hat.',
     'Berechnen Sie für jede Gerade den Verbindungsvektor der beiden Punkte und prüfen Sie, ob er ein Vielfaches von $[[o.v]]$ ist.', 'Verbindungsvektor $[[o.w]]$ ist das $[[o.k]]$-Fache von $[[o.v]]$, also [[o.a1A]]', keys='ABCDEF')
pt = lambda q: f'({q[0]} \\mid {q[1]})'
V = []
for v, k, perm in grid([(3, 1), (2, 1), (1, 2), (3, -1), (1, -2), (4, 1), (2, -3)], [1, -1, 2], range(4)):
    cand = [(v[1], v[0]), (v[0], -v[1]), (-v[1], v[0]), (v[0] + 1, v[1]), (v[0], v[1] + 1), (v[0] - 1, v[1]), (2 * v[0], v[1])]
    par = lambda u: u[0] * v[1] == u[1] * v[0]
    cand = [c for c in dict.fromkeys(cand) if not par(c) and c != (0, 0)]
    cand = cand[perm:] + cand[:perm]
    starts = [(-4, -2), (-2, 1), (0, -3), (-3, 2), (1, 0), (-5, -1)]
    w = (k * v[0], k * v[1])
    lines = [w] + cand[:5]
    if len(lines) < 6:
        continue
    opts = []
    for (s, d) in zip(starts[perm:] + starts[:perm], lines):
        opts.append(f'Gerade durch ${pt(s)}$ und ${pt((s[0] + d[0], s[1] + d[1]))}$')
    V.append(dict(v=col(*v), w=col(*w), k=k, a1A=opts[0], a1B=opts[1], a1C=opts[2], a1D=opts[3], a1E=opts[4], a1F=opts[5]))
T.write(V)

# ---------------------------------------------------------------- 06–08 im SRDP-Pool
skip(P + '06', 'im-srdp-pool', 'srdp-ag-einheitskreis-winkel-aus-sinus-und-vorzeichen')
skip(P + '07', 'im-srdp-pool', 'srdp-bhs-a-beschleunigung-konstant-bis-stillstand')
skip(P + '08', 'im-srdp-pool', 'srdp-bhs-a-rennrad-geschwindigkeit-trittfrequenz')

# ---------------------------------------------------------------- 09 Potenzfunktion
T = Alt(P + '09', 'potenzfunktion-exponent-aus-verdopplung', 'Potenzfunktion', ['typ 1', 'potenzfunktion', 'parameter', 'exponent'], grade=10, diff=3)
T.mc('a1', 'FA 3.2', 'Gegeben ist eine Potenzfunktion $f\\colon \\mathbb{R} \\setminus \\{0\\} \\to \\mathbb{R}$ mit $f(x) = a \\cdot x^z$ mit $a \\in \\mathbb{R} \\setminus \\{0\\}$ und $z \\in \\mathbb{Z}$. Es gilt:\n\n'
     '- [[o.txt]]\n- Der Punkt $[[o.pt]]$ liegt auf dem Graphen von $f$.\n\nKreuzen Sie die zutreffenden Werte von $z$ und $a$ an.',
     'Es gilt $f([[o.c]] \\cdot x) = [[o.c]]^z \\cdot f(x)$. Bestimmen Sie daraus $z$ und setzen Sie dann den Punkt ein.', '$[[o.c]]^z = [[o.q]]$, also $z = [[o.z]]$; $a = \\frac{[[o.y]]}{[[o.x0]]^{[[o.z]]}} = [[o.a]]$, also [[o.a1A]]')
WORD = {2: 'Verdoppelt', 3: 'Verdreifacht'}
V = []
for c, z, (x0, y0) in grid([2, 3], [-2, 3, -1, 2, -3], [(2, 2), (1, 3), (2, -1), (-1, 4), (2, 6), (3, 1)]):
    q = Fr(c) ** z
    if abs(q) > 30 or (z == -3 and c == 3):
        continue
    if q > 1:
        txt = f'{WORD[c]} man den Wert des Arguments $x$, so wird der zugehörige Funktionswert ${frac(q)}$-mal so groß.'
    else:
        txt = f'{WORD[c]} man den Wert des Arguments $x$, so verringert sich der zugehörige Funktionswert auf das ${frac(q)}$-Fache des ursprünglichen Funktionswerts.'
    a = Fr(y0) / Fr(x0) ** z
    w1 = Fr(y0) / Fr(x0) ** (-z)
    w2 = Fr(y0) * Fr(x0) ** z
    opt = lambda zz, aa: f'$z = {zz}$, $a = {frac(aa)}$'
    ops = [opt(z, a), opt(-z, w1), opt(z, w2), opt(-z, a)]
    if len(set(ops)) < 4:
        ops[2] = opt(z, a + 1)
    V.append(dict(txt=txt, pt=f'({x0} \\mid {y0})', c=c, q=frac(q), z=z, y=y0, x0=f'({x0})' if x0 < 0 else x0, a=frac(a), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 10 Befüllen eines Wasserbeckens
T = Alt(P + '10', 'wasserbecken-befuellen-indirekt-proportional', 'Befüllen eines Wasserbeckens', ['typ 1', 'indirekte-proportionalitaet', 'volumen', 'modellieren'], grade=10, diff=2)
T.gap('a1', 'FA 3.4', 'Ein leeres Wasserbecken wird vollständig mit Wasser befüllt. Die Funktion $d\\colon \\mathbb{R}^+ \\to \\mathbb{R}^+$ beschreibt die Dauer des Befüllens in Abhängigkeit von der Zuflussrate $z$ ($z$ in m³/h, $d(z)$ in h). '
      'Der Graph von $d$ verläuft durch den Punkt $([[o.z0]] \\mid [[o.d0]])$.\n\nErgänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Das Volumen des Wasserbeckens beträgt **(1)**, und bei einer Zuflussrate von [[o.z1]] m³/h gilt **(2)**.',
      'Volumen = Zuflussrate · Dauer; daher ist $d(z) = \\frac{V}{z}$ (indirekte Proportionalität).', '$V = [[o.z0]] \\cdot [[o.d0]] = [[o.V]]$ m³ und $d([[o.z1]]) = \\frac{[[o.V]]}{[[o.z1]]}$, also [[o.a1g1a]] und [[o.a1g2a]].')
V = []
for z0, d0, z1 in grid([2, 3, 4, 5, 6, 8], [12, 9, 10, 6, 15, 8], [10, 12, 16, 15, 20, 24, 30]):
    Vv = z0 * d0
    if z1 == z0 or Fr(Vv, z1).denominator not in (1, 2, 4, 5) or z1 * 2 == z0:
        continue
    g2 = [Fr(Vv, z1), Fr(d0 * z1, z0), Fr(d0 * z1, z0) - d0]
    if g2[2] <= 0 or len(set(g2)) < 3:
        g2[2] = Fr(Vv, z1) * 2
    V.append(dict(z0=z0, d0=d0, z1=z1, V=Vv, a1g1a=f'$V = {Vv}$ m³', a1g1b=f'$V = {z0 + d0}$ m³',
                  a1g1c=f'$V = {dm(round(d0 / z0, 2))}$ m³', a1g2a=f'$d({z1}) = {dm(float(g2[0]))}$ h', a1g2b=f'$d({z1}) = {dm(float(g2[1]))}$ h', a1g2c=f'$d({z1}) = {dm(float(g2[2]))}$ h'))
T.write(V)

# ---------------------------------------------------------------- 11–24 im SRDP-Pool
skip(P + '11', 'im-srdp-pool', 'srdp-fa-halbwertszeit-aequivalenter-ausdruck')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-sinusfunktion-parameter-aus-nullstellen')
skip(P + '13', 'im-srdp-pool', 'srdp-an-co2-emissionen-aenderung')
skip(P + '14', 'im-srdp-pool', 'srdp-bhs-a-bewegung-radfahrer-grenzwert-differenzenquotient')
skip(P + '15', 'im-srdp-pool', 'srdp-bhs-a-fallschirmsprung-zeitpunkt-beschleunigung')
skip(P + '16', 'im-srdp-pool', 'srdp-an-strecke-und-flaeche-stammfunktion')
skip(P + '17', 'im-srdp-pool', 'srdp-an-quadratische-funktionen-gleiche-ableitung')
skip(P + '18', 'im-srdp-pool', 'srdp-an-flaeche-zwischen-graphen-stammfunktionen')
skip(P + '19', 'im-srdp-pool', 'srdp-ws-vergleich-staengel-blatt-boxplot')
skip(P + '20', 'im-srdp-pool', 'srdp-ws-arithmetisches-mittel-werte-entfernen')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-sudoku-loesungszeit-median')
skip(P + '22', 'im-srdp-pool', 'srdp-ws-ziehen-von-kugeln')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-wuerfel-zweimal-verteilung-anzahl')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-computerspiel-raten-gewinnen')
