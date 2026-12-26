"""Altmatura BHS – Teil B BAfEP 2017–2020 und HAK 2021: Fundamentale Wechselwirkungen, Baumkronenpfad (2017-PT3),
Höhe der Wolkenuntergrenze (2018-PT1), Puppenrutsche (2018-PT3), Würfelspaß (2020-PT3), Puddingmischungen (HAK 2021-PT2).
Grafikteile werden durch Koordinaten, Beschreibungen oder Tabellen ersetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, linreg, gauss, r0, r1, r2, r3, r4
from t1lib import frac

seed(30130)
_m = lambda v: v if isinstance(v, str) else dm(v)
vec = lambda x, y: f'\\begin{{pmatrix}} {_m(x)} \\\\ {_m(y)} \\end{{pmatrix}}'
sd = math.radians

# ---------------------------------------------------------------- BAfEP 6 Fundamentale Wechselwirkungen (2017-PT3)
T = Alt('bhs-2017-PT3-B-BAFEP-fundamentale wechselwirkungen', 'wechselwirkungen-abhaengigkeiten-zehnerpotenzen-kraftvektoren', 'Fundamentale Wechselwirkungen: Abhängigkeiten, Zehnerpotenzen und Kräfte',
        ['teil b', 'formel', 'indirekte-proportionalitaet', 'zehnerpotenzen', 'vektoraddition'], grade=10, diff=2, mins=15)
T.context = 'In der Physik unterscheidet man vier fundamentale Wechselwirkungen; ihre Stärken unterscheiden sich um viele Zehnerpotenzen.'
T.mc('a1', 'A2 2.6', '[[o.law]] Welche Beschreibung der Graphen der beiden Abhängigkeiten ist richtig?',
     'Kommt eine Größe im Zähler (linear) vor, ist der Zusammenhang direkt proportional; steht sie quadratisch im Nenner, fällt der Graph und nähert sich der Achse.', '[[o.a1A]]')
T.mc('b1', 'A1 1.2', 'Die „elektromagnetische Wechselwirkung“ hat die Stärke $1$ und ist [[o.wort]]-mal so groß wie die „schwache Wechselwirkung“. Die Gravitation hat die Stärke $10^{[[o.g]]}$. Wie lautet die Stärke der schwachen Wechselwirkung als Zehnerpotenz, und um welchen Faktor ist sie stärker als die Gravitation?',
     'Schreiben Sie das Zahlwort als Zehnerpotenz (1 Milliarde = $10^9$). Beim Dividieren von Potenzen werden die Hochzahlen subtrahiert.', '[[o.b1A]]')
T.mc('c1', 'B-BAFEP 2.1', 'Auf ein Teilchen im Punkt $E$ wirken die Kräfte $\\vec{F}_1 = [[o.F1]]$ und $\\vec{F}_2 = [[o.F2]]$ (in N). Welcher Vektor beschreibt die Gesamtkraft, und wie groß ist ihr Betrag?',
     'Gesamtkraft = Summe der Kraftvektoren (koordinatenweise addieren); Betrag mit dem Satz des Pythagoras.', '[[o.c1A]]')
LAWS = [('Für den Betrag der Gravitationskraft zwischen zwei Körpern gilt $F = G \\cdot \\frac{m_1 \\cdot m_2}{r^2}$ ($G > 0$ konstant). Betrachtet werden $F$ in Abhängigkeit vom Abstand $r$ (bei konstanten Massen) und $F$ in Abhängigkeit von der Masse $m_1$ (bei konstanten $m_2$ und $r$).', 'F(r)', 'F(m_1)', 'inv2', 'lin'),
        ('Für den Betrag der Coulombkraft zwischen zwei Ladungen gilt $F = k \\cdot \\frac{Q_1 \\cdot Q_2}{r^2}$ ($k > 0$ konstant). Betrachtet werden $F$ in Abhängigkeit vom Abstand $r$ (bei konstanten Ladungen) und $F$ in Abhängigkeit von der Ladung $Q_1$ (bei konstanten $Q_2$ und $r$).', 'F(r)', 'F(Q_1)', 'inv2', 'lin'),
        ('Für die kinetische Energie gilt $E = \\frac{m \\cdot v^2}{2}$. Betrachtet werden $E$ in Abhängigkeit von der Geschwindigkeit $v$ (bei konstanter Masse) und $E$ in Abhängigkeit von der Masse $m$ (bei konstanter Geschwindigkeit).', 'E(v)', 'E(m)', 'quad', 'lin'),
        ('Für die Beleuchtungsstärke im Abstand $r$ von einer Lichtquelle mit der Lichtstärke $I$ gilt $B = \\frac{I}{r^2}$. Betrachtet werden $B$ in Abhängigkeit von $r$ (bei konstantem $I$) und $B$ in Abhängigkeit von $I$ (bei konstantem $r$).', 'B(r)', 'B(I)', 'inv2', 'lin'),
        ('Für den Druck eines Gases bei konstanter Temperatur gilt $p = \\frac{c}{V}$ ($c > 0$ konstant). Für die Fläche eines Kreises gilt $A = r^2 \\cdot \\pi$. Betrachtet werden $p$ in Abhängigkeit vom Volumen $V$ und $A$ in Abhängigkeit vom Radius $r$.', 'p(V)', 'A(r)', 'inv', 'quad')]
DESC = {'inv2': 'eine fallende Kurve, die sich beiden Achsen nähert (indirekt proportional zum Quadrat)', 'inv': 'eine fallende Kurve, die sich beiden Achsen nähert (indirekt proportional)',
        'lin': 'eine steigende Gerade durch den Ursprung (direkt proportional)', 'quad': 'eine steigende Parabelhälfte durch den Ursprung (quadratisch)',
        'lind': 'eine fallende Gerade', 'const': 'eine waagrechte Gerade'}
WORT = [('10000 Milliarden', 13), ('100 Milliarden', 11), ('eine Billion', 12), ('10 Millionen', 7), ('100 Millionen', 8)]
V = []
for (law, g1, g2, t1, t2), (wort, ex), gv, (F1, F2) in grid(LAWS, WORT, [-39, -36, -40, -38], [((3, 1), (1, 2)), ((2, -1), (2, 3)), ((4, 0), (-1, 3)), ((1, 3), (3, -1)), ((-2, 2), (5, 2))]):
    others = [k for k in DESC if k not in (t1, t2)]
    o = dict(law=law, wort=wort, g=gv, F1=vec(*F1), F2=vec(*F2))
    s = f'${g1}$: {DESC[t1]}; ${g2}$: {DESC[t2]}'
    w1 = f'${g1}$: {DESC[t2]}; ${g2}$: {DESC[t1]}'
    w2 = f'${g1}$: {DESC[R.choice(others)]}; ${g2}$: {DESC[t2]}'
    w3 = f'${g1}$: {DESC[t1]}; ${g2}$: {DESC[R.choice([k for k in others if k != t2])]}'
    if len({s, w1, w2, w3}) < 4:
        continue
    fac = ex - (-gv) if False else (-ex) - gv
    Fs = (F1[0] + F2[0], F1[1] + F2[1])
    o.update(a1A=s, a1B=w1, a1C=w2, a1D=w3,
             b1A=f'$10^{{{-ex}}}$; um den Faktor $10^{{{fac}}}$', b1B=f'$10^{{{ex}}}$; um den Faktor $10^{{{ex - gv}}}$', b1C=f'$10^{{{-ex}}}$; um den Faktor $10^{{{-ex + gv}}}$' if -ex + gv != fac else f'$10^{{{-ex}}}$; um den Faktor $10^{{{fac + 1}}}$',
             b1D=f'$10^{{{-ex}}}$; um den Faktor ${fac}$',
             c1A=f'$\\vec{{F}} = {vec(*Fs)}$; $|\\vec{{F}}| \\approx {r2(math.hypot(*Fs))}$ N', c1B=f'$\\vec{{F}} = {vec(*Fs)}$; $|\\vec{{F}}| \\approx {r2(math.hypot(*F1) + math.hypot(*F2))}$ N',
             c1C=f'$\\vec{{F}} = {vec(F1[0] - F2[0], F1[1] - F2[1])}$; $|\\vec{{F}}| \\approx {r2(math.hypot(F1[0] - F2[0], F1[1] - F2[1]))}$ N', c1D=f'$\\vec{{F}} = {vec(*Fs)}$; $|\\vec{{F}}| = {abs(Fs[0]) + abs(Fs[1])}$ N')
    if o['c1A'] == o['c1B']:
        o['c1B'] = f'$\\vec{{F}} = {vec(Fs[1], Fs[0])}$; $|\\vec{{F}}| \\approx {r2(math.hypot(*Fs))}$ N'
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- BAfEP 7 Baumkronenpfad (2017-PT3)
T = Alt('bhs-2017-PT3-B-BAFEP-baumkronenpfad', 'baumkronenpfad-gefaelle-einhuellende-polynom-4-grades', 'Baumkronenpfad: Gefälle, gedämpfte Schwingung und Höhenprofil',
        ['teil b', 'steigung', 'exponentialfunktion', 'polynomfunktion', 'gleichungssystem'], grade=12, diff=3, mins=20)
T.context = 'Ein Baumkronenpfad ist eine Brückenstrecke durch die Kronen eines Waldes. Auf einem Schild stehen Angaben zu Gefälle, Schwingung und maximaler Höhe.'
T.mc('a1', 'A2 2.12', 'Der Pfad wird vereinfacht als geradlinig angenommen und hat ein Gefälle von [[o.p]] %. Die horizontale Entfernung zwischen Start- und Endpunkt beträgt [[o.L]] m. Wie groß sind der Höhenunterschied und der Neigungswinkel?',
     'Gefälle in Prozent = Höhenunterschied : horizontale Entfernung · 100; Neigungswinkel $\\alpha = \\arctan(\\frac{p}{100})$.', '[[o.a1A]]')
T.mc('b1', 'A3 3.5', 'Die Auslenkung einer Stelle des Pfads schwingt gedämpft auf und ab. Die „Einhüllende“ ist $f(t) = c \\cdot a^t$ ($t$ in s, $f(t)$ in m); sie verläuft durch die Punkte $(0 \\mid [[o.c]])$ und $([[o.t1]] \\mid [[o.y1]])$. Wie groß sind $c$ und $a$, und warum gilt $0 < a < 1$?',
     '$c = f(0)$; $a$ aus $f(t_1) = c \\cdot a^{t_1}$. Eine Exponentialfunktion mit $c > 0$ ist genau für $0 < a < 1$ streng monoton fallend.', '[[o.b1A]]')
T.mc('c1', 'B-BAFEP 4.1', 'Das Höhenprofil soll durch $h(x) = a x^4 + b x^3 + c x^2 + d x + e$ beschrieben werden ($x$ … horizontale Entfernung vom Start in m, $h(x)$ … Höhe über Grund in m). Im Start- und im Endpunkt ($x = [[o.L2]]$) ist die Höhe $0$ m, bei $x = [[o.x1]]$ beträgt sie [[o.y1h]] m, und die maximale Höhe von [[o.H]] m wird bei $x = [[o.xm]]$ erreicht. Welches Gleichungssystem beschreibt diese Bedingungen?',
     'Jede Angabe liefert eine Gleichung; „maximale Höhe bei $x_m$“ liefert zwei: $h(x_m) = H$ und $h\'(x_m) = 0$.', '[[o.c1A]]')
V = []
for (p, L), (c, t1, q), (L2, x1, y1h, H, xm) in grid([(8, 160), (6, 150), (10, 120), (5, 200), (12, 90), (7, 140)], [(0.2, 4, 0.7), (0.18, 3, 0.6), (0.15, 5, 0.8), (0.25, 2, 0.5), (0.12, 4, 0.75)],
                                                     [(160, 40, 8, 10, 90), (150, 30, 6, 9, 80), (200, 50, 7, 12, 110), (120, 20, 5, 8, 70)]):
    dh = p / 100 * L
    al = math.degrees(math.atan(p / 100))
    y1 = round(c * q ** t1, 4)
    a = (y1 / c) ** (1 / t1)
    eq = lambda items: '; '.join(items)
    ok = eq([f'$h(0) = 0$', f'$h({L2}) = 0$', f'$h({x1}) = {y1h}$', f'$h({xm}) = {H}$', f"$h'({xm}) = 0$"])
    w1 = eq([f'$h(0) = 0$', f'$h({L2}) = 0$', f'$h({x1}) = {y1h}$', f'$h({xm}) = {H}$', f"$h''({xm}) = 0$"])
    w2 = eq([f'$h(0) = 0$', f'$h({L2}) = 0$', f'$h({x1}) = {y1h}$', f"$h'({xm}) = {H}$", f"$h'(0) = 0$"])
    w3 = eq([f'$h(0) = 0$', f'$h({L2}) = 0$', f'$h({y1h}) = {x1}$', f'$h({xm}) = {H}$', f"$h'({xm}) = 0$"])
    V.append(dict(p=p, L=L, c=dm(c), t1=t1, y1=dm(y1), L2=L2, x1=x1, y1h=y1h, H=H, xm=xm,
                  a1A=f'Höhenunterschied {de(round(dh, 2))} m; Neigungswinkel $\\approx {r2(al)}°$', a1B=f'Höhenunterschied {de(round(dh, 2))} m; Neigungswinkel $\\approx {r2(p)}°$',
                  a1C=f'Höhenunterschied {de(round(L / p, 2))} m; Neigungswinkel $\\approx {r2(al)}°$', a1D=f'Höhenunterschied {de(round(dh, 2))} m; Neigungswinkel $\\approx {r2(math.degrees(math.atan(100 / p)))}°$',
                  b1A=f'$c = {dm(c)}$, $a \\approx {r3(a)}$; da die Einhüllende fällt (die Auslenkung nimmt ab), muss $0 < a < 1$ gelten.',
                  b1B=f'$c = {dm(c)}$, $a \\approx {r3(a)}$; da $c$ kleiner als 1 ist, muss auch $a$ kleiner als 1 sein.',
                  b1C=f'$c = {dm(c)}$, $a \\approx {r3(1 / a)}$; da die Einhüllende fällt (die Auslenkung nimmt ab), muss $0 < a < 1$ gelten.',
                  b1D=f'$c = {dm(y1)}$, $a \\approx {r3(a)}$; da die Einhüllende fällt (die Auslenkung nimmt ab), muss $0 < a < 1$ gelten.',
                  c1A=ok, c1B=w1, c1C=w2, c1D=w3))
T.write(V)

# ---------------------------------------------------------------- BAfEP 8 Höhe der Wolkenuntergrenze (2018-PT1)
T = Alt('bhs-2018-PT1-B-BAFEP-höhe der wolkenuntergrenze', 'wolkenuntergrenze-tangens-zehnerpotenzen-sinussatz', 'Höhe der Wolkenuntergrenze: Höhenwinkel, Lichtlaufzeit und Sinussatz',
        ['teil b', 'trigonometrie', 'zehnerpotenzen', 'sinussatz'], grade=11, diff=3, mins=20)
T.context = 'Die Höhe der Wolkenuntergrenze kann auf verschiedene Arten näherungsweise bestimmt werden.'
T.mc('a1', 'A2 2.12', 'Ein Scheinwerfer im Punkt $P$ einer horizontalen Ebene strahlt senkrecht nach oben und erzeugt auf der Wolkenuntergrenze in der Höhe $h$ den Lichtfleck $L$. Von einem anderen Punkt $Q$ der Ebene aus wird $L$ unter dem Höhenwinkel $\\alpha$ gesehen; die Strecke $\\overline{PQ}$ wird gemessen. Mit welcher Formel berechnet man $h$, und wie groß ist $h$ für $\\overline{PQ} = [[o.pq]]$ m und $\\alpha = [[o.al1]]°$?',
     'Im rechtwinkeligen Dreieck $PQL$ (rechter Winkel bei $P$) ist $h$ die Gegenkathete und $\\overline{PQ}$ die Ankathete von $\\alpha$.', '[[o.a1A]]')
T.mc('b1', 'A1 1.2', 'Ein Ceilometer bestimmt die Höhe aus der Lichtlaufzeit: $h = \\frac{c \\cdot t}{2}$ mit $c \\approx 300\\,000\\,000$ m/s. Das Gerät misst eine Lichtlaufzeit von [[o.t]] μs. Mit welchem Ausdruck wird $h$ in Metern korrekt ermittelt?',
     '$1\\,\\mu\\text{s} = 10^{-6}$ s; $300\\,000\\,000 = 3 \\cdot 10^8$.', '[[o.b1A]]')
T.mc('c1', 'B-BAFEP 2.2', 'Eine Wolke $C$ wirft ihren Schatten in den Punkt $B$ des Erdbodens; die parallelen Sonnenstrahlen fallen unter $\\beta = [[o.be]]°$ gegen die Horizontale ein. Der Punkt $A$ liegt auf derselben Geraden am Boden [[o.s]] m weiter von der Wolke entfernt als $B$. Von $A$ aus wird $C$ unter dem Höhenwinkel [[o.ga]]° gesehen, sodass $\\sphericalangle ACB = [[o.al]]°$ gilt. Wie groß sind $\\overline{BC}$ und die Höhe $h$ der Wolke?',
     'Sinussatz im Dreieck $ABC$: $\\frac{\\overline{BC}}{\\sin(\\sphericalangle BAC)} = \\frac{\\overline{AB}}{\\sin(\\sphericalangle ACB)}$; dann $h = \\overline{BC} \\cdot \\sin(\\beta)$.', '[[o.c1A]]')
V = []
for (pq, al), t, (be, al2, s) in grid([(150, 72), (200, 65), (120, 78), (250, 58), (180, 70), (300, 55)], [10, 4, 6, 8, 12], [(30, 4, 150), (35, 5, 200), (25, 3, 120), (40, 6, 180), (32, 4, 250)]):
    h = pq * math.tan(sd(al))
    hv = 3e8 * t * 1e-6 / 2
    ga = be - al2
    bc = s * math.sin(sd(ga)) / math.sin(sd(al2))
    hh = bc * math.sin(sd(be))
    ok = f'$\\frac{{3 \\cdot 10^8 \\cdot {t} \\cdot 10^{{-6}}}}{{2}}$ (also {et(hv, 0)} m)'
    w = [f'$\\frac{{300 \\cdot 10^{{-6}} \\cdot {t} \\cdot 10^{{-6}}}}{{2}}$', f'$\\frac{{300 \\cdot 10^6 \\cdot {t} \\cdot 10^{{-9}}}}{{2}}$', f'$\\frac{{3 \\cdot 10^8 \\cdot {t} \\cdot 10^{{6}}}}{{2}}$', f'$\\frac{{3 \\cdot 10^{{-8}} \\cdot {t} \\cdot 10^{{-6}}}}{{2}}$']
    w = R.sample(w, 3)
    V.append(dict(pq=pq, al1=al, t=t, be=be, ga=ga, al=al2, s=s,
                  a1A=f'$h = \\overline{{PQ}} \\cdot \\tan(\\alpha)$; $h \\approx {r1(h)}$ m', a1B=f'$h = \\overline{{PQ}} \\cdot \\sin(\\alpha)$; $h \\approx {r1(pq * math.sin(sd(al)))}$ m',
                  a1C=f'$h = \\frac{{\\overline{{PQ}}}}{{\\tan(\\alpha)}}$; $h \\approx {r1(pq / math.tan(sd(al)))}$ m', a1D=f'$h = \\frac{{\\overline{{PQ}}}}{{\\cos(\\alpha)}}$; $h \\approx {r1(pq / math.cos(sd(al)))}$ m',
                  b1A=ok, b1B=w[0], b1C=w[1], b1D=w[2],
                  c1A=f'$\\overline{{BC}} \\approx {r0(bc)}$ m; $h \\approx {r0(hh)}$ m', c1B=f'$\\overline{{BC}} \\approx {r0(bc)}$ m; $h \\approx {r0(bc * math.cos(sd(be)))}$ m',
                  c1C=f'$\\overline{{BC}} \\approx {r0(s * math.sin(sd(al2)) / math.sin(sd(ga)))}$ m; $h \\approx {r0(s * math.sin(sd(al2)) / math.sin(sd(ga)) * math.sin(sd(be)))}$ m',
                  c1D=f'$\\overline{{BC}} \\approx {r0(s * math.sin(sd(180 - be)) / math.sin(sd(al2)))}$ m; $h \\approx {r0(s * math.sin(sd(180 - be)) / math.sin(sd(al2)) * math.sin(sd(be)))}$ m'))
T.write(V)

# ---------------------------------------------------------------- BAfEP 8 Puppenrutsche (2018-PT3)
T = Alt('bhs-2018-PT3-B-BAFEP-puppenrutsche', 'puppenrutsche-polynom-3-grades-wendestelle', 'Puppenrutsche: Polynom 3. Grades, steilste Stelle und Extrempunkte',
        ['teil b', 'polynomfunktion', 'gleichungssystem', 'wendestelle', 'extremstellen'], grade=12, diff=3, mins=15)
T.context = 'Das seitliche Profil von Spielzeugrutschen wird durch Polynomfunktionen 3. Grades modelliert ($x$ und Funktionswerte in cm).'
T.mc('a1', 'B-BAFEP 4.1', 'Das Profil einer Puppenrutsche wird durch $f(x) = a x^3 + b x^2 + c x + d$ mit $0 \\leq x \\leq [[o.L]]$ beschrieben. Der Graph hat bei $x = 0$ und bei $x = [[o.L]]$ jeweils eine horizontale Tangente; es gilt $f(0) = [[o.y0]]$ und $f([[o.L]]) = [[o.yL]]$. Welches Gleichungssystem liefert die Koeffizienten?',
     '„Horizontale Tangente“ bedeutet $f\' = 0$ an dieser Stelle; dazu kommen die beiden Punktbedingungen.', '[[o.a1A]]')
T.mc('b1', 'A4 4.4', 'Eine andere Rutsche wird durch $g(x) = \\frac{1}{[[o.k]]} \\cdot (x^3 - [[o.b3]] x^2 + [[o.c0]])$ mit $0 \\leq x \\leq [[o.L2]]$ beschrieben. An welcher Stelle ist die Rutsche am steilsten?',
     'Die Steigung $g\'$ ist dort betragsmäßig am größten, wo $g\'\' = 0$ ist (Wendestelle).', '$x = [[o.xw]]$')
T.mc('b2', 'A3 3.4', 'Warum kann der Graph einer Polynomfunktion 3. Grades höchstens 2 Extrempunkte haben?',
     'Extremstellen sind Nullstellen der ersten Ableitung.', '[[o.b2A]]')
V = []
for (L, y0, yL), (m, k) in grid([(24, 16, 2), (30, 20, 0), (20, 14, 1), (36, 24, 3), (28, 18, 2)], [(6, 108), (4, 32), (8, 256), (5, 62.5), (3, 13.5), (10, 500)]):
    eq = lambda its: '; '.join(its)
    ok = eq([f'$f(0) = {y0}$', f'$f({L}) = {yL}$', "$f'(0) = 0$", f"$f'({L}) = 0$"])
    w1 = eq([f'$f(0) = {y0}$', f'$f({L}) = {yL}$', "$f''(0) = 0$", f"$f''({L}) = 0$"])
    w2 = eq([f'$f(0) = 0$', f'$f({L}) = {yL}$', "$f'(0) = 0$", f"$f'({L}) = 0$"]) if y0 != 0 else eq([f'$f(0) = {y0}$', f'$f({L}) = {yL}$', "$f'(0) = 0$", f"$f'({L // 2}) = 0$"])
    w3 = eq([f'$f(0) = {y0}$', f'$f({yL}) = {L}$', "$f'(0) = 0$", f"$f'({L}) = 0$"])
    c0 = 4 * m ** 3
    kk = dm(k) if isinstance(k, float) else k
    V.append(dict(L=L, y0=y0, yL=yL, k=kk, b3=3 * m, c0=c0, L2=2 * m, xw=m, a1A=ok, a1B=w1, a1C=w2, a1D=w3,
                  b1A=f'$x = {m}$', b1B=f'$x = {2 * m}$', b1C='$x = 0$', b1D=f'$x = {dm(m / 2)}$' if m % 2 else f'$x = {m // 2}$',
                  b2A='Die erste Ableitung ist eine Polynomfunktion 2. Grades und hat daher höchstens 2 Nullstellen.',
                  b2B='Die zweite Ableitung ist eine lineare Funktion und hat daher höchstens 2 Nullstellen.',
                  b2C='Eine Polynomfunktion 3. Grades hat höchstens 3 Nullstellen, und zwischen zwei Nullstellen liegt höchstens ein Extrempunkt.',
                  b2D='Die erste Ableitung ist eine Polynomfunktion 4. Grades und hat daher höchstens 2 Nullstellen.'))
T.write(V)

# ---------------------------------------------------------------- BAfEP 8 Würfelspaß (2020-PT3)
T = Alt('bhs-2020-PT3-B-BAFEP-würfelspaß', 'wuerfelspass-laplace-binomial-erwartungswert-mengen', 'Würfelspaß: Laplace-Wahrscheinlichkeiten, Erwartungswert und Mengen',
        ['teil b', 'laplace', 'binomialverteilung', 'erwartungswert', 'mengen'], grade=10, diff=2, mins=20)
T.context = 'Würfelspaß wird mit fairen Spielwürfeln gespielt (Augenzahlen 1 bis 6 gleich wahrscheinlich). Die Spieler/innen müssen Aufträge erfüllen.'
T.mc('a1', 'A5 5.3', 'Auftrag [[o.n1]]: [[o.d1]] Auftrag [[o.n2]]: [[o.d2]] Wie groß sind die beiden Wahrscheinlichkeiten, die Aufträge zu erfüllen?',
     'Zählen Sie die günstigen unter den 36 gleich wahrscheinlichen Ergebnispaaren.', '[[o.a1A]]')
T.mc('b1', 'B-BAFEP 5.2', 'Auftrag „Nur nicht [[o.z]]“: Es werden [[o.n]] Würfel gleichzeitig geworfen. Zeigt kein Würfel die Augenzahl [[o.z]], erhält man [[o.M]] Punkte; für jeden Würfel mit Augenzahl [[o.z]] werden [[o.d]] Punkte abgezogen. $X$ ist die Anzahl der Würfel mit Augenzahl [[o.z]]. Wie groß sind $P(X = 1)$ und der Erwartungswert der erreichten Punkte?',
     '$X$ ist binomialverteilt mit $n$ Würfeln und $p = \\frac{1}{6}$. Punkte $= M - d \\cdot X$, also $E(\\text{Punkte}) = M - d \\cdot E(X)$.', '[[o.b1A]]')
T.mc('c1', 'B-BAFEP 1.1', 'Für sechs Aufträge ist bekannt: [[o.tab]] Dabei ist $A$ die Menge der Aufträge, bei denen alle mitspielen, $B$ die Menge derer mit mehreren Würfeln und $C$ die Menge derer mit mehreren erlaubten Würfen. Welche Aufträge liegen in $[[o.expr]]$?',
     'Prüfen Sie für jeden Auftrag die Zugehörigkeit zu $A$, $B$ und $C$ und wenden Sie die Mengenoperationen an.', '[[o.c1A]]')
PAIRS = list(itertools.product(range(1, 7), repeat=2))
TASKS = [('„Größer“', 'Ein Würfel wird 2-mal geworfen; erfüllt, wenn die 2. Augenzahl größer als die 1. ist.', lambda a, b: b > a),
         ('„Kleiner“', 'Ein Würfel wird 2-mal geworfen; erfüllt, wenn die 2. Augenzahl kleiner als die 1. ist.', lambda a, b: b < a),
         ('„Pasch“', 'Zwei Würfel werden geworfen; erfüllt, wenn beide dieselbe Augenzahl zeigen.', lambda a, b: a == b),
         ('„Sieben“', 'Zwei Würfel werden geworfen; erfüllt, wenn die Augensumme 7 ist.', lambda a, b: a + b == 7),
         ('„Acht“', 'Zwei Würfel werden geworfen; erfüllt, wenn die Augensumme 8 ist.', lambda a, b: a + b == 8),
         ('„Zehn plus“', 'Zwei Würfel werden geworfen; erfüllt, wenn die Augensumme mindestens 10 ist.', lambda a, b: a + b >= 10),
         ('„Doppelt“', 'Zwei Würfel werden geworfen; erfüllt, wenn eine Augenzahl doppelt so groß wie die andere ist.', lambda a, b: a == 2 * b or b == 2 * a)]
NAMES = ['„Tempo“', '„Glück“', '„Zickzack“', '„Turm“', '„Joker“', '„Finale“']
EXPR = [('C \\setminus (A \\cup B)', lambda a, b, c: c and not a and not b), ('A \\cap C', lambda a, b, c: a and c), ('B \\setminus C', lambda a, b, c: b and not c), ('(A \\cup B) \\cap C', lambda a, b, c: (a or b) and c), ('B \\cap C', lambda a, b, c: b and c)]
def four_(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))}


fq = lambda q: f'$\\frac{{{q.numerator}}}{{{q.denominator}}}$' if q.denominator != 1 else f'${q.numerator}$'
V = []
for (t1, t2), (n, M, d, z), (ex, fe) in grid([p for p in itertools.permutations(TASKS, 2)], [(5, 10, 2, 2), (4, 12, 3, 6), (6, 12, 2, 1), (5, 15, 3, 5), (4, 8, 2, 3), (6, 18, 3, 4)], EXPR):
    q1 = Fr(sum(t1[2](a, b) for a, b in PAIRS), 36)
    q2 = Fr(sum(t2[2](a, b) for a, b in PAIRS), 36)
    if q1 == q2:
        continue
    p1 = n * (1 / 6) * (5 / 6) ** (n - 1)
    E = M - d * n / 6
    mem = [(R.random() < 0.5, R.random() < 0.5, R.random() < 0.5) for _ in NAMES]
    res = [nm for nm, (a, b, c) in zip(NAMES, mem) if fe(a, b, c)]
    if not res or len(res) == len(NAMES):
        continue
    yn = lambda v: 'ja' if v else 'nein'
    tab = '; '.join(f'{nm}: $A$ {yn(a)}, $B$ {yn(b)}, $C$ {yn(c)}' for nm, (a, b, c) in zip(NAMES, mem)) + '.'
    alt = []
    for ex2, fe2 in EXPR:
        r2_ = [nm for nm, (a, b, c) in zip(NAMES, mem) if fe2(a, b, c)]
        if r2_ and r2_ != res:
            alt.append(', '.join(r2_))
    alt += [', '.join(nm for nm in NAMES if nm not in res)]
    alt = list(dict.fromkeys(x for x in alt if x and x != ', '.join(res)))
    if len(alt) < 3:
        continue
    al3 = R.sample(alt, 3)
    V.append(dict(n1=t1[0], d1=t1[1], n2=t2[0], d2=t2[1], z=z, n=n, M=M, d=d, tab=tab, expr=ex,
                  **{k.replace('a1', 'a1'): v for k, v in (lambda o: o if o else {})(four_(f'{t1[0]}: {fq(q1)}; {t2[0]}: {fq(q2)}', [f'{t1[0]}: {fq(q2)}; {t2[0]}: {fq(q1)}', f'{t1[0]}: {fq(1 - q1)}; {t2[0]}: {fq(q2)}', f'{t1[0]}: {fq(q1)}; {t2[0]}: {fq(1 - q2)}', f'{t1[0]}: {fq(q1 + Fr(1, 36))}; {t2[0]}: {fq(q2 + Fr(1, 36))}'])).items()},
                  b1A=f'$P(X = 1) \\approx {r4(p1)}$; Erwartungswert $\\approx {r2(E)}$ Punkte', b1B=f'$P(X = 1) \\approx {r4(1 / 6)}$; Erwartungswert $\\approx {r2(E)}$ Punkte',
                  b1C=f'$P(X = 1) \\approx {r4(p1)}$; Erwartungswert $\\approx {r2(d * n / 6)}$ Punkte', b1D=f'$P(X = 1) \\approx {r4(p1)}$; Erwartungswert $\\approx {r2(M - n / 6)}$ Punkte',
                  c1A=', '.join(res), c1B=al3[0], c1C=al3[1], c1D=al3[2]))
T.write(V)

# ---------------------------------------------------------------- HAK 7 Puddingmischungen (2021-PT2)
T = Alt('bhs-2021-PT2-B-HAK-puddingmischungen', 'puddingmischungen-gozinto-bedarf-gesamtbedarfsvektor', 'Puddingmischungen: Gozinto-Graph, Bedarfsmatrizen und Gesamtbedarf',
        ['teil b', 'matrizen', 'gozinto', 'produktionsprozess', 'prozent'], grade=11, diff=3, mins=20)
T.context = 'Aus reinem Schokoladepudding $S$ und reinem Vanillepudding $V$ (in Litern) werden die Mischsorten $M_1$ und $M_2$ (in Bechern) hergestellt und in Klein- ($K$) und Großpackungen ($G$) verkauft.'
T.mc('a1', ['B-HAK 2.3', 'A1 1.5'], 'Ein Becher $M_1$ enthält [[o.s1]] L $S$ und [[o.v1]] L $V$, ein Becher $M_2$ enthält [[o.s2]] L $S$ und [[o.v2]] L $V$. Eine Kleinpackung enthält [[o.k1]] Becher $M_1$ und [[o.k2]] Becher $M_2$, eine Großpackung [[o.g1]] Becher $M_1$ und [[o.g2]] Becher $M_2$. Wie groß ist der Anteil an Schokoladepudding in einem Becher $M_1$, und wie viel $S$ und $V$ benötigt man für [[o.nk]] Klein- und [[o.ng]] Großpackungen?',
     'Anteil = Schokolade : Gesamtinhalt. Zuerst die Becher je Sorte bestimmen (Bedarfsmatrix Packungen), dann die Puddingmengen (Bedarfsmatrix Mischsorten).', '[[o.a1A]]')
T.mc('b1', 'B-HAK 2.1', 'Der Gesamtbedarfsvektor $\\vec{x}$ gibt die benötigten Mengen in der Reihenfolge $S, V, M_1, M_2, K, G$ an. Für eine bestimmte Nachfrage gilt $\\vec{x}_1 = [[o.x1]]$. Was bedeutet der Eintrag [[o.e]], und wie wirkt sich eine zusätzliche direkte Nachfrage nach [[o.add]] L reinem Schokoladepudding auf $\\vec{x}_1$ aus?',
     'Jeder Eintrag ist die insgesamt benötigte Menge des jeweiligen Produkts. Reiner Schokoladepudding wird für kein anderes Produkt aus anderen Produkten hergestellt.', '[[o.b1A]]')
T.mc('c1', 'B-HAK 2.2', 'Aus [[o.a]] reinen Puddingsorten werden [[o.b]] Mischsorten produziert, die in [[o.c]] Packungsgrößen abgepackt werden. Die quadratische Matrix $B$ beschreibt alle Produktionsverflechtungen. Wie viele Zeilen und wie viele Elemente hat $B$?',
     'Eine quadratische Verflechtungsmatrix hat für jedes Produkt eine Zeile und eine Spalte.', '[[o.c1A]]')
V = []
for (s1, v1, s2, v2), (k1, k2, g1, g2), (nk, ng), (a, b, c) in grid([(0.18, 0.07, 0.11, 0.14), (0.2, 0.05, 0.1, 0.15), (0.15, 0.1, 0.08, 0.17), (0.21, 0.04, 0.12, 0.13)],
                                                                    [(1, 1, 4, 2), (2, 1, 4, 3), (1, 2, 3, 3)], [(300, 200), (250, 150), (400, 100), (500, 250)], [(2, 2, 2), (3, 4, 2), (2, 3, 3), (4, 3, 2)]):
    m1 = k1 * nk + g1 * ng
    m2 = k2 * nk + g2 * ng
    S = s1 * m1 + s2 * m2
    Vv = v1 * m1 + v2 * m2
    pc = s1 / (s1 + v1) * 100
    nk2, ng2 = nk // 3 + 50, ng // 2 + 100
    m1b, m2b = k1 * nk2 + g1 * ng2, k2 * nk2 + g2 * ng2
    Sb, Vb = round(s1 * m1b + s2 * m2b), round(v1 * m1b + v2 * m2b)
    x1 = [Sb, Vb, m1b, m2b, nk2, ng2]
    idx = R.choice([2, 3])
    e = x1[idx]
    name = '$M_1$' if idx == 2 else '$M_2$'
    add = R.choice([100, 50, 80])
    nr = a + b + c
    V.append(dict(s1=de(s1), v1=de(v1), s2=de(s2), v2=de(v2), k1=k1, k2=k2, g1=g1, g2=g2, nk=nk, ng=ng, x1='\\begin{pmatrix} ' + ' \\\\ '.join(str(v) for v in x1) + ' \\end{pmatrix}', e=e, add=add, a=a, b=b, c=c,
                  a1A=f'Anteil $\\approx {r1(pc)}\\,\\%$; {de(round(S, 2))} L $S$ und {de(round(Vv, 2))} L $V$', a1B=f'Anteil $\\approx {r1(s1 / (s1 + s2) * 100)}\\,\\%$; {de(round(S, 2))} L $S$ und {de(round(Vv, 2))} L $V$',
                  a1C=f'Anteil $\\approx {r1(pc)}\\,\\%$; {de(round(s1 * (nk + ng) + s2 * (nk + ng), 2))} L $S$ und {de(round(v1 * (nk + ng) + v2 * (nk + ng), 2))} L $V$',
                  a1D=f'Anteil $\\approx {r1(pc)}\\,\\%$; {de(round(s1 * m1 + v1 * m2, 2))} L $S$ und {de(round(s2 * m1 + v2 * m2, 2))} L $V$',
                  b1A=f'Insgesamt werden {e} Becher {name} benötigt; nur der erste Eintrag erhöht sich um {add} (auf {Sb + add}), alle anderen bleiben gleich.',
                  b1B=f'Insgesamt werden {e} Becher {name} benötigt; alle Einträge erhöhen sich um {add}.',
                  b1C=f'Für jede Packung werden {e} Becher {name} benötigt; nur der erste Eintrag erhöht sich um {add} (auf {Sb + add}), alle anderen bleiben gleich.',
                  b1D=f'Insgesamt werden {e} Becher {name} benötigt; die Einträge für $S$, $M_1$ und $M_2$ erhöhen sich.',
                  c1A=f'{nr} Zeilen und {nr * nr} Elemente', c1B=f'{nr} Zeilen und {a * b * c} Elemente' if a * b * c != nr * nr else f'{nr} Zeilen und {2 * nr} Elemente',
                  c1C=f'{a + b} Zeilen und {nr * nr} Elemente', c1D=f'{nr} Zeilen und {2 * nr} Elemente' if 2 * nr != nr * nr else f'{nr} Zeilen und {nr + 1} Elemente'))
T.write(V)
