"""Mathago Trigonometrie / Vektoren / Wachstum (AHS Teil 1): 1_571, 1_536, 1_464, 1_368, 1_344, 1_715, 1_595, 1_346, 1_562, 1_576, 1_411."""
import sys, pathlib, itertools, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Trigonometrie_Rechtwinkeliges_Dreieck', fmt='AHS_TYP_1', area='ag', grade=10, seed=9701)
R = G.R
TAGS = ['trigonometrie', 'rechtwinkeliges-dreieck']
D = math.radians

# ---------------------------------------------------------------- 1_571 Sinkgeschwindigkeit (1 aus 4)
CTX = [('Ein Kleinflugzeug befindet sich im Landeanflug', 'Eigengeschwindigkeit'), ('Ein Paragleiter gleitet', 'Fluggeschwindigkeit'),
       ('Eine Drohne sinkt geradlinig', 'Geschwindigkeit'), ('Ein Segelflugzeug befindet sich im Gleitflug', 'Eigengeschwindigkeit')]
V = []
for (intro, vn), (al, vv), ask in G.grid(CTX, [('\\alpha', 'v'), ('\\varphi', 'v'), ('\\beta', 'u'), ('\\alpha', 'w')], range(2), n=60):
    q = ['den Höhenverlust $x$ (in m), den es', 'die horizontal zurückgelegte Strecke $x$ (in m), die es'][ask]
    f = [f'\\sin({al})', f'\\cos({al})'][ask]
    o = [f'\\cos({al})', f'\\sin({al})'][ask]
    addmc(V, [f'$x = {vv} \\cdot {f}$', f'$x = {vv} \\cdot {o}$', f'$x = {vv} \\cdot \\tan({al})$', f'$x = \\frac{{{vv}}}{{{f}}}$'], intro=intro, vn=vn, al=al, vv=vv, q=q)
G.mc('sinkgeschwindigkeit-formel', '1_571', 'Sinkgeschwindigkeit', 1, 2, TAGS + ['sinus', 'cosinus', 'formel'], V, 7, 'Sinkgeschwindigkeit', 'AG 4.1',
     '''[[o.intro]] mit einer Neigung von $[[o.al]]$ (in Grad) zur Horizontalen. Die [[o.vn]] beträgt $[[o.vv]]$ (in m/s), sie zeigt in Bewegungsrichtung.

Kreuzen Sie die Formel für [[o.q]] bei dieser Neigung und dieser Geschwindigkeit in einer Sekunde zurücklegt, an.''',
     'In einer Sekunde wird die Strecke $[[o.vv]]$ (Hypotenuse) zurückgelegt. Der Höhenverlust ist die Gegenkathete, die horizontale Strecke die Ankathete des Neigungswinkels.',
     'Richtig ist [[o.A]].')

# ---------------------------------------------------------------- 1_536 Rhombus (1 aus 4)
V = []
for ask, (a_, ang), pick in G.grid(['f_beta', 'e_beta', 'f_alpha', 'e_alpha'], [(4, 50), (4, 60), (5, 45), (4, 55)], range(5), n=80):
    name, wn = ask.split('_')
    wl = '\\beta' if wn == 'beta' else '\\alpha'
    # e = AC halbiert α, f = BD halbiert β; e = 2a cos(α/2) = 2a sin(β/2), f = 2a sin(α/2) = 2a cos(β/2)
    fn = {('f', 'beta'): 'cos', ('e', 'beta'): 'sin', ('f', 'alpha'): 'sin', ('e', 'alpha'): 'cos'}[(name, wn)]
    other = 'sin' if fn == 'cos' else 'cos'
    pool = [f'${name} = 2 \\cdot a \\cdot \\{other}\\left(\\frac{{{wl}}}{{2}}\\right)$', f'${name} = a \\cdot \\{fn}\\left(\\frac{{{wl}}}{{2}}\\right)$',
            f'${name} = 2 \\cdot a \\cdot \\{fn}({wl})$', f'${name} = \\frac{{2 \\cdot a}}{{\\{fn}\\left(\\frac{{{wl}}}{{2}}\\right)}}$', f'${name} = 2 \\cdot a \\cdot \\tan\\left(\\frac{{{wl}}}{{2}}\\right)$']
    w = list(list(itertools.combinations(pool, 3))[pick * 2 + R.randrange(2)])
    al = D(ang)
    Dx, Dy = a_ * math.cos(al), a_ * math.sin(al)
    addmc(V, [f'${name} = 2 \\cdot a \\cdot \\{fn}\\left(\\frac{{{wl}}}{{2}}\\right)$'] + w, name=name, wl=wl, gv='der Winkel $\\beta$' if wn == 'beta' else 'der Winkel $\\alpha$',
          bx=a_, dx=round(Dx, 3), dy=round(Dy, 3), cx=round(a_ + Dx, 3), mx=round((a_ + Dx) / 2, 3), my=round(Dy / 2, 3), xm=round(a_ + Dx + 0.6, 2), ym=round(Dy + 0.6, 2))
FIG = '''    figures:
      - kind: diagram
        xRange: [-0.6, { calc: 'o.xm' }]
        yRange: [-0.6, { calc: 'o.ym' }]
        elements:
          - { type: polygon, points: [[0, 0], [{ calc: 'o.bx' }, 0], [{ calc: 'o.cx' }, { calc: 'o.dy' }], [{ calc: 'o.dx' }, { calc: 'o.dy' }]] }
          - { type: segment, from: [0, 0], to: [{ calc: 'o.cx' }, { calc: 'o.dy' }], label: 'e', tone: 1 }
          - { type: segment, from: [{ calc: 'o.bx' }, 0], to: [{ calc: 'o.dx' }, { calc: 'o.dy' }], label: 'f', tone: 2 }
          - { type: point, at: [0, 0], label: 'A', pos: sw }
          - { type: point, at: [{ calc: 'o.bx' }, 0], label: 'B', pos: se }
          - { type: point, at: [{ calc: 'o.cx' }, { calc: 'o.dy' }], label: 'C', pos: ne }
          - { type: point, at: [{ calc: 'o.dx' }, { calc: 'o.dy' }], label: 'D', pos: nw }
          - { type: angle, at: [0, 0], from: [{ calc: 'o.bx' }, 0], to: [{ calc: 'o.dx' }, { calc: 'o.dy' }], label: '\\alpha' }
          - { type: angle, at: [{ calc: 'o.bx' }, 0], from: [{ calc: 'o.cx' }, { calc: 'o.dy' }], to: [0, 0], label: '\\beta' }
        description: 'Rhombus ABCD mit der Seite a, den Diagonalen e = AC und f = BD sowie den Winkeln α bei A und β bei B.'
'''
G.mc('rhombus-diagonale-formel', '1_536', 'Rhombus (Raute)', 2, 2, TAGS + ['rhombus', 'formel'], V, 7, 'Rhombus', 'AG 4.1',
     '''In einem Rhombus mit der Seite $a$ halbieren die Diagonalen $e = \\overline{AC}$ und $f = \\overline{BD}$ einander und stehen normal aufeinander. Die Diagonale $e$ halbiert den Winkel $\\alpha = \\sphericalangle DAB$ und die Diagonale $f$ halbiert den Winkel $\\beta = \\sphericalangle ABC$.

Gegeben sind die Seitenlänge $a$ und [[o.gv]]. Kreuzen Sie die Formel an, mit der $[[o.name]]$ berechnet werden kann.''',
     'Betrachten Sie das rechtwinkelige Teildreieck mit der Hypotenuse $a$, den Katheten $\\frac{e}{2}$ und $\\frac{f}{2}$ und dem halben Winkel.',
     'Im rechtwinkeligen Teildreieck ist $\\frac{[[o.name]]}{2}$ eine Kathete und $a$ die Hypotenuse: [[o.A]].', figs=FIG)

# ---------------------------------------------------------------- 1_464 Standseilbahn (1 aus 4)
CTX = [('Eine Standseilbahn mit konstanter Steigung', 'Wegstrecke', 'die Gleise der Bahn'), ('Ein Schrägaufzug mit konstanter Steigung', 'Fahrstrecke', 'die Fahrbahn'),
       ('Eine geradlinige Skipiste', 'Pistenlänge', 'die Piste'), ('Eine Rampe mit konstanter Steigung', 'Rampenlänge', 'die Rampe')]
V = []
for (what, sn, obj), s, ratio in G.grid(CTX, [198.5, 120, 350, 86, 240, 64.5], [0.487, 0.3, 0.25, 0.42, 0.18, 0.55], n=120):
    h = round(s * ratio, 1)
    cand = [math.degrees(math.asin(h / s)), math.degrees(math.atan(h / s)), math.degrees(math.acos(h / s)), math.degrees(math.atan(s / h))]
    addmc(V, [f'$\\alpha \\approx {r(c, 1)}°$' for c in cand], what=what, sn=sn, obj=obj, s=dm(s), h=dm(h), a=r(cand[0], 1))
G.mc('standseilbahn-neigungswinkel', '1_464', 'Standseilbahn', 1, 2, TAGS + ['arcussinus', 'steigungswinkel'], V, 9, 'Standseilbahn Salzburg', 'AG 4.1',
     '''[[o.what]] legt eine [[o.sn]] von $[[o.s]]$ m zurück und überwindet dabei einen Höhenunterschied von $[[o.h]]$ m.

Kreuzen Sie den Winkel $\\alpha$ an, unter dem [[o.obj]] gegen die Horizontale geneigt ist.''',
     'Die zurückgelegte Strecke ist die Hypotenuse, der Höhenunterschied die Gegenkathete von $\\alpha$.',
     '$\\sin(\\alpha) = \\frac{[[o.h]]}{[[o.s]]}$, also $\\alpha \\approx [[o.a]]°$.', calc=True)

# ---------------------------------------------------------------- 1_368 Steigungswinkel (1 aus 4)
V = []
for p, pick, pre in G.grid([7, 5, 8, 10, 12, 15, 6, 9, 11, 14, 18], range(5), ['Straße', 'Bergstraße', 'Forststraße'], n=120):
    x = dm(p / 100)
    pool = [f'$\\alpha = \\arcsin({x})$', f'$\\alpha = \\arccos({x})$', f'$\\alpha = {p}°$', f'$\\alpha = \\tan({x})$', f'$\\alpha = \\arctan({p})$']
    w = [pool[(pick + j) % 5] for j in range(3)]
    addmc(V, [f'$\\alpha = \\arctan({x})$'] + w, p=p, pre=pre)
G.mc('steigungswinkel-prozent-formel', '1_368', 'Steigungswinkel', 1, 2, TAGS + ['steigung', 'arcustangens'], V, 9, 'Steigungswinkel', 'AG 4.1',
     '''Ein Verkehrszeichen mit der Aufschrift „$[[o.p]]\\,\\%$“ besagt, dass eine [[o.pre]] auf einer horizontalen Entfernung von $100$ m um $[[o.p]]$ m an Höhe gewinnt.

Kreuzen Sie die Formel zur Berechnung des Gradmaßes des Steigungswinkels $\\alpha$ dieser [[o.pre]] an.''',
     'Steigung in Prozent $=$ Höhengewinn pro $100$ m horizontaler Entfernung $= \\tan(\\alpha) \\cdot 100\\,\\%$.',
     '$\\tan(\\alpha) = \\frac{[[o.p]]}{100}$, also [[o.A]].')

# ---------------------------------------------------------------- 1_344 Definition der Winkelfunktionen (2 aus 5)
V = []
for (P, Q, Rr), sc in G.grid([('P', 'Q', 'R'), ('A', 'B', 'C'), ('K', 'L', 'M'), ('U', 'V', 'W'), ('D', 'E', 'F')], [(5, 0.3), (4.5, 0.4), (5, 0.62), (4, 0.7)], n=40):
    p, q, rr = P.lower(), Q.lower(), Rr.lower()  # p gegenüber P, q gegenüber Q, r gegenüber R (Hypotenuse, rechter Winkel bei R)
    true = [f'$\\sin(\\alpha) = \\frac{{{p}}}{{{rr}}}$', f'$\\cos(\\alpha) = \\frac{{{q}}}{{{rr}}}$', f'$\\tan(\\alpha) = \\frac{{{p}}}{{{q}}}$',
            f'$\\sin(\\beta) = \\frac{{{q}}}{{{rr}}}$', f'$\\cos(\\beta) = \\frac{{{p}}}{{{rr}}}$', f'$\\tan(\\beta) = \\frac{{{q}}}{{{p}}}$']
    false = [f'$\\sin(\\alpha) = \\frac{{{q}}}{{{rr}}}$', f'$\\tan(\\beta) = \\frac{{{p}}}{{{q}}}$', f'$\\tan(\\alpha) = \\frac{{{rr}}}{{{p}}}$',
             f'$\\cos(\\beta) = \\frac{{{q}}}{{{rr}}}$', f'$\\sin(\\beta) = \\frac{{{p}}}{{{q}}}$', f'$\\cos(\\alpha) = \\frac{{{p}}}{{{rr}}}$']
    L, t = sc
    x = t * L  # rechter Winkel bei R: R liegt auf dem Thaleskreis über PQ
    yR = math.sqrt(x * (L - x))
    for _ in range(3):
        add2(V, R, true, false, P=P, Q=Q, Rr=Rr, p=p, q=q, rr=rr, L=L, xR=round(x, 3), yR=round(yR, 3), xm=L + 0.6, ym=round(yR + 0.6, 2))
FIG = '''    figures:
      - kind: diagram
        xRange: [-0.6, { calc: 'o.xm' }]
        yRange: [-0.6, { calc: 'o.ym' }]
        elements:
          - { type: polygon, points: [[0, 0], [{ calc: 'o.L' }, 0], [{ calc: 'o.xR' }, { calc: 'o.yR' }]] }
          - { type: point, at: [0, 0], label: '[[o.P]]', pos: w }
          - { type: point, at: [{ calc: 'o.L' }, 0], label: '[[o.Q]]', pos: e }
          - { type: point, at: [{ calc: 'o.xR' }, { calc: 'o.yR' }], label: '[[o.Rr]]', pos: n }
          - { type: angle, at: [0, 0], from: [{ calc: 'o.L' }, 0], to: [{ calc: 'o.xR' }, { calc: 'o.yR' }], label: '\\alpha' }
          - { type: angle, at: [{ calc: 'o.L' }, 0], from: [{ calc: 'o.xR' }, { calc: 'o.yR' }], to: [0, 0], label: '\\beta' }
          - { type: angle, at: [{ calc: 'o.xR' }, { calc: 'o.yR' }], from: [0, 0], to: [{ calc: 'o.L' }, 0], right: true }
        description: 'Rechtwinkeliges Dreieck mit dem rechten Winkel beim dritten Eckpunkt; α beim ersten, β beim zweiten Eckpunkt. Jede Seite ist mit dem Kleinbuchstaben des gegenüberliegenden Eckpunkts bezeichnet.'
'''
G.mc2('winkelfunktionen-definition-dreieck', '1_344', 'Definition der Winkelfunktionen', 1, 2, TAGS + ['sinus', 'cosinus', 'tangens'], V, 10, 'Definition der Winkelfunktionen', 'AG 4.1',
      '''Die nachstehende Abbildung zeigt ein rechtwinkeliges Dreieck $[[o.P]][[o.Q]][[o.Rr]]$ mit dem rechten Winkel bei $[[o.Rr]]$. Die Seite $[[o.p]]$ liegt dem Eckpunkt $[[o.P]]$ gegenüber, die Seite $[[o.q]]$ dem Eckpunkt $[[o.Q]]$ und die Seite $[[o.rr]]$ dem Eckpunkt $[[o.Rr]]$. Der Winkel $\\alpha$ liegt bei $[[o.P]]$, der Winkel $\\beta$ bei $[[o.Q]]$.

Kreuzen Sie die beiden Gleichungen an, die für das dargestellte Dreieck gelten.''',
      'Sinus $=$ Gegenkathete durch Hypotenuse, Cosinus $=$ Ankathete durch Hypotenuse, Tangens $=$ Gegenkathete durch Ankathete. Die Hypotenuse liegt dem rechten Winkel gegenüber.',
      'Hypotenuse ist $[[o.rr]]$; für $\\alpha$ ist $[[o.p]]$ Gegenkathete, für $\\beta$ ist $[[o.q]]$ Gegenkathete. Richtig: [[o.R1]] und [[o.R2]]', nR=2, nF=3, figs=FIG)

# ---------------------------------------------------------------- 1_715 Winkel mit gleichem Sinuswert (1 aus 6)
V = []
for fn, a in G.grid(['sin', 'tan'], [20, 25, 32, 35, 40, 48, 52, 57, 63, 68, 72, 15], n=40):
    cand = {'180-a': 180 - a, '180+a': 180 + a, '360-a': 360 - a, '90-a': 90 - a, '90+a': 90 + a, '270-a': 270 - a}
    ok = '180-a' if fn == 'sin' else '180+a'
    keys = [ok] + [k for k in cand if k != ok]
    V.append({'fn': fn, 'a': a, 'b': cand[ok], **{L: f'$\\beta = {cand[k]}°$' for L, k in zip('ABCDEF', keys)}})
G.mc('winkel-gleicher-sinus-tangens-wert', '1_715', 'Winkel mit gleichem Sinuswert', 2, 2, ['trigonometrie', 'einheitskreis', 'winkelfunktionen'], V, 11, 'Winkel mit gleichem Sinuswert', 'AG 4.2',
     '''Für die zwei unterschiedlichen Winkel $\\alpha$ und $\\beta$ soll gelten: $\\[[o.fn]](\\alpha) = \\[[o.fn]](\\beta)$. Dabei ist $\\alpha = [[o.a]]°$, und $\\beta$ ist ein Winkel aus dem Intervall $(0°; 360°)$.

Kreuzen Sie den zutreffenden Winkel $\\beta$ an.''',
     'Im Einheitskreis: Der Sinus ist die $y$-Koordinate (gleich im 1. und 2. Quadranten), der Tangens ist gleich für gegenüberliegende Punkte (Unterschied $180°$).',
     '$\\sin(180° - \\alpha) = \\sin(\\alpha)$ und $\\tan(180° + \\alpha) = \\tan(\\alpha)$, hier also $\\beta = [[o.b]]°$.', keys='ABCDEF')

# ---------------------------------------------------------------- 1_595 Winkel im Einheitskreis (1 aus 4, mit Abbildung)
V = []
for a, pick in G.grid([210, 150, 120, 240, 300, 40, 65, 135, 225, 315, 110, 250, 20, 35, 50, 80, 100, 160, 200, 260, 280, 330, 345, 190], range(3), n=72):
    b = 360 - a
    cand = [b, (180 - a) % 360, (180 + a) % 360, (a + 90) % 360, (540 - a) % 360]
    lab = list(dict.fromkeys(f'$\\beta = {c}°$' for c in cand if c != a))
    if lab[0] != f'$\\beta = {b}°$' or len(lab) < 4:
        continue
    addmc(V, [lab[0]] + R.sample(lab[1:], 3), a=a, b=b, px=round(math.cos(D(a)), 4), py=round(math.sin(D(a)), 4))
FIG = '''    figures:
      - kind: diagram
        xRange: [-1.3, 1.3]
        yRange: [-1.3, 1.3]
        axes: true
        elements:
          - { type: circle, center: [0, 0], r: 1 }
          - { type: segment, from: [0, 0], to: [1, 0], tone: 1 }
          - { type: segment, from: [0, 0], to: [{ calc: 'o.px' }, { calc: 'o.py' }], tone: 1 }
          - { type: angle, at: [0, 0], from: [1, 0], to: [{ calc: 'o.px' }, { calc: 'o.py' }], label: '\\alpha' }
        description: 'Einheitskreis mit dem Winkel α = [[o.a]]°, gemessen von der positiven x-Achse gegen den Uhrzeigersinn.'
'''
G.mc('einheitskreis-gleicher-cosinus', '1_595', 'Winkel im Einheitskreis', 2, 2, ['trigonometrie', 'einheitskreis', 'cosinus'], V, 11, 'Winkel im Einheitskreis', 'AG 4.2',
     '''In der nachstehenden Grafik ist der Winkel $\\alpha = [[o.a]]°$ im Einheitskreis dargestellt.

Kreuzen Sie denjenigen Winkel $\\beta$ aus dem Intervall $[0°; 360°]$ mit $\\beta \\neq \\alpha$ an, für den $\\cos(\\beta) = \\cos(\\alpha)$ gilt.''',
     'Der Cosinus ist die $x$-Koordinate des Punktes auf dem Einheitskreis. Punkte mit gleicher $x$-Koordinate liegen spiegelbildlich zur $x$-Achse.',
     'Spiegelung an der $x$-Achse: $\\beta = 360° - [[o.a]]° = [[o.b]]°$.', figs=FIG)

# ---------------------------------------------------------------- 1_346 Vektorkonstruktion (1 aus 4)
G = Gen('Vektoren_R2', fmt='AHS_TYP_1', area='ag', grade=10, seed=9702)
R = G.R
V = []
tries = 0
while len(V) < 60 and tries < 3000:
    tries += 1
    a = (R.randrange(1, 5), R.randrange(1, 5))
    b = (R.randrange(-4, 0), R.randrange(1, 5))
    P = (R.randrange(1, 5), R.randrange(-5, -1))
    Q = (P[0] + a[0] - b[0], P[1] + a[1] - b[1])
    cand = [Q, (P[0] - a[0] + b[0], P[1] - a[1] + b[1]), (P[0] + a[0] + b[0], P[1] + a[1] + b[1]), (a[0] - b[0], a[1] - b[1]), (P[0] + b[0] - a[0], P[1] + a[1] - b[1])]
    lab = list(dict.fromkeys(f'$Q = ({x} \\mid {y})$' for x, y in cand))
    if len(lab) < 4 or not (-6 <= Q[0] <= 10 and -6 <= Q[1] <= 6):
        continue
    A0, B0 = (-4, 1), (3, 2)
    addmc(V, lab[:1] + R.sample(lab[1:], 3), ax0=A0[0], ay0=A0[1], ax1=A0[0] + a[0], ay1=A0[1] + a[1], bx0=B0[0], by0=B0[1], bx1=B0[0] + b[0], by1=B0[1] + b[1],
          Px=P[0], Py=P[1], qx=Q[0], qy=Q[1], ar=f'{a[0] - b[0]} \\\\ {a[1] - b[1]}')
FIG = '''    figures:
      - kind: diagram
        xRange: [-6, 10]
        yRange: [-6, 7]
        axes: true
        elements:
          - { type: segment, from: [{ calc: 'o.ax0' }, { calc: 'o.ay0' }], to: [{ calc: 'o.ax1' }, { calc: 'o.ay1' }], label: '\\vec{a}', arrow: true, tone: 1 }
          - { type: segment, from: [{ calc: 'o.bx0' }, { calc: 'o.by0' }], to: [{ calc: 'o.bx1' }, { calc: 'o.by1' }], label: '\\vec{b}', arrow: true, tone: 2 }
          - { type: point, at: [{ calc: 'o.Px' }, { calc: 'o.Py' }], label: 'P', pos: s }
        description: 'Koordinatensystem mit Gitter: Pfeile der Vektoren a und b mit ganzzahligen Anfangs- und Endpunkten sowie der Punkt P.'
'''
G.mc('vektor-differenz-pfeil-endpunkt', '1_346', 'Vektorkonstruktion', 1, 2, ['vektoren', 'vektoraddition'], V, 10, 'Vektorkonstruktion', 'AG 3.3',
     '''Die Abbildung zeigt zwei als Pfeile dargestellte Vektoren $\\vec{a}$ und $\\vec{b}$ und einen Punkt $P$. Alle Anfangs- und Endpunkte haben ganzzahlige Koordinaten.

Ein Pfeil, der vom Punkt $P$ ausgeht, soll den Vektor $\\vec{a} - \\vec{b}$ darstellen. Kreuzen Sie den Endpunkt $Q$ dieses Pfeils an.''',
     'Lesen Sie die Komponenten von $\\vec{a}$ und $\\vec{b}$ ab (Ende minus Anfang), bilden Sie $\\vec{a} - \\vec{b}$ und addieren Sie diesen Vektor zu $P$.',
     '$\\vec{a} - \\vec{b} = \\begin{pmatrix} [[o.ar]] \\end{pmatrix}$, also $Q = P + \\vec{a} - \\vec{b} = ([[o.qx]] \\mid [[o.qy]])$.', figs=FIG)

# ---------------------------------------------------------------- 1_562 Quader mit quadratischer Grundfläche (1 aus 4)
G = Gen('Vektoren_R3', fmt='AHS_TYP_1', area='ag', grade=11, seed=9703)
R = G.R
V = []
for s, h, (X, Y) in G.grid([5, 4, 3, 6, 2], [10, 8, 7, 12, 9], [('H', 'B'), ('A', 'G'), ('E', 'C'), ('F', 'D'), ('B', 'H'), ('C', 'E')], n=150):
    Pt = {'D': (0, 0, 0), 'A': (s, 0, 0), 'B': (s, s, 0), 'C': (0, s, 0), 'E': (s, 0, h), 'F': (s, s, h), 'G': (0, s, h), 'H': (0, 0, h)}
    v = tuple(b - a for a, b in zip(Pt[X], Pt[Y]))
    cand = [v, tuple(-c for c in v), tuple(abs(c) for c in v), (v[0], v[1], 0), (v[1], v[0], v[2]), Pt[Y]]
    lab = list(dict.fromkeys(f'$\\overrightarrow{{{X}{Y}}} = \\begin{{pmatrix}} {c[0]} \\\\ {c[1]} \\\\ {c[2]} \\end{{pmatrix}}$' for c in cand))
    if len(lab) < 4:
        continue
    addmc(V, lab[:1] + R.sample(lab[1:], 3), s=s, h=h, X=X, Y=Y, Es=f'({s} \\mid 0 \\mid {h})')
G.mc('quader-vektor-zwischen-eckpunkten', '1_562', 'Quader mit quadratischer Grundfläche', 2, 2, ['vektoren', 'raum', 'koordinaten'], V, 4, 'Quader mit quadratischer Grundfläche', 'AG 3.2',
     '''Ein Quader $ABCDEFGH$ hat eine quadratische Grundfläche $ABCD$ in der $xy$-Ebene. Die Länge einer Grundkante beträgt $[[o.s]]$ Längeneinheiten, die Körperhöhe $[[o.h]]$ Längeneinheiten. Der Eckpunkt $D$ liegt im Koordinatenursprung, der Eckpunkt $A$ auf der positiven $x$-Achse und der Eckpunkt $C$ auf der positiven $y$-Achse. Die Deckfläche $EFGH$ liegt genau über der Grundfläche ($E$ über $A$, $F$ über $B$, $G$ über $C$, $H$ über $D$).

Der Eckpunkt $E$ hat somit die Koordinaten $E = [[o.Es]]$.

Kreuzen Sie die Komponenten des Vektors $\\overrightarrow{[[o.X]][[o.Y]]}$ an.''',
     'Koordinaten der Eckpunkte bestimmen; $\\overrightarrow{XY} = Y - X$ (Endpunkt minus Anfangspunkt).',
     '$\\overrightarrow{[[o.X]][[o.Y]]} = [[o.Y]] - [[o.X]]$, also [[o.A]].')

# ---------------------------------------------------------------- 1_576 Dicke einer Bleischicht (1 aus 4)
G = Gen('Wachstum_Zerfall', fmt='AHS_TYP_1', area='fa', grade=11, seed=9704)
R = G.R
V = []
for (mat, hd), (pct, k) in G.grid([('Blei', 0.4), ('Beton', 6), ('Stahl', 1.2), ('Wasser', 18), ('Blei', 0.5), ('Aluminium', 4), ('Beton', 5), ('Stahl', 1.5)], [(12.5, 3), (25, 2), (6.25, 4), (3.125, 5)], n=60):
    if k == 1:
        continue
    cand = [k * hd, hd * pct / 50, hd * (100 - pct) / 50, hd * 8 if k != 8 else hd * 6, hd / 2 ** k]
    lab = list(dict.fromkeys(f'$d = {r(c, 3)}$ cm' for c in cand))
    if len(lab) < 4:
        continue
    addmc(V, lab[:1] + R.sample(lab[1:], 3), mat=mat, hd=dm(hd), pct=dm(pct), k=k, d=r(k * hd, 3))
G.mc('halbwertsdicke-schichtdicke', '1_576', 'Dicke einer Bleischicht', 1, 2, ['exponentielle-abnahme', 'halbwertszeit'], V, 11, 'Dicke einer Bleischicht', 'FA 5.5',
     '''Die Intensität elektromagnetischer Strahlung nimmt bei Durchdringung eines Körpers exponentiell ab.

Die Halbwertsdicke eines Materials ist diejenige Dicke, nach deren Durchdringung die Intensität der Strahlung auf die Hälfte gesunken ist. Die Halbwertsdicke von [[o.mat]] liegt für die beobachtete Strahlung bei $[[o.hd]]$ cm.

Kreuzen Sie diejenige Dicke $d$ an, die eine Schicht aus [[o.mat]] haben muss, damit die Intensität auf $[[o.pct]]\\,\\%$ der ursprünglichen Intensität gesunken ist.''',
     'Jede weitere Halbwertsdicke halbiert die Intensität: $100\\,\\% \\to 50\\,\\% \\to 25\\,\\% \\to 12{,}5\\,\\% \\to \\ldots$',
     '$[[o.pct]]\\,\\% = \\left(\\frac{1}{2}\\right)^{[[o.k]]} \\cdot 100\\,\\%$, also $d = [[o.k]] \\cdot [[o.hd]]$ cm $= [[o.d]]$ cm.')

# ---------------------------------------------------------------- 1_411 Technetium (1 aus 4)
ISO = [('Technetium-99m', 6.01, 'Stunden'), ('Iod-131', 8.02, 'Tage'), ('Fluor-18', 109.8, 'Minuten'), ('Phosphor-32', 14.3, 'Tage'), ('Gallium-68', 67.7, 'Minuten'), ('Thallium-201', 73.1, 'Stunden'), ('Chrom-51', 27.7, 'Tage'), ('Indium-111', 2.8, 'Tage')]
V = []
for (iso, T, u), (frac, k) in G.grid(ISO, [('ein Viertel', 2), ('ein Achtel', 3), ('ein Sechzehntel', 4), ('ein Zweiunddreißigstel', 5)], n=40):
    cand = [k * T, T / k, T * 2 ** k, T * (1 - 1 / 2 ** k) * 2]
    lab = list(dict.fromkeys(f'rund ${r(c, 2)}$ {u}' for c in cand))
    if len(lab) < 4:
        continue
    addmc(V, lab, iso=iso, T=dm(T), u=u, frac=frac, k=k, t=r(k * T, 2))
G.mc('halbwertszeit-bruchteil-dauer', '1_411', 'Technetium', 1, 2, ['exponentielle-abnahme', 'halbwertszeit'], V, 12, 'Technetium', 'FA 5.5',
     '''Für eine medizinische Untersuchung wird das radioaktive Isotop [[o.iso]] verwendet. Dieses Isotop hat eine Halbwertszeit von $[[o.T]]$ [[o.u]].

Kreuzen Sie an, wie lange es dauert, bis von einer bestimmten Ausgangsmenge nur noch [[o.frac]] vorhanden ist.''',
     'Nach jeder Halbwertszeit ist nur noch die Hälfte vorhanden: nach $2$ Halbwertszeiten ein Viertel, nach $3$ ein Achtel usw.',
     '[[o.frac]] $= \\left(\\frac{1}{2}\\right)^{[[o.k]]}$, also $[[o.k]] \\cdot [[o.T]]$ [[o.u]] $\\approx [[o.t]]$ [[o.u]].', calc=True)
