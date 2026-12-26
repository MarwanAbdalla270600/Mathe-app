"""Mathago Binomialverteilung (BHS Teil A): A_105, A_155, A_109, A_099, A_215, A_135, A_136, A_139, A_164, A_048."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Binomialverteilung', fmt='BHS_TEIL_A', grade=11, seed=11101)
R = G.R
C = ['A5 5.5']
TAGS = ['binomialverteilung']


def pmf(n, p, k):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k) if 0 <= k <= n else 0.0


def cdf(n, p, k):
    return sum(pmf(n, p, i) for i in range(0, k + 1))


def pc(x, d=2):
    return f'$\\approx {r(100 * x, d)}\\,\\%$'


# ---------------------------------------------------------------- Joghurtbecher (höchstens k)
V = []
for p, n, k in G.grid([3, 4, 5, 6, 2.5], [100, 150, 200, 250], [3, 4, 5, 6, 7, 8, 9], n=400):
    q = p / 100
    if abs(k - n * q) > 5:
        continue
    addmc(V, [pc(cdf(n, q, k)), pc(cdf(n, q, k - 1)), pc(pmf(n, q, k)), pc(1 - cdf(n, q, k))], p=dm(p), n=n, k=k, mu=r(n * q, 1))
G.mc('joghurtbecher-hoechstens-verdorben', 'A_105', 'Joghurtbecher', 2, 3, TAGS + ['hoechstens'], V, 11, 'Joghurtbecher', C,
     '''Erfahrungsgemäß enthalten $[[o.p]]\\,\\%$ aller Joghurtbecher eine Woche nach dem Ablaufdatum bereits verdorbene Ware. Im Lager einer Lebensmittelkette befinden sich noch $[[o.n]]$ solcher Becher.

Kreuzen Sie die Wahrscheinlichkeit an, dass höchstens $[[o.k]]$ der $[[o.n]]$ Joghurtbecher verdorbene Ware enthalten.''',
     '$X$ … Anzahl der Becher mit verdorbener Ware, binomialverteilt mit $n = [[o.n]]$ und $p = [[o.p]]\\,\\%$. „Höchstens $[[o.k]]$“ bedeutet $X \\le [[o.k]]$.',
     '$P(X \\le [[o.k]]) = \\sum_{i=0}^{[[o.k]]} \\binom{[[o.n]]}{i} \\cdot p^i \\cdot (1 - p)^{[[o.n]] - i}$ [[o.A]] (Erwartungswert: $[[o.n]] \\cdot p = [[o.mu]]$ Becher).')

# ---------------------------------------------------------------- Diabetes (mindestens k)
V = []
for p, n, k in G.grid([4.6, 3.8, 5.2, 6.1, 7.4, 8.5], [20, 30, 40, 50], [2, 3], n=400):
    q = p / 100
    addmc(V, [pc(1 - cdf(n, q, k - 1)), pc(1 - cdf(n, q, k)), pc(cdf(n, q, k)), pc(1 - pmf(n, q, 0))], p=dm(p), n=n, k=k)
G.mc('diabetes-mindestens-k-betroffene', 'A_155', 'Diabetes', 2, 3, TAGS + ['mindestens', 'gegenereignis'], V, 12, 'Diabetes', C,
     '''In einem Land leiden $[[o.p]]\\,\\%$ der Bevölkerung an Diabetes.

Kreuzen Sie die Wahrscheinlichkeit an, dass von $[[o.n]]$ nach dem Zufallsprinzip ausgewählten Personen mindestens $[[o.k]]$ an Diabetes leiden.''',
     '„Mindestens $[[o.k]]$“: $P(X \\ge [[o.k]]) = 1 - P(X \\le [[o.k]] - 1)$.',
     '$P(X \\ge [[o.k]]) = 1 - P(X \\le [[o.k]] - 1)$ [[o.A]]')

# ---------------------------------------------------------------- Leuchtmittel a) (Modell begründen, 2 aus 5)
V = []
for p, n in G.grid([5, 3, 4, 6, 2, 8], [100, 50, 80, 120, 200], n=30):
    true = ['Jedes untersuchte Leuchtmittel ist entweder fehlerhaft oder funktioniert einwandfrei – es gibt genau zwei mögliche Ausgänge.',
            f'Die Wahrscheinlichkeit, dass ein Leuchtmittel fehlerhaft ist, beträgt für jedes Leuchtmittel der Stichprobe ${p}\\,\\%$.',
            f'Es wird eine feste Anzahl von ${n}$ Leuchtmitteln untersucht.',
            'Ob ein Leuchtmittel fehlerhaft ist, hängt nicht davon ab, ob andere Leuchtmittel der Stichprobe fehlerhaft sind.']
    false = ['Die Wahrscheinlichkeit, dass ein Leuchtmittel fehlerhaft ist, nimmt mit jedem geprüften Leuchtmittel zu.',
             f'In jeder Stichprobe sind genau ${p}\\,\\%$ der Leuchtmittel fehlerhaft.',
             'Die Untersuchung wird so lange fortgesetzt, bis das erste fehlerhafte Leuchtmittel gefunden wird.',
             'Es gibt mehr als zwei mögliche Ausgänge, weil die Leuchtmittel unterschiedlich hell sind.',
             'Die Binomialverteilung darf nur verwendet werden, wenn die Wahrscheinlichkeit für „fehlerhaft“ $50\\,\\%$ beträgt.']
    for _ in range(4):
        add2(V, R, true, false, p=p, n=n)
G.mc2('leuchtmittel-binomialmodell-begruenden', 'A_109', 'Leuchtmittel', 1, 2, TAGS + ['modell'], V, 13, 'Leuchtmittel', C,
      '''In einem Betrieb werden Leuchtmittel erzeugt. Untersuchungen haben ergeben, dass $[[o.p]]\\,\\%$ der erzeugten Leuchtmittel fehlerhaft sind; die übrigen funktionieren einwandfrei. Nun wird eine Stichprobe vom Umfang $n = [[o.n]]$ untersucht.

Kreuzen Sie die beiden Aussagen an, die begründen, warum die Binomialverteilung hier als Modell verwendet werden kann.''',
      'Binomialverteilung: feste Anzahl unabhängiger Versuche mit je zwei Ausgängen und gleichbleibender Erfolgswahrscheinlichkeit.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3)

# ---------------------------------------------------------------- Leuchtmittel b) (k oder k+1)
V = []
for p, n, k in G.grid([5, 3, 4, 6, 8], [100, 80, 120, 150], [3, 4, 5, 6, 7, 8], n=400):
    q = p / 100
    if abs(k - n * q) > 4:
        continue
    a, b = pmf(n, q, k), pmf(n, q, k + 1)
    addmc(V, [pc(a + b), pc(cdf(n, q, k + 1)), pc(a * b, 4), pc(1 - cdf(n, q, k - 1))], p=p, n=n, k=k, k1=k + 1)
G.mc('leuchtmittel-k-oder-k-plus-1-fehlerhaft', 'A_109', 'Leuchtmittel', 2, 3, TAGS + ['genau'], V, 13, 'Leuchtmittel', C,
     '''In einem anderen Betrieb sind $[[o.p]]\\,\\%$ der erzeugten Leuchtmittel fehlerhaft. Eine Stichprobe vom Umfang $n = [[o.n]]$ wird untersucht.

Kreuzen Sie die Wahrscheinlichkeit an, dass $[[o.k]]$ oder $[[o.k1]]$ fehlerhafte Leuchtmittel in der Stichprobe zu finden sind.''',
     'Die Ereignisse „genau $[[o.k]]$“ und „genau $[[o.k1]]$“ schließen einander aus – die Wahrscheinlichkeiten werden addiert.',
     '$P(X = [[o.k]]) + P(X = [[o.k1]])$ [[o.A]]')

# ---------------------------------------------------------------- Leuchtmittel c) (Ausdruck deuten)
V = []
for p, n, k, sw in G.grid([5, 3, 4, 6, 8, 2], [100, 50, 80, 120], [2, 3, 4, 5, 6], [0, 1], n=400):
    pp, qq = dm(p / 100), dm(round(1 - p / 100, 2))
    expr = f'\\binom{{{n}}}{{{k}}} \\cdot {pp}^{{{k}}} \\cdot {qq}^{{{n - k}}}' if not sw else f'\\binom{{{n}}}{{{k}}} \\cdot {qq}^{{{k}}} \\cdot {pp}^{{{n - k}}}'
    ev = [f'Genau {k} der {n} Leuchtmittel sind fehlerhaft.', f'Genau {k} der {n} Leuchtmittel funktionieren einwandfrei.',
          f'Höchstens {k} der {n} Leuchtmittel sind fehlerhaft.', f'Mindestens {k} der {n} Leuchtmittel sind fehlerhaft.']
    if sw:
        ev[0], ev[1] = ev[1], ev[0]
    addmc(V, ev, p=p, n=n, ex=expr)
G.mc('leuchtmittel-binomialausdruck-deuten', 'A_109', 'Leuchtmittel', 1, 2, TAGS + ['ereignis', 'ausdruck-deuten'], V, 13, 'Leuchtmittel', C,
     '''In einem anderen Betrieb sind $[[o.p]]\\,\\%$ der erzeugten Leuchtmittel fehlerhaft. Eine Stichprobe vom Umfang $n = [[o.n]]$ wird untersucht.

Kreuzen Sie dasjenige Ereignis an, dessen Wahrscheinlichkeit durch den folgenden Ausdruck berechnet wird:

$$[[o.ex]]$$''',
     'Die Basis mit dem Exponenten unter dem Binomialkoeffizienten gehört zu dem Merkmal, das genau so oft auftreten soll.',
     'Der Ausdruck ist $P(X = k)$ einer Binomialverteilung: [[o.A]]', calc=False)

# ---------------------------------------------------------------- Zimmerei (Ausdruck mit Gegenereignis deuten)
V = []
GOODS = [('Fichtenstämmen', 'Fichtenstämme'), ('Lärchenbrettern', 'Lärchenbretter'), ('Kanthölzern', 'Kanthölzer')]
for k, typ, g in G.grid([2, 3, 4, 5, 6, 7], [0, 1, 2, 3], [0, 1, 2], n=80):
    ev = {'mehr': f'Mehr als {k} {GOODS[g][1]} sind von minderer Qualität.', 'mind': f'Mindestens {k} {GOODS[g][1]} sind von minderer Qualität.',
          'hoe': f'Höchstens {k} {GOODS[g][1]} sind von minderer Qualität.', 'wen': f'Weniger als {k} {GOODS[g][1]} sind von minderer Qualität.'}
    expr, ok = [(f'1 - P(X \\le {k})', 'mehr'), (f'1 - P(X < {k})', 'mind'), (f'1 - P(X > {k})', 'hoe'), (f'1 - P(X \\ge {k})', 'wen')][typ]
    addmc(V, [ev[ok]] + [v for kk, v in ev.items() if kk != ok], ex=expr, gd=GOODS[g][0])
G.mc('zimmerei-gegenwahrscheinlichkeit-deuten', 'A_099', 'Zimmerei', 1, 2, TAGS + ['gegenereignis', 'ausdruck-deuten'], V, 13, 'Zimmerei', C,
     '''Ein Betrieb überprüft eine Lieferung von [[o.gd]]. Erfahrungsgemäß ist ein bestimmter Prozentsatz davon von minderer Qualität und daher nicht verwendbar. $X$ ist die Anzahl der Stücke von minderer Qualität in einer Lieferung.

Kreuzen Sie an, welche Wahrscheinlichkeit mit dem Ausdruck $[[o.ex]]$ beschrieben wird.''',
     '$1 - P(\\ldots)$ ist die Wahrscheinlichkeit des Gegenereignisses. Gegenereignis von $X \\le k$ ist $X > k$, von $X < k$ ist $X \\ge k$.',
     '$[[o.ex]]$ ist die Wahrscheinlichkeit des Gegenereignisses: [[o.A]]', calc=False)

# ---------------------------------------------------------------- Schülerzahlen (keine Abmeldung)
V = []
for p, n in G.grid([5, 3, 4, 6, 8, 2], [53, 40, 45, 60, 68, 75, 82], n=60):
    q = p / 100
    addmc(V, [pc((1 - q) ** n), pc(1 - (1 - q) ** n), pc(n * q * (1 - q) ** (n - 1)), pc((1 - q) ** (n - 1))], p=p, n=n, mu=r(n * q, 2))
G.mc('schuelerzahlen-keine-abmeldung', 'A_215', 'Schülerzahlen', 1, 2, TAGS + ['keiner'], V, 14, 'Schülerzahlen', C,
     '''An einer höheren Schule sind $[[o.n]]$ Schülerinnen und Schüler angemeldet. Die Wahrscheinlichkeit, dass sich eine Schülerin oder ein Schüler am ersten Schultag wieder abmeldet, liegt erfahrungsgemäß bei $[[o.p]]\\,\\%$.

Kreuzen Sie die Wahrscheinlichkeit an, dass sich von den $[[o.n]]$ angemeldeten Schülerinnen und Schülern keine/keiner am ersten Schultag wieder abmeldet.''',
     'Jede Person bleibt mit der Wahrscheinlichkeit $1 - [[o.p]]\\,\\%$ angemeldet; alle $[[o.n]]$ müssen bleiben.',
     '$P(X = 0) = (1 - p)^{[[o.n]]}$ [[o.A]] (Der Ausdruck $n \\cdot p = [[o.mu]]$ wäre die erwartete Anzahl an Abmeldungen.)')


# ---------------------------------------------------------------- Dorffest (Gegenereignisse zuordnen)
def ph(q, j, who):
    if j == 0 and q == 'höchstens':
        return f'kein {who[0]} gewinnt'
    return f'{q} {j} {who[0] if j == 1 else who[1]} {"gewinnt" if j == 1 else "gewinnen"}'


V = []
WHO = [('Mädchen', 'Mädchen'), ('Bub', 'Buben')]
for a, b, w, alt in G.grid([0, 1, 2, 3], [1, 2, 3], [0, 1], [0, 1], n=96):
    who = WHO[w]
    l1 = ph('weniger als', a + 1, who) if alt and a >= 1 else ph('höchstens', a, who)
    l2 = ph('mehr als', b - 1, who) if alt and b >= 2 else ph('mindestens', b, who)
    P = lambda t: f'$1 - P($„{t}“$)$'
    V.append({'l1': f'$P($„{l1}“$)$', 'l2': f'$P($„{l2}“$)$', 'r1': P(ph('mindestens', a + 1, who)), 'r2': P(ph('höchstens', b - 1, who)),
              'r3': P(ph('mindestens', a if a >= 1 else a + 2, who)), 'r4': P(ph('höchstens', b, who))})
G.match('dorffest-gegenereignisse-zuordnen', 'A_135', 'Dorffest', 2, 3, TAGS + ['gegenereignis'], V, 16, 'Dorffest', C,
        '''Bei einem Dorffest werden unter den Kindern einige Preise verlost.

Ordnen Sie den beiden Wahrscheinlichkeiten jeweils die dazu äquivalente Wahrscheinlichkeit aus A bis D zu.''',
        'Gegenereignis von „höchstens $k$“ ist „mindestens $k + 1$“; Gegenereignis von „mindestens $k$“ ist „höchstens $k - 1$“.',
        '[[o.l1]] $=$ [[o.r1]], [[o.l2]] $=$ [[o.r2]]', nl=2, nr=4, calc=False)

# ---------------------------------------------------------------- Natur in Zahlen c) (mindestens x % überleben)
V = []
for p, n, pct in G.grid([25, 20, 30, 35, 15], [20, 24, 30, 40, 16], [30, 20, 40, 25], n=400):
    q = p / 100
    k = math.ceil(pct * n / 100 - 1e-9)
    addmc(V, [pc(1 - cdf(n, q, k - 1)), pc(1 - cdf(n, q, k)), pc(cdf(n, q, k)), pc(pmf(n, q, k))], p=p, n=n, pct=pct, k=k)
G.mc('erdmaennchen-mindestens-prozent-ueberleben', 'A_136', 'Natur in Zahlen', 2, 3, TAGS + ['mindestens'], V, 16, 'Natur in Zahlen', C,
     '''Erdmännchen leben im südlichen Afrika. Es wird angenommen: In freier Wildbahn beträgt die Wahrscheinlichkeit, dass ein Jungtier überlebt, unabhängig voneinander $[[o.p]]\\,\\%$. In einer Erdmännchen-Kolonie werden $[[o.n]]$ Jungtiere geboren.

Kreuzen Sie die Wahrscheinlichkeit an, dass mindestens $[[o.pct]]\\,\\%$ davon überleben.''',
     '$[[o.pct]]\\,\\%$ von $[[o.n]]$ – auf die nächste ganze Zahl aufrunden, denn es zählen nur ganze Tiere.',
     'Mindestens $[[o.k]]$ Jungtiere: $P(X \\ge [[o.k]]) = 1 - P(X \\le [[o.k]] - 1)$ [[o.A]]')

# ---------------------------------------------------------------- Natur in Zahlen c) (Ausdrücke ↔ Ereignisse)
V = []
for p, m, (i, j) in G.grid([25, 20, 30, 35, 40], [3, 2, 4, 5], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], n=120):
    pp, qq = dm(p / 100), dm(round(1 - p / 100, 2))
    ex = [f'$P(E) = {pp}^{{{m}}}$', f'$P(E) = 1 - {pp}^{{{m}}}$', f'$P(E) = {qq}^{{{m}}}$', f'$P(E) = 1 - {qq}^{{{m}}}$']
    ev = [f'$E =$ „alle {m} Jungtiere überleben“', f'$E =$ „mindestens 1 Jungtier überlebt nicht“', f'$E =$ „keines der Jungtiere überlebt“',
          f'$E =$ „mindestens 1 Jungtier überlebt“']
    rest = [x for x in range(4) if x not in (i, j)]
    V.append({'l1': ex[i], 'l2': ex[j], 'r1': ev[i], 'r2': ev[j], 'r3': ev[rest[0]], 'r4': ev[rest[1]], 'p': p, 'm': m})
G.match('erdmaennchen-ausdruecke-ereignisse-zuordnen', 'A_136', 'Natur in Zahlen', 1, 2, TAGS + ['gegenereignis', 'ausdruck-deuten'], V, 16, 'Natur in Zahlen', C,
        '''In einer anderen Region beträgt die Wahrscheinlichkeit, dass ein Erdmännchen-Jungtier überlebt, unabhängig voneinander $[[o.p]]\\,\\%$. Ein Erdmännchen-Weibchen bringt $[[o.m]]$ Jungtiere zur Welt.

Ordnen Sie den beiden Wahrscheinlichkeiten jeweils das passende Ereignis aus A bis D zu.''',
        '$p^m$: alle überleben; $(1 - p)^m$: keines überlebt; $1 - \\ldots$ ist jeweils das Gegenereignis.',
        '[[o.l1]]: [[o.r1]]; [[o.l2]]: [[o.r2]]', nl=2, nr=4, calc=False)

# ---------------------------------------------------------------- Marillenernte (Formel aufstellen)
V = []
EVM = ['keine der ausgewählten Marillen weist Schäden auf', 'alle ausgewählten Marillen weisen Schäden auf',
       'mindestens eine der ausgewählten Marillen weist Schäden auf', 'mindestens eine der ausgewählten Marillen weist keine Schäden auf']
for p, t in G.grid([12, 8, 10, 15, 6, 18, 9, 14], [0, 1, 2, 3], n=32):
    pp, qq = dm(p / 100), dm(round(1 - p / 100, 2))
    f = [f'${qq}^n$', f'${pp}^n$', f'$1 - {qq}^n$', f'$1 - {pp}^n$']
    addmc(V, [f[t]] + [x for i, x in enumerate(f) if i != t], p=p, ev=EVM[t])
G.mc('marillen-formel-binomial-keine-alle', 'A_139', 'Marillenernte', 1, 2, TAGS + ['formel', 'gegenereignis'], V, 17, 'Marillenernte', C,
     '''Man geht davon aus, dass in einer Region $[[o.p]]\\,\\%$ der Marillen Schäden aufweisen. Aus der gesamten Ernte wird eine Zufallsstichprobe von $n$ Stück Marillen ausgewählt.

Kreuzen Sie die Formel zur Berechnung der folgenden Wahrscheinlichkeit an: $P($„[[o.ev]]“$)$''',
     '„Keine“ bzw. „alle“: Produkt von $n$ gleichen Faktoren. „Mindestens eine“: Gegenereignis von „keine“.',
     '$P($„[[o.ev]]“$) =$ [[o.A]]', calc=False)

# ---------------------------------------------------------------- Zimt (Summenausdruck deuten)
V = []
for p, n, j in G.grid([2, 3, 4, 5, 1], [50, 40, 60, 80], [1, 2, 3], n=60):
    pp, qq = dm(p / 100), dm(round(1 - p / 100, 2))
    terms = [f'{qq}^{{{n}}}', f'{n} \\cdot {pp} \\cdot {qq}^{{{n - 1}}}', f'\\binom{{{n}}}{{2}} \\cdot {pp}^{{2}} \\cdot {qq}^{{{n - 2}}}',
             f'\\binom{{{n}}}{{3}} \\cdot {pp}^{{3}} \\cdot {qq}^{{{n - 3}}}']
    ev = [f'Höchstens {j} der {n} Säckchen sind nicht korrekt verschlossen.', f'Genau {j} der {n} Säckchen sind nicht korrekt verschlossen.',
          f'Mindestens {j} der {n} Säckchen sind nicht korrekt verschlossen.', f'Mehr als {j} der {n} Säckchen sind nicht korrekt verschlossen.']
    addmc(V, ev, p=p, n=n, ex=' + '.join(terms[:j + 1]))
G.mc('zimt-summenausdruck-deuten', 'A_164', 'Zimt', 2, 2, TAGS + ['hoechstens', 'ausdruck-deuten'], V, 17, 'Zimt', C,
     '''Zimtpulver wird in einer Anlage automatisch in Säckchen verpackt. Aus Erfahrung weiß man, dass $[[o.p]]\\,\\%$ der Säckchen nicht korrekt verschlossen sind. Eine Zufallsstichprobe von $[[o.n]]$ Säckchen wird kontrolliert.

Kreuzen Sie das Ereignis $E$ an, dessen Wahrscheinlichkeit mit dem folgenden Ausdruck berechnet wird:

$$P(E) = [[o.ex]]$$''',
     'Die Summanden sind $P(X = 0)$, $P(X = 1)$, … ($X$ … Anzahl nicht korrekt verschlossener Säckchen).',
     'Der Ausdruck ist $P(X = 0) + \\ldots$ bis zum letzten Summanden, also: [[o.A]]', calc=False)

# ---------------------------------------------------------------- Wirksamkeit von Medikamenten (Terme deuten)
V = []
EVW = ['Keine der $n$ Frauen zeigt eine positive Wirkung.', 'Mindestens eine der $n$ Frauen zeigt eine positive Wirkung.',
       'Bei allen $n$ Frauen wirkt das Medikament positiv.', 'Mindestens eine der $n$ Frauen zeigt keine positive Wirkung.']
for p, t in G.grid([60, 55, 65, 70, 75, 80, 85], [0, 1, 2, 3], n=28):
    pp, qq = dm(p / 100), dm(round(1 - p / 100, 2))
    ex = [f'{qq}^n', f'1 - {qq}^n', f'{pp}^n', f'1 - {pp}^n'][t]
    addmc(V, [EVW[t]] + [x for i, x in enumerate(EVW) if i != t], p=p, ex=ex)
G.mc('medikament-terme-binomial-deuten', 'A_048', 'Wirksamkeit von Medikamenten', 1, 2, TAGS + ['ausdruck-deuten', 'gegenereignis'], V, 24, 'Wirksamkeit von Medikamenten', C,
     '''Ein Schmerzmittel wirkt erfahrungsgemäß in $[[o.p]]\\,\\%$ aller Fälle positiv. In den anderen Fällen zeigt es keine positive Wirkung. $n$ Frauen nehmen das Medikament ein.

Kreuzen Sie an, was durch den Term $[[o.ex]]$ in diesem Sachzusammenhang berechnet wird.''',
     '$1 - [[o.p]]\\,\\%$ ist die Wahrscheinlichkeit, dass das Medikament bei einer Frau nicht positiv wirkt. „$1 - \\ldots$“ führt zum Gegenereignis.',
     '$[[o.ex]]$ ist die Wahrscheinlichkeit für: [[o.A]]', calc=False)

merge('BHS_TEIL_A', ['leuchtmittel-binomialmodell-begruenden', 'leuchtmittel-k-oder-k-plus-1-fehlerhaft', 'leuchtmittel-binomialausdruck-deuten'])
merge('BHS_TEIL_A', ['erdmaennchen-mindestens-prozent-ueberleben', 'erdmaennchen-ausdruecke-ereignisse-zuordnen'])
