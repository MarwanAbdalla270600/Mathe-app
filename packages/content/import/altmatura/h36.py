"""Altmatura BHS – Teil B 2016-PT3, Teile ohne SRDP-Gegenstück: Flugbahnen HTL (a, c), Bienenwaben BAfEP (a2/a3, c, d)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid

seed(32136)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def sci(x):
    e = math.floor(math.log10(abs(x)))
    m = round(x / 10 ** e, 3)
    return f'{dm(m)} \\cdot 10^{{{e}}}'


# ---------------------------------------------------------------- Flugbahnen (HTL)
T = Alt('bhs-2016-PT3-B-HTL-flugbahnen', 'flugbahnen-gewehr-parabel-parameter-maximale-schussweite', 'Flugbahnen: waagrechter Schuss als Parabel und maximale Schussweite mit 2. Ableitung',
        ['teil b', 'quadratische-funktion', 'parameter', 'extremwert', 'winkelfunktion', 'zweite-ableitung'], grade=12, diff=2, mins=20)
T.context = 'Ein Gewehr ist so eingespannt, dass der Lauf waagrecht verläuft; die Mündung liegt im Punkt $(0 \\mid 0)$. Die Flugbahn des Projektils wird näherungsweise durch $f(x) = a x^2 + b x + c$ beschrieben ($x$ … horizontale Entfernung in m, $f(x)$ … Höhe relativ zur Mündung in m).'
T.mc('a1', ['B-HTL 3.3', 'A3 3.4'], 'Welche Begründung für $b = 0$, $c = 0$ und $a < 0$ ist richtig?', 'Lage des Startpunkts, Steigung beim Abschuss und Krümmung des Graphen betrachten.', '[[o.a1A]]')
T.mc('a2', ['B-HTL 3.3', 'A3 3.2'], 'Die Zielscheibe ist horizontal [[o.D]] m von der Mündung entfernt; das Projektil trifft dort um [[o.dc]] cm tiefer als die Abschusshöhe auf. Welchen Wert hat der Parameter $a$?',
     '$f([[o.D]]) = -[[o.dm]]$ mit $f(x) = a x^2$.', '[[o.a2A]]')
T.mc('c1', ['B-HTL 4.4', 'A4 4.3'], 'Für die Schussweite gilt näherungsweise $x(\\alpha) = \\frac{2 v^2}{g} \\cdot \\sin(\\alpha) \\cdot \\cos(\\alpha)$ mit $0° < \\alpha < 90°$. Bei welchem Winkel ist die Schussweite am größten, und wie groß ist sie für $v = [[o.v]]$ m/s ($g = 9{,}81$ m/s²)?',
     '$2 \\sin(\\alpha)\\cos(\\alpha) = \\sin(2\\alpha)$ ist für $2\\alpha = 90°$ maximal.', '[[o.c1A]]')
T.mc('c2', ['B-HTL 4.4', 'A4 4.3'], 'Mit welcher Überlegung zur 2. Ableitung zeigt man, dass beim berechneten Winkel ein Maximum vorliegt (für $v = [[o.v]]$ m/s)?',
     '$x\'\'(\\alpha) = -\\frac{4 v^2}{g} \\cdot \\sin(2\\alpha)$', '[[o.c2A]]')
V = []
for D, dc, v in grid([50, 80, 100, 120, 150, 200], [3, 5, 8, 12, 20], [20, 25, 30, 40, 50, 60]):
    o = dict(D=D, dc=dc, dm=dm(dc / 100), v=v)
    a = -dc / 100 / D ** 2
    o.update(four('a2', f'$a = {sci(a)}$', [f'$a = {sci(-a)}$', f'$a = {sci(a * D)}$', f'$a = {sci(-dc / D ** 2)}$', f'$a = {sci(a / 2)}$']))
    ok = 'Der Graph geht durch $(0 \\mid 0)$, also $c = 0$; beim Abschuss verläuft die Bahn waagrecht, also $f\'(0) = b = 0$; der Graph ist negativ gekrümmt (Projektil fällt ab), also $a < 0$.'
    wr = ['Der Graph geht durch $(0 \\mid 0)$, also $b = 0$; die Bahn ist symmetrisch zur $y$-Achse, also $c = 0$; der Graph ist positiv gekrümmt, also $a < 0$.',
          'Der Graph geht durch $(0 \\mid 0)$, also $c = 0$; beim Abschuss verläuft die Bahn waagrecht, also $b = 0$; da $f(0) = 0$ ist, muss $a < 0$ sein.',
          'Weil die Höhe abnimmt, muss $b < 0$ sein; aus $f(0) = 0$ folgt $a = 0$ und $c = 0$.',
          'Der Scheitelpunkt liegt bei der Zielscheibe, daher $b = 0$; der Graph geht durch $(0 \\mid 0)$, also $c = 0$; die Bahn fällt, also $a < 0$.']
    o.update(four('a1', ok, wr))
    xm = v * v / 9.81
    tx = lambda w, x: f'bei $\\alpha = {w}°$; Schussweite rund {de(round(x, 1))} m'
    o.update(four('c1', tx(45, xm), [tx(45, 2 * xm), tx(90, xm), tx(30, xm * math.sin(math.radians(60))), tx(60, xm), tx(45, xm / 2)]))
    k = round(4 * v * v / 9.81, 1)
    ty = lambda s, val, conc: f'$x\'\'(45°) = {s}{dm(val)} \\cdot \\sin(90°) {"<" if s else ">"} 0$, daher {conc}'
    o.update(four('c2', ty('-', k, 'Maximum'), [ty('', k, 'Maximum'), ty('-', k, 'Minimum'), f'$x\'(45°) = 0$ reicht als Nachweis, daher Maximum',
                                                f'$x\'\'(45°) = 0$, daher Maximum']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bienenwaben (BAfEP)
T = Alt('bhs-2016-PT3-B-BAFEP-bienenwaben', 'bienenwaben-bildungsgesetz-honigmasse-saeulendiagramm', 'Bienenwaben: Bildungsgesetze der Ringfolge, Honigmasse und abgeschnittene Achse',
        ['teil b', 'arithmetische-folge', 'rekursiv', 'explizit', 'proportionalitaet', 'diagramm-interpretation'], grade=11, diff=1, mins=15)
T.context = 'Bienen bauen ihre Waben, indem sie mit einer sechseckigen Anfangszelle starten und weitere sechseckige Zellen ringförmig darum bauen: der 1. Ring hat 6 Zellen, der 2. Ring 12 Zellen usw. Die Anzahlen $a_n$ der Zellen im $n$-ten Ring bilden eine arithmetische Folge.'
T.gap('a', 'B-BAFEP 3.2', 'Ergänzen Sie: Ein rekursives Bildungsgesetz lautet **(1)**; ein explizites Bildungsgesetz lautet **(2)**.', 'Differenz aufeinanderfolgender Glieder: 6.', '[[o.ag1a]]; [[o.ag2a]]')
T.mc('c', 'A1 1.3', 'Auf 1 dm² befinden sich durchschnittlich [[o.N]] Zellen. Eine Zelle enthält im Mittel [[o.vol]] ml Honig mit einer Dichte von 1,4 g/ml (Masse = Volumen · Dichte). Welche Honigmasse kann man auf [[o.A]] dm² erwarten?',
     'Zellen · Volumen pro Zelle · Dichte', '[[o.cA]]')
T.mc('d', 'A5 5.2', 'In einem Säulendiagramm zur Anzahl der Bienenvölker in Österreich beginnt die senkrechte Achse bei [[o.y0]]. Ein Betrachter behauptet: „[[o.j2]] gab es rund [[o.f]]-mal so viele Bienenvölker wie [[o.j1]], denn die Säule ist rund [[o.f]]-mal so hoch.“ Warum ist diese Argumentation falsch?',
     'Wo beginnt die senkrechte Achse?', '[[o.dA]]')
V = []
recs = [('$a_{n+1} = a_n + 6$ mit $a_1 = 6$', '$a_n = 6 \\cdot n$'), ('$a_n = a_{n-1} + 6$ mit $a_1 = 6$', '$a_n = 6 + 6 \\cdot (n - 1)$')]
for (rec, exp), N, vol, A, (y0, j1, j2, f) in grid(recs, [800, 850, 900, 950], [0.3, 0.25, 0.35], [2, 3, 5], [(300000, 2006, 2010, 3), (320000, 2004, 2012, 2), (340000, 2003, 2009, 4), (360000, 2007, 2011, 3)]):
    o = dict(N=N, vol=de(vol), A=A, y0=f'{y0:,}'.replace(',', '\\,'), j1=f'im Jahr {j1}', j2=f'Im Jahr {j2}', f=f)
    o['y0'] = f'${o["y0"]}$'
    o.update(ag1a=rec, ag1b='$a_{n+1} = a_n \\cdot 6$ mit $a_1 = 6$', ag1c='$a_{n+1} = a_n + 6$ mit $a_1 = 1$',
             ag2a=exp, ag2b='$a_n = 6^n$', ag2c='$a_n = 1 + 6 \\cdot n$')
    m = N * A * vol * 1.4
    gg = lambda x: f'rund {de(round(x, 1))} g'
    o.update(four('c', gg(m), [gg(N * vol * 1.4), gg(N * A * vol), gg(N * A * vol / 1.4), gg(m * 10)]))
    ok = 'Die senkrechte Achse beginnt nicht bei 0, sondern bei ' + f'{y0:,}'.replace(',', '.') + '. Das Verhältnis der Säulenhöhen entspricht daher nicht dem Verhältnis der Anzahlen.'
    wr = ['Säulendiagramme dürfen nur für relative Häufigkeiten verwendet werden.', 'Man müsste die Flächen der Säulen statt ihrer Höhen vergleichen.',
          'Die Säulen sind gleich breit, daher kann man keine Vielfachen ablesen.', f'Zwischen den beiden Jahren liegen {j2 - j1} Jahre, daher muss man durch {j2 - j1} dividieren.']
    o.update(four('d', ok, wr))
    V.append(o)
T.write(V)
