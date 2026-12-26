"""Altmatura AHS, 1. Nebentermin 2017 (September 2017) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(17021)
P = 'ahs-2017-PT2-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


skip(P + '01', 'dublette', 'am-ahs1-zahlenmengen-allgemeine-aussagen-z-q-r-c')

# ---------------------------------------------------------------- 02 Lösungen einer quadratischen Gleichung
T = Alt(P + '02', 'quadratische-gleichung-loesungsfall-bedingung-lueckentext', 'Lösungen einer quadratischen Gleichung', ['typ 1', 'quadratische gleichung', 'lösungsfälle', 'diskriminante'], grade=9, diff=2)
T.gap('a1', 'AG 2.3', 'Gegeben ist die quadratische Gleichung $x^2 + p \\cdot x [[o.qs]] = 0$ mit $p \\in \\mathbb{R}$.\n\nErgänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.\n\nDiese Gleichung hat **(1)**, wenn **(2)** gilt.',
      'Nach der kleinen Lösungsformel ist $x = -\\frac{p}{2} \\pm \\sqrt{\\frac{p^2}{4} [[o.mq]]}$. Entscheidend ist das Vorzeichen des Ausdrucks unter der Wurzel.', '[[o.a1g1a]], [[o.a1g2a]]')
CASES = [('zwei verschiedene reelle Lösungen', '>'), ('genau eine reelle Lösung', '='), ('keine reelle Lösung', '<')]
V = []
for q, (sol, rel) in grid([x for x in range(-12, 13) if x], CASES):
    if q < 0 and rel != '>':
        continue
    qs = f'+ {q}' if q > 0 else f'- {-q}'
    mq = f'- {q}' if q > 0 else f'+ {-q}'
    cond = lambda r: f'$\\frac{{p^2}}{{4}} {mq} {r} 0$'
    rels = ['>', '=', '<']
    o1 = [s for s, _ in CASES if s != sol]; o2 = [cond(r) for r in rels if r != rel]
    R.shuffle(o1); R.shuffle(o2)
    V.append(dict(qs=qs, mq=mq, a1g1a=sol, a1g1b=o1[0], a1g1c=o1[1], a1g2a=cond(rel), a1g2b=o2[0], a1g2c=o2[1]))
T.write(V)

skip(P + '03', 'im-srdp-pool', 'srdp-ag-projektwoche-gleichungen-waehlen')

# ---------------------------------------------------------------- 04 Würstelstand
T = Alt(P + '04', 'verkaufsvektoren-gewinn-skalarprodukt', 'Würstelstand', ['typ 1', 'vektoren', 'skalarprodukt', 'modellierung'], grade=10, diff=2)
T.mc('a1', 'AG 3.2', 'Ein [[o.who]] führt Aufzeichnungen über einen bestimmten Tag:\n\n| Sorte | verkaufte Portionen | Verkaufspreis pro Portion (in €) | Einkaufspreis pro Portion (in €) |\n|---|---|---|---|\n[[o.tab]]\n\nDie Spalten können als Vektoren angeschrieben werden: $A$ … Anzahl der verkauften Portionen, $B$ … Verkaufspreise, $C$ … Einkaufspreise.\n\nKreuzen Sie den Ausdruck an, der [[o.q]] beschreibt.',
     'Ein Skalarprodukt aus Anzahlen und Preisen pro Portion liefert einen Gesamtbetrag in Euro.', '[[o.a1A]]')
NAMES = {'Würstelstandbesitzer': ['Frankfurter', 'Debreziner', 'Burenwurst', 'Käsekrainer', 'Bratwurst'], 'Eisstandbesitzer': ['Vanille', 'Schokolade', 'Erdbeere', 'Zitrone', 'Pistazie'],
         'Kebabstandbesitzer': ['Kebab', 'Dürüm', 'Falafel', 'Pide', 'Lahmacun']}
V = []
for who, kind in grid(list(NAMES), ['gew', 'ums', 'kost', 'stueck']):
    for _ in range(3):
        rows = [(n, R.randint(8, 30), R.choice([2.7, 3.0, 2.8, 3.2, 3.5, 4.0]), R.choice([0.9, 1.2, 1.0, 1.4, 1.1])) for n in NAMES[who]]
        tab = '\n'.join(f'| {n} | ${a}$ | ${dm(b, 2)}$ | ${dm(c, 2)}$ |' for n, a, b, c in rows)
        q, ok = {'gew': ('den an diesem Tag erzielten Gesamtgewinn', 'A \\cdot (B - C)'), 'ums': ('die an diesem Tag erzielten Gesamteinnahmen', 'A \\cdot B'),
                 'kost': ('die gesamten Einkaufskosten der an diesem Tag verkauften Portionen', 'A \\cdot C'), 'stueck': ('den Gewinn pro Portion für jede Sorte (als Vektor)', 'B - C')}[kind]
        wr = ['A \\cdot B - C', 'A \\cdot (C - B)', '(A \\cdot B) \\cdot C', 'A + B - C', 'A \\cdot B', 'A \\cdot C', 'B - C', 'A \\cdot (B - C)', 'C - B']
        if kind == 'gew':
            wr.remove('A \\cdot B')
        V.append(dict(who=who, tab=tab, q=q, **four(f'${ok}$', [f'${w}$' for w in wr])))
T.write(V)

skip(P + '05', 'dublette', 'am-ahs1-kraefte-gleichgewicht-vierter-vektor')
skip(P + '06', 'dublette', 'am-ahs1-neigung-hoehenunterschied-laenge-winkel-formel')

# ---------------------------------------------------------------- 07 Funktionstypen
T = Alt(P + '07', 'funktionsgleichungen-grapheneigenschaften-zuordnen', 'Funktionstypen', ['typ 1', 'funktionstypen', 'graphen', 'zuordnen'], grade=10, diff=2)
T.match('a1', 'FA 1.4', 'Im Folgenden sind vier Funktionsgleichungen (mit $a, b \\in \\mathbb{R}^+$, bei der Exponentialfunktion $b \\neq 1$) sowie Beschreibungen von Graphen reeller Funktionen angeführt.\n\nOrdnen Sie den vier Funktionsgleichungen jeweils die passende Beschreibung zu.',
        'Überlegen Sie für jeden Funktionstyp: Definitionsbereich, Nullstellen, Symmetrie, Periodizität und Verhalten für große $|x|$.', '[[o.sol]]')
TY = [('$f(x) = a \\cdot \\sin(b \\cdot x)$', 'Der Graph ist periodisch und verläuft abwechselnd zwischen $-a$ und $a$.'),
      ('$f(x) = a \\cdot b^x$', 'Der Graph hat keine Nullstelle, schneidet die senkrechte Achse bei $a$ und nähert sich auf einer Seite der waagrechten Achse an.'),
      ('$f(x) = a \\cdot \\sqrt{x} + b$', 'Der Graph ist nur für $x \\geq 0$ definiert, beginnt im Punkt $(0 \\mid b)$ und steigt immer langsamer.'),
      ('$f(x) = a \\cdot x + b$', 'Der Graph ist eine steigende Gerade, die die senkrechte Achse bei $b$ schneidet.'),
      ('$f(x) = a \\cdot x^2 + b$', 'Der Graph ist eine nach oben offene, zur senkrechten Achse symmetrische Parabel mit dem tiefsten Punkt $(0 \\mid b)$.'),
      ('$f(x) = \\frac{a}{x}$', 'Der Graph besteht aus zwei Ästen und ist an der Stelle $x = 0$ nicht definiert.'),
      ('$f(x) = a \\cdot x^3$', 'Der Graph ist streng monoton steigend, punktsymmetrisch zum Ursprung und hat dort einen Sattelpunkt.')]
V = []
for (idx,) in grid(list(itertools.permutations(range(len(TY)), 6)), n=60):
    ch = idx[:4]; rest = idx[4:]
    V.append(dict(sol='; '.join(f'{TY[i][0]} ↔ {TY[i][1]}' for i in ch), **{f'a1l{n + 1}': TY[i][0] for n, i in enumerate(ch)},
                  **{f'a1r{n + 1}': TY[i][1] for n, i in enumerate(ch)}, a1r5=TY[rest[0]][1], a1r6=TY[rest[1]][1]))
T.write(V)

# ---------------------------------------------------------------- 08 Wert eines Gegenstandes
T = Alt(P + '08', 'lineare-wertminderung-parameter-deuten', 'Wert eines Gegenstandes', ['typ 1', 'lineare funktion', 'parameter', 'deutung'], grade=9, diff=1)
T.mc('a1', 'FA 2.3', 'Der Wert [[o.obj]] $t$ [[o.u]] nach der Anschaffung wird mit $W(t)$ angegeben und kann mit der Gleichung $W(t) = [[o.eq]]$ ($k, d \\in \\mathbb{R}^+$, $W(t)$ in Euro) berechnet werden.\n\nKreuzen Sie die zutreffende Deutung der Parameter $k$ und $d$ an.',
     '$d$ ist der Funktionswert an der Stelle $t = 0$, $k$ beschreibt die konstante Änderung pro Zeiteinheit.', '[[o.a1A]]')
V = []
for obj, (u, u1), form, rep in grid(['eines Autos', 'einer Maschine', 'eines Computers', 'eines Traktors', 'einer Küche'], [('Jahre', 'Jahr'), ('Monate', 'Monat')], ['-k \\cdot t + d', 'd - k \\cdot t'], range(2)):
    ok = f'$d$ ist der Anschaffungswert (in Euro), $k$ ist die Wertminderung pro {u1} (in Euro).'
    wr = [f'$k$ ist der Anschaffungswert (in Euro), $d$ ist die Wertminderung pro {u1} (in Euro).', f'$d$ ist der Anschaffungswert (in Euro), $k$ ist die prozentuelle Wertminderung pro {u1}.',
          f'$d$ ist der Wert nach einem {u1} (in Euro), $k$ ist die Wertminderung pro {u1} (in Euro).', f'$d$ ist der Anschaffungswert (in Euro), $k$ ist die Anzahl der {u}, nach der der Gegenstand wertlos ist.',
          f'$d$ ist die gesamte Wertminderung (in Euro), $k$ ist der Wert pro {u1} (in Euro).']
    V.append(dict(obj=obj, u=u, eq=form, **four(ok, wr)))
T.write(V)

skip(P + '09', 'grafikgebunden', 'Parametervergleich zweier kubischer Funktionen nur aus der Abbildung ablesbar')

# ---------------------------------------------------------------- 10 Exponentialfunktion
T = Alt(P + '10', 'exponentialfunktion-aus-zwei-funktionswerten', 'Exponentialfunktion', ['typ 1', 'exponentialfunktion', 'funktionsgleichung', 'parameter'], grade=10, diff=1)
T.mc('a1', 'FA 5.1', 'Von einer Exponentialfunktion $f$ sind die Funktionswerte $f(0) = [[o.c]]$ und $f([[o.n]]) = [[o.v]]$ bekannt.\n\nKreuzen Sie eine Funktionsgleichung von $f$ an.',
     'Setzen Sie $f(x) = c \\cdot a^x$ an. Aus $f(0)$ folgt $c$, aus $f([[o.n]])$ folgt $a^{[[o.n]]} = \\frac{[[o.v]]}{[[o.c]]}$.', '$a^{[[o.n]]} = [[o.r]]$, also [[o.a1A]]')
V = []
for c, a, n in grid([12, 5, 3, 8, 20, 50, 64], [2, 3, Fr(1, 2), Fr(3, 2), 4, Fr(1, 4)], [2, 3, 4]):
    v = c * a ** n
    if v.denominator != 1 if isinstance(v, Fr) else False:
        continue
    r = a ** n
    ok = f'$f(x) = {c} \\cdot {dm(float(a))}^x$'
    wr = [f'$f(x) = {c} \\cdot {dm(float(r))}^x$', f'$f(x) = {dm(float(a))} \\cdot {c}^x$', f'$f(x) = {c} \\cdot {dm(round(float(r) / n, 4))}^x$', f'$f(x) = {c} + {dm(float((v - c) / n))} \\cdot x$', f'$f(x) = {c} \\cdot {dm(float(a + 1))}^x$']
    o = four(ok, wr)
    if o:
        V.append(dict(c=c, n=n, v=dm(float(v)), r=dm(float(r)), **o))
T.write(V)

skip(P + '11', 'dublette', 'am-ahs1-bleiplatte-strahlungsintensitaet-dicke-berechnen')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-periodizitaet-periodenlaenge-1-aus-6')

# ---------------------------------------------------------------- 13 Angestelltengehalt
T = Alt(P + '13', 'gehalt-durchschnittliche-erhoehung-prozentuelle-aenderung', 'Angestelltengehalt', ['typ 1', 'änderungsmaße', 'relative änderung', 'prozent'], grade=9, diff=1)
T.mc('a1', 'AN 1.1', 'Das monatliche Bruttogehalt einer bestimmten Person betrug im Jahr $[[o.y]]$ $[[o.G]]$ Euro. In den folgenden $[[o.n]]$ Jahren ist es durchschnittlich um $[[o.d]]$ Euro pro Jahr gestiegen.\n\nKreuzen Sie die prozentuelle Änderung des monatlichen Bruttogehalts im gesamten Zeitraum von $[[o.y]]$ bis $[[o.y2]]$ an.',
     'Berechnen Sie zuerst die absolute Änderung im gesamten Zeitraum und dividieren Sie dann durch den Ausgangswert.', '$\\frac{[[o.n]] \\cdot [[o.d]]}{[[o.G]]} \\approx [[o.r]]$, also [[o.a1A]]')
V = []
for G, d, n, y in grid([2160, 1800, 2400, 2950, 3200], [75, 120, 150, 225, 90], [4, 5, 6, 8], [2008, 2010, 2012]):
    r = n * d / G
    vals = [r, d / G, n * d / (G + n * d), (G + n * d) / G, d / G * n / 2]
    vals = [round(100 * v, 2) for v in vals]
    o = four(f'$\\approx {dm(vals[0])}\\,\\%$', [f'$\\approx {dm(v)}\\,\\%$' for v in vals[1:]])
    if o:
        V.append(dict(G=eu(G, 0), d=d, n=n, y=y, y2=y + n, r=dm(round(r, 4)), **o))
T.write(V)

skip(P + '14', 'dublette', 'am-ahs1-wasserstand-differenzenquotient-grenzwert-deuten')

# ---------------------------------------------------------------- 15 Sinusfunktion und Cosinusfunktion
T = Alt(P + '15', 'funktion-und-ableitung-beziehung-mit-parameter', 'Sinusfunktion und Cosinusfunktion', ['typ 1', 'ableitung', 'winkelfunktionen', 'kettenregel'], grade=11, diff=2)
T.mc('a1', 'AN 3.1', 'Gegeben sind die Funktionen $f$ mit $f(x) = [[o.f]]$ und $g$ mit $g(x) = [[o.g]]$ mit $a \\in \\mathbb{R}$.\n\nKreuzen Sie diejenige Gleichung an, die für alle $a \\in \\mathbb{R}$ und alle $x \\in \\mathbb{R}$ gilt.',
     'Leiten Sie $f$ und $g$ mithilfe der Kettenregel ab.', "$f'(x) = [[o.fd]]$ und $g'(x) = [[o.gd]]$, also [[o.a1A]]")
PAIRS = [('\\sin(a \\cdot x)', 'a \\cdot \\cos(a \\cdot x)', 'a \\cdot \\cos(a \\cdot x)', '-a^2 \\cdot \\sin(a \\cdot x)',
          lambda a, x: math.sin(a * x), lambda a, x: a * math.cos(a * x), lambda a, x: a * math.cos(a * x), lambda a, x: -a * a * math.sin(a * x)),
         ('\\cos(a \\cdot x)', '-a \\cdot \\sin(a \\cdot x)', '-a \\cdot \\sin(a \\cdot x)', '-a^2 \\cdot \\cos(a \\cdot x)',
          lambda a, x: math.cos(a * x), lambda a, x: -a * math.sin(a * x), lambda a, x: -a * math.sin(a * x), lambda a, x: -a * a * math.cos(a * x)),
         ('\\sin(a \\cdot x)', '\\cos(a \\cdot x)', 'a \\cdot \\cos(a \\cdot x)', '-a \\cdot \\sin(a \\cdot x)',
          lambda a, x: math.sin(a * x), lambda a, x: math.cos(a * x), lambda a, x: a * math.cos(a * x), lambda a, x: -a * math.sin(a * x)),
         ('\\mathrm{e}^{a \\cdot x}', 'a \\cdot \\mathrm{e}^{a \\cdot x}', 'a \\cdot \\mathrm{e}^{a \\cdot x}', 'a^2 \\cdot \\mathrm{e}^{a \\cdot x}',
          lambda a, x: math.exp(a * x), lambda a, x: a * math.exp(a * x), lambda a, x: a * math.exp(a * x), lambda a, x: a * a * math.exp(a * x))]
STM = [("a \\cdot f'(x) = g(x)", lambda F, G, Fd, Gd, a, x: a * Fd(a, x) - G(a, x)), ("g'(x) = f(x)", lambda F, G, Fd, Gd, a, x: Gd(a, x) - F(a, x)),
       ("a \\cdot g(x) = f'(x)", lambda F, G, Fd, Gd, a, x: a * G(a, x) - Fd(a, x)), ("f(x) = a \\cdot g'(x)", lambda F, G, Fd, Gd, a, x: F(a, x) - a * Gd(a, x)),
       ("f'(x) = g(x)", lambda F, G, Fd, Gd, a, x: Fd(a, x) - G(a, x)), ("g'(x) = a \\cdot f(x)", lambda F, G, Fd, Gd, a, x: Gd(a, x) - a * F(a, x)),
       ("g'(x) = -a^2 \\cdot f(x)", lambda F, G, Fd, Gd, a, x: Gd(a, x) + a * a * F(a, x)), ("f'(x) = a \\cdot g(x)", lambda F, G, Fd, Gd, a, x: Fd(a, x) - a * G(a, x)),
       ("g(x) = a \\cdot f(x)", lambda F, G, Fd, Gd, a, x: G(a, x) - a * F(a, x)), ("g'(x) = a \\cdot g(x)", lambda F, G, Fd, Gd, a, x: Gd(a, x) - a * G(a, x))]
V = []
for fs, gs, fds, gds, F, G, Fd, Gd in PAIRS:
    truth = [all(abs(s(F, G, Fd, Gd, a, x)) < 1e-9 for a in (-2, .5, 1.7, 3) for x in (-1, .3, 2)) for _, s in STM]
    tr = [STM[i][0] for i, t in enumerate(truth) if t]; fa = [STM[i][0] for i, t in enumerate(truth) if not t]
    for t in tr:
        for _ in range(6):
            V.append(dict(f=fs, g=gs, fd=fds, gd=gds, **four(f'${t}$', [f'${w}$' for w in fa])))
T.write(V)

skip(P + '16', 'grafikgebunden', 'Parameter λ nur aus den abgebildeten Graphen von f und f′ ablesbar')

# ---------------------------------------------------------------- 17 Zeit-Weg-Funktion
T = Alt(P + '17', 'monotonie-kruemmung-im-kontext-ableitungsaussagen', 'Zeit-Weg-Funktion', ['typ 1', 'ableitung', 'monotonie', 'krümmung', 'deutung'], grade=11, diff=2)
T.mc2('a1', 'AN 3.3', '[[o.ctx]] Innerhalb des Beobachtungszeitraums ist die Funktion $[[o.f]]$ streng monoton [[o.mono]] und [[o.kr]].\n\nKreuzen Sie die beiden für diesen Beobachtungszeitraum zutreffenden Aussagen an.',
      "Monotonie bestimmt das Vorzeichen von $[[o.f]]'$, die Krümmung das Vorzeichen von $[[o.f]]''$ (also ob $[[o.f]]'$ wächst oder fällt).", SOL2)
CT = [('Die geradlinige Bewegung eines Autos wird mithilfe der Zeit-Weg-Funktion $s$ beschrieben.', 's', 'Die Geschwindigkeit des Autos'),
      ('Das Wasservolumen in einem Becken wird durch die Funktion $V$ in Abhängigkeit von der Zeit beschrieben.', 'V', 'Die momentane Änderungsrate des Wasservolumens'),
      ('Die Höhe einer Pflanze wird durch die Funktion $h$ in Abhängigkeit von der Zeit beschrieben.', 'h', 'Die Wachstumsgeschwindigkeit der Pflanze')]
V = []
for (ctx, f, rate), up, convex in grid(CT, [True, False], [True, False]):
    if f == 's' and not up:
        continue
    st = [(f'{rate} wird immer größer.', convex), (f'{rate} wird immer kleiner.', not convex),
          (f"Die Funktionswerte von ${f}'$ sind negativ.", not up), (f"Die Funktionswerte von ${f}'$ sind positiv.", up),
          (f"Die Funktionswerte von ${f}''$ sind negativ.", not convex), (f"Die Funktionswerte von ${f}''$ sind positiv.", convex),
          (f'Der Wert des Differenzenquotienten von ${f}$ im Beobachtungszeitraum ist negativ.', not up),
          (f'Der Wert des Differenzialquotienten von ${f}$ wird immer kleiner.', not convex)]
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    V += [dict(ctx=ctx, f=f, mono='wachsend' if up else 'fallend', kr='linksgekrümmt' if convex else 'rechtsgekrümmt', **d) for d in pick(tr, fa, 6)]
T.write(V)

# ---------------------------------------------------------------- 18 Flächeninhaltsberechnung
T = Alt(P + '18', 'flaeche-zwischen-zwei-graphen-integralausdruecke', 'Flächeninhaltsberechnung', ['typ 1', 'integral', 'fläche zwischen graphen'], grade=12, diff=3)
T.mc2('a1', 'AN 4.3', 'Die Graphen der Polynomfunktionen $f$ und $g$ schneiden einander an den Stellen $[[o.p]]$, $[[o.q]]$ und $[[o.r]]$. Im Intervall $([[o.p]]; [[o.q]])$ verläuft der Graph von [[o.top1]] oberhalb jenes von [[o.bot1]], im Intervall $([[o.q]]; [[o.r]])$ ist es umgekehrt. Die beiden Graphen begrenzen zwei Flächenstücke mit dem Gesamtinhalt $A$.\n\nKreuzen Sie die beiden Gleichungen an, die den Inhalt $A$ richtig angeben.',
      'Auf jedem Teilintervall muss „obere minus untere Funktion“ integriert werden; ein Integral über beide Teilintervalle hinweg hebt Teilflächen teilweise auf.', SOL2)
V = []
for (p, q, r), ftop in grid([(-3, 0, 3), (-2, 1, 4), (-4, -1, 2), (0, 2, 5), (-1, 2, 3), (-5, 0, 1)], [True, False]):
    I = lambda a, b, s: f'\\int_{{{a}}}^{{{b}}} ({s}) \\, \\mathrm{{d}}x'
    fg, gf = 'f(x) - g(x)', 'g(x) - f(x)'
    t1, t2 = (fg, gf) if ftop else (gf, fg)
    st = [(f'$A = {I(p, q, t1)} + {I(q, r, t2)}$', True), (f'$A = \\left| {I(p, q, fg)} \\right| + \\left| {I(q, r, fg)} \\right|$', True),
          (f'$A = {I(p, q, t1)} - {I(q, r, t1)}$', True), (f'$A = \\left| {I(p, r, fg)} \\right|$', False), (f'$A = {I(p, r, t1)}$', False),
          (f'$A = {I(p, q, t2)} + {I(q, r, t1)}$', False), (f'$A = {I(p, q, t1)} + {I(q, r, t1)}$', False), (f'$A = \\left| {I(p, q, fg)} + {I(q, r, fg)} \\right|$', False)]
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    V += [dict(p=p, q=q, r=r, top1='$f$' if ftop else '$g$', bot1='$g$' if ftop else '$f$', **d) for d in pick(tr, fa, 5)]
T.write(V)

# ---------------------------------------------------------------- 19 Stängel-Blatt-Diagramme
T = Alt(P + '19', 'zwei-staengel-blatt-diagramme-vergleichen', 'Stängel-Blatt-Diagramme', ['typ 1', 'stängel-blatt-diagramm', 'median', 'spannweite', 'statistik'], grade=10, diff=2)
T.mc2('a1', 'WS 1.1', 'Die nachstehenden Stängel-Blatt-Diagramme zeigen die Anzahl der Kinobesucher/innen je Vorstellung der Filme A und B im Lauf einer Woche (Stängel: Zehner, Blatt: Einer).\n\nFilm A:\n\n| Stängel | Blätter |\n|---|---|\n[[o.sa]]\n\nFilm B:\n\n| Stängel | Blätter |\n|---|---|\n[[o.sb]]\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Zählen Sie die Werte, ordnen Sie sie und bestimmen Sie Median, Spannweite, Summe und Maximum.', SOL2)
def med(d):
    d = sorted(d); n = len(d)
    return d[n // 2] if n % 2 else Fr(d[n // 2 - 1] + d[n // 2], 2)
def sbt(d):
    return '\n'.join(f'| ${s}$ | ' + ' '.join(f'${x % 10}$' for x in sorted(d) if x // 10 == s) + ' |' for s in sorted({x // 10 for x in d}))
V = []
for _ in range(400):
    A = [R.randint(20, 79) for _ in range(R.randint(9, 14))]; B = [R.randint(15, 89) for _ in range(R.randint(9, 14))]
    if len(A) == len(B) or med(A) == med(B) or max(A) - min(A) == max(B) - min(B) or sum(A) == sum(B) or max(A) == max(B):
        continue
    st = [('Es gab in dieser Woche mehr Vorstellungen des Films A als des Films B.', len(A) > len(B)), ('Es gab in dieser Woche mehr Vorstellungen des Films B als des Films A.', len(B) > len(A)),
          ('Der Median der Anzahl der Besucher/innen ist bei Film A größer als bei Film B.', med(A) > med(B)), ('Der Median der Anzahl der Besucher/innen ist bei Film B größer als bei Film A.', med(B) > med(A)),
          ('Die Spannweite der Anzahl der Besucher/innen ist bei Film A kleiner als bei Film B.', max(A) - min(A) < max(B) - min(B)),
          ('Die Gesamtanzahl der Besucher/innen in dieser Woche war bei Film A größer als bei Film B.', sum(A) > sum(B)),
          ('In einer Vorstellung des Films B waren mehr Besucher/innen als in jeder einzelnen Vorstellung des Films A.', max(B) > max(A))]
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    if len(tr) >= 2 and len(fa) >= 3:
        V += [dict(sa=sbt(A), sb=sbt(B), **d) for d in pick(tr, fa, 1)]
    if len(V) >= 40:
        break
T.write(V)

# ---------------------------------------------------------------- 20 Schätzwert für eine Wahrscheinlichkeit
T = Alt(P + '20', 'stichproben-zusammenfassen-schaetzwert-wahrscheinlichkeit', 'Schätzwert für eine Wahrscheinlichkeit', ['typ 1', 'relative häufigkeit', 'schätzen', 'wahrscheinlichkeit'], grade=10, diff=1)
T.mc('a1', 'WS 2.2', 'Eine Maschine erzeugt ein Produkt, von dem jeweils $[[o.n]]$ Stück in eine Packung kommen. Nach einer Neueinstellung der Maschine werden $[[o.k]]$ Packungen kontrolliert; die Anzahlen defekter Stücke betragen [[o.list]].\n\nKreuzen Sie einen möglichst zuverlässigen Schätzwert für die Wahrscheinlichkeit $p$ an, dass ein Stück fehlerhaft ist.',
     'Verwenden Sie alle kontrollierten Stücke gemeinsam: Anzahl aller defekten Stücke durch Anzahl aller kontrollierten Stücke.', '$p \\approx \\frac{[[o.s]]}{[[o.N]]}$, also [[o.a1A]]')
V = []
for n, k in grid([50, 100, 200, 250], [3, 4, 5]):
    for _ in range(3):
        ds = [R.randint(1, max(3, n // 15)) for _ in range(k)]
        S = sum(ds); N = n * k
        vals = [Fr(S, N), Fr(S, n), Fr(max(ds), n), Fr(sorted(ds)[k // 2], n), Fr(ds[0], n), Fr(S, k * 100) if n != 100 else Fr(S, N + n)]
        o = four(f'$p \\approx {dm(round(float(vals[0]), 4))}$', [f'$p \\approx {dm(round(float(v), 4))}$' for v in vals[1:]])
        if o:
            V.append(dict(n=n, k=k, list=', '.join(f'${d}$' for d in ds[:-1]) + f' und ${ds[-1]}$', s=S, N=N, **o))
T.write(V)

# ---------------------------------------------------------------- 21 Mensch ärgere Dich nicht
T = Alt(P + '21', 'hoechstens-n-versuche-mindestens-ein-erfolg', 'Mensch ärgere Dich nicht', ['typ 1', 'wahrscheinlichkeit', 'gegenereignis', 'würfel'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', 'Bei einem Würfelspiel darf eine Spielfigur erst dann auf das Spielfeld gesetzt werden, wenn mit einem fairen Spielwürfel [[o.ev]] geworfen wird. Dafür stehen höchstens $[[o.n]]$ Versuche zur Verfügung.\n\nKreuzen Sie die Wahrscheinlichkeit an, mit der die Spielfigur nach höchstens $[[o.n]]$ Versuchen auf das Spielfeld gesetzt werden darf.',
     'Betrachten Sie das Gegenereignis: In keinem der Versuche gelingt der gewünschte Wurf.', '$1 - \\left([[o.q]]\\right)^{[[o.n]]} \\approx [[o.p]]$, also [[o.a1A]]')
V = []
for (ev, p), n in grid([('ein Sechser', Fr(1, 6)), ('ein Einser oder ein Sechser', Fr(1, 3)), ('eine gerade Augenzahl', Fr(1, 2)), ('eine Augenzahl größer als vier', Fr(1, 3)), ('ein Fünfer', Fr(1, 6)), ('eine Primzahl', Fr(1, 2)), ('eine Augenzahl kleiner als drei', Fr(1, 3))], [2, 3, 4, 5, 6]):
    q = 1 - p
    vals = [1 - q ** n, n * p, p ** n, q ** n, 1 - p ** n, p * q ** (n - 1)]
    vals = [round(float(v), 4) for v in vals if v < 1]
    o = four(f'$\\approx {dm(vals[0])}$', [f'$\\approx {dm(v)}$' for v in vals[1:]])
    if o:
        V.append(dict(ev=ev, n=n, q=fr(q), p=dm(vals[0]), **o))
T.write(V)

skip(P + '22', 'grafikgebunden', 'Wahrscheinlichkeiten müssen aus einem Säulendiagramm abgelesen werden')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-reifen-mindestens-einer-defekt')
skip(P + '24', 'dublette', 'am-ahs1-telefonumfrage-symmetrisches-konfidenzintervall-bestimmen')
