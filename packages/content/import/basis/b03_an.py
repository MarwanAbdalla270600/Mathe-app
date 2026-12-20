"""Basis-Aufgaben Analysis (AHS)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from basisgen import task, mc, mc2, gap, match

task('an', 'absolute-relative-aenderung', 'Absolute und relative Änderung', 'AN 1.1', grade=10, minutes=2,
     tags=['änderungsmaße', 'prozent'],
     params="""a: { pick: [20, 40, 50, 80, 200, 250, 400, 500] }
p: { pick: [10, 20, 25, 30, 40, 50, 60, -10, -20, -25, -40, -50] }
b: '= a * (1 + p / 100)'
d: '= b - a'
ctx:
  pick:
    - { was: 'Der Preis eines Produkts', e: '€' }
    - { was: 'Die Anzahl der Mitglieder eines Vereins', e: 'Personen' }
    - { was: 'Die Länge eines Wanderwegs', e: 'm' }""",
     constraints=['isInt(d)', 'abs(p) != abs(d)', 'round(d / b * 100, 1) != d'],
     prompt=r"""[[ctx.was]] ändert sich von $[[a]]$ auf $[[b]]$ ([[ctx.e]]).

Ergänzen Sie die Textlücken so, dass eine korrekte Aussage entsteht.

Die absolute Änderung beträgt **(1)**, die relative Änderung beträgt **(2)**.""",
     response=gap((r'$[[d]]$ [[ctx.e]]', r'$[[-d]]$ [[ctx.e]]', r'$[[p]]$ [[ctx.e]]'),
                  (r'$[[p]]\,\%$', r'$[[num(d / b * 100, 1)]]\,\%$', r'$[[d]]\,\%$')),
     hints=['Absolute Änderung: neuer Wert minus alter Wert.', r'Relative Änderung: absolute Änderung geteilt durch den **alten** Wert.'],
     solution=r'Absolut: $[[b]] - [[a]] = [[d]]$ [[ctx.e]]. Relativ: $\frac{[[d]]}{[[a]]} = [[num(p / 100, 2)]] = [[p]]\,\%$.')

task('an', 'differenzenquotient', 'Differenzenquotient berechnen', 'AN 1.3', grade=11, minutes=3,
     tags=['änderungsmaße', 'differenzenquotient'],
     params="""a: { int: [-3, 4] }
h: { int: [1, 4] }
c: { int: [1, 3] }
b: '= a + h'""",
     constraints=['c * (a + b) != c * (b^2 - a^2)', 'c * (a + b) != c * b^2'],
     prompt=r'Gegeben ist $f(x) = [[coef(c)]]x^2$. Berechnen Sie den Differenzenquotienten (die mittlere Änderungsrate) von $f$ im Intervall $\left[ [[a]];\ [[b]] \right]$.',
     response=mc('$[[c * (a + b)]]$', ['$[[c * (b^2 - a^2)]]$', '$[[c * b^2]]$', '$[[c * 2 * b]]$']),
     hints=[r'$\frac{f(b) - f(a)}{b - a}$ mit $a = [[a]]$ und $b = [[b]]$.'],
     solution=r'$\frac{f([[b]]) - f([[a]])}{[[b]] - ([[a]])} = \frac{[[c * b^2]] - [[c * a^2]]}{[[h]]} = [[c * (a + b)]]$',
     mistakes=[('F1', 'Nicht durch die Intervallbreite dividiert.', 'Der Differenzenquotient ist ein Quotient: durch $b - a = [[h]]$ teilen.')])

task('an', 'potenzregel', 'Ableitung mit der Potenzregel', 'AN 2.1', grade=11, minutes=2,
     tags=['ableitung', 'potenzregel'],
     params="""a: { int: [-5, 6], not: [0, 1] }
n: { int: [3, 7] }""",
     prompt=r"Bestimmen Sie die Ableitung von $f(x) = [[a]]x^{[[n]]}$.",
     response=mc(r"$f'(x) = [[a * n]]x^{[[n - 1]]}$",
                 [r"$f'(x) = [[a]]x^{[[n - 1]]}$", r"$f'(x) = [[a * n]]x^{[[n]]}$", r"$f'(x) = [[a * (n - 1)]]x^{[[n - 1]]}$"]),
     hints=[r"Potenzregel: $(x^n)' = n \cdot x^{n-1}$; konstante Faktoren bleiben stehen."],
     solution=r"$f'(x) = [[a]] \cdot [[n]] \cdot x^{[[n - 1]]} = [[a * n]]x^{[[n - 1]]}$",
     mistakes=[('F1', 'Hochzahl nicht als Faktor vorgezogen.', 'Die alte Hochzahl wird zum Faktor: $[[n]] \\cdot [[a]]$.')])

task('an', 'polynom-ableiten', 'Polynom ableiten', 'AN 2.1', grade=11, minutes=2,
     tags=['ableitung'],
     params="""a: { int: [-3, 3], not: [0] }
b: { int: [-5, 5], not: [0] }
c: { int: [-9, 9], not: [0] }
d: { int: [-9, 9], not: [0] }""",
     constraints=['abs(c) != abs(d)', '3 * a != b', '2 * b != c', 'c != d'],
     prompt=r'Bestimmen Sie die Ableitung von $f(x) = [[coef(a)]]x^3 [[pmcoef(b)]]x^2 [[pmcoef(c)]]x [[pm(d)]]$.',
     response=mc(r"$f'(x) = [[coef(3 * a)]]x^2 [[pmcoef(2 * b)]]x [[pm(c)]]$",
                 [r"$f'(x) = [[coef(3 * a)]]x^2 [[pmcoef(2 * b)]]x [[pm(c + d)]]$",
                  r"$f'(x) = [[coef(a)]]x^2 [[pmcoef(b)]]x [[pm(c)]]$",
                  r"$f'(x) = [[coef(3 * a)]]x^2 [[pmcoef(2 * b)]]x$"]),
     hints=[r'Jeden Summanden einzeln ableiten (Summenregel).', r'Eine Konstante wie $[[d]]$ fällt beim Ableiten weg, $[[c]]x$ wird zu $[[c]]$.'],
     solution=r"$f'(x) = 3 \cdot ([[a]])x^2 + 2 \cdot ([[b]])x [[pm(c)]] = [[coef(3 * a)]]x^2 [[pmcoef(2 * b)]]x [[pm(c)]]$",
     mistakes=[('F1', 'Die Konstante nicht weggelassen.', 'Die Ableitung einer Konstanten ist $0$.'),
               ('F3', 'Den linearen Term vergessen.', 'Die Ableitung von $[[c]]x$ ist $[[c]]$, nicht $0$.')])

task('an', 'momentangeschwindigkeit', 'Geschwindigkeit aus dem Weg', 'AN 1.3', grade=11, minutes=2,
     tags=['ableitung', 'bewegung'],
     params="""a: { pick: [0.5, 1, 1.5, 2, 2.5, 3, 4, 5] }
t: { int: [2, 8] }""",
     constraints=['2 * a * t != a * t^2', '2 * a * t != a * t', 'a * t^2 != a * t'],
     prompt=r"""Ein Körper bewegt sich gemäß $s(t) = [[num(a)]] \cdot t^2$ ($t$ in Sekunden, $s(t)$ in Metern).

Wie groß ist seine (Momentan-)Geschwindigkeit zum Zeitpunkt $t = [[t]]$?""",
     response=mc(r'$[[num(2 * a * t)]]$ m/s', [r'$[[num(a * t^2)]]$ m/s', r'$[[num(a * t)]]$ m/s', r'$[[num(2 * a)]]$ m/s']),
     hints=[r"Die Geschwindigkeit ist die Ableitung des Weges: $v(t) = s'(t)$."],
     solution=r"$v(t) = s'(t) = [[num(2 * a)]]t$, also $v([[t]]) = [[num(2 * a)]] \cdot [[t]] = [[num(2 * a * t)]]$ m/s.",
     mistakes=[('F1', 'Den Weg statt der Geschwindigkeit berechnet.', '$s([[t]])$ ist der zurückgelegte Weg, nicht die Geschwindigkeit.')])

task('an', 'extremstelle-parabel', 'Extremstelle einer Parabel', 'AN 3.3', grade=11, minutes=2,
     tags=['ableitung', 'extremstellen'],
     params="""x0: { int: [-6, 6], not: [0] }
a: { pick: [1, -1, 2, -2] }
c: { int: [-8, 8], not: [0] }
b: '= -2 * a * x0'""",
     constraints=['b != 2 * a * x0'],
     prompt=r"Bestimmen Sie die Extremstelle von $f(x) = [[coef(a)]]x^2 [[pmcoef(b)]]x [[pm(c)]]$.",
     response=mc(r'$x = [[x0]]$', [r'$x = [[-x0]]$', r'$x = [[b]]$', r'$x = [[c]]$']),
     hints=[r"An einer Extremstelle gilt $f'(x) = 0$.", r"$f'(x) = [[2 * a]]x [[pm(b)]]$"],
     solution=r"$f'(x) = [[2 * a]]x [[pm(b)]] = 0 \;\Rightarrow\; x = [[x0]]$",
     mistakes=[('F1', 'Vorzeichenfehler beim Auflösen.', r"Aus $[[2 * a]]x [[pm(b)]] = 0$ folgt $x = \frac{[[-b]]}{[[2 * a]]}$.")])

task('an', 'stammfunktion', 'Stammfunktion bilden', 'AN 3.1', grade=12, minutes=2,
     tags=['integral', 'stammfunktion'],
     params="""n: { int: [1, 5] }
m: { int: [1, 4] }
a: '= (n + 1) * m'""",
     prompt=r'Welche Funktion ist eine Stammfunktion von $f(x) = [[a]]x^{[[n]]}$?',
     response=mc(r'$F(x) = [[coef(m)]]x^{[[n + 1]]}$', [r'$F(x) = [[a * n]]x^{[[n - 1]]}$', r'$F(x) = [[a]]x^{[[n + 1]]}$', r'$F(x) = [[a * (n + 1)]]x^{[[n + 1]]}$']),
     hints=[r"Prüfen Sie durch Ableiten: Es muss $F'(x) = f(x)$ gelten.",
            r'$\int x^n\,\mathrm{d}x = \frac{x^{n+1}}{n+1}$'],
     solution=r"$F(x) = [[a]] \cdot \frac{x^{[[n + 1]]}}{[[n + 1]]} = [[coef(m)]]x^{[[n + 1]]}$. Probe: $F'(x) = [[a]]x^{[[n]]}$.",
     mistakes=[('F1', 'Abgeleitet statt integriert.', 'Beim Integrieren steigt die Hochzahl um $1$.'),
               ('F2', 'Nicht durch die neue Hochzahl dividiert.', r'Der Koeffizient wird durch $[[n + 1]]$ geteilt.')])

task('an', 'integral-flaeche', 'Fläche unter einer Geraden', 'AN 4.3', grade=12, minutes=3,
     tags=['integral', 'fläche'],
     params="""k: { int: [1, 8] }
b: { int: [2, 8] }""",
     constraints=['isInt(k * b^2 / 2)', 'k * b^2 / 2 != k * b', 'k * b^2 / 2 != k * b^2'],
     prompt=r'Berechnen Sie $\displaystyle\int_0^{[[b]]} [[coef(k)]]x\,\mathrm{d}x$.',
     response=mc('$[[k * b^2 / 2]]$', ['$[[k * b^2]]$', '$[[k * b]]$', '$[[k]]$']),
     hints=[r'Stammfunktion von $[[coef(k)]]x$ ist $\frac{[[k]]}{2}x^2$.', r'Alternativ: Fläche des Dreiecks mit Grundlinie $[[b]]$ und Höhe $[[k * b]]$.'],
     solution=r'$\left[\frac{[[k]]}{2}x^2\right]_0^{[[b]]} = \frac{[[k]]}{2} \cdot [[b^2]] - 0 = [[k * b^2 / 2]]$',
     mistakes=[('F1', 'Den Faktor $\\frac{1}{2}$ vergessen.', 'Die Stammfunktion von $x$ ist $\\frac{x^2}{2}$.')])

task('an', 'monotonie-ableitung', 'Ableitung und Monotonie', 'AN 3.3', grade=11, minutes=2,
     tags=['ableitung', 'monotonie'],
     params="""a: { int: [-6, 3] }
w: { int: [1, 5] }
b: '= a + w'
r:
  pick:
    - { s: '>', m: streng monoton steigend, f: streng monoton fallend, c: konstant }
    - { s: '<', m: streng monoton fallend, f: streng monoton steigend, c: konstant }
""",
     prompt=r"""Für eine Polynomfunktion $f$ gilt $f'(x) [[r.s]] 0$ für alle $x \in ([[a]];\ [[b]])$.

Ergänzen Sie die Textlücken so, dass eine korrekte Aussage entsteht.

Im Intervall $([[a]];\ [[b]])$ ist **(1)** **(2)**.""",
     response=gap(('die Funktion $f$', "die Funktion $f'$", "die Funktion $f''$"), ('[[r.m]]', '[[r.f]]', '[[r.c]]')),
     hints=[r"Das Vorzeichen der Ableitung sagt, ob $f$ steigt oder fällt."],
     solution=r"$f'(x) [[r.s]] 0$ heißt: Die Steigung von $f$ ist überall im Intervall [[r.s == '>' ? 'positiv' : 'negativ']]. Daher ist $f$ dort [[r.m]].")
