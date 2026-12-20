"""Basis-Aufgaben Funktionale Abhängigkeiten (AHS)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from basisgen import task, mc, mc2, gap, match

task('fa', 'funktionswert', 'Funktionswert berechnen', 'FA 1.4', grade=9, minutes=2,
     tags=['funktionen', 'funktionswert'],
     params="""a: { int: [-3, 4], not: [0] }
b: { int: [-9, 9] }
k: { int: [-4, 4], not: [0, 1] }""",
     constraints=['a * k^2 + b != a * 2 * k + b', 'a * k^2 + b != -(a * k^2) + b', 'a * k^2 + b != (a * k)^2 + b', 'a * 2 * k + b != (a * k)^2 + b',
                  '-(a * k^2) + b != (a * k)^2 + b', '-(a * k^2) + b != a * 2 * k + b'],
     prompt=r'Gegeben ist die Funktion $f$ mit $f(x) = [[coef(a)]]x^2 [[pm(b)]]$. Berechnen Sie $f([[k]])$.',
     response=mc('$f([[k]]) = [[a * k^2 + b]]$', ['$f([[k]]) = [[a * 2 * k + b]]$', '$f([[k]]) = [[-(a * k^2) + b]]$', '$f([[k]]) = [[(a * k)^2 + b]]$']),
     hints=[r'Ersetzen Sie $x$ durch $([[k]])$ – mit Klammer.', r'Zuerst quadrieren: $([[k]])^2 = [[k^2]]$, dann mit $[[a]]$ multiplizieren.'],
     solution=r'$f([[k]]) = [[a]] \cdot ([[k]])^2 [[pm(b)]] = [[a]] \cdot [[k^2]] [[pm(b)]] = [[a * k^2 + b]]$',
     mistakes=[('F1', '$x^2$ als $2x$ gerechnet.', '$x^2 = x \\cdot x$, nicht $2 \\cdot x$.'),
               ('F3', 'Auch den Faktor $[[a]]$ quadriert.', 'Nur $x$ wird quadriert: $[[a]] \\cdot ([[k]])^2$.')])

task('fa', 'steigung-zwei-punkte', 'Steigung aus zwei Punkten', 'FA 2.3', grade=9, minutes=2,
     tags=['lineare funktionen', 'steigung'],
     params="""x1: { int: [-5, 3] }
dx: { int: [2, 5] }
k: { int: [-4, 4], not: [-1, 0, 1] }
y1: { int: [-6, 6] }
x2: '= x1 + dx'
y2: '= y1 + k * dx'""",
     constraints=['abs(k) != dx'],
     prompt=r'Der Graph einer linearen Funktion verläuft durch die Punkte $P = ([[x1]] \mid [[y1]])$ und $Q = ([[x2]] \mid [[y2]])$. Bestimmen Sie die Steigung $k$.',
     response=mc('$k = [[k]]$', ['$k = [[-k]]$', '$k = [[frac(dx, k * dx)]]$', '$k = [[k * dx]]$']),
     hints=[r'$k = \frac{y_2 - y_1}{x_2 - x_1}$ – „Höhenunterschied durch Längenunterschied“.'],
     solution=r'$k = \frac{[[y2]] - ([[y1]])}{[[x2]] - ([[x1]])} = \frac{[[k * dx]]}{[[dx]]} = [[k]]$',
     mistakes=[('F2', 'Bruch verkehrt herum.', 'Oben steht die Differenz der $y$-Werte, unten die der $x$-Werte.')])

task('fa', 'lineare-funktion-deuten', 'Parameter einer linearen Funktion', 'FA 2.3', grade=9, minutes=2,
     tags=['lineare funktionen'],
     params="""k: { int: [-6, 6], not: [0] }
d: { int: [-9, 9], not: [0] }""",
     prompt=r"""Gegeben ist $f(x) = [[coef(k)]]x [[pm(d)]]$.

Ergänzen Sie die Textlücken so, dass eine korrekte Aussage entsteht.

Der Graph von $f$ schneidet die $y$-Achse im Punkt **(1)**, und wenn $x$ um $1$ zunimmt, **(2)**.""",
     response=gap((r'$(0 \mid [[d]])$', r'$([[d]] \mid 0)$', r'$(0 \mid [[k]])$'),
                  ('ändert sich $f(x)$ um $[[k]]$', 'ändert sich $f(x)$ um $[[d]]$', 'ändert sich $f(x)$ um $[[k + d]]$')),
     constraints=['abs(k) != abs(d)', 'k + d != 0'],
     hints=[r'Bei $f(x) = kx + d$ ist $d$ der Funktionswert an der Stelle $0$.', r'$k$ ist die Steigung: Änderung von $f(x)$ pro Einheit in $x$-Richtung.'],
     solution=r'$f(0) = [[d]]$, also Schnittpunkt $(0 \mid [[d]])$. Die Steigung $k = [[k]]$ gibt die Änderung von $f(x)$ pro Einheit an.')

task('fa', 'lineare-funktion-aufstellen', 'Lineare Funktion aufstellen', 'FA 2.2', grade=9, minutes=2,
     tags=['lineare funktionen'],
     params="""k: { int: [-4, 5], not: [0] }
x0: { int: [1, 5] }
d: { int: [-8, 8], not: [0] }
y0: '= k * x0 + d'""",
     constraints=['y0 - k != d', 'y0 + k * x0 != d', 'y0 != d', 'y0 - k != y0 + k * x0'],
     prompt=r'Eine lineare Funktion $f$ hat die Steigung $k = [[k]]$ und ihr Graph verläuft durch den Punkt $P = ([[x0]] \mid [[y0]])$. Welcher Term gehört zu $f$?',
     response=mc(r'$f(x) = [[coef(k)]]x [[pm(d)]]$', [r'$f(x) = [[coef(k)]]x [[pm(y0 - k)]]$', r'$f(x) = [[coef(k)]]x [[pm(y0 + k * x0)]]$', r'$f(x) = [[coef(k)]]x [[pm(y0)]]$']),
     hints=[r'Setzen Sie $P$ in $f(x) = [[k]]x + d$ ein und lösen Sie nach $d$.'],
     solution=r'$[[y0]] = [[k]] \cdot [[x0]] + d \;\Rightarrow\; d = [[y0]] [[pm(-k * x0)]] = [[d]]$, also $f(x) = [[coef(k)]]x [[pm(d)]]$.',
     mistakes=[('F3', '$y$-Koordinate des Punkts als $d$ verwendet.', '$d$ ist der Funktionswert an der Stelle $0$, nicht an der Stelle $[[x0]]$.')])

task('fa', 'schnittpunkt-geraden', 'Schnittpunkt zweier Geraden', 'FA 1.6', grade=9, minutes=3,
     tags=['lineare funktionen', 'schnittpunkt'],
     params="""k1: { int: [1, 4] }
k2: { int: [-4, -1] }
xs: { int: [-4, 5], not: [0] }
ys: { int: [-6, 6] }
d1: '= ys - k1 * xs'
d2: '= ys - k2 * xs'""",
     constraints=['xs != ys', 'd1 != d2', 'xs != -ys'],
     prompt=r'Gegeben sind $f(x) = [[coef(k1)]]x [[pm(d1)]]$ und $g(x) = [[coef(k2)]]x [[pm(d2)]]$. In welchem Punkt schneiden sich die Graphen?',
     response=mc(r'$S = ([[xs]] \mid [[ys]])$', [r'$S = ([[ys]] \mid [[xs]])$', r'$S = ([[-xs]] \mid [[ys]])$', r'$S = (0 \mid [[d1]])$']),
     hints=[r'Setzen Sie $f(x) = g(x)$ und lösen Sie nach $x$.', r'Den $y$-Wert erhalten Sie durch Einsetzen von $x$ in $f$ oder $g$.'],
     solution=r'$[[coef(k1)]]x [[pm(d1)]] = [[coef(k2)]]x [[pm(d2)]] \Rightarrow [[k1 - k2]]x = [[d2 - d1]] \Rightarrow x = [[xs]]$; $f([[xs]]) = [[ys]]$.',
     mistakes=[('F1', 'Koordinaten vertauscht.', 'Ein Punkt wird als $(x \\mid y)$ angegeben.')])

task('fa', 'potenzfunktion-wert', 'Potenzfunktion auswerten', 'FA 3.1', grade=10, minutes=2,
     tags=['potenzfunktionen'],
     params="""a: { int: [-3, 3], not: [0] }
n: { pick: [2, 3] }
x: { int: [-3, 3], not: [0, 1] }""",
     constraints=['a * x^n != a * x * n', 'a * x^n != (a * x)^n', 'a * x^n != -(a * x^n)', 'a * x * n != (a * x)^n', 'a * x * n != -(a * x^n)', '(a * x)^n != -(a * x^n)'],
     prompt=r'Gegeben ist $f(x) = [[coef(a)]]x^{[[n]]}$. Berechnen Sie $f([[x]])$.',
     response=mc('$[[a * x^n]]$', ['$[[a * x * n]]$', '$[[(a * x)^n]]$', '$[[-(a * x^n)]]$']),
     hints=[r'Potenz vor Punkt: zuerst $([[x]])^{[[n]]}$ berechnen, dann mit $[[a]]$ multiplizieren.'],
     solution=r'$f([[x]]) = [[a]] \cdot ([[x]])^{[[n]]} = [[a]] \cdot [[x^n]] = [[a * x^n]]$',
     mistakes=[('F1', 'Hochzahl als Faktor verwendet.', '$x^{[[n]]}$ heißt $x$ [[n]]-mal mit sich selbst multiplizieren.')])

task('fa', 'nullstellen-faktorform', 'Nullstellen aus der Produktform', 'FA 4.3', grade=10, minutes=2,
     tags=['polynomfunktionen', 'nullstellen'],
     params="""r1: { int: [-6, 6] }
r2: { int: [-6, 6] }
a: { pick: [1, 2, -1, 3, -2] }""",
     constraints=['r1 < r2', 'r1 != -r2', 'r1 != 0', 'r2 != 0', 'a != r1'],
     prompt=r'Gegeben ist $f(x) = [[coef(a)]](x [[pm(-r1)]])(x [[pm(-r2)]])$. Welche Zahlen sind die Nullstellen von $f$?',
     response=mc(r'$x_1 = [[r1]],\ x_2 = [[r2]]$', [r'$x_1 = [[-r1]],\ x_2 = [[-r2]]$', r'$x_1 = [[r1]],\ x_2 = [[-r2]]$', r'$x_1 = [[a]],\ x_2 = [[r2]]$']),
     hints=[r'Ein Produkt ist $0$, wenn einer der Faktoren $0$ ist.', r'$x [[pm(-r1)]] = 0$ liefert $x = [[r1]]$.'],
     solution=r'$x [[pm(-r1)]] = 0 \Rightarrow x = [[r1]]$ und $x [[pm(-r2)]] = 0 \Rightarrow x = [[r2]]$. Ein konstanter Faktor vor den Klammern ändert die Nullstellen nicht.',
     mistakes=[('F1', 'Vorzeichen der Nullstellen vertauscht.', 'Aus $x [[pm(-r1)]] = 0$ folgt $x = [[r1]]$, nicht $[[-r1]]$.')])

task('fa', 'aenderungsrate-linear', 'Konstante Änderung', 'FA 2.4', grade=9, minutes=2,
     tags=['lineare funktionen', 'änderungsrate'],
     params="""ctx:
  pick:
    - { was: 'Ein Wassertank wird befüllt', grz: 'Wassermenge', ein: 'Liter', zeit: 'Minuten', k0: 20, kk: 15 }
    - { was: 'Eine Kerze brennt ab', grz: 'Höhe', ein: 'mm', zeit: 'Stunden', k0: 180, kk: -12 }
    - { was: 'Ein Taxi fährt', grz: 'Fahrpreis', ein: 'Cent', zeit: 'Kilometern', k0: 380, kk: 150 }
    - { was: 'Ein Akku wird geladen', grz: 'Ladung', ein: '%', zeit: 'Minuten', k0: 10, kk: 2 }
    - { was: 'Ein Pool wird entleert', grz: 'Wassermenge', ein: 'Liter', zeit: 'Minuten', k0: 9000, kk: -150 }
f: { int: [1, 3] }
n: { int: [3, 9] }
k: '= ctx.kk * f'
s: '= ctx.k0 + k * n'""",
     prompt=r"""[[ctx.was]]. Die [[ctx.grz]] $W(t)$ (in [[ctx.ein]]) nach $t$ [[ctx.zeit]] ist durch $W(t) = [[ctx.k0]] [[pm(k)]] \cdot t$ gegeben.

Um wie viel ändert sich die [[ctx.grz]] in $[[n]]$ [[ctx.zeit]]?""",
     response=mc(r'um $[[k * n]]$ [[ctx.ein]]', [r'um $[[k]]$ [[ctx.ein]]', r'um $[[s]]$ [[ctx.ein]]', r'um $[[ctx.k0 + k]]$ [[ctx.ein]]']),
     constraints=['n != 1'],
     hints=['Bei einer linearen Funktion ändert sich der Wert pro Einheit immer um die Steigung.', r'In $[[n]]$ [[ctx.zeit]] also um das $[[n]]$-Fache der Steigung.'],
     solution=r'Pro Einheit ändert sich $W$ um $[[k]]$ [[ctx.ein]], in $[[n]]$ [[ctx.zeit]] um $[[n]] \cdot ([[k]]) = [[k * n]]$ [[ctx.ein]].',
     mistakes=[('F2', 'Den Funktionswert $W([[n]])$ statt der Änderung angegeben.', 'Gefragt ist die Änderung, nicht der Wert nach $[[n]]$ [[ctx.zeit]].')])

task('fa', 'exponential-wert', 'Exponentialfunktion auswerten', 'FA 5.1', grade=10, minutes=2,
     tags=['exponentialfunktionen'],
     params="""c: { pick: [2, 3, 5, 10, 4, 6] }
a: { pick: [2, 3] }
n: { int: [2, 4] }""",
     constraints=['c * a^n != (c * a)^n', 'c * a^n != c * a * n', '(c * a)^n != c * a * n'],
     prompt=r'Gegeben ist $f(x) = [[c]] \cdot [[a]]^x$. Berechnen Sie $f([[n]])$.',
     response=mc('$[[c * a^n]]$', ['$[[(c * a)^n]]$', '$[[c * a * n]]$', '$[[c + a^n]]$']),
     hints=[r'Zuerst die Potenz $[[a]]^{[[n]]}$ berechnen, dann mit $[[c]]$ multiplizieren.'],
     solution=r'$f([[n]]) = [[c]] \cdot [[a]]^{[[n]]} = [[c]] \cdot [[a^n]] = [[c * a^n]]$',
     mistakes=[('F1', 'Auch $[[c]]$ potenziert.', 'Die Hochzahl gehört nur zur Basis $[[a]]$.'),
               ('F2', 'Hochzahl als Faktor verwendet.', '$[[a]]^{[[n]]}$ ist nicht $[[a]] \\cdot [[n]]$.')])

task('fa', 'wachstumsfaktor', 'Prozentuelles Wachstum und Faktor', 'FA 5.3', grade=10, minutes=2,
     tags=['exponentialfunktionen', 'prozent'],
     params="""p: { int: [2, 30] }
r:
  pick:
    - { word: wächst, sign: 1, w: nimmt ab }
    - { word: nimmt ab, sign: -1, w: wächst }
q: '= 1 + r.sign * p / 100'
qw: '= 1 - r.sign * p / 100'""",
     prompt=r'Ein Bestand [[r.word]] pro Jahr um [[p]] %. Mit welchem Faktor $a$ wird der Bestand jedes Jahr multipliziert ($N(t) = N_0 \cdot a^t$)?',
     response=mc(r'$a = [[num(q, 2)]]$', [r'$a = [[num(qw, 2)]]$', r'$a = [[p]]$', r'$a = [[num(p / 100, 2)]]$']),
     hints=['Nach einem Jahr hat man den alten Bestand plus bzw. minus [[p]] % davon.', r'$100\,\% \pm [[p]]\,\%$ als Dezimalzahl ist der Faktor.'],
     solution=r'$100\,\% [[r.sign > 0 ? "+" : "-"]] [[p]]\,\% = [[txt(100 + r.sign * p)]]\,\%$, also $a = [[num(q, 2)]]$.',
     mistakes=[('F1', 'Wachstum und Abnahme verwechselt.', 'Bei Zunahme ist $a > 1$, bei Abnahme $0 < a < 1$.'),
               ('F3', 'Nur den Prozentsatz als Dezimalzahl genommen.', 'Der Faktor enthält auch die ursprünglichen $100\\,\\%$.')])

task('fa', 'verdoppelung', 'Verdoppelungszeit', 'FA 5.5', grade=10, minutes=2,
     tags=['exponentialfunktionen', 'verdoppelungszeit'],
     params="""T: { int: [2, 12] }
m: { int: [2, 5] }
N: { pick: [100, 200, 50, 300, 500, 1000] }""",
     prompt=r'Ein Bestand von [[N]] Bakterien verdoppelt sich alle [[T]] Stunden. Wie viele Bakterien sind es nach $[[m * T]]$ Stunden?',
     response=mc('$[[N * 2^m]]$', ['$[[N * 2 * m]]$', '$[[N * 2^(m * T)]]$', '$[[N * m]]$']),
     constraints=['m != 2'],
     hints=[r'$[[m * T]]$ Stunden sind $[[m]]$ Verdoppelungszeiten.', r'$[[m]]$-mal verdoppeln heißt mit $2^{[[m]]}$ multiplizieren.'],
     solution=r'$[[m * T]] : [[T]] = [[m]]$ Verdoppelungen: $[[N]] \cdot 2^{[[m]]} = [[N]] \cdot [[2^m]] = [[N * 2^m]]$',
     mistakes=[('F1', 'Linear statt exponentiell gerechnet.', 'Jede Verdoppelung verdoppelt den **aktuellen** Bestand.')])

task('fa', 'sinus-parameter', 'Amplitude und Periode', 'FA 6.2', grade=11, minutes=2,
     tags=['sinusfunktion', 'trigonometrie'],
     params="""a: { int: [2, 9] }
b: { pick: [2, 3, 4, 5, 6, 8] }""",
     constraints=['a != b'],
     prompt=r"""Gegeben ist $f(x) = [[a]] \cdot \sin([[coef(b)]]x)$.

Ergänzen Sie die Textlücken so, dass eine korrekte Aussage entsteht.

Die Funktion hat die Amplitude **(1)** und die (kleinste) Periode **(2)**.""",
     response=gap(('$[[a]]$', '$[[b]]$', '$[[2 * a]]$'), (r'$[[pifrac(2, b)]]$', r'$[[pifrac(2 * b, 1)]]$', r'$[[pifrac(1, b)]]$')),
     hints=[r'Bei $a \cdot \sin(bx)$ ist $|a|$ die Amplitude.', r'Die Periode ist $\frac{2\pi}{b}$.'],
     solution=r'Die Amplitude ist der Faktor vor dem Sinus: $[[a]]$. Die Periode ist $\frac{2\pi}{[[b]]}$, gekürzt $[[pifrac(2, b)]]$.')
