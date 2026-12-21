"""Altmatura AHS, Nebentermin 1 (Herbst) 2026 – Teil 2 (Aufgaben 25–28)."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2602)
GT = 'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht.'


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def pc(x, d=1):
    return f'{de(round(x, d))} %'


# ---------------------------------------------------------------- 25 Eier und Hühner
T = Alt('ahs-2026-PT2-2-25', 'eier-und-huehner', 'Eier und Hühner', ['typ 2', 'formel', 'quadratische-abhaengigkeit', 'trigonometrie', 'aenderungsrate'],
        grade=11, diff=2, mins=20)
T.gap('a1', 'AG 2.1',
      'Für ein Ei, das bei 100 °C gekocht wird, beschreibt $t = 0{,}0016 \\cdot d^2 \\cdot \\ln\\left(\\frac{192}{100 - T}\\right)$ die Kochzeit '
      '($t$ in min, $d$ … Durchmesser in mm, $T$ … gewünschte Innentemperatur in °C).\n\n'
      f'{GT} Die Kochzeit ist direkt proportional zu **(1)**. Wäre der Durchmesser eines Eies um [[o.g]] % größer, so würde sich die Kochzeit um **(2)** verlängern.',
      'Die Kochzeit ist proportional zu $d^2$: Faktor $(1 + p)^2$.',
      '$(1 + [[o.gq]])^2 = [[o.fq]]$, die Kochzeit verlängert sich also um [[o.a1g2a]].')
T.mc('a2', 'AG 2.1', 'Ein Ei soll die Innentemperatur [[o.T]] °C erreichen und braucht dafür eine Kochzeit von [[o.tT]] Minuten. Wie groß ist sein Durchmesser $d$?',
     'Formel nach $d$ umformen.', '$d = \\sqrt{\\frac{[[o.t]]}{0{,}0016 \\cdot \\ln\\left(\\frac{192}{100 - [[o.T]]}\\right)}} \\approx [[o.a2A]]$',
     mist=[('B', 'Die Wurzel vergessen.', '$d$ kommt in der Formel als $d^2$ vor.')])
T.gap('b1', 'AG 4.1',
      'Ein Hühnerstall hat in der Ansicht von vorne die Form eines gleichschenkeligen Dreiecks mit den Schenkeln $x = [[o.x]]$ m und den Basiswinkeln $\\alpha = [[o.al]]°$. '
      'Gesucht sind die Höhe $h$ und die Basis $c$.\n\n'
      f'{GT} Es gilt $h \\approx$ **(1)** und $c \\approx$ **(2)**.',
      'Die Höhe teilt das Dreieck in zwei rechtwinkelige Dreiecke mit Hypotenuse $x$.',
      '$h = x \\cdot \\sin(\\alpha) \\approx [[o.hv]]$ m, $c = 2 \\cdot x \\cdot \\cos(\\alpha) \\approx [[o.cv]]$ m')
T.mc('c1', 'AN 1.3',
     'Die Masse eines Kükens im Ei wird durch $f(t) = [[o.a]] \\cdot t^2 - [[o.b]] \\cdot t + 2{,}4$ mit $10 \\le t \\le 20$ beschrieben ($t$ in Tagen, $f(t)$ in g). '
     'Zum Zeitpunkt $t_1$ nimmt die Masse um [[o.rT]] g/Tag zu. Wie groß ist $t_1$?',
     'Die momentane Zunahme ist $f\'(t)$.', '$f\'(t) = [[o.a2x]] \\cdot t - [[o.b]] = [[o.r]] \\Rightarrow t_1 = [[o.t1]]$ Tage',
     mist=[('B', 'Ohne den Faktor 2 abgeleitet.', '$(a t^2)\' = 2 a t$.')])
V = []
for g, (t, T_), (x, al), (a, b, t1) in grid([5, 10, 15, 20, 25, 30], [(t, T_) for t in (4, 4.5, 5, 5.5, 6, 6.5, 7) for T_ in (60, 65, 70, 75)],
                                           [(x, al) for x in (1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6) for al in (50, 55, 60, 65, 70)],
                                           [(a, b, t1) for a in (0.12, 0.14, 0.16) for b in (1.2, 1.4, 1.6) for t1 in range(11, 20)]):
    f = (1 + g / 100) ** 2
    L = math.log(192 / (100 - T_))
    d = math.sqrt(t / (0.0016 * L))
    h, c = x * math.sin(math.radians(al)), 2 * x * math.cos(math.radians(al))
    r = 2 * a * t1 - b
    V.append(dict(gq=dm(g / 100), fq=dm(round(f, 4)),
                  g=g, a1g1a='$d^2$', a1g1b='$d$', a1g1c='$\\sqrt{d}$',
                  a1g2a=pc((f - 1) * 100, 2), a1g2b=f'{2 * g} %', a1g2c=f'{g} %',
                  t=dm(t), tT=de(t), T=T_, a2A=f'{de(round(d, 1))} mm', a2B=f'{de(round(t / (0.0016 * L), 1))} mm',
                  a2C=f'{de(round(math.sqrt(t / 0.0016) / L, 1))} mm', a2D=f'{de(round(math.sqrt(t / (0.0016 * math.log(192 / T_))), 1))} mm',
                  x=dm(x), al=al, hv=dm(round(h, 2)), cv=dm(round(c, 2)),
                  b1g1a=f'{de(round(h, 2))} m', b1g1b=f'{de(round(x * math.cos(math.radians(al)), 2))} m', b1g1c=f'{de(round(x * math.tan(math.radians(al)), 2))} m',
                  b1g2a=f'{de(round(c, 2))} m', b1g2b=f'{de(round(c / 2, 2))} m', b1g2c=f'{de(round(2 * x * math.sin(math.radians(al)), 2))} m',
                  a=dm(a), b=dm(b), a2x=dm(round(2 * a, 2)), r=dm(round(r, 2)), rT=de(round(r, 2)), t1=t1,
                  c1A=f'{t1} Tage', c1B=f'{de(round((r + b) / a, 1))} Tage', c1C=f'{de(round((r - b) / (2 * a), 1))} Tage',
                  c1D=f'{de(round(r / (2 * a), 1))} Tage'))
T.write(V)

# ---------------------------------------------------------------- 26 Gitarre
T = Alt('ahs-2026-PT2-2-26', 'gitarre', 'Gitarre', ['typ 2', 'exponentialfunktion', 'prozent', 'binomialverteilung', 'integral', 'flaeche'],
        grade=12, diff=3, mins=20)
T.context = ('Bei einer Gitarre sind Saiten zwischen Steg und Sattel gespannt. Durch Niederdrücken einer Saite am Bund mit der Nummer $x$ wird die schwingende '
             'Saite verkürzt. Ihre Länge ist näherungsweise $L = \\ell_0 \\cdot a^x$ ($x \\in \\{0, 1, \\dots, 18\\}$, $\\ell_0$ … Länge vom Sattel bis zum Steg, '
             '$a$ … positiver Parameter). Für $x = 12$ ist $L$ halb so groß wie $\\ell_0$.')
T.mc('a1', 'FA 5.1', 'Wie groß ist der Parameter $a$?', '$a^{12} = 0{,}5$.', '$a = 0{,}5^{\\frac{1}{12}} \\approx 0{,}9439$',
     mist=[('B', 'Durch 12 dividiert statt die 12. Wurzel gezogen.', 'Aus $a^{12} = 0{,}5$ folgt $a = \\sqrt[12]{0{,}5}$.')])
T.mc('a2', 'FA 5.3', 'Um wie viel Prozent ist die schwingende Saite für $x = [[o.m]]$ kürzer als $\\ell_0$?', 'Berechnen Sie $a^{[[o.m]]}$.',
     '$a^{[[o.m]]} \\approx [[o.q]]$, die Saite ist also um rund [[o.a2A]] kürzer.')
T.mc('b1', 'WS 3.2',
     'Eine Saite ist mit einer Wahrscheinlichkeit von [[o.p]] % fehlerhaft. Es werden $n$ Saiten zufällig ausgewählt. Mit welcher Formel berechnet man '
     'die Wahrscheinlichkeit, dass genau [[o.k]] Saiten fehlerhaft sind?',
     'Binomialverteilung: $\\binom{n}{k} \\cdot p^k \\cdot (1 - p)^{n - k}$.', '$P$ = [[o.b1A]]')
T.mc2('c1', 'AN 4.3',
      'Ein Teil der Gitarre ist in der Ansicht von oben im Intervall $[0; a]$ oben vom Graphen von $g$ und unten vom Graphen von $h$ mit $h(x) = -g(x)$ begrenzt. '
      'Das kreisförmige Schallloch mit Radius $r$ gehört nicht zur Fläche. Kreuzen Sie die beiden zutreffenden Formeln für den Flächeninhalt $A$ an.',
      'Die Fläche zwischen den Graphen ist $\\int_0^a (g(x) - h(x))\\,\\mathrm{d}x$.',
      'Mit $h = -g$ ist $g - h = 2g$, also $A = \\int_0^a (g(x) - h(x))\\,\\mathrm{d}x - \\pi r^2 = 2 \\int_0^a g(x)\\,\\mathrm{d}x - \\pi r^2$.', nR=2, nF=4)
V = []
for m, p, k in grid(range(2, 10), [2, 3, 4, 5, 6], [2, 3], n=200):
    a = 0.5 ** (1 / 12)
    q = a ** m
    pp = dm(p / 100)
    V.append(dict(a1A='$0{,}9439$', a1B='$0{,}0417$', a1C='$0{,}5^{12}$', a1D='$1{,}0595$',
                  m=m, q=dm(round(q, 4)), a2A=pc((1 - q) * 100), a2B=pc(q * 100), a2C=pc(m / 24 * 100), a2D=pc((1 / a ** m - 1) * 100),
                  p=p, k=k,
                  b1A=f'$\\binom{{n}}{{{k}}} \\cdot {pp}^{{{k}}} \\cdot {dm(1 - p / 100)}^{{n - {k}}}$',
                  b1B=f'$\\binom{{n}}{{{k}}} \\cdot {pp}^{{n - {k}}} \\cdot {dm(1 - p / 100)}^{{{k}}}$',
                  b1C=f'${pp}^{{{k}}} \\cdot {dm(1 - p / 100)}^{{n - {k}}}$',
                  b1D=f'$1 - {dm(1 - p / 100)}^{{n}}$',
                  c1R1='$A = \\int_0^a (g(x) - h(x))\\,\\mathrm{d}x - \\pi r^2$', c1R2='$A = 2 \\cdot \\int_0^a g(x)\\,\\mathrm{d}x - \\pi r^2$',
                  c1F1='$A = \\int_0^a (g(x) + h(x))\\,\\mathrm{d}x - \\pi r^2$', c1F2='$A = 2 \\cdot \\int_0^a h(x)\\,\\mathrm{d}x - \\pi r^2$',
                  c1F3='$A = 2 \\cdot \\left(\\int_0^a g(x)\\,\\mathrm{d}x - \\pi r^2\\right)$', c1F4='$A = \\int_0^a g(x)\\,\\mathrm{d}x - \\pi r^2$'))
T.write(V)

# ---------------------------------------------------------------- 27 Zielscheibe
T = Alt('ahs-2026-PT2-2-27', 'zielscheibe', 'Zielscheibe', ['typ 2', 'integral', 'flaeche', 'wahrscheinlichkeit', 'vektoren', 'skalarprodukt'],
        grade=12, diff=3, mins=20)
T.context = ('Ein Spiel verwendet eine quadratische Zielscheibe mit der Seitenlänge [[o.s]] dm, die jeder Pfeil zufällig trifft. Der Graph der Polynomfunktion '
             '2. Grades $r$ (mit $0 < r(x) < [[o.s]]$ für $0 \\le x \\le [[o.s]]$) teilt sie in eine graue Fläche (oben) und eine weiße Fläche (unten). '
             'Die linke untere Ecke liegt im Ursprung.')
T.mc('a1', 'AN 4.3', 'Mit welcher Formel berechnet man den Inhalt $A$ der grauen Fläche?', 'Grau ist das Quadrat ohne die Fläche unter dem Graphen von $r$.',
     '$A = [[o.s2]] - \\int_0^{[[o.s]]} r(x)\\,\\mathrm{d}x$')
T.gap('a2', 'WS 2.3',
      'Die Wahrscheinlichkeit, einen Bereich zu treffen, ist sein Flächenanteil an der Zielscheibe. Die graue Fläche beträgt [[o.G]] dm². Es wird zweimal unabhängig geworfen. '
      '$E_1$: zweimal weiß, $E_2$: beim 1. Wurf grau.\n\n'
      f'{GT} Es gilt $P(E_1) \\approx$ **(1)** und $P(E_2) \\approx$ **(2)**.',
      'Weiß hat den Anteil $1 - \\frac{G}{s^2}$; zweimal weiß: quadrieren.',
      '$P(E_1) = \\left(\\frac{[[o.W]]}{[[o.s2]]}\\right)^2 \\approx [[o.p1]]$, $P(E_2) = \\frac{[[o.G]]}{[[o.s2]]} \\approx [[o.p2]]$')
T.gap('b1', 'FA 1.7',
      'Die Unterteilung wird geändert: Die neue Grenze ist der Graph von $r_1(x) = r(x) + a$ mit $a \\in \\mathbb{R}$ (wobei der Graph in der Zielscheibe bleibt).\n\n'
      f'{GT} Für alle **(1)** ist der Inhalt der weißen Fläche bei $r_1$ **(2)** bei $r$.',
      'Der Graph von $r_1$ ist um $a$ nach oben bzw. unten verschoben.',
      'Für $a < 0$ liegt der Graph tiefer, die weiße Fläche wird kleiner (um $[[o.s]] \\cdot |a|$).')
T.mc('c1', 'AG 3.3',
     'Für einen blauen bzw. grünen Pfeil werden Bauteile X, Y, Z gebraucht: $A_1 = \\begin{pmatrix}[[o.x1]]\\\\ [[o.y1]]\\\\ [[o.z1]]\\end{pmatrix}$, '
     '$A_2 = \\begin{pmatrix}[[o.x2]]\\\\ [[o.y2]]\\\\ [[o.z2]]\\end{pmatrix}$ (Stückzahlen), $K = \\begin{pmatrix}[[o.kx]]\\\\ [[o.ky]]\\\\ a\\end{pmatrix}$ (Kosten je Bauteil in €). '
     'Es gilt $(A_1 + A_2) \\cdot K = [[o.tot]]$. Wie groß ist $a$?',
     'Addieren Sie die Vektoren und bilden Sie das Skalarprodukt.',
     '$[[o.sx]] \\cdot [[o.kx]] + [[o.sy]] \\cdot [[o.ky]] + [[o.sz]] \\cdot a = [[o.tot]] \\Rightarrow a = [[o.av]]$')
V = []
for s, G, (x1, x2, y1, y2, z1, z2), (kx, ky, av) in grid([5, 6, 8], [10, 12, 14, 15, 16, 18], [(3, 4, 1, 1, 0, 2), (2, 3, 1, 2, 1, 1), (4, 2, 2, 1, 0, 3), (1, 5, 2, 0, 1, 2)],
                                                          [(0.5, 2.2, 0.4), (0.4, 1.8, 0.6), (0.6, 2.5, 0.3), (0.5, 2.0, 0.7), (0.8, 1.5, 0.5)]):
    if G >= s * s * 0.7:
        continue
    W = s * s - G
    p1, p2 = (W / s / s) ** 2, G / s / s
    sx, sy, sz = x1 + x2, y1 + y2, z1 + z2
    tot = round(sx * kx + sy * ky + sz * av, 2)
    V.append(dict(s=s, s2=s * s,
                  a1A=f'$A = {s * s} - \\int_0^{{{s}}} r(x)\\,\\mathrm{{d}}x$', a1B=f'$A = \\int_0^{{{s}}} r(x)\\,\\mathrm{{d}}x$',
                  a1C=f'$A = \\int_0^{{{s}}} (r(x) - {s})\\,\\mathrm{{d}}x$', a1D=f'$A = {s} - \\int_0^{{{s}}} r(x)\\,\\mathrm{{d}}x$',
                  G=G, W=W, p1=dm(round(p1, 4)), p2=dm(round(p2, 4)),
                  a2g1a=de(round(p1, 4)), a2g1b=de(round(W / s / s, 4)), a2g1c=de(round(1 - p2 * p2, 4)),
                  a2g2a=de(round(p2, 4)), a2g2b=de(round(p2 * p2, 4)), a2g2c=de(round(p2 * (1 - p2), 4)),
                  b1g1a='$a < 0$', b1g1b='$a > 0$', b1g1c='$a \\ne 0$',
                  b1g2a='kleiner als', b1g2b='gleich groß wie', b1g2c='größer als',
                  x1=x1, x2=x2, y1=y1, y2=y2, z1=z1, z2=z2, kx=dm(kx), ky=dm(ky), tot=dm(tot), sx=sx, sy=sy, sz=sz, av=dm(av),
                  c1A=f'{de(av)} €', c1B=f'{de(round((tot - x1 * kx - y1 * ky) / max(z1, 1), 2))} €' if z1 else f'{de(round(tot / sz, 2))} €',
                  c1C=f'{de(round((tot - sx * kx - sy * ky), 2))} €', c1D=f'{de(round(av * 2, 2))} €'))
T.write(V)

# ---------------------------------------------------------------- 28 Neusiedler See
T = Alt('ahs-2026-PT2-2-28', 'neusiedler-see', 'Neusiedler See', ['typ 2', 'sinusfunktion', 'ableitung', 'prozent', 'lineare-funktion'],
        grade=12, diff=3, mins=20)
T.context = ('Der Wasserstand des Neusiedler Sees im langjährigen Mittel wird durch $h(t) = [[o.m]] + [[o.A]] \\cdot \\sin(0{,}0172 \\cdot t - [[o.c]])$ '
             'beschrieben ($t$ in Tagen, $t = 0$ am 1. Jänner, $h(t)$ in Meter über Adria, müA).')
T.mc('a1', 'AN 3.3', 'Zu welchem Zeitpunkt sinkt der Wasserstand im langjährigen Mittel am stärksten?',
     'Am stärksten sinkt er dort, wo $h\'(t)$ minimal ist, also wo der Cosinus den Wert $-1$ hat.',
     '$h\'(t) = [[o.A]] \\cdot 0{,}0172 \\cdot \\cos(0{,}0172 t - [[o.c]])$ ist minimal für $0{,}0172 t - [[o.c]] = \\pi$, also $t \\approx [[o.a1A]]$.',
     mist=[('B', 'Den Zeitpunkt des niedrigsten Wasserstands berechnet.', 'Gesucht ist die stärkste Abnahme, nicht der tiefste Stand.')])
T.mc('a2', 'FA 6.1', 'Am Tag $t = [[o.t]]$ wurde ein Wasserstand von [[o.Lt]] müA gemessen. Um wie viel cm weicht der Wasserstand im langjährigen Mittel an diesem Tag davon ab?',
     '$h([[o.t]])$ berechnen und die Differenz in cm umrechnen.', '$h([[o.t]]) \\approx [[o.ht]]$ müA, Abweichung $\\approx [[o.a2A]]$')
T.mc('b1', 'AG 2.1',
     'Ein [[o.F]] km² großes Gebiet ist mit Schilf bewachsen. Anteile der Altersklassen: diesjährig [[o.q1]] %, 1–4 Jahre [[o.q2]] %, 5–9 Jahre [[o.q3]] %, '
     '10–14 Jahre [[o.q4]] %, der Rest ist mindestens 15 Jahre alt. Dieses älteste Schilf ist zu 50 % Bruchschilf. Wie groß ist die Fläche mit Bruchschilf?',
     'Anteil der ältesten Klasse = 100 % minus Summe der anderen.', '$[[o.F]] \\cdot [[o.rest]] \\cdot 0{,}5 = [[o.b1v]]$ km²')
T.gap('b2', 'FA 2.2',
      'Die Fläche, auf der im Winter Schilf geschnitten wird, betrug im Winter 2006/07 [[o.y0T]] km² und [[o.n]] Jahre später [[o.ynT]] km². Sie wird durch $A(j) = k \\cdot j + d$ '
      'modelliert ($j$ in Jahren, $j = 0$ im Winter 2006/07).\n\n'
      f'{GT} Es gilt $k \\approx$ **(1)** und $d =$ **(2)**.',
      '$d$ ist der Startwert, $k$ die Änderung pro Jahr.', '$k = \\frac{[[o.yn]] - [[o.y0]]}{[[o.n]]} \\approx [[o.kv]]$, $d = [[o.y0]]$')
V = []
b = 0.0172
for c, A, t, Lt, (q1, q2, q3, q4), F, (y0, yn, n) in grid([0.1, 0.17, 0.25, 0.3, 0.4], [0.08, 0.09, 0.096, 0.1, 0.12], [190, 198, 205, 210], [115.02, 115.04, 115.08],
                                                          [(8, 19, 8, 20), (10, 15, 12, 18), (6, 20, 10, 22), (9, 17, 11, 16)], [60, 70, 75, 80],
                                                          [(14.9, 11.1, 7), (15.6, 12.0, 6), (13.8, 10.4, 8), (16.2, 11.8, 7)], n=200):
    ht = 115.5 + A * math.sin(b * t - c)
    rest = (100 - q1 - q2 - q3 - q4) / 100
    k = (yn - y0) / n
    V.append(dict(m=dm(115.5), A=dm(A), c=dm(c), t=t, Lt=de(Lt), ht=dm(round(ht, 3)),
                  a1A=f'{de(round((math.pi + c) / b, 1))} Tage', a1B=f'{de(round((1.5 * math.pi + c) / b, 1))} Tage',
                  a1C=f'{de(round((0.5 * math.pi + c) / b, 1))} Tage', a1D=f'{de(round(c / b, 1))} Tage',
                  a2A=f'{de(round((ht - Lt) * 100, 1))} cm', a2B=f'{de(round((ht - Lt) * 10, 1))} cm', a2C=f'{de(round(A * 100, 1))} cm',
                  a2D=f'{de(round((ht - Lt) * 1000, 1))} cm',
                  F=F, q1=q1, q2=q2, q3=q3, q4=q4, rest=dm(rest), b1v=dm(round(F * rest * 0.5, 2)),
                  b1A=f'{de(round(F * rest * 0.5, 2))} km²', b1B=f'{de(round(F * rest, 2))} km²', b1C=f'{de(round(F * 0.5, 2))} km²',
                  b1D=f'{de(round(F * (1 - rest) * 0.5, 2))} km²',
                  y0=dm(y0), yn=dm(yn), y0T=de(y0), ynT=de(yn), n=n, kv=dm(round(k, 3)),
                  b2g1a=f'${dm(round(k, 3))}$', b2g1b=f'${dm(round(-k, 3))}$', b2g1c=f'${dm(round((yn - y0) / (n + 1), 3))}$',
                  b2g2a=f'${dm(y0)}$', b2g2b=f'${dm(yn)}$', b2g2c=f'${dm(round(y0 - yn, 1))}$'))
T.write(V)
