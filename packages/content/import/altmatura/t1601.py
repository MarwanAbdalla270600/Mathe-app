"""Altmatura AHS, Haupttermin 2016 (Mai 2016) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid
from t1lib import frac, poly

seed(16011)
P = 'ahs-2016-PT1-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'


def vec(*xs):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(fr(x) for x in xs) + ' \\end{pmatrix}'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


skip(P + '01', 'dublette', 'am-ahs1-mengen-natuerlich-rational-vergleich')

# ---------------------------------------------------------------- 02 Äquivalenzumformung
T = Alt(P + '02', 'keine-aequivalenzumformung-begruenden', 'Äquivalenzumformung', ['typ 1', 'gleichungen', 'äquivalenzumformung', 'lösungsmenge'], grade=9, diff=2)
T.mc('a1', 'AG 2.3', 'Nicht jede Umformung einer Gleichung ist eine Äquivalenzumformung. Die Grundmenge ist die Menge der reellen Zahlen.\n\n$[[o.e1]] \\quad \\mid [[o.op]]$\n\n$[[o.e2]]$\n\nKreuzen Sie die Aussage an, die konkret auf dieses Beispiel bezogen begründet, warum es sich um keine Äquivalenzumformung handelt.',
     'Bestimmen Sie die Lösungsmengen der Gleichung vor und nach der Umformung und vergleichen Sie sie.', '[[o.a1A]]')
V = []
for a in [5, 3, 4, 7, 2, 6, -3, -5]:
    sa = f'- {a}' if a > 0 else f'+ {-a}'
    for kind in ['div', 'cub', 'fac', 'sq']:
        if kind == 'div':
            e1, op, e2 = f'x^2 {sa} \\cdot x = 0', ': x', f'x {sa} = 0'
            L1, L2 = f'\\{{0; {a}\\}}' if a > 0 else f'\\{{{a}; 0\\}}', f'\\{{{a}\\}}'
            ok = f'Die Gleichung vor der Umformung hat die Lösungsmenge ${L1}$, danach nur mehr ${L2}$: Durch die Division durch $x$ geht die Lösung $x = 0$ verloren.'
            wr = [f'Durch die Division durch $x$ kommt die zusätzliche Lösung $x = {-a}$ hinzu.', 'Die Umformung ist keine Äquivalenzumformung, weil aus einer quadratischen Gleichung eine lineare Gleichung wird.',
                  f'Die Umformung ist falsch gerechnet, weil $x^2 : x = 1$ gilt.', 'Man darf eine Gleichung nur durch positive Zahlen dividieren.', f'Die Gleichung vor der Umformung hat keine reelle Lösung, jene nach der Umformung die Lösung $x = {a}$.']
        elif kind == 'cub':
            b = a * a if a > 0 else a * a
            e1, op, e2 = f'x^3 = {b} \\cdot x', ': x', f'x^2 = {b}'
            r = abs(a)
            ok = f'Die Gleichung vor der Umformung hat die Lösungsmenge $\\{{-{r}; 0; {r}\\}}$, danach nur mehr $\\{{-{r}; {r}\\}}$: Die Lösung $x = 0$ geht verloren.'
            wr = [f'Die Gleichung vor der Umformung hat die Lösungsmenge $\\{{{r}\\}}$, danach $\\{{-{r}; {r}\\}}$: Es kommt eine Lösung hinzu.', 'Die Umformung ist keine Äquivalenzumformung, weil sich der Grad der Gleichung ändert.',
                  f'Die Umformung ist falsch gerechnet, weil $x^3 : x = x^3$ gilt.', 'Man darf eine Gleichung nie durch einen Term mit einer Variablen dividieren, weil sich dabei immer zusätzliche Lösungen ergeben.', f'Durch die Division durch $x$ geht die Lösung $x = {-r}$ verloren.']
        elif kind == 'fac':
            c = R.choice([2, 3, 4, -2, -4])
            sc = f'- {c}' if c > 0 else f'+ {-c}'
            if a == c or abs(a) > 6:
                continue
            e1, op, e2 = f'(x {sc}) \\cdot (x {sa}) = {abs(a) + 1} \\cdot (x {sc})', f': (x {sc})', f'x {sa} = {abs(a) + 1}'
            s2 = a + abs(a) + 1
            ok = f'Die Lösung $x = {c}$ der ursprünglichen Gleichung geht durch die Division durch $(x {sc})$ verloren; danach bleibt nur $x = {s2}$.'
            wr = [f'Durch die Division durch $(x {sc})$ kommt die zusätzliche Lösung $x = {-c}$ hinzu.', 'Die Umformung ist keine Äquivalenzumformung, weil aus einer quadratischen Gleichung eine lineare Gleichung wird.',
                  f'Durch die Division durch $(x {sc})$ geht die Lösung $x = {s2}$ verloren.', 'Man darf nur durch Zahlen, nicht aber durch Klammerausdrücke dividieren, weil sich dabei immer der Wert der Lösung ändert.']
        else:
            if a < 0:
                continue
            e1, op, e2 = f'x = -{a}', '\\ (\\ldots)^2', f'x^2 = {a * a}'
            ok = f'Die Gleichung vor der Umformung hat nur die Lösung $x = -{a}$, danach die Lösungsmenge $\\{{-{a}; {a}\\}}$: Durch das Quadrieren kommt die Lösung $x = {a}$ hinzu.'
            wr = [f'Durch das Quadrieren geht die Lösung $x = -{a}$ verloren.', 'Die Umformung ist keine Äquivalenzumformung, weil aus einer linearen Gleichung eine quadratische Gleichung wird.',
                  f'Die Umformung ist falsch gerechnet, weil $(-{a})^2 = -{a * a}$ gilt.', 'Quadrieren ist nur bei Gleichungen ohne Variablen erlaubt.', f'Die Gleichung nach der Umformung hat keine reelle Lösung.']
        o = four(ok, wr)
        if o:
            V.append(dict(e1=e1, op=op, e2=e2, **o))
T.write(V)

# ---------------------------------------------------------------- 03 Treibstoffkosten
T = Alt(P + '03', 'treibstoffkosten-term-aus-verbrauch-und-preis', 'Treibstoffkosten', ['typ 1', 'terme', 'formel aufstellen', 'variablen'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', 'Der durchschnittliche Treibstoffverbrauch eines PKW beträgt $y$ Liter pro $100\\,\\text{km}$ Fahrtstrecke. Die Kosten für den Treibstoff betragen $a$ Euro pro Liter.\n\nKreuzen Sie [[o.ask]] an.',
     'Berechnen Sie zuerst den Verbrauch pro Kilometer ($\\frac{y}{100}$ Liter) und überlegen Sie, wie die gesuchte Größe davon abhängt.', '[[o.a1A]]')
V = []
for kind, alt in [('K', 0), ('K', 1), ('K', 2), ('x', 0), ('x', 1), ('V', 0), ('V', 1), ('k1', 0), ('k1', 1), ('K', 3), ('x', 2), ('V', 2)]:
    if kind == 'K':
        what = 'die durchschnittlichen Treibstoffkosten $K$ (in Euro) für eine Fahrtstrecke von $x$ Kilometern'
        ok = '$K = \\frac{x \\cdot y \\cdot a}{100}$'
        wr = ['$K = \\frac{x \\cdot a}{100 \\cdot y}$', '$K = x \\cdot y \\cdot a \\cdot 100$', '$K = \\frac{100 \\cdot x \\cdot a}{y}$', '$K = \\frac{x \\cdot y}{100 \\cdot a}$', '$K = \\frac{y \\cdot a}{100 \\cdot x}$', '$K = \\frac{x + y \\cdot a}{100}$']
    elif kind == 'x':
        what = 'jene Fahrtstrecke $x$ (in km), die man mit Treibstoff im Wert von $K$ Euro durchschnittlich fahren kann'
        ok = '$x = \\frac{100 \\cdot K}{y \\cdot a}$'
        wr = ['$x = \\frac{K \\cdot y \\cdot a}{100}$', '$x = \\frac{100 \\cdot K \\cdot a}{y}$', '$x = \\frac{K}{100 \\cdot y \\cdot a}$', '$x = \\frac{100 \\cdot K \\cdot y}{a}$', '$x = \\frac{100 \\cdot y}{K \\cdot a}$']
    elif kind == 'V':
        what = 'die Treibstoffmenge $V$ (in Litern), die für eine Fahrtstrecke von $x$ Kilometern durchschnittlich verbraucht wird'
        ok = '$V = \\frac{x \\cdot y}{100}$'
        wr = ['$V = \\frac{100 \\cdot x}{y}$', '$V = \\frac{x \\cdot y \\cdot a}{100}$', '$V = \\frac{x}{100 \\cdot y}$', '$V = 100 \\cdot x \\cdot y$', '$V = \\frac{x \\cdot a}{100}$']
    else:
        what = 'die durchschnittlichen Treibstoffkosten $k$ (in Euro) pro gefahrenem Kilometer'
        ok = '$k = \\frac{y \\cdot a}{100}$'
        wr = ['$k = \\frac{100 \\cdot a}{y}$', '$k = 100 \\cdot y \\cdot a$', '$k = \\frac{y}{100 \\cdot a}$', '$k = \\frac{a}{100 \\cdot y}$', '$k = y \\cdot a$']
    for _ in range(2):
        V.append(dict(ask=f'den Term, der {what} beschreibt,', **four(ok, wr)))
for y, a, x in grid([6.5, 5.2, 7.8, 4.6], [1.6, 1.45, 1.75], [350, 120, 480, 85], n=16):
    K = x * y * a / 100
    g = lambda v: f'${dm(round(v, 2), 2)}$ Euro'
    o = four(g(K), [g(x * a / y), g(x * y / a / 100), g(y * a / 100), g(x * y * a / 10), g(100 * x * a / y / 100)])
    if o:
        V.append(dict(ask=f'den Wert der durchschnittlichen Treibstoffkosten für eine Fahrtstrecke von ${x}\\,\\text{{km}}$ bei $y = {dm(y)}$ und $a = {dm(a)}$', **o))
T.write(V)

# ---------------------------------------------------------------- 04 Quadratische Gleichung
T = Alt(P + '04', 'quadratische-gleichung-koeffizient-aus-loesungsmenge', 'Quadratische Gleichung', ['typ 1', 'gleichungen', 'quadratische gleichung', 'satz von vieta'], grade=9, diff=2)
T.mc('a1', 'AG 2.3', 'Gegeben ist die quadratische Gleichung $[[o.eq]] = 0$.\n\nKreuzen Sie denjenigen Wert für $[[o.par]]$ an, für den die Gleichung die Lösungsmenge $L = \\{[[o.x1]]; [[o.x2]]\\}$ hat.',
     'Setzen Sie die Lösungen ein oder verwenden Sie den Satz von Vieta: Für $x^2 + p \\cdot x + q = 0$ mit den Lösungen $x_1$, $x_2$ gilt $p = -(x_1 + x_2)$ und $q = x_1 \\cdot x_2$.', '[[o.a1A]]')
V = []
sgn = lambda v, t: (f'+ {v}' if v > 0 else f'- {-v}') + t if v != 0 else ''
for (x1, x2), par in grid([(-2, 6), (-3, 5), (1, 4), (-4, -1), (2, 7), (-5, 3), (-6, 2), (3, 4), (-1, 8), (-7, 2), (-3, -2), (2, 5), (-8, 1)], ["p", "q"]):
    p, q = -(x1 + x2), x1 * x2
    if par == 'p':
        eq = f'x^2 + p \\cdot x {sgn(q, "")}'
        ok, wr = p, [x1 + x2, q, -q, p + 2, -(x2 - x1) if x2 - x1 != -p else x2 - x1 + 1]
    else:
        eq = f'x^2 {sgn(p, " \\cdot x") if p else ""} + q'
        ok, wr = q, [-q, x1 + x2, p, q + x1 if x1 else q + 2, x2 - x1]
        if p == 0:
            continue
    o = four(f'${par} = {ok}$', [f'${par} = {w}$' for w in wr])
    if o:
        V.append(dict(eq=eq, par=par, x1=x1, x2=x2, **o))
T.write(V)

# ---------------------------------------------------------------- 05 Vektoraddition
T = Alt(P + '05', 'fehlenden-vektor-aus-vektorsumme-bestimmen', 'Vektoraddition', ['typ 1', 'vektoren', 'vektoraddition', 'linearkombination'], grade=10, diff=1)
T.mc('a1', 'AG 3.3', 'Gegeben sind die Vektoren $\\vec{v}_1 = [[o.v1]]$ und $\\vec{v} = [[o.v]]$.\n\nKreuzen Sie den Vektor $\\vec{v}_2$ an, für den $[[o.rel]]$ gilt.',
     'Lösen Sie die Vektorgleichung nach $\\vec{v}_2$ auf und rechnen Sie koordinatenweise.', '$\\vec{v}_2 = [[o.form]] = [[o.res]]$, also [[o.a1A]]')
V = []
for d, rel in grid([2, 2, 3, 2, 3, 2, 3], ['a', 'b', 'c', 'd']):
    v1 = [R.choice([-4, -3, -2, -1, 1, 2, 3, 5]) for _ in range(d)]
    v = [R.choice([-5, -2, 0, 1, 3, 4, 6]) for _ in range(d)]
    if rel == 'a':
        rs, form, v2 = '\\vec{v}_1 + \\vec{v}_2 = \\vec{v}', '\\vec{v} - \\vec{v}_1', [b - a for a, b in zip(v1, v)]
    elif rel == 'b':
        rs, form, v2 = '\\vec{v}_1 - \\vec{v}_2 = \\vec{v}', '\\vec{v}_1 - \\vec{v}', [a - b for a, b in zip(v1, v)]
    elif rel == 'c':
        rs, form, v2 = '2 \\cdot \\vec{v}_1 + \\vec{v}_2 = \\vec{v}', '\\vec{v} - 2 \\cdot \\vec{v}_1', [b - 2 * a for a, b in zip(v1, v)]
    else:
        rs, form, v2 = '\\vec{v}_1 + 2 \\cdot \\vec{v}_2 = \\vec{v}', '\\frac{1}{2} \\cdot (\\vec{v} - \\vec{v}_1)', [Fr(b - a, 2) for a, b in zip(v1, v)]
    cands = [[b - a for a, b in zip(v1, v)], [a - b for a, b in zip(v1, v)], [a + b for a, b in zip(v1, v)], [b - 2 * a for a, b in zip(v1, v)], [Fr(b - a, 2) for a, b in zip(v1, v)], [2 * b - a for a, b in zip(v1, v)]]
    o = four(f'$\\vec{{v}}_2 = {vec(*v2)}$', [f'$\\vec{{v}}_2 = {vec(*c)}$' for c in cands if c != v2])
    if o:
        V.append(dict(v1=vec(*v1), v=vec(*v), rel=rs, form=form, res=vec(*v2), **o))
T.write(V)

# ---------------------------------------------------------------- 06 Vermessung einer unzugänglichen Steilwand
T = Alt(P + '06', 'hoehe-steilwandstueck-zwei-hoehenwinkel', 'Vermessung einer unzugänglichen Steilwand', ['typ 1', 'trigonometrie', 'tangens', 'höhenwinkel', 'vermessung'], grade=10, diff=2)
T.mc('a1', 'AG 4.1', 'Ein Steilwandstück $CD$ mit der Höhe $h = \\overline{CD}$ ist unzugänglich. Der Punkt $B$ ist der Fußpunkt der (senkrechten) Wand, $C$ und $D$ liegen senkrecht über $B$ ($C$ unterhalb von $D$). Vom Punkt $A$, der auf gleicher Höhe wie $B$ in der waagrechten Entfernung $e = [[o.e]]\\,\\text{m}$ von $B$ liegt, sieht man $C$ unter dem Höhenwinkel $\\alpha = [[o.al]]^\\circ$ und $D$ unter dem Höhenwinkel $\\beta = [[o.be]]^\\circ$.\n\nKreuzen Sie [[o.ask]] an.',
     'In den rechtwinkligen Dreiecken $ABC$ und $ABD$ gilt $\\tan(\\alpha) = \\frac{\\overline{BC}}{e}$ bzw. $\\tan(\\beta) = \\frac{\\overline{BD}}{e}$.', '[[o.a1A]]')
V = []
for e, al, be in grid([6, 8, 10, 12, 15, 20], [24, 18, 30, 35, 15], [38, 42, 50, 45, 55]):
    if be - al < 8:
        continue
    t = lambda w: math.tan(math.radians(w))
    h = e * (t(be) - t(al))
    if R.random() < 0.3:
        ask = 'die Formel, mit der $h$ berechnet werden kann,'
        ok = '$h = e \\cdot (\\tan(\\beta) - \\tan(\\alpha))$'
        wr = ['$h = e \\cdot \\tan(\\beta - \\alpha)$', '$h = e \\cdot (\\sin(\\beta) - \\sin(\\alpha))$', '$h = \\frac{e}{\\tan(\\beta) - \\tan(\\alpha)}$', '$h = e \\cdot (\\tan(\\beta) + \\tan(\\alpha))$', '$h = e \\cdot (\\cos(\\alpha) - \\cos(\\beta))$']
    else:
        ask = 'den gerundeten Wert von $h$'
        g = lambda x: f'$h \\approx {dm(round(x, 2), 2)}\\,\\text{{m}}$'
        ok = g(h)
        wr = [g(e * t(be - al)), g(e * (math.sin(math.radians(be)) - math.sin(math.radians(al)))), g(e / (t(be) - t(al))), g(e * t(be)), g(e * (t(be) + t(al)))]
    o = four(ok, wr)
    if o:
        V.append(dict(e=e, al=al, be=be, ask=ask, **o))
T.write(V)

# ---------------------------------------------------------------- 07 Funktionseigenschaften erkennen
T = Alt(P + '07', 'polynom-dritten-grades-eigenschaften-in-intervallen', 'Funktionseigenschaften erkennen', ['typ 1', 'polynomfunktion', 'monotonie', 'krümmung', 'extremstellen'], grade=11, diff=2)
T.mc2('a1', 'FA 1.5', 'Gegeben ist die Polynomfunktion $f$ dritten Grades mit $f(x) = [[o.f]]$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Bestimmen Sie die Nullstellen von $f\'$ (Extremstellen) und von $f\'\'$ (Wendestelle) und prüfen Sie, in welchen Intervallen sie liegen.', SOL2)
V = []
for (p, q), k, d in grid([(-1, 1), (0, 2), (1, 3), (-2, 0), (-1, 3), (-3, 1), (2, 4), (-2, 2)], [1, -1], [0, 2, -1, 3], n=48):
    cs = [k, int(-1.5 * (p + q) * k), 3 * p * q * k, d]
    f1 = lambda x: 3 * k * (x - p) * (x - q)
    w = (p + q) / 2
    st = []
    for _ in range(14):
        a = R.randint(-4, 3)
        b = a + R.choice([1, 1, 2, 3])
        xs = [a + (b - a) * i / 50 for i in range(1, 50)]
        kind = R.randint(0, 4)
        inside = [r for r in (p, q) if a < r < b]
        if kind == 0:
            m = R.choice(['steigend', 'fallend'])
            st.append((f'Die Funktion $f$ ist im Intervall $({a}; {b})$ monoton {m}.', all((f1(x) >= 0) if m == 'steigend' else (f1(x) <= 0) for x in xs)))
        elif kind == 1:
            m = R.choice(['Maximumstelle', 'Minimumstelle'])
            mx = p if k > 0 else q  # lokale Maximumstelle
            mn = q if k > 0 else p
            st.append((f'Die Funktion $f$ hat im Intervall $({a}; {b})$ eine lokale {m}.', a < (mx if m == 'Maximumstelle' else mn) < b))
        elif kind == 2:
            st.append((f'Die Funktion $f$ ändert im Intervall $({a}; {b})$ das Krümmungsverhalten.', a < w < b))
        elif kind == 3:
            st.append((f'Die Funktion $f$ ändert im Intervall $({a}; {b})$ das Monotonieverhalten.', len(inside) == 1))
        else:
            st.append(('Der Graph von $f$ ist symmetrisch bezüglich der senkrechten Achse.', False))
            st.append(('Der Graph von $f$ ist punktsymmetrisch bezüglich des Koordinatenursprungs.', cs[1] == 0 and cs[3] == 0))
    st = list(dict.fromkeys(st))
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    if len(tr) >= 2 and len(fa) >= 3:
        V += [dict(f=poly(cs), **x) for x in pick(tr, fa, 1)]
T.write(V)

skip(P + '08', 'im-srdp-pool', 'srdp-fa-kosten-erloes-gewinn-kostenfunktion')

# ---------------------------------------------------------------- 09 Erwärmung von Wasser
T = Alt(P + '09', 'lineare-funktion-steigung-aus-zwei-messwerten', 'Erwärmung von Wasser', ['typ 1', 'lineare funktion', 'steigung', 'modellierung'], grade=9, diff=1)
T.mc('a1', 'FA 2.2', '[[o.ctx]]\n\n| [[o.h1]] | $t = 0$ | $t = [[o.t]]$ |\n|---|---|---|\n| [[o.h2]] | $[[o.y0]]$ | $[[o.y1]]$ |\n\nDer Zusammenhang wird durch die lineare Funktion $[[o.F]]$ mit $[[o.F]](t) = k \\cdot t + [[o.y0]]$ beschrieben.\n\nKreuzen Sie den Wert von $k$ an.',
     'Die Steigung einer linearen Funktion ist der Quotient aus Änderung des Funktionswerts und Änderung des Arguments.', '$k = \\frac{[[o.y1]] - [[o.y0]]}{[[o.t]]} = [[o.k]]$, also [[o.a1A]]')
V = []
CT = [('Bei einem Versuch wird eine bestimmte Wassermenge auf konstanter Energiestufe in einem Mikrowellengerät erwärmt. Die Ausgangstemperatur und die Temperatur nach $[[t]]$ Sekunden werden gemessen.', 'Zeit (in Sekunden)', 'Temperatur (in °C)', 'T', [(30, 35.6, 41.3), (20, 18.2, 22.6), (45, 22.5, 36), (60, 19.4, 43.4)]),
      ('Eine Kerze brennt gleichmäßig ab. Ihre Länge wird zu Beginn und nach $[[t]]$ Minuten gemessen.', 'Zeit (in Minuten)', 'Länge (in cm)', 'L', [(40, 18.5, 16.1), (90, 24, 18.6), (25, 12.4, 11.4), (60, 20, 16.4)]),
      ('Ein Tank wird gleichmäßig befüllt. Die Füllmenge wird zu Beginn und nach $[[t]]$ Minuten abgelesen.', 'Zeit (in Minuten)', 'Füllmenge (in Litern)', 'V', [(8, 120, 156), (15, 40, 85.5), (12, 250, 307.2)]),
      ('Ein Getränk kühlt in einem Kühlschrank in den ersten Minuten annähernd gleichmäßig ab. Die Temperatur wird zu Beginn und nach $[[t]]$ Minuten gemessen.', 'Zeit (in Minuten)', 'Temperatur (in °C)', 'T', [(10, 22.4, 19.4), (16, 24, 19.2), (5, 21.5, 20.3)])]
for ctx, h1, h2, F, data in CT:
    for t, y0, y1 in data:
        k = (y1 - y0) / t
        g = lambda x: f'$k = {dm(round(x, 4))}$'
        wr = [t / (y1 - y0), (y1 - y0), y1 / t, (y1 + y0) / t, -k, (y1 - y0) / (t / 60) if t >= 20 else k * 10]
        for _ in range(2):
            o = four(g(k), [g(w) for w in wr if abs(w - k) > 1e-6])
            if o:
                V.append(dict(ctx=ctx.replace('[[t]]', str(t)), h1=h1, h2=h2, F=F, t=t, y0=dm(y0), y1=dm(y1), k=dm(round(k, 4)), **o))
T.write(V)

# ---------------------------------------------------------------- 10 Potenzfunktionen
T = Alt(P + '10', 'potenzfunktionen-eigenschaften-parameter-zuordnen', 'Potenzfunktionen', ['typ 1', 'potenzfunktion', 'parameter', 'symmetrie', 'zuordnen'], grade=10, diff=2)
T.match('a1', 'FA 3.3', 'Gegeben sind Beschreibungen von vier verschiedenen Potenzfunktionen $f$ mit $f(x) = a \\cdot x^z$ sowie sechs Bedingungen für den Parameter $a$ und den Exponenten $z$. Dabei ist $a$ eine reelle Zahl mit $a \\neq 0$ und $z$ eine natürliche Zahl.\n\nOrdnen Sie den vier Beschreibungen jeweils die entsprechende Bedingung (aus A bis F) zu.',
        'Gerade Exponenten liefern zur senkrechten Achse symmetrische Graphen, ungerade Exponenten punktsymmetrische; das Vorzeichen von $a$ bestimmt, ob der Graph gespiegelt ist.', '1 – [[o.a1r1]], 2 – [[o.a1r2]], 3 – [[o.a1r3]], 4 – [[o.a1r4]]')
COND = {'A': ('$a > 0$, $z = 1$', ['Der Graph ist eine steigende Gerade durch den Ursprung.', '$f(-1) < 0 < f(1)$ und $f(2) = 2 \\cdot f(1)$', 'Die Steigung von $f$ ist überall gleich und positiv, und es gilt $f(0) = 0$.']),
        'D': ('$a < 0$, $z = 1$', ['Der Graph ist eine fallende Gerade durch den Ursprung.', '$f(-1) > 0 > f(1)$ und $f(2) = 2 \\cdot f(1)$', 'Die Steigung von $f$ ist überall gleich und negativ, und es gilt $f(0) = 0$.']),
        'B': ('$a > 0$, $z = 2$', ['Der Graph ist eine nach oben offene Parabel mit dem Scheitel im Ursprung.', '$f(-1) = f(1) > 0$ und $f(2) = 4 \\cdot f(1)$', 'Der Graph ist symmetrisch bezüglich der senkrechten Achse, $f$ hat an der Stelle $0$ eine lokale Minimumstelle und $f(3) = 9 \\cdot f(1)$.']),
        'E': ('$a < 0$, $z = 2$', ['Der Graph ist eine nach unten offene Parabel mit dem Scheitel im Ursprung.', '$f(-1) = f(1) < 0$ und $f(2) = 4 \\cdot f(1)$', 'Der Graph ist symmetrisch bezüglich der senkrechten Achse, $f$ hat an der Stelle $0$ eine lokale Maximumstelle und $f(3) = 9 \\cdot f(1)$.']),
        'C': ('$a > 0$, $z = 3$', ['Der Graph ist punktsymmetrisch zum Ursprung, $f$ ist streng monoton steigend und $f\'(0) = 0$.', '$f(-1) = -f(1)$, $f(1) > 0$ und $f(2) = 8 \\cdot f(1)$', '$f$ hat an der Stelle $0$ eine Wendestelle mit waagrechter Tangente, und es gilt $f(1) > 0$.']),
        'F': ('$a < 0$, $z = 3$', ['Der Graph ist punktsymmetrisch zum Ursprung, $f$ ist streng monoton fallend und $f\'(0) = 0$.', '$f(-1) = -f(1)$, $f(1) < 0$ und $f(2) = 8 \\cdot f(1)$', '$f$ hat an der Stelle $0$ eine Wendestelle mit waagrechter Tangente, und es gilt $f(1) < 0$.'])}
V = []
keys = list(COND)
for _ in range(40):
    ks = R.sample(keys, 6)
    d = {}
    for i, kk in enumerate(ks[:4]):
        d[f'a1l{i + 1}'] = R.choice(COND[kk][1])
        d[f'a1r{i + 1}'] = COND[kk][0]
    d['a1r5'], d['a1r6'] = COND[ks[4]][0], COND[ks[5]][0]
    V.append(d)
T.write(V)

# ---------------------------------------------------------------- 11 Ausbreitung eines Ölteppichs
T = Alt(P + '11', 'exponentielles-wachstum-erstmals-schwellenwert', 'Ausbreitung eines Ölteppichs', ['typ 1', 'exponentialfunktion', 'wachstum', 'ungleichung'], grade=11, diff=2)
T.mc('a1', 'FA 5.2', '[[o.ctx]]\n\nKreuzen Sie an, nach wie vielen [[o.u]] [[o.goal]].',
     'Setzen Sie $[[o.a0]] \\cdot [[o.q]]^n$ für aufeinanderfolgende Werte von $n$ ein oder lösen Sie die Gleichung $[[o.a0]] \\cdot [[o.q]]^n = [[o.a1]]$ mithilfe des Logarithmus und runden Sie passend.', '$[[o.a0]] \\cdot [[o.q]]^{[[o.n]]} \\approx [[o.val]]$, aber $[[o.a0]] \\cdot [[o.q]]^{[[o.nm]]} \\approx [[o.valm]]$, also [[o.a1A]]')
V = []
CT = [('Der Flächeninhalt eines Ölteppichs beträgt momentan $[[a0]]\\,\\text{km}^2$ und wächst täglich um $[[p]]\\,\\%$.', 'Tagen', 'der Ölteppich erstmals größer als $[[a1]]\\,\\text{km}^2$ ist', 'inc', [(1.5, 5, 2), (2, 8, 3), (0.8, 12, 2), (1.2, 6, 2.5), (3, 4, 4)]),
      ('Eine Stadt hat derzeit $[[a0]]$ Tausend Einwohner/innen; die Einwohnerzahl wächst jährlich um $[[p]]\\,\\%$.', 'Jahren', 'die Einwohnerzahl erstmals über $[[a1]]$ Tausend liegt', 'inc', [(120, 2, 140), (85, 3, 100), (240, 1.5, 270), (56, 2.5, 70)]),
      ('Ein Medikament ist im Blut mit $[[a0]]\\,\\text{mg}$ vorhanden; die Menge nimmt stündlich um $[[p]]\\,\\%$ ab.', 'Stunden', 'erstmals weniger als $[[a1]]\\,\\text{mg}$ vorhanden sind', 'dec', [(200, 15, 50), (80, 20, 20), (150, 10, 60), (400, 25, 50)]),
      ('Der Wert eines Autos beträgt $[[a0]]$ Euro und nimmt jährlich um $[[p]]\\,\\%$ ab.', 'Jahren', 'der Wert erstmals unter $[[a1]]$ Euro liegt', 'dec', [(30000, 12, 15000), (24000, 15, 10000), (18000, 10, 12000)])]
for ctx, u, goal, kind, data in CT:
    for a0, p, a1 in data:
        q = 1 + p / 100 if kind == 'inc' else 1 - p / 100
        n = 0
        while (a0 * q ** n <= a1) if kind == 'inc' else (a0 * q ** n >= a1):
            n += 1
        vals = [n - 2, n - 1, n + 1, n + 2, round(abs(a1 - a0) / (a0 * p / 100)) if round(abs(a1 - a0) / (a0 * p / 100)) != n else n + 3]
        A0 = dm(a0) if a0 < 1000 else f'{a0:,}'.replace(',', '\\,')
        A1 = dm(a1) if a1 < 1000 else f'{a1:,}'.replace(',', '\\,')
        for _ in range(2):
            o = four(f'nach ${n}$ {u}', [f'nach ${v}$ {u}' for v in vals if v > 0])
            if o:
                vf = lambda m: dm(round(a0 * q ** m, 3)) if a0 < 1000 else f'{round(a0 * q ** m):,}'.replace(',', '\\,')
                V.append(dict(ctx=ctx.replace('[[a0]]', A0).replace('[[p]]', dm(p)).replace('[[a1]]', A1), u=u, goal=goal.replace('[[a1]]', A1), a0=A0, a1=A1, q=dm(q), n=n, nm=n - 1, val=vf(n), valm=vf(n - 1), **o))
T.write(V)

# ---------------------------------------------------------------- 12 Parameter von Exponentialfunktionen
T = Alt(P + '12', 'exponentialfunktionen-parameter-aus-lage-der-graphen', 'Parameter von Exponentialfunktionen', ['typ 1', 'exponentialfunktion', 'parameter', 'graphen vergleichen'], grade=11, diff=3)
T.gap('a1', 'FA 5.1', 'Gegeben sind zwei Exponentialfunktionen $f$ und $g$ mit $f(x) = c \\cdot a^x$ und $g(x) = d \\cdot b^x$ mit $a, b, c, d \\in \\mathbb{R}^+$. Über ihre Graphen ist bekannt: [[o.desc]]\n\nErgänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.\n\nFür die Parameter der beiden Exponentialfunktionen gelten die Beziehungen **(1)** und **(2)**.',
      'Der Wert an der Stelle $0$ ist $f(0) = c$ bzw. $g(0) = d$. Welche Funktion für große $x$ größere Werte hat, hängt von den Basen $a$ und $b$ ab.', 'Es gilt [[o.a1g1a]] und [[o.a1g2a]].')
V = []
REL = {'<': ('$c < d$', '$a < b$'), '=': ('$c = d$', '$a = b$'), '>': ('$c > d$', '$a > b$')}
for s in [1, 2, 3, 4, 5, -1, -2, -3, -4, -5]:
    for top in ['f', 'g']:
        other = 'g' if top == 'f' else 'f'
        if s > 0:
            desc = f'Die beiden Graphen schneiden einander genau an der Stelle $x = {s}$. Für $x < {s}$ liegt der Graph von ${top}$ oberhalb des Graphen von ${other}$.'
            cr, ar = ('>', '<') if top == 'f' else ('<', '>')
        else:
            desc = f'Die beiden Graphen schneiden einander genau an der Stelle $x = {s}$. Für $x > {s}$ liegt der Graph von ${top}$ oberhalb des Graphen von ${other}$.'
            cr, ar = ('>', '>') if top == 'f' else ('<', '<')
        V.append((desc, cr, ar))
for top in ['f', 'g']:
    other = 'g' if top == 'f' else 'f'
    V.append((f'Die beiden Graphen schneiden einander genau an der Stelle $x = 0$. Für $x > 0$ liegt der Graph von ${top}$ oberhalb des Graphen von ${other}$.', '=', '>' if top == 'f' else '<'))
    V.append((f'Die beiden Graphen haben keinen gemeinsamen Punkt; der Graph von ${top}$ liegt überall oberhalb des Graphen von ${other}$, und der Quotient $\\frac{{f(x)}}{{g(x)}}$ ist für alle $x$ gleich.', '>' if top == 'f' else '<', '='))
W = []
for desc, cr, ar in V:
    for _ in range(2):
        o1 = [REL[k][0] for k in '<=>' if k != cr]; R.shuffle(o1)
        o2 = [REL[k][1] for k in '<=>' if k != ar]; R.shuffle(o2)
        W.append(dict(desc=desc, a1g1a=REL[cr][0], a1g1b=o1[0], a1g1c=o1[1], a1g2a=REL[ar][1], a1g2b=o2[0], a1g2c=o2[1]))
T.write(W)

# ---------------------------------------------------------------- 13 Mittlere Änderungsrate interpretieren
T = Alt(P + '13', 'mittlere-aenderungsrate-sichere-folgerungen', 'Mittlere Änderungsrate interpretieren', ['typ 1', 'differenzenquotient', 'mittlere änderungsrate', 'deutung'], grade=11, diff=2)
T.mc2('a1', 'AN 1.3', 'Gegeben ist eine Polynomfunktion $f$ dritten Grades. Die mittlere Änderungsrate von $f$ hat im Intervall $\\lbrack x_1; x_2 \\rbrack$ den Wert $[[o.m]]$.\n\nKreuzen Sie die beiden Aussagen an, die über die Funktion $f$ sicher getroffen werden können.',
      'Die mittlere Änderungsrate ist $\\frac{f(x_2) - f(x_1)}{x_2 - x_1}$. Sie sagt nichts über den Verlauf von $f$ zwischen $x_1$ und $x_2$ aus.', SOL2)
V = []
for m in [5, 3, -2, -4, 2, 0.5, -1.5, 7]:
    M = dm(m)
    tr = [f'$f(x_2) - f(x_1) = {M} \\cdot (x_2 - x_1)$', f'$f(x_2) {">" if m > 0 else "<"} f(x_1)$', f'Die Sekante durch die Punkte $(x_1 \\mid f(x_1))$ und $(x_2 \\mid f(x_2))$ hat die Steigung ${M}$.',
          f'$\\frac{{f(x_1) - f(x_2)}}{{x_1 - x_2}} = {M}$']
    fa = [f'Im Intervall $\\lbrack x_1; x_2 \\rbrack$ gibt es mindestens eine Stelle $x$ mit $f(x) = {M}$.', f'Die Funktion $f$ ist im Intervall $\\lbrack x_1; x_2 \\rbrack$ monoton {"steigend" if m > 0 else "fallend"}.',
          f"$f'(x) = {M}$ für alle $x \\in \\lbrack x_1; x_2 \\rbrack$", f'$f(x_2) - f(x_1) = {M}$', f'$f(x_2) {"<" if m > 0 else ">"} f(x_1)$', f"$f'(x_1) = {M}$", f'$f(x_2) = {M} \\cdot x_2$']
    V += [dict(m=M, **x) for x in pick(tr, fa, 4)]
T.write(V)

# ---------------------------------------------------------------- 14 Kapitalsparbuch
T = Alt(P + '14', 'rekursive-kapitalentwicklung-aussagen', 'Kapitalsparbuch', ['typ 1', 'differenzengleichung', 'zinsen', 'rekursion'], grade=10, diff=2)
T.mc2('a1', 'FA 2.2', '[[o.who]] hat ein Sparbuch, auf das jährlich am ersten Banköffnungstag des Jahres [[o.act]]. An diesem Tag werden auch die Zinserträge des Vorjahres gutgeschrieben; danach wird der neue Kontostand ausgedruckt.\n\nZwischen dem Kontostand $K_{i-1}$ des Vorjahres und dem Kontostand $K_i$ des aktuellen Jahres besteht folgender Zusammenhang:\n\n$K_i = [[o.q]] \\cdot K_{i-1} [[o.sR]]$\n\nKreuzen Sie die beiden Aussagen an, die in diesem Zusammenhang korrekt sind.',
      'Der Faktor $[[o.q]]$ beschreibt die Verzinsung, der konstante Summand eine jährliche Ein- bzw. Auszahlung. Die Differenz $K_i - K_{i-1}$ hängt vom Kontostand ab.', SOL2)
V = []
for (q, R_), who, sgn in grid([(1.03, 5000), (1.02, 1200), (1.025, 2400), (1.015, 800), (1.04, 3000), (1.035, 1500)], ['Frau Fröhlich', 'Herr Berger', 'Familie Huber'], ['+', '+', '-']):
    p = dm(round((q - 1) * 100, 1))
    RR = f'{R_:,}'.replace(',', '.')
    Rm = f'{R_:,}'.replace(',', '\\,')
    if sgn == '+':
        act = 'derselbe Geldbetrag eingezahlt wird'
        tr = [f'Es werden jährlich € {RR} auf das Sparbuch eingezahlt.', f'Der relative jährliche Zuwachs des ausgewiesenen Kapitals ist größer als ${p}\\,\\%$.', f'Der jährliche Zinssatz beträgt ${p}\\,\\%$.']
        fa = [f'Das Kapital auf dem Sparbuch wächst jährlich um € {RR}.', 'Die Differenz des Kapitals zweier aufeinanderfolgender Jahre ist immer dieselbe.', 'Das Kapital auf dem Sparbuch wächst linear an.',
              f'Der jährliche Zinssatz beträgt ${dm(q * 100)}\\,\\%$.', f'Der relative jährliche Zuwachs des ausgewiesenen Kapitals beträgt genau ${p}\\,\\%$.', f'Es werden jährlich € {RR} vom Sparbuch abgehoben.']
    else:
        act = 'derselbe Geldbetrag abgehoben wird'
        tr = [f'Es werden jährlich € {RR} vom Sparbuch abgehoben.', f'Der jährliche Zinssatz beträgt ${p}\\,\\%$.', f'Solange $K_{{i-1}}$ positiv ist, ist der relative jährliche Zuwachs des ausgewiesenen Kapitals kleiner als ${p}\\,\\%$.']
        fa = [f'Das Kapital auf dem Sparbuch nimmt jährlich um € {RR} ab.', 'Die Differenz des Kapitals zweier aufeinanderfolgender Jahre ist immer dieselbe.', 'Das Kapital auf dem Sparbuch nimmt linear ab.',
              f'Der jährliche Zinssatz beträgt ${dm(q * 100)}\\,\\%$.', f'Es werden jährlich € {RR} auf das Sparbuch eingezahlt.', f'Der relative jährliche Zuwachs des ausgewiesenen Kapitals ist größer als ${p}\\,\\%$.']
    V += [dict(who=who, act=act, q=dm(q), sR=f'{sgn} {Rm}', **x) for x in pick(tr, fa, 1)]
T.write(V)

skip(P + '15', 'grafikgebunden', 'Zuordnung von vier nur grafisch gegebenen Polynomfunktionen zu Graphen ihrer Ableitungsfunktionen')

# ---------------------------------------------------------------- 16 Nachweis eines lokalen Minimums
T = Alt(P + '16', 'lokales-extremum-nachweis-zweite-ableitung', 'Nachweis eines lokalen Minimums', ['typ 1', 'zweite ableitung', 'extremstellen', 'nachweis'], grade=11, diff=2)
T.mc('a1', 'AN 3.3', 'Gegeben ist die Polynomfunktion $p$ mit $p(x) = [[o.p]]$. Die erste Ableitung $p\'$ mit $p\'(x) = [[o.p1]]$ hat an der Stelle $x = [[o.x0]]$ den Wert null.\n\nKreuzen Sie die Aussage an, die rechnerisch korrekt nachweist, dass $p$ an dieser Stelle ein lokales [[o.mm]] hat.',
     'Ist $p\'(x_0) = 0$, so entscheidet das Vorzeichen von $p\'\'(x_0)$: Bei $p\'\'(x_0) > 0$ liegt ein lokales Minimum, bei $p\'\'(x_0) < 0$ ein lokales Maximum vor.', '[[o.a1A]]')
V = []
for a, b, d in grid([1, -1, 2], [1, 2, 3, 4], [2, 0, -1, 5]):
    cs = [a, 0, -3 * a * b * b, d]  # p'(x) = 3a(x^2 - b^2), Extremstellen ±b
    for x0 in (b, -b):
        p2 = 6 * a * x0
        mm = 'Minimum' if p2 > 0 else 'Maximum'
        sgn = '>' if p2 > 0 else '<'
        val = a * x0 ** 3 - 3 * a * b * b * x0 + d
        ok = f"$p''(x) = {poly([6 * a, 0])}$ und $p''({x0}) = {p2} {sgn} 0$, daher liegt an der Stelle ${x0}$ ein lokales {mm} vor."
        wr = [f"$p''(x) = {poly([6 * a, 0])}$ und $p''({x0}) = {p2} {sgn} 0$, daher liegt an der Stelle ${x0}$ ein lokales {'Maximum' if mm == 'Minimum' else 'Minimum'} vor.",
              f"$p({x0}) = {val}$, daher liegt an der Stelle ${x0}$ ein lokales {mm} vor.",
              f"$p'({x0}) = 0$; das allein zeigt bereits, dass an der Stelle ${x0}$ ein lokales {mm} vorliegt.",
              f"$p'''(x) = {6 * a}$ und $p'''({x0}) {'>' if a > 0 else '<'} 0$, daher liegt an der Stelle ${x0}$ ein lokales {mm} vor.",
              f"$p''(x) = {poly([6 * a, 0])}$ und $p''(0) = 0$, daher liegt an der Stelle ${x0}$ ein lokales {mm} vor."]
        V.append(dict(p=poly(cs), p1=poly([3 * a, 0, -3 * a * b * b]), x0=x0, mm=mm, **four(ok, wr)))
T.write(V)

skip(P + '17', 'im-srdp-pool', 'srdp-an-arbeit-kraft-weg')

# ---------------------------------------------------------------- 18 Integral
T = Alt(P + '18', 'integrationsgrenzen-bedingung-symmetrie', 'Integral', ['typ 1', 'integral', 'symmetrie', 'integrationsgrenzen'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Gegeben ist die Funktion $f$ mit $f(x) = [[o.f]]$.\n\nKreuzen Sie diejenige Bedingung für die Integrationsgrenzen $b$ und $c$ ($b \\neq c$, [[o.cond]]) an, unter der $[[o.eq]]$ gilt.',
     'Nutzen Sie die Symmetrie des Graphen von $f$: Bei Punktsymmetrie zum Ursprung heben sich die orientierten Flächeninhalte links und rechts von $0$ auf, bei Achsensymmetrie sind sie gleich groß.', '[[o.a1A]]')
V = []
ODD = ['x^3', 'x', 'x^5', 'x^3 + x', '\\sin(x)', '2 \\cdot x^3 - x']
EVEN = ['x^2', 'x^4', '\\cos(x)', 'x^2 + 1', '3 \\cdot x^4 + x^2']
CONDS = ['$b = -c$', '$b = c$', '$b = 2 \\cdot c$', '$b \\cdot c = 1$', '$b = -2 \\cdot c$', '$b = c + 1$', '$b = \\frac{c}{2}$']
for f in ODD:
    for _ in range(3):
        V.append(dict(f=f, cond='$b, c \\in \\mathbb{R}$', eq='\\int_{b}^{c} f(x)\\,\\mathrm{d}x = 0', **four(CONDS[0], CONDS[2:] + ['$b = c^2$'])))
for f in EVEN:
    for _ in range(3):
        V.append(dict(f=f, cond='$b < 0 < c$', eq='\\int_{b}^{c} f(x)\\,\\mathrm{d}x = 2 \\cdot \\int_{0}^{c} f(x)\\,\\mathrm{d}x', **four(CONDS[0], CONDS[2:])))
T.write(V)

skip(P + '19', 'dublette', 'am-ahs1-histogramm-relative-haeufigkeit-rechteckshoehen')
skip(P + '20', 'dublette', 'am-ahs1-median-aus-haeufigkeitstabelle-klassenschuelerzahl')

# ---------------------------------------------------------------- 21 Zollkontrolle
T = Alt(P + '21', 'zufallsauswahl-ohne-zuruecklegen-schmuggler', 'Zollkontrolle', ['typ 1', 'wahrscheinlichkeit', 'ziehen ohne zurücklegen', 'kombinatorik'], grade=10, diff=3)
T.mc('a1', 'WS 2.3', 'Eine Gruppe von $[[o.N]]$ Personen überquert eine Grenze. $[[o.s]]$ Personen führen Schmuggelware mit sich. Beim Grenzübertritt werden $[[o.k]]$ Personen vom Zoll zufällig ausgewählt und kontrolliert.\n\nKreuzen Sie die Wahrscheinlichkeit an, dass [[o.ev]].',
     'Zählen Sie die günstigen und die möglichen Auswahlen mithilfe von Binomialkoeffizienten oder rechnen Sie mit einem Baumdiagramm (ohne Zurücklegen).', '[[o.calc]], also [[o.a1A]]')
V = []
C = math.comb
for N, s, k, ev in grid([10, 12, 8, 15], [2, 3], [3, 4, 2], ['all', 'none', 'one']):
    if k < s and ev == 'all' or k > N - s:
        continue
    tot = C(N, k)
    val = {'all': Fr(C(N - s, k - s), tot) if k >= s else 0, 'none': Fr(C(N - s, k), tot), 'one': Fr(s * C(N - s, k - 1), tot)}
    txt = {'all': 'unter den kontrollierten Personen alle Schmuggler der Gruppe sind' if s > 2 else 'unter den kontrollierten Personen beide Schmuggler der Gruppe sind',
           'none': 'unter den kontrollierten Personen kein Schmuggler ist', 'one': 'unter den kontrollierten Personen genau ein Schmuggler ist'}
    calc = {'all': f'\\frac{{\\binom{{{N - s}}}{{{k - s}}}}}{{\\binom{{{N}}}{{{k}}}}}', 'none': f'\\frac{{\\binom{{{N - s}}}{{{k}}}}}{{\\binom{{{N}}}{{{k}}}}}', 'one': f'\\frac{{{s} \\cdot \\binom{{{N - s}}}{{{k - 1}}}}}{{\\binom{{{N}}}{{{k}}}}}'}
    ok = val[ev]
    cands = list(val.values()) + [Fr(s, N) ** k if ev != 'none' else (1 - Fr(s, N)) ** k, Fr(k, N) ** s, Fr(s, N), Fr(1, tot), Fr(C(k, s), tot) if k >= s else Fr(1, N), 1 - ok]
    o = four(f'${fr(ok)}$', [f'${fr(c)}$' for c in cands if 0 < c < 1])
    if o and 0 < ok < 1:
        V.append(dict(N=N, s=s, k=k, ev=txt[ev], calc=f'${calc[ev]} = {fr(ok)}$', **o))
T.write(V)

# ---------------------------------------------------------------- 22 Wahrscheinlichkeitsverteilung
T = Alt(P + '22', 'wahrscheinlichkeitsverteilung-fehlende-werte-verhaeltnis', 'Wahrscheinlichkeitsverteilung', ['typ 1', 'zufallsvariable', 'wahrscheinlichkeitsverteilung', 'gleichung'], grade=11, diff=2)
T.mc('a1', 'WS 3.1', 'Der Wertebereich einer Zufallsvariablen $X$ besteht aus den Werten $x_1$, $x_2$ und $x_3$. Man kennt die Wahrscheinlichkeit $P(X = x_1) = [[o.p1]]$. Außerdem weiß man, dass $x_3$ [[o.rel]] wie $x_2$ ist.\n\nKreuzen Sie die zutreffenden Werte von $P(X = x_2)$ und $P(X = x_3)$ an.',
     'Die Summe aller Wahrscheinlichkeiten ist $1$. Setzen Sie $P(X = x_2) = p$ und drücken Sie $P(X = x_3)$ durch $p$ aus.', '[[o.a1A]]')
V = []
for p1, m in grid([Fr(4, 10), Fr(1, 10), Fr(25, 100), Fr(55, 100), Fr(7, 10), Fr(16, 100), Fr(1, 2)], [2, 3, 4, Fr(1, 2), Fr(1, 3)]):
    p2 = (1 - p1) / (1 + m)
    p3 = m * p2
    rel = {2: 'doppelt so wahrscheinlich', 3: 'dreimal so wahrscheinlich', 4: 'viermal so wahrscheinlich', Fr(1, 2): 'halb so wahrscheinlich', Fr(1, 3): 'nur ein Drittel so wahrscheinlich'}[m]
    g = lambda a, b: f'$P(X = x_2) = {dm(float(a))}$, $P(X = x_3) = {dm(float(b))}$'
    if any(Fr(x * 1000).denominator != 1 for x in (p2, p3)):
        continue
    wr = [(p3, p2), ((1 - p1) / 2, (1 - p1) / 2), (p1 / m, p1) if m >= 1 else (p1, p1 * m), (1 / (1 + m), m / (1 + m)), (p2 * m, p2 * m * m) if p2 * m + p2 * m * m <= 1 else (p2 / 2, p3 / 2)]
    o = four(g(p2, p3), [g(a, b) for a, b in wr if (a, b) != (p2, p3) and all(Fr(Fr(x) * 1000).denominator == 1 for x in (a, b))])
    if o:
        V.append(dict(p1=dm(float(p1)), rel=rel, **o))
T.write(V)

skip(P + '23', 'im-srdp-pool', 'srdp-ws-kugeln-mit-zuruecklegen-ausdruck-deuten')
skip(P + '24', 'dublette', 'am-ahs1-konfidenzintervall-breite-stichprobenumfang-vergleichen')
