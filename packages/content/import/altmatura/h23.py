"""Altmatura BHS – Teil B HAK (eigene Aufgaben des HAK-Hefts): Beton (2024-PT1), Strategische Überlegungen (2024-PT3),
Mehl (2025-PT2), Fußball-Sammelkarten (2026-PT2). Gozinto-Graphen werden als Mengentabellen bzw. Matrizen angegeben."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, r0, r1, r2, r3, r4

seed(23023)


def mat(rows):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(' & '.join(dm(round(x, 4)) for x in r) for r in rows) + ' \\end{pmatrix}'


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def eur(x):
    return '€ ' + et(x)


# ---------------------------------------------------------------- HAK 9 Beton (2024-PT1)
T = Alt('bhs-2024-PT1-B-HAK-beton', 'beton-rohstoffbedarf-kapitalwert', 'Beton: Rohstoffbedarf mit Matrizen und Kapitalwert eines Förderbands',
        ['teil b', 'matrizen', 'gozinto', 'bedarfsrechnung', 'kapitalwert', 'investitionsrechnung'], grade=12, diff=3, mins=25)
T.context = ('Für 1 ME Leichtbeton (L) bzw. Fundamentbeton (F) werden benötigt: Wasser [[o.w1]] L bzw. [[o.w2]] L, Zement [[o.z1]] kg bzw. [[o.z2]] kg, '
             'Gesteinskörner [[o.g1]] L bzw. [[o.g2]] L. Die $3 \\times 2$-Matrix $R$ beschreibt diesen Bedarf (Zeilen: Wasser, Zement, Gesteinskörner).')
T.mc('a1', 'B-HAK 2.3', 'Wie viel Zement wird für [[o.nl]] ME Leichtbeton und [[o.nf]] ME Fundamentbeton benötigt, und wie lautet $R$?', 'Zement: $[[o.z1]] \\cdot [[o.nl]] + [[o.z2]] \\cdot [[o.nf]]$.',
     '[[o.zt]] kg; $R = [[o.R]]$')
T.mc('a2', 'B-HAK 2.2', 'Für eine Baustelle werden [[o.bl]] ME Leichtbeton und [[o.bf]] ME Fundamentbeton bestellt. Welcher Rohstoffbedarf ergibt sich?', '$R \\cdot \\begin{pmatrix} [[o.bl]] \\\\ [[o.bf]] \\end{pmatrix}$.',
     '$[[o.req]]$ (Wasser in L, Zement in kg, Gesteinskörner in L)')
T.mc('a3', 'B-HAK 2.1', 'Eine Baustelle benötigt [[o.ul]] ME Leichtbeton und $a$ ME Fundamentbeton; ihr Wasserbedarf beträgt [[o.wb]] L. Wie groß ist $a$?', '$[[o.w1]] \\cdot [[o.ul]] + [[o.w2]] \\cdot a = [[o.wb]]$.', '$a = [[o.a]]$')
T.mc('b1', 'B-HAK 3.6', 'Ein Förderband kostet [[o.I0t]], Nutzungsdauer [[o.n]] Jahre, jährliche Einnahmen [[o.Et]]; jeweils nach 2 Jahren fallen Wartungskosten von [[o.Wt]] an (in den Jahren 2, 4, 6), am Ende gibt es zusätzlich einen Liquidationserlös von [[o.Lt]]. Wie groß ist der Kapitalwert bei [[o.i]] % p.a.?',
     '$C_0 = -[[o.I0]] + \\sum \\frac{\\text{Rückfluss}_t}{[[o.q]]^t}$.', '$C_0 \\approx$ [[o.C0t]]')
V = []
for (w1, w2, z1, z2, g1, g2), (nl, nf, bl, bf, ul, a), (I0, E, W, L, i) in grid([(10, 30, 20, 15, 70, 55), (12, 25, 18, 16, 65, 60), (8, 28, 22, 14, 75, 50), (15, 32, 16, 18, 60, 58), (11, 27, 21, 13, 68, 52)],
                                                                              [(1, 2, 50, 30, 50, 28), (2, 1, 40, 60, 30, 45), (3, 2, 80, 20, 60, 15), (2, 3, 25, 45, 40, 32)],
                                                                              [(28000, 5000, 1000, 3000, 3), (30000, 5500, 800, 2000, 4), (25000, 4500, 1200, 2500, 2.5), (35000, 6000, 1500, 4000, 3.5)]):
    Rm = [[w1, w2], [z1, z2], [g1, g2]]
    req = [w1 * bl + w2 * bf, z1 * bl + z2 * bf, g1 * bl + g2 * bf]
    wb = w1 * ul + w2 * a
    q = 1 + i / 100
    n = 7
    cf = [E - (W if t in (2, 4, 6) else 0) + (L if t == n else 0) for t in range(1, n + 1)]
    C0 = -I0 + sum(c / q ** t for t, c in enumerate(cf, 1))
    C0b = -I0 + sum(E / q ** t for t in range(1, n + 1))
    C0c = -I0 + sum(cf)
    C0d = -I0 + sum(c / q ** (t - 1) for t, c in enumerate(cf, 1))
    vec = lambda v: '\\begin{pmatrix} ' + ' \\\\ '.join(str(x) for x in v) + ' \\end{pmatrix}'
    V.append(dict(w1=w1, w2=w2, z1=z1, z2=z2, g1=g1, g2=g2, nl=nl, nf=nf, zt=z1 * nl + z2 * nf, R=mat(Rm), bl=bl, bf=bf, req=vec(req), ul=ul, wb=wb, a=a,
                  I0=I0, I0t=eur(I0), Et=eur(E), Wt=eur(W), Lt=eur(L), n=n, i=de(i), q=dm(q), C0t=eur(C0),
                  a1A=f'{z1 * nl + z2 * nf} kg; $R = {mat(Rm)}$', a1B=f'{z1 * nf + z2 * nl} kg; $R = {mat(Rm)}$', a1C=f'{z1 * nl + z2 * nf} kg; $R = {mat([[w1, z1, g1], [w2, z2, g2]])}$',
                  a1D=f'{(z1 + z2) * (nl + nf)} kg; $R = {mat(Rm)}$',
                  a2A=f'${vec(req)}$', a2B=f'${vec([w1 * bf + w2 * bl, z1 * bf + z2 * bl, g1 * bf + g2 * bl])}$', a2C=f'${vec([(w1 + w2) * (bl + bf), (z1 + z2) * (bl + bf), (g1 + g2) * (bl + bf)])}$',
                  a2D=f'${vec([w1 * bl + z1 * bf, w2 * bl + z2 * bf, g1 * bl + g2 * bf])}$',
                  a3A=f'$a = {a}$', a3B=f'$a = {r2(wb / w2)}$', a3C=f'$a = {r2((wb - w2 * ul) / w1)}$', a3D=f'$a = {r2((wb - w1 * ul) / (w1 + w2))}$',
                  b1A=f'$C_0 \\approx$ {eur(C0)}', b1B=f'$C_0 \\approx$ {eur(C0b)}', b1C=f'$C_0 \\approx$ {eur(C0c)}', b1D=f'$C_0 \\approx$ {eur(C0d)}'))
T.write(V)

# ---------------------------------------------------------------- HAK 9 Strategische Überlegungen (2024-PT3)
T = Alt('bhs-2024-PT3-B-HAK-strategische überlegungen', 'strategie-kapitalwertkurve-spam-bayes', 'Strategische Überlegungen: Kapitalwertkurve, mittlere Änderung und Spamfilter',
        ['teil b', 'kapitalwert', 'interner-zinssatz', 'geometrisches-mittel', 'bedingte-wahrscheinlichkeit'], grade=12, diff=3, mins=20)
T.context = 'Zwei leitende Angestellte eines Unternehmens stellen Überlegungen für zukünftige Vorhaben an.'
T.mc('a1', 'B-HAK 3.6', 'Eine Kapitalwertkurve schneidet die horizontale Achse beim kalkulatorischen Zinssatz [[o.ir]] %. Bei einer zweiten Investition sind die Anschaffungskosten um [[o.dIt]] höher (gleiche Rückflüsse). Welche Aussage trifft zu?',
     'Höhere Anschaffungskosten verschieben die Kapitalwertkurve um diesen Betrag nach unten.', '[[o.a1s]]')
T.mc('b1', 'B-HAK 5.5', 'Die Anzahl der Spam-Mails änderte sich gegenüber dem Vormonat um [[o.p1]] %, [[o.p2]] % und [[o.p3]] %. Wie groß ist die mittlere monatliche prozentuelle Änderung?', 'Geometrisches Mittel der Änderungsfaktoren.',
     '$\\sqrt[3]{[[o.f1]] \\cdot [[o.f2]] \\cdot [[o.f3]]} - 1 \\approx [[o.gm]] \\%$')
T.mc('b2', 'B-HAK 5.4', 'Jedes [[o.k]]. Mail ist Spam. [[o.ps]] % der Spam-Mails erscheinen im Posteingang, [[o.pr]] % der regulären Mails landen im Spam-Ordner. Mit welcher Wahrscheinlichkeit ist ein Mail im Spam-Ordner regulär?',
     'Satz von Bayes: $P(\\text{regulär} \\mid \\text{Spam-Ordner})$.', '$\\approx [[o.P]] \\%$')
V = []
for (ir, dI), (p1, p2, p3), (k, ps, pr) in grid([(7.5, 5000), (6, 4000), (8, 6000), (5.5, 3000), (9, 5000)], [(52, 61, 113), (20, 35, 48), (15, -10, 40), (60, 25, 90), (8, 12, 30)],
                                                [(3, 15, 6), (4, 10, 5), (5, 12, 4), (2, 20, 8), (3, 8, 3)]):
    f = [1 + p / 100 for p in (p1, p2, p3)]
    gm = (f[0] * f[1] * f[2]) ** (1 / 3) - 1
    pS = 1 / k
    num = (1 - pS) * pr / 100
    P = num / (num + pS * (1 - ps / 100))
    a1s = f'Die zweite Kurve liegt um {eur(dI)} tiefer, ihr interner Zinssatz ist kleiner als {de(ir)} %.'
    V.append(dict(ir=de(ir), dIt=eur(dI), a1s=a1s, p1=('+' if p1 > 0 else '') + str(p1), p2=('+' if p2 > 0 else '') + str(p2), p3=('+' if p3 > 0 else '') + str(p3),
                  f1=dm(f[0]), f2=dm(f[1]), f3=dm(f[2]), gm=r2(gm * 100), k=k, ps=ps, pr=pr, P=r2(P * 100),
                  a1A=a1s, a1B=f'Die zweite Kurve liegt um {eur(dI)} tiefer, ihr interner Zinssatz ist größer als {de(ir)} %.', a1C=f'Die zweite Kurve liegt um {eur(dI)} tiefer, ihr interner Zinssatz ist gleich groß ({de(ir)} %).',
                  a1D=f'Die zweite Kurve liegt um {eur(dI)} höher, ihr interner Zinssatz ist größer als {de(ir)} %.',
                  b1A=f'$\\approx {r2(gm * 100)} \\%$', b1B=f'$\\approx {r2((p1 + p2 + p3) / 3)} \\%$', b1C=f'$\\approx {r2((f[0] * f[1] * f[2] - 1) * 100)} \\%$', b1D=f'$\\approx {r2(((f[0] + f[1] + f[2]) / 3) ** (1 / 3) * 100 - 100)} \\%$',
                  b2A=f'$\\approx {r2(P * 100)} \\%$', b2B=f'$\\approx {r2(num * 100)} \\%$', b2C=f'$\\approx {r2(pr)} \\%$' if abs(pr - P * 100) > 0.05 else '$\\approx 50 \\%$', b2D=f'$\\approx {r2(100 - P * 100)} \\%$'))
T.write(V)

# ---------------------------------------------------------------- HAK 9 Mehl (2025-PT2)
T = Alt('bhs-2025-PT2-B-HAK-mehl', 'mehl-verflechtungsmatrix-backsets', 'Mehl: Verflechtungsmatrix, Mehlmischungen und Backsets',
        ['teil b', 'matrizen', 'gozinto', 'bedarfsrechnung', 'verflechtung'], grade=12, diff=3, mins=20)
T.context = ('Aus Weizen- (W), Roggen- (R) und Dinkelmehl (D) werden die Mischungen M1 und M2 hergestellt (in kg Mehl je Stück): '
             'M1 enthält [[o.w1]] kg W und [[o.r1]] kg R, M2 enthält [[o.w2]] kg W, [[o.r2]] kg R und [[o.d2]] kg D. '
             'Ein Backset S1 enthält [[o.a11]] Stück M1 und [[o.a21]] Stück M2, ein Backset S2 enthält [[o.a12]] Stück M1 und [[o.a22]] Stück M2.')
T.mc('a1', 'B-HAK 2.3', 'Wie viel Mehl insgesamt (in kg) enthält ein Backset S2?', 'Masse je Mischung bestimmen, dann mit der Stückzahl gewichten.', '[[o.ms2]] kg')
T.mc('a2', 'B-HAK 2.2', 'Das Produkt $P = A_1 \\cdot A_2$ aus Rohstoff-Mischungs-Matrix $A_1$ (Zeilen W, R, D) und Mischungs-Set-Matrix $A_2$ wird berechnet. Was gibt $p_{12}$ an?',
     '$p_{12}$: Zeile 1 (W), Spalte 2 (S2).', 'die Menge an Weizenmehl in einem Backset S2: [[o.p12]] kg')
T.mc('b1', 'B-HAK 2.2', 'Bestellt werden [[o.n1]] Backsets S1 und [[o.n2]] Backsets S2. Wie viel Weizen-, Roggen- und Dinkelmehl wird benötigt?', '$A_1 \\cdot A_2 \\cdot \\begin{pmatrix} [[o.n1]] \\\\ [[o.n2]] \\end{pmatrix}$.', '$[[o.req]]$ (in kg: W, R, D)')
V = []
for (w1, r1_, w2, r2_, d2), (a11, a21, a12, a22), (n1, n2) in grid([(0.42, 0.08, 0.36, 0.06, 0.08), (0.4, 0.1, 0.3, 0.1, 0.1), (0.45, 0.05, 0.35, 0.05, 0.1), (0.38, 0.12, 0.32, 0.08, 0.1), (0.5, 0.1, 0.4, 0.05, 0.05)],
                                                                  [(1, 2, 2, 2), (2, 1, 1, 3), (1, 1, 2, 3), (3, 1, 2, 2), (2, 2, 1, 2)], [(100, 50), (80, 120), (200, 150), (60, 90)]):
    A1 = [[w1, w2], [r1_, r2_], [0, d2]]
    A2 = [[a11, a12], [a21, a22]]
    P = mul(A1, A2)
    m1, m2 = w1 + r1_, w2 + r2_ + d2
    ms2 = a12 * m1 + a22 * m2
    req = [P[i][0] * n1 + P[i][1] * n2 for i in range(3)]
    vec = lambda v: '\\begin{pmatrix} ' + ' \\\\ '.join(dm(round(x, 4)) for x in v) + ' \\end{pmatrix}'
    V.append(dict(w1=de(w1), r1=de(r1_), w2=de(w2), r2=de(r2_), d2=de(d2), a11=a11, a21=a21, a12=a12, a22=a22, ms2=de(round(ms2, 4)), p12=de(round(P[0][1], 4)), n1=n1, n2=n2, req=vec(req),
                  a1A=f'{de(round(ms2, 4))} kg', a1B=f'{de(round(a11 * m1 + a21 * m2, 4))} kg' if abs((a11 * m1 + a21 * m2) - ms2) > 1e-9 else f'{de(round(ms2 + 0.5, 4))} kg', a1C=f'{de(round(a12 * m1, 4))} kg', a1D=f'{de(round(ms2 + m1 + m2, 4))} kg',
                  a2A=f'die Menge an Weizenmehl in einem Backset S2: {de(round(P[0][1], 4))} kg', a2B=f'die Menge an Roggenmehl in einem Backset S1: {de(round(P[1][0], 4))} kg',
                  a2C=f'die Menge an Weizenmehl in einer Mischung M2: {de(w2)} kg', a2D=f'die Anzahl der Backsets S2, die aus 1 kg Weizenmehl hergestellt werden können: {de(round(1 / P[0][1], 4))}',
                  b1A=f'${vec(req)}$', b1B=f'${vec([P[i][0] * n2 + P[i][1] * n1 for i in range(3)])}$', b1C=f'${vec([A1[i][0] * n1 + A1[i][1] * n2 for i in range(3)])}$',
                  b1D=f'${vec([(P[i][0] + P[i][1]) * (n1 + n2) / 2 + 1 for i in range(3)])}$'))
T.write(V)

# ---------------------------------------------------------------- HAK 9 Fußball-Sammelkarten (2026-PT2)
T = Alt('bhs-2026-PT2-B-HAK-fußball sammelkarten', 'sammelkarten-wahrscheinlichkeit-kostenvektor', 'Fußball-Sammelkarten: Säckchen, Wahrscheinlichkeit und Kosten je Säckchen',
        ['teil b', 'gozinto', 'matrizen', 'wahrscheinlichkeit', 'kostenvektor'], grade=12, diff=2, mins=20)
T.context = ('Sammelkarten K1 (Einzelbilder), K2 (Gruppenbilder), K3 (Sonderbilder) und K4 (Limited Editions) werden in Säckchen verkauft: '
             'ein kleines Säckchen S1 enthält [[o.s11]] K1 und [[o.s21]] K2, ein großes Säckchen S2 enthält [[o.s12]] K1, [[o.s22]] K2, [[o.s32]] K3 und [[o.s42]] K4.')
T.mc('a1', 'B-HAK 5.4', 'Pius öffnet ein kleines und ein großes Säckchen; zwei der Einzelbilder sind beschädigt. Mit welcher Wahrscheinlichkeit stammen beide aus dem kleinen Säckchen?',
     'Zwei Einzelbilder ohne Zurücklegen aus allen $[[o.s11]] + [[o.s12]]$ Einzelbildern.', '$\\frac{[[o.s11]]}{[[o.tot]]} \\cdot \\frac{[[o.s11m]]}{[[o.totm]]} \\approx [[o.P]]$')
T.mc('a2', 'B-HAK 2.1', 'Um wie viele Sammelkarten enthält das große Säckchen mehr als das kleine?', 'Spaltensummen vergleichen.', 'um [[o.diff]] Karten')
T.mc('c1', 'B-HAK 2.2', 'Die Herstellungskosten je Karte sind $\\vec{c}^T = ([[o.c1]] \\; [[o.c2]] \\; [[o.c3]] \\; [[o.c4]])$ (in Cent). Welche Kosten verursachen die Karten eines kleinen bzw. großen Säckchens?',
     '$\\vec{c}^T \\cdot A$ mit der Karten-Säckchen-Matrix $A$.', '$\\vec{c}^T \\cdot A = ([[o.k1]] \\; [[o.k2]])$ Cent')
V = []
for (s11, s21, s12, s22, s32, s42), (c1, c2, c3, c4) in grid([(8, 2, 10, 3, 5, 2), (6, 3, 9, 4, 4, 1), (10, 2, 12, 3, 6, 2), (7, 3, 11, 2, 5, 3), (9, 1, 12, 4, 3, 2), (5, 2, 8, 3, 4, 1)],
                                                             [(2, 3, 5, 12), (3, 4, 6, 15), (1, 2, 4, 10), (2, 4, 7, 20), (3, 3, 5, 18)]):
    tot = s11 + s12
    P = s11 / tot * (s11 - 1) / (tot - 1)
    diff = (s12 + s22 + s32 + s42) - (s11 + s21)
    k1 = c1 * s11 + c2 * s21
    k2 = c1 * s12 + c2 * s22 + c3 * s32 + c4 * s42
    V.append(dict(s11=s11, s21=s21, s12=s12, s22=s22, s32=s32, s42=s42, tot=tot, s11m=s11 - 1, totm=tot - 1, P=r4(P), diff=diff, c1=c1, c2=c2, c3=c3, c4=c4, k1=k1, k2=k2,
                  a1A=f'$\\approx {r4(P)}$', a1B=f'$\\approx {r4((s11 / tot) ** 2)}$', a1C=f'$\\approx {r4(s11 / tot)}$', a1D=f'$\\approx {r4(s11 / (s11 + s21) * (s11 - 1) / (s11 + s21 - 1))}$',
                  a2A=f'um {diff} Karten', a2B=f'um {s12 - s11} Karten' if s12 - s11 != diff else f'um {diff + 2} Karten', a2C=f'um {s12 + s22 + s32 + s42} Karten', a2D=f'um {diff + s21} Karten' if s21 else f'um {diff + 1} Karten',
                  c1A=f'$({k1} \\; {k2})$ Cent', c1B=f'$({k2} \\; {k1})$ Cent', c1C=f'$({c1 * s11 + c2 * s12} \\; {c1 * s21 + c2 * s22 + c3 * s32 + c4 * s42})$ Cent' if (c1 * s11 + c2 * s12) != k1 else f'$({k1 + 1} \\; {k2})$ Cent',
                  c1D=f'$({(c1 + c2 + c3 + c4) * (s11 + s21)} \\; {(c1 + c2 + c3 + c4) * (s12 + s22 + s32 + s42)})$ Cent'))
T.write(V)
