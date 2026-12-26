"""Altmatura AHS, 2. Nebentermin 2021 (Jänner 2022) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid
from t1lib import frac, col, poly

seed(21031)
P = 'ahs-2021-PT3-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))

# ---------------------------------------------------------------- 01 Zahlendarstellungen
T = Alt(P + '01', 'zahlendarstellungen-bruch-dezimalzahl', 'Zahlendarstellungen', ['typ 1', 'zahlenmengen', 'dezimalzahl', 'bruch'], grade=9, diff=2)
T.mc2('a1', 'AG 1.1', 'Für Zahlen gibt es verschiedene Darstellungsmöglichkeiten. So ist etwa $\\frac{1}{2} = 0{,}5$ als endliche Dezimalzahl oder $\\frac{1}{6} = 0{,}1\\dot{6}$ als periodische Dezimalzahl darstellbar.\n\n'
      'Kreuzen Sie die beiden zutreffenden Aussagen an.', 'Rationale Zahlen sind genau die Brüche ganzer Zahlen; ihre Dezimaldarstellung ist endlich oder periodisch. Irrationale Zahlen haben eine unendliche, nichtperiodische Dezimaldarstellung.', '[[o.a1R1]] und [[o.a1R2]]')
TR = ['Jede rationale Zahl lässt sich als endliche Dezimalzahl oder als periodische Dezimalzahl darstellen.', 'Es gibt Quadratwurzeln natürlicher Zahlen, die nicht als Bruch zweier ganzer Zahlen dargestellt werden können.',
      'Jede endliche Dezimalzahl kann als Bruch zweier ganzer Zahlen dargestellt werden.', 'Jede periodische Dezimalzahl ist eine rationale Zahl.', 'Es gibt reelle Zahlen, die weder endliche noch periodische Dezimalzahlen sind.']
FA = ['Jede reelle Zahl kann als Bruch zweier ganzer Zahlen dargestellt werden.', 'Jeder Bruch zweier ganzer Zahlen kann als endliche Dezimalzahl dargestellt werden.', 'Es gibt rationale Zahlen, die man nicht als Bruch zweier ganzer Zahlen darstellen kann.',
      'Die Quadratwurzel jeder natürlichen Zahl ist eine irrationale Zahl.', 'Jede unendliche Dezimalzahl ist periodisch.', 'Jede irrationale Zahl lässt sich als periodische Dezimalzahl darstellen.']
V = [dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]) for t2, f3 in grid(list(itertools.combinations(TR, 2)), list(itertools.combinations(FA, 3)), n=120)]
T.write(V)

# ---------------------------------------------------------------- 02 Bremsvorgang
T = Alt(P + '02', 'bremsvorgang-gleichung-zeit-verzoegerung', 'Bremsvorgang', ['typ 1', 'gleichung', 'bewegung', 'text-in-term'], grade=9, diff=2)
T.mc('a1', 'AG 2.2', '[[o.wer]] fährt mit einer Geschwindigkeit von $[[o.v]]$ m/s und soll durch Bremsen zum Stillstand gebracht werden. Die Geschwindigkeit nimmt dabei pro Sekunde um $b$ m/s ab. '
     'Mit $t$ wird die Zeitdauer vom Beginn des Bremsvorgangs bis zum Stillstand bezeichnet ($t$ in s).\n\nKreuzen Sie die Gleichung an, die den Zusammenhang zwischen $t$ und $b$ beschreibt.', 'In $t$ Sekunden nimmt die Geschwindigkeit um $b \\cdot t$ ab; am Ende ist sie $0$.', '$[[o.v]] - b \\cdot t = 0$, also [[o.a1A]]')
V = []
for wer, v, form in grid(['Ein PKW', 'Ein Zug', 'Ein Motorrad', 'Ein Bus', 'Eine Radfahrerin'], [30, 25, 20, 15, 12, 35], range(4)):
    ok = [f'${v} = b \\cdot t$', f'$t = \\frac{{{v}}}{{b}}$', f'$b = \\frac{{{v}}}{{t}}$', f'${v} - b \\cdot t = 0$'][form]
    w = [f'$t = {v} \\cdot b$', f'$b = {v} - t$', f'$b \\cdot t = \\frac{{{v}}}{{2}}$', f'${v} + b \\cdot t = 0$', f'$t = \\frac{{b}}{{{v}}}$']
    w = R.sample(w, 3)
    V.append(dict(wer=wer, v=v, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2]))
T.write(V)

# ---------------------------------------------------------------- 03 Parameter einer quadratischen Gleichung
T = Alt(P + '03', 'quadratische-gleichung-parameter-genau-eine-loesung', 'Parameter einer quadratischen Gleichung', ['typ 1', 'quadratische-gleichung', 'diskriminante', 'parameter'], grade=10, diff=3)
T.mc('a1', 'AG 2.3', 'Gegeben ist die quadratische Gleichung $[[o.eq]] = 0$ mit dem Parameter $k \\in \\mathbb{R}$.\n\nKreuzen Sie die beiden Werte $k_1$ und $k_2$ von $k$ an, für die die Gleichung genau eine Lösung hat.',
     'Genau eine Lösung gibt es, wenn die Diskriminante $0$ ist.', 'Diskriminante: $[[o.D]] = 0$, also [[o.a1A]]')
V = []
for c, form in grid([4, 2, 3, 5, -2, 6, -3, 8], range(3)):
    if form == 0:
        eq, D, ks = f'x^2 + k \\cdot x {"+" if c > 0 else "-"} {abs(c)} \\cdot k', f'k^2 {"-" if c > 0 else "+"} {4 * abs(c)} \\cdot k', (0, 4 * c)
    elif form == 1:
        eq, D, ks = f'x^2 - k \\cdot x {"+" if c > 0 else "-"} {abs(c)} \\cdot k', f'k^2 {"-" if c > 0 else "+"} {4 * abs(c)} \\cdot k', (0, 4 * c)
    else:
        eq, D, ks = f'x^2 + 2 \\cdot k \\cdot x {"+" if c > 0 else "-"} {abs(c)} \\cdot k', f'4 \\cdot k^2 {"-" if c > 0 else "+"} {4 * abs(c)} \\cdot k', (0, c)
    pr = lambda a, b: f'$k_1 = {a}$, $k_2 = {b}$'
    ops = [pr(*ks), pr(0, -ks[1]), pr(ks[1], -ks[1]), pr(1, ks[1] + 1)]
    if len(set(ops)) < 4:
        continue
    V.append(dict(eq=eq, D=D, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 04–07 im SRDP-Pool
skip(P + '04', 'im-srdp-pool', 'srdp-ag-gleichungssystem-leere-loesungsmenge-gleichung-waehlen')
skip(P + '05', 'im-srdp-pool', 'srdp-ag-punkt-auf-einer-geraden-parameter')
skip(P + '06', 'im-srdp-pool', 'srdp-ag-treppe-steigungswinkel-grenzen')
skip(P + '07', 'im-srdp-pool', 'srdp-fa-wertepaare-intervalle')

# ---------------------------------------------------------------- 08 Schnittpunkte einer Geraden mit der x-Achse
T = Alt(P + '08', 'gerade-parameterbedingungen-lage-zur-x-achse', 'Schnittpunkte einer Geraden mit der x-Achse', ['typ 1', 'lineare-funktion', 'parameter', 'nullstelle'], grade=9, diff=2)
T.gap('a1', 'FA 2.3', 'Jede Gleichung der Form $y = [[o.k]] \\cdot x + [[o.d]]$ mit $[[o.k]], [[o.d]] \\in \\mathbb{R}$ beschreibt eine Gerade in der Ebene.\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Damit die Gerade [[o.cond]], müssen auf jeden Fall **(1)** und **(2)** gelten.',
      '$[[o.k]]$ ist die Steigung, $[[o.d]]$ der Abschnitt auf der $y$-Achse. Eine waagrechte Gerade hat die Steigung $0$.', '[[o.a1g1a]] und [[o.a1g2a]]')
CONDS = [('keinen Schnittpunkt mit der $x$-Achse hat', ('=0', '>0', '<0'), ('!=0', '=0', '<0')),
         ('unendlich viele gemeinsame Punkte mit der $x$-Achse hat', ('=0', '!=0', '>0'), ('=0', '!=0', '<0')),
         ('durch den Koordinatenursprung verläuft und nicht waagrecht ist', ('!=0', '=0', '>0'), ('=0', '!=0', '>0')),
         ('waagrecht oberhalb der $x$-Achse verläuft', ('=0', '>0', '!=0'), ('>0', '<0', '=0')),
         ('waagrecht unterhalb der $x$-Achse verläuft', ('=0', '<0', '!=0'), ('<0', '>0', '=0')),
         ('streng monoton fallend ist und durch den Koordinatenursprung verläuft', ('<0', '>0', '=0'), ('=0', '!=0', '<0'))]
OPS = {'=0': '= 0', '!=0': '\\neq 0', '>0': '> 0', '<0': '< 0'}
V = []
for (k, d), (cond, gk, gd) in grid([('k', 'd'), ('a', 'b'), ('m', 'c'), ('p', 'q')], CONDS):
    g1 = [f'${k} {OPS[o]}$' for o in gk]
    g2 = [f'${d} {OPS[o]}$' for o in gd]
    V.append(dict(k=k, d=d, cond=cond, a1g1a=g1[0], a1g1b=g1[1], a1g1c=g1[2], a1g2a=g2[0], a1g2b=g2[1], a1g2c=g2[2]))
T.write(V)

# ---------------------------------------------------------------- 09 Flächeninhalt von Rechtecken
T = Alt(P + '09', 'rechteck-laenge-aus-breite-indirekt-proportional', 'Flächeninhalt von Rechtecken', ['typ 1', 'indirekte-proportionalitaet', 'flaecheninhalt', 'funktionsgleichung'], grade=9, diff=1)
T.mc('a1', 'FA 3.4', 'Die Funktion $f$ ordnet [[o.was]] mit dem Flächeninhalt $[[o.A]]$ cm² [[o.zu]] zu ($x$, $f(x)$ in cm, $x > 0$).\n\nKreuzen Sie die zutreffende Funktionsgleichung an.', '[[o.hint]]', '[[o.a1A]]')
V = []
for A, kind in grid([26, 12, 30, 18, 40, 24, 50, 15], range(3)):
    if kind == 0:
        was, zu, hint, ok = 'der Breite $x$ eines Rechtecks', 'die Länge $f(x)$', 'Für ein Rechteck gilt: Flächeninhalt = Länge · Breite.', f'$f(x) = \\frac{{{A}}}{{x}}$'
        w = [f'$f(x) = {A} \\cdot x$', f'$f(x) = {A} - x$', f'$f(x) = \\frac{{{num(Fr(A, 2))}}}{{x}}$']
    elif kind == 1:
        was, zu, hint, ok = 'der Grundseitenlänge $x$ eines Dreiecks', 'die zugehörige Höhe $f(x)$', 'Für ein Dreieck gilt: Flächeninhalt = Grundseite · Höhe : 2.', f'$f(x) = \\frac{{{2 * A}}}{{x}}$'
        w = [f'$f(x) = \\frac{{{A}}}{{x}}$', f'$f(x) = \\frac{{{num(Fr(A, 2))}}}{{x}}$', f'$f(x) = {2 * A} \\cdot x$']
    else:
        was, zu, hint, ok = 'der Länge $x$ einer Parallelogrammseite', 'die zugehörige Höhe $f(x)$', 'Für ein Parallelogramm gilt: Flächeninhalt = Seite · zugehörige Höhe.', f'$f(x) = \\frac{{{A}}}{{x}}$'
        w = [f'$f(x) = \\frac{{{2 * A}}}{{x}}$', f'$f(x) = {A} \\cdot x$', f'$f(x) = \\frac{{x}}{{{A}}}$']
    V.append(dict(was=was, zu=zu, hint=hint, A=A, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2]))
T.write(V)

# ---------------------------------------------------------------- 10 Grad einer Polynomfunktion
T = Alt(P + '10', 'polynomgrad-mindestens-aus-eigenschaften', 'Grad einer Polynomfunktion', ['typ 1', 'polynomfunktion', 'grad', 'nullstellen'], grade=10, diff=3)
T.mc2('a1', 'FA 4.4', 'Von einer Polynomfunktion $f$ sind einzelne Eigenschaften bekannt.\n\nKreuzen Sie die beiden Eigenschaften an, aus denen jeweils folgt, dass der Grad von $f$ mindestens $[[o.m]]$ sein muss.',
      'Eine Polynomfunktion vom Grad $n$ hat höchstens $n$ Nullstellen, höchstens $n - 1$ Extremstellen und höchstens $n - 2$ Wendestellen.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for m in [4, 5, 6]:
    S = []
    for z in range(1, m + 2):
        S.append((f'$f$ hat genau ${z}$ verschiedene Nullstelle{"n" if z>1 else ""}.', z))
    for e in range(1, m + 1):
        S.append((f'$f$ hat genau ${e}$ lokale Extremstelle{"n" if e>1 else ""}.', e + 1))
    for w in range(1, m):
        S.append((f'$f$ hat genau ${w}$ Wendestelle{"n" if w>1 else ""}.', w + 2))
    tr = [s for s, b in S if b >= m]
    fa = [s for s, b in S if b < m - 0 and b >= 2]
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=15):
        V.append(dict(m=m, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 11–14 im SRDP-Pool
skip(P + '11', 'im-srdp-pool', 'srdp-fa-leistungsfaehigkeit-exponentielles-modell')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-situationen-exponentiell')
skip(P + '13', 'im-srdp-pool', 'srdp-an-intervallgrenze-aenderungsrate-null')
skip(P + '14', 'im-srdp-pool', 'srdp-an-traubensaft-monotonie-kruemmung')

# ---------------------------------------------------------------- 15 Zeit-Geschwindigkeit-Funktion
T = Alt(P + '15', 'geschwindigkeitsfunktion-aussagen-weg-beschleunigung', 'Zeit-Geschwindigkeit-Funktion', ['typ 1', 'geschwindigkeit', 'beschleunigung', 'weg'], grade=11, diff=3)
T.mc2('a1', 'AN 3.2', 'Für die Bewegung eines bestimmten Körpers gibt $v(t) = [[o.v]]$ die Geschwindigkeit zum Zeitpunkt $t$ an ($t$ in s, $v(t)$ in m/s, $0 \\leq t \\leq 30$).\n\n'
      'Unten stehend sind Aussagen über die Zeit-Weg-Funktion $s$ und die Zeit-Beschleunigung-Funktion $a$ für diese Bewegung angeführt ($s(t)$ in m, $a(t)$ in m/s²). Kreuzen Sie die beiden zutreffenden Aussagen an.',
      '$a = v\'$ und $s\' = v$. Der Weg in einem Zeitintervall ist das Integral von $v$.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for c, m in grid([Fr(1, 25), Fr(1, 50), Fr(3, 100), Fr(-1, 50), Fr(-1, 100), Fr(1, 20)], [3, 2, 5, 8, 10]):
    vf = lambda t: c * (t - 15) ** 2 + m
    if min(vf(0), vf(15), vf(30)) <= 0:
        continue
    vstr = poly([float(c), float(-30 * c), float(225 * c + m)], 't')
    s10 = c * (Fr(-5) ** 3 - Fr(-15) ** 3) / 3 + 10 * m
    s30 = 2250 * c + 30 * m
    amax = 'den Zeitpunkten $t = 0$ und $t = 30$' if False else ('$t = 30$' if c > 0 else '$t = 0$')
    Th = int(s30 // 50 * 50 + 50)
    tr = ['Es gibt einen Zeitpunkt $t_0 \\in \\lbrack 0; 30 \\rbrack$ mit $a(t_0) = 0$.', 'Für alle $t_1, t_2 \\in \\lbrack 0; 30 \\rbrack$ mit $t_2 > t_1$ gilt: $s(t_2) > s(t_1)$.',
          f'Es gilt: $s(30) - s(0) < {Th}$.', f'Im Intervall $\\lbrack 0; 30 \\rbrack$ ist die Beschleunigung bei {amax} am größten.']
    fa = [f'Es gilt: $s(10) - s(0) < {int(s10 // 2)}$.', 'Zum Zeitpunkt $t = 15$ ist die Beschleunigung maximal.', f'Es gilt: $s(30) - s(0) > {Th}$.', 'Für alle $t \\in \\lbrack 0; 30 \\rbrack$ gilt: $a(t) > 0$.',
          'Der Körper steht zum Zeitpunkt $t = 15$ still.']
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=4):
        V.append(dict(v=vstr, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 16–22 im SRDP-Pool
skip(P + '16', 'im-srdp-pool', 'srdp-an-monotonie-und-kruemmungsverhalten-vorzeichenwechsel')
skip(P + '17', 'im-srdp-pool', 'srdp-an-bestimmtes-integral-ausdruck')
skip(P + '18', 'im-srdp-pool', 'srdp-an-zufluss-und-abfluss-aussagen')
skip(P + '19', 'im-srdp-pool', 'srdp-ws-vokabeltest-boxplot-zuordnen')
skip(P + '20', 'im-srdp-pool', 'srdp-ws-ergaenzung-von-werten-median-mittel')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-feuerwehreinsatz-relative-haeufigkeit')
skip(P + '22', 'im-srdp-pool', 'srdp-ws-sektoren-eines-gluecksrads')

# ---------------------------------------------------------------- 23 Gewinnspiel
T = Alt(P + '23', 'gewinnspiel-erwartungswert-gewinn', 'Gewinnspiel', ['typ 1', 'erwartungswert', 'zufallsvariable', 'gewinn'], grade=11, diff=2)
T.mc('a1', 'WS 3.1', 'Auf [[o.wo]] ist ein Code für ein Gewinnspiel aufgedruckt.\n\n- Die Wahrscheinlichkeit, mit diesem Code einen Gewinn von € $[[o.g1]]$ zu erzielen, beträgt $[[o.p1]]$ %.\n- Die Wahrscheinlichkeit, mit diesem Code einen Gewinn von € $[[o.g2]]$ zu erzielen, beträgt $[[o.p2]]$ %.\n\n'
     'Es gibt keine weiteren Gewinne. Die Zufallsvariable $X$ gibt den Gewinn (in €) für einen Code an.\n\nKreuzen Sie den Erwartungswert $E(X)$ an.', '$E(X)$ ist die Summe der möglichen Gewinne, jeweils mit ihrer Wahrscheinlichkeit multipliziert (kein Gewinn zählt mit 0).', '[[o.calc]], also [[o.a1A]]')
V = []
for wo, (g1, p1), (g2, p2) in grid(['dem Etikett einer Getränkeflasche', 'der Verpackung eines Müsliriegels', 'einer Eintrittskarte'], [(10, 1), (20, 1), (50, 0.5), (100, 0.2), (5, 2)], [(2, 4), (1, 10), (3, 5), (2, 8)]):
    if g2 >= g1:
        continue
    E = g1 * p1 / 100 + g2 * p2 / 100
    ops = [E, (g1 + g2) * (p1 + p2) / 100, (g1 + g2) / 2, g1 * p1 / 100]
    ops = [round(x, 3) for x in ops]
    if len(set(ops)) < 4:
        continue
    eur = lambda x: f"€ ${dm(x, 2)}$"
    V.append(dict(wo=wo, g1=g1, g2=g2, p1=dm(p1), p2=dm(p2), calc=f'$E(X) = {g1} \\cdot {dm(p1 / 100)} + {g2} \\cdot {dm(p2 / 100)} = {dm(ops[0])}$', a1A=eur(ops[0]), a1B=eur(ops[1]), a1C=eur(ops[2]), a1D=eur(ops[3])))
T.write(V)

# ---------------------------------------------------------------- 24 Approximation durch die Normalverteilung
T = Alt(P + '24', 'normalverteilung-sigma-bereiche-mindestens', 'Approximation durch die Normalverteilung', ['typ 1', 'normalverteilung', 'standardabweichung', 'binomialverteilung'], grade=12, diff=3)
T.mc2('a1', 'WS 3.4', 'Gegeben ist eine binomialverteilte Zufallsvariable, die durch die normalverteilte Zufallsvariable $X$ mit dem Erwartungswert $\\mu$ und der Standardabweichung $\\sigma$ approximiert wird.\n\n'
      'Kreuzen Sie die beiden Ausdrücke an, deren Wert [[o.mode]] $[[o.T]]$ % beträgt.', 'Verwenden Sie: $P(\\mu - \\sigma \\leq X \\leq \\mu + \\sigma) \\approx 68\\,\\%$, $P(\\mu - 2\\sigma \\leq X \\leq \\mu + 2\\sigma) \\approx 95\\,\\%$ und die Symmetrie um $\\mu$.', '[[o.a1R1]] und [[o.a1R2]]')
EX = [('P(X \\leq \\mu)', 50), ('P(\\mu \\leq X)', 50), ('P(\\mu - \\sigma \\leq X \\leq \\mu + \\sigma)', 68.3), ('P(\\mu - 2 \\cdot \\sigma \\leq X \\leq \\mu + 2 \\cdot \\sigma)', 95.4),
      ('P(X \\leq \\mu + \\sigma)', 84.1), ('P(\\mu - \\sigma \\leq X)', 84.1), ('P(\\mu - 2 \\cdot \\sigma \\leq X)', 97.7), ('P(X \\leq \\mu - \\sigma)', 15.9), ('P(\\mu + \\sigma \\leq X)', 15.9),
      ('P(X \\leq \\mu - 2 \\cdot \\sigma)', 2.3), ('P(\\mu \\leq X \\leq \\mu + \\sigma)', 34.1), ('P(\\mu - \\sigma \\leq X \\leq \\mu)', 34.1), ('P(\\mu + \\sigma \\leq X \\leq \\mu + 2 \\cdot \\sigma)', 13.6)]
V = []
for mode, Tt in [('mindestens', 66), ('mindestens', 80), ('mindestens', 90), ('mindestens', 30), ('höchstens', 20), ('höchstens', 40), ('höchstens', 10), ('mindestens', 60)]:
    ok = [e for e, v in EX if (v >= Tt + 2 if mode == 'mindestens' else v <= Tt - 2)]
    no = [e for e, v in EX if (v < Tt - 2 if mode == 'mindestens' else v > Tt + 2)]
    for t2, f3 in grid(list(itertools.combinations(ok, 2)), list(itertools.combinations(no, 3)), n=6):
        V.append(dict(mode=mode, T=Tt, a1R1=f'${t2[0]}$', a1R2=f'${t2[1]}$', a1F1=f'${f3[0]}$', a1F2=f'${f3[1]}$', a1F3=f'${f3[2]}$'))
T.write(V)
