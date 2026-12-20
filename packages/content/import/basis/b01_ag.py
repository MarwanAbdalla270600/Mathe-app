"""Basis-Aufgaben Algebra und Geometrie (AHS)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from basisgen import task, mc, mc2, gap, match

task('ag', 'zahl-einordnen', 'Zahlen einordnen', 'AG 1.1', grade=9, minutes=2,
     tags=['zahlenmengen'],
     params="""n: { int: [2, 30] }
p: { int: [1, 9] }
q: { pick: [2, 4, 5, 8] }
z: { pick: [2, 3, 5, 6, 7, 10, 11] }""",
     constraints=['!isInt(p / q)'],
     prompt='Welche der folgenden Zahlen ist eine **ganze**, aber **keine natürliche** Zahl?',
     response=mc('$-[[n]]$', ['$[[n]]$', r'$\frac{[[p]]}{[[q]]}$', r'$\sqrt{[[z]]}$', r'$-\frac{[[p]]}{[[q]]}$']),
     hints=[r'$\mathbb{N} = \{0, 1, 2, \dots\}$, $\mathbb{Z}$ enthält zusätzlich die negativen ganzen Zahlen.',
            'Brüche, die sich nicht kürzen lassen, und Wurzeln aus Nicht-Quadratzahlen sind keine ganzen Zahlen.'],
     solution=r'$-[[n]]$ ist ganzzahlig, aber negativ – also in $\mathbb{Z}$, nicht in $\mathbb{N}$. $[[n]] \in \mathbb{N}$, $\frac{[[p]]}{[[q]]}$ ist rational, $\sqrt{[[z]]}$ irrational.',
     mistakes=[('F1', 'Natürliche Zahl gewählt.', 'Gesucht ist eine ganze Zahl, die **nicht** natürlich ist – also eine negative.')])

task('ag', 'term-einsetzen', 'Term auswerten', 'AG 1.2', grade=9, minutes=2,
     tags=['terme'],
     params="""a: { int: [2, 6] }
b: { int: [2, 6] }
x: { int: [-5, 5], not: [0, 1] }
y: { int: [1, 6] }""",
     constraints=['a * x + b * y != a * x - b * y', 'a * x + b * y != a + x + b + y', 'a * x + b * y != -(a * x) + b * y'],
     prompt=r'Berechnen Sie den Wert des Terms $T = [[a]]x + [[b]]y$ für $x = [[x]]$ und $y = [[y]]$.',
     response=mc('$T = [[a * x + b * y]]$', ['$T = [[a * x - b * y]]$', '$T = [[a + x + b + y]]$', '$T = [[-(a * x) + b * y]]$']),
     hints=['Ersetzen Sie jede Variable durch ihren Wert und setzen Sie negative Zahlen in Klammern.',
            r'Punkt vor Strich: zuerst $[[a]] \cdot ([[x]])$ und $[[b]] \cdot [[y]]$ berechnen.'],
     solution=r'$T = [[a]] \cdot ([[x]]) + [[b]] \cdot [[y]] = [[a * x]] + [[b * y]] = [[a * x + b * y]]$',
     mistakes=[('F3', 'Vorzeichen von $x$ beim Einsetzen verloren.', 'Negative Werte in Klammern einsetzen: $[[a]] \\cdot ([[x]])$.')])

task('ag', 'gleichung-aufstellen', 'Gleichung aus einem Text', 'AG 2.1', grade=9, minutes=2,
     tags=['gleichungen', 'modellieren'],
     params="""k: { int: [2, 9] }
d: { int: [2, 20] }
w: { int: [10, 60] }
op:
  pick:
    - { word: vermehrt um, sign: '+', other: '-' }
    - { word: vermindert um, sign: '-', other: '+' }""",
     prompt='Das [[k]]-Fache einer Zahl $x$, [[op.word]] [[d]], ergibt [[w]].\n\nWelche Gleichung beschreibt diesen Satz?',
     response=mc(r'$[[k]]x [[op.sign]] [[d]] = [[w]]$',
                 [r'$[[k]](x [[op.sign]] [[d]]) = [[w]]$', r'$[[k]]x [[op.other]] [[d]] = [[w]]$', r'$x [[op.sign]] [[k]] \cdot [[d]] = [[w]]$']),
     hints=['Übersetzen Sie Stück für Stück: „das k-Fache einer Zahl“ ist $k \\cdot x$.',
            'Das Ergebnis „ergibt“ steht auf der rechten Seite des Gleichheitszeichens.'],
     solution=r'„Das [[k]]-Fache von $x$“ ist $[[k]]x$, „[[op.word]] [[d]]“ bedeutet $[[op.sign]] [[d]]$: $[[k]]x [[op.sign]] [[d]] = [[w]]$.',
     mistakes=[('F1', 'Klammer um $x [[op.sign]] [[d]]$ gesetzt.', 'Nur $x$ wird vervielfacht, danach wird [[d]] addiert bzw. subtrahiert.')])

task('ag', 'lineare-gleichung', 'Lineare Gleichung lösen', 'AG 2.2', grade=9, minutes=2,
     tags=['lineare gleichungen'],
     params="""a: { int: [2, 9] }
x: { int: [-9, 9], not: [0] }
b: { int: [-15, 15], not: [0] }
c: '= a * x + b'""",
     constraints=['x != (c + b) / a', 'x != c - b - a', '(c + b) / a != c - b - a', '-x != c - b - a', '-x != (c + b) / a'],
     prompt=r'Lösen Sie die Gleichung $[[a]]x [[pm(b)]] = [[c]]$.',
     response=mc('$x = [[x]]$', ['$x = [[num((c + b) / a, 2)]]$', '$x = [[c - b - a]]$', '$x = [[-x]]$']),
     hints=[r'Bringen Sie zuerst die Zahl $[[b]]$ auf die andere Seite (Gegenoperation).',
            r'Dividieren Sie anschließend durch $[[a]]$.'],
     solution=r'$[[a]]x = [[c]] [[pm(-b)]] = [[a * x]] \;\Rightarrow\; x = \frac{[[a * x]]}{[[a]]} = [[x]]$',
     mistakes=[('F1', 'Falsches Vorzeichen beim Umformen.', 'Die Gegenoperation zu $[[pm(b)]]$ ist $[[pm(-b)]]$.')])

task('ag', 'quadratische-gleichung-rein', 'Rein quadratische Gleichung', 'AG 2.3', grade=9, minutes=2,
     tags=['quadratische gleichungen'],
     params="""r: { int: [2, 12] }
a: { pick: [1, 2, 3] }
c: '= a * r^2'""",
     prompt=r'Bestimmen Sie die Lösungsmenge der Gleichung $[[coef(a)]]x^2 = [[c]]$ in $\mathbb{R}$.',
     response=mc(r'$L = \{-[[r]];\ [[r]]\}$', [r'$L = \{[[r]]\}$', r'$L = \{-[[c / 2]];\ [[c / 2]]\}$', r'$L = \{\}$']),
     hints=[r'Dividieren Sie zuerst durch den Faktor vor $x^2$ (falls vorhanden).',
            'Die Gleichung $x^2 = d$ mit $d > 0$ hat **zwei** Lösungen.'],
     solution=r'$x^2 = [[r^2]] \;\Rightarrow\; x = \pm\sqrt{[[r^2]]} = \pm [[r]]$, also $L = \{-[[r]];\ [[r]]\}$.',
     mistakes=[('F1', 'Negative Lösung vergessen.', 'Auch $(-[[r]])^2 = [[r^2]]$ – es gibt zwei Lösungen.')])

task('ag', 'ungleichung', 'Lineare Ungleichung', 'AG 2.4', grade=9, minutes=2,
     tags=['ungleichungen'],
     params="""a: { int: [2, 8] }
x: { int: [-8, 8] }
b: { int: [-12, 12], not: [0] }
c: '= a * x + b'
r:
  pick:
    - { s: '<', t: '>' }
    - { s: '>', t: '<' }""",
     prompt=r'Lösen Sie die Ungleichung $[[a]]x [[pm(b)]] [[r.s]] [[c]]$.',
     response=mc(r'$x [[r.s]] [[x]]$', [r'$x [[r.t]] [[x]]$', r'$x [[r.s]] [[-x]]$', r'$x [[r.s]] [[x + b]]$']),
     constraints=['x != 0', 'b != 0'],
     hints=['Formen Sie wie bei einer Gleichung um.',
            'Das Ungleichheitszeichen dreht sich nur beim Multiplizieren oder Dividieren mit einer **negativen** Zahl um – hier dividieren Sie durch eine positive Zahl.'],
     solution=r'$[[a]]x [[r.s]] [[c]] [[pm(-b)]] = [[a * x]] \;\Rightarrow\; x [[r.s]] [[x]]$',
     mistakes=[('F1', 'Zeichen umgedreht, obwohl durch eine positive Zahl dividiert wurde.', 'Umdrehen nur bei Division durch eine negative Zahl.')])

task('ag', 'gleichungssystem', 'Lineares Gleichungssystem', 'AG 2.5', grade=9, minutes=3,
     tags=['gleichungssysteme'],
     params="""x: { int: [-6, 9] }
y: { int: [-6, 9] }""",
     constraints=['x != y', 'x != -y', 'x != 0', 'y != 0'],
     prompt=r"""Lösen Sie das Gleichungssystem.

$\mathrm{I}\colon\ x + y = [[x + y]]$

$\mathrm{II}\colon\ x - y = [[x - y]]$""",
     response=mc(r'$x = [[x]],\ y = [[y]]$', [r'$x = [[y]],\ y = [[x]]$', r'$x = [[x]],\ y = [[-y]]$', r'$x = [[x + y]],\ y = [[x - y]]$']),
     hints=['Addieren Sie die beiden Gleichungen – dabei fällt $y$ weg.',
            r'Aus $2x = [[2 * x]]$ folgt $x$; setzen Sie dann in Gleichung I ein.'],
     solution=r'I + II: $2x = [[2 * x]] \Rightarrow x = [[x]]$. Eingesetzt in I: $[[x]] + y = [[x + y]] \Rightarrow y = [[y]]$.',
     mistakes=[('F1', '$x$ und $y$ vertauscht.', 'Probe: Setzen Sie Ihre Lösung in **beide** Gleichungen ein.')])

V = r'\begin{pmatrix} %s \\ %s \end{pmatrix}'

task('ag', 'vektor-zwei-punkte', 'Vektor zwischen zwei Punkten', 'AG 3.1', grade=10, minutes=2,
     tags=['vektoren'],
     params="""a1: { int: [-5, 6] }
a2: { int: [-5, 6] }
b1: { int: [-5, 6] }
b2: { int: [-5, 6] }""",
     constraints=['a1 != b1', 'a2 != b2', 'a1 != 0 || a2 != 0', 'b2 - a2 != b1 - a1'],
     prompt=r'Gegeben sind die Punkte $A = ([[a1]] \mid [[a2]])$ und $B = ([[b1]] \mid [[b2]])$. Welcher Vektor ist $\overrightarrow{AB}$?',
     response=mc('$' + V % ('[[b1 - a1]]', '[[b2 - a2]]') + '$',
                 ['$' + V % ('[[a1 - b1]]', '[[a2 - b2]]') + '$', '$' + V % ('[[a1 + b1]]', '[[a2 + b2]]') + '$',
                  '$' + V % ('[[b2 - a2]]', '[[b1 - a1]]') + '$']),
     hints=['„Spitze minus Schaft“: Der Vektor von $A$ nach $B$ ist $B - A$.'],
     solution=r'$\overrightarrow{AB} = B - A = ' + V % ('[[b1]] - ([[a1]])', '[[b2]] - ([[a2]])') + ' = ' + V % ('[[b1 - a1]]', '[[b2 - a2]]') + '$',
     mistakes=[('F1', '$A - B$ statt $B - A$ gerechnet.', 'Das ist der Gegenvektor $\\overrightarrow{BA}$.')])

task('ag', 'vektor-rechnen', 'Mit Vektoren rechnen', 'AG 3.3', grade=10, minutes=2,
     tags=['vektoren'],
     params="""u1: { int: [-5, 5], not: [0] }
u2: { int: [-5, 5], not: [0] }
v1: { int: [-5, 5], not: [0] }
v2: { int: [-5, 5], not: [0] }
k: { int: [2, 4] }""",
     constraints=['k * u1 + v1 != u1 + k * v1 || k * u2 + v2 != u2 + k * v2', 'k * u1 + v1 != k * (u1 + v1) || k * u2 + v2 != k * (u2 + v2)',
                  'k * u1 + v1 != k * u1 - v1 || k * u2 + v2 != k * u2 - v2'],
     prompt=(r'Gegeben sind $\vec u = ' + V % ('[[u1]]', '[[u2]]') + r'$ und $\vec v = ' + V % ('[[v1]]', '[[v2]]')
             + r'$. Berechnen Sie $[[k]] \cdot \vec u + \vec v$.'),
     response=mc('$' + V % ('[[k * u1 + v1]]', '[[k * u2 + v2]]') + '$',
                 ['$' + V % ('[[u1 + k * v1]]', '[[u2 + k * v2]]') + '$', '$' + V % ('[[k * (u1 + v1)]]', '[[k * (u2 + v2)]]') + '$',
                  '$' + V % ('[[k * u1 - v1]]', '[[k * u2 - v2]]') + '$']),
     hints=['Multiplizieren Sie zuerst jede Koordinate von $\\vec u$ mit $[[k]]$, dann addieren Sie koordinatenweise.'],
     solution=r'$[[k]] \cdot \vec u = ' + V % ('[[k * u1]]', '[[k * u2]]') + r'$, also $[[k]]\vec u + \vec v = ' + V % ('[[k * u1 + v1]]', '[[k * u2 + v2]]') + '$.',
     mistakes=[('F2', 'Auch $\\vec v$ mit $[[k]]$ multipliziert.', 'Der Faktor gehört nur zu $\\vec u$.')])

task('ag', 'vektor-laenge', 'Länge eines Vektors', 'AG 3.3', grade=10, minutes=2,
     tags=['vektoren', 'betrag'],
     params="""t:
  pick:
    - { p: 3, q: 4, r: 5 }
    - { p: 6, q: 8, r: 10 }
    - { p: 5, q: 12, r: 13 }
    - { p: 8, q: 6, r: 10 }
    - { p: 4, q: 3, r: 5 }
    - { p: 12, q: 5, r: 13 }
    - { p: 9, q: 12, r: 15 }
    - { p: 8, q: 15, r: 17 }
    - { p: 15, q: 8, r: 17 }
    - { p: 12, q: 9, r: 15 }
sx: { pick: [1, -1] }
sy: { pick: [1, -1] }
x: '= sx * t.p'
y: '= sy * t.q'""",
     constraints=['t.p + t.q != t.r'],
     prompt=r'Berechnen Sie den Betrag (die Länge) des Vektors $\vec a = ' + V % ('[[x]]', '[[y]]') + '$.',
     response=mc(r'$|\vec a| = [[t.r]]$', [r'$|\vec a| = [[t.p + t.q]]$', r'$|\vec a| = [[t.r^2]]$', r'$|\vec a| = [[abs(x + y)]]$']),
     hints=[r'$|\vec a| = \sqrt{a_1^2 + a_2^2}$ (Satz des Pythagoras).'],
     solution=r'$|\vec a| = \sqrt{([[x]])^2 + ([[y]])^2} = \sqrt{[[t.p^2]] + [[t.q^2]]} = \sqrt{[[t.r^2]]} = [[t.r]]$',
     mistakes=[('F1', 'Koordinaten einfach addiert.', 'Die Länge berechnet man mit dem Satz des Pythagoras, nicht durch Addieren.'),
               ('F2', 'Wurzel vergessen.', '$a_1^2 + a_2^2$ ist das Quadrat der Länge.')])

task('ag', 'normalvektor', 'Normalvektor auswählen', 'AG 3.5', grade=10, minutes=2,
     tags=['vektoren', 'normalvektor', 'skalarprodukt'],
     params="""a: { int: [-6, 6], not: [0] }
b: { int: [-6, 6], not: [0] }
k: { pick: [1, 2, -1, 3] }""",
     constraints=['abs(a) != abs(b)'],
     prompt=r'Welcher der folgenden Vektoren steht normal (im rechten Winkel) auf $\vec a = ' + V % ('[[a]]', '[[b]]') + '$?',
     response=mc('$' + V % ('[[-k * b]]', '[[k * a]]') + '$',
                 ['$' + V % ('[[b]]', '[[a]]') + '$', '$' + V % ('[[-a]]', '[[-b]]') + '$', '$' + V % ('[[b]]', '[[-b]]') + '$']),
     hints=[r'Zwei Vektoren stehen normal aufeinander, wenn ihr Skalarprodukt $0$ ist.',
            r'Ein Normalvektor zu $\binom{a}{b}$ ist z. B. $\binom{-b}{a}$ – und jedes Vielfache davon.'],
     solution=(r'$' + V % ('[[a]]', '[[b]]') + r' \cdot ' + V % ('[[-k * b]]', '[[k * a]]')
               + r' = [[a]] \cdot ([[-k * b]]) + [[b]] \cdot [[k * a]] = 0$'),
     mistakes=[('F1', 'Nur die Koordinaten vertauscht.', 'Beim Normalvektor wird vertauscht **und** ein Vorzeichen geändert.')])

task('ag', 'gerade-punkt', 'Liegt der Punkt auf der Geraden?', 'AG 3.4', grade=11, minutes=3,
     tags=['vektoren', 'geraden'],
     params="""p1: { int: [-4, 4] }
p2: { int: [-4, 4] }
v1: { int: [-3, 3], not: [0] }
v2: { int: [-3, 3], not: [0] }
t: { int: [2, 4] }
s: { pick: [1, -1] }""",
     constraints=['abs(v1) != abs(v2)', '(v1 + s * t * p1 - p1) * v2 != (v2 + s * t * p2 + 1 - p2) * v1'],
     prompt=(r'Gegeben ist die Gerade $g\colon\ X = ' + V % ('[[p1]]', '[[p2]]') + r' + t \cdot ' + V % ('[[v1]]', '[[v2]]')
             + r'$ mit $t \in \mathbb{R}$. Welcher Punkt liegt auf $g$?'),
     response=mc(r'$([[p1 + s * t * v1]] \mid [[p2 + s * t * v2]])$',
                 [r'$([[p1 + s * t * v1 + 1]] \mid [[p2 + s * t * v2]])$', r'$([[p1 + s * t * v2]] \mid [[p2 + s * t * v1]])$',
                  r'$([[v1 + s * t * p1]] \mid [[v2 + s * t * p2 + 1]])$']),
     hints=['Setzen Sie für $t$ verschiedene Zahlen ein – oder prüfen Sie für jeden Punkt, ob **ein** $t$ beide Koordinaten liefert.'],
     solution=(r'Für $t = [[s * t]]$: $X = ' + V % ('[[p1]]', '[[p2]]') + r' + ([[s * t]]) \cdot ' + V % ('[[v1]]', '[[v2]]')
               + r' = ' + V % ('[[p1 + s * t * v1]]', '[[p2 + s * t * v2]]') + '$. Die anderen Punkte liefern für die beiden Koordinaten verschiedene Werte von $t$.'),
     mistakes=[('F2', 'Koordinaten des Richtungsvektors vertauscht.', 'Für jede Koordinate muss dasselbe $t$ passen.')])

sets = [('a', 'b', 'c', r'\alpha', r'\beta'), ('p', 'q', 'r', r'\varphi', r'\psi'), ('u', 'v', 'w', r'\alpha', r'\beta'),
        ('k', 'm', 'h', r'\varepsilon', r'\delta'), ('x', 'y', 'z', r'\alpha', r'\gamma'), ('e', 'f', 'g', r'\beta', r'\delta')]
combos = []
for a, b, c, al, be in sets:
    for ang, opp, adj, other in ((al, a, b, be), (be, b, a, al)):
        for fn, top, bot, wrong in ((r'\sin', opp, c, r'\tan'), (r'\cos', adj, c, r'\sin'), (r'\tan', opp, adj, r'\cos')):
            combos.append("    - { a: %s, b: %s, c: %s, al: '%s', be: '%s', w: '%s', o: '%s', opp: %s, adj: %s, fn: '%s', top: %s, bot: %s, wf: '%s' }"
                          % (a, b, c, al, be, ang, other, opp, adj, fn, top, bot, wrong))

task('ag', 'trig-rechtwinklig', 'Seitenverhältnisse im rechtwinkeligen Dreieck', 'AG 4.1', grade=10, minutes=2,
     tags=['trigonometrie'],
     params='t:\n  pick:\n' + '\n'.join(combos),
     prompt=r"""In einem rechtwinkeligen Dreieck liegt der rechte Winkel gegenüber der Seite $[[t.c]]$. Der Winkel $[[t.al]]$ liegt gegenüber der Seite $[[t.a]]$, der Winkel $[[t.be]]$ gegenüber der Seite $[[t.b]]$.

Welche Gleichung ist richtig?""",
     response=mc(r'$[[t.fn]]([[t.w]]) = \frac{[[t.top]]}{[[t.bot]]}$',
                 [r'$[[t.fn]]([[t.w]]) = \frac{[[t.bot]]}{[[t.top]]}$',
                  r'$[[t.fn]]([[t.o]]) = \frac{[[t.top]]}{[[t.bot]]}$',
                  r'$[[t.wf]]([[t.w]]) = \frac{[[t.top]]}{[[t.bot]]}$']),
     hints=[r'Bestimmen Sie für $[[t.w]]$: Gegenkathete $[[t.opp]]$, Ankathete $[[t.adj]]$, Hypotenuse $[[t.c]]$.',
            r'$\sin = \frac{\text{Gegenkathete}}{\text{Hypotenuse}}$, $\cos = \frac{\text{Ankathete}}{\text{Hypotenuse}}$, $\tan = \frac{\text{Gegenkathete}}{\text{Ankathete}}$'],
     solution=r'Für $[[t.w]]$ ist $[[t.opp]]$ die Gegenkathete, $[[t.adj]]$ die Ankathete und $[[t.c]]$ die Hypotenuse. Daher gilt $[[t.fn]]([[t.w]]) = \frac{[[t.top]]}{[[t.bot]]}$.',
     mistakes=[('F2', 'Den anderen spitzen Winkel verwendet.', 'Für $[[t.o]]$ sind Gegen- und Ankathete vertauscht.')])
