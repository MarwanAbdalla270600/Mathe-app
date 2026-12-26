"""Altmatura AHS, Haupttermin 2018 (Mai 2018) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(18011)
P = 'ahs-2018-PT1-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
cv = lambda v: f'\\begin{{pmatrix}} {v[0]} \\\\ {v[1]} \\end{{pmatrix}}'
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


# ---------------------------------------------------------------- 01 Zusammenhang zweier Variablen
T = Alt(P + '01', 'produkt-zweier-variablen-konstant-aussagen', 'Zusammenhang zweier Variablen', ['typ 1', 'terme', 'vorzeichen', 'äquivalenzumformung'], grade=9, diff=2)
T.mc2('a1', 'AG 2.1', 'Für $a, b \\in \\mathbb{R}$ gilt der Zusammenhang $a \\cdot b = [[o.c]]$.\n\nKreuzen Sie die beiden Aussagen an, die in jedem Fall zutreffen.',
      'Überlegen Sie, welche Vorzeichen $a$ und $b$ haben können, und prüfen Sie jede Umformung durch Ausmultiplizieren.', SOL2)
V = []
for c in [1, 2, 4, 5, 9, 12, -1, -2, -3, -6, -8]:
    st = [('Wenn $a$ kleiner als null ist, dann ist auch $b$ kleiner als null.', c > 0), ('Die Vorzeichen von $a$ und $b$ können unterschiedlich sein.', c < 0),
          (f'Für jedes $n \\in \\mathbb{{N}}$ gilt: $(a - n) \\cdot (b + n) = {c}$.', False), (f'Für jedes $n \\in \\mathbb{{N}} \\setminus \\{{0\\}}$ gilt: $(a \\cdot n) \\cdot \\frac{{b}}{{n}} = {c}$.', True),
          ('Es gilt: $a \\neq b$.', c < 0), ('Es gilt: $a \\neq 0$ und $b \\neq 0$.', True), (f'Es gilt: $(-a) \\cdot (-b) = {c}$.', True),
          (f'Es gilt: $a + b = {c}$.', False), (f'Für jedes $n \\in \\mathbb{{N}}$ gilt: $(a + n) \\cdot (b + n) = {c}$.', False), (f'Es gilt: $\\frac{{a}}{{b}} = {c}$.', False),
          ('Wenn $a$ größer als null ist, dann ist auch $b$ größer als null.', c > 0)]
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    V += [dict(c=c, **d) for d in pick(tr, fa, 6)]
T.write(V)

# ---------------------------------------------------------------- 02 Solaranlagen
T = Alt(P + '02', 'foerderung-term-interpretieren-haushalte-prozent', 'Solaranlagen', ['typ 1', 'terme', 'prozent', 'interpretation'], grade=9, diff=1)
T.mc('a1', 'AG 2.1', 'Eine Gemeinde unterstützt den Neubau von [[o.obj]] in $h$ Haushalten mit jeweils $p\\,\\%$ der Anschaffungskosten. Das arithmetische Mittel der Anschaffungskosten pro Haushalt beträgt $e$ Euro.\n\nKreuzen Sie die zutreffende Interpretation des Terms $[[o.term]]$ an.',
     'Übersetzen Sie die Faktoren: $h \\cdot e$ sind die gesamten Anschaffungskosten, $\\frac{p}{100}$ ist der geförderte Anteil.', '[[o.a1A]]')
TERMS = [('h \\cdot e \\cdot \\frac{p}{100}', 'Der Term gibt an, wie viel Euro die Gemeinde insgesamt an Förderung auszahlt.'),
         ('e \\cdot \\frac{p}{100}', 'Der Term gibt an, wie viel Euro ein Haushalt im Durchschnitt an Förderung erhält.'),
         ('h \\cdot e', 'Der Term gibt die gesamten Anschaffungskosten (in Euro) aller geförderten Haushalte an.'),
         ('h \\cdot e \\cdot \\left(1 - \\frac{p}{100}\\right)', 'Der Term gibt an, wie viel Euro die geförderten Haushalte insgesamt selbst bezahlen.'),
         ('e \\cdot \\left(1 - \\frac{p}{100}\\right)', 'Der Term gibt an, wie viel Euro ein Haushalt im Durchschnitt selbst bezahlt.'),
         ('\\frac{h \\cdot p}{100}', 'Der Term gibt an, wie viele Haushalte gefördert werden.')]
V = []
for obj, i, rep in grid(['Solaranlagen', 'Wärmepumpen', 'Photovoltaikanlagen', 'Regenwassertanks', 'Lastenrädern'], range(5), range(4)):
    term, ok = TERMS[i]
    V.append(dict(obj=obj, term=term, **four(ok, [t[1] for j, t in enumerate(TERMS) if j != i])))
T.write(V)

# ---------------------------------------------------------------- 03 Lösungsfälle quadratischer Gleichungen
T = Alt(P + '03', 'quadratische-gleichung-loesungsanzahl-aus-vorzeichen', 'Lösungsfälle quadratischer Gleichungen', ['typ 1', 'quadratische gleichung', 'diskriminante', 'lösungsfälle'], grade=9, diff=2)
T.mc('a1', 'AG 2.3', 'Gegeben ist eine quadratische Gleichung der Form $[[o.eq]] = 0$ in der Variablen $x$ mit den Koeffizienten $[[o.r]], [[o.s]], [[o.t]] \\in \\mathbb{R}$, $[[o.r]] \\neq 0$. Es gilt: [[o.cond]].\n\nKreuzen Sie die zutreffende Aussage über die Anzahl der reellen Lösungen an.',
     'Betrachten Sie die Diskriminante $D = [[o.s]]^2 - 4 \\cdot [[o.r]] \\cdot [[o.t]]$.', '[[o.a1A]]')
V = []
for (r, s, t), case, ph in grid([('r', 's', 't'), ('a', 'b', 'c'), ('p', 'q', 'w'), ('u', 'v', 'k'), ('m', 'n', 'd')], ['opp', 'zero_same', 'disc0', 'tzero'], [0, 1]):
    D = f'{s}^2 - 4 \\cdot {r} \\cdot {t}'
    if case == 'opp':
        cond = [f'${r}$ und ${t}$ haben verschiedene Vorzeichen', f'${r} \\cdot {t} < 0$'][ph]
        ok = f'Die Gleichung hat genau zwei reelle Lösungen, weil $-4 \\cdot {r} \\cdot {t} > 0$ und damit $D = {D} > 0$ ist.'
    elif case == 'zero_same':
        cond = [f'${s} = 0$, und ${r}$ und ${t}$ haben dasselbe Vorzeichen', f'${s} = 0$ und ${r} \\cdot {t} > 0$'][ph]
        ok = f'Die Gleichung hat keine reelle Lösung, weil $D = -4 \\cdot {r} \\cdot {t} < 0$ ist.'
    elif case == 'disc0':
        cond = [f'${s}^2 = 4 \\cdot {r} \\cdot {t}$', f'${D} = 0$'][ph]
        ok = f'Die Gleichung hat genau eine reelle Lösung, weil $D = 0$ ist.'
    else:
        cond = [f'${t} = 0$ und ${s} \\neq 0$', f'${s} \\neq 0$ und ${t} = 0$'][ph]
        ok = f'Die Gleichung hat genau zwei reelle Lösungen, nämlich $x = 0$ und $x = -\\frac{{{s}}}{{{r}}}$.'
    wr = [f'Die Gleichung hat keine reelle Lösung, weil $D = {D} < 0$ ist.', f'Die Gleichung hat genau eine reelle Lösung, weil $D = 0$ ist.',
          f'Die Gleichung hat genau zwei reelle Lösungen, weil $D = {D} > 0$ ist.', f'Die Anzahl der reellen Lösungen hängt vom Wert von ${s}$ ab.',
          f'Die Gleichung hat unendlich viele reelle Lösungen.']
    if case == 'opp':
        wr = [w for w in wr if 'genau zwei' not in w]
    if case == 'zero_same':
        wr = [w for w in wr if 'keine reelle' not in w]
    if case == 'tzero':
        wr = [w for w in wr if 'genau zwei' not in w]
    V.append(dict(eq=f'{r} \\cdot x^2 + {s} \\cdot x + {t}', r=r, s=s, t=t, cond=cond, **four(ok, wr)))
T.write(V)

# ---------------------------------------------------------------- 04 Kräfte
T = Alt(P + '04', 'kraefte-gleichgewicht-vierter-vektor', 'Kräfte', ['typ 1', 'vektoren', 'vektoraddition', 'kräfte'], grade=10, diff=1)
T.mc('a1', 'AG 3.3', 'An einem Massenpunkt $M$ greifen drei Kräfte an, die durch die Vektoren $\\vec{a} = [[o.a]]$, $\\vec{b} = [[o.b]]$ und $\\vec{c} = [[o.c]]$ gegeben sind.\n\nKreuzen Sie den Kraftvektor $\\vec{d}$ an, für den die Summe aller vier Kräfte (in jeder Komponente) gleich null ist.',
     'Es muss $\\vec{a} + \\vec{b} + \\vec{c} + \\vec{d} = \\vec{0}$ gelten.', '$\\vec{a} + \\vec{b} + \\vec{c} = [[o.s]]$, also [[o.a1A]]')
V = []
for _ in range(200):
    vs = [(R.randint(-5, 5), R.randint(-5, 5)) for _ in range(3)]
    if any(v == (0, 0) for v in vs):
        continue
    s = (sum(v[0] for v in vs), sum(v[1] for v in vs))
    if s == (0, 0) or 0 in s:
        continue
    d = (-s[0], -s[1])
    wr = [s, (d[0], s[1]), (s[0], d[1]), (d[1], d[0]), (-vs[0][0] - vs[1][0] + vs[2][0], -vs[0][1] - vs[1][1] + vs[2][1])]
    o = four(f'$\\vec{{d}} = {cv(d)}$', [f'$\\vec{{d}} = {cv(w)}$' for w in wr if w != d])
    if o:
        V.append(dict(a=cv(vs[0]), b=cv(vs[1]), c=cv(vs[2]), s=cv(s), **o))
    if len(V) >= 50:
        break
T.write(V)

# ---------------------------------------------------------------- 05 Rechter Winkel
T = Alt(P + '05', 'normalvektor-zu-strecke-zwischen-punkten', 'Rechter Winkel', ['typ 1', 'vektoren', 'normalvektor', 'skalarprodukt'], grade=10, diff=1)
T.mc('a1', 'AG 3.5', 'Gegeben ist eine Strecke $AB$ im $\\mathbb{R}^2$ mit $A = [[o.A]]$ und $B = [[o.B]]$.\n\nKreuzen Sie einen Vektor $\\vec{n} \\neq \\vec{0}$ an, der mit der Strecke $AB$ einen rechten Winkel einschließt.',
     'Berechnen Sie $\\overrightarrow{AB}$. Ein Vektor steht normal darauf, wenn das Skalarprodukt null ist.', '$\\overrightarrow{AB} = [[o.AB]]$ und $[[o.AB]] \\cdot [[o.n]] = 0$, also [[o.a1A]]')
V = []
for _ in range(300):
    A = (R.randint(-5, 6), R.randint(-5, 6)); B = (R.randint(-5, 6), R.randint(-5, 6))
    ab = (B[0] - A[0], B[1] - A[1])
    if 0 in ab or ab[0] == ab[1] or ab[0] == -ab[1]:
        continue
    k = R.choice([1, -1, 2])
    n = (-ab[1] * k, ab[0] * k)
    wr = [ab, (ab[1], ab[0]), (ab[0], -ab[1]), (-ab[0], ab[1]), A, B, (A[0] + B[0], A[1] + B[1])]
    wr = [w for w in wr if w != (0, 0) and w[0] * ab[0] + w[1] * ab[1] != 0]
    o = four(f'$\\vec{{n}} = {cv(n)}$', [f'$\\vec{{n}} = {cv(w)}$' for w in wr])
    if o:
        V.append(dict(A=f'({A[0]} \\mid {A[1]})', B=f'({B[0]} \\mid {B[1]})', AB=cv(ab), n=cv(n), **o))
    if len(V) >= 50:
        break
T.write(V)

# ---------------------------------------------------------------- 06 Sinus und Cosinus
T = Alt(P + '06', 'einheitskreis-winkel-aus-sinus-cosinus-beziehung', 'Sinus und Cosinus', ['typ 1', 'einheitskreis', 'sinus', 'cosinus', 'winkel'], grade=10, diff=2)
T.mc('a1', 'AG 4.2', 'Auf dem Einheitskreis legt der Punkt $P$ den Winkel $\\alpha = [[o.al]]°$ fest (gemessen von der positiven $x$-Achse gegen den Uhrzeigersinn). Ein Punkt $Q$ auf dem Einheitskreis soll in analoger Weise einen Winkel $\\beta \\in \\lbrack 0°; 360° \\lbrack$ festlegen, für den gilt:\n\n$\\sin(\\beta) = [[o.s]]$ und $\\cos(\\beta) = [[o.c]]$\n\nKreuzen Sie den Winkel $\\beta$ an.',
     'Die Beziehungen beschreiben eine Spiegelung des Punktes $P$ an einer Koordinatenachse bzw. am Ursprung.', '[[o.why]], also [[o.a1A]]')
REL = [('-\\sin(\\alpha)', '\\cos(\\alpha)', lambda a: (360 - a) % 360, 'Spiegelung an der $x$-Achse'), ('\\sin(\\alpha)', '-\\cos(\\alpha)', lambda a: (180 - a) % 360, 'Spiegelung an der $y$-Achse'),
       ('-\\sin(\\alpha)', '-\\cos(\\alpha)', lambda a: (180 + a) % 360, 'Spiegelung am Ursprung')]
V = []
for al, (s, c, f, why) in grid([20, 35, 50, 65, 70, 110, 130, 145, 160, 200, 215, 240, 250, 290, 310, 335], REL):
    b = f(al)
    cands = [g(al) for _, _, g, _ in REL] + [al, (90 - al) % 360, (90 + al) % 360]
    o = four(f'$\\beta = {b}°$', [f'$\\beta = {x}°$' for x in cands if x != b])
    V.append(dict(al=al, s=s, c=c, why=why + f' liefert $\\beta = {b}°$', **o))
T.write(V)

# ---------------------------------------------------------------- 07 Quadratische Pyramide
T = Alt(P + '07', 'pyramidenoberflaeche-funktion-zweier-variablen-aussagen', 'Quadratische Pyramide', ['typ 1', 'funktionen mehrerer variablen', 'oberfläche', 'proportionalität'], grade=10, diff=2)
T.mc('a1', 'FA 1.9', 'Die Oberfläche einer regelmäßigen quadratischen Pyramide kann als Funktion $O$ der Grundkantenlänge $a$ und der Höhe $h_1$ der Seitenfläche aufgefasst werden:\n\n$O(a, h_1) = a^2 + 2 \\cdot a \\cdot h_1$ mit $a \\in \\mathbb{R}^+$ und $h_1 > a$.\n\nKreuzen Sie die zutreffende Aussage an.',
     'Setzen Sie konkrete Werte ein und beachten Sie die Bedingung $h_1 > a$.', '[[o.why]], also: [[o.a1A]]')
V = []
for k in [1, 2, 3, 4, 5]:
    lo = 3 * k * k
    TRUE = [(f'Für $a = {k}$ cm ist die Oberfläche sicher größer als ${lo - R.choice([0, 1, k])}$ cm².', f'Für $a = {k}$ gilt $O > {k}^2 + 2 \\cdot {k} \\cdot {k} = {lo}$'),
            ('Werden sowohl $a$ als auch $h_1$ verdoppelt, so wird die Oberfläche vervierfacht.', '$O(2a, 2h_1) = 4a^2 + 8ah_1 = 4 \\cdot O(a, h_1)$'),
            ('Ist $a$ konstant, so ist $O$ eine lineare Funktion von $h_1$.', 'Bei konstantem $a$ ist $O = a^2 + (2a) \\cdot h_1$ linear in $h_1$')]
    FALSE = ['Ist $h_1$ konstant, dann ist die Oberfläche direkt proportional zu $a$.', 'Ist $a$ konstant, dann ist die Oberfläche direkt proportional zu $h_1$.',
             f'Für $a = {k}$ cm ist die Oberfläche sicher kleiner als ${lo * 4}$ cm².', 'Werden sowohl $a$ als auch $h_1$ verdoppelt, so wird die Oberfläche verdoppelt.',
             'Ist $h_1 = a^2$, dann kann die Oberfläche durch eine Exponentialfunktion in Abhängigkeit von $a$ beschrieben werden.', f'Für $a = {k}$ cm ist die Oberfläche sicher größer als ${lo + 2 * k}$ cm².']
    for t, why in TRUE:
        for _ in range(3):
            V.append(dict(why=why, **four(t, FALSE)))
T.write(V)

# ---------------------------------------------------------------- 08 Radfahrer
T = Alt(P + '08', 'zwei-radfahrer-weg-zeit-geraden-aussagen', 'Radfahrer', ['typ 1', 'lineare funktion', 'weg-zeit', 'geschwindigkeit'], grade=9, diff=2)
T.mc2('a1', 'FA 2.2', 'Zwei Radfahrer A und B fahren vom gleichen Startpunkt aus mit jeweils konstanter Geschwindigkeit auf einer geradlinigen Straße in dieselbe Richtung. Die Funktionen $s_A$ und $s_B$ beschreiben den zurückgelegten Weg (in Metern) in Abhängigkeit von der Zeit $t$ (in Minuten).\n\nDer Graph von $s_A$ beginnt im Punkt $(0 \\mid 0)$, jener von $s_B$ im Punkt $([[o.d]] \\mid 0)$. Beide Graphen sind Geraden(stücke) und schneiden einander im Punkt $([[o.T]] \\mid [[o.S]])$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Bestimmen Sie die Geschwindigkeiten aus den Steigungen: $v_A = \\frac{[[o.S]]}{[[o.T]]}$ und $v_B = \\frac{[[o.S]]}{[[o.T]] - [[o.d]]}$.', '$v_A = [[o.vA]]$ m/min, $v_B = [[o.vB]]$ m/min. ' + SOL2)
V = []
for d, T_, vA in grid([1, 2, 3, 4], [6, 8, 9, 10, 12], [150, 200, 250, 300]):
    if T_ <= d + 2:
        continue
    S = vA * T_; vB = Fr(S, T_ - d)
    if vB.denominator != 1:
        continue
    vB = int(vB); x = d + 2
    dist = abs(vA * x - vB * (x - d))
    st = [(f'Der Radfahrer B startet ${d}$ Minuten später als der Radfahrer A.', True), (f'Der Radfahrer A startet ${d}$ Minuten später als der Radfahrer B.', False),
          (f'Die Geschwindigkeit des Radfahrers A beträgt ${vA}$ Meter pro Minute.', True), (f'Die Geschwindigkeit des Radfahrers B beträgt ${vA}$ Meter pro Minute.', vB == vA),
          (f'Der Radfahrer B holt den Radfahrer A nach einer Fahrstrecke von ${dm(S / 1000)}$ Kilometern ein.', True),
          (f'${T_}$ Minuten nach dem Start von Radfahrer B sind die beiden Radfahrer gleich weit vom Startpunkt entfernt.', False),
          (f'${T_ - d}$ Minuten nach dem Start von Radfahrer B sind die beiden Radfahrer gleich weit vom Startpunkt entfernt.', True),
          (f'${x}$ Minuten nach der Abfahrt des Radfahrers A sind die beiden Radfahrer ${dist}$ Meter voneinander entfernt.', True),
          (f'${x}$ Minuten nach der Abfahrt des Radfahrers A sind die beiden Radfahrer ${dist + 100}$ Meter voneinander entfernt.', False),
          (f'Der Radfahrer B ist um ${vB + vA}$ Meter pro Minute schneller als der Radfahrer A.', False)]
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    V += [dict(d=d, T=T_, S=eu(S, 0), vA=vA, vB=vB, **dd) for dd in pick(tr, fa, 3)]
T.write(V)

skip(P + '09', 'im-srdp-pool', 'srdp-fa-parameter-ordnen-graphen')

# ---------------------------------------------------------------- 10 Polynomfunktion
T = Alt(P + '10', 'polynomfunktion-grad-ausschliessen-begruendung', 'Polynomfunktion', ['typ 1', 'polynomfunktion', 'grad', 'extremstellen', 'nullstellen'], grade=11, diff=2)
T.mc('a1', 'FA 4.3', 'Der Graph einer Polynomfunktion $f$ hat folgende Eigenschaft: [[o.prop]]\n\nKreuzen Sie die zutreffende Begründung an, warum $f$ keine Polynomfunktion [[o.gw]] Grades sein kann.',
     'Eine Polynomfunktion vom Grad $n$ hat höchstens $n$ Nullstellen, höchstens $n - 1$ Extremstellen und höchstens $n - 2$ Wendestellen.', '[[o.a1A]]')
GW = {2: 'zweiten', 3: 'dritten', 4: 'vierten'}
V = []
for n, kind, rep in grid([2, 3, 4], ['ext', 'null', 'wende', 'ende'], range(3)):
    if kind == 'ext':
        prop = f'Er hat ${n}$ lokale Extremstellen.'; ok = f'Eine Polynomfunktion {GW[n]} Grades hat höchstens ${n - 1}$ lokale Extremstelle{"n" if n > 2 else ""}.'
    elif kind == 'null':
        prop = f'Er schneidet die $x$-Achse an ${n + 1}$ Stellen.'; ok = f'Eine Polynomfunktion {GW[n]} Grades hat höchstens ${n}$ Nullstellen.'
    elif kind == 'wende':
        prop = f'Er hat ${n - 1}$ Wendestelle{"n" if n > 2 else ""}.'; ok = f'Eine Polynomfunktion {GW[n]} Grades hat höchstens ${n - 2}$ Wendestelle{"n" if n > 3 else ""}.' if n > 2 else 'Eine Polynomfunktion zweiten Grades hat keine Wendestelle.'
    else:
        if n % 2:
            prop = 'Für $x \\to -\\infty$ und für $x \\to +\\infty$ gehen die Funktionswerte jeweils gegen $+\\infty$.'
            ok = f'Bei einer Polynomfunktion {GW[n]} Grades streben die Funktionswerte für $x \\to -\\infty$ und $x \\to +\\infty$ in entgegengesetzte Richtungen.'
        else:
            prop = 'Für $x \\to -\\infty$ gehen die Funktionswerte gegen $-\\infty$, für $x \\to +\\infty$ gegen $+\\infty$.'
            ok = f'Bei einer Polynomfunktion {GW[n]} Grades streben die Funktionswerte für $x \\to -\\infty$ und $x \\to +\\infty$ in dieselbe Richtung.'
    wr = [f'Eine Polynomfunktion {GW[n]} Grades hat genau ${n}$ Nullstellen.', f'Eine Polynomfunktion {GW[n]} Grades hat stets genau ${n - 1}$ lokale Extremstellen.' if n > 2 else 'Eine Polynomfunktion zweiten Grades hat keine Extremstelle.',
          f'Eine Polynomfunktion {GW[n]} Grades ist stets streng monoton.', f'Eine Polynomfunktion {GW[n]} Grades hat mindestens ${n}$ Wendestellen.',
          f'Eine Polynomfunktion {GW[n]} Grades ist stets symmetrisch zur $y$-Achse.', f'Eine Polynomfunktion {GW[n]} Grades hat höchstens eine Nullstelle.']
    V.append(dict(prop=prop, gw=GW[n], **four(ok, wr)))
T.write(V)

# ---------------------------------------------------------------- 11 Zellkulturen
T = Alt(P + '11', 'exponentielle-veraenderung-wachstumsfaktor-zuordnen', 'Zellkulturen', ['typ 1', 'exponentialfunktion', 'wachstumsfaktor', 'prozent', 'zuordnen'], grade=10, diff=1)
T.match('a1', 'FA 5.3', 'In einem Experiment nimmt die Anzahl der Zellen in sechs Zellkulturen entweder exponentiell zu oder exponentiell ab. Dabei gibt $N_i(t)$ die Anzahl der Zellen in der $i$-ten Kultur $t$ Tage nach Beginn des Experiments an.\n\nOrdnen Sie den vier beschriebenen Veränderungen jeweils die zugehörige Funktionsgleichung zu.',
        'Eine Zunahme um $p\\,\\%$ pro Tag entspricht dem Faktor $1 + \\frac{p}{100}$, eine Abnahme um $p\\,\\%$ dem Faktor $1 - \\frac{p}{100}$.', '[[o.sol]]')
V = []
for p, q in grid([15, 20, 25, 35, 40, 60, 85], [10, 30, 45, 70, 75, 90]):
    if p == q:
        continue
    D = [('Die Anzahl der Zellen verdoppelt sich pro Tag.', 2), (f'Die Anzahl der Zellen nimmt pro Tag um ${p}\\,\\%$ zu.', 1 + p / 100),
         (f'Die Anzahl der Zellen nimmt pro Tag um ${q}\\,\\%$ ab.', 1 - q / 100), ('Die Anzahl der Zellen nimmt pro Tag um die Hälfte ab.', .5),
         ('Die Anzahl der Zellen verdreifacht sich pro Tag.', 3), (f'Die Anzahl der Zellen nimmt pro Tag um ${p}\\,\\%$ ab.', 1 - p / 100)]
    D = [d for d in D if d[1] not in (.5,) or q != 50]
    ch = R.sample(D, 4)
    facs = [c[1] for c in ch]
    dis = [x for x in [p / 100, q / 100, 1 + q / 100, 1.5, 1 - p / 100, 2, 3, .5] if x not in facs]
    dis = list(dict.fromkeys(dis))
    if len(dis) < 2:
        continue
    d2 = R.sample(dis, 2)
    eqs = [f'$N(t) = N(0) \\cdot {dm(f)}^t$' for f in facs + d2]
    V.append(dict(sol='; '.join(f'{c[0]} ↔ {e}' for c, e in zip(ch, eqs)), **{f'a1l{i + 1}': c[0] for i, c in enumerate(ch)}, **{f'a1r{i + 1}': e for i, e in enumerate(eqs)}))
T.write(V)

# ---------------------------------------------------------------- 12 Sinusfunktion
T = Alt(P + '12', 'sinusfunktion-a-b-aus-periode-und-wertebereich', 'Sinusfunktion', ['typ 1', 'sinusfunktion', 'periode', 'amplitude'], grade=11, diff=2)
T.mc('a1', 'FA 6.3', 'Für $a, b \\in \\mathbb{R}^+$ ist die Funktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ mit $f(x) = a \\cdot \\sin(b \\cdot x)$ gegeben. Bekannt ist:\n\n- Die (kleinste) Periode von $f$ ist $[[o.P]]$.\n- Die Differenz zwischen dem größten und dem kleinsten Funktionswert von $f$ beträgt $[[o.D]]$.\n\nKreuzen Sie die zutreffenden Werte von $a$ und $b$ an.',
     'Die Periode von $\\sin(b \\cdot x)$ ist $\\frac{2\\pi}{b}$; der Wertebereich von $f$ ist $\\lbrack -a; a \\rbrack$.', '$a = \\frac{[[o.D]]}{2}$ und $b = \\frac{2\\pi}{[[o.P]]}$, also [[o.a1A]]')
PER = [('\\pi', Fr(1)), ('2\\pi', Fr(2)), ('\\frac{\\pi}{2}', Fr(1, 2)), ('4\\pi', Fr(4)), ('\\frac{2\\pi}{3}', Fr(2, 3)), ('3\\pi', Fr(3)), ('\\frac{\\pi}{3}', Fr(1, 3))]
V = []
for (Ps, Pq), D in grid(PER, [2, 3, 4, 6, 8, 10, 5]):
    a = Fr(D, 2); b = 2 / Pq
    opts = [(a, b), (D, b), (a, 1 / b), (D, 1 / b), (a, Pq), (2 * a, Pq)]
    txt = [f'$a = {fr(x)}$, $b = {fr(y)}$' for x, y in opts]
    o = four(txt[0], txt[1:])
    if o:
        V.append(dict(P=Ps, D=D, **o))
T.write(V)

skip(P + '13', 'grafikgebunden', 'Werte müssen aus einem Liniendiagramm (AK-Wertschöpfungsbarometer, reale Daten) abgelesen werden')
skip(P + '14', 'dublette', 'am-ahs1-abkuehlung-momentane-und-mittlere-aenderungsrate')

# ---------------------------------------------------------------- 15 Kredittilgung
T = Alt(P + '15', 'kredit-schuldenstand-differenzengleichung', 'Kredittilgung', ['typ 1', 'differenzengleichung', 'zinsen', 'kredit'], grade=10, diff=2)
T.mc('a1', 'FA 5.4', 'Jemand hat einen Kredit aufgenommen. Am Ende eines jeden [[o.per]] erhöht sich der Schuldenstand aufgrund der Zinsen um $[[o.i]]\\,\\%$, anschließend wird eine Rate von $[[o.R]]$ Euro zurückgezahlt. $S(t)$ beschreibt den Schuldenstand am Ende von $t$ [[o.pers]].\n\nKreuzen Sie die zutreffende Differenzengleichung an.',
     'Zuerst wird der Schuldenstand mit dem Zinsfaktor multipliziert, danach wird die Rate abgezogen.', '[[o.a1A]]')
V = []
for (per, pers), i, Rt in grid([('Monats', 'Monaten'), ('Jahres', 'Jahren'), ('Quartals', 'Quartalen')], [Fr(4, 10), Fr(3, 10), Fr(5, 10), Fr(25, 10), Fr(3), Fr(2), Fr(15, 10)], [450, 600, 800, 1200, 2500, 5000]):
    q = dm(float(1 + i / 100)); ii = dm(float(i / 100))
    ok = f'$S(t + 1) = S(t) \\cdot {q} - {eu(Rt, 0)}$'
    wr = [f'$S(t + 1) = S(t) \\cdot {ii} - {eu(Rt, 0)}$', f'$S(t + 1) = (S(t) - {eu(Rt, 0)}) \\cdot {q}$', f'$S(t + 1) = S(t) + {ii} - {eu(Rt, 0)}$',
          f'$S(t + 1) = S(t) \\cdot {q} + {eu(Rt, 0)}$', f'$S(t + 1) = S(t) \\cdot {dm(float(1 + i))} - {eu(Rt, 0)}$']
    V.append(dict(per=per, pers=pers, i=dm(float(i)), R=eu(Rt, 0), **four(ok, wr)))
T.write(V)

skip(P + '16', 'im-srdp-pool', 'srdp-an-zweite-ableitung-stammfunktion')

# ---------------------------------------------------------------- 17 Funktionsgraph
T = Alt(P + '17', 'sattelpunkt-monoton-fallend-funktionsterm-waehlen', 'Funktionsgraph', ['typ 1', 'ableitung', 'sattelpunkt', 'monotonie'], grade=11, diff=2)
T.mc('a1', 'AN 3.3', 'Eine nicht konstante Funktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ hat folgende Eigenschaften:\n\n$f([[o.p]]) = [[o.q]]$, $f\'([[o.p]]) = 0$, $f\'\'([[o.p]]) = 0$ und $f\'(x) [[o.rel]] 0$ für alle $x \\in \\mathbb{R}$.\n\nKreuzen Sie den Funktionsterm an, der alle diese Eigenschaften hat.',
     'Die Bedingungen beschreiben einen Sattelpunkt (Terrassenpunkt) bei $([[o.p]] \\mid [[o.q]])$; zusätzlich muss $f$ überall [[o.mono]] sein.', '[[o.a1A]] erfüllt alle Bedingungen.')
sh = lambda p: 'x' if p == 0 else (f'(x - {p})' if p > 0 else f'(x + {-p})')
cs = lambda q: '' if q == 0 else (f' + {q}' if q > 0 else f' - {-q}')
V = []
for p, q, k, dec in grid([-3, -2, -1, 1, 2, 3, 4, 5], [-2, 1, 2, 3, 4], [1, 2, Fr(1, 2)], [True, False]):
    kk = '' if k == 1 else f'{fr(k)} \\cdot '
    sg = '-' if dec else ''
    ok = f'$f(x) = {sg}{kk}{sh(p)}^3{cs(q)}$'
    wr = [f'$f(x) = {"" if dec else "-"}{kk}{sh(p)}^3{cs(q)}$', f'$f(x) = {sg}{kk}{sh(p)}^2{cs(q)}$', f'$f(x) = {sg}{kk}{sh(-p)}^3{cs(q)}$', f'$f(x) = {sg}{kk}{sh(p)}^3{cs(-q)}$', f'$f(x) = {sg}{kk}{sh(q)}^3{cs(p)}$']
    wr = [w for w in wr if w != ok]
    o = four(ok, wr)
    if o:
        V.append(dict(p=p, q=q, rel='\\leq' if dec else '\\geq', mono='monoton fallend' if dec else 'monoton steigend', **o))
T.write(V)

skip(P + '18', 'im-srdp-pool', 'srdp-an-integral-aus-wertetabelle')
skip(P + '19', 'grafikgebunden', 'Aussagen über ein Punktwolkendiagramm mit 20 Datenpunkten – ohne Diagramm nicht sinnvoll umsetzbar')

# ---------------------------------------------------------------- 20 Spenden
T = Alt(P + '20', 'statistische-kennzahl-zu-frage-zuordnen-spenden', 'Spenden', ['typ 1', 'kennzahlen', 'quartile', 'median', 'zuordnen'], grade=10, diff=2)
T.match('a1', 'WS 1.3', 'Für einen guten Zweck spenden $[[o.n]]$ Personen Geld, wobei jede Person einen anderen Betrag spendet. Von diesem Datensatz ermittelt man Minimum, Maximum, arithmetisches Mittel, Median sowie unteres (erstes) und oberes (drittes) Quartil. [[o.who]] ist eine dieser Personen und spendet $[[o.e]]$ Euro.\n\nJede der vier Fragen kann unter Kenntnis einer dieser Kennzahlen korrekt beantwortet werden. Ordnen Sie den vier Fragen jeweils die entsprechende Kennzahl zu.',
        'Das obere Quartil trennt das oberste Viertel der Daten ab, der Median die obere Hälfte; die Summe aller Werte ergibt sich aus dem arithmetischen Mittel.', '[[o.sol]]')
V = []
for n, who, e in grid([20, 40, 60, 80, 100], ['Frau Müller', 'Herr Novak', 'Frau Berger', 'Herr Yilmaz'], [20, 50, 75, 100]):
    Q = [(f'Ist die Spende von {who} eine der ${n // 4}$ größten Spenden?', 'oberes Quartil'), (f'Ist die Spende von {who} eine der ${n // 2}$ größten Spenden?', 'Median'),
         (f'Ist die Spende von {who} die kleinste Spende?', 'Minimum'), (f'Wie viel Euro spenden die ${n}$ Personen insgesamt?', 'arithmetisches Mittel'),
         (f'Ist die Spende von {who} eine der ${n // 4}$ kleinsten Spenden?', 'unteres Quartil'), (f'Ist die Spende von {who} die größte Spende?', 'Maximum')]
    ch = R.sample(Q, 4)
    rest = [x for x in ['Minimum', 'Maximum', 'arithmetisches Mittel', 'Median', 'unteres Quartil', 'oberes Quartil'] if x not in [c[1] for c in ch]]
    V.append(dict(n=n, who=who, e=e, sol='; '.join(f'{c[0]} ↔ {c[1]}' for c in ch), **{f'a1l{i + 1}': c[0] for i, c in enumerate(ch)}, **{f'a1r{i + 1}': c[1] for i, c in enumerate(ch)}, a1r5=rest[0], a1r6=rest[1]))
T.write(V)

# ---------------------------------------------------------------- 21 Gummibären
T = Alt(P + '21', 'ziehen-ohne-zuruecklegen-mindestens-eins-gegenereignis', 'Gummibären', ['typ 1', 'wahrscheinlichkeit', 'gegenereignis', 'ohne zurücklegen'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', 'In einer Packung befinden sich $[[o.N]]$ [[o.obj]]. Davon sind $[[o.r]]$ [[o.col]], die übrigen haben andere Farben. Ein Kind entnimmt mit einem Griff $[[o.k]]$ [[o.obj]], ohne auf die Farbe zu achten.\n\nKreuzen Sie die Wahrscheinlichkeit an, dass mindestens einer der entnommenen [[o.obj2]] [[o.col]] ist.',
     'Verwenden Sie das Gegenereignis „keiner der entnommenen ist [[o.col]]“ und beachten Sie, dass ohne Zurücklegen gezogen wird.', '$1 - [[o.prod]] \\approx [[o.p]]$, also [[o.a1A]]')
V = []
for (obj, obj2, col), N, r, k in grid([('Gummibären', 'Gummibären', 'rot'), ('Murmeln', 'Murmeln', 'blau'), ('Bonbons', 'Bonbons', 'gelb'), ('Kugeln', 'Kugeln', 'grün')], [20, 30, 40, 50], [4, 6, 8, 10, 12, 16, 20], [2, 3, 4]):
    if r >= N - k:
        continue
    pn = 1.0; parts = []
    for j in range(k):
        pn *= (N - r - j) / (N - j); parts.append(f'\\frac{{{N - r - j}}}{{{N - j}}}')
    p = 1 - pn
    vals = [p, 1 - ((N - r) / N) ** k, k * r / N, r / N, pn, 1 - (N - r - k) / (N - k)]
    vals = [round(v, 3) for v in vals if 0 < v < 1]
    o = four(f'$\\approx {dm(vals[0])}$', [f'$\\approx {dm(v)}$' for v in vals[1:]])
    if o:
        V.append(dict(obj=obj, obj2=obj2, col=col, N=N, r=r, k=k, prod=' \\cdot '.join(parts), p=dm(vals[0]), **o))
T.write(V)

# ---------------------------------------------------------------- 22 Vergleich zweier Wahrscheinlichkeitsverteilungen
T = Alt(P + '22', 'zwei-verteilungen-tabellen-erwartungswert-streuung-aussagen', 'Vergleich zweier Wahrscheinlichkeitsverteilungen', ['typ 1', 'wahrscheinlichkeitsverteilung', 'erwartungswert', 'standardabweichung'], grade=11, diff=2)
T.mc2('a1', 'WS 3.1', 'Die Zufallsvariablen $X$ und $Y$ haben folgende Wahrscheinlichkeitsverteilungen:\n\n| $k$ | [[o.hk]] |\n|---|[[o.sep]]\n| $P(X = k)$ | [[o.hx]] |\n| $P(Y = k)$ | [[o.hy]] |\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Bei symmetrischen Verteilungen liegt der Erwartungswert in der Mitte; mehr Wahrscheinlichkeit an den Rändern bedeutet größere Standardabweichung.', '$E(X) = [[o.EX]]$, $E(Y) = [[o.EY]]$, $\\sigma(X) \\approx [[o.sX]]$, $\\sigma(Y) \\approx [[o.sY]]$. ' + SOL2)
SYM = [[1, 2, 4, 6, 4, 2, 1], [2, 3, 3, 4, 3, 3, 2], [1, 1, 3, 10, 3, 1, 1], [3, 2, 2, 6, 2, 2, 3], [0, 2, 4, 8, 4, 2, 0], [4, 3, 2, 2, 2, 3, 4], [1, 3, 4, 4, 4, 3, 1]]
V = []
for (ix, iy), st0, shift in grid(list(itertools.permutations(range(len(SYM)), 2)), [1, 2, 3], [0, 0, 1]):
    wx, wy = SYM[ix], SYM[iy]
    if sum(wx) != 20 or sum(wy) != 20:
        continue
    ks = list(range(st0, st0 + 7 + shift))
    px = [Fr(w, 20) for w in wx] + [Fr(0)] * shift
    py = [Fr(0)] * shift + [Fr(w, 20) for w in wy]
    E = lambda p: sum(k * q for k, q in zip(ks, p)); Va = lambda p: sum((k - E(p)) ** 2 * q for k, q in zip(ks, p))
    EX, EY, VX, VY = E(px), E(py), Va(px), Va(py)
    if VX == VY:
        continue
    cum = lambda p, a: sum(q for k, q in zip(ks, p) if k <= a)
    rng = lambda p, a, b: sum(q for k, q in zip(ks, p) if a <= k <= b)
    a = ks[2]; m = ks[3]; lo, hi = ks[2], ks[4]
    st = [('$E(X) = E(Y)$', EX == EY), ('$E(X) < E(Y)$', EX < EY), ('$\\sigma(X) > \\sigma(Y)$', VX > VY), ('$\\sigma(X) < \\sigma(Y)$', VX < VY),
          (f'$P(X \\leq {a}) < P(Y \\leq {a})$', cum(px, a) < cum(py, a)), (f'$P(X \\leq {a}) > P(Y \\leq {a})$', cum(px, a) > cum(py, a)),
          (f'$P({lo} \\leq X \\leq {hi}) = P({lo} \\leq Y \\leq {hi})$', rng(px, lo, hi) == rng(py, lo, hi)),
          (f'$P(X \\leq {m}) = {dm(float(cum(px, m)))}$', True), (f'$P(Y \\leq {m}) = {dm(float(cum(py, m) + Fr(1, 20)))}$', False)]
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    if len(tr) < 2 or len(fa) < 3:
        continue
    for d in pick(tr, fa, 1):
        V.append(dict(hk=' | '.join(f'${k}$' for k in ks), sep='---|' * len(ks), hx=' | '.join(f'${dm(float(q))}$' for q in px), hy=' | '.join(f'${dm(float(q))}$' for q in py),
                      EX=dm(float(EX)), EY=dm(float(EY)), sX=dm(round(math.sqrt(VX), 3)), sY=dm(round(math.sqrt(VY), 3)), **d))
T.write(V)

skip(P + '23', 'im-srdp-pool', 'srdp-ws-massenproduktion-mangelhafte-stuecke')

# ---------------------------------------------------------------- 24 Intervallbreite von Konfidenzintervallen
T = Alt(P + '24', 'vier-konfidenzintervalle-breite-vergleichen', 'Intervallbreite von Konfidenzintervallen', ['typ 1', 'konfidenzintervall', 'konfidenzniveau', 'stichprobenumfang'], grade=12, diff=2)
T.mc('a1', 'WS 4.1', 'Vier symmetrische Konfidenzintervalle für einen unbekannten Anteil werden auf dieselbe Weise aus dem Stichprobenumfang $n$, dem Konfidenzniveau $\\gamma$ und demselben relativen Anteil berechnet.\n\n| Konfidenzintervall | $n$ | $\\gamma$ |\n|---|---|---|\n[[o.tab]]\n\nKreuzen Sie die zutreffende Angabe an.',
     'Die Intervallbreite wird größer, wenn $\\gamma$ größer wird, und kleiner, wenn $n$ größer wird.', '[[o.why]], also [[o.a1A]]')
V = []
for n1, n2, g1, g2, perm in grid([200, 400, 500, 800], [1000, 1500, 2000, 3200], [90, 95], [98, 99], list(itertools.permutations('ABCD'))):
    rows = list(zip(perm, [(n1, g1), (n1, g2), (n2, g1), (n2, g2)]))
    rows.sort()
    tab = '\n'.join(f'| {L} | ${eu(n, 0)}$ | ${g}\\,\\%$ |' for L, (n, g) in rows)
    mn = next(L for L, v in rows if v == (n2, g1)); mx = next(L for L, v in rows if v == (n1, g2))
    lbl = lambda a, b: f'kleinste Intervallbreite: {a}, größte Intervallbreite: {b}'
    others = [L for L, _ in rows]
    wr = [lbl(a, b) for a in others for b in others if a != b and (a, b) != (mn, mx)]
    why = f'Am schmälsten ist das Intervall mit großem $n$ und kleinem $\\gamma$ ({mn}), am breitesten jenes mit kleinem $n$ und großem $\\gamma$ ({mx})'
    V.append(dict(tab=tab, why=why, **four(lbl(mn, mx), wr)))
T.write(V)
