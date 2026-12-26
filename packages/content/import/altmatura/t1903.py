"""Altmatura AHS, 2. Nebentermin 2019 (Jänner 2020) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(19031)
P = 'ahs-2019-PT3-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))
fr = lambda q: frac(Fr(q).limit_denominator(1000))


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


# ---------------------------------------------------------------- 01 Äquivalente Gleichungen
T = Alt(P + '01', 'aequivalente-gleichungen-umformungen', 'Äquivalente Gleichungen', ['typ 1', 'lineare-gleichung', 'äquivalenzumformung'], grade=9, diff=2)
T.mc2('a1', 'AG 2.2', 'Gegeben ist die Gleichung $\\frac{x}{[[o.k]]} - [[o.a]] = [[o.b]]$ in $x \\in \\mathbb{R}$.\n\nKreuzen Sie die beiden Gleichungen in $x \\in \\mathbb{R}$ an, die zur gegebenen Gleichung äquivalent sind.',
      'Zwei Gleichungen sind äquivalent, wenn sie dieselbe Lösungsmenge haben. Lösen Sie jede Gleichung oder prüfen Sie, ob eine Äquivalenzumformung vorliegt (Quadrieren ist keine!).', '$x = [[o.x]]$; [[o.a1R1]] und [[o.a1R2]]')
V = []
for k, a, b in grid([2, 3, 4, 5], [4, 2, 3, 6, 1], [3, 5, 2, 4, 7]):
    x = k * (a + b)
    tr = [f'$x - {k * a} = {k * b}$', f'$\\frac{{x}}{{{k}}} = {a + b}$', f'$\\frac{{x}}{{{k}}} - {a - 1} = {b + 1}$' if a > 1 else f'$\\frac{{x}}{{{k}}} + 1 = {a + b + 1}$', f'$\\frac{{x - {k * a}}}{{{k}}} = {b}$', f'$x = {x}$']
    fa = [f'$x - {a} = {k * b}$', f'$\\frac{{x}}{{{k}}} = {b - a}$', f'$\\left(\\frac{{x}}{{{k}}} - {a}\\right)^2 = {b * b}$', f'$\\frac{{x - {a}}}{{{k}}} = {b}$', f'$x = {a + b}$']
    if a == b or a == 0:
        continue
    for d in pick(tr, fa, 1):
        V.append(dict(k=k, a=a, b=b, x=x, **d))
T.write(V)

# ---------------------------------------------------------------- 02 Verkehrsunfallstatistik
T = Alt(P + '02', 'gesamtanzahl-aus-prozentanteilen-term', 'Verkehrsunfallstatistik', ['typ 1', 'terme', 'prozent', 'text-in-term'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', 'Die nachstehenden Angaben beziehen sich auf [[o.ctx]]:\n\n- $A$ … [[o.what]] im Jahr [[o.y1]], davon $a$ % [[o.prop]]\n- $B$ … [[o.what]] im Jahr [[o.y2]], davon $b$ % [[o.prop]]\n- $C$ … [[o.what]] im Jahr [[o.y3]], davon $c$ % [[o.prop]]\n\n'
     'Kreuzen Sie den Term an, der die Gesamtanzahl $N$ [[o.ofwhat]] [[o.prop]] im Zeitraum von [[o.y1]] bis [[o.y3]] angibt.', 'Berechnen Sie für jedes Jahr den Anteil getrennt und addieren Sie.', '[[o.a1A]]')
V = []
for (ctx, what, prop, ofwhat), y1, form in grid([('Straßenverkehrsunfälle', 'Anzahl der Straßenverkehrsunfälle', 'mit Personenschaden', 'der Straßenverkehrsunfälle'),
                                                 ('Bewerbungen bei einem Unternehmen', 'Anzahl der Bewerbungen', 'mit Einladung zum Gespräch', 'der Bewerbungen'),
                                                 ('Besucher/innen eines Museums', 'Anzahl der Besucher/innen', 'mit ermäßigtem Ticket', 'der Besucher/innen'),
                                                 ('Paketzustellungen eines Lieferdienstes', 'Anzahl der Zustellungen', 'mit Verspätung', 'der Zustellungen')], [2014, 2016, 2019, 2021], range(2)):
    f = (lambda X, x: f'{X} \\cdot \\frac{{{x}}}{{100}}') if form == 0 else (lambda X, x: f'0{{,}}01 \\cdot {x} \\cdot {X}')
    ok = f'$N = {f("A", "a")} + {f("B", "b")} + {f("C", "c")}$'
    w = [f'$N = (A + B + C) \\cdot \\frac{{a + b + c}}{{100}}$', f'$N = (A + B + C) \\cdot \\frac{{a + b + c}}{{300}}$', '$N = A \\cdot a + B \\cdot b + C \\cdot c$', f'$N = \\frac{{A + B + C}}{{100}} \\cdot a \\cdot b \\cdot c$']
    for ws in [w[:3], w[1:]]:
        V.append(dict(ctx=ctx, what=what, prop=prop, ofwhat=ofwhat, y1=y1, y2=y1 + 1, y3=y1 + 2, a1A=ok, a1B=ws[0], a1C=ws[1], a1D=ws[2]))
T.write(V)

# ---------------------------------------------------------------- 03 Löwenrudel
T = Alt(P + '03', 'gleichungssystem-rudel-aussagen-deuten', 'Löwenrudel', ['typ 1', 'gleichungssystem', 'interpretation'], grade=9, diff=2)
T.mc2('a1', 'AG 2.5', 'Ein [[o.grp]] besteht aus Männchen und Weibchen. Die Anzahl der Männchen wird mit $m$ bezeichnet, jene der Weibchen mit $w$. Die beiden nachstehenden Gleichungen enthalten Informationen über diese Gruppe:\n\n'
      '$m + w = [[o.S]]$\n\n$[[o.r]] \\cdot m + [[o.c]] = w$\n\nKreuzen Sie die beiden Aussagen an, die zutreffen.', 'Übersetzen Sie die Gleichungen in Worte oder lösen Sie das Gleichungssystem.', '$m = [[o.m]]$, $w = [[o.w]]$; [[o.a1R1]] und [[o.a1R2]]')
V = []
for grp, r, c, m in grid(['Rudel von Löwen', 'Rudel von Wölfen', 'Schwarm von Gänsen', 'Herde von Hirschen'], [2, 3, 4, 5], [1, 2, 3, 5], [3, 4, 5, 2, 6]):
    w = r * m + c; S = m + w
    st = [('In dieser Gruppe sind mehr Männchen als Weibchen.', m > w), (f'Die Anzahl der Weibchen ist mehr als {r}-mal so groß wie die Anzahl der Männchen.', w > r * m),
          (f'Die Anzahl der Männchen ist um ${c}$ kleiner als die Anzahl der Weibchen.', w - m == c), (f'Insgesamt sind mehr als ${S - 1}$ Tiere in dieser Gruppe.', S > S - 1),
          (f'Das {r}-Fache der Anzahl der Männchen ist um ${c}$ größer als die Anzahl der Weibchen.', r * m - w == c), (f'Das {r}-Fache der Anzahl der Männchen ist um ${c}$ kleiner als die Anzahl der Weibchen.', w - r * m == c),
          (f'In dieser Gruppe gibt es genau ${m + 1}$ Männchen.', False), (f'Insgesamt sind höchstens ${S - 1}$ Tiere in dieser Gruppe.', False), (f'Es gibt um ${w - m}$ Weibchen mehr als Männchen.', True)]
    tr = [s for s, b in st if b]; fa = [s for s, b in st if not b]
    for d in pick(tr, fa, 1):
        V.append(dict(grp=grp, S=S, r=r, c=c, m=m, w=w, **d))
T.write(V)

# ---------------------------------------------------------------- 04 Quadratische Gleichung – Lösungsfälle
T = Alt(P + '04', 'quadratische-gleichung-loesungsfaelle-parameter-zuordnen', 'Quadratische Gleichung', ['typ 1', 'quadratische-gleichung', 'lösungsfälle', 'zuordnen'], grade=9, diff=3)
T.match('a1', 'AG 2.3', 'Gegeben ist die quadratische Gleichung $x^2 + [[o.r]] \\cdot x + [[o.s]] = 0$ in $x \\in \\mathbb{R}$ mit $[[o.r]], [[o.s]] \\in \\mathbb{R}$.\n\nOrdnen Sie den vier Lösungsfällen jeweils diejenige Aussage über die Parameter (aus A bis F) zu, bei der stets der jeweilige Lösungsfall vorliegt.',
        'Verwenden Sie die Lösungsformel $x_{1,2} = -\\frac{[[o.r]]}{2} \\pm \\sqrt{\\frac{[[o.r]]^2}{4} - [[o.s]]}$ und betrachten Sie Sonderfälle ($[[o.r]] = 0$ bzw. $[[o.s]] = 0$).', '[[o.sol]]')
V = []
for (r, s), combo in itertools.product([('r', 's'), ('p', 'q'), ('b', 'c')], itertools.permutations(range(5), 4)):
    if R.random() > 0.1:
        continue
    CASES = [('Die Gleichung hat keine reelle Lösung.', f'${r} = 0$, ${s} > 0$'), (f'Die Gleichung hat nur eine reelle Lösung $x = -\\frac{{{r}}}{{2}}$.', f'$\\frac{{{r}^2}}{{4}} = {s}$'),
             (f'Die Gleichung hat die reellen Lösungen $x_1 = 0$ und $x_2 = -{r}$.', f'${r} \\neq 0$, ${s} = 0$'), (f'Die Gleichung hat die reellen Lösungen $x_1 = -\\sqrt{{-{s}}}$ und $x_2 = \\sqrt{{-{s}}}$.', f'${r} = 0$, ${s} < 0$'),
             ('Die Gleichung hat zwei verschiedene reelle Lösungen, die beide von $0$ verschieden sind.', f'$\\frac{{{r}^2}}{{4}} - {s} > 0$ mit ${r}, {s} \\neq 0$')]
    extra = f'${r} \\in \\mathbb{{R}}$, ${s} > 0$'
    rest = [i for i in range(5) if i not in combo]
    d = dict(r=r, s=s, sol='; '.join(f'{CASES[i][0]} → {CASES[i][1]}' for i in combo))
    for n_, i in enumerate(combo, 1):
        d[f'a1l{n_}'], d[f'a1r{n_}'] = CASES[i][0], CASES[i][1]
    d['a1r5'], d['a1r6'] = CASES[rest[0]][1], extra
    V.append(d)
T.write(V)

# ---------------------------------------------------------------- 05 Parallele Gerade durch einen Punkt
T = Alt(P + '05', 'parallele-gerade-parameterdarstellung-punkt', 'Parallele Gerade durch einen Punkt', ['typ 1', 'vektoren', 'gerade', 'parameterdarstellung'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Die Gerade $g$ verläuft durch die Punkte $P = [[o.P]]$ und $Q = [[o.Q]]$.\n\nKreuzen Sie eine Parameterdarstellung einer zu $g$ parallelen Geraden $h$ durch den Punkt $A = [[o.A]]$ an.',
     'Ein Richtungsvektor von $g$ ist $\\overrightarrow{PQ} = Q - P$. Die Gerade $h$ braucht denselben (oder einen dazu parallelen) Richtungsvektor und den Punkt $A$.', 'Richtungsvektor $[[o.d]]$, also [[o.a1A]]')
pt = lambda p: f'({p[0]} \\mid {p[1]})'
cv = lambda v: f'\\begin{{pmatrix}} {v[0]} \\\\ {v[1]} \\end{{pmatrix}}'
V = []
for p, q, a, mul in grid([(1, 2), (-2, 1), (0, 3), (2, -1), (-1, -2)], [(4, 3), (2, 5), (3, -3), (-3, 4), (5, 1)], [(3, -1), (0, 2), (-2, 4), (1, 1)], [1, 2, -1]):
    d = (q[0] - p[0], q[1] - p[1])
    if d == (0, 0) or 0 in d:
        continue
    dm_ = (mul * d[0], mul * d[1])
    n = (-d[1], d[0])
    X = lambda base, v: f'$h\\colon X = {cv(base)} + t \\cdot {cv(v)}$'
    o = [X(a, dm_), X(a, n), X(p, d), X(a, q)]
    if len(set(o)) < 4:
        continue
    V.append(dict(P=pt(p), Q=pt(q), A=pt(a), d=cv(d), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 06 Räumliches Sehen
T = Alt(P + '06', 'gleichschenkeliges-dreieck-schenkel-aus-basis-winkel', 'Räumliches Sehen', ['typ 1', 'trigonometrie', 'gleichschenkeliges-dreieck', 'formel'], grade=10, diff=3)
T.mc('a1', 'AG 4.1', '[[o.intro]]\n\n[[o.q]]', '[[o.hint]]', '[[o.a1A]]')
QS = [('Kreuzen Sie die Formel für den Abstand $g$ in Abhängigkeit von $d$ und $\\varepsilon$ an.',
       ['$g = \\frac{d}{2 \\cdot \\sin\\left(\\frac{\\varepsilon}{2}\\right)}$', '$g = \\frac{d}{2 \\cdot \\cos\\left(\\frac{\\varepsilon}{2}\\right)}$', '$g = \\frac{d}{2 \\cdot \\tan\\left(\\frac{\\varepsilon}{2}\\right)}$', '$g = \\frac{d}{\\sin(\\varepsilon)}$', '$g = \\frac{d}{2} \\cdot \\sin\\left(\\frac{\\varepsilon}{2}\\right)$']),
      ('Kreuzen Sie die Formel für den Augenabstand $d$ in Abhängigkeit von $g$ und $\\varepsilon$ an.',
       ['$d = 2 \\cdot g \\cdot \\sin\\left(\\frac{\\varepsilon}{2}\\right)$', '$d = 2 \\cdot g \\cdot \\cos\\left(\\frac{\\varepsilon}{2}\\right)$', '$d = g \\cdot \\sin(\\varepsilon)$', '$d = \\frac{g}{2 \\cdot \\sin\\left(\\frac{\\varepsilon}{2}\\right)}$', '$d = 2 \\cdot g \\cdot \\tan\\left(\\frac{\\varepsilon}{2}\\right)$']),
      ('Mit $e$ wird der Abstand des Gegenstands $G$ vom Mittelpunkt der Strecke $A_1A_2$ bezeichnet. Kreuzen Sie die Formel für $e$ in Abhängigkeit von $d$ und $\\varepsilon$ an.',
       ['$e = \\frac{d}{2 \\cdot \\tan\\left(\\frac{\\varepsilon}{2}\\right)}$', '$e = \\frac{d}{2 \\cdot \\sin\\left(\\frac{\\varepsilon}{2}\\right)}$', '$e = \\frac{d}{2} \\cdot \\tan\\left(\\frac{\\varepsilon}{2}\\right)$', '$e = \\frac{d}{\\tan(\\varepsilon)}$', '$e = \\frac{d}{2 \\cdot \\cos\\left(\\frac{\\varepsilon}{2}\\right)}$']),
      ('Kreuzen Sie die Formel für den Winkel $\\varepsilon$ in Abhängigkeit von $d$ und $g$ an.',
       ['$\\varepsilon = 2 \\cdot \\arcsin\\left(\\frac{d}{2 \\cdot g}\\right)$', '$\\varepsilon = \\arcsin\\left(\\frac{d}{g}\\right)$', '$\\varepsilon = 2 \\cdot \\arccos\\left(\\frac{d}{2 \\cdot g}\\right)$', '$\\varepsilon = 2 \\cdot \\arctan\\left(\\frac{d}{g}\\right)$', '$\\varepsilon = \\frac{1}{2} \\cdot \\arcsin\\left(\\frac{d}{2 \\cdot g}\\right)$'])]
INTRO = [('Betrachtet man einen Gegenstand $G$, so schließen die Blickrichtungen der beiden Augen $A_1$ und $A_2$ einen Winkel $\\varepsilon$ ein. Der Gegenstand hat zu beiden Augen den gleichen Abstand $g$, der Augenabstand ist $d$ (gleichschenkeliges Dreieck $A_1A_2G$ mit dem Winkel $\\varepsilon$ bei $G$).', {}),
         ('Der Querschnitt eines Satteldachs ist ein gleichschenkeliges Dreieck mit der Dachbreite $b$ (Basis), den beiden Dachflächen der Länge $s$ (Schenkel) und dem Winkel $\\gamma$ am First. Der Abstand des Firsts vom Mittelpunkt der Basis wird mit $h$ bezeichnet.', {'g': 's', 'd': 'b', 'e': 'h', '\\varepsilon': '\\gamma'}),
         ('Zwei Scheinwerfer $S_1$ und $S_2$ im Abstand $d$ sind auf denselben Punkt $Z$ gerichtet, der von beiden Scheinwerfern gleich weit, nämlich $g$, entfernt ist. Die beiden Lichtstrahlen schließen bei $Z$ den Winkel $\\varphi$ ein.', {'\\varepsilon': '\\varphi'})]
import re
def sub(t, m):
    if not m:
        return t
    pat = re.compile('|'.join(sorted([re.escape(k) if k.startswith('\\') else r'(?<![a-zA-Z\\])' + k + r'(?![a-zA-Z])' for k in m], key=len, reverse=True)))
    return pat.sub(lambda x: m.get(x.group(0), x.group(0)), t)
V = []
for intro, m in INTRO:
    for q, ops in QS:
        if m.get('e') is None and 'Mittelpunkt' in q and 'Scheinwerfer' in intro:
            pass
        hint = sub('Die Höhe auf die Basis halbiert das Dreieck in zwei rechtwinkelige Dreiecke mit dem halben Winkel $\\frac{\\varepsilon}{2}$ an der Spitze und der Gegenkathete $\\frac{d}{2}$.', m)
        for w in itertools.combinations(ops[1:], 3):
            V.append(dict(intro=intro, hint=hint, q=sub(q, m).replace('Augenabstand', 'Abstand').replace('Gegenstands $G$', 'Spitze').replace('Strecke $A_1A_2$', 'Basis'), a1A=sub(ops[0], m), a1B=sub(w[0], m), a1C=sub(w[1], m), a1D=sub(w[2], m)))
T.write(V)

# ---------------------------------------------------------------- 07 im SRDP-Pool
skip(P + '07', 'im-srdp-pool', 'srdp-fa-gewinnfunktion-aus-kosten-und-erloes')

# ---------------------------------------------------------------- 08 Funktionale Zusammenhänge
T = Alt(P + '08', 'formel-mehrere-variablen-funktionstyp', 'Funktionale Zusammenhänge', ['typ 1', 'formel', 'funktionstypen', 'proportionalität'], grade=10, diff=3)
T.mc2('a1', 'FA 1.8', 'Gegeben ist die Gleichung $[[o.eq]]$ mit $[[o.vars]] \\in \\mathbb{R}^+$. Die Gleichung beschreibt funktionale Zusammenhänge zwischen zwei Variablen, wenn die beiden anderen Variablen als konstant angenommen werden.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Formen Sie nach der abhängigen Variablen um und lesen Sie ab, mit welcher Hochzahl die unabhängige Variable vorkommt.', '[[o.a1R1]] und [[o.a1R2]]')
TYP = {1: 'eine lineare Funktion', 2: 'eine quadratische Funktion', -1: 'indirekt proportional, also von der Form $u \\mapsto \\frac{k}{u}$', 'exp': 'eine Exponentialfunktion'}
FORMS = [(('w', 'y', 'z', 'x'), {'y': 1, 'z': 2, 'x': -1}, 'w = \\frac{y \\cdot z^2}{2 \\cdot x}'), (('a', 'b', 'c', 'd'), {'b': 2, 'c': 1, 'd': -1}, 'a = \\frac{b^2 \\cdot c}{3 \\cdot d}'),
         (('P', 'U', 'R', 't'), {'U': 2, 'R': -1, 't': 1}, 'P = \\frac{U^2 \\cdot t}{R}'), (('E', 'm', 'v', 'k'), {'m': 1, 'v': 2, 'k': -1}, 'E = \\frac{m \\cdot v^2}{2 \\cdot k}')]
V = []
for (vs, ex, eq) in FORMS:
    main = vs[0]
    full = {main: dict(ex)}
    for u in vs[1:]:
        eu_ = Fr(ex[u])
        full[u] = {main: 1 / eu_, **{v: -Fr(ex[v]) / eu_ for v in vs[1:] if v != u}}
    st = []
    for dep in vs:
        for ind in vs:
            if dep == ind:
                continue
            e = full[dep][ind]
            for claim in [1, 2, -1, 'exp']:
                txt = f'Betrachtet man ${dep}$ in Abhängigkeit von ${ind}$, so ist ${dep}\\colon \\mathbb{{R}}^+ \\to \\mathbb{{R}}^+$, ${ind} \\mapsto {dep}({ind})$ {TYP[claim]}.'
                st.append((txt, claim != 'exp' and e == claim))
    tr = [s for s, b in st if b]; fa = [s for s, b in st if not b]
    for d in pick(tr, fa, 15):
        V.append(dict(eq=eq, vars=', '.join(vs), **d))
T.write(V)

# ---------------------------------------------------------------- 09 Graph einer linearen Funktion
T = Alt(P + '09', 'lineare-funktion-aus-steigung-und-punkt', 'Graph zeichnen', ['typ 1', 'lineare-funktion', 'funktionsgleichung', 'steigung'], grade=9, diff=1)
T.mc('a1', 'FA 2.2', 'Von einer linearen Funktion $f$ sind folgende Eigenschaften bekannt:\n\n- Die Steigung von $f$ ist $[[o.k]]$.\n- Der Funktionswert von $f$ an der Stelle $[[o.x0]]$ ist $[[o.y0]]$.\n\nKreuzen Sie die zutreffende Funktionsgleichung von $f$ an.',
     'Setzen Sie in $f(x) = k \\cdot x + d$ die Steigung und den Punkt $([[o.x0]] \\mid [[o.y0]])$ ein und berechnen Sie $d$.', '$d = [[o.y0]] - [[o.k]] \\cdot [[o.x0]] = [[o.d]]$, also [[o.a1A]]')
V = []
for k, x0, y0 in grid([-0.4, 0.5, -1.5, 2, -0.25, 0.75, 3], [2, -3, 4, 1, -2], [1, -2, 3, 5, 0]):
    d = round(y0 - k * x0, 4)
    lf = lambda kk, dd: f'$f(x) = {poly([kk, dd])}$'
    o = [lf(k, d), lf(k, round(y0 + k * x0, 4)), lf(x0, round(y0 - k, 4)) if x0 != k else lf(-k, d), lf(k, y0)]
    if len(set(o)) < 4:
        continue
    V.append(dict(k=num(k), x0=x0, y0=y0, d=num(d), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 10 Bruttogehalt und Nettogehalt
T = Alt(P + '10', 'tabelle-kein-linearer-zusammenhang-begruenden', 'Bruttogehalt und Nettogehalt', ['typ 1', 'lineare-funktion', 'tabelle', 'begründen'], grade=9, diff=2)
T.mc('a1', 'FA 2.5', '[[o.ctx]]\n\n[[o.tab]]\n\nKreuzen Sie diejenige Begründung an, die anhand der Tabellenwerte richtig zeigt, dass zwischen [[o.x]] und [[o.y]] kein linearer Zusammenhang besteht.',
     'Bei einem linearen Zusammenhang gehört zu gleichen Zunahmen der unabhängigen Größe stets dieselbe Zunahme der abhängigen Größe.', '[[o.a1A]]')
V = []
CT = [('Ein Brutto-Netto-Rechner liefert zu monatlichen Bruttogehältern die entsprechenden Nettogehälter:', 'dem Bruttogehalt', 'dem Nettogehalt', 'Bruttogehalt in €', 'Nettogehalt in €', [1500, 2000, 2500], (1000, 1300), (240, 300)),
      ('Für einen Paketdienst gelten folgende Preise in Abhängigkeit von der Masse eines Pakets:', 'der Masse', 'dem Preis', 'Masse in kg', 'Preis in €', [2, 5, 8], (5, 9), (3, 9)),
      ('Ein Energieversorger verrechnet folgende Jahreskosten in Abhängigkeit vom Stromverbrauch:', 'dem Verbrauch', 'den Kosten', 'Verbrauch in kWh', 'Kosten in €', [2000, 3000, 4000], (600, 800), (220, 300))]
for (ctx, x, y, lx, ly, xs, r0, r1), _ in grid(CT, range(10)):
    while True:
        y0 = R.randint(*r0); d1 = R.randint(*r1); d2 = d1 + R.choice([-3, -2, -1, 1, 2, 3]) * max(1, d1 // 15)
        ys = [y0, y0 + d1, y0 + d1 + d2]
        if d2 > 0 and d2 != d1 and Fr(ys[0], xs[0]) != Fr(ys[1], xs[1]):
            break
    tab = f'| {lx} | ' + ' | '.join(f'${eu(v, 0)}$' for v in xs) + f' |\n|---|---|---|---|\n| {ly} | ' + ' | '.join(f'${eu(v, 0)}$' for v in ys) + ' |'
    ok = f'Bei gleichen Zunahmen um ${eu(xs[1] - xs[0], 0)}$ nehmen die Werte nicht um denselben Betrag zu (${eu(d1, 0)}$ bzw. ${eu(d2, 0)}$).'
    w = [f'Die Quotienten $\\frac{{{eu(ys[0], 0)}}}{{{eu(xs[0], 0)}}}$ und $\\frac{{{eu(ys[1], 0)}}}{{{eu(xs[1], 0)}}}$ sind verschieden.', 'Die Werte der zweiten Zeile sind andere als jene der ersten Zeile.',
         'Die Werte in beiden Zeilen nehmen zu.', f'Zum Wert ${eu(xs[0], 0)}$ gehört nicht der Wert $0$.']
    ws = R.sample(w, 3)
    V.append(dict(ctx=ctx, tab=tab, x=x, y=y, a1A=ok, a1B=ws[0], a1C=ws[1], a1D=ws[2]))
T.write(V)

# ---------------------------------------------------------------- 11–12 im SRDP-Pool
skip(P + '11', 'im-srdp-pool', 'srdp-fa-verdopplungszeit-prozent')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-sinusfunktion-parameter-aus-nullstellen')

# ---------------------------------------------------------------- 13 Differenzenquotient und Differenzialquotient (quadratisch)
T = Alt(P + '13', 'quadratische-funktion-differenzenquotient-vergleich', 'Differenzenquotient und Differenzialquotient', ['typ 1', 'differenzenquotient', 'differenzialquotient', 'quadratische-funktion'], grade=11, diff=3)
T.mc2('a1', 'AN 1.2', 'Gegeben ist eine Polynomfunktion $f$ zweiten Grades, deren Graph nach [[o.open]] offen ist. Weiters sind die Stellen $x_1 = [[o.x1]]$, $x_2 = [[o.x2]]$, $x_3 = [[o.x3]]$ und $x_4 = [[o.x4]]$ gegeben.\n\nKreuzen Sie die beiden auf die Funktion $f$ zutreffenden Aussagen an.',
      'Bei einer quadratischen Funktion ist der Differenzenquotient im Intervall $\\lbrack a; b \\rbrack$ gleich dem Differenzialquotienten in der Intervallmitte $\\frac{a + b}{2}$. $f\'$ ist [[o.mono]].', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for xs, up in grid([(-2, 0, 1, 3), (0, 1, 3, 4), (-1, 1, 2, 5), (1, 2, 4, 6), (-3, -1, 0, 2), (0, 2, 3, 7)], [True, False]):
    st = []
    for i, j in itertools.combinations(range(4), 2):
        mid = (xs[i] + xs[j]) / 2
        for k in range(4):
            if xs[k] == mid:
                continue
            less = (mid < xs[k]) == up  # DQ < f'(x_k)
            st.append((f'Der Differenzenquotient im Intervall $\\lbrack x_{i + 1}; x_{j + 1} \\rbrack$ ist kleiner als der Differenzialquotient an der Stelle $x_{k + 1}$.', less))
            st.append((f'Der Differenzenquotient im Intervall $\\lbrack x_{i + 1}; x_{j + 1} \\rbrack$ ist größer als der Differenzialquotient an der Stelle $x_{k + 1}$.', not less))
    tr = [s for s, b in st if b]; fa = [s for s, b in st if not b]
    for d in pick(tr, fa, 3):
        V.append(dict(x1=xs[0], x2=xs[1], x3=xs[2], x4=xs[3], open='oben' if up else 'unten', mono='streng monoton steigend' if up else 'streng monoton fallend', **d))
T.write(V)

# ---------------------------------------------------------------- 14 Bewegung (SRDP nur BHS-A)
T = Alt(P + '14', 'ableitung-geschwindigkeit-weg-deuten-einheit', 'Bewegung', ['typ 1', 'ableitung', 'beschleunigung', 'interpretation'], grade=11, diff=2)
T.mc('a1', 'AN 1.3', 'Ein Körper startet seine geradlinige Bewegung zum Zeitpunkt $t = 0$. Die Funktion $[[o.f]]$ ordnet jedem Zeitpunkt $t$ [[o.what]] des Körpers zu ($t$ in s, $[[o.f]](t)$ in [[o.u]]).\n\nKreuzen Sie die zutreffende Interpretation der Gleichung $[[o.f]]\'([[o.t0]]) = [[o.c]]$ an.',
     'Die Ableitung ist die momentane Änderungsrate; ihre Einheit ist Einheit von $[[o.f]]$ pro Sekunde.', '[[o.a1A]]')
V = []
for (f, what, u, ok, wr), t0, c in grid([('v', 'die Geschwindigkeit $v(t)$', 'm/s', 'Die Beschleunigung des Körpers beträgt $[[t0]]$ Sekunden nach dem Start $[[c]]$ m/s².',
                                         ['Die Geschwindigkeit des Körpers beträgt $[[t0]]$ Sekunden nach dem Start $[[c]]$ m/s.', 'Der Körper legt in den ersten $[[t0]]$ Sekunden $[[c]]$ m zurück.', 'Die Geschwindigkeit nimmt in den ersten $[[t0]]$ Sekunden um $[[c]]$ m/s zu.', 'Die mittlere Beschleunigung in den ersten $[[t0]]$ Sekunden beträgt $[[c]]$ m/s².']),
                                        ('s', 'den zurückgelegten Weg $s(t)$', 'm', 'Die Geschwindigkeit des Körpers beträgt $[[t0]]$ Sekunden nach dem Start $[[c]]$ m/s.',
                                         ['Der Körper hat $[[t0]]$ Sekunden nach dem Start $[[c]]$ m zurückgelegt.', 'Die Beschleunigung des Körpers beträgt $[[t0]]$ Sekunden nach dem Start $[[c]]$ m/s².', 'Die mittlere Geschwindigkeit in den ersten $[[t0]]$ Sekunden beträgt $[[c]]$ m/s.', 'Der Körper legt in der $[[t0]]$. Sekunde $[[c]]$ m zurück.'])],
                                       [3, 2, 5, 10, 4], [1, 2, 3, 0.5, 4]):
    rep = lambda s: s.replace('[[t0]]', str(t0)).replace('[[c]]', num(c))
    w = R.sample(wr, 3)
    V.append(dict(f=f, what=what, u=u, t0=t0, c=num(c), a1A=rep(ok), a1B=rep(w[0]), a1C=rep(w[1]), a1D=rep(w[2])))
T.write(V)

# ---------------------------------------------------------------- 15 Konzentration eines Arzneistoffs
T = Alt(P + '15', 'differenzengleichung-parameter-im-kontext-deuten', 'Konzentration eines Arzneistoffs', ['typ 1', 'differenzengleichung', 'interpretation', 'medikament'], grade=11, diff=2)
T.mc('a1', 'AN 1.4', 'Einer Patientin wird täglich um 8:00 Uhr ein Arzneistoff intravenös verabreicht. Die Konzentration des Arzneistoffs im Blut am Tag $t$ unmittelbar vor der Verabreichung wird mit $c_t$ bezeichnet ($c_t$ in Milligramm/Liter). Für $t \\in \\mathbb{N}$ gilt:\n\n'
     '$c_{t+1} = [[o.q]] \\cdot (c_t + [[o.d]])$\n\nKreuzen Sie die zutreffende Interpretation des Zahlenwerts $[[o.which]]$ an.', 'In der Klammer steht die Konzentration unmittelbar nach der Verabreichung; der Faktor davor gibt an, welcher Anteil davon bis zum nächsten Tag erhalten bleibt.', '[[o.a1A]]')
V = []
for q, d, ask in grid([0.3, 0.4, 0.25, 0.6, 0.5, 0.2], [4, 5, 2, 3, 6, 8], [0, 1]):
    p = round(q * 100)
    if ask == 0:
        ok = f'Durch die tägliche Verabreichung steigt die Konzentration jeweils um ${d}$ mg/L.'
        w = [f'Die Konzentration nimmt täglich um ${d}$ mg/L ab.', f'Die Konzentration beträgt am ersten Tag ${d}$ mg/L.', f'Pro Tag werden ${d}$ mg des Arzneistoffs abgebaut.', f'Die Konzentration erreicht langfristig den Wert ${d}$ mg/L.']
        which = d
    else:
        ok = f'Von der Konzentration unmittelbar nach einer Verabreichung sind 24 Stunden später noch ${p}$ % vorhanden.'
        w = [f'Täglich werden ${p}$ % des Arzneistoffs abgebaut.', f'Die Konzentration steigt täglich um ${p}$ %.', f'Durch die Verabreichung steigt die Konzentration um ${dm(q)}$ mg/L.', f'Von der verabreichten Menge gelangen ${p}$ % ins Blut.']
        which = dm(q)
    ws = R.sample(w, 3)
    V.append(dict(q=dm(q), d=d, which=which, a1A=ok, a1B=ws[0], a1C=ws[1], a1D=ws[2]))
T.write(V)

# ---------------------------------------------------------------- 16–18 im SRDP-Pool
skip(P + '16', 'im-srdp-pool', 'srdp-an-ableitungsfunktionen-zuordnen-potenz-ln-exp')
skip(P + '17', 'im-srdp-pool', 'srdp-an-polynomfunktion-bedingung-und-folgerung')
skip(P + '18', 'im-srdp-pool', 'srdp-an-bestimmte-integrale-flaechen')

# ---------------------------------------------------------------- 19 Histogramm
T = Alt(P + '19', 'histogramm-saeulenhoehe-flaeche-relativer-anteil', 'Histogramm', ['typ 1', 'histogramm', 'klassen', 'relative-häufigkeit'], grade=10, diff=3)
T.mc('a1', 'WS 1.2', 'Ein Betrieb hat insgesamt $[[o.N]]$ Beschäftigte. Die Stundenlöhne sind in Klassen zusammengefasst:\n\n[[o.tab]]\n\nIn einem Histogramm soll der Flächeninhalt jedes Rechtecks gleich dem relativen Anteil der Beschäftigten in der jeweiligen Klasse sein (Breite in Euro, Höhe in Prozent pro Euro).\n\n'
     'Kreuzen Sie die Höhe der Säule für die Klasse $[[o.cl]]$ an.', 'Höhe = relativer Anteil : Klassenbreite.', '$\\frac{[[o.share]]\\,\\%}{[[o.w]]} = [[o.h]]$ % pro Euro, also [[o.a1A]]')
V = []
for N, bounds, _ in grid([200, 400, 500], [(6, 10, 15, 20, 30), (8, 10, 14, 20, 30), (5, 10, 12, 16, 26), (6, 8, 12, 20, 25)], range(5)):
    k = len(bounds) - 1
    while True:
        cnt = [R.randint(1, 10) * N // 50 for _ in range(k)]
        if sum(cnt) == N:
            break
        cnt[-1] = N - sum(cnt[:-1])
        if cnt[-1] > 0:
            break
    i = R.randrange(k)
    wdt = bounds[i + 1] - bounds[i]
    share = cnt[i] / N * 100
    h = share / wdt
    vals = [h, share, h * 2, share / N * 10]
    vals = [round(v, 2) for v in vals]
    if len(set(vals)) < 4 or vals[0] != round(h, 2):
        continue
    tab = '| Stundenlohn $x$ in Euro | Anzahl |\n|---|---|\n' + '\n'.join(f'| ${bounds[j]} \\leq x {"<" if j < k - 1 else "\\leq"} {bounds[j + 1]}$ | ${cnt[j]}$ |' for j in range(k))
    cl = f'{bounds[i]} \\leq x {"<" if i < k - 1 else "\\leq"} {bounds[i + 1]}'
    V.append(dict(N=N, tab=tab, cl=cl, share=dm(round(share, 2)), w=wdt, h=dm(vals[0]), **{f'a1{L}': f'${dm(vals[j])}$ % pro Euro' for j, L in enumerate('ABCD')}))
T.write(V)

# ---------------------------------------------------------------- 20 Statistische Kennzahlen
T = Alt(P + '20', 'kennzahlen-neuer-extremwert-veraenderung', 'Statistische Kennzahlen', ['typ 1', 'kennzahlen', 'datenliste'], grade=10, diff=2)
T.mc2('a1', 'WS 1.3', 'Eine Datenliste wird um genau einen Datenwert ergänzt, der [[o.rel]] als alle bisher erfassten Datenwerte ist. Zwei der unten stehenden statistischen Kennzahlen werden dadurch jedenfalls [[o.eff]].\n\nKreuzen Sie die beiden zutreffenden statistischen Kennzahlen an.',
      'Überlegen Sie für jede Kennzahl, ob sie sich durch einen neuen extremen Wert in jedem Fall ändert oder gleich bleiben kann (z. B. bei mehrfach vorkommenden Werten).', '[[o.a1R1]] und [[o.a1R2]]')
MODES = [('größer', 'größer', ['Spannweite', 'arithmetisches Mittel', 'Maximum'], ['Modus', 'Median', '3. Quartil', 'Minimum', '1. Quartil']),
         ('kleiner', 'kleiner', ['arithmetisches Mittel', 'Minimum'], ['Spannweite', 'Median', 'Modus', '1. Quartil', 'Maximum', '3. Quartil'])]
V = []
for rel, eff, tr, fa in MODES:
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=30):
        V.append(dict(rel=rel, eff=eff, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 21 Grippe
T = Alt(P + '21', 'relative-haeufigkeit-restgruppe-wahrscheinlichkeit', 'Grippe in Österreich', ['typ 1', 'relative-häufigkeit', 'wahrscheinlichkeit'], grade=10, diff=1)
T.mc('a1', 'WS 2.2', '[[o.ctx]] Von den $[[o.N]]$ untersuchten [[o.obj]] [[o.verb]] $[[o.a]]$ [[o.ca]], $[[o.b]]$ [[o.cb]] und die restlichen [[o.cc]].\n\n'
     'Verwenden Sie die Häufigkeiten als Wahrscheinlichkeiten. Kreuzen Sie die Wahrscheinlichkeit an, dass [[o.one]] [[o.cc2]].', 'Bestimmen Sie zuerst die Anzahl der restlichen Fälle.', '$\\frac{[[o.r]]}{[[o.N]]} \\approx [[o.p]]$, also [[o.a1A]]')
V = []
for (ctx, obj, verb, ca, cb, cc, one, cc2), N, a, b in grid([('Eine Universität untersuchte Blutproben von Personen, die an Grippe erkrankt waren.', 'Blutproben', 'waren', 'mit dem Virus A(H1N1)', 'mit dem Virus A(H3N2)', 'mit dem Virus Influenza B infiziert', 'eine zufällig ausgewählte erkrankte Person', 'mit Influenza B infiziert ist'),
                                                              ('Ein Verkehrsclub erhob die Ursachen von Pannen.', 'Pannen', 'wurden', 'durch die Batterie', 'durch Reifen', 'durch andere Ursachen verursacht', 'eine zufällig ausgewählte Panne', 'eine andere Ursache hat'),
                                                              ('Eine Schule befragte Schulkinder nach dem Schulweg.', 'Schulkindern', 'kamen', 'zu Fuß', 'mit dem Rad', 'mit öffentlichen Verkehrsmitteln', 'ein zufällig ausgewähltes Schulkind', 'öffentlich anreist')],
                                                             [1954, 1200, 850, 640], [547, 312, 205], [117, 96, 150]):
    r = N - a - b
    vals = [r / N, (a + b) / N, r / (a + b), 1 - r / N - a / N]
    vals = [round(v, 4) for v in vals]
    if len(set(vals)) < 4 or r <= 0:
        continue
    V.append(dict(ctx=ctx, obj=obj, verb=verb, ca=ca, cb=cb, cc=cc, one=one, cc2=cc2, N=eu(N, 0), a=a, b=b, r=r, p=dm(vals[0]), **{f'a1{L}': f'${dm(vals[j])}$' for j, L in enumerate('ABCD')}))
T.write(V)

# ---------------------------------------------------------------- 22 Basketball
T = Alt(P + '22', 'zwei-unabhaengige-wuerfe-genau-einer', 'Basketball', ['typ 1', 'wahrscheinlichkeit', 'unabhängigkeit', 'baumdiagramm'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', '[[o.A]] und [[o.B]] werfen beim Basketball nacheinander je einmal auf den Korb. [[o.A]] trifft mit der Wahrscheinlichkeit $[[o.p]]$, [[o.B]] mit der Wahrscheinlichkeit $[[o.q]]$ (unabhängig voneinander).\n\n'
     'Kreuzen Sie die Wahrscheinlichkeit an, dass dabei [[o.ev]].', 'Zeichnen Sie ein Baumdiagramm und addieren Sie die Wahrscheinlichkeiten der passenden Pfade.', '[[o.calc]], also [[o.a1A]]')
V = []
for (A, B), p, q, ev in grid([('Martin', 'Sebastian'), ('Lea', 'Nora'), ('Can', 'Elif')], [0.7, 0.6, 0.8, 0.5, 0.9], [0.8, 0.4, 0.7, 0.6], range(3)):
    one = p * (1 - q) + (1 - p) * q; atl = 1 - (1 - p) * (1 - q); both = p * q; none = (1 - p) * (1 - q)
    if ev == 0:
        txt, val, calc = 'genau einer der beiden trifft', one, f'${dm(p)} \\cdot {dm(round(1 - q, 2))} + {dm(round(1 - p, 2))} \\cdot {dm(q)} = {dm(round(one, 4))}$'
        w = [atl, both, p * (1 - q)]
    elif ev == 1:
        txt, val, calc = 'mindestens einer der beiden trifft', atl, f'$1 - {dm(round(1 - p, 2))} \\cdot {dm(round(1 - q, 2))} = {dm(round(atl, 4))}$'
        w = [one, p + q - 0 if p + q < 1 else both, none]
    else:
        txt, val, calc = 'keiner der beiden trifft', none, f'${dm(round(1 - p, 2))} \\cdot {dm(round(1 - q, 2))} = {dm(round(none, 4))}$'
        w = [1 - both, round(2 - p - q, 4) if 2 - p - q < 1 else one, one]
    vals = [round(v, 4) for v in [val] + w]
    if len(set(vals)) < 4:
        continue
    V.append(dict(A=A, B=B, p=dm(p), q=dm(q), ev=txt, calc=calc, **{f'a1{L}': f'${dm(vals[j])}$' for j, L in enumerate('ABCD')}))
T.write(V)

# ---------------------------------------------------------------- 23 im SRDP-Pool
skip(P + '23', 'im-srdp-pool', 'srdp-ws-kegel-wahrscheinlichkeitsverteilung-ergaenzen')

# ---------------------------------------------------------------- 24 Frühstück
T = Alt(P + '24', 'konfidenzintervall-95-prozent-aus-stichprobe', 'Frühstück', ['typ 1', 'konfidenzintervall', 'anteil', 'normalverteilung'], grade=12, diff=2)
T.mc('a1', 'WS 4.1', 'Im Rahmen einer Studie gaben $[[o.k]]$ von $[[o.n]]$ [[o.who]] an, dass sie [[o.what]]. Der Anteil in der Stichprobe wird mit $h$ bezeichnet, der unbekannte Anteil in der Grundgesamtheit mit $p$.\n\n'
     'Kreuzen Sie das um $h$ symmetrische 95-%-Konfidenzintervall für $p$ an (Grenzen auf drei Dezimalstellen gerundet).', '$h \\pm 1{,}96 \\cdot \\sqrt{\\frac{h \\cdot (1 - h)}{n}}$', '$h = [[o.h]]$, also [[o.a1A]]')
V = []
for (who, what), n, k in grid([('Jugendlichen', 'immer frühstücken, bevor sie in die Schule gehen'), ('Erwachsenen', 'regelmäßig Sport treiben'), ('Pendler/innen', 'mit öffentlichen Verkehrsmitteln fahren'), ('Studierenden', 'neben dem Studium arbeiten')],
                              [450, 300, 600, 800, 250], [0.56, 0.4, 0.72, 0.3, 0.65]):
    kk = round(n * k); h = kk / n
    se = math.sqrt(h * (1 - h) / n)
    ivs = [(h - 1.96 * se, h + 1.96 * se), (h - 1.645 * se, h + 1.645 * se), (h - 1.96 * math.sqrt(h * (1 - h)) / n * 10, h + 1.96 * math.sqrt(h * (1 - h)) / n * 10), (h - 0.98 * se, h + 0.98 * se)]
    o = [f'$\\lbrack {dm(round(a, 3), 3)}; {dm(round(b, 3), 3)} \\rbrack$' for a, b in ivs]
    if len(set(o)) < 4:
        continue
    V.append(dict(who=who, what=what, n=n, k=kk, h=dm(round(h, 4)), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)
