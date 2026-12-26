"""Altmatura BHS – Teil B 2018-PT3, Teile ohne SRDP-Gegenstück: Bastelarbeit im Kindergarten BAfEP (a, b, c), Sinusfunktionen HTL (b),
Staudamm BAfEP (a1, a2, b2; HTL-Fassung ist Teilmenge)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid

seed(32144)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Bastelarbeit (BAfEP)
T = Alt('bhs-2018-PT3-B-BAFEP-bastelarbeit im kindergarten', 'bastelarbeit-katzenkopf-modelliermasse-packungen-schachtel', 'Bastelarbeit im Kindergarten: Begrenzungslinien, Packungen Modelliermasse und Schachtelmaße',
        ['teil b', 'polynomfunktion', 'flaeche-zwischen-kurven', 'volumen', 'extremwert'], grade=12, diff=2, mins=20)
T.context = 'Katzenköpfe aus Modelliermasse werden mit einer Ausstechform gestaltet. Ihre Begrenzungslinien werden durch $f(x) = -0{,}5 x^4 + 1{,}8 x^2 + 5$ und $g(x) = 0{,}8 x^2 + 1$ beschrieben ($x$, $f(x)$, $g(x)$ in cm); die Graphen schneiden einander bei $x = -2$ und $x = 2$.'
T.mc('a', ['B-BAFEP 3.1', 'A3 3.4'], 'Warum beschreibt der Graph von $f$ die obere und der Graph von $g$ die untere Begrenzungslinie (und nicht umgekehrt)?', 'Funktionswerte an einer Stelle zwischen den Schnittstellen vergleichen.', '[[o.aA]]')
T.mc('b1', 'A2 2.10', 'Eine quaderförmige Packung Modelliermasse misst [[o.B]] mm × [[o.Tt]] mm × [[o.H]] mm. Wie groß ist ihr Volumen?', '1 cm = 10 mm', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 3.1', 'A4 4.8'], 'Jedes Kind sticht einen [[o.d]] cm dicken Katzenkopf aus. Wie viele Packungen braucht man mindestens für [[o.n]] Kinder?', 'Fläche $A = \\int_{-2}^{2} (f(x) - g(x))\\,dx$, dann Volumen $= A \\cdot$ Dicke.', '[[o.b2A]]')
T.mc('c', ['B-BAFEP 3.1', 'A4 4.3'], 'Jeder Katzenkopf wird in eine Schachtel mit rechteckiger Grundfläche gelegt; eine Seite ist 4 cm lang. Wie lang muss die andere Seite mindestens sein?', 'Höchster Punkt von $f$ minus tiefster Punkt von $g$', '[[o.cA]]')
V = []
A = 2 * (-0.1 * 32 + 8 / 3 + 8)
fmax = -0.5 * 1.8 ** 2 + 1.8 * 1.8 + 5
for (B, Tt, H), d, n in grid([(95, 25, 200), (80, 30, 150), (100, 20, 180), (90, 40, 120), (60, 50, 100)], [1, 1.5, 2, 2.5], [18, 20, 22, 24, 25, 28]):
    Vp = B * Tt * H / 1000
    o = dict(B=B, Tt=Tt, H=H, d=de(d), n=n)
    cc = lambda x: f'${dm(round(x, 1))}$ cm³'
    o.update(four('b1', cc(Vp), [cc(Vp * 10), cc(Vp / 10), cc(Vp * 1000), cc(Vp * 100)]))
    need = n * A * d
    k = math.ceil(need / Vp)
    alts = [math.floor(need / Vp), k + 1, math.ceil(n * A / Vp), math.ceil(n * 2 * 4.2 * d / Vp), math.ceil(n * 16 * d / Vp)]
    pk = lambda x: f'{x} Packung' + ('' if x == 1 else 'en')
    fb = four('b2', pk(k), [pk(x) for x in alts if x > 0 and x != k] + [pk(k + 2)])
    if not fb or k < 1:
        continue
    o.update(fb)
    o.update(four('a', '$f(0) = 5 > g(0) = 1$: Zwischen den Schnittstellen liegt der Graph von $f$ über dem Graphen von $g$.',
                  ['$f$ hat den höheren Grad, daher liegt $f$ immer oberhalb von $g$.', '$g(0) = 1 > 0$, also liegt $g$ unten.',
                   'Der Leitkoeffizient von $f$ ist negativ, daher liegt $f$ unten.', '$f(2) = g(2)$, daher liegt $f$ oberhalb von $g$.']))
    cm = lambda x: f'rund {de(round(x, 2))} cm'
    o.update(four('c', cm(fmax - 1), [cm(fmax), cm(5 - 1), cm(4.2 - 1), cm(fmax - 4.2)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sinusfunktionen (HTL)
T = Alt('bhs-2018-PT3-B-HTL-sinusfunktionen', 'sinusfunktionen-gedaempfte-schwingung-daempfungskurven-beruehrstellen', 'Sinusfunktionen: Dämpfungskurven und Berührstellen einer gedämpften Schwingung',
        ['teil b', 'winkelfunktion', 'gedaempfte-schwingung', 'exponentialfunktion', 'beruehrpunkt'], grade=12, diff=3, mins=15)
T.context = 'Eine gedämpfte Schwingung wird durch $y(t) = [[o.A]] \\cdot e^{-[[o.dl]] \\cdot t} \\cdot \\sin([[o.w]] \\cdot t)$ beschrieben. Ihr Graph verläuft zwischen der Dämpfungskurve $y_1(t) = [[o.A]] \\cdot e^{-[[o.dl]] \\cdot t}$ und einer dazu (bezüglich der $t$-Achse) symmetrischen Dämpfungskurve $y_2$.'
T.mc('b1', ['B-HTL 4.1', 'A3 3.3'], 'Wie lautet die Gleichung von $y_2$?', 'Spiegelung an der $t$-Achse', '[[o.b1A]]')
T.mc('b2', ['B-HTL 3.3', 'A3 3.2'], 'An welchen Stellen $t_k$ ($k = 0, 1, 2, \\ldots$) berührt der Graph von $y$ eine der Dämpfungskurven, und warum?', 'Wann ist $|\\sin(\\omega t)| = 1$?', '[[o.b2A]]')
V = []
for A, dl, w in grid([2, 3, 5, 1.5, 4], [0.1, 0.2, 0.5, 0.3], [2, 3, 4, 5, 6]):
    o = dict(A=dm(A), dl=dm(dl), w=w)
    e = lambda s, a, b: f'$y_2(t) = {s}{dm(a)} \\cdot e^{{{b}}}$'
    o.update(four('b1', e('-', A, f'-{dm(dl)} t'), [e('', A, f'-{dm(dl)} t'), e('-', A, f'{dm(dl)} t'), e('', A, f'{dm(dl)} t'), f'$y_2(t) = -e^{{-{dm(dl)} t}}$']))
    tk = lambda num: f'$t_k = {num} \\cdot \\frac{{\\pi}}{{{w}}}$'
    o.update(four('b2', tk('\\left(k + \\frac{1}{2}\\right)') + ', denn dort ist $\\sin(' + str(w) + ' t) = \\pm 1$, also $y = \\pm y_1$.',
                  [tk('k') + f', denn dort ist $\\sin({w} t) = 0$.', tk('2k') + f', denn dort ist $\\sin({w} t) = 1$.',
                   tk('\\left(k + \\frac{1}{2}\\right)') + f', denn dort ist $\\cos({w} t) = \\pm 1$.', tk('\\left(k + \\frac{1}{4}\\right)') + f', denn dort ist $\\sin({w} t) = \\pm 1$.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Staudamm (BAfEP, HTL)
T = Alt('bhs-2018-PT3-B-BAFEP-staudamm', 'staudamm-ln-parameter-gleichungssystem-breite-umkehrfunktion', 'Staudamm: Parameter einer Logarithmusfunktion, Breite auf halber Höhe und Umkehrfunktion',
        ['teil b', 'logarithmusfunktion', 'gleichungssystem', 'umkehrfunktion'], grade=12, diff=2, mins=15, also=['bhs-2018-PT3-B-HTL-staudamm'])
T.context = 'Ein Staudamm hat einen Querschnitt mit den Punkten $P_1 = ([[o.x1]] \\mid [[o.H]])$ und $P_2 = ([[o.x2]] \\mid 0)$ (alle Angaben in m). Die Dammkrone verläuft von $(0 \\mid [[o.H]])$ waagrecht bis $P_1$; zwischen $P_1$ und $P_2$ wird die Böschung durch $f(x) = a + b \\cdot \\ln(x)$ beschrieben; die linke Seite ist senkrecht.'
T.mc('a1', ['B-BAFEP 3.3', 'A3 3.3'], 'Mit welchem Gleichungssystem lassen sich $a$ und $b$ ermitteln?', 'Beide Punkte liegen auf dem Graphen von $f$.', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 3.3', 'A3 3.2'], 'Wie breit ist der Staudamm auf halber Höhe?', '$f(x) = [[o.h2]]$ nach $x$ lösen.', '[[o.a2A]]')
T.mc('b', ['B-BAFEP 3.3', 'B-HTL 4.1', 'A3 3.4'], 'Welche Bedeutung hat die Gerade $y = x$ für die Graphen einer Exponentialfunktion $f_1$ und ihrer Umkehrfunktion $f_2$?', 'Umkehrfunktion: $x$ und $y$ vertauschen', '[[o.bA]]')
V = []
for (x1, x2), H in grid([(10, 20), (8, 18), (12, 25), (10, 24), (6, 15), (15, 30)], [40, 50, 60, 45, 55]):
    b = -H / math.log(x2 / x1)
    a = -b * math.log(x2)
    o = dict(x1=x1, x2=x2, H=H, h2=de(H / 2))
    sy = lambda e1, e2: f'${e1}$ und ${e2}$'
    o.update(four('a1', sy(f'a + b \\cdot \\ln({x1}) = {H}', f'a + b \\cdot \\ln({x2}) = 0'),
                  [sy(f'a + b \\cdot \\ln({H}) = {x1}', f'a + b \\cdot \\ln(0) = {x2}'), sy(f'a + b \\cdot \\ln({x1}) = 0', f'a + b \\cdot \\ln({x2}) = {H}'),
                   sy(f'a \\cdot \\ln({x1}) + b = {H}', f'a \\cdot \\ln({x2}) + b = 0'), sy(f'a + b \\cdot {x1} = \\ln({H})', f'a + b \\cdot {x2} = 0')]))
    xh = math.exp((H / 2 - a) / b)
    m = lambda x: f'rund {de(round(x, 2))} m'
    o.update(four('a2', m(xh), [m(xh - x1), m((x1 + x2) / 2), m(x2 - xh), m(math.exp((H - a) / b) + (x2 - x1) / 4)]))
    o.update(four('b', 'Die Graphen von $f_1$ und $f_2$ liegen spiegelbildlich (symmetrisch) zur Geraden $y = x$.',
                  ['Die Graphen von $f_1$ und $f_2$ schneiden einander immer auf der Geraden $y = x$.', 'Die Gerade $y = x$ ist eine gemeinsame Asymptote von $f_1$ und $f_2$.',
                   'Die Graphen von $f_1$ und $f_2$ liegen spiegelbildlich zur $x$-Achse; $y = x$ ist die Winkelhalbierende dazwischen.', 'Die Gerade $y = x$ ist die Tangente an beide Graphen im Punkt $(1 \\mid 1)$.']))
    V.append(o)
T.write(V)
