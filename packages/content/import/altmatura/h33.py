"""Altmatura BHS – Teil B, Einträge mit nur teilweiser SRDP-Abdeckung: Riesenräder HTL 2015-PT2 (b, c), Förderband HTL 2015-PT2, Minigolf BAfEP 2015-PT2.
Graphen werden durch Formeln bzw. Beschreibungen ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, Phi, r0, r1, r2, r3, r4

seed(32133)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Riesenräder (b, c)
T = Alt('bhs-2015-PT2-B-HTL-riesenräder', 'riesenrad-hoehe-zeitdauer-gondelgeschwindigkeit-phase', 'Riesenräder: Zeitpunkte und Zeitdauer in einer Höhe, Bahngeschwindigkeit und Phasenverschiebung',
        ['teil b', 'sinusfunktion', 'trigonometrische-gleichung', 'bogenmass', 'geschwindigkeit'], grade=12, diff=2, mins=20)
T.context = 'Dreht sich ein Riesenrad mit konstanter Geschwindigkeit, so gilt für die Höhe einer Gondel über dem Boden $h(t) = A \\cdot \\sin(\\omega \\cdot t + \\varphi) + c$.'
T.mc('b1', ['B-HTL 3.3', 'A2 2.8'], 'Für eine Gondel gilt $h(t) = [[o.A]] \\cdot \\sin([[o.w]] \\cdot t) + [[o.c]]$ ($t$ in s, $h$ in m). Wann erreicht sie erstmals eine Höhe von [[o.H]] m, und wie lange befindet sie sich während einer Umdrehung mindestens in dieser Höhe?',
     '$\\sin([[o.w]] t) = \\frac{[[o.H]] - [[o.c]]}{[[o.A]]}$; die zweite Lösung in der ersten Periode ist $\\frac{\\pi - \\arcsin(\\dots)}{[[o.w]]}$ (Bogenmaß!).', '[[o.b1A]]')
T.mc('c1', ['A2 2.5', 'A1 1.3'], 'Ein Riesenrad: $h(t) = [[o.R]] \\cdot \\sin\\left(\\frac{\\pi}{[[o.k]]} \\cdot t + \\varphi\\right) + [[o.c2]]$ ($t$ in s, $h$ in m). Mit welcher Geschwindigkeit in km/h bewegt sich eine Gondel entlang der Kreisbahn?',
     'Periodendauer $T = \\frac{2\\pi}{\\omega}$, Weg pro Umdrehung $2 r \\pi$.', '[[o.c1A]]')
T.mc('c2', 'B-HTL 3.3', 'Das Rad dreht sich gegen den Uhrzeigersinn. Zur Zeit $t = 0$ schließt die Strecke vom Mittelpunkt zur Gondel G mit der nach rechts weisenden Waagrechten einen Winkel von [[o.g]]° ein; G liegt [[o.lage]] dieser Waagrechten (rechte Hälfte des Rades). Welcher Wert von $\\varphi$ beschreibt die Höhe von G?',
     '$\\varphi$ ist der Winkel (im Bogenmaß) der Startposition, gegen den Uhrzeigersinn von der rechten Waagrechten aus gemessen.', '[[o.c2A]]')
V = []
for (A, w, c, H), (R_, k, c2), (g, up) in grid([(30.48, 0.02464, 34.27, 60), (25, 0.03, 30, 45), (40, 0.02, 45, 75), (20, 0.035, 24, 38), (35, 0.025, 40, 62)], [(15, 60, 20), (12, 45, 16), (20, 90, 25), (25, 120, 30)],
                                           [(30, 0), (60, 0), (30, 1), (60, 1), (45, 1)]):
    s = (H - c) / A
    t1 = math.asin(s) / w
    t2 = (math.pi - math.asin(s)) / w
    o = dict(A=dm(A), w=dm(w), c=dm(c), H=H, R=R_, k=k, c2=c2, g=g, lage='unterhalb' if not up else 'oberhalb')
    tx = lambda a, b: f'erstmals nach rund {r0(a)} s; rund {r0(b)} s lang'
    o.update(four('b1', tx(t1, t2 - t1), [tx(math.degrees(math.asin(s)) / w, (180 - 2 * math.degrees(math.asin(s))) / w), tx(t1, t2), tx(t2, t2 - t1), tx(t1, 2 * math.pi / w - (t2 - t1))]))
    T_ = 2 * k
    v = 2 * R_ * math.pi / T_ * 3.6
    o.update(four('c1', f'rund {de(round(v, 2))} km/h', [f'rund {de(round(v / 3.6, 2))} km/h', f'rund {de(round(R_ * math.pi / T_ * 3.6, 2))} km/h', f'rund {de(round(2 * R_ * math.pi / k * 3.6, 2))} km/h', f'rund {de(round(v * 3.6, 2))} km/h']))
    def fr(deg):
        sg_ = '-' if deg < 0 else ''
        d = abs(deg)
        q = math.gcd(d, 180)
        num, den = d // q, 180 // q
        core = ('\\pi' if num == 1 else f'{num}\\pi') if den == 1 else (f'\\frac{{\\pi}}{{{den}}}' if num == 1 else f'\\frac{{{num}\\pi}}{{{den}}}')
        return f'$\\varphi = {sg_}{core}$'
    phi = g if up else -g
    ok = fr(phi)
    wr = [fr(-phi), f'$\\varphi = {phi}$', fr(90 - phi) if 90 - phi != 0 else '$\\varphi = 0$', fr(180 - phi)]
    o.update(four('c2', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Förderband (HTL 2015-PT2)
T = Alt('bhs-2015-PT2-B-HTL-förderband', 'foerderband-sinussatz-stumpfer-winkel-schuettkegel', 'Förderband: stumpfer Winkel mit dem Sinussatz und Grundfläche eines Schüttkegels',
        ['teil b', 'sinussatz', 'trigonometrie', 'kegel', 'formel-aufstellen'], grade=11, diff=2, mins=15)
T.context = 'Ein Förderband schüttet Material zu einem kegelförmigen Schüttkegel auf.'
T.mc('a1', 'B-HTL 2.1', 'In einem Dreieck der Skizze liegt die Seite $a = [[o.a]]$ m dem Winkel $\\alpha = [[o.al]]°$ gegenüber, die Seite $b = [[o.b]]$ m dem gesuchten Winkel $\\beta$. Wie groß ist $\\beta$, wenn $\\beta$ stumpf ist?',
     'Sinussatz: $\\frac{\\sin(\\alpha)}{a} = \\frac{\\sin(\\beta)}{b}$; die Gleichung hat einen spitzen und einen stumpfen Lösungswinkel.', '[[o.a1A]]')
T.mc('b1', ['A2 2.12', 'A2 2.6'], 'Der Schüttkegel hat die Höhe $h$, seine Mantellinie ist um den Winkel $\\delta$ gegen den Boden geneigt. Welche Formel beschreibt den Flächeninhalt $A$ des Grundkreises, und wie ändert sich das Volumen, wenn $\\delta$ bei gleicher Höhe größer wird?',
     '$\\tan(\\delta) = \\frac{h}{r}$; $V = \\frac{A \\cdot h}{3}$.', '[[o.b1A]]')
V = []
for a, b, al in grid([1.5, 2, 1.8, 2.2, 1.2, 2.5], [4, 5, 4.5, 6, 3], [18, 20, 15, 22, 16]):
    sb = b * math.sin(math.radians(al)) / a
    if sb >= 1:
        continue
    b1 = math.degrees(math.asin(sb))
    o = dict(a=dm(a), b=dm(b), al=al)
    o.update(four('a1', f'$\\beta \\approx {r1(180 - b1)}°$', [f'$\\beta \\approx {r1(b1)}°$', f'$\\beta \\approx {r1(180 - math.degrees(math.asin(a * math.sin(math.radians(al)) / b)))}°$', f'$\\beta \\approx {r1(180 - al - b1)}°$', f'$\\beta \\approx {r1(90 + b1)}°$']))
    F = ['$A = \\left(\\frac{h}{\\tan(\\delta)}\\right)^2 \\cdot \\pi$', '$A = (h \\cdot \\tan(\\delta))^2 \\cdot \\pi$', '$A = \\left(\\frac{h}{\\sin(\\delta)}\\right)^2 \\cdot \\pi$']
    W = ['das Volumen wird kleiner', 'das Volumen wird größer', 'das Volumen bleibt gleich']
    ok = f'{F[0]}; {W[0]}'
    wr = [f'{F[0]}; {W[1]}', f'{F[1]}; {W[1]}', f'{F[1]}; {W[0]}', f'{F[2]}; {W[0]}', f'{F[0]}; {W[2]}']
    o.update(four('b1', ok, wr))
    V.append(o)
T.write(V, minv=22)

# ---------------------------------------------------------------- Minigolf (BAfEP 2015-PT2)
T = Alt('bhs-2015-PT2-B-BAFEP-minigolf', 'minigolf-bahn-polynom-dritten-grades-weg-normalverteilung', 'Minigolf: Bahnverlauf als Polynom 3. Grades, zurückgelegter Weg und aussortierte Bälle',
        ['teil b', 'polynomfunktion', 'gleichungssystem', 'integral', 'normalverteilung'], grade=12, diff=2, mins=25)
T.context = 'Auf Minigolfbahnen werden Funktionen zur Beschreibung von Bahnverlauf und Bewegung des Balles verwendet.'
T.mc('a1', 'B-BAFEP 4.1', 'Ein Ball soll von einer waagrechten Abschlagfläche (Punkt $A = (0 \\mid 0)$) auf eine höhere waagrechte Plattform (Punkt $B = ([[o.L]] \\mid [[o.H]])$) rollen. Die Bahn wird durch ein Polynom 3. Grades $f(x) = a x^3 + b x^2 + c x + d$ beschrieben und soll in $A$ und $B$ knickfrei in die Ebenen übergehen ($x$, $f(x)$ in m). Welche Koeffizienten ergeben sich?',
     'Knickfrei: $f\'(0) = 0$ und $f\'([[o.L]]) = 0$; dazu $f(0) = 0$ und $f([[o.L]]) = [[o.H]]$.', '[[o.a1A]]')
T.mc('b1', 'A4 4.1', 'Die Geschwindigkeit eines Balles ist in der ersten Sekunde konstant $[[o.v0]]$ m/s und danach $v(t) = \\frac{[[o.s]]}{245} \\cdot (16 t^3 - 132 t^2 + 216 t + 243)$ für $1 \\leq t \\leq 4{,}5$ ($t$ in s, $v$ in m/s). Was gibt $v\'(t_0)$ an, und wie lang ist der in den ersten 4,5 s zurückgelegte Weg?',
     'Die Ableitung der Geschwindigkeit ist die Beschleunigung; Weg = Fläche unter dem Geschwindigkeitsgraphen (Rechteck plus Integral).', '[[o.b1A]]')
T.mc('c1', 'A5 5.6', 'Die Masse der Bälle ist normalverteilt mit $\\mu = [[o.mu]]$ g und $\\sigma = [[o.sg]]$ g. Ein Ball mit mehr als $[[o.gr]]$ g wird aussortiert. Wie groß ist die Wahrscheinlichkeit, dass ein Ball aussortiert wird, und wie verändert eine kleinere Standardabweichung den Graphen der Dichtefunktion?',
     '$P(X > [[o.gr]]) = 1 - \\Phi\\left(\\frac{[[o.gr]] - \\mu}{\\sigma}\\right)$; die Fläche unter der Dichtefunktion bleibt 1.', '[[o.c1A]]')
V = []
for (L, H), s, (mu, sg, gr) in grid([(3, 1.2), (2.5, 0.8), (4, 1.5), (3.5, 1), (2, 0.6)], [1, 1.25, 0.8, 1.5, 0.9], [(41, 0.1, 41.25), (45, 0.2, 45.4), (38, 0.15, 38.3), (42, 0.12, 42.3), (40, 0.25, 40.6)]):
    a, b = -2 * H / L ** 3, 3 * H / L ** 2
    co = lambda A_, B_: f'$a \\approx {dm(round(A_, 4))}$, $b \\approx {dm(round(B_, 4))}$, $c = 0$, $d = 0$'
    o = dict(L=dm(L), H=dm(H), s=dm(s), v0=dm(round(1.4 * s, 2)), mu=dm(mu), sg=dm(sg), gr=dm(gr))
    o.update(four('a1', co(a, b), [co(2 * H / L ** 3, -3 * H / L ** 2), co(-H / L ** 3, 3 * H / (2 * L ** 2)), co(-2 * H / L ** 2, 3 * H / L), co(b, a)]))
    I = s * 2.45
    tot = 1.4 * s + I
    tb = lambda m, w: f'{m}; Weg rund {de(round(w, 2))} m'
    ACC, VEL = 'die Beschleunigung des Balles zum Zeitpunkt $t_0$', 'den bis $t_0$ zurückgelegten Weg'
    o.update(four('b1', tb(ACC, tot), [tb(ACC, I), tb(VEL, tot), tb(ACC, tot + 1.4 * s * 3.5), tb('die mittlere Geschwindigkeit bis $t_0$', tot)]))
    P = 1 - Phi((gr - mu) / sg)
    tc = lambda p, t: f'$\\approx {r4(p)}$; die Glockenkurve wird {t}'
    o.update(four('c1', tc(P, 'schmäler und höher'), [tc(P, 'breiter und niedriger'), tc(1 - P, 'schmäler und höher'), tc(1 - Phi((gr - mu) / sg ** 0.5), 'schmäler und höher'), tc(P, 'nach links verschoben')]))
    V.append(o)
T.write(V)
