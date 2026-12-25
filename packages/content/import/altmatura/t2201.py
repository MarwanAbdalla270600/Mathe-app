"""Altmatura AHS, Haupttermin 2022 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2
from t1lib import frac, col, poly

seed(22011)
P = 'ahs-2022-PT1-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))

# ---------------------------------------------------------------- 01 Werte von Termen
T = Alt(P + '01', 'terme-vorzeichen-auf-jeden-fall-positiv', 'Werte von Termen', ['typ 1', 'terme', 'vorzeichen', 'ungleichung'], grade=9, diff=2)
T.mc2('a1', 'AG 2.1', 'Nachstehend sind fünf Terme mit $a \\in \\mathbb{R}$ und $[[o.dom]]$ gegeben.\n\nKreuzen Sie die beiden Terme an, deren Wert auf jeden Fall positiv ist.',
      'Bestimmen Sie für Zähler und Nenner bzw. für jeden Faktor das Vorzeichen. Testen Sie bei Unsicherheit Werte nahe an den Bereichsgrenzen.', '[[o.a1R1]] und [[o.a1R2]]')
TERMS = [('\\frac{a - 1}{a}', lambda a: (a - 1) / a), ('\\frac{1 - 2 \\cdot a}{a}', lambda a: (1 - 2 * a) / a), ('\\frac{a}{1 - a}', lambda a: a / (1 - a)), ('a^2 - 1', lambda a: a * a - 1),
         ('-a', lambda a: -a), ('a^2 + 1', lambda a: a * a + 1), ('1 - a', lambda a: 1 - a), ('a^3', lambda a: a ** 3), ('a + 1', lambda a: a + 1), ('\\frac{1}{a}', lambda a: 1 / a),
         ('2 \\cdot a - 1', lambda a: 2 * a - 1), ('\\frac{a + 1}{a - 1}', lambda a: (a + 1) / (a - 1)), ('a \\cdot (a - 1)', lambda a: a * (a - 1)), ('a - a^2', lambda a: a - a * a)]
DOMS = {'a < 0': [-x / 7 for x in range(1, 200)], '0 < a < 1': [x / 200 for x in range(1, 200)], 'a > 1': [1 + x / 7 for x in range(1, 200)]}
V = []
for dom, xs in DOMS.items():
    pos = [t for t, f in TERMS if all(f(a) > 0 for a in xs if abs(a - 1) > 1e-9)]
    neg = [t for t, f in TERMS if t not in pos]
    for t2, f3 in grid(list(itertools.combinations(pos, 2)), list(itertools.combinations(neg, 3)), n=20):
        V.append(dict(dom=dom, a1R1=f'${t2[0]}$', a1R2=f'${t2[1]}$', a1F1=f'${f3[0]}$', a1F2=f'${f3[1]}$', a1F3=f'${f3[2]}$'))
T.write(V)

# ---------------------------------------------------------------- 02 Quadratische Gleichung
T = Alt(P + '02', 'quadratische-gleichung-parameter-zwei-loesungen', 'Quadratische Gleichung', ['typ 1', 'quadratische-gleichung', 'diskriminante', 'parameter'], grade=10, diff=3)
T.mc('a1', 'AG 2.3', 'Gegeben ist die folgende quadratische Gleichung in der Variablen $x$:\n\n$[[o.eq]]$ mit $a \\in \\mathbb{R}$\n\nKreuzen Sie diejenige Bedingung an, die genau für alle Werte von $a$ gilt, für die die Gleichung zwei verschiedene Lösungen in $\\mathbb{R}$ hat.',
     'Bringen Sie die Gleichung auf die Form $c_2 \\cdot x^2 + c_1 \\cdot x + c_0 = 0$. Zwei verschiedene Lösungen gibt es genau dann, wenn die Diskriminante positiv ist.', '$[[o.norm]]$; Diskriminante $> 0$ ergibt [[o.a1A]]')
V = []
for p, q, r, s in grid([3, 4, 2, 5], [2, 1, 3], [6, 4, -6, 8, 2, -4], [-4, 3, -1, 5, 0]):
    k = p - q
    if k <= 0:
        continue
    t = Fr(s) + Fr(r * r, 4 * k)
    lhs = f'{p} \\cdot x^2 + a'
    rhs = f'{q} \\cdot x^2' if q != 1 else 'x^2'
    rhs += (f' + {r} \\cdot x' if r > 0 else f' - {-r} \\cdot x') + (f' + {s}' if s > 0 else (f' - {-s}' if s < 0 else ''))
    lead = 'x^2' if k == 1 else f'{k} \\cdot x^2'
    norm = f'{lead} {"-" if r > 0 else "+"} {abs(r)} \\cdot x + (a {"-" if s > 0 else "+"} {abs(s)}) = 0' if s else f'{lead} {"-" if r > 0 else "+"} {abs(r)} \\cdot x + a = 0'
    t2 = -Fr(s) + Fr(r * r, 4 * k)
    ops = [f'$a < {num(t)}$', f'$a > {num(t)}$', f'$a < {num(t2)}$' if t2 != t else f'$a < {num(t + 1)}$', f'$a > {num(t2)}$' if t2 != t else f'$a > {num(t + 1)}$']
    if len(set(ops)) < 4:
        continue
    V.append(dict(eq=f'{lhs} = {rhs}', norm=norm, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 03 Punkt einer Geraden
T = Alt(P + '03', 'punkt-auf-gerade-fehlende-koordinate', 'Punkt einer Geraden', ['typ 1', 'gerade', 'parameterdarstellung', 'punkt'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Gegeben sind die Gerade $g\\colon X = [[o.P]] + s \\cdot [[o.v]]$ mit $s \\in \\mathbb{R}$ und der Punkt $A = [[o.A]]$ mit $a \\in \\mathbb{R}$.\n\nDer Punkt $A$ liegt auf der Geraden $g$. Kreuzen Sie den zutreffenden Wert von $a$ an.',
     'Bestimmen Sie den Parameter $s$ aus den bekannten Koordinaten und setzen Sie ihn in die fehlende Koordinate ein.', '$s = [[o.s]]$, also [[o.a1A]]')
V = []
for Pp, v, s, miss in grid([(1, 2, -5), (0, -3, 4), (2, 1, 0), (-1, 4, 2), (3, -2, 1)], [(-3, 7, 2), (2, -1, 3), (1, 4, -2), (-2, 3, 5), (4, 1, -1)], [-3, 2, 3, -2, 4], [2, 0, 1]):
    A = [p + s * x for p, x in zip(Pp, v)]
    a = A[miss]
    Ash = list(A)
    Ash[miss] = 'a'
    w1 = Pp[miss] - s * v[miss]
    w2 = Pp[miss] + (s + 1) * v[miss]
    w3 = s * v[miss]
    ops = [a, w1, w2, w3]
    if len(set(ops)) < 4:
        continue
    V.append(dict(P=col(*Pp), v=col(*v), A='\\begin{pmatrix} ' + ' \\\\ '.join(str(x) for x in Ash) + ' \\end{pmatrix}', s=s, a1A=f'$a = {a}$', a1B=f'$a = {w1}$', a1C=f'$a = {w2}$', a1D=f'$a = {w3}$'))
T.write(V)

# ---------------------------------------------------------------- 04–06 im SRDP-Pool
skip(P + '04', 'im-srdp-pool', 'srdp-ag-normalvektoren-im-raum-skalarprodukt')
skip(P + '05', 'im-srdp-pool', 'srdp-ag-berechnungen-am-dreieck-hoehe-zuordnen')
skip(P + '06', 'im-srdp-pool', 'srdp-ag-intervalle-winkelfunktionen-vorzeichen')

# ---------------------------------------------------------------- 07 Eigenschaften reeller Funktionen
T = Alt(P + '07', 'funktionseigenschaften-formal-zuordnen', 'Eigenschaften reeller Funktionen', ['typ 1', 'funktionseigenschaften', 'symmetrie', 'monotonie'], grade=10, diff=2)
T.match('a1', 'FA 1.5', 'Nachstehend sind Eigenschaften einer reellen Funktion $f$ angegeben.\n\nOrdnen Sie den vier Eigenschaften jeweils die zutreffende Aussage aus A bis F zu.', 'Übersetzen Sie jede Bedingung in Worte: Was bedeutet sie für den Graphen?', '[[o.sol]]')
PROP = [('Für alle $x \\in \\mathbb{R}$ gilt: $f(x) = f(-x)$.', 'Der Graph von $f$ ist symmetrisch zur senkrechten Achse.'),
        ('Für ein bestimmtes $m \\in \\mathbb{R}^+$ gilt: $f(x + m) = f(x)$ für alle $x \\in \\mathbb{R}$.', '$f$ ist periodisch.'),
        ('Für alle $x_1, x_2 \\in \\mathbb{R}$ mit $x_1 < x_2$ gilt: $f(x_1) > f(x_2)$.', '$f$ ist streng monoton fallend.'),
        ('Für alle $x_1, x_2 \\in \\mathbb{R}$ mit $x_1 < x_2$ gilt: $f(x_1) < f(x_2)$.', '$f$ ist streng monoton steigend.'),
        ('Für alle $x \\in \\mathbb{R}$ gilt: $f(x) \\neq 0$.', 'Der Graph von $f$ hat keinen Schnittpunkt mit der $x$-Achse.'),
        ('Für alle $x \\in \\mathbb{R}$ gilt: $f(-x) = -f(x)$.', 'Der Graph von $f$ ist symmetrisch zum Koordinatenursprung.'),
        ('Für alle $x \\in \\mathbb{R}$ gilt: $f(x) \\leq f(2)$.', '$f$ hat an der Stelle $2$ ein globales Maximum.')]
EXTRA = ['Der Graph von $f$ hat eine Asymptote.', '$f$ hat genau eine Nullstelle.', 'Der Graph von $f$ ist eine Gerade.']
V = []
for combo in itertools.permutations(range(len(PROP)), 4):
    if R.random() > 0.3:
        continue
    rest = [PROP[i][1] for i in range(len(PROP)) if i not in combo] + EXTRA
    dd = R.sample(rest, 2)
    d = dict(sol='; '.join(f'{PROP[i][0]} → {PROP[i][1]}' for i in combo))
    for n, i in enumerate(combo, 1):
        d[f'a1l{n}'], d[f'a1r{n}'] = PROP[i]
    d['a1r5'], d['a1r6'] = dd
    V.append(d)
T.write(V[:300])

# ---------------------------------------------------------------- 08 im SRDP-Pool
skip(P + '08', 'im-srdp-pool', 'srdp-fa-lineare-funktion-differenzenquotient')

# ---------------------------------------------------------------- 09 Indirekte Proportionalität
T = Alt(P + '09', 'indirekte-proportionalitaet-zuordnung-erkennen', 'Indirekte Proportionalität', ['typ 1', 'indirekte-proportionalitaet', 'potenzfunktion', 'zuordnung'], grade=10, diff=2)
T.mc('a1', 'FA 3.4', 'Gegeben sind sechs Zuordnungen mit $x \\in \\mathbb{R}^+$.\n\nKreuzen Sie diejenige Zuordnung an, die eine indirekte Proportionalität beschreibt.', 'Eine indirekte Proportionalität hat die Form $x \\mapsto \\frac{c}{x} = c \\cdot x^{-1}$ mit $c > 0$.', '[[o.a1A]]', keys='ABCDEF')
V = []
for c, form, sh in grid([3, 2, 4, 5, 6, 8], range(3), range(4)):
    ok = [f'$x \\mapsto {c} \\cdot x^{{-1}}$', f'$x \\mapsto \\frac{{{c}}}{{x}}$', f'$x \\mapsto \\frac{{{2 * c}}}{{2 \\cdot x}}$'][form]
    wr = [f'$x \\mapsto {c} - x$', f'$x \\mapsto -\\frac{{x}}{{{c}}}$', f'$x \\mapsto \\frac{{{c}}}{{x^2}}$', f'$x \\mapsto {c}^{{-x}}$', f'$x \\mapsto x^{{-{c}}}$', f'$x \\mapsto \\frac{{x}}{{{c}}}$', f'$x \\mapsto {c} \\cdot x$']
    wr = wr[sh:] + wr[:sh]
    V.append(dict(a1A=ok, a1B=wr[0], a1C=wr[1], a1D=wr[2], a1E=wr[3], a1F=wr[4]))
T.write(V)

# ---------------------------------------------------------------- 10–17 im SRDP-Pool
skip(P + '10', 'im-srdp-pool', 'srdp-fa-ungerade-potenzfunktion-werte')
skip(P + '11', 'im-srdp-pool', 'srdp-fa-halbwertszeit-gleichungen')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-toene-amplitude-und-frequenz')
skip(P + '13', 'im-srdp-pool', 'srdp-an-koerpermasse-baby')
skip(P + '14', 'im-srdp-pool', 'srdp-an-mittlere-geschwindigkeit-graph')
skip(P + '15', 'im-srdp-pool', 'srdp-an-regeln-des-differenzierens')
skip(P + '16', 'im-srdp-pool', 'srdp-an-stammfunktion-werte-aus-flaechen')
skip(P + '17', 'im-srdp-pool', 'srdp-an-polynomfunktion-dritten-grades-tiefpunkt-hochpunkt')

# ---------------------------------------------------------------- 18 Gartenteich
T = Alt(P + '18', 'integral-aenderungsrate-absolute-aenderung', 'Gartenteich', ['typ 1', 'integral', 'aenderungsrate', 'stammfunktion'], grade=12, diff=2)
T.gap('a1', 'AN 4.3', 'Die Funktion $f$ beschreibt modellhaft die momentane Änderungsrate [[o.gr]] in Abhängigkeit von der Zeit $t$ ($t$ in [[o.tu]], $f(t)$ in [[o.ru]]). Die Funktion $F$ ist eine Stammfunktion von $f$ mit $F(0) = [[o.F0]]$ und $F([[o.T]]) = [[o.FT]]$.\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Das Integral $\\int_0^{[[o.T]]} f(t)\\,\\mathrm{d}t$ hat den Wert **(1)** und beschreibt die **(2)** [[o.gr]] im Zeitintervall $\\lbrack 0; [[o.T]] \\rbrack$.',
      'Hauptsatz: $\\int_0^{[[o.T]]} f(t)\\,\\mathrm{d}t = F([[o.T]]) - F(0)$. Das Integral einer Änderungsrate ergibt eine Änderung des Bestands.', '$F([[o.T]]) - F(0) = [[o.FT]] - [[o.F0p]] = [[o.v]]$: [[o.a1g1a]] und [[o.a1g2a]].')
V = []
for (gr, tu, ru), T_, F0, FT in grid([('des Wasserstands eines Gartenteichs', 'Tagen', 'mm/Tag'), ('der Temperatur in einem Raum', 'Stunden', '°C/h'), ('des Wasservolumens in einem Becken', 'Minuten', 'L/min'),
                                    ('der Anzahl der Besucher/innen in einem Museum', 'Stunden', 'Personen/h')], [7, 5, 6, 8], [2, 5, -1, 4, 0], [0, 7, 3, -2, 6]):
    if FT == F0:
        continue
    val = FT - F0
    o1 = [f'${val}$', f'${-val}$', f'${FT}$' if FT not in (val, -val) else f'${val + F0 + 1}$']
    if len(set(o1)) < 3:
        continue
    V.append(dict(gr=gr, tu=tu, ru=ru, T=T_, F0=F0, FT=FT, F0p=f'({F0})' if F0 < 0 else F0, v=val, a1g1a=o1[0], a1g1b=o1[1], a1g1c=o1[2], a1g2a='absolute Änderung', a1g2b='mittlere Änderungsrate', a1g2c='relative Änderung'))
T.write(V)

# ---------------------------------------------------------------- 19 Vermögensverteilung
T = Alt(P + '19', 'vermoegensverteilung-anteile-gegenteil', 'Vermögensverteilung', ['typ 1', 'diagramm', 'prozent', 'interpretation'], grade=9, diff=2)
T.gap('a1', 'WS 1.1', 'Die nachstehende Tabelle zeigt, welche relativen Anteile [[o.was]] die reichsten Teile der Bevölkerung in einem bestimmten Jahr besaßen.\n\n| | reichstes 1 % | reichste 5 % | reichste 10 % | reichste 50 % |\n|---|---|---|---|---|\n| Anteil | [[o.a]] % | [[o.b]] % | [[o.c]] % | [[o.d]] % |\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. In diesem Jahr besaßen die **(1)** der Bevölkerung insgesamt **(2)** [[o.was2]].',
      'Die übrigen Teile der Bevölkerung besitzen den Rest auf 100 %. Nur Anteile, die sich direkt aus der Tabelle ergeben, sind „jedenfalls“ richtig.', '[[o.a1g1a]] besaßen $100\\,\\% - [[o.top]]\\,\\% = [[o.res]]\\,\\%$: [[o.a1g2a]].')
V = []
for (a, b, c, d), (was, was2), k in grid([(23, 43, 56, 96), (20, 38, 52, 94), (25, 45, 60, 97), (18, 35, 48, 92)], [('am Nettovermögen', 'des Nettovermögens'), ('am Gesamteinkommen', 'des Gesamteinkommens')], range(4)):
    groups = [(1, a), (5, b), (10, c), (50, d)]
    g, s = groups[k]
    other = groups[(k + 1) % 4]
    o1 = [f'ärmsten {100 - g} %', f'reichsten {g + 1} %', f'ärmsten {100 - other[0]} %']
    o2 = [f'{100 - s} %', f'{s} %', f'mehr als {100 - s + 30} %' if 100 - s + 30 < 100 else f'weniger als {100 - s - 1} %']
    V.append(dict(was=was, was2=was2, a=a, b=b, c=c, d=d, top=s, res=100 - s, a1g1a=o1[0], a1g1b=o1[1], a1g1c=o1[2], a1g2a=o2[0], a1g2b=o2[1], a1g2c=o2[2]))
T.write(V)

# ---------------------------------------------------------------- 20 Durchschnittseinkommen
T = Alt(P + '20', 'durchschnittseinkommen-gewichtetes-mittel', 'Durchschnittseinkommen', ['typ 1', 'arithmetisches-mittel', 'gewichtetes-mittel', 'prozent'], grade=9, diff=2)
T.mc('a1', 'WS 1.3', 'Von allen Beschäftigten eines bestimmten Unternehmens arbeiten [[o.p1]] % im Vertrieb und [[o.p2]] % in der Produktion. Die übrigen Beschäftigten arbeiten in der Verwaltung.\n\n'
     '| Abteilung | durchschnittliches Nettojahreseinkommen pro Person (in Euro) |\n|---|---|\n| Vertrieb | $[[o.e1]]$ |\n| Produktion | $[[o.e2]]$ |\n| Verwaltung | $[[o.e3]]$ |\n\n'
     'Kreuzen Sie das durchschnittliche Nettojahreseinkommen pro Person für dieses Unternehmen an.', 'Gewichten Sie die Durchschnittseinkommen mit den Anteilen der Abteilungen (Verwaltung: $[[o.p3]]\\,\\%$).', '[[o.calc]] $= [[o.res]]$, also [[o.a1A]]')
V = []
for (p1, p2), (e1, e2, e3) in grid([(40, 52), (35, 50), (30, 60), (45, 40), (25, 65), (50, 35)], [(26376, 28511, 23427), (31200, 29800, 27400), (24500, 27300, 22800), (29900, 33100, 26200), (27600, 25400, 30100)]):
    p3 = 100 - p1 - p2
    res = (p1 * e1 + p2 * e2 + p3 * e3) / 100
    w1 = (e1 + e2 + e3) / 3
    w2 = (p1 * e1 + p2 * e2) / 100
    w3 = (p2 * e1 + p1 * e2 + p3 * e3) / 100
    ops = [round(x, 2) for x in (res, w1, w2, w3)]
    if len(set(ops)) < 4:
        continue
    eur = lambda x: f'€ ${dm(x)}$'
    calc = f'${dm(p1 / 100)} \\cdot {e1} + {dm(p2 / 100)} \\cdot {e2} + {dm(p3 / 100)} \\cdot {e3}$'
    V.append(dict(p1=p1, p2=p2, p3=p3, e1=e1, e2=e2, e3=e3, calc=calc, res=dm(ops[0]), a1A=eur(ops[0]), a1B=eur(ops[1]), a1C=eur(ops[2]), a1D=eur(ops[3])))
T.write(V)

# ---------------------------------------------------------------- 21–24 im SRDP-Pool
skip(P + '21', 'im-srdp-pool', 'srdp-ws-neugeborene')
skip(P + '22', 'im-srdp-pool', 'srdp-ws-sportwettbewerb')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-wahrscheinlichkeitsverteilung-fehlende-werte-ergaenzen')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-binomial-intervallwahrscheinlichkeit-aus-erwartungswert')
