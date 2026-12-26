"""Mathago Zahlenmengen (AHS Teil 1): 1_397, 1_517, 1_493, 1_469, 1_373."""
import sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Zahlenmengen', fmt='AHS_TYP_1', area='ag', grade=9, seed=9901)
R = G.R
TAGS = ['zahlenmengen']
SETS = {'N': '\\mathbb{N}', 'Z': '\\mathbb{Z}', 'Q': '\\mathbb{Q}', 'R': '\\mathbb{R}', 'C': '\\mathbb{C}'}
ORDER = 'NZQRC'


def two(V, true, false, n=3, **kw):
    for _ in range(n):
        add2(V, R, true, false, **kw)


# ---------------------------------------------------------------- 1_397 Zahlen den Zahlenmengen zuordnen (2 aus 5)
# (Darstellung, kleinste Zahlenmenge)
NUMS = [('-\\frac{1}{3}', 'Q'), ('\\sqrt{-4}', 'C'), ('0{,}\\dot{9}', 'N'), ('\\pi', 'R'), ('-\\sqrt{7}', 'R'), ('\\sqrt{16}', 'N'), ('-5', 'Z'),
        ('0{,}\\dot{3}', 'Q'), ('\\frac{12}{4}', 'N'), ('-\\frac{8}{2}', 'Z'), ('\\sqrt{2}', 'R'), ('e', 'R'), ('2{,}75', 'Q'), ('\\sqrt{-9}', 'C'),
        ('-0{,}1\\dot{6}', 'Q'), ('\\sqrt[3]{-8}', 'Z'), ('\\frac{\\pi}{2}', 'R'), ('10^{-2}', 'Q'), ('\\sqrt{0{,}25}', 'Q'), ('i^2', 'Z')]


def member(lo, S):
    return ORDER.index(lo) <= ORDER.index(S)


V = []
for _ in range(80):
    true, false = [], []
    for x, lo in R.sample(NUMS, 10):
        S = R.choice('NZQR')
        T = ORDER[ORDER.index(S) - 1] if S != 'N' else None
        kind = R.randrange(3)
        if kind == 0:
            (true if member(lo, S) else false).append(f'Die Zahl ${x}$ liegt in ${SETS[S]}$.')
        elif kind == 1 and T:
            (true if member(lo, S) and not member(lo, T) else false).append(f'Die Zahl ${x}$ liegt in ${SETS[S]}$, aber nicht in ${SETS[T]}$.')
        else:
            (false if member(lo, S) else true).append(f'Die Zahl ${x}$ liegt nicht in ${SETS[S]}$.')
    add2(V, R, list(dict.fromkeys(true)), list(dict.fromkeys(false)))
G.mc2('zahlen-zahlenmengen-zuordnen-aussagen', '1_397', 'Zahlen den Zahlenmengen zuordnen', 2, 2, TAGS, V, 3, 'Zahlen den Zahlenmengen zuordnen', 'AG 1.1',
      '''Gegeben sind Aussagen zu Zahlen.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$\\mathbb{N} \\subset \\mathbb{Z} \\subset \\mathbb{Q} \\subset \\mathbb{R} \\subset \\mathbb{C}$. Vereinfachen Sie jede Zahl zuerst (z. B. $0{,}\\dot{9} = 1$, $\\sqrt{16} = 4$) und suchen Sie die kleinste Zahlenmenge, in der sie liegt.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3)

# ---------------------------------------------------------------- 1_517 Eigenschaften von Zahlen (2 aus 5)
TRUE = ['Jede natürliche Zahl kann als Bruch in der Form $\\frac{a}{b}$ mit $a \\in \\mathbb{Z}$ und $b \\in \\mathbb{Z} \\setminus \\{0\\}$ dargestellt werden.',
        'Das Produkt zweier rationaler Zahlen kann eine natürliche Zahl sein.',
        'Die Summe zweier irrationaler Zahlen kann eine rationale Zahl sein.',
        'Es gibt eine kleinste natürliche Zahl.',
        'Die Quadratwurzel einer natürlichen Zahl kann eine natürliche Zahl sein.',
        'Jede ganze Zahl lässt sich als Differenz zweier natürlicher Zahlen schreiben.',
        'Das Quadrat einer irrationalen Zahl kann eine natürliche Zahl sein.']
FALSE = ['Die Quadratwurzel jeder natürlichen Zahl ist eine irrationale Zahl.',
         'Jede reelle Zahl kann als Bruch in der Form $\\frac{a}{b}$ mit $a \\in \\mathbb{Z}$ und $b \\in \\mathbb{Z} \\setminus \\{0\\}$ dargestellt werden.',
         'Es gibt eine kleinste ganze Zahl.',
         'Es gibt eine kleinste positive rationale Zahl.',
         'Das Produkt zweier irrationaler Zahlen ist stets irrational.',
         'Jede Zahl mit unendlich vielen Nachkommastellen ist irrational.',
         'Zwischen zwei verschiedenen natürlichen Zahlen liegt stets eine weitere natürliche Zahl.']
V = [{'R1': t[0], 'R2': t[1], 'F1': f[0], 'F2': f[1], 'F3': f[2]} for t in itertools.combinations(TRUE, 2) for f in itertools.combinations(FALSE, 3)]
R.shuffle(V)
G.mc2('eigenschaften-von-zahlen-aussagen', '1_517', 'Eigenschaften von Zahlen', 2, 2, TAGS + ['rationale-zahlen', 'irrationale-zahlen'], V[:60], 6, 'Eigenschaften von Zahlen', 'AG 1.1',
      '''Nachstehend sind Aussagen über Zahlen und Zahlenmengen angeführt.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Suchen Sie für Aussagen mit „jede“ oder „stets“ ein Gegenbeispiel; für Aussagen mit „kann“ genügt ein Beispiel (etwa $\\sqrt{2} \\cdot \\sqrt{2} = 2$).',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3)

# ---------------------------------------------------------------- 1_493 Menge von Zahlen (2 aus 5)
V = []
for a, b in G.grid([2, -1, 0, 3, -3, 1, 5], [5, 4, 7, 8, 6, 10], n=40):
    if b - a < 2:
        continue
    true = [f'Es gibt unendlich viele Zahlen in der Menge $M$, die kleiner als ${dm(a + 0.1)}$ sind.',
            'Alle Elemente der Menge $M$ können in der Form $\\frac{p}{q}$ geschrieben werden, wobei $p$ und $q$ ganze Zahlen sind und $q \\neq 0$ ist.',
            f'Die Zahl ${dm((a + b) / 2)}$ ist ein Element der Menge $M$.',
            f'Die Menge $M$ enthält kein kleinstes Element.',
            'Jedes Element der Menge $M$ ist auch eine komplexe Zahl.']
    false = [f'${dm(b - 0.01)}$ ist die größte Zahl, die zur Menge $M$ gehört.',
             f'Jede reelle Zahl, die größer als ${a}$ und kleiner als ${b}$ ist, ist in der Menge $M$ enthalten.',
             'Die Menge $M$ enthält keine Zahlen aus der Menge der komplexen Zahlen.',
             f'Die Zahl ${a}$ ist ein Element der Menge $M$.',
             f'Die Menge $M$ enthält genau ${b - a - 1}$ Elemente.',
             f'Die Zahl $\\sqrt{{{(a + 1) ** 2 + 1}}}$ ist ein Element der Menge $M$.' if a + 1 > 0 and (a + 1) ** 2 + 1 < b * b else f'Die Zahl ${b}$ ist ein Element der Menge $M$.']
    two(V, true, false, n=3, a=a, b=b)
G.mc2('menge-rationaler-zahlen-intervall', '1_493', 'Menge von Zahlen', 2, 2, TAGS + ['rationale-zahlen', 'intervall'], V, 6, 'Menge von Zahlen', 'AG 1.1',
      '''Die Menge $M = \\{x \\in \\mathbb{Q} \\mid [[o.a]] < x < [[o.b]]\\}$ ist eine Teilmenge der rationalen Zahlen.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Zwischen zwei rationalen Zahlen liegen unendlich viele weitere rationale Zahlen; irrationale Zahlen gehören nicht zu $M$. Es gilt $\\mathbb{Q} \\subset \\mathbb{C}$.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3)

# ---------------------------------------------------------------- 1_469 Aussagen über Zahlen (2 aus 5)
NAME = {'N': 'natürliche', 'Z': 'ganze', 'Q': 'rationale', 'R': 'reelle', 'C': 'komplexe', 'I': 'irrationale'}
SUB = {('I', 'R'), ('I', 'C')} | {(x, y) for x, y in itertools.combinations(ORDER, 2)}
V = []
pairs = [(x, y) for x in 'NZQRCI' for y in 'NZQRCI' if x != y]
for _ in range(120):
    sel = R.sample(pairs, 12)
    true = [f'Jede {NAME[x]} Zahl ist eine {NAME[y]} Zahl.' for x, y in sel if (x, y) in SUB]
    false = [f'Jede {NAME[x]} Zahl ist eine {NAME[y]} Zahl.' for x, y in sel if (x, y) not in SUB]
    add2(V, R, true, false)
G.mc2('aussagen-ueber-zahlen-teilmengen', '1_469', 'Aussagen über Zahlen', 1, 2, TAGS + ['teilmenge'], V, 7, 'Aussagen über Zahlen', 'AG 1.1',
      '''Gegeben sind Aussagen über Zahlen.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$\\mathbb{N} \\subset \\mathbb{Z} \\subset \\mathbb{Q} \\subset \\mathbb{R} \\subset \\mathbb{C}$; die irrationalen Zahlen sind die reellen Zahlen, die nicht rational sind.',
      'Richtig sind: [[o.R1]] [[o.R2]] Eine Aussage „Jede … ist eine …“ gilt genau dann, wenn die erste Menge Teilmenge der zweiten ist.', nR=2, nF=3)

# ---------------------------------------------------------------- 1_373 Aussagen über Zahlenmengen (2 aus 5)
TRUE = ['Reelle Zahlen mit periodischer oder endlicher Dezimaldarstellung sind rationale Zahlen.',
        'Zwischen zwei verschiedenen rationalen Zahlen $a$ und $b$ existiert stets eine weitere rationale Zahl.',
        'Die Summe zweier ganzer Zahlen ist stets eine ganze Zahl.',
        'Das Produkt zweier negativer ganzer Zahlen ist stets eine natürliche Zahl.',
        'Der Quotient zweier rationaler Zahlen (Divisor ungleich null) ist stets eine rationale Zahl.',
        'Die Differenz zweier ganzer Zahlen ist stets eine ganze Zahl.']
FALSE = ['Die Differenz zweier natürlicher Zahlen ist stets eine natürliche Zahl.',
         'Alle Wurzelausdrücke der Form $\\sqrt{a}$ für $a \\in \\mathbb{R}$ und $a > 0$ sind stets irrationale Zahlen.',
         'Der Quotient zweier negativer ganzer Zahlen ist stets eine positive ganze Zahl.',
         'Der Quotient zweier natürlicher Zahlen (Divisor ungleich null) ist stets eine natürliche Zahl.',
         'Reelle Zahlen mit unendlicher Dezimaldarstellung sind stets irrationale Zahlen.',
         'Zwischen zwei verschiedenen ganzen Zahlen existiert stets eine weitere ganze Zahl.']
V = [{'R1': t[0], 'R2': t[1], 'F1': f[0], 'F2': f[1], 'F3': f[2]} for t in itertools.combinations(TRUE, 2) for f in itertools.combinations(FALSE, 3)]
R.shuffle(V)
G.mc2('aussagen-ueber-zahlenmengen-rechenoperationen', '1_373', 'Aussagen über Zahlenmengen', 2, 2, TAGS + ['rationale-zahlen', 'ganze-zahlen'], V[:60], 7, 'Aussagen über Zahlenmengen', 'AG 1.1',
      '''Untenstehend sind Aussagen über Zahlen aus den Zahlenmengen $\\mathbb{N}$, $\\mathbb{Z}$, $\\mathbb{Q}$ und $\\mathbb{R}$ angeführt.

Kreuzen Sie die beiden Aussagen an, die korrekt sind.''',
      'Prüfen Sie „stets“-Aussagen mit Gegenbeispielen wie $2 - 5$, $\\frac{-3}{-2}$ oder $\\sqrt{4}$.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3)
