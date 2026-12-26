"""Altmatura AHS, Haupttermin 2014 (Mai 2014) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, skip
from hlib import R, seed, grid
from t1lib import frac, poly, col

seed(14011)
P = 'ahs-2014-PT1-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- 01 Positive rationale Zahlen
T = Alt(P + '01', 'elemente-einer-zahlenmenge-q-plus-z-r-erkennen', 'Positive rationale Zahlen', ['typ 1', 'zahlenmengen', 'rationale zahlen', 'wurzel'], grade=9, diff=1)
T.mc2('a1', 'AG 1.1', 'Gegeben ist die Zahlenmenge $[[o.M]]$.\n\nKreuzen Sie jene beiden Zahlen an, die Elemente dieser Zahlenmenge sind.',
      'Prüfen Sie Vorzeichen und Art jeder Zahl: Wurzeln aus Quadratzahlen (auch Dezimalzahlen wie $0{,}01$) sind rational, $\\pi$ und $\\sqrt{2}$ sind irrational; Zehnerpotenzen mit negativem Exponenten ergeben Dezimalzahlen.', SOL2)
NUM = [  # (Text, Wert-Typ: 'Npos'|'Zneg'|'Qpos'|'Qneg'|'Ipos'|'Ineg'|'zero')
    ('$\\sqrt{0{,}01}$', 'Qpos'), ('$0{,}9 \\cdot 10^{-3}$', 'Qpos'), ('$\\frac{7}{3}$', 'Qpos'), ('$0{,}\\overline{3}$', 'Qpos'), ('$\\sqrt{\\frac{4}{9}}$', 'Qpos'), ('$2{,}5 \\cdot 10^{-2}$', 'Qpos'),
    ('$\\sqrt{9}$', 'Npos'), ('$4 \\cdot 10^{2}$', 'Npos'), ('$\\frac{12}{4}$', 'Npos'), ('$\\sqrt{0{,}25} \\cdot 10$', 'Npos'),
    ('$-1{,}41 \\cdot 10^{3}$', 'Zneg'), ('$-\\sqrt{16}$', 'Zneg'), ('$-\\frac{18}{6}$', 'Zneg'),
    ('$-0{,}75$', 'Qneg'), ('$-\\frac{2}{7}$', 'Qneg'), ('$-\\sqrt{0{,}04}$', 'Qneg'),
    ('$\\pi$', 'Ipos'), ('$\\sqrt{0{,}9}$', 'Ipos'), ('$\\sqrt{2}$', 'Ipos'), ('$\\sqrt{10}$', 'Ipos'),
    ('$-\\sqrt{3}$', 'Ineg'), ('$-\\frac{\\pi}{2}$', 'Ineg')]
SETS = [('\\mathbb{Q}^+', {'Qpos', 'Npos'}), ('\\mathbb{Z}', {'Npos', 'Zneg', 'zero'}), ('\\mathbb{Q} \\setminus \\mathbb{Z}', {'Qpos', 'Qneg'}), ('\\mathbb{R} \\setminus \\mathbb{Q}', {'Ipos', 'Ineg'}), ('\\mathbb{Z} \\setminus \\mathbb{N}', {'Zneg'}), ('\\mathbb{R}^- \\cap \\mathbb{Q}', {'Zneg', 'Qneg'})]
V = []
for M, ok in SETS:
    tr = [t for t, k in NUM if k in ok]
    fa = [t for t, k in NUM if k not in ok]
    V += [dict(M=M, **x) for x in pick(tr, fa, 8)]
T.write(V)

# ---------------------------------------------------------------- 02 Punktladungen
T = Alt(P + '02', 'formel-faktor-bei-veraenderung-mehrerer-groessen', 'Punktladungen', ['typ 1', 'formel', 'proportionalität', 'veränderung'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', '[[o.ctx]]\n\nKreuzen Sie an, um welchen Faktor sich [[o.what]] ändert, wenn [[o.chg]].',
     'Setzen Sie die veränderten Größen in die Formel ein (z. B. $2 \\cdot q_1$ statt $q_1$) und vergleichen Sie mit der ursprünglichen Formel.', '[[o.a1A]]')
V = []
fac = lambda q: f'Faktor ${fr(q)}$'
CT = [('Der Betrag $F$ der Kraft zwischen zwei Punktladungen $q_1$ und $q_2$ im Abstand $r$ wird durch die Gleichung $F = C \\cdot \\frac{q_1 \\cdot q_2}{r^2}$ beschrieben ($C$ … physikalische Konstante).', 'der Betrag $F$ der Kraft',
       [('q_1', 'q_2', 'r', 'der Betrag der Punktladungen $q_1$ und $q_2$ jeweils', 'der Abstand $r$')], lambda u, w: u * u / (w * w)),
      ('Die Gravitationskraft $F$ zwischen zwei Körpern mit den Massen $m_1$ und $m_2$ im Abstand $r$ ist durch $F = G \\cdot \\frac{m_1 \\cdot m_2}{r^2}$ gegeben ($G$ … Gravitationskonstante).', 'die Gravitationskraft $F$',
       [('m_1', 'm_2', 'r', 'die Massen $m_1$ und $m_2$ jeweils', 'der Abstand $r$')], lambda u, w: u * u / (w * w)),
      ('Die kinetische Energie eines Körpers mit der Masse $m$ und der Geschwindigkeit $v$ ist $E = \\frac{m \\cdot v^2}{2}$.', 'die kinetische Energie $E$',
       [('m', None, 'v', 'die Masse $m$', 'die Geschwindigkeit $v$')], lambda u, w: u * w * w),
      ('Das Volumen eines Drehzylinders mit dem Radius $r$ und der Höhe $h$ ist $V = r^2 \\cdot \\pi \\cdot h$.', 'das Volumen $V$',
       [('h', None, 'r', 'die Höhe $h$', 'der Radius $r$')], lambda u, w: u * w * w)]
WORD = {2: 'verdoppelt', 3: 'verdreifacht', Fr(1, 2): 'halbiert', Fr(1, 3): 'gedrittelt', 4: 'vervierfacht'}
for ctx, what, ((_, _, _, A, B),), f in CT:
    for u, w in grid([2, 3, Fr(1, 2), 4], [Fr(1, 2), 2, 3, Fr(1, 3)]):
        ok = Fr(f(Fr(u), Fr(w)))
        chg = f'{A} {WORD[u]} und {B} {WORD[w]} wird'.replace('jeweils verdoppelt', 'jeweils verdoppelt')
        if 'jeweils' in A:
            chg = f'{A} {WORD[u]} werden und {B} {WORD[w]} wird'
        wr = [Fr(f(Fr(u), 1 / Fr(w))), Fr(u * u * w), Fr(u * u) / w, Fr(u) / (w * w), Fr(u * w), Fr(u) * w * w * (u if 'jeweils' in A else 1)]
        o = four(fac(ok), [fac(x) for x in wr if x != ok])
        if o:
            V.append(dict(ctx=ctx, what=what, chg=chg, **o))
T.write(V)

# ---------------------------------------------------------------- 03 Quadratische Gleichung
T = Alt(P + '03', 'diskriminante-loesungsanzahl-lueckentext', 'Quadratische Gleichung', ['typ 1', 'quadratische gleichung', 'diskriminante', 'lösungsanzahl'], grade=9, diff=2)
T.gap('a1', 'AG 2.3', 'Die Anzahl der Lösungen der quadratischen Gleichung $[[o.eq]] = 0$ in der Menge der reellen Zahlen hängt von den Koeffizienten $[[o.r]]$, $[[o.s]]$ und $[[o.t]]$ ab.\n\nErgänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine mathematisch korrekte Aussage entsteht.\n\nDie quadratische Gleichung $[[o.eq]] = 0$ hat für alle $[[o.r]] \\neq 0$; $[[o.r]], [[o.s]], [[o.t]] \\in \\mathbb{R}$ genau dann **(1)**, wenn **(2)** gilt.',
      'Für $a \\cdot x^2 + b \\cdot x + c = 0$ entscheidet die Diskriminante $D = b^2 - 4 \\cdot a \\cdot c$: $D > 0$ zwei, $D = 0$ eine, $D < 0$ keine reelle Lösung.', 'Die Gleichung hat genau dann [[o.a1g1a]], wenn [[o.a1g2a]] gilt.')
V = []
for r, s, t in [('r', 's', 't'), ('a', 'b', 'c'), ('p', 'q', 'u'), ('a', 'c', 'd'), ('m', 'n', 'k'), ('u', 'v', 'w')]:
    eq = f'{r}x^2 + {s}x + {t}'
    D = f'{s}^2 - 4{r}{t}'
    for n_, rel in [('zwei reelle Lösungen', '>'), ('keine reelle Lösung', '<'), ('genau eine reelle Lösung', '=')]:
        others = [x for x in ['zwei reelle Lösungen', 'keine reelle Lösung', 'genau eine reelle Lösung'] if x != n_]
        wrongD = [f'${r}^2 - 4{s}{t} {rel} 0$', f'${t}^2 - 4{r}{s} {rel} 0$', f'${s}^2 + 4{r}{t} {rel} 0$', f'${s}^2 {rel} 4{r}{t}$'.replace(f'{s}^2 {rel} 4{r}{t}', f'{s}^2 {rel} 2{r}{t}')]
        if rel == '=':
            wrongD = [f'${t}^2 = 4{r}{s}$', f'${r}^2 = 4{s}{t}$', f'${s}^2 + 4{r}{t} = 0$', f'${s} = 2{r}{t}$']
        okD = f'${D} {rel} 0$' if R.random() < 0.6 else f'${s}^2 {rel} 4{r}{t}$'
        for _ in range(2):
            o1, w2 = R.sample(others, 2), R.sample(wrongD, 2)
            V.append(dict(eq=eq, r=r, s=s, t=t, a1g1a=n_, a1g1b=o1[0], a1g1c=o1[1], a1g2a=okD, a1g2b=w2[0], a1g2c=w2[1]))
T.write(V)

skip(P + '04', 'grafikgebunden', 'Pfeil für a − b in eine Abbildung mit nur grafisch gegebenen Vektoren zeichnen')

# ---------------------------------------------------------------- 05 Parallele Geraden
T = Alt(P + '05', 'parallelitaet-gerade-funktion-und-parameterform-begruenden', 'Parallele Geraden', ['typ 1', 'gerade', 'parallel', 'richtungsvektor', 'steigung'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Gegeben sind Gleichungen der Geraden $g$ und $h$. Die beiden Geraden sind nicht ident.\n\n$g\\colon y = [[o.g]]$\n\n$h\\colon X = [[o.P]] + s \\cdot [[o.v]]$ mit $s \\in \\mathbb{R}$\n\nKreuzen Sie die Begründung an, die zeigt, dass diese beiden Geraden parallel zueinander liegen.',
     'Ein Richtungsvektor $\\begin{pmatrix} a \\\\ b \\end{pmatrix}$ mit $a \\neq 0$ gehört zur Steigung $k = \\frac{b}{a}$. Parallele Geraden haben die gleiche Steigung.', '[[o.a1A]]')
V = []
for (a, b), d, m in grid([(4, -1), (2, 1), (3, 2), (5, -2), (1, 3), (2, -3), (4, 3)], [8, -2, 5], [1, 2, -1]):
    k = Fr(b, a)
    g = (f'{fr(k)} \\cdot x' if k not in (1, -1) else ('x' if k == 1 else '-x')) + (f' + {d}' if d > 0 else f' - {-d}')
    v = (m * a, m * b)
    px = R.choice([1, 2, -1, 3, 0])
    py = int(k * px + d) + R.choice([2, -3, 4]) if k.denominator == 1 else R.randint(-4, 6)
    if k * px + d == py:
        py += 1
    vt = f'${col(*v)}$'
    ok = f'Die Steigung von $g$ ist $k = {fr(k)}$, und der Richtungsvektor {vt} von $h$ hat ebenfalls die Steigung $\\frac{{{v[1]}}}{{{v[0]}}} = {fr(k)}$.'
    wr = [f'Der Richtungsvektor {vt} von $h$ steht normal auf den Vektor $\\begin{{pmatrix}} 1 \\\\ {fr(k)} \\end{{pmatrix}}$.',
          f'Die Steigung von $g$ ist $k = {fr(k)}$, und der Richtungsvektor von $h$ hat die Steigung $\\frac{{{v[0]}}}{{{v[1]}}}$, also den Kehrwert.',
          f'Der Punkt ${col(px, py)}$ liegt sowohl auf $g$ als auch auf $h$.',
          f'Der Vektor $\\begin{{pmatrix}} {fr(k)} \\\\ {d} \\end{{pmatrix}}$ aus der Gleichung von $g$ ist ein Vielfaches von {vt}.',
          f'Die Steigung von $g$ ist ${d}$, und die zweite Koordinate des Richtungsvektors von $h$ ist ebenfalls ${d}$.' if d == v[1] else f'Die Steigung von $g$ ist $k = {d}$, und es gilt ${d} \\cdot {v[0]} = {v[1]}$.']

    V.append(dict(g=g, P=col(px, py), v=col(*v), **four(ok, wr)))
T.write(V)

# ---------------------------------------------------------------- 06 Definition der Winkelfunktionen
T = Alt(P + '06', 'winkelfunktionen-im-rechtwinkeligen-dreieck-mit-beschriftung', 'Definition der Winkelfunktionen', ['typ 1', 'trigonometrie', 'winkelfunktionen', 'rechtwinkeliges dreieck'], grade=10, diff=1)
T.mc2('a1', 'AG 4.1', 'Gegeben ist ein rechtwinkeliges Dreieck $[[o.D]]$ mit dem rechten Winkel im Punkt $[[o.Rv]]$. Die Seite, die einem Eckpunkt gegenüberliegt, ist mit dem entsprechenden Kleinbuchstaben bezeichnet. Der Winkel $\\alpha$ liegt im Punkt $[[o.Av]]$, der Winkel $\\beta$ im Punkt $[[o.Bv]]$.\n\nKreuzen Sie jene beiden Gleichungen an, die für dieses Dreieck gelten.',
      'Die Hypotenuse liegt dem rechten Winkel gegenüber. Für einen spitzen Winkel gilt: $\\sin = \\frac{\\text{Gegenkathete}}{\\text{Hypotenuse}}$, $\\cos = \\frac{\\text{Ankathete}}{\\text{Hypotenuse}}$, $\\tan = \\frac{\\text{Gegenkathete}}{\\text{Ankathete}}$.', SOL2)
V = []
for letters in ['PQR', 'ABC', 'KLM', 'RST', 'UVW', 'DEF', 'XYZ']:
    for ri in range(3):
        rv = letters[ri]
        av, bv = [x for x in letters if x != rv]
        for A_, B_ in [(av, bv), (bv, av)]:
            h, ga, gb = rv.lower(), A_.lower(), B_.lower()   # Hypotenuse; Seite gegenüber α = a-Seite? -> Gegenkathete von α ist Seite gegenüber A_
            fq = lambda x, y: f'\\frac{{{x}}}{{{y}}}'
            tr = [f'$\\sin \\alpha = {fq(ga, h)}$', f'$\\cos \\alpha = {fq(gb, h)}$', f'$\\tan \\alpha = {fq(ga, gb)}$', f'$\\sin \\beta = {fq(gb, h)}$', f'$\\cos \\beta = {fq(ga, h)}$', f'$\\tan \\beta = {fq(gb, ga)}$']
            fa = [f'$\\sin \\alpha = {fq(gb, h)}$', f'$\\sin \\alpha = {fq(h, ga)}$', f'$\\cos \\alpha = {fq(ga, h)}$', f'$\\tan \\alpha = {fq(gb, ga)}$', f'$\\tan \\beta = {fq(ga, gb)}$', f'$\\cos \\beta = {fq(gb, h)}$', f'$\\sin \\beta = {fq(ga, gb)}$']
            V += [dict(D=letters, Rv=rv, Av=A_, Bv=B_, **x) for x in pick(tr, fa, 1)]
T.write(V)

# ---------------------------------------------------------------- 07 Zerfallsprozess
T = Alt(P + '07', 'halbwertszeit-aus-zwei-messwerten-aussagen', 'Zerfallsprozess', ['typ 1', 'exponentialfunktion', 'halbwertszeit', 'zerfall'], grade=10, diff=2)
T.mc2('a1', 'FA 5.5', 'Eine Funktion $N$ beschreibt einen exponentiellen Zerfallsprozess; dabei bezeichnet $t$ die Zeit in [[o.u]] und $N(t)$ die zum Zeitpunkt $t$ vorhandene Menge des zerfallenden Stoffes in Milligramm. Es gilt $N(0) = [[o.N0]]$ und $N([[o.t1]]) = [[o.N1]]$.\n\nMit $t_H$ ist diejenige Zeitspanne gemeint, nach deren Ablauf die ursprüngliche Menge des zerfallenden Stoffes auf die Hälfte gesunken ist.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Bestimmen Sie, wie oft sich die Menge von $N(0)$ bis zum angegebenen Messwert halbiert hat. Nach jeder Halbwertszeit ist nur mehr die Hälfte vorhanden.', SOL2)
V = []
for N0, tH, m, u in grid([800, 1200, 640, 960, 400, 2000], [3, 2, 5, 4, 6, 8], [2, 3], ['Tagen', 'Stunden', 'Jahren']):
    t1, N1 = m * tH, N0 // 2 ** m
    tr = [f'$t_H = {tH}$', f'$N(t_H) = {N0 // 2}$', f'$N({2 * tH}) = {N0 // 4}$', f'$N({tH}) = {N0 // 2}$']
    fa = [f'$t_H = {t1 // 2}$' if t1 // 2 != tH else f'$t_H = {t1}$', f'$t_H = {t1}$', f'$t_H = {tH * 2}$' if m == 3 else f'$t_H = {tH + 1}$', f'$N(t_H) = {N0 // 2 + 100}$', f'$N(2 \\cdot t_H) = 0$', f'$N({2 * tH}) = {N0 // 2 + N0 // 4}$']
    tr2 = R.sample([tr[0], R.choice(tr[1:])], 2)
    fa = list(dict.fromkeys(x for x in fa if x not in tr))
    if len(fa) < 3:
        continue
    f3 = R.sample(fa, 3)
    V.append(dict(u=u, N0=N0, t1=t1, N1=N1, a1R1=tr2[0], a1R2=tr2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

skip(P + '08', 'im-srdp-pool', 'srdp-fa-steigung-einer-linearen-funktion-darstellungen')
skip(P + '09', 'im-srdp-pool', 'srdp-fa-parameter-aus-graph')

# ---------------------------------------------------------------- 10 Wachstum
T = Alt(P + '10', 'exponentielles-wachstum-werte-aus-tabelle-fortsetzen', 'Wachstum', ['typ 1', 'exponentialfunktion', 'wachstum', 'tabelle'], grade=10, diff=1)
T.mc('a1', 'FA 5.3', 'Die Funktion $f$ beschreibt einen exponentiellen Wachstumsprozess der Form $f(t) = c \\cdot a^t$ in Abhängigkeit von der Zeit $t$. Es gilt $f([[o.t0]]) = [[o.y0]]$ und $f([[o.t1]]) = [[o.y1]]$.\n\nKreuzen Sie diejenige Zeile an, die die Werte $f([[o.ta]])$ und $f([[o.tb]])$ korrekt angibt.',
     'Bei exponentiellem Wachstum wird der Funktionswert pro Zeiteinheit mit demselben Faktor $a$ multipliziert. Bestimmen Sie $a$ aus den beiden gegebenen Werten.', '[[o.a1A]]')
V = []
for c, a in grid([400, 200, 1000, 320, 640, 250, 800], [Fr(3, 2), 2, Fr(5, 4), Fr(1, 2), 3, Fr(3, 4)]):
    for t0 in [0, 1]:
        f_ = lambda t: c * a ** t
        vals = [f_(t) for t in range(t0, t0 + 4)]
        if any(Fr(v).denominator != 1 for v in vals):
            continue
        y0, y1, ya, yb = [int(v) for v in vals]
        row = lambda p, q: f'$f({t0 + 2}) = {dm(p)}$, $f({t0 + 3}) = {dm(q)}$'
        d = y1 - y0
        wr = [row(y1 + d, y1 + 2 * d), row(ya, ya + d), row(y1 * 2, y1 * 3), row(yb, int(yb * a) if Fr(yb * a).denominator == 1 else yb + d)]
        o = four(row(ya, yb), [w for w in wr])
        if o:
            V.append(dict(t0=t0, y0=dm(y0), t1=t0 + 1, y1=dm(y1), ta=t0 + 2, tb=t0 + 3, **o))
T.write(V)

# ---------------------------------------------------------------- 11 Exponentialfunktion
T = Alt(P + '11', 'exponentialfunktion-funktionalgleichungen-pruefen', 'Exponentialfunktion', ['typ 1', 'exponentialfunktion', 'eigenschaften', 'rechenregeln'], grade=10, diff=2)
T.mc2('a1', 'FA 5.4', 'Eine reelle Funktion $f$ mit der Gleichung $f(x) = c \\cdot a^x$ ist eine Exponentialfunktion, für deren reelle Parameter $c$ und $a$ gilt: $c \\neq 0$, [[o.cond]].\n\nKreuzen Sie jene beiden Aussagen an, die auf diese Exponentialfunktion $f$ und alle Werte $k, h \\in \\mathbb{R}$ mit $k > 1$ zutreffen.',
      'Rechnen Sie mit den Potenzregeln: $a^{x + h} = a^x \\cdot a^h$. Eine Exponentialfunktion hat keine Nullstelle.', SOL2)
TR = ['$\\frac{f(x + h)}{f(x)} = a^h$', '$f(x + 1) = a \\cdot f(x)$', '$f(x + h) = f(x) \\cdot a^h$', '$f(x - 1) = \\frac{f(x)}{a}$', '$f(x + 2) = a^2 \\cdot f(x)$', '$f(0) = c$', '$f(x) \\neq 0$ für alle $x \\in \\mathbb{R}$']
FA = ['$f(k \\cdot x) = k \\cdot f(x)$', '$f(0) = 0$', '$f(x + h) = f(x) + f(h)$', '$f(x + 1) = f(x) + a$', '$f(x + h) = a \\cdot f(x) + h$', '$f(x \\cdot h) = f(x) \\cdot f(h)$']
V = []
for cond in ['$a > 1$', '$a > 0$ und $a \\neq 1$', '$0 < a < 1$']:
    V += [dict(cond=cond, **x) for x in pick(TR, FA, 14)]
T.write(V)

skip(P + '12', 'grafikgebunden', 'Parameteränderung aus zwei nur grafisch gegebenen Sinusgraphen ablesen')

# ---------------------------------------------------------------- 13 Prozente
T = Alt(P + '13', 'prozentaussagen-relative-aenderung-beurteilen', 'Prozente', ['typ 1', 'prozent', 'relative änderung', 'prozentpunkte'], grade=9, diff=2)
T.mc2('a1', 'FA 2.2', 'Zahlenangaben in Prozent ($\\%$) machen Anteile unterschiedlicher Größen vergleichbar.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Eine relative Änderung bezieht sich immer auf den Ausgangswert. Mehrere prozentuelle Änderungen werden multipliziert, nicht addiert.', SOL2)
TR, FA = [], []
for a, b in [(80, 100), (50, 60), (40, 50), (120, 150), (200, 250)]:
    p = Fr(b - a, a) * 100
    if p.denominator == 1:
        TR.append(f'Peters monatliches Taschengeld wurde von € ${a}$ auf € ${b}$ erhöht. Somit bekommt er jetzt um ${p}\\,\\%$ mehr als vorher.')
    q = Fr(b - a, b) * 100
    if q.denominator == 1 and q != p:
        FA.append(f'Peters monatliches Taschengeld wurde von € ${a}$ auf € ${b}$ erhöht. Somit bekommt er jetzt um ${q}\\,\\%$ mehr als vorher.')
for x, y, rel in [('2', '1{,}5', 25), ('4', '3', 25), ('5', '4', 20), ('2', '1', 50)]:
    TR.append(f'Wenn die Inflationsrate von ${x}\\,\\%$ auf ${y}\\,\\%$ gesunken ist, bedeutet das eine relative Abnahme der Inflationsrate um ${rel}\\,\\%$.')
FA += ['Wenn die Inflationsrate von $2\\,\\%$ auf $1{,}5\\,\\%$ gesunken ist, bedeutet das eine relative Abnahme der Inflationsrate um $0{,}5\\,\\%$.',
       'Wenn die Inflationsrate von $4\\,\\%$ auf $3\\,\\%$ gesunken ist, bedeutet das eine relative Abnahme der Inflationsrate um $1\\,\\%$.']
for z, f in [(200, 'Dreifache'), (100, 'Doppelte'), (300, 'Vierfache'), (50, '1,5-Fache')]:
    TR.append(f'Eine Zunahme um ${z}\\,\\%$ bedeutet eine Steigerung auf das {f}.')
FA += ['Eine Zunahme um $200\\,\\%$ bedeutet eine Steigerung auf das Doppelte.', 'Eine Zunahme um $300\\,\\%$ bedeutet eine Steigerung auf das Dreifache.']
for n, tot, each in [(5, 10, 2), (4, 20, 5), (2, 21, '10{,}5'), (3, 30, 10)]:
    FA.append(f'Ein Preis ist im Laufe der letzten ${n}$ Jahre um ${tot}\\,\\%$ gestiegen. Das bedeutet in jedem Jahr eine Steigerung von ${each}\\,\\%$ gegenüber dem Vorjahr.')
for d, u, res in [(20, 5, 15), (10, 10, 0), (20, 20, 0), (25, 10, 15)]:
    FA.append(f'Wenn ein Preis zunächst um ${d}\\,\\%$ gesenkt und kurze Zeit darauf wieder um ${u}\\,\\%$ erhöht wurde, dann ist er jetzt um ${res}\\,\\%$ niedriger als ursprünglich.' if res else f'Wenn ein Preis zunächst um ${d}\\,\\%$ gesenkt und kurze Zeit darauf wieder um ${u}\\,\\%$ erhöht wurde, dann ist er jetzt wieder gleich hoch wie ursprünglich.')
TR.append('Wenn ein Preis zunächst um $20\\,\\%$ gesenkt und kurze Zeit darauf wieder um $25\\,\\%$ erhöht wurde, dann ist er jetzt wieder gleich hoch wie ursprünglich.')
T.write(pick(TR, FA, 40))

skip(P + '14', 'grafikgebunden', 'Ableitungswerte aus einem nur grafisch gegebenen Polynomgraphen ordnen')

# ---------------------------------------------------------------- 15 Nikotin
T = Alt(P + '15', 'differenzengleichung-zufuhr-und-abbau-deuten', 'Nikotin', ['typ 1', 'differenzengleichung', 'kontext', 'prozent'], grade=10, diff=2)
T.gap('a1', 'FA 2.5', '[[o.ctx]] kann modellhaft durch die Differenzengleichung $x_{n+1} = [[o.q]] \\cdot x_n + [[o.c]]$ ($n$ in [[o.u]]) beschrieben werden.\n\nErgänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.\n\n[[o.per]] werden **(1)** zugeführt, und es werden **(2)** der vorhandenen Menge abgebaut.',
      'Der Faktor vor $x_n$ gibt an, welcher Anteil erhalten bleibt; der Rest wird abgebaut. Der konstante Summand ist die regelmäßige Zufuhr.', '[[o.per]] werden [[o.a1g1a]] zugeführt, und es werden [[o.a1g2a]] der vorhandenen Menge abgebaut.')
V = []
CT = [('Die Nikotinmenge $x$ (in mg) im Blut eines bestimmten Rauchers', 'Tagen', 'Täglich', 'mg'),
      ('Die Menge $x$ (in mg) eines Medikaments im Körper einer Patientin', 'Tagen', 'Täglich', 'mg'),
      ('Die Menge $x$ (in mg) eines Wirkstoffs im Blut eines Patienten bei regelmäßiger Einnahme', 'Stunden', 'Stündlich', 'mg'),
      ('Die Schadstoffmenge $x$ (in kg) in einem See', 'Wochen', 'Wöchentlich', 'kg')]
for ctx, u, per, unit in CT:
    for q, c in grid(['0{,}98', '0{,}95', '0{,}9', '0{,}85', '0{,}8', '0{,}75', '0{,}6'], ['0{,}03', '0{,}5', '2', '1{,}2', '0{,}25']):
        qv = float(q.replace('{,}', '.'))
        cv = float(c.replace('{,}', '.'))
        ab = round(100 - 100 * qv)
        gaps1 = [f'${c}$ {unit}', f'${dm(round(cv * qv, 4))}$ {unit}', f'${dm(round(cv / qv, 3))}$ {unit}', f'${dm(round(cv + qv, 3))}$ {unit}']
        gaps2 = [f'${ab}\\,\\%$', f'${round(100 * qv)}\\,\\%$', f'${dm(round(qv, 2))}\\,\\%$', f'${dm(round(100 * cv, 1))}\\,\\%$']
        g1 = [gaps1[0]] + R.sample(list(dict.fromkeys(gaps1[1:])), 2)
        g2 = [gaps2[0]] + R.sample([x for x in dict.fromkeys(gaps2[1:]) if x != gaps2[0]], 2)
        V.append(dict(ctx=ctx, q=q, c=c, u=u, per=per, a1g1a=g1[0], a1g1b=g1[1], a1g1c=g1[2], a1g2a=g2[0], a1g2b=g2[1], a1g2c=g2[2]))
T.write(V)

# ---------------------------------------------------------------- 16 Eigenschaften einer Funktion
T = Alt(P + '16', 'eigenschaften-von-f-aus-linearer-ableitung', 'Eigenschaften einer Funktion', ['typ 1', 'ableitung', 'monotonie', 'extremstelle', 'krümmung'], grade=11, diff=2)
T.mc2('a1', 'AN 3.3', 'Von einer reellen Polynomfunktion $f$ ist die Gleichung der Ableitungsfunktion $f\'$ gegeben: $f\'(x) = [[o.fp]]$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Wo $f\' > 0$ ist, steigt $f$; wo $f\' < 0$ ist, fällt $f$. Ein Vorzeichenwechsel von $f\'$ ergibt eine Extremstelle. Die Krümmung hängt vom Vorzeichen von $f\'\' $ ab, hier von der Steigung der Geraden $f\'$.', SOL2)
V = []
for m, z in grid([-1, 1, -2, 2, Fr(-1, 2), Fr(1, 2), 3, -3], [2, -1, 3, 1, -2, 4]):
    c0 = -m * z  # f'(x) = m x + c0, Nullstelle z
    fp = poly([m, c0]) if m.__class__ is int or Fr(m).denominator == 1 else f'{fr(m)} \\cdot x' + (f' + {fr(c0)}' if c0 > 0 else f' - {fr(-c0)}')
    if isinstance(m, int):
        fp = poly([m, int(c0)])
    ext = 'Maximumstelle' if m < 0 else 'Minimumstelle'
    noext = 'Minimumstelle' if m < 0 else 'Maximumstelle'
    kr = 'Rechtskrümmung (negative Krümmung)' if m < 0 else 'Linkskrümmung (positive Krümmung)'
    kr2 = 'Linkskrümmung (positive Krümmung)' if m < 0 else 'Rechtskrümmung (negative Krümmung)'
    lo, hi = (z - 2, z - 1) if True else None
    mono_true = 'steigend' if m > 0 else 'fallend'   # rechts von z
    tr = [f'Die Stelle $x = {z}$ ist eine lokale {ext} von $f$.', f'Die Tangente an den Graphen der Funktion $f$ im Punkt $(0 \\mid f(0))$ hat die Steigung ${fr(c0)}$.',
          f'Der Graph der Funktion $f$ weist im Intervall $\\lbrack {z}; {z + 1} \\rbrack$ eine {kr} auf.', f'Im Intervall $\\lbrack {z}; {z + 2} \\rbrack$ ist $f$ streng monoton {mono_true}.']
    fa = [f'Die Stelle $x = {z}$ ist eine Wendestelle von $f$.', f'Die Stelle $x = {z}$ ist eine lokale {noext} von $f$.', f'Die Tangente an den Graphen der Funktion $f$ im Punkt $(0 \\mid f(0))$ hat die Steigung ${fr(m)}$.' if m != c0 else f'Die Tangente an den Graphen der Funktion $f$ im Punkt $(0 \\mid f(0))$ hat die Steigung $0$.',
          f'Der Graph der Funktion $f$ weist im Intervall $\\lbrack {z}; {z + 1} \\rbrack$ eine {kr2} auf.', f'Im Intervall $\\lbrack {z - 2}; {z} \\rbrack$ ist $f$ streng monoton {mono_true}.', f'Die Stelle $x = 0$ ist eine Wendestelle von $f$.']
    if c0 == 0:
        continue
    V += [dict(fp=fp, **x) for x in pick(tr, fa, 1)]
T.write(V)

# ---------------------------------------------------------------- 17 Schnitt zweier Funktionen
T = Alt(P + '17', 'differenz-zweier-integrale-flaeche-beschreiben', 'Schnitt zweier Funktionen', ['typ 1', 'integral', 'fläche zwischen kurven', 'schnittpunkte'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Gegeben sind die beiden reellen Funktionen $f$ und $g$ mit den Gleichungen $f(x) = [[o.f]]$ und $g(x) = [[o.g]]$.\n\nKreuzen Sie diejenige Beschreibung an, die jene Fläche angibt, deren Inhalt $A$ mit $A = \\int_{[[o.lo]]}^{[[o.hi]]} g(x)\\,\\mathrm{d}x - \\int_{[[o.lo]]}^{[[o.hi]]} f(x)\\,\\mathrm{d}x$ berechnet werden kann.',
     'Bestimmen Sie die Schnittstellen von $f$ und $g$. Die Differenz der Integrale ist die Fläche zwischen den beiden Graphen, wenn im ganzen Intervall $g(x) \\geq f(x)$ gilt.', '[[o.a1A]]')
V = []
for a, k in grid([1, 2, Fr(1, 2), 3], [2, 1, 3, 4]):
    f = ('' if a == 1 else f'{fr(a)} \\cdot ') + 'x^2'
    c = 2 * a * k * k
    g = '-' + ('' if a == 1 else f'{fr(a)} \\cdot ') + f'x^2 + {fr(c)}'
    for lo, hi in [(-k, k), (0, k)]:
        rng = f'$\\lbrack {lo}; {hi} \\rbrack$'
        if lo == -k:
            ok = 'die gesamte Fläche, die von den Graphen von $f$ und $g$ eingeschlossen wird'
            wr = [f'die Fläche zwischen dem Graphen von $g$ und der $x$-Achse im Intervall {rng}', f'die Fläche zwischen dem Graphen von $f$ und der $x$-Achse im Intervall {rng}',
                  f'jener Teil der von $f$ und $g$ eingeschlossenen Fläche, der im Intervall $\\lbrack 0; {k} \\rbrack$ liegt', f'die Fläche zwischen dem Graphen von $g$ und der $x$-Achse im Intervall {rng}, vermehrt um die Fläche unter dem Graphen von $f$']
        else:
            ok = 'jener Teil der von $f$ und $g$ eingeschlossenen Fläche, der rechts der senkrechten Achse liegt'
            wr = ['die gesamte Fläche, die von den Graphen von $f$ und $g$ eingeschlossen wird', f'die Fläche zwischen dem Graphen von $g$ und der $x$-Achse im Intervall {rng}',
                  f'die Fläche zwischen dem Graphen von $f$ und der $x$-Achse im Intervall {rng}', 'jener Teil der von $f$ und $g$ eingeschlossenen Fläche, der links der senkrechten Achse liegt']
        for _ in range(2):
            V.append(dict(f=f, g=g, lo=lo, hi=hi, **four(ok[0].upper() + ok[1:], [w[0].upper() + w[1:] for w in wr])))
T.write(V)

skip(P + '18', 'grafikgebunden', 'Gesamtwachstum als Fläche unter einem nur grafisch gegebenen Geschwindigkeitsgraphen')
skip(P + '19', 'grafikgebunden', 'Aussagen über ein reales Balkendiagramm der Schulstatistik 2009/10')
skip(P + '20', 'grafikgebunden', 'Aussagen über zwei nur grafisch gegebene Boxplots (Schulweg)')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-arithmetisches-mittel-erweiterte-liste')

# ---------------------------------------------------------------- 22 Hausübungskontrolle
T = Alt(P + '22', 'zufallsauswahl-ohne-zuruecklegen-zwei-gruppen', 'Hausübungskontrolle', ['typ 1', 'wahrscheinlichkeit', 'ohne zurücklegen', 'kombinatorik'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', '[[o.ctx]]\n\nKreuzen Sie die Wahrscheinlichkeit an, dass [[o.ask]].',
     'Ohne Zurücklegen: Multiplizieren Sie die Wahrscheinlichkeiten entlang eines Pfads und zählen Sie, wie viele Reihenfolgen zum Ereignis gehören (oder rechnen Sie mit Binomialkoeffizienten).', '[[o.a1A]]')
V = []
CT = [('Eine Lehrerin wählt am Beginn der Mathematikstunde nach dem Zufallsprinzip $3$ Schüler/innen aus, die an der Tafel die Lösungsansätze der Hausübungsaufgaben erklären müssen. Es sind $[[a]]$ Burschen und $[[b]]$ Mädchen anwesend.', '$2$ Burschen und $1$ Mädchen ausgewählt werden', '$1$ Bursche und $2$ Mädchen ausgewählt werden'),
      ('Aus einer Gruppe von $[[a]]$ Erwachsenen und $[[b]]$ Jugendlichen werden zufällig $3$ Personen für eine Umfrage ausgewählt.', 'genau $2$ Erwachsene und $1$ Jugendliche/r ausgewählt werden', 'genau $1$ Erwachsene/r und $2$ Jugendliche ausgewählt werden'),
      ('In einer Schachtel liegen $[[a]]$ rote und $[[b]]$ grüne Kugeln. Es werden zufällig $3$ Kugeln ohne Zurücklegen gezogen.', 'genau $2$ rote und $1$ grüne Kugel gezogen werden', 'genau $1$ rote und $2$ grüne Kugeln gezogen werden')]
pct = lambda x: f'$\\approx {dm(round(100 * float(x), 1))}\\,\\%$'
for ctx, ask1, ask2 in CT:
    for a, b in grid([12, 10, 8, 15, 6, 9], [8, 5, 10, 7, 4]):
        n = a + b
        for which in (1, 2):
            x, y = (a, b) if which == 1 else (b, a)
            p = Fr(x, n) * Fr(x - 1, n - 1) * Fr(y, n - 2) * 3
            wr = [p / 3, Fr(x, n) ** 2 * Fr(y, n) * 3, Fr(x, n) ** 2 * Fr(y, n), Fr(x, n) * Fr(x - 1, n - 1) * Fr(y, n - 2) * 2, 1 - p]
            o = four(pct(p), [pct(w) for w in wr if pct(w) != pct(p)])
            if o:
                V.append(dict(ctx=ctx.replace('[[a]]', str(a)).replace('[[b]]', str(b)), ask=ask1 if which == 1 else ask2, **o))
T.write(V)

skip(P + '23', 'grafikgebunden', 'Schraffierte Fläche nur in der Abbildung einer diskreten Verteilung gegeben')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-multiple-choice-mindestens-k-richtig')
