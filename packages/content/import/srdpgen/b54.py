"""SRDP Differentialrechnung, ★★-Aufgaben S. 30–35."""
import sys, math, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Differentialrechnung'
G = Gen(S, fmt='BHS_TEIL_A', grade=11, seed=5454)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=5455)
bc.init(G)
C1, C2, C3 = ['A4 1.1'], ['A4 1.2'], ['A4 1.3']
TAGS = ['differentialrechnung']
E, LN = math.exp, math.log


def e(x, d=6):
    return f'{round(x, d):g}'


def cubic_crit(a, b, c):
    """Kritische Stellen von a x^3 + b x^2 + c x."""
    D = 4 * b * b - 12 * a * c
    if D < 0:
        return []
    return sorted([(-2 * b - math.sqrt(D)) / (6 * a), (-2 * b + math.sqrt(D)) / (6 * a)])


# ---------------------------------------------------------------- Im Möbelhaus a) (Lückentext)
V = []
for a, b, c, d in grid([0.95, 1, 1.033, 1.06, 1.1], [2.1, 2.2, 2.26, 2.3, 2.4], [1.1, 1.2, 1.237, 1.3], [0.08, 0.1, 0.12], n=400):
    cr = cubic_crit(a, -b, c)
    if len(cr) != 2 or cr[0] <= 0:
        continue
    xt = cr[1]
    f = lambda x: a * x ** 3 - b * x ** 2 + c * x + d
    xh = cr[0]
    addgap(V, [f'$T \\approx ({r(xt, 2)} \\mid {r(f(xt), 3)})$', f'$T \\approx ({r(xh, 2)} \\mid {r(f(xh), 3)})$', f'$T \\approx ({r(xt, 2)} \\mid {r(f(xt) - d, 3)})$'],
           ['sich $f$ und $g$ nur um eine additive Konstante unterscheiden und daher $f\' = g\'$ gilt',
            'für alle $x$ der Funktionswert $f(x)$ größer als $g(x)$ ist',
            'die Graphen von $f$ und $g$ denselben Tiefpunkt haben'],
           a=dm(a), b=dm(b), c=dm(c), d=dm(d))
G.gap('moebelhaus-liege-tiefpunkt-gleiche-steigung', 'ms_moebelhaus-a', 'Im Möbelhaus', 2, 4, TAGS + ['tiefpunkt', 'ableitung'], V, 30, 'Im Möbelhaus', C2,
      f'''Das seitliche Profil einer Liege wird durch die Graphen der Funktionen $f$ (oben) und $g$ (unten) begrenzt:

$f(x) = [[o.a]] \\cdot x^3 - [[o.b]] \\cdot x^2 + [[o.c]] \\cdot x + [[o.d]]$

$g(x) = [[o.a]] \\cdot x^3 - [[o.b]] \\cdot x^2 + [[o.c]] \\cdot x$ ($x$, $f(x)$, $g(x)$ … Koordinaten in m)

{GAPTXT}

Der Tiefpunkt des Graphen von $f$ ist **(1)**, und $f$ hat an jeder Stelle dieselbe Steigung wie $g$, weil **(2)**.''',
      'Tiefpunkt: $f\'(x) = 0$ und $f\'\'(x) > 0$. Beim Ableiten fällt eine additive Konstante weg.',
      'Von den beiden Lösungen von $f\'(x) = 0$ ist die größere die Tiefstelle; $f(x) = g(x) + [[o.d]]$, also $f\'(x) = g\'(x)$.', calc=True)

# ---------------------------------------------------------------- Spezielle Polynomfunktionen vierten Grades b) (2 aus 5, AHS)
V = []
for a1, b1, c1, a2, b2, c2, a3, b3, c3 in grid([1, 2, -1, 3, -2, 0.5], [-2, -3, -1, -4, -0.5], [1, 2, -1, 5, 0], [-1, 2, -3, 1], [-1, -2, -5, -0.5], [3, -2, 1, 4],
                                                [2, -1, 3, -0.5], [1, 3, 2, 0.5, 4], [-1, 2, 0, 3], n=400):
    def fx(a, b, c):
        s = f'{e(a) if a not in (1, -1) else ("-" if a == -1 else "")}x^4'
        s += f' {"+" if b > 0 else "-"} {dm(abs(b)) if abs(b) != 1 else ""}x^2'
        if c:
            s += f' {"+" if c > 0 else "-"} {dm(abs(c))}'
        return '$f(x) = ' + s.replace('.', '{,}') + '$'
    V.append({'R1': fx(a1, b1, c1), 'R2': fx(a2, b2, c2), 'R3': fx(-a1 if a1 != -a2 else 2, -abs(b2) * 2, c3),
              'F1': fx(a3, b3, c1), 'F2': fx(-a3, b3 + 1, c2), 'F3': fx(a2, abs(b1), c3), 'F4': fx(-a1, abs(b2), c1)})
GA.mc2('spezielle-polynomfunktion-hochpunkt-auf-achse', 'ms_spez-polynom4-b', 'Spezielle Polynomfunktionen vierten Grades', 3, 3, ['ableitung', 'extrempunkte', 'polynomfunktion'], V, 31,
       'Spezielle Polynomfunktionen vierten Grades', ['AN 3.3'],
       '''Gegeben sind Polynomfunktionen der Form $f(x) = a \\cdot x^4 + b \\cdot x^2 + c$ mit $a, b \\neq 0$. Ihr Graph hat auf der senkrechten Achse den Extrempunkt $P = (0 \\mid c)$.

Kreuzen Sie die beiden Funktionen an, bei denen $P$ ein **Hochpunkt** ist.''',
       '$f\'(x) = 4ax^3 + 2bx$, also $f\'(0) = 0$. Entscheidend ist $f\'\'(0) = 2b$.',
       '$f\'\'(0) = 2b$: Für $b < 0$ ist $P$ ein Hochpunkt, für $b > 0$ ein Tiefpunkt – unabhängig von $a$ und $c$.', nR=3, nF=4,
       mist=[('F3', 'Auf das Vorzeichen von $a$ geachtet.', 'An der Stelle $0$ entscheidet nur $f\'\'(0) = 2b$.')])

# ---------------------------------------------------------------- Stammfunktion einer Sinusfunktion a) (1 aus 4, AHS)
V = []
for k, A in grid([1.25, 0.5, 2, 2.5, 4, 0.8, 1.5, 3], [2, 3, 5, 6, 1.5, 4, 10], n=300):
    b = A / k
    addmc(V, [f'$b = {r(b, 3)}$', f'$b = {r(k / A, 3)}$', f'$b = {r(A * k, 3)}$', f'$b = {r(-b, 3)}$'], k=dm(k), amp=dm(A))
GA.mc('stammfunktion-sinusfunktion-parameter-b', 'ms_stammfkt-sinus-a', 'Stammfunktion einer Sinusfunktion', 3, 3, ['stammfunktion', 'sinusfunktion'], V, 31,
      'Stammfunktion einer Sinusfunktion', ['AN 3.1'],
      '''Die Funktion $F\\colon \\mathbb{R} \\to \\mathbb{R}$ mit $F(x) = -[[o.k]] \\cdot \\cos(b \\cdot x)$ ist eine Stammfunktion der Funktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ mit $f(x) = [[o.amp]] \\cdot \\sin(b \\cdot x)$, $b \\in \\mathbb{R} \\setminus \\{0\\}$.

Kreuzen Sie den zutreffenden Wert von $b$ an.''',
      'Leiten Sie $F$ mit der Kettenregel ab und vergleichen Sie mit $f$.',
      '$F\'(x) = [[o.k]] \\cdot b \\cdot \\sin(b \\cdot x) = f(x)$ verlangt $[[o.k]] \\cdot b = [[o.amp]]$, also [[o.A]].',
      mist=[('B', 'Bruch verkehrt herum aufgelöst.', 'Aus $[[o.k]] \\cdot b = [[o.amp]]$ folgt $b = [[o.amp]] : [[o.k]]$.')])

# ---------------------------------------------------------------- Fußballspielen im Park a) (Lückentext)
V = []
for a, b in grid([0.002, 0.003, 0.0025, 0.004, 0.0035], [0.05, 0.057, 0.06, 0.045, 0.07, 0.065], n=300):
    xe = b / a
    xm = 2 * b / (3 * a)
    hm = -a * xm ** 3 + b * xm ** 2
    addgap(V, [f'$[0;\\ {r(xe, 2)}]$', f'$[0;\\ {r(xm, 2)}]$', f'$[0;\\ {r(math.sqrt(b / a), 2)}]$'],
           [f'$({r(xm, 2)} \\mid {r(hm, 2)})$', f'$({r(xe / 2, 2)} \\mid {r(-a * (xe / 2) ** 3 + b * (xe / 2) ** 2, 2)})$', f'$({r(xm, 2)} \\mid {r(b * xm ** 2, 2)})$'],
           a=dm(a), b=dm(b))
G.gap('fussball-park-definitionsbereich-hoechster-punkt', 'ms_fussball-park-a', 'Fußballspielen im Park', 2, 4, TAGS + ['definitionsbereich', 'hochpunkt'], V, 31, 'Fußballspielen im Park', C2,
      f'''Roland legt einen Ball auf die horizontale Wiese und schießt. Die Flugbahn des Balles wird näherungsweise durch den Graphen der Funktion $h$ beschrieben:

$h(x) = -[[o.a]] \\cdot x^3 + [[o.b]] \\cdot x^2$ mit $x \\ge 0$ ($x$ … horizontale Entfernung von der Abschussstelle in m, $h(x)$ … Höhe des Balles in m)

{GAPTXT}

Der größtmögliche sinnvolle Definitionsbereich von $h$ ist **(1)**, und der höchste Punkt der Flugbahn ist **(2)**.''',
      'Der Ball fliegt, solange $h(x) \\ge 0$ ist. Den höchsten Punkt liefert $h\'(x) = 0$ mit $x > 0$.',
      '$h(x) = x^2 \\cdot ([[o.b]] - [[o.a]] \\cdot x) = 0$ für $x = 0$ und $x = \\frac{[[o.b]]}{[[o.a]]}$. Aus $h\'(x) = -3 \\cdot [[o.a]] x^2 + 2 \\cdot [[o.b]] x = 0$ folgt $x = \\frac{2 \\cdot [[o.b]]}{3 \\cdot [[o.a]]}$.', calc=True)

# ---------------------------------------------------------------- Riesenpizza c) (1 aus 4)
V = []
for a, b, c in grid([0.0003, 0.0004, 0.00025, 0.0005, 0.00035], [0.012, 0.015, 0.018, 0.02, 0.014], [0.25, 0.2619, 0.28, 0.3], n=300):
    dmin = b / (2 * a)
    if not 9 <= dmin <= 29:
        continue
    addmc(V, [f'bei rund ${r(dmin, 1)}$ Inches', f'bei rund ${r(b / a, 1)}$ Inches', 'bei $8$ Inches', 'bei $30$ Inches'], a=dm(a), b=dm(b), c=dm(c))
G.mc('riesenpizza-niedrigster-preis-durchmesser', 'ms_riesenpizza-c', 'Riesenpizza', 1, 3, TAGS + ['extremstelle', 'quadratische-funktion'], V, 32, 'Riesenpizza', C2,
     '''Für eine Pizzasorte wird der Preis pro Flächeneinheit in Abhängigkeit vom Durchmesser durch die quadratische Funktion $P$ beschrieben:

$P(d) = [[o.a]] \\cdot d^2 - [[o.b]] \\cdot d + [[o.c]]$ mit $8 \\le d \\le 30$ ($d$ … Durchmesser in Inches, $P(d)$ … Preis pro Flächeneinheit in US-Dollar)

Kreuzen Sie an, bei welchem Durchmesser der Preis pro Flächeneinheit am niedrigsten ist.''',
     '$P\'(d) = 2 \\cdot [[o.a]] \\cdot d - [[o.b]] = 0$; prüfen Sie, ob die Stelle im Definitionsbereich liegt.',
     'Aus $P\'(d) = 0$ folgt $d = \\frac{[[o.b]]}{2 \\cdot [[o.a]]}$, also [[o.A]] (die Parabel ist nach oben offen, daher ein Minimum).', calc=True)

# ---------------------------------------------------------------- Wachstum einer Pflanze b) (1 aus 4)
V = []
for p, k, T, c0 in grid([24, 27, 30, 33, 36, 21], [20, 24, 30], [1, 2, 3], [100, 120, 150], n=300):
    z = 2 * p / 3
    Tobs = int(z) - T
    addmc(V, [f'$h\'(t) = 0$ gilt nur für $t = 0$ und $t = {r(z, 2)}$; ${r(z, 2)}$ liegt außerhalb des Beobachtungszeitraums.',
              f'$h\'(t) = 0$ gilt nur für $t = 0$ und $t = {r(z / 2, 2)}$; dort ist $h\'\'(t) > 0$.',
              f'$h\'\'(t)$ ist im Beobachtungszeitraum immer positiv.',
              f'$h\'(t) = 0$ gilt nur für $t = 0$ und $t = {r(p, 2)}$; ${r(p, 2)}$ liegt außerhalb des Beobachtungszeitraums.'],
          p=p, k=k, T=Tobs, c0=c0)
G.mc('pflanze-kein-lokales-maximum', 'ms_wachstum-pflanze-b', 'Wachstum einer Pflanze', 2, 3, TAGS + ['extremstelle', 'begruendung'], V, 32, 'Wachstum einer Pflanze', C2,
     '''Das Wachstum einer Pflanze wurde über $[[o.T]]$ Wochen beobachtet. Ihre Höhe wird durch $h(t) = \\frac{1}{[[o.k]]} \\cdot \\left(-t^3 + [[o.p]] \\cdot t^2 + [[o.c0]]\\right)$ modelliert ($t$ in Wochen seit Beobachtungsbeginn, $h(t)$ in cm).

Kreuzen Sie die zutreffende Begründung dafür an, dass $h$ im Beobachtungszeitraum kein lokales Maximum hat.''',
     '$h\'(t) = \\frac{1}{[[o.k]]} \\cdot (-3t^2 + 2 \\cdot [[o.p]] \\cdot t)$. Wo ist diese Ableitung null?',
     '$-3t^2 + 2 \\cdot [[o.p]] \\cdot t = t \\cdot (2 \\cdot [[o.p]] - 3t) = 0$ liefert die Stellen $0$ und $\\frac{2 \\cdot [[o.p]]}{3}$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Wachstum einer Pflanze c) (1 aus 4)
V = []
for p, k, dl, c0 in grid([24, 27, 30, 33, 36, 21, 39], [20, 24, 30], [1, 2, 3], [100, 120, 150], n=300):
    tw = p / 3
    addmc(V, [f'nach ${r(tw - dl, 2)}$ Wochen', f'nach ${r(tw, 2)}$ Wochen', f'nach ${r(tw + dl, 2)}$ Wochen', f'nach ${r(2 * p / 3 - dl, 2)}$ Wochen'],
          p=p, k=k, dl=dl, c0=c0, T=int(2 * p / 3) - 1)
G.mc('pflanze-duengung-staerkstes-wachstum', 'ms_wachstum-pflanze-c', 'Wachstum einer Pflanze', 2, 3, TAGS + ['wendestelle', 'kontext'], V, 32, 'Wachstum einer Pflanze', C2,
     '''Die Höhe einer Pflanze wird über $[[o.T]]$ Wochen durch $h(t) = \\frac{1}{[[o.k]]} \\cdot \\left(-t^3 + [[o.p]] \\cdot t^2 + [[o.c0]]\\right)$ modelliert ($t$ in Wochen seit Beobachtungsbeginn, $h(t)$ in cm).

Für ein schnelleres Wachstum wird die Pflanze gedüngt. $[[o.dl]]$ Wochen später erreicht sie ihr stärkstes Wachstum. Kreuzen Sie an, wann die Pflanze gedüngt wurde.''',
     'Das stärkste Wachstum ist dort, wo $h\'$ maximal ist, also bei $h\'\'(t) = 0$.',
     '$h\'\'(t) = \\frac{1}{[[o.k]]} \\cdot (-6t + 2 \\cdot [[o.p]]) = 0$ liefert $t = \\frac{[[o.p]]}{3}$; die Düngung war $[[o.dl]]$ Wochen davor: [[o.A]].', calc=True)

# ---------------------------------------------------------------- Baumwachstum c) (Lückentext)
V = []
for K, cc, k in grid([3.5, 4, 4.5, 5], [20, 25, 30, 40, 15], [0.05, 0.055, 0.06, 0.065, 0.07], n=300):
    t0 = LN(cc) / k
    if not 35 <= t0 <= 75:
        continue
    addgap(V, [f'rund ${round(t0)}$ Jahre', f'rund ${round(t0 * 1.5)}$ Jahre', f'rund ${round(t0 / 2)}$ Jahre'],
           ['$u\'\'(t_0) = 0$', '$u\'(t_0) = 0$', '$u(t_0) = 0$'],
           fx=f'\\frac{{{e(K)}}}{{1+{cc}e^{{-{e(k)}x}}}}', ym=math.ceil(K + 0.5))
G.gap('baumwachstum-schnellste-zunahme', 'ms_baumwachstum-c', 'Baumwachstum', 2, 3, TAGS + ['wendestelle', 'graph'], V, 33, 'Baumwachstum', C2,
      f'''Die nachstehende Abbildung zeigt den Graphen der Wachstumsfunktion $u$, die den Umfang eines Baumes beschreibt ($t$ in Jahren, $u(t)$ in Metern).

{GAPTXT}

Der Umfang hat ungefähr zum Zeitpunkt $t_0 =$ **(1)** am schnellsten zugenommen; rechnerisch kann man $t_0$ mit der Gleichung **(2)** ermitteln.''',
      'Am schnellsten nimmt der Umfang dort zu, wo der Graph am steilsten ist – an der Wendestelle.',
      'Die steilste Stelle ist die Wendestelle; dort gilt $u\'\'(t_0) = 0$.',
      figs=funcfig('S-förmig steigender Graph des Baumumfangs von 0 bis 110 Jahren.', [('fx', 'u')], ('0', '110'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Pelletsheizung c) (1 aus 4)
V = []
for K, cc, k in grid([147130, 150000, 140000, 160000], [31, 25, 40, 35, 28], [0.28, 0.25, 0.3, 0.32, 0.27], n=300):
    t0 = LN(cc) / k
    if not 6 <= t0 <= 19:
        continue
    yr = 1997 + int(t0)
    addmc(V, [f'im Jahr ${yr}$', f'im Jahr ${1997 + int(t0 / 2)}$', 'im Jahr $2019$', f'im Jahr ${1997 + int(LN(2 * cc) / k)}$'], K=num(K), cc=cc, k=dm(k))
G.mc('pelletsheizung-groesste-aenderungsrate', 'ms_pelletsheizung-c', 'Pelletsheizung', 2, 4, TAGS + ['logistisches-wachstum', 'wendestelle'], V, 33, 'Pelletsheizung', C1,
     '''Die Anzahl der Pelletsheizungen in Österreich kann von 1997 bis 2019 modellhaft beschrieben werden durch

$A(t) = \\frac{[[o.K]]}{1 + [[o.cc]] \\cdot e^{-[[o.k]] \\cdot t}}$ ($t$ … Zeit seit Beginn des Jahres 1997 in Jahren, $A(t)$ … Anzahl in 1000 Stück).

Kreuzen Sie das Jahr an, in dem die momentane Änderungsrate der Anzahl am größten war.''',
     'Die momentane Änderungsrate ist an der Wendestelle maximal. Bei dieser logistischen Funktion liegt sie bei $t = \\frac{\\ln([[o.cc]])}{[[o.k]]}$.',
     'Wendestelle $t = \\frac{\\ln([[o.cc]])}{[[o.k]]}$; dieser Zeitpunkt liegt [[o.A]].', calc=True)

# ---------------------------------------------------------------- W-LAN b) (die NICHT zutreffende Aussage)
V = []
for x1, y1, x2, y2 in grid([5, 4, 6, 10], [500, 400, 600, 800], [50, 40, 60, 45], [10, 8, 20, 15], n=300):
    a = (y2 / y1) ** (1 / (x2 - x1))
    c = y1 / a ** x1
    V.append({'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2,
              'R1': 'Wird der Änderungsfaktor $a$ in der Form $e^k$ geschrieben, so ist $k$ positiv.',
              'R2': f'Für den Änderungsfaktor gilt $a \\approx {r(1 / a, 4)}$.',
              'R3': 'Die Funktionswerte der 1. Ableitung von $d$ sind positiv.',
              'F1': 'Die Funktionswerte der 1. Ableitung von $d$ sind negativ.',
              'F2': 'Die $x$-Achse ist eine Asymptote des Graphen von $d$.',
              'F3': 'Die Funktion $d$ hat an der Stelle $x = 0$ den Funktionswert $c$.',
              'F4': 'Die Funktionswerte der 2. Ableitung von $d$ sind positiv.',
              'F5': f'Für die Parameter gilt $a \\approx {r(a, 4)}$ und $c \\approx {r(c, 1)}$.'})
G.mc2('wlan-exponentialfunktion-nicht-zutreffend', 'ms_wlan-b', 'W-LAN', 2, 4, TAGS + ['exponentialfunktion', 'ableitung'], V, 34, 'W-LAN', C2,
      '''Die Datenübertragungsrate in Abhängigkeit von der Entfernung von einem Access-Point wird durch die Exponentialfunktion $d(x) = c \\cdot a^x$ modelliert ($x$ … Entfernung in m, $d(x)$ … Datenübertragungsrate in Mbit/s). Gemessen wurden $d([[o.x1]]) = [[o.y1]]$ und $d([[o.x2]]) = [[o.y2]]$.

Kreuzen Sie die auf diese Funktion $d$ **nicht** zutreffende Aussage an.''',
      'Berechnen Sie $a$ aus $a^{[[o.x2]] - [[o.x1]]} = \\frac{[[o.y2]]}{[[o.y1]]}$. Die Datenrate nimmt ab – was folgt daraus für $a$, $d\'$ und $d\'\'$?',
      '$0 < a < 1$: $d$ ist fallend ($d\' < 0$) und positiv gekrümmt ($d\'\' > 0$), $k = \\ln(a) < 0$. Nicht zutreffend ist daher die angekreuzte Aussage.', nR=3, nF=5, select=1, calc=True)

# ---------------------------------------------------------------- Fressverhalten von Furchenwalen c) (1 aus 5)
V = []
for W, k, m in grid([60, 70, 80, 65, 75], [1.6, 2, 2.2, 1.8, 2.5], [2.5, 3, 3.5, 2.8], n=300):
    mx = W * k / 4
    V.append({'A': f'glockenförmig mit Maximum bei $t \\approx {r(m, 1)}$ s von rund ${r(mx, 0)}$ m³/s, danach gegen $0$ fallend',
              'B': f'glockenförmig mit Maximum bei $t \\approx {r(m, 1)}$ s von rund ${r(W, 0)}$ m³/s, danach gegen $0$ fallend',
              'C': f'S-förmig steigend bis rund ${r(W, 0)}$ m³/s',
              'D': f'von rund ${r(mx, 0)}$ m³/s an streng monoton fallend gegen $0$',
              'E': f'negativ mit Minimum bei $t \\approx {r(m, 1)}$ s von rund ${r(-mx, 0)}$ m³/s',
              'fx': f'\\frac{{{W}}}{{1+e^{{-{e(k)}(x-{e(m)})}}}}', 'ym': W + 10})
G.mc('furchenwale-wasservolumen-ableitung', 'ms_furchenwale-c', 'Fressverhalten von Furchenwalen', 2, 3, TAGS + ['ableitungsfunktion', 'graph'], V, 35, 'Fressverhalten von Furchenwalen', C2,
     '''Die Funktion $w$ beschreibt näherungsweise das gesamte Wasservolumen, das ein Furchenwal während eines Beutestoßes aufnimmt ($t$ … Zeit seit Beginn der Wasseraufnahme in s, $w(t)$ … aufgenommenes Wasservolumen in m³, siehe Abbildung).

Kreuzen Sie die zutreffende Beschreibung des Graphen der Ableitungsfunktion $w\'$ im Intervall $[0;\\ 6]$ an.''',
     '$w\'$ gibt an, wie schnell Wasser aufgenommen wird. Wo ist $w$ am steilsten, wo flach?',
     '$w$ steigt, am steilsten an der Wendestelle, und wird dann flach. Daher: [[o.A]].', keys='ABCDE',
     figs=funcfig('S-förmig steigender Graph des aufgenommenen Wasservolumens von 0 bis 6 Sekunden.', [('fx', 'w')], ('0', '6'), ('0', 'o.ym')), calc=True)
