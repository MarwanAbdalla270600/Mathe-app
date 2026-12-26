"""Mathago logarithmische Skalierung, Logarithmusgesetze und Vektoren (BHS Teil B, HTL/BAFEP):
B_371, B_325, B_113, B_112, B_370, B_375, B_244, B_246, B_345, B_347, B_051."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

C_LOG = ['B-HTL 3.4']
C_VEK = ['B-HTL 2.3', 'B-BAFEP 2.1']
lg = math.log10


def big(x):
    return f'{int(x):,}'.replace(',', '\\,')


def pm(*xs):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(dm(x) if isinstance(x, float) else str(x) for x in xs) + ' \\end{pmatrix}'


def sq(x):
    return f'({x})^2' if x < 0 else f'{x}^2'


def vm(*xs):
    return f'${pm(*xs)}$'


def P(*xs):
    return '(' + ' \\mid '.join(dm(x) if isinstance(x, float) else str(x) for x in xs) + ')'


# ================================================================ Logarithmische Skalierung
G = Gen('Logarithmische_Skalierung', fmt='BHS_TEIL_B', grade=12, seed=12501)
R = G.R

EV = [('Photosynthese', 2400), ('Fischen', 500), ('Landpflanzen', 470), ('Dinosauriern', 230),
      ('Vögeln', 150), ('Blütenpflanzen', 130), ('Pferden', 55)]
V = []
for (ev, T), c, dd in G.grid(EV, [2, 1.5, 2.5, 3], [0.2, 0.4, 0.6, 0.8, 1.0], n=200):
    L = 7 * c
    x = T * 1000  # Jahrtausende
    pos = c * lg(x)
    g1 = [f'${r(pos, 1)}$ cm', f'${r(L - pos, 1)}$ cm', f'${r(c * lg(T), 1)}$ cm']
    d = round(c * 4 + c * dd * 1.5, 1)
    yrs = 10 ** (d / c) / 1000
    g2 = [f'$\\approx {r(yrs, 1)}$ Mio. Jahren', f'$\\approx {r(yrs * 10, 1)}$ Mio. Jahren', f'$\\approx {r(yrs / 10, 1)}$ Mio. Jahren']
    if abs(pos - (L - pos)) < 0.5:
        continue
    addgap(V, g1, g2, ev=ev, T=big(T), c=dm(c), L=dm(L), d=dm(d))
G.gap('erdgeschichte-logarithmische-zeitachse', 'B_371', 'Ammoniten', 2, 4, ['logarithmische-skala', 'logarithmus'], V, 3, 'Ammoniten', C_LOG,
      f'''Wichtige erdgeschichtliche Entwicklungen werden auf einer logarithmisch skalierten Zeitachse dargestellt. Die Achse reicht von $10^7$ Jahrtausenden vor heute (Entstehung der Erde, linkes Ende) bis $10^0 = 1$ Jahrtausend vor heute (rechtes Ende) und ist $[[o.L]]$ cm lang. Jede Zehnerpotenz nimmt also $[[o.c]]$ cm ein.

Das erstmalige Auftreten von [[o.ev]] wird auf die Zeit vor $[[o.T]]$ Millionen Jahren geschätzt. Eine andere Markierung liegt $[[o.d]]$ cm vom rechten Ende ($10^0$) entfernt.

{GAPTXT}

Die Markierung für das erstmalige Auftreten von [[o.ev]] liegt **(1)** vom rechten Ende entfernt; die andere Markierung entspricht einem Ereignis vor **(2)**.''',
      'Zuerst in Jahrtausende umrechnen. Abstand vom rechten Ende $= [[o.c]]\\,\\text{cm} \\cdot \\lg(\\text{Jahrtausende})$.',
      '(1) $[[o.T]]$ Mio. Jahre $= [[o.T]] \\cdot 10^3$ Jahrtausende, $[[o.c]] \\cdot \\lg([[o.T]] \\cdot 10^3)$: [[o.g1a]]; (2) $10^{[[o.d]] / [[o.c]]}$ Jahrtausende: [[o.g2a]]')

V = []
for k, y2 in G.grid([35, 40, 45, 50, 55, 60], [-3, -2, -1, 0, 1, 2, 3], n=60):
    y1 = y2 - k // 5
    d = y2 - 0.6 * k
    d = int(d) if float(d).is_integer() else d
    mk = lambda s: f'$\\lambda = {s}$'
    addmc(V, [mk(f'10^{{{dm(d)}}} \\cdot s^{{{k}}}'), mk(f'10^{{{k}}} \\cdot s^{{{dm(d)}}}'), mk(f'10^{{{k} \\cdot s {dm(d)}}}'),
              mk(f'{k} \\cdot s + 10^{{{dm(d)}}}')], k=k, y1=y1, y2=y2)
G.mc('alpha-zerfall-doppeltlogarithmisch', 'B_325', 'Radioaktive Strahlung', 3, 4, ['logarithmische-skala', 'potenzfunktion'], V, 4, 'Radioaktive Strahlung', C_LOG + ['A2 2.3'],
     '''Beim α-Zerfall hängt die Reichweite $s$ eines Teilchens mit der Zerfallskonstanten $\\lambda$ zusammen. In einem doppeltlogarithmischen Diagramm ($\\lg(s)$ auf der waagrechten, $\\lg(\\lambda)$ auf der senkrechten Achse) liegen die Messpunkte auf einer Geraden durch die Punkte $(0{,}4 \\mid [[o.y1]])$ und $(0{,}6 \\mid [[o.y2]])$.

Kreuzen Sie die Formel an, mit der $\\lambda$ aus $s$ berechnet werden kann und in der kein Logarithmus vorkommt.''',
     'Gerade: $\\lg(\\lambda) = k \\cdot \\lg(s) + d$. Dann $\\lambda = 10^{k \\cdot \\lg(s) + d} = 10^d \\cdot s^k$.',
     'Steigung $k = \\frac{[[o.y2]] - ([[o.y1]])}{0{,}2} = [[o.k]]$, Achsenabschnitt $d = [[o.y2]] - [[o.k]] \\cdot 0{,}6$. Richtig: [[o.A]]')

V = []
for F0, kt, T in G.grid([4.6, 4.8, 5.0, 5.2], [0.058, 0.060, 0.062, 0.064, 0.066], [15, 20, 25], n=60):
    FT = round(F0 * math.exp(kt * T), 1)
    k = math.log(FT / F0) / T
    g1 = [f'$k \\approx {r(k, 4)}$', f'$k \\approx {r(math.log(FT) / T, 4)}$', f'$k \\approx {r((FT - F0) / (F0 * T), 4)}$']
    g2 = [f'eine Gerade mit der Steigung $k \\cdot \\lg(\\mathrm{{e}}) \\approx {r(k * lg(math.e), 4)}$',
          f'eine Gerade mit der Steigung $\\mathrm{{e}}^k \\approx {r(math.exp(k), 4)}$',
          'eine nach oben gekrümmte Kurve, weil $F$ exponentiell wächst']
    addgap(V, g1, g2, F0=dm(F0), FT=dm(FT), T=T)
G.gap('luftfeuchtigkeit-exponentialmodell-logachse', 'B_113', 'Luftfeuchtigkeit', 2, 4, ['logarithmische-skala', 'exponentialfunktion'], V, 5, 'Luftfeuchtigkeit', C_LOG + ['A3 3.5'],
      f'''Die maximale (absolute) Luftfeuchtigkeit bei $100\\,\\%$ relativer Luftfeuchtigkeit wird durch $F(\\vartheta) = F_0 \\cdot \\mathrm{{e}}^{{k \\cdot \\vartheta}}$ angenähert ($\\vartheta$ … Temperatur in °C, $F(\\vartheta)$ … absolute Luftfeuchtigkeit in g/m³). Bei $0$ °C beträgt sie $[[o.F0]]$ g/m³, bei $[[o.T]]$ °C $[[o.FT]]$ g/m³.

{GAPTXT}

Für den Parameter gilt **(1)**; in einem Koordinatensystem mit dekadisch-logarithmischer Skalierung der senkrechten Achse ist der Graph von $F$ **(2)**.''',
      '$\\frac{F([[o.T]])}{F_0} = \\mathrm{e}^{k \\cdot [[o.T]]}$ mit dem natürlichen Logarithmus lösen. Für die Darstellung $\\lg(F(\\vartheta))$ berechnen.',
      '(1) $k = \\frac{\\ln([[o.FT]] / [[o.F0]])}{[[o.T]]}$: [[o.g1a]]; (2) $\\lg(F(\\vartheta)) = \\lg(F_0) + k \\cdot \\lg(\\mathrm{e}) \\cdot \\vartheta$ ist linear in $\\vartheta$: [[o.g2a]]')

V = []
for y1, Dl in G.grid([-1.2, -1.0, -0.8, -0.6, -0.4, -1.4], [1.4, 1.5, 1.6, 1.7, 1.8, 2.0, 1.9], n=60):
    a = round(1000 * Dl)
    b = round(y1 - 3 * Dl, 2)
    y2 = round(y1 + Dl, 2)
    g1 = [f'$\\lg(\\eta) = {a} \\cdot \\frac{{1}}{{T}} {dm(b)}$', f'$\\lg(\\eta) = {dm(Dl)} \\cdot \\frac{{1}}{{T}} {dm(b)}$', f'$\\lg(\\eta) = {a} \\cdot \\frac{{1}}{{T}} + {dm(y1)}$'.replace('+ -', '- ')]
    g2 = [f'$\\eta(T) = 10^{{{dm(b)}}} \\cdot 10^{{{a}/T}}$', f'$\\eta(T) = 10^{{{dm(b)}}} \\cdot 10^{{{a} \\cdot T}}$', f'$\\eta(T) = {dm(b)} \\cdot 10^{{{a}/T}}$']
    addgap(V, g1, g2, y1=dm(y1), y2=dm(y2))
G.gap('viskositaet-ethanol-arrhenius-gerade', 'B_112', 'Viskositäten von Flüssigkeiten', 3, 5, ['logarithmische-skala', 'exponentialfunktion'], V, 7, 'Viskositäten von Flüssigkeiten', C_LOG + ['A3 3.2'],
      f'''Die Viskosität $\\eta$ einer Flüssigkeit hängt von der Temperatur $T$ (in K, $T > 0$) ab. Trägt man $\\lg(\\eta)$ über $\\frac{{1}}{{T}}$ auf, erhält man eine Gerade. Sie verläuft durch die Punkte $(0{{,}}003 \\mid [[o.y1]])$ und $(0{{,}}004 \\mid [[o.y2]])$.

{GAPTXT}

Die Gleichung der Geraden lautet **(1)**; die zugehörige Exponentialfunktion ist **(2)**.''',
      'Steigung $= \\frac{\\Delta \\lg(\\eta)}{\\Delta \\frac{1}{T}}$ mit $\\Delta \\frac{1}{T} = 0{,}001$. Danach beide Seiten als Hochzahl von $10$ schreiben.',
      '(1) [[o.g1a]]; (2) $\\eta = 10^{\\lg(\\eta)}$ und $10^{u + v} = 10^u \\cdot 10^v$: [[o.g2a]]')

V = []
for y0, t1, y1, Y in G.grid([5, 6, 8, 10], [25, 30], [100000, 200000, 300000], [2000, 3000, 5000, 10000], n=96):
    lam = math.log(y1 / y0) / t1
    t = math.log(Y / y0) / lam
    g1 = [f'$\\lambda \\approx {r(lam, 4)}$', f'$\\lambda \\approx {r(lg(y1 / y0) / t1, 4)}$', f'$\\lambda \\approx {r(math.log(y1) / t1, 4)}$']
    g2 = [f'$\\approx {r(t, 1)}$ Jahren', f'$\\approx {r(math.log(Y) / lam, 1)}$ Jahren', f'$\\approx {r(lg(Y / y0) / lam, 1)}$ Jahren']
    addgap(V, g1, g2, y0=y0, t1=t1, y1=big(y1), Y=big(Y), Yt=big(Y * 1000))
G.gap('moore-transistoren-logachse', 'B_370', 'Computer', 2, 4, ['logarithmische-skala', 'exponentialfunktion'], V, 7, 'Computer', C_LOG + ['A3 3.5'],
      f'''Die Anzahl der Transistoren pro Chip wird in einem Diagramm mit logarithmisch skalierter senkrechter Achse über der Zeit $t$ (in Jahren ab 1974) dargestellt; der Graph ist eine Gerade. Abgelesen werden: $y(0) = [[o.y0]]$ und $y([[o.t1]]) = [[o.y1]]$ ($y$ … Anzahl der Transistoren in $1\\,000$ Stück pro Chip).

Es gilt $y(t) = y_0 \\cdot \\mathrm{{e}}^{{\\lambda \\cdot t}}$.

{GAPTXT}

Für den Parameter gilt **(1)**; die Anzahl der Transistoren pro Chip erreicht nach diesem Modell erstmals $[[o.Yt]]$ nach **(2)**.''',
      '$y_0 = [[o.y0]]$; $\\frac{y([[o.t1]])}{y_0} = \\mathrm{e}^{\\lambda \\cdot [[o.t1]]}$ logarithmieren. Achtung: $[[o.Yt]]$ Transistoren sind $[[o.Y]]$ Tausend.',
      '(1) $\\lambda = \\frac{\\ln([[o.y1]] / [[o.y0]])}{[[o.t1]]}$: [[o.g1a]]; (2) $t = \\frac{\\ln([[o.Y]] / [[o.y0]])}{\\lambda}$: [[o.g2a]]')

# ================================================================ Logarithmusgesetze (Teil-A-Kompetenz)
GL = Gen('Logarithmusgesetze', fmt='BHS_TEIL_A', grade=11, seed=12502)
MF = [(2, 'verdoppelt'), (3, 'verdreifacht'), (4, 'vervierfacht'), (0.5, 'halbiert'), (5, 'verfünffacht'), (10, 'verzehnfacht')]
V = []
for (m, mt), (f, ft) in GL.grid(MF, MF, n=36):
    if m == f:
        continue
    fr = lambda q: (f'$\\frac{{1}}{{{dm(round(1 / q, 6))}}}$' if q < 1 else f'${dm(round(q, 6))}$')
    g1 = [fr(1 / m ** 2), fr(1 / m), fr(m ** 2)]
    dg = 10 * lg(f)
    s = lambda x: ('um rund $' + r(abs(x), 1) + '$ dB ' + ('zu' if x > 0 else 'ab'))
    g2 = [s(dg), s(lg(f)), s(10 * (f - 1))]
    addgap(V, g1, g2, mt=mt, ft=ft)
GL.gap('richtfunk-antennengewinn-dezibel', 'B_375', 'Richtfunk', 2, 3, ['logarithmusgesetze', 'logarithmus'], V, 5, 'Richtfunk', ['A2 2.3', 'A2 2.6'],
       f'''Der Antennengewinn-Faktor $G$ einer Antenne ist $G = \\frac{{4 \\cdot \\pi}}{{\\lambda^2}} \\cdot A \\cdot \\eta$ ($\\lambda$ … Wellenlänge, $A$ … Antennenfläche, $\\eta$ … dimensionsloser Parameter). Für den Antennengewinn $g$ in Dezibel gilt $G = 10^{{\\frac{{g}}{{10}}}}$, also $g = 10 \\cdot \\lg(G)$.

{GAPTXT}

Wird $\\lambda$ [[o.mt]] (alles andere bleibt gleich), ändert sich $G$ um den Faktor **(1)**; wird $G$ [[o.ft]], nimmt $g$ **(2)**.''',
       '$\\lambda$ steht quadratisch im Nenner. Für $g$: $\\lg(q \\cdot G) = \\lg(q) + \\lg(G)$.',
       '(1) $\\lambda \\to q \\cdot \\lambda$ bewirkt $G \\to \\frac{1}{q^2} \\cdot G$: [[o.g1a]]; (2) $10 \\cdot \\lg(q \\cdot G) = 10 \\cdot \\lg(q) + g$: [[o.g2a]]', calc=True)

# ================================================================ Vektoren in R2 / R3
GV = Gen('Vektoren_R2', fmt='BHS_TEIL_B', grade=10, seed=12503)
R = GV.R

V = []
for ax, ay, bx, by in GV.grid(range(-5, 1), range(1, 5), range(-4, 3), range(-3, 2), n=200):
    dx, dy = bx - ax, by - ay
    if dx == 0 or dy == 0 or abs(dx) == abs(dy):
        continue
    L = math.hypot(dx, dy)
    g1 = [vm(dx, dy), vm(-dx, -dy), vm(ax + bx, ay + by)]
    g2 = [f'$\\approx {r(L, 2)}$ km', f'${abs(dx) + abs(dy)}$ km', f'${dx * dx + dy * dy}$ km']
    addgap(V, g1, g2, A0=P(ax, ay), B0=P(bx, by))
GV.gap('geocaching-vektor-ab-laenge', 'B_244', 'Geocaching', 1, 3, ['vektoren', 'vektor-laenge'], V, 14, 'Geocaching', C_VEK,
       f'''Entlang eines Rundwanderweges sind Caches versteckt. Der Ausgangspunkt ist $A = [[o.A0]]$, das erste Versteck liegt bei $B = [[o.B0]]$ (Einheit: 1 km).

{GAPTXT}

Der Vektor vom Ausgangspunkt zum 1. Cache ist $\\overrightarrow{{AB}} =$ **(1)**; seine Länge beträgt **(2)**.''',
       '„Spitze minus Schaft“: $\\overrightarrow{AB} = B - A$. Länge mit dem Satz des Pythagoras.',
       '(1) $B - A$: [[o.g1a]]; (2) $\\sqrt{x^2 + y^2}$ mit den Komponenten von $\\overrightarrow{AB}$: [[o.g2a]]', calc=True)

PYT = [(3, 4), (4, 3), (-3, 4), (3, -4), (-4, -3), (6, 8), (-8, 6), (5, 12), (-12, 5), (8, -6), (1, 2), (2, -1), (-2, 3)]
V = []
for (vx, vy), sc, (ux, uy) in GV.grid(PYT, [8, 10, 12, 15], PYT, n=200):
    Lv = math.hypot(vx, vy)
    Lu = math.hypot(ux, uy)
    g1 = [f'${r(Lv * sc, 2)}$ km', f'${r(Lv, 2)}$ km', f'${r((abs(vx) + abs(vy)) * sc, 2)}$ km']
    if Lu.is_integer():
        e0 = vm(round(ux / Lu, 2), round(uy / Lu, 2))
        e2 = vm(round(ux / Lu ** 2, 3), round(uy / Lu ** 2, 3))
    else:
        n2 = int(Lu * Lu)
        e0 = f'$\\frac{{1}}{{\\sqrt{{{n2}}}}} \\cdot {pm(ux, uy)}$'
        e2 = f'$\\frac{{1}}{{{n2}}} \\cdot {pm(ux, uy)}$'
    g2 = [e0, vm(ux, uy), e2]
    addgap(V, g1, g2, vx=vx, vy=vy, sc=sc, ux=ux, uy=uy)
GV.gap('hubschrauber-fluglaenge-einheitsvektor', 'B_246', 'Rettungshubschrauber', 2, 3, ['vektoren', 'einheitsvektor', 'vektor-laenge'], V, 15, 'Rettungshubschrauber', C_VEK,
       f'''Krankenhäuser mit Hubschrauberlandeplatz sind in einem Koordinatensystem eingezeichnet; eine Einheit entspricht $[[o.sc]]$ km. Der Vektor $\\begin{{pmatrix}} [[o.vx]] \\\\ [[o.vy]] \\end{{pmatrix}}$ beschreibt einen Hubschrauberflug zwischen zwei Krankenhäusern. Ein anderer Flug führt in Richtung des Vektors $\\vec u = \\begin{{pmatrix}} [[o.ux]] \\\\ [[o.uy]] \\end{{pmatrix}}$.

{GAPTXT}

Der erste Flug ist **(1)** lang; der Einheitsvektor in Richtung des zweiten Fluges ist $\\vec u_0 =$ **(2)**.''',
       'Länge $= \\sqrt{v_x^2 + v_y^2}$ Einheiten, dann mit dem Maßstab multiplizieren. Einheitsvektor: $\\vec u$ durch seine Länge dividieren.',
       '(1) [[o.g1a]]; (2) $\\vec u_0 = \\frac{1}{|\\vec u|} \\cdot \\vec u$: [[o.g2a]]', calc=True)

V = []
for (sx, sy), v1, v2, v3 in GV.grid([(7, -3), (6, -4), (8, -2), (5, -3), (7, -5)], [(-3.5, -2), (-3, -2), (-4, -1)], [(-5, 1), (-4, 2), (-5, 2)], [(-1, 4), (-2, 3), (0, 4)], n=200):
    ex, ey = sx + v1[0] + v2[0] + v3[0], sy + v1[1] + v2[1] + v3[1]
    w1 = (sx - v1[0] - v2[0] - v3[0], sy - v1[1] - v2[1] - v3[1])
    w2 = (sx + v1[0] + v2[0], sy + v1[1] + v2[1])
    w3 = (v1[0] + v2[0] + v3[0], v1[1] + v2[1] + v3[1])
    f = lambda p: f'${P(*[float(x) if not float(x).is_integer() else int(x) for x in p])}$'
    addmc(V, [f((ex, ey)), f(w1), f(w2), f(w3)], S0=P(sx, sy), v1=pm(*v1), v2=pm(*v2), v3=pm(*v3))
GV.mc('hubschrauber-flug-drei-vektoren', 'B_246', 'Rettungshubschrauber', 1, 2, ['vektoren', 'vektoraddition'], V, 15, 'Rettungshubschrauber', C_VEK,
      '''Ein anderer Hubschrauber startet beim Krankenhaus im Punkt $S = [[o.S0]]$. Sein Flug wird nacheinander durch die Vektoren $[[o.v1]]$, dann $[[o.v2]]$ und schließlich $[[o.v3]]$ beschrieben.

Kreuzen Sie den Endpunkt des Fluges an.''',
      'Die drei Vektoren nacheinander an den Startpunkt anhängen, also zu $S$ addieren.',
      'Endpunkt $= S + \\vec v_1 + \\vec v_2 + \\vec v_3$: [[o.A]]', calc=False)
merge('BHS_TEIL_B', ['hubschrauber-fluglaenge-einheitsvektor', 'hubschrauber-flug-drei-vektoren'])

V = []
for ax, ay, (sx, sy) in GV.grid(range(1, 5), range(2, 6), [(2, -1), (3, -2), (1, -3), (4, -1), (2, -3)], n=60):
    bx, by = ax + sx, ay + sy
    addmc(V, [f'$B = {P(bx, by)}$', f'$B = {P(ax - sx, ay - sy)}$', f'$B = {P(ax + sx, ay - sy)}$', f'$B = {P(ax - sx, ay + sy)}$'],
          A0=P(ax, ay))
GV.mc('roboter-verschiebung-vorzeichen', 'B_345', 'Roboter', 1, 2, ['vektoren', 'verschiebung'], V, 23, 'Roboter', C_VEK,
      '''Roboterbewegungen werden mithilfe der Vektorrechnung modelliert. Anweisung: „Der Punkt $A = [[o.A0]]$ wird um einen Vektor $\\vec s$ mit den Komponenten $s_x > 0$ und $s_y < 0$ in den Punkt $B$ verschoben.“

Kreuzen Sie denjenigen Punkt an, der als $B$ infrage kommt.''',
      '$B = A + \\vec s$: $B$ liegt rechts von $A$ (größere $x$-Koordinate) und unterhalb von $A$ (kleinere $y$-Koordinate).',
      'Nur [[o.A]] hat eine größere $x$- und eine kleinere $y$-Koordinate als $A$.', calc=False)

V = []
for ax, ay, k in GV.grid([-5, -4, -3, -2, 2, 3, 4, 5, 6], [-5, -3, -2, 1, 2, 3, 4, 7], [2, 3, -2], n=200):
    if abs(ax) == abs(ay):
        continue
    true = [vm(-ay, ax), vm(ay, -ax), vm(-k * ay, k * ax)]
    false = [vm(ay, ax), vm(-ax, ay), vm(ax, -ay), vm(-ay, -ax), vm(k * ax, k * ay)]
    add2(V, R, true, false, ax=ax, ay=ay)
GV.mc2('normalvektor-skalarprodukt-null', 'B_345', 'Roboter', 1, 2, ['vektoren', 'normalvektor', 'skalarprodukt'], V, 23, 'Roboter', C_VEK,
       '''Für einen Vektor $\\vec a = \\begin{pmatrix} a_x \\\\ a_y \\end{pmatrix}$ ist $\\vec n = \\begin{pmatrix} -a_y \\\\ a_x \\end{pmatrix}$ ein Normalvektor, weil $\\vec a \\cdot \\vec n = 0$ ist. Gegeben ist $\\vec a = \\begin{pmatrix} [[o.ax]] \\\\ [[o.ay]] \\end{pmatrix}$.

Kreuzen Sie die beiden Vektoren an, die normal auf $\\vec a$ stehen.''',
       'Zwei Vektoren stehen normal aufeinander, wenn ihr Skalarprodukt $0$ ist: $a_x \\cdot n_x + a_y \\cdot n_y = 0$.',
       'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, calc=False)
merge('BHS_TEIL_B', ['roboter-verschiebung-vorzeichen', 'normalvektor-skalarprodukt-null'])

V = []
for (ax, ay), (dx, dy) in GV.grid([(50, -100), (40, -80), (60, -120), (20, -60), (80, -40)], [(200, -150), (160, -120), (240, 100), (120, 160), (100, -240), (-160, 120), (180, 80)], n=40):
    bx, by = ax + dx, ay + dy
    hx, hy = -dy / 2, dx / 2
    if not (float(hx).is_integer() and float(hy).is_integer()):
        continue
    hx, hy = int(hx), int(hy)
    q = lambda p: f'$C = {P(*p)}$'
    addmc(V, [q((bx + hx, by + hy)), q((bx + dx // 2, by + dy // 2)), q((bx - dy, by + dx)), q((ax + hx, ay + hy))], A0=P(ax, ay), B0=P(bx, by))
GV.mc('vektorgrafik-rechteck-eckpunkt-c', 'B_347', 'Vektorgrafiken', 2, 3, ['vektoren', 'normalvektor'], V, 24, 'Vektorgrafiken', C_VEK,
      '''Rechtecke werden in einer Vektorgrafik durch ihre Eckpunkte festgelegt. Für ein Rechteck $ABCD$ gilt:

- $A = [[o.A0]]$ und $B = [[o.B0]]$ sind benachbarte Eckpunkte.
- Die Seite $BC$ ist halb so lang wie die Seite $AB$.

Kreuzen Sie denjenigen Punkt an, der als Eckpunkt $C$ eines solchen Rechtecks infrage kommt.''',
      '$\\overrightarrow{BC}$ steht normal auf $\\overrightarrow{AB}$ und ist halb so lang: $C = B + \\frac{1}{2} \\cdot \\vec n$ mit $\\vec n$ normal auf $\\overrightarrow{AB}$.',
      '$\\overrightarrow{AB}$ um $90°$ drehen, halbieren und an $B$ anhängen: [[o.A]]', calc=True)

V = []
for (ux, uy), al in GV.grid([(150, 0), (120, 0), (100, 50), (160, -40), (140, 30), (90, -60)], [20, 25, 30, 35, 40, 45, 50], n=60):
    a = math.radians(al)
    vx, vy = round(ux * math.cos(a) - uy * math.sin(a)), round(ux * math.sin(a) + uy * math.cos(a))
    true = math.degrees(math.acos((ux * vx + uy * vy) / (math.hypot(ux, uy) * math.hypot(vx, vy))))
    opts = [true, 90 - true, 2 * true, true / 2]
    if min(abs(x - y) for i, x in enumerate(opts) for y in opts[i + 1:]) < 4:
        continue
    addmc(V, [f'$\\alpha \\approx {r(x, 1)}°$' for x in opts], Ex=100, Ey=-150, Hx=100 + ux, Hy=-150 + uy, H1x=100 + vx, H1y=-150 + vy)
GV.mc('vektorgrafik-drehwinkel-skalarprodukt', 'B_347', 'Vektorgrafiken', 2, 3, ['vektoren', 'winkel', 'skalarprodukt'], V, 24, 'Vektorgrafiken', C_VEK,
      '''Ein Vorteil von Vektorgrafiken ist, dass Drehungen ohne Qualitätsverlust möglich sind. Ein Rechteck $EFGH$ wird um den Eckpunkt $E = (100 \\mid -150)$ gegen den Uhrzeigersinn gedreht. Dabei geht $H = ([[o.Hx]] \\mid [[o.Hy]])$ in $H_1 = ([[o.H1x]] \\mid [[o.H1y]])$ über.

Kreuzen Sie den Drehwinkel $\\alpha$ an.''',
      'Drehwinkel $=$ Winkel zwischen $\\overrightarrow{EH}$ und $\\overrightarrow{EH_1}$: $\\cos(\\alpha) = \\frac{\\overrightarrow{EH} \\cdot \\overrightarrow{EH_1}}{|\\overrightarrow{EH}| \\cdot |\\overrightarrow{EH_1}|}$.',
      'Mit der Winkelformel für Vektoren ergibt sich [[o.A]]', calc=True)
merge('BHS_TEIL_B', ['vektorgrafik-rechteck-eckpunkt-c', 'vektorgrafik-drehwinkel-skalarprodukt'])

G3 = Gen('Vektoren_R3', fmt='BHS_TEIL_B', grade=11, seed=12504)
V = []
for px, py, pz, t1 in G3.grid([7, 5, 6, 8, -4, 9], [-4, 3, -6, 2, 5], [8, 6, -3, 4, 10], [3, 2, 4], n=120):
    L = math.sqrt(px * px + py * py + pz * pz)
    ms = L * 10 / t1
    opts = [ms * 3.6, ms, L * 10 * 3.6, L * 3.6 / t1]
    if min(abs(x - y) / max(x, y) for i, x in enumerate(opts) for y in opts[i + 1:]) < 0.15:
        continue
    addmc(V, [f'$\\approx {r(x, 1)}$ km/h' for x in opts], Pp=P(px, py, pz), t1=t1)
G3.mc('flugrouten-geschwindigkeit-kmh', 'B_051', 'Flugrouten', 2, 3, ['vektoren', 'geschwindigkeit', 'vektor-laenge'], V, 17, 'Flugrouten', ['B-HTL 2.3'],
      '''Ein Flugzeug fliegt mit konstanter Geschwindigkeit auf geradlinigem Kurs. Zum Zeitpunkt $t_0 = 0$ s befindet es sich im Ursprung, zum Zeitpunkt $t_1 = [[o.t1]]$ s im Punkt $P = [[o.Pp]]$. Eine Koordinateneinheit entspricht $10$ m.

Kreuzen Sie die Geschwindigkeit des Flugzeugs an.''',
      'Weg $= |\\overrightarrow{OP}|$ Einheiten $\\cdot 10$ m; Geschwindigkeit in m/s $=$ Weg $/$ Zeit; $1$ m/s $= 3{,}6$ km/h.',
      '$v = \\frac{10 \\cdot |\\overrightarrow{OP}|}{[[o.t1]]}$ m/s, mal $3{,}6$: [[o.A]]', calc=True)

V = []
for s, k in G3.grid([120, 150, 180, 200, 240, 300, 360], [0.5, -0.5, 0.25, -0.25, 0.8, -0.8, 0.75, -0.75], n=56):
    a, b = r(abs(k) * s, 1), r(s / abs(k), 1)
    same, opp = 'in dieselbe Richtung', 'in die entgegengesetzte Richtung'
    d1, d2 = (same, opp) if k > 0 else (opp, same)
    addmc(V, [f'mit ${a}$ km/h {d1}', f'mit ${a}$ km/h {d2}', f'mit ${b}$ km/h {d1}', f'mit ${b}$ km/h {d2}'], s=s, k=dm(k))
G3.mc('flugrouten-geschwindigkeitsvektor-skalar', 'B_051', 'Flugrouten', 1, 2, ['vektoren', 'geschwindigkeit', 'skalarmultiplikation'], V, 17, 'Flugrouten', ['B-HTL 2.3'],
      '''Ein anderes Flugzeug fliegt mit $[[o.s]]$ km/h; seine Bewegung wird durch den Geschwindigkeitsvektor $\\vec v$ modelliert. Der Vektor $\\vec v$ wird mit $k = [[o.k]]$ multipliziert.

Kreuzen Sie an, wie das Flugzeug nach diesem Modell dann fliegt.''',
      '$|k \\cdot \\vec v| = |k| \\cdot |\\vec v|$; ein negatives $k$ dreht die Richtung um.',
      'Betrag mal $|k|$, Richtung je nach Vorzeichen von $k$: [[o.A]]', calc=False)
merge('BHS_TEIL_B', ['flugrouten-geschwindigkeit-kmh', 'flugrouten-geschwindigkeitsvektor-skalar'])
