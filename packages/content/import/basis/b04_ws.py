"""Basis-Aufgaben Wahrscheinlichkeit und Statistik (AHS)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from basisgen import task, mc, mc2, gap, match

task('ws', 'mittelwert', 'Arithmetisches Mittel', 'WS 1.3', grade=9, minutes=2,
     tags=['statistik', 'mittelwert'],
     params="""m: { int: [4, 15] }
d1: { int: [1, 4] }
d2: { int: [1, 4] }
ctx:
  pick:
    - { was: 'Punkte bei fünf Tests', e: 'Punkte' }
    - { was: 'Tore in fünf Spielen', e: 'Tore' }
    - { was: 'Minuten Schulweg an fünf Tagen', e: 'Minuten' }
    - { was: 'Liter Regen an fünf Tagen', e: 'Liter' }
x1: '= m - d1 - d2'
x2: '= m - d2'
x3: '= m + 2 * d2'
x4: '= m + d1'
x5: '= m'""",
     constraints=['d1 != d2', 'x1 >= 0'],
     prompt=r'Gezählt wurden [[ctx.was]]: $[[x1]],\ [[x3]],\ [[x2]],\ [[x5]],\ [[x4]]$. Berechnen Sie das arithmetische Mittel.',
     response=mc('$[[m]]$ [[ctx.e]]', ['$[[x3]]$ [[ctx.e]]', '$[[5 * m]]$ [[ctx.e]]', '$[[num((x3 + x1) / 2, 1)]]$ [[ctx.e]]']),
     hints=['Alle Werte addieren und durch die Anzahl der Werte dividieren.'],
     solution=r'$\bar x = \frac{[[x1]] + [[x3]] + [[x2]] + [[x5]] + [[x4]]}{5} = \frac{[[5 * m]]}{5} = [[m]]$',
     mistakes=[('F2', 'Nicht durch die Anzahl dividiert.', 'Die Summe muss noch durch $5$ geteilt werden.')])

task('ws', 'median', 'Median bestimmen', 'WS 1.3', grade=9, minutes=2,
     tags=['statistik', 'median'],
     params="""a: { int: [1, 6] }
b: '= a + d1'
c: '= b + d2'
d: '= c + d3'
e: '= d + d4'
d1: { int: [1, 4] }
d2: { int: [1, 5] }
d3: { int: [1, 3] }
d4: { int: [2, 9] }""",
     constraints=['(a + b + c + d + e) / 5 != c', 'c != e - a'],
     prompt=r'Gegeben sind die Werte $[[d]],\ [[a]],\ [[e]],\ [[c]],\ [[b]]$. Bestimmen Sie den Median.',
     response=mc('$[[c]]$', ['$[[num((a + b + c + d + e) / 5, 1)]]$', '$[[e - a]]$', '$[[e]]$']),
     hints=['Ordnen Sie die Werte zuerst der Größe nach.', 'Bei fünf Werten ist der Median der dritte Wert der geordneten Liste.'],
     solution=r'Geordnet: $[[a]],\ [[b]],\ [[c]],\ [[d]],\ [[e]]$. Der mittlere (dritte) Wert ist $[[c]]$.',
     mistakes=[('F1', 'Mittelwert statt Median berechnet.', 'Der Median ist der mittlere Wert der geordneten Liste.')])

task('ws', 'laplace-urne', 'Wahrscheinlichkeit beim Ziehen', 'WS 2.2', grade=10, minutes=2,
     tags=['wahrscheinlichkeit', 'laplace'],
     params="""r: { int: [2, 9] }
b: { int: [2, 9] }
g: { int: [1, 6] }
f:
  pick:
    - { obj: 'Kugeln', box: 'einer Urne' }
    - { obj: 'Lose', box: 'einem Topf' }
    - { obj: 'Bonbons', box: 'einer Dose' }""",
     constraints=['r != b', 'r != g', 'b != g'],
     prompt=r'In [[f.box]] liegen [[r]] rote, [[b]] blaue und [[g]] grüne [[f.obj]]. Es wird zufällig eines gezogen. Wie groß ist die Wahrscheinlichkeit, dass es rot ist?',
     response=mc(r'$[[frac(r, r + b + g)]]$', [r'$[[frac(r, b + g)]]$', r'$[[frac(1, 3)]]$', r'$[[frac(r, 10)]]$']),
     hints=[r'$P = \frac{\text{Anzahl der günstigen}}{\text{Anzahl der möglichen}}$', 'Möglich sind alle [[f.obj]] zusammen.'],
     solution=r'Insgesamt $[[r]] + [[b]] + [[g]] = [[r + b + g]]$; günstig sind $[[r]]$: $P = \frac{[[r]]}{[[r + b + g]]} = [[frac(r, r + b + g)]]$.',
     mistakes=[('F1', 'Nur durch die anderen Farben dividiert.', 'Im Nenner stehen **alle** möglichen Ausgänge, auch die roten.'),
               ('F2', 'Jede Farbe als gleich wahrscheinlich angenommen.', 'Es kommt auf die Anzahl der [[f.obj]] je Farbe an.')])

task('ws', 'gegenwahrscheinlichkeit', 'Gegenwahrscheinlichkeit', 'WS 2.3', grade=10, minutes=2,
     tags=['wahrscheinlichkeit', 'gegenereignis'],
     params="""p: { int: [5, 45] }
ctx:
  pick:
    - { e: 'ein Bus Verspätung hat', g: 'der Bus pünktlich ist' }
    - { e: 'ein Bauteil defekt ist', g: 'das Bauteil funktioniert' }
    - { e: 'es morgen regnet', g: 'es morgen nicht regnet' }
    - { e: 'ein Elfmeter verschossen wird', g: 'der Elfmeter verwandelt wird' }""",
     prompt=r'Die Wahrscheinlichkeit, dass [[ctx.e]], beträgt $[[p]]\,\%$. Wie groß ist die Wahrscheinlichkeit, dass [[ctx.g]]?',
     response=mc(r'$[[100 - p]]\,\%$', [r'$[[p]]\,\%$', r'$[[num(100 / p, 1)]]\,\%$', r'$[[num(p * p / 100, 2)]]\,\%$']),
     constraints=['p != 50', 'round(100 / p, 1) != 100 - p'],
     hints=['Ein Ereignis und sein Gegenereignis haben zusammen die Wahrscheinlichkeit $100\\,\\%$.'],
     solution=r'$P = 100\,\% - [[p]]\,\% = [[100 - p]]\,\%$',
     mistakes=[('F1', 'Die gegebene Wahrscheinlichkeit übernommen.', 'Gefragt ist das **Gegen**ereignis.')])

task('ws', 'zweimal-drehen', 'Zweimal hintereinander', 'WS 2.3', grade=10, minutes=2,
     tags=['wahrscheinlichkeit', 'multiplikationsregel'],
     params="""n: { pick: [4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 20] }
z: { pick: [1, 3, 5] }""",
     constraints=['z < n', 'z * 2 != n'],
     prompt=r'Ein Glücksrad hat $[[n]]$ gleich große Felder, davon sind $[[z]]$ rot. Es wird zweimal gedreht. Wie groß ist die Wahrscheinlichkeit, dass **beide Male** Rot kommt?',
     response=mc(r'$[[frac(z * z, n * n)]]$', [r'$[[frac(2 * z, n)]]$', r'$[[frac(z, n)]]$', r'$[[frac(z * z, 2 * n)]]$']),
     hints=['Die beiden Drehungen sind unabhängig voneinander.', 'Bei „und“ entlang eines Pfades werden die Wahrscheinlichkeiten multipliziert.'],
     solution=r'$P = \frac{[[z]]}{[[n]]} \cdot \frac{[[z]]}{[[n]]} = [[frac(z * z, n * n)]]$',
     mistakes=[('F1', 'Wahrscheinlichkeiten addiert statt multipliziert.', 'Für „beide Male“ wird multipliziert (Pfadregel).')])

task('ws', 'erwartungswert-binomial', 'Erwartungswert einer Binomialverteilung', 'WS 3.3', grade=12, minutes=2,
     tags=['binomialverteilung', 'erwartungswert'],
     params="""n: { pick: [20, 40, 50, 60, 80, 100, 200, 120] }
p: { pick: [0.05, 0.1, 0.2, 0.25, 0.3, 0.4, 0.15] }
ctx:
  pick:
    - { a: 'Bei einer Lieferung ist jedes Stück unabhängig mit der Wahrscheinlichkeit', b: 'defekt. Es werden', c: 'Stück geprüft. Wie viele defekte Stücke erwartet man?' }
    - { a: 'Ein Spieler trifft bei jedem Wurf unabhängig mit der Wahrscheinlichkeit', b: 'pro Wurf. Er wirft', c: 'Mal. Wie viele Treffer erwartet man?' }""",
     constraints=['isInt(n * p)', 'n * p != n * (1 - p)'],
     prompt=r'[[ctx.a]] $p = [[num(p)]]$ [[ctx.b]] $[[n]]$ [[ctx.c]]',
     response=mc('$[[n * p]]$', ['$[[n * (1 - p)]]$', '$[[num(n * p * (1 - p), 2)]]$', '$[[num(p * 100)]]$']),
     hints=[r'Für eine binomialverteilte Zufallsvariable gilt $E(X) = n \cdot p$.'],
     solution=r'$E(X) = n \cdot p = [[n]] \cdot [[num(p)]] = [[n * p]]$',
     mistakes=[('F1', 'Mit der Gegenwahrscheinlichkeit gerechnet.', 'Gezählt werden die Ereignisse mit Wahrscheinlichkeit $p$.'),
               ('F2', 'Die Varianz berechnet.', '$n \\cdot p \\cdot (1-p)$ ist die Varianz, nicht der Erwartungswert.')])

task('ws', 'relative-haeufigkeit', 'Relative Häufigkeit', 'WS 1.1', grade=9, minutes=2,
     tags=['statistik', 'häufigkeit'],
     params="""n: { pick: [20, 25, 40, 50, 200, 250, 500] }
q: { pick: [10, 20, 30, 40, 60, 12, 24, 36, 8] }
k: '= n * q / 100'
ctx:
  pick:
    - { wer: 'Schülerinnen und Schülern', was: 'fahren mit dem Rad zur Schule' }
    - { wer: 'Befragten', was: 'lesen täglich eine Zeitung' }
    - { wer: 'Haushalten', was: 'besitzen einen Hund' }""",
     constraints=['isInt(k)', 'k != q'],
     prompt=r'Von $[[n]]$ [[ctx.wer]] [[ctx.was]] $[[k]]$. Wie groß ist die relative Häufigkeit (in Prozent)?',
     response=mc(r'$[[q]]\,\%$', [r'$[[k]]\,\%$', r'$[[num(n / k, 1)]]\,\%$', r'$[[100 - q]]\,\%$']),
     hints=[r'Relative Häufigkeit $= \frac{\text{absolute Häufigkeit}}{\text{Gesamtanzahl}}$'],
     solution=r'$\frac{[[k]]}{[[n]]} = [[num(q / 100, 2)]] = [[q]]\,\%$',
     mistakes=[('F1', 'Absolute Häufigkeit als Prozentwert angegeben.', 'Die Anzahl muss noch durch die Gesamtzahl geteilt werden.')])
