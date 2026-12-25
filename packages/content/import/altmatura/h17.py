"""Altmatura BHS, Haupttermin und Nebentermin 1 2021 (2021-PT1, 2021-PT2) – Teil B: HTL (Gewächshäuser, Zahlen können auch
komplex sein, Tunnelvortrieb, Carport, Martinigläser) und HUM (Scheiben für PKWs). Zeichen- und Ableseteile entfallen."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import seed, grid, eu, et, solve, roots, gauss, zq, Phi, r0, r1, r2, r3, r4

seed(21012)


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


# ---------------------------------------------------------------- HTL 6 Gewächshäuser (2021-PT1)
T = Alt('bhs-2021-PT1-B-HTL-gewächshäuser', 'gewaechshaus-parabeln-bogenlaenge', 'Gewächshäuser: verschobene Parabeln und Umfang', ['teil b', 'quadratische-funktion', 'verschiebung', 'tangente', 'bogenlaenge'],
        grade=12, diff=3, mins=20)
T.context = 'Die Vorderseite eines Gewächshauses wird durch $f(x) = [[o.H]] - [[o.k]] x^2$ ($0 \\le x \\le [[o.w]]$, Angaben in m) und daraus verschobene Parabeln $g$ und $h$ beschrieben (symmetrisch zur $y$-Achse).'
T.mc('a1', 'B-HTL 3.2', 'Der Graph von $g$ entsteht aus $f$ durch Verschiebung um $[[o.w]]$ m nach rechts und $[[o.dy]]$ m nach unten. Wie lautet $g$?', 'Verschiebung nach rechts: $x - [[o.w]]$.', '$g(x) = f(x - [[o.w]]) - [[o.dy]]$')
T.mc('a2', 'B-HTL 4.4', 'Welchen stumpfen Winkel $\\alpha$ schließt die Tangente an $f$ bei $x = [[o.w]]$ mit der horizontalen Scheiteltangente von $g$ ein?', '$\\alpha = 180° - |\\arctan f\'([[o.w]])|$.', '$f\'([[o.w]]) \\approx [[o.fd]]$; $\\alpha \\approx [[o.al]]°$')
T.mc('a3', 'B-HTL 4.5', 'Die grau markierte Fläche wird von der Bodenlinie der Länge $[[o.base]]$ m und 6 gleich langen Parabelbögen (je so lang wie $f$ auf $[0; [[o.w]]]$) begrenzt. Wie groß ist ihr Umfang?',
     'Bogenlänge $\\int_0^{[[o.w]]} \\sqrt{1 + f\'(x)^2} \\, dx$.', '$[[o.base]] + 6 \\cdot [[o.L]] \\approx [[o.U]]$ m')
V = []
for (w, dy), k in grid([(7.5, 5.8), (6, 4.5), (8, 6), (7, 5), (9, 6.5)], [0.1031, 0.12, 0.09, 0.08, 0.11, 0.1]):
    H = 3 * dy
    fd = -2 * k * w
    al = 180 - math.degrees(math.atan(abs(fd)))
    L = simpson(lambda x: math.sqrt(1 + (2 * k * x) ** 2), 0, w)
    base = 6 * w
    V.append(dict(H=dm(H), k=dm(k), w=dm(w), dy=dm(dy), fd=r4(fd), al=r2(al), base=dm(base), L=r3(L), U=r2(base + 6 * L),
                  a1A=f'$f(x - {dm(w)}) - {dm(dy)}$', a1B=f'$f(x + {dm(w)}) - {dm(dy)}$', a1C=f'$f(x - {dm(dy)}) - {dm(w)}$', a1D=f'$f(x - {dm(w)}) + {dm(dy)}$',
                  a2A=f'$\\approx {r2(al)}°$', a2B=f'$\\approx {r2(180 - al)}°$', a2C=f'$\\approx {r2(180 - math.degrees(math.atan(k * w)))}°$', a2D=f'$\\approx {r2(90 + math.degrees(math.atan(abs(fd))))}°$',
                  a3A=f'$\\approx {r2(base + 6 * L)}$ m', a3B=f'$\\approx {r2(base + 6 * w)}$ m', a3C=f'$\\approx {r2(6 * L)}$ m', a3D=f'$\\approx {r2(base + 6 * math.hypot(w, k * w * w))}$ m'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Zahlen können auch komplex sein (2021-PT1)
T = Alt('bhs-2021-PT1-B-HTL-zahlen können auch komplex sein', 'komplexe-zahlen-polarform-konjugiert', 'Zahlen können auch komplex sein: Polarform, Betrag und Konjugierte', ['teil b', 'komplexe-zahlen', 'polarform', 'betrag', 'konjugiert-komplex'],
        grade=11, diff=2, mins=15)
T.context = 'In der Elektrotechnik wird die imaginäre Einheit mit $j$ bezeichnet.'
T.mc('a1', 'B-HTL 1.2', 'Welche komplexe Zahl ist $z_1 = [[o.r]] \\cdot e^{[[o.ph]]}$ in kartesischer Form?', '$e^{j\\varphi} = \\cos \\varphi + j \\sin \\varphi$.', '$z_1 = [[o.z1]]$')
T.mc('a2', 'B-HTL 1.2', 'Welche komplexen Zahlen haben den Realteil $[[o.re]]$ und den Betrag $[[o.R]]$?', '$|z| = \\sqrt{a^2 + b^2}$.', '$z = [[o.re]] \\pm [[o.im]] j$')
T.mc('b1', 'B-HTL 1.2', 'Für $z = [[o.a]] + [[o.b]] j$ ist $z^* = [[o.a]] - [[o.b]] j$. Wie groß ist $z \\cdot z^*$?', '$(a + bj)(a - bj) = a^2 + b^2$.', '$z \\cdot z^* = [[o.p]]$ (reell)')
PH = {'-j \\frac{\\pi}{2}': (0, -1), 'j \\frac{\\pi}{2}': (0, 1), 'j \\pi': (-1, 0), 'j \\cdot 0': (1, 0)}
V = []
for r, ph, (re, R, im), (a, b) in grid([2, 3, 4, 5], list(PH), [(-3, 5, 4), (3, 5, 4), (-6, 10, 8), (5, 13, 12), (-8, 10, 6), (-5, 13, 12)], [(3, 4), (2, 5), (1, 7), (6, 2)]):
    cx, cy = PH[ph]
    cart = lambda x, y: (f'{x}' if y == 0 else (f'{y}j' if x == 0 else f'{x} + {y}j')).replace('1j', 'j') if abs(y) == 1 and x == 0 else (str(x) if y == 0 else (f'{y}j' if x == 0 else f'{x} + {y}j'))
    z1 = cart(r * cx, r * cy)
    alts = [cart(r * cy, r * cx), cart(-r * cx, -r * cy), cart(r, 0) if (r * cx, r * cy) != (r, 0) else cart(0, r)]
    V.append(dict(r=r, ph=ph, z1=z1, re=re, R=R, im=im, a=a, b=b, p=a * a + b * b,
                  a1A=f'${z1}$', a1B=f'${alts[0]}$', a1C=f'${alts[1]}$', a1D=f'${alts[2]}$',
                  a2A=f'${re} \\pm {im} j$', a2B=f'${re} \\pm {R - abs(re)} j$', a2C=f'${-re} \\pm {im} j$', a2D=f'${re} \\pm {R} j$',
                  b1A=f'${a * a + b * b}$', b1B=f'${a * a - b * b}$', b1C=f'${a * a + b * b} j$', b1D=f'${(a + b) ** 2}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Tunnelvortrieb (2021-PT2)
T = Alt('bhs-2021-PT2-B-HTL-tunnelvortrieb', 'tunnelvortrieb-dreieck-kegel-stichprobe', 'Tunnelvortrieb: Bagger, Schüttkegel und Betonelemente', ['teil b', 'cosinussatz', 'kegel', 'normalverteilung', 'stichprobenmittelwert'],
        grade=12, diff=3, mins=25)
T.context = 'Für eine Eisenbahnstrecke wird ein Tunnel gegraben.'
T.mc('a1', 'B-HTL 2.1', 'Die Baggerarme haben die Längen $a = [[o.a]]$ m und $b = [[o.b]]$ m und schließen den Winkel $\\beta = [[o.be]]°$ ein. Wie lang ist die Verbindungsstrecke $d$?', 'Cosinussatz.', '$d \\approx [[o.d]]$ m')
T.mc('b1', 'B-HTL 2.1', 'Ein Schüttkegel hat den Neigungswinkel $[[o.ph]]°$ und das Volumen $[[o.V]]$ m³. Wie groß ist sein Radius $r$?', '$h = r \\tan([[o.ph]]°)$, $V = \\frac{1}{3} \\pi r^2 h$.', '$r \\approx [[o.r]]$ m')
T.mc('c1', 'B-HTL 5.2', 'Die Breite von Betonelementen ist normalverteilt mit $\\mu = [[o.mu]]$ m und $\\sigma = [[o.sg]]$ m. Mit welcher Wahrscheinlichkeit liegt der Mittelwert einer Stichprobe vom Umfang $n = [[o.n]]$ zwischen $[[o.lo]]$ m und $[[o.hi]]$ m?',
     '$\\sigma_{\\bar{x}} = \\frac{\\sigma}{\\sqrt{n}}$.', '$\\sigma_{\\bar{x}} \\approx [[o.se]]$ m; $P \\approx [[o.P]]$')
T.mc('c2', 'B-HTL 5.2', 'Die Wendepunkte der Dichte für $n_1 = [[o.n1]]$ liegen bei $\\mu \\pm \\sigma_1$, jene für $n_2$ bei $\\mu \\pm \\frac{\\sigma_1}{[[o.kk]]}$. Wie groß ist $n_2$?', 'Wendepunkte bei $\\mu \\pm \\sigma_{\\bar{x}}$; $\\sigma_{\\bar{x}} \\sim \\frac{1}{\\sqrt{n}}$.',
     '$n_2 = [[o.kk2]] \\cdot [[o.n1]] = [[o.n2]]$')
V = []
for (a, b, be), (ph, Vk), (mu, sg, n, dd), (n1, kk) in grid([(4.65, 4.5, 110), (4.2, 3.8, 105), (5, 4.6, 115), (3.9, 4.1, 100)], [(32, 200), (30, 150), (35, 250), (34, 180)],
                                                          [(5, 0.005, 10, 0.004), (4, 0.004, 8, 0.003), (6, 0.006, 12, 0.003), (3, 0.003, 9, 0.002)], [(6, 2), (5, 3), (8, 2)]):
    d = math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(be)))
    r = (3 * Vk / (math.pi * math.tan(math.radians(ph)))) ** (1 / 3)
    se = sg / math.sqrt(n)
    P = 2 * Phi(dd / se) - 1
    V.append(dict(a=dm(a), b=dm(b), be=be, d=r2(d), ph=ph, V=Vk, r=r2(r), mu=mu, sg=dm(sg), n=n, lo=dm(round(mu - dd, 3)), hi=dm(round(mu + dd, 3)), se=r4(se), P=r4(P), n1=n1, kk=kk, kk2=kk * kk, n2=kk * kk * n1,
                  a1A=f'$\\approx {r2(d)}$ m', a1B=f'$\\approx {r2(math.sqrt(a * a + b * b + 2 * a * b * math.cos(math.radians(be))))}$ m', a1C=f'$\\approx {r2(math.hypot(a, b))}$ m', a1D=f'$\\approx {r2(a + b)}$ m',
                  b1A=f'$\\approx {r2(r)}$ m', b1B=f'$\\approx {r2((Vk / (math.pi * math.tan(math.radians(ph)))) ** (1 / 3))}$ m', b1C=f'$\\approx {r2((3 * Vk * math.tan(math.radians(ph)) / math.pi) ** (1 / 3))}$ m',
                  b1D=f'$\\approx {r2(math.sqrt(3 * Vk / (math.pi * math.tan(math.radians(ph)))))}$ m',
                  c1A=f'$\\approx {r4(P)}$', c1B=f'$\\approx {r4(2 * Phi(dd / sg) - 1)}$', c1C=f'$\\approx {r4(Phi(dd / se))}$', c1D=f'$\\approx {r4(2 * Phi(dd / (sg / n)) - 1)}$',
                  c2A=f'${kk * kk * n1}$', c2B=f'${kk * n1}$', c2C=f'${kk * kk * kk * n1}$', c2D=f'${n1 + kk * kk}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Carport (2021-PT2)
T = Alt('bhs-2021-PT2-B-HTL-carport', 'carport-wurzelfunktion-kreis-bogen', 'Carport: Wurzelfunktionen, Kreistangente und Bogenlänge', ['teil b', 'wurzelfunktion', 'verschiebung', 'kreis', 'bogenlaenge'],
        grade=12, diff=3, mins=25)
T.context = 'Ein Carport wird durch Graphen von Funktionen modelliert ($x$, $y$ in m).'
T.mc('a1', 'B-HTL 3.2', 'Für $f(x) = a \\sqrt{x}$ entsteht $h$ durch Verschiebung um $[[o.sx]]$ m nach links und $[[o.sy]]$ m nach unten; $g(x) = b \\sqrt{x}$ verläuft durch $E = ([[o.ex]] \\mid [[o.ey]])$. Wie lauten $h$ und $b$?',
     'Links: $x + [[o.sx]]$; $b = \\frac{[[o.ey]]}{\\sqrt{[[o.ex]]}}$.', '$h(x) = a \\sqrt{x + [[o.sx]]} - [[o.sy]]$; $b \\approx [[o.b]]$')
T.mc('a2', 'B-HTL 4.4', 'Welche Aussage über $f$ und $h$ (aus Teil 1) trifft zu?', 'Verschobene Graphen haben an entsprechenden Stellen gleiche Steigung.', '$f\'(0{,}1) = h\'(0{,}1 - [[o.sx]])$')
T.mc('b1', 'B-HTL 2.3', 'Ein Kreisbogen hat den Mittelpunkt $M = ([[o.mx]] \\mid [[o.my]])$ und geht durch $G = ([[o.gx]] \\mid [[o.gy]])$. Welche Steigung hat die Tangente in $G$?', 'Die Tangente steht normal auf $\\overrightarrow{MG}$.',
     '$\\overrightarrow{MG} = \\begin{pmatrix} [[o.vx]] \\\\ [[o.vy]] \\end{pmatrix}$, Tangentensteigung $= [[o.kt]]$')
T.mc('b2', 'B-HTL 4.5', 'Wie lang ist die Begrenzungslinie $q(x) = -0{,}00078 x^4 + 0{,}0312 x^3 - 0{,}366 x^2 + 1{,}74 x - 0{,}593$ im Intervall $[1{,}18; [[o.xe]]]$?', '$\\int \\sqrt{1 + q\'(x)^2} \\, dx$.', '$\\approx [[o.Lq]]$ m')
qd = lambda x: -0.00312 * x ** 3 + 0.0936 * x ** 2 - 0.732 * x + 1.74
V = []
for (sx, sy), (ex, ey), (mx, my, gx, gy), xe in grid([(1, 0.5), (0.5, 0.3), (1.5, 0.4), (2, 0.6)], [(0.4, -1.62), (0.5, -1.5), (0.36, -1.2), (0.64, -2)],
                                                    [(2.34, -0.16, 1.18, 1), (3, 0, 2, 1), (2.5, -0.5, 1, 1), (4, 1, 3, 3)], [6.66, 6, 5.5, 7]):
    b = ey / math.sqrt(ex)
    vx, vy = round(gx - mx, 2), round(gy - my, 2)
    kt = -vx / vy
    Lq = simpson(lambda x: math.sqrt(1 + qd(x) ** 2), 1.18, xe)
    V.append(dict(sx=dm(sx), sy=dm(sy), ex=dm(ex), ey=dm(ey), b=r3(b), mx=dm(mx), my=dm(my), gx=dm(gx), gy=dm(gy), vx=dm(vx), vy=dm(vy), kt=r2(kt), xe=dm(xe), Lq=r2(Lq),
                  a1A=f'$a \\sqrt{{x + {dm(sx)}}} - {dm(sy)}$; $b \\approx {r3(b)}$', a1B=f'$a \\sqrt{{x - {dm(sx)}}} - {dm(sy)}$; $b \\approx {r3(b)}$', a1C=f'$a \\sqrt{{x + {dm(sx)}}} - {dm(sy)}$; $b \\approx {r3(ey / ex)}$',
                  a1D=f'$a \\sqrt{{x}} + {dm(sx)} - {dm(sy)}$; $b \\approx {r3(b)}$',
                  a2A=f'$f\'(0{{,}}1) = h\'({dm(round(0.1 - sx, 2))})$', a2B='$f\'(0) = 1$', a2C='$f\'(0{,}1) - g\'(0{,}1) = 0$', a2D='$g\'(0{,}4) < g\'(0{,}1)$ gilt nie',
                  b1A=f'${r2(kt)}$', b1B=f'${r2(vy / vx)}$', b1C=f'${r2(-kt)}$' if abs(kt) > 1e-9 else '$1$', b1D=f'${r2(vx / vy)}$' if abs(vx / vy - (-kt)) > 1e-9 else '$0$',
                  b2A=f'$\\approx {r2(Lq)}$ m', b2B=f'$\\approx {r2(xe - 1.18)}$ m', b2C=f'$\\approx {r2(simpson(lambda x: abs(qd(x)), 1.18, xe) + (xe - 1.18) / 2)}$ m', b2D=f'$\\approx {r2(Lq * 1.2)}$ m'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Martinigläser (2021-PT2)
T = Alt('bhs-2021-PT2-B-HTL-martinigläser', 'martiniglaeser-kegel-fuellhoehe', 'Martinigläser: Kegelvolumen, Füllhöhe und Preisfunktion', ['teil b', 'rotationskoerper', 'kegel', 'strahlensatz', 'preisfunktion'],
        grade=11, diff=3, mins=25)
T.context = 'Der obere Teil eines Martiniglases ist ein Drehkegel (Durchmesser $D$, Höhe $H$), der durch Rotation einer linearen Funktion $f$ um die $x$-Achse entsteht (Spitze im Ursprung).'
T.mc('a1', 'B-HTL 4.5', 'Wie lautet $f$, und welche Füllhöhe ergibt sich für $g(x) = \\frac{[[o.p]]}{[[o.q]]} x$ (in mm) bei einer Füllmenge von [[o.dl]] dl?', '$f(x) = \\frac{D}{2H} x$; $\\pi \\int_0^h g(x)^2 \\, dx = [[o.Vmm]]$ mm³.',
     '$f(x) = \\frac{D}{2H} x$; Füllhöhe $\\approx [[o.h]]$ mm')
T.mc('b1', 'B-HTL 3.2', 'Das Glas ist bis zur Höhe $x$ gefüllt; das Füllvolumen ist [[o.fr]] des Kegelvolumens. Welcher Anteil von $H$ ist $x$?', '$z = \\frac{D x}{H}$; Volumen $\\sim x^3$.', '$x = \\sqrt[3]{[[o.frm]]} \\cdot H \\approx [[o.pc]] \\% \\cdot H$')
T.mc('c1', 'B-HTL 3.2', 'Bei einem Preis von $[[o.p0]]$ GE/ME werden [[o.x0]] ME verkauft; sinkt der Preis um $[[o.dp]]$ GE/ME, werden [[o.dx]] ME mehr verkauft. Wie lautet die lineare Preisfunktion der Nachfrage?', 'Gerade durch zwei Punkte.', '$p_N(x) = -[[o.k]] x + [[o.d]]$')
FR = [('die Hälfte', '0{,}5', 0.5), ('ein Viertel', '0{,}25', 0.25), ('ein Drittel', '\\frac{1}{3}', 1 / 3), ('drei Viertel', '0{,}75', 0.75)]
V = []
for (p, q), dl, (frt, frm, fr), (p0, x0, dp, dx) in grid([(13, 17), (11, 15), (3, 4), (7, 10), (5, 8)], [2, 1.5, 1, 2.5], FR, [(5, 100, 1.5, 200), (8, 50, 2, 100), (6, 120, 1, 80), (4, 200, 0.5, 100)]):
    m = p / q
    Vmm = dl * 100000
    h = (3 * Vmm / (math.pi * m * m)) ** (1 / 3)
    k = dp / dx
    V.append(dict(p=p, q=q, dl=de(dl), Vmm=eu(Vmm, 0), h=r1(h), fr=frt, frm=frm, pc=r1(fr ** (1 / 3) * 100), p0=dm(p0), x0=x0, dp=dm(dp), dx=dx, k=dm(round(k, 4)), d=dm(round(p0 + k * x0, 4)),
                  a1A=f'$\\approx {r1(h)}$ mm', a1B=f'$\\approx {r1((Vmm / (math.pi * m * m)) ** (1 / 3))}$ mm', a1C=f'$\\approx {r1((3 * Vmm / (math.pi * m)) ** 0.5)}$ mm', a1D=f'$\\approx {r1(h / 10)}$ mm',
                  b1A=f'$\\approx {r1(fr ** (1 / 3) * 100)} \\%$', b1B=f'$\\approx {r1(fr * 100)} \\%$', b1C=f'$\\approx {r1(fr ** 0.5 * 100)} \\%$', b1D=f'$\\approx {r1((1 - fr) ** (1 / 3) * 100)} \\%$' if fr != 0.5 else '$\\approx 70{,}7 \\%$',
                  c1A=f'$p_N(x) = -{dm(round(k, 4))} x + {dm(round(p0 + k * x0, 4))}$', c1B=f'$p_N(x) = -{dm(round(dx / dp, 4))} x + {dm(round(p0 + dx / dp * x0, 4))}$',
                  c1C=f'$p_N(x) = {dm(round(k, 4))} x + {dm(round(p0 - k * x0, 4))}$', c1D=f'$p_N(x) = -{dm(round(k, 4))} x + {dm(p0)}$'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Scheiben für PKWs (2021-PT2)
T = Alt('bhs-2021-PT2-B-HUM-scheiben für pkws', 'pkw-scheiben-preisuntergrenze-cournot', 'Scheiben für PKWs: Preisuntergrenze und Cournot’scher Punkt', ['teil b', 'kostenfunktion', 'preisuntergrenze', 'preisfunktion', 'cournot'],
        grade=12, diff=3, mins=25)
T.context = 'Für Heckscheiben gilt $K_v(x) = [[o.k3]] x^3 - [[o.k2]] x^2 + [[o.k1]] x$ ($x$ in ME, $K_v$ in GE), die Fixkosten betragen [[o.F]] GE; $p_N(x) = -[[o.a]] x + [[o.b]]$.'
T.mc('b1', 'B-HUM 4.3', 'Wie groß ist die langfristige Preisuntergrenze?', 'Minimum der Durchschnittskosten $\\overline{K}(x) = \\frac{K_v(x) + [[o.F]]}{x}$.', 'Betriebsoptimum $\\approx [[o.xo]]$ ME; langfristige Preisuntergrenze $\\approx [[o.lp]]$ GE/ME')
T.mc('b2', 'B-HUM 4.2', 'Wie groß sind der Höchstpreis und der Cournot’sche Preis?', 'Höchstpreis $p_N(0)$; Cournot: $G(x) = x \\cdot p_N(x) - K(x)$ maximieren.', 'Höchstpreis [[o.b]] GE/ME; $x_C \\approx [[o.xc]]$ ME, $p_C \\approx [[o.pc]]$ GE/ME')
T.mc('b3', 'B-HUM 4.3', 'Welche Größe kann nicht aus den Graphen von $\\overline{K}$, $K\'$ und $\\overline{K}_v$ abgelesen werden?', 'Fixkosten sind ein Gesamtbetrag.', 'die Fixkosten')
V = []
for (k3, k2, k1, F), (a, b) in grid([(0.0029, 0.45, 24, 450), (0.002, 0.3, 20, 400), (0.004, 0.5, 25, 500), (0.003, 0.36, 18, 350), (0.0025, 0.4, 22, 300)], [(0.16, 30), (0.2, 35), (0.12, 28), (0.25, 40), (0.1, 25)]):
    Kq = lambda x: k3 * x * x - k2 * x + k1 + F / x
    xo = solve(lambda x: 2 * k3 * x - k2 - F / x ** 2, 1, 500)
    G = lambda x: x * (b - a * x) - (k3 * x ** 3 - k2 * x ** 2 + k1 * x + F)
    xc = solve(lambda x: b - 2 * a * x - (3 * k3 * x * x - 2 * k2 * x + k1), 0.01, b / a)
    if G(xc) <= 0:
        continue
    pc = b - a * xc
    V.append(dict(k3=dm(k3), k2=dm(k2), k1=k1, F=F, a=dm(a), b=b, xo=r2(xo), lp=r2(Kq(xo)), xc=r2(xc), pc=r2(pc),
                  b1A=f'$\\approx {r2(Kq(xo))}$ GE/ME', b1B=f'$\\approx {r2(Kq(xo) - F / xo)}$ GE/ME', b1C=f'$\\approx {r2(xo)}$ GE/ME', b1D=f'$\\approx {r2(k1 - k2 * k2 / (4 * k3))}$ GE/ME',
                  b2A=f'${b}$; $\\approx {r2(pc)}$', b2B=f'${b}$; $\\approx {r2(b / 2)}$', b2C=f'${r2(b / a)}$; $\\approx {r2(pc)}$', b2D=f'${b}$; $\\approx {r2(xc)}$',
                  b3A='Fixkosten', b3B='Betriebsoptimum', b3C='Betriebsminimum', b3D='kurzfristige Preisuntergrenze'))
T.write(V)
