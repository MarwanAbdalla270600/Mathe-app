"""Altmatura AHS, Wintertermin 2018/19 (2018-PT3) – Teil 2 (Aufgaben 1–4). Skizzen (Kondensator a1, Vermögensverteilung b2) und
reine Ablesungen aus Abbildung 1/2 (Vermögensverteilung a1, b1) entfallen."""
import itertools, math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2017)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def fr(q):
    q = Fr(q).limit_denominator(1000)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def th(x):
    return f'{x:,}'.replace(',', '.')


def co(q, var):
    """Koeffizient vor einer Variablen: 1 → '', sonst Bruch/Zahl."""
    return var if q == 1 else f'{fr(q)} {var}'


# ---------------------------------------------------------------- 1 Polynomfunktion dritten Grades
T = Alt('ahs-2018-PT3-2-01', 'polynomfunktion-dritten-grades-schar', 'Polynomfunktion dritten Grades mit Parameter',
        ['typ 2', 'polynomfunktion', 'funktionenschar', 'extremstelle', 'wendestelle', 'integral', 'spiegelung'], grade=12, diff=4, mins=25)
T.context = 'Gegeben ist die Funktionenschar $f_t(x) = [[o.k1]] \\cdot x^3 - [[o.a2]] x^2 + [[o.at]] \\cdot x$ mit $t \\in \\mathbb{R} \\setminus \\{0\\}$.'
T.mc('a1', 'AN 3.3', 'Welche lokalen Extremstellen hat $f_t$?', '$f_t\'(x) = 0$ lösen.', '$f_t\'(x) = [[o.k3]] x^2 - [[o.a4]] x + [[o.at]] = 0 \\Rightarrow$ [[o.a1A]]')
T.mc('a2', 'AN 3.3', 'Es gilt $f_t(t) = 0$, $f_t\'(t) = 0$ und $f_t\'\'(t) = [[o.a2]]$. Wie verläuft der Graph von $f_t$ bei $x = t$?', 'Was bedeuten diese drei Bedingungen geometrisch?',
     'Der Graph hat bei $x = t$ einen Tiefpunkt auf der $x$-Achse, er berührt die $x$-Achse dort.')
T.mc('b1', 'AN 3.3', 'An welcher Stelle $x_0$ ändert sich das Krümmungsverhalten von $f_t$?', '$f_t\'\'(x) = 0$ lösen.', '$f_t\'\'(x) = [[o.k6]] x - [[o.a4]] = 0 \\Rightarrow x_0 = \\frac{2t}{3}$')
T.mc('b2', 'AN 3.3', 'Wie ist der Graph von $f_t$ an der Stelle $x = 0$ gekrümmt?', '$f_t\'\'(0)$ berechnen.', '$f_t\'\'(0) = -[[o.a4]] < 0$ für alle $t$: rechtsgekrümmt.')
T.mc('c1', 'AN 4.3', '$A(t)$ ist für $t > 0$ der Inhalt der Fläche zwischen dem Graphen von $f_t$ und der $x$-Achse im Intervall $\\lbrack 0; t \\rbrack$. Welcher Term und welcher Grad gehören zu $A$?',
     '$f_t(x) \\ge 0$ in $\\lbrack 0; t \\rbrack$; Stammfunktion einsetzen.', '$A(t) = \\int_0^t f_t(x)\\,\\mathrm{d}x$: [[o.c1A]]')
T.mc('c2', 'AN 4.3', 'Wie groß ist $A([[o.tv]])$, und in welchem Verhältnis steht $A(t)$ zu $A(2t)$?', '$A$ ist proportional zu $t^3$.',
     '$A([[o.tv]]) = [[o.Av]]$; $A(t) : A(2t) = t^3 : 8 t^3 = 1 : 8$')
T.mc('d1', 'FA 2.2', 'Es gilt $f_{-1}(x) = f_1(-x)$ für alle $x$. Wie geht der Graph von $f_{-1}$ aus dem Graphen von $f_1$ hervor?', '$x \\mapsto -x$ im Argument.',
     'Durch Spiegelung an der senkrechten Achse.')
V = []
for a, tv in grid([Fr(1), Fr(2), Fr(3), Fr(1, 2), Fr(4), Fr(1, 3)], [2, 3, 4, 5, 6, Fr(3, 2)]):
    A = a * Fr(tv) ** 3 / 12
    V.append(dict(k1=(f'\\frac{{{fr(a)}}}{{t}}' if a.denominator == 1 else f'\\frac{{{a.numerator}}}{{{a.denominator} t}}'),
                  k3=(f'\\frac{{{fr(3 * a)}}}{{t}}' if (3 * a).denominator == 1 else f'\\frac{{{(3 * a).numerator}}}{{{(3 * a).denominator} t}}'),
                  k6=(f'\\frac{{{fr(6 * a)}}}{{t}}' if (6 * a).denominator == 1 else f'\\frac{{{(6 * a).numerator}}}{{{(6 * a).denominator} t}}'),
                  a2=fr(2 * a), a4=fr(4 * a), at=co(a, 't'), tv=fr(tv), Av=fr(A) + (f' \\approx {dm(round(float(A), 4))}' if A.denominator not in (1, 2, 4, 5) else ''),
                  a1A='$x_1 = \\frac{t}{3}$, $x_2 = t$', a1B='$x_1 = 0$, $x_2 = t$', a1C='$x_1 = \\frac{2t}{3}$, $x_2 = t$', a1D='$x_1 = -\\frac{t}{3}$, $x_2 = -t$',
                  a2A='Tiefpunkt auf der $x$-Achse – der Graph berührt die $x$-Achse.', a2B='Hochpunkt auf der $x$-Achse – der Graph berührt die $x$-Achse.',
                  a2C='Wendepunkt auf der $x$-Achse – der Graph schneidet die $x$-Achse.', a2D='Sattelpunkt auf der $x$-Achse.',
                  b1A='$x_0 = \\frac{2t}{3}$', b1B='$x_0 = \\frac{t}{3}$', b1C='$x_0 = \\frac{3t}{2}$', b1D='$x_0 = \\frac{t}{2}$',
                  b2A=f'$f_t\'\'(0) = -{fr(4 * a)}$: für alle $t$ rechtsgekrümmt', b2B=f'$f_t\'\'(0) = {fr(4 * a)}$: für alle $t$ linksgekrümmt',
                  b2C='$f_t\'\'(0) = t$: für $t > 0$ linksgekrümmt, für $t < 0$ rechtsgekrümmt', b2D='$f_t\'\'(0) = 0$: Wendepunkt bei $x = 0$',
                  c1A=f'${co(a / 12, "t^3")}$, Grad 3', c1B=f'${co(a / 12, "t^4")}$, Grad 4', c1C=f'${co(a / 4, "t^3")}$, Grad 3', c1D=f'${co(a / 12, "t^3")}$, Grad 4',
                  c2A=f'$A({fr(tv)}) = {fr(A)}$; Verhältnis $1 : 8$', c2B=f'$A({fr(tv)}) = {fr(A)}$; Verhältnis $1 : 2$', c2C=f'$A({fr(tv)}) = {fr(A * 3)}$; Verhältnis $1 : 8$',
                  c2D=f'$A({fr(tv)}) = {fr(A)}$; Verhältnis $1 : 4$',
                  d1A='Spiegelung an der senkrechten Achse', d1B='Spiegelung an der $x$-Achse', d1C='Spiegelung am Ursprung', d1D='Verschiebung um 1 nach links'))
T.write(V)

# ---------------------------------------------------------------- 2 Kondensator (a2, b)
T = Alt('ahs-2018-PT3-2-02', 'kondensator-energie-ladezeit', 'Kondensator: Energie und Ladezeit', ['typ 2', 'integral', 'exponentialfunktion', 'ableitung', 'logarithmus', 'physik'],
        grade=12, diff=4, mins=20)
T.context = ('Für einen Kondensator gilt $C = \\frac{Q}{U}$ (Kapazität $C$ in Farad, Ladung $Q$, Spannung $U$). Er wird bis zur Ladung $Q_1$ aufgeladen, die Spannung beträgt dann $U_1$. '
             'Beim Ladevorgang gilt $U(t) = U^* \\cdot \\left(1 - e^{-\\frac{t}{\\tau}}\\right)$ mit $U^* > 0$ und $\\tau > 0$.')
T.mc('a2', 'AN 4.3', 'Die gespeicherte Energie ist $W = \\int_0^{Q_1} U(Q)\\,\\mathrm{d}Q$. Welche Formel gilt für $W$ in Abhängigkeit von $U_1$ und $C$, und wie groß ist $W$ für $C = [[o.C]]$ F und $U_1 = [[o.U]]$ V?',
     '$U(Q) = \\frac{Q}{C}$ integrieren, dann $Q_1 = C \\cdot U_1$ einsetzen.', '$W = \\frac{Q_1^2}{2C} = \\frac{C \\cdot U_1^2}{2} = [[o.W]]$ J')
T.mc('b1', 'AN 1.3', 'Nach welcher Zeit erreicht die Spannung $[[o.p]] \\%$ von $U^*$?', '$1 - e^{-t/\\tau} = [[o.pd]]$ nach $t$ auflösen.',
     '$e^{-t/\\tau} = [[o.q]] \\Rightarrow t = -\\tau \\cdot \\ln([[o.q]]) \\approx [[o.f]] \\cdot \\tau$')
T.mc('b2', 'AN 3.3', 'Welche Formel beschreibt die momentane Änderungsrate der Spannung, und warum steigt die Spannung ständig?', 'Kettenregel.',
     '$U\'(t) = \\frac{U^*}{\\tau} e^{-\\frac{t}{\\tau}} > 0$, da $U^* > 0$, $\\tau > 0$ und $e^{\\dots} > 0$.')
V = []
for (C, U), (p, q) in grid([('0{,}002', 12), ('0{,}001', 24), ('0{,}005', 10), ('0{,}0047', 9), ('0{,}01', 6), ('0{,}0022', 15)],
                           [(99, '0{,}01'), (95, '0{,}05'), (90, '0{,}1'), (98, '0{,}02'), (99.9, '0{,}001')]):
    Cf = float(C.replace('{,}', '.'))
    qf = float(q.replace('{,}', '.'))
    W = Cf * U * U / 2
    f = -math.log(qf)
    V.append(dict(C=C, U=U, W=dm(round(W, 4)), p=dm(p), pd=dm(round(p / 100, 4)), q=q, f=dm(round(f, 3)),
                  a2A=f'$W = \\frac{{C \\cdot U_1^2}}{{2}} = {dm(round(W, 4))}$ J', a2B=f'$W = C \\cdot U_1^2 = {dm(round(2 * W, 4))}$ J',
                  a2C=f'$W = \\frac{{U_1^2}}{{2 C}} = {dm(round(U * U / (2 * Cf), 1))}$ J', a2D=f'$W = \\frac{{C \\cdot U_1}}{{2}} = {dm(round(Cf * U / 2, 4))}$ J',
                  b1A=f'$t \\approx {dm(round(f, 2))} \\cdot \\tau$', b1B=f'$t \\approx {dm(round(-math.log(1 - qf), 3))} \\cdot \\tau$', b1C=f'$t = {dm(p / 100)} \\cdot \\tau$' if p != 99.9 else '$t = 0{,}999 \\cdot \\tau$',
                  b1D=f'$t \\approx {dm(round(math.log10(1 / qf), 2))} \\cdot \\tau$',
                  b2A='$U\'(t) = \\frac{U^*}{\\tau} e^{-\\frac{t}{\\tau}}$ – stets positiv', b2B='$U\'(t) = -\\frac{U^*}{\\tau} e^{-\\frac{t}{\\tau}}$ – stets negativ',
                  b2C='$U\'(t) = U^* \\cdot e^{-\\frac{t}{\\tau}}$ – stets positiv', b2D='$U\'(t) = \\frac{U^*}{\\tau} e^{-\\frac{t}{\\tau}}$ – nimmt zu, weil die Spannung zunimmt'))
T.write(V)

# ---------------------------------------------------------------- 3 Vermögensverteilung (a2, c)
T = Alt('ahs-2018-PT3-2-03', 'vermoegensverteilung-lorenz-kurve', 'Vermögensverteilung (Lorenz-Kurve)', ['typ 2', 'lineare-interpolation', 'integral', 'gini-koeffizient', 'interpretieren'],
        grade=12, diff=4, mins=20)
T.context = ('Eine Erhebung lieferte Schwellenwerte des Vermögens: die vermögensschwächsten 20 % besitzen höchstens € [[o.s20]], 40 % höchstens € [[o.s40]], 60 % höchstens € [[o.s60]]. '
             'Die Lorenz-Kurve $L$ gibt an, welcher relative Anteil der Bevölkerung welchen relativen Anteil des Gesamtvermögens besitzt. Der Gini-Koeffizient ist der Quotient aus dem Flächeninhalt '
             'zwischen der 45°-Linie und $L$ und dem Flächeninhalt des Dreiecks mit den Eckpunkten $(0 \\mid 0)$, $(1 \\mid 0)$ und $(1 \\mid 1)$. Für Österreich 2012 betrug er $0{,}76$.')
T.mc('a2', 'FA 2.2', 'Welcher Schwellenwert ergibt sich bei [[o.q]] %, wenn die Schwellenwerte im Intervall $\\lbrack [[o.lo]] \\%; [[o.hi]] \\% \\rbrack$ annähernd linear zunehmen?',
     'Lineare Interpolation zwischen den beiden Schwellenwerten.',
     '$[[o.slo]] + ([[o.shi]] - [[o.slo]]) \\cdot \\frac{[[o.q]] - [[o.lo]]}{[[o.hi]] - [[o.lo]]} \\approx [[o.vv]]$, also [[o.a2A]]')
T.mc('c1', 'AN 4.3', 'Welchen Gini-Koeffizienten hat ein Land S mit der Lorenz-Kurve $L_1(x) = [[o.Lx]]$ in $\\lbrack 0; 1 \\rbrack$?', 'Gini $= \\frac{\\frac{1}{2} - \\int_0^1 L_1}{\\frac{1}{2}} = 1 - 2 \\int_0^1 L_1(x)\\,\\mathrm{d}x$.',
     '$\\int_0^1 L_1 \\approx [[o.I]]$ ⇒ Gini $\\approx [[o.G]]$')
T.mc('c2', 'AN 4.3', 'In welchem Land war das Gesamtvermögen 2012 gleichmäßiger verteilt?', 'Je kleiner der Gini-Koeffizient, desto gleichmäßiger.', '[[o.c2A]]')
L1s = [((0.9, 5), (0.08, 2), (0.02, 1)), ((0.7, 4), (0.2, 2), (0.1, 1)), ((0.8, 6), (0.15, 3), (0.05, 1)), ((0.6, 3), (0.3, 2), (0.1, 1)),
       ((0.85, 8), (0.1, 2), (0.05, 1)), ((0.95, 9), (0.04, 3), (0.01, 1)), ((0.75, 7), (0.2, 3), (0.05, 1))]
V = []
for Lc, (lo, hi, q), sc in grid(L1s, [(20, 40, 25), (20, 40, 30), (20, 40, 35), (40, 60, 45), (40, 60, 50), (40, 60, 55)], [1, 1.1, 0.9]):
    s = {20: int(round(6086 * sc)), 40: int(round(34731 * sc)), 60: int(round(139614 * sc))}
    v = s[lo] + (s[hi] - s[lo]) * (q - lo) / (hi - lo)
    I = sum(c / (k + 1) for c, k in Lc)
    G = 1 - 2 * I
    Lx = ' + '.join(f'{dm(c)} x^{k}' if k > 1 else f'{dm(c)} x' for c, k in Lc)
    eq = G < 0.76
    V.append(dict(slo=s[lo], shi=s[hi], vv=dm(round(v, 1)), s20=th(s[20]), s40=th(s[40]), s60=th(s[60]), q=q, lo=lo, hi=hi, Lx=Lx, I=dm(round(I, 4)), G=dm(round(G, 4)),
                  a2A=f'rund € {th(int(round(v)))}', a2B=f'rund € {th(int(round(s[hi] * q / hi)))}', a2C=f'rund € {th(int(round((s[lo] + s[hi]) / 2)))}',
                  a2D=f'rund € {th(int(round(s[lo] * q / lo)))}',
                  c1A=f'rund {de(round(G, 3))}', c1B=f'rund {de(round(I, 3))}', c1C=f'rund {de(round(0.5 - I, 3))}', c1D=f'rund {de(round(1 - I, 3))}',
                  c2A=('Im Land S, denn sein Gini-Koeffizient ist kleiner als 0,76.' if eq else 'In Österreich, denn der Gini-Koeffizient von S ist größer als 0,76.'),
                  c2B=('In Österreich, denn sein Gini-Koeffizient ist größer.' if eq else 'Im Land S, denn sein Gini-Koeffizient ist größer.'),
                  c2C='In beiden Ländern gleich, da beide Lorenz-Kurven durch $(0 \\mid 0)$ und $(1 \\mid 1)$ verlaufen.',
                  c2D=('In Österreich, denn ein größerer Gini-Koeffizient bedeutet gleichmäßigere Verteilung.' if eq else 'Im Land S, denn ein größerer Gini-Koeffizient bedeutet gleichmäßigere Verteilung.')))
T.write(V)

# ---------------------------------------------------------------- 4 Wahlhochrechnung
T = Alt('ahs-2018-PT3-2-04', 'wahlhochrechnung', 'Wahlhochrechnung', ['typ 2', 'relative-haeufigkeit', 'prozentpunkte', 'regression', 'konfidenzintervall', 'interpretieren'],
        grade=12, diff=4, mins=25)
T.context = ('Bei einer Bürgermeisterwahl zwischen A und B (alle Wahlberechtigten wählen, keine ungültigen Stimmen) liegt nach vier von fünf Wahlbezirken folgendes Zwischenergebnis vor:\n\n'
             '| | 1. Bezirk | 2. Bezirk | 3. Bezirk | 4. Bezirk | 5. Bezirk |\n|---|---|---|---|---|---|\n| Kandidat A | [[o.A]] | nicht gezählt |\n| Kandidat B | [[o.B]] | nicht gezählt |\n'
             '| Wahlberechtigte | [[o.N]] |\n\n$h$ bezeichnet den relativen Stimmenanteil für A in den ersten vier Bezirken. Bei einer Vergleichswahl erhielt A in den fünf Bezirken [[o.X]] Stimmen.')
T.mc('a1', 'WS 1.3', 'Wie viele Stimmen für A sind im 5. Bezirk zu erwarten, wenn man $h$ als Schätzwert verwendet?', '$h$ = Stimmen für A : Wahlberechtigte (Bezirke 1–4).',
     '$h = \\frac{[[o.sA]]}{[[o.sN]]} \\approx [[o.h]]$; $[[o.N5]] \\cdot h \\approx [[o.e5]]$')
T.mc('a2', 'WS 1.3', 'Um wie viele Prozentpunkte weicht das Ergebnis von A im [[o.imx]]. Bezirk (größte Abweichung) von $h$ ab?', 'Anteil im Bezirk minus $h$, in Prozentpunkten.', '[[o.a2A]]')
T.mc('b1', 'WS 1.4', 'Mit den Bezirken 1–4 erhält man die Regressionsgerade $y = [[o.k]] x [[o.dS]]$ ($x$ … Stimmen für A bei der Vergleichswahl, $y$ … bei der Bürgermeisterwahl). '
     'Welche Stimmenanzahl erwartet man damit für A im 5. Bezirk?', 'Die Vergleichswahl-Stimmen des 5. Bezirks einsetzen.', '$y = [[o.k]] \\cdot [[o.x5]] [[o.dS]] \\approx [[o.y5]]$')
T.mc('b2', 'WS 1.4', 'Wie ist die Steigung [[o.kT]] der Regressionsgeraden zu interpretieren?', 'Änderung von $y$ pro zusätzlicher Stimme bei $x$.', '[[o.b2A]]')
T.mc('c1', 'WS 4.1', '$h$ ist repräsentativ für eine österreichweite Wahl ($n = [[o.sN]]$). Welches ist das symmetrische 95-%-Konfidenzintervall für den Stimmenanteil?',
     '$h \\pm 1{,}96 \\sqrt{\\frac{h(1-h)}{n}}$.', '[[o.c1A]]')
T.mc('c2', 'WS 4.1', 'Der tatsächliche Stimmenanteil von [[o.w]] % liegt außerhalb des 95-%-Intervalls. Läge er im 90-%-Konfidenzintervall?', 'Wie verändert sich die Breite bei kleinerem Konfidenzniveau?',
     'Nein: Das 90-%-Intervall ist schmäler und in dem 95-%-Intervall enthalten.')
base = [(443, 332, 775), (400, 499, 899), (462, 466, 928), (343, 227, 570)]
Xb = [390, 416, 409, 383, 478]
V = []
for sh, (N5, k5), w in grid([0, 1, 2, 3, 4, 5, 6], [(978, 478), (950, 470), (1010, 495), (900, 445)], [61, 45, 58, 47]):
    rr = random.Random(sh)
    rows = [(a + rr.randint(-25, 25) * (sh > 0), N - (a + rr.randint(-25, 25) * (sh > 0)), N) for a, b, N in base]
    rows = [(a, N - a, N) for (a, _, N) in rows]
    X = [x + rr.randint(-15, 15) * (sh > 0) for x in Xb[:4]] + [k5]
    sA, sN = sum(r[0] for r in rows), sum(r[2] for r in rows)
    h = sA / sN
    dev = [(r[0] / r[2] - h) * 100 for r in rows]
    im = max(range(4), key=lambda i: abs(dev[i]))
    xs, ys = X[:4], [r[0] for r in rows]
    mx, my = sum(xs) / 4, sum(ys) / 4
    k = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    d = my - k * mx
    k, d = round(k, 4), round(d, 2)
    y5 = k * k5 + d
    e = 1.96 * math.sqrt(h * (1 - h) / sN)
    lo, hi = h - e, h + e
    if lo <= w / 100 <= hi:
        continue
    iv = lambda a_, b_: f'$[{dm(round(a_, 4))}; {dm(round(b_, 4))}]$'
    V.append(dict(A=' | '.join(str(r[0]) for r in rows), B=' | '.join(str(r[1]) for r in rows), N=' | '.join(str(r[2]) for r in rows) + f' | {N5}',
                  X=', '.join(str(x) for x in X), sA=sA, sN=sN, h=dm(round(h, 4)), N5=N5, e5=dm(round(N5 * h, 1)), imx=im + 1,
                  k=dm(k), kT=f'${dm(k)}$', dS=(f'- {dm(-d)}' if d < 0 else f'+ {dm(d)}'), x5=k5, y5=dm(round(y5, 1)), w=w,
                  a1A=f'rund {int(round(N5 * h))} Stimmen', a1B=f'rund {int(round(N5 * (1 - h)))} Stimmen', a1C=f'rund {int(round(N5 / 2))} Stimmen' if abs(N5 / 2 - N5 * h) > 1 else f'rund {int(round(N5 * 0.6))} Stimmen',
                  a1D=f'rund {int(round(N5 * rows[3][0] / rows[3][2]))} Stimmen',
                  a2A=f'um rund {de(round(abs(dev[im]), 2))} Prozentpunkte', a2B=f'um rund {de(round(abs(dev[im]) / h, 2))} Prozentpunkte',
                  a2C=f'um rund {de(round(abs(dev[im]) / 100, 4))} Prozentpunkte', a2D=f'um rund {de(round(abs(rows[im][0] / rows[im][2]) * 100, 2))} Prozentpunkte',
                  b1A=f'rund {int(round(y5))} Stimmen', b1B=f'rund {int(round(k5 / k - d))} Stimmen', b1C=f'rund {int(round(k * k5))} Stimmen', b1D=f'rund {int(round(k5 + d))} Stimmen',
                  b2A=f'Pro zusätzlicher Stimme für A bei der Vergleichswahl erhält A bei der Bürgermeisterwahl im Mittel rund {de(round(k, 2))} Stimmen mehr.',
                  b2B=f'A erhält bei der Bürgermeisterwahl insgesamt {de(round(k, 2))}-mal so viele Stimmen wie bei der Vergleichswahl.',
                  b2C=f'Der Stimmenanteil von A steigt um {de(round(k, 2))} Prozentpunkte.',
                  b2D=f'Pro zusätzlicher Stimme bei der Bürgermeisterwahl erhält A bei der Vergleichswahl rund {de(round(k, 2))} Stimmen mehr.',
                  c1A=iv(lo, hi), c1B=iv(h - e / 1.96, h + e / 1.96), c1C=iv(h - 1.96 * h * (1 - h) / sN * 10, h + 1.96 * h * (1 - h) / sN * 10), c1D=iv(h - e * 2.576 / 1.96, h + e * 2.576 / 1.96),
                  c2A='Nein, das 90-%-Intervall ist schmäler und liegt innerhalb des 95-%-Intervalls.', c2B='Ja, das 90-%-Intervall ist breiter als das 95-%-Intervall.',
                  c2C='Ja, bei kleinerem Konfidenzniveau ist jeder Wert enthalten.', c2D='Das lässt sich ohne Neuberechnung von $h$ nicht entscheiden.'))
T.write(V)
