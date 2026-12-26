"""Altmatura AHS, Haupttermin 2020 (Mai 2020) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(20011)
P = 'ahs-2020-PT1-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))
fr = lambda q: frac(Fr(q).limit_denominator(1000))


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


# ---------------------------------------------------------------- 01 Zahlen und Zahlenmengen
T = Alt(P + '01', 'zahlen-zahlenmengen-wurzeln-dezimaldarstellung', 'Zahlen und Zahlenmengen', ['typ 1', 'zahlenmengen', 'wurzeln', 'dezimalzahl'], grade=9, diff=2)
T.mc2('a1', 'AG 1.1', 'Gegeben sind fünf Aussagen zu Zahlen und Zahlenmengen.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Vereinfachen Sie Wurzeln, wo es geht. Ein gekürzter Bruch hat genau dann eine endliche Dezimaldarstellung, wenn der Nenner nur die Primfaktoren $2$ und $5$ enthält.', '[[o.a1R1]] und [[o.a1R2]]')
TR = ['$\\sqrt{100}$ ist eine ganze Zahl.', '$-4$ ist kein Quadrat einer reellen Zahl.', '$\\frac{1}{8}$ hat eine endliche Dezimaldarstellung.', '$0{,}\\dot{3}$ ist eine rationale Zahl.', '$-\\sqrt{9}$ ist eine ganze Zahl.',
      '$\\sqrt{0{,}25}$ ist eine rationale Zahl.', '$\\frac{3}{40}$ hat eine endliche Dezimaldarstellung.', '$\\sqrt{2}$ ist eine irrationale Zahl.', '$\\sqrt{\\frac{4}{9}}$ ist eine rationale Zahl.']
FA = ['$\\sqrt{2}$ ist eine rationale Zahl.', '$\\frac{1}{15}$ hat eine endliche Dezimaldarstellung.', '$\\pi$ ist eine rationale Zahl.', '$\\sqrt{50}$ ist eine natürliche Zahl.', '$\\frac{1}{7}$ hat eine endliche Dezimaldarstellung.',
      '$-\\sqrt{16}$ ist eine natürliche Zahl.', '$\\sqrt{-9}$ ist eine reelle Zahl.', '$\\frac{2}{3}$ ist eine irrationale Zahl.', '$\\sqrt{0{,}1}$ ist eine rationale Zahl.']
V = [dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]) for t2, f3 in grid(list(itertools.combinations(TR, 2)), list(itertools.combinations(FA, 3)), n=120)]
T.write(V)

# ---------------------------------------------------------------- 02 Gewinnaufteilung
T = Alt(P + '02', 'gewinnaufteilung-prozent-gleichung-aufstellen', 'Gewinnaufteilung', ['typ 1', 'lineare-gleichung', 'prozent', 'text-in-term'], grade=9, diff=2)
T.mc('a1', 'AG 2.2', 'Eine Spielgemeinschaft aus 3 Personen gewinnt € $[[o.G]]$. Der Gewinn wird wie folgt aufgeteilt: [[o.B]] erhält um $[[o.p]]$ % mehr als [[o.A]], [[o.C]] erhält um $[[o.q]]$ % weniger als [[o.B]].\n\n'
     'Mit $x$ wird der Betrag bezeichnet, den [[o.A]] erhält ($x$ in €). Kreuzen Sie die Gleichung an, mit der $x$ berechnet werden kann.', '[[o.B]] erhält $[[o.fp]] \\cdot x$; der Anteil von [[o.C]] bezieht sich auf den Betrag von [[o.B]].', '[[o.a1A]]')
V = []
for (A, B, C), G, p, q in grid([('Spielerin A', 'Spielerin B', 'Spielerin C'), ('Anna', 'Berta', 'Cem'), ('Herr Maier', 'Frau Gruber', 'Herr Lang')], [10000, 6000, 12000, 9000], [50, 20, 25, 40], [20, 10, 25, 50]):
    fp, fq = 1 + p / 100, 1 - q / 100
    G_ = eu(G, 0)
    o = [f'$x + {dm(fp)} \\cdot x + {dm(fq)} \\cdot {dm(fp)} \\cdot x = {G_}$', f'$x + {dm(fp)} \\cdot x + {dm(fq)} \\cdot x = {G_}$', f'$x + {dm(fp)} \\cdot x + {dm(round(fp - q / 100, 4))} \\cdot x = {G_}$' if fp - q / 100 != fq * fp else f'$x + {dm(fp)} \\cdot x + {dm(1 + q / 100)} \\cdot {dm(fp)} \\cdot x = {G_}$',
         f'$x + {dm(p / 100)} \\cdot x + {dm(q / 100)} \\cdot {dm(p / 100)} \\cdot x = {G_}$']
    if len(set(o)) < 4:
        continue
    V.append(dict(A=A, B=B, C=C, G=G_, p=p, q=q, fp=dm(fp), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 03 Delegation
T = Alt(P + '03', 'delegation-ungleichungen-vorschriften', 'Delegation', ['typ 1', 'ungleichung', 'text-in-term'], grade=9, diff=2)
T.mc2('a1', 'AG 2.4', 'Aus einer großen Gruppe von [[o.d1]] und [[o.d2]] soll [[o.what]] gebildet werden. Dabei gelten folgende Vorschriften:\n\n1. Sie soll mindestens $[[o.m]]$ Mitglieder umfassen.\n2. Sie soll höchstens $[[o.M]]$ Mitglieder umfassen.\n3. In ihr sollen mindestens [[o.rw]] so viele [[o.n1]] wie [[o.n2]] sein.\n\n'
      'Mit $[[o.X]]$ wird die Anzahl der [[o.g1]], mit $[[o.Y]]$ die Anzahl der [[o.g2]] bezeichnet. Kreuzen Sie die beiden Ungleichungen an, die jeweils eine der Vorschriften richtig beschreiben.',
      '„Mindestens“ entspricht $\\geq$, „höchstens“ entspricht $\\leq$. Bei Vorschrift 3 wird die Anzahl der [[o.g2]] vervielfacht.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for (what, (d1, n1, g1), (d2, n2, g2), X, Y), m, M, (r, rw) in grid([('eine Delegation', ('Jugendlichen', 'Jugendliche', 'Jugendlichen'), ('Erwachsenen', 'Erwachsene', 'Erwachsenen'), 'J', 'E'),
                                                ('ein Komitee', ('Schülerinnen und Schülern', 'Schülerinnen und Schüler', 'Schülerinnen und Schüler'), ('Lehrkräften', 'Lehrkräfte', 'Lehrkräfte'), 'S', 'L'),
                                                ('ein Team', ('Studierenden', 'Studierende', 'Studierenden'), ('Lehrenden', 'Lehrende', 'Lehrenden'), 'S', 'L'),
                                                ('eine Reisegruppe', ('Kindern', 'Kinder', 'Kinder'), ('Betreuungspersonen', 'Betreuungspersonen', 'Betreuungspersonen'), 'K', 'B')],
                                                [8, 6, 10, 5], [12, 15, 20], [(2, 'doppelt'), (3, 'dreimal'), (4, 'viermal')]):
    tr = [f'${X} + {Y} \\geq {m}$', f'${X} + {Y} \\leq {M}$', f'${X} \\geq {r} \\cdot {Y}$', f'${X} - {r} \\cdot {Y} \\geq 0$']
    fa = [f'${X} + {Y} \\leq {m}$', f'${X} - {r} \\cdot {Y} < 0$', f'${Y} \\geq {r} \\cdot {X}$', f'${X} + {Y} \\geq {M}$', f'${r} \\cdot {X} \\geq {Y}$', f'${X} \\leq {r} \\cdot {Y}$']
    for d in pick(tr, fa, 1):
        V.append(dict(what=what, d1=d1, d2=d2, n1=n1, n2=n2, g1=g1, g2=g2, X=X, Y=Y, m=m, M=M, rw=rw, **d))
T.write(V)

# ---------------------------------------------------------------- 04 im SRDP-Pool, 05 grafikgebunden
skip(P + '04', 'im-srdp-pool', 'srdp-ag-himmelsrichtungen-vektor')
skip(P + '05', 'grafikgebunden', 'Ablesen an unterschiedlich skalierten Achsen; ohne Abbildung nicht sinnvoll umsetzbar')

# ---------------------------------------------------------------- 06 Bahntrasse
T = Alt(P + '06', 'steigung-promille-prozent-steigungswinkel', 'Bahntrasse', ['typ 1', 'trigonometrie', 'steigung', 'tangens'], grade=10, diff=2)
T.mc('a1', 'AG 4.1', 'Die Steigung [[o.obj]] wird in [[o.unit]] angegeben. Beispielsweise bedeutet eine Steigung von $1$ [[o.sym]] einen Höhenunterschied von $1$ m pro $[[o.base]]$ m zurückgelegter Distanz in horizontaler Richtung.\n\n'
     'Kreuzen Sie die Gleichung an, mit der für [[o.obj2]] mit der Steigung $[[o.s]]$ [[o.sym]] der Steigungswinkel $\\alpha$ exakt berechnet werden kann ($\\alpha > 0$).', 'Höhenunterschied und horizontale Distanz sind Gegenkathete und Ankathete des Steigungswinkels.', '[[o.a1A]]')
V = []
for (obj, obj2, unit, sym, base), s in grid([('einer geradlinigen Bahntrasse', 'eine geradlinige Bahntrasse', 'Promille (‰)', '‰', 1000), ('einer geradlinigen Straße', 'eine geradlinige Straße', 'Prozent (%)', '%', 100),
                                             ('eines geradlinigen Wanderwegs', 'einen geradlinigen Wanderweg', 'Prozent (%)', '%', 100), ('einer geradlinigen Standseilbahn', 'eine geradlinige Standseilbahn', 'Promille (‰)', '‰', 1000)],
                                            [30, 25, 12, 40, 8, 60, 15]):
    q = s / base
    o = [f'$\\tan(\\alpha) = {dm(q)}$', f'$\\sin(\\alpha) = {dm(q)}$', f'$\\tan(\\alpha) = {dm(q * 10)}$', f'$\\cos(\\alpha) = {dm(q)}$']
    V.append(dict(obj=obj, obj2=obj2, unit=unit, sym=sym, base=base, s=s, a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 07 im SRDP-Pool
skip(P + '07', 'im-srdp-pool', 'srdp-fa-kostenfunktion-degressiv-progressiv-bedingungen')

# ---------------------------------------------------------------- 08 Zug
T = Alt(P + '08', 'lineare-geschwindigkeit-parameter-vorzeichen', 'Zug', ['typ 1', 'lineare-funktion', 'parameter', 'geschwindigkeit'], grade=9, diff=2)
T.gap('a1', 'FA 2.3', '[[o.who]] [[o.sit]]\n\nDie Funktion $v$ ordnet dem Zeitpunkt $t$ mit $0 \\leq t \\leq 60$ die Geschwindigkeit $v(t) = [[o.k]] \\cdot t + [[o.d]]$ zu ($t$ in s, $v(t)$ in m/s, $[[o.k]], [[o.d]] \\in \\mathbb{R}$).\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Für den Parameter $[[o.k]]$ gilt **(1)** und für den Parameter $[[o.d]]$ gilt **(2)**.',
      '$[[o.d]] = v(0)$ ist die Geschwindigkeit zum Zeitpunkt $t = 0$, $[[o.k]]$ gibt an, wie sich die Geschwindigkeit pro Sekunde ändert.', '[[o.a1g1a]] und [[o.a1g2a]]')
SIT = [('bewegt sich bis zum Zeitpunkt $t = 0$ mit konstanter Geschwindigkeit vorwärts. Ab dem Zeitpunkt $t = 0$ erhöht sich die Geschwindigkeit gleichmäßig.', '>', '>'),
       ('bewegt sich bis zum Zeitpunkt $t = 0$ mit konstanter Geschwindigkeit vorwärts. Ab dem Zeitpunkt $t = 0$ verringert sich die Geschwindigkeit gleichmäßig (ohne zum Stillstand zu kommen).', '<', '>'),
       ('steht bis zum Zeitpunkt $t = 0$ still und fährt ab dann mit gleichmäßig zunehmender Geschwindigkeit los.', '>', '='),
       ('bewegt sich mit konstanter Geschwindigkeit vorwärts, auch nach dem Zeitpunkt $t = 0$.', '=', '>')]
SY = ['<', '=', '>']
V = []
for who, (sit, sk, sd), (k, d) in grid(['Ein Zug', 'Eine Straßenbahn', 'Ein Radfahrer', 'Eine Läuferin'], SIT, [('a', 'b'), ('k', 'd'), ('m', 'c')]):
    g1 = [f'${k} {sk} 0$'] + [f'${k} {s} 0$' for s in SY if s != sk]
    g2 = [f'${d} {sd} 0$'] + [f'${d} {s} 0$' for s in SY if s != sd]
    V.append(dict(who=who, sit=sit, k=k, d=d, a1g1a=g1[0], a1g1b=g1[1], a1g1c=g1[2], a1g2a=g2[0], a1g2b=g2[1], a1g2c=g2[2]))
T.write(V)

# ---------------------------------------------------------------- 09 im SRDP-Pool
skip(P + '09', 'im-srdp-pool', 'srdp-fa-lineare-funktion-differenzenquotient')

# ---------------------------------------------------------------- 10 Weinlese
T = Alt(P + '10', 'indirekte-proportionalitaet-arbeitszeit-personen', 'Weinlese', ['typ 1', 'indirekte-proportionalitaet', 'funktionsgleichung'], grade=9, diff=1)
T.mc('a1', 'FA 3.4', '[[o.ctx]] Die Funktion $f$ modelliert den indirekt proportionalen Zusammenhang zwischen der benötigten Zeit und der Anzahl der beteiligten Personen: $f(n)$ ist die benötigte Zeit (in Stunden), wenn $n$ Personen beteiligt sind ($n \\in \\mathbb{N} \\setminus \\{0\\}$).\n\n'
     'Bei $[[o.n0]]$ beteiligten Personen beträgt die benötigte Zeit $[[o.t0]]$ Stunden. Kreuzen Sie die zutreffende Funktionsgleichung an.', 'Bei indirekter Proportionalität ist das Produkt $n \\cdot f(n)$ konstant.', '$[[o.n0]] \\cdot [[o.t0]] = [[o.k]]$, also [[o.a1A]]')
V = []
for ctx, n0, t0 in grid(['Die Weinlese in einem Weingarten erfolgt umso schneller, je mehr Personen daran beteiligt sind.', 'Das Streichen einer Halle geht umso schneller, je mehr Personen mithelfen.', 'Das Sortieren einer Spendensammlung geht umso schneller, je mehr Personen mitarbeiten.'],
                        [8, 4, 6, 5, 12, 3], [6, 9, 4, 10, 15]):
    k = n0 * t0
    o = [f'$f(n) = \\frac{{{k}}}{{n}}$', f'$f(n) = {fr(Fr(t0, n0))} \\cdot n$', f'$f(n) = \\frac{{{t0}}}{{n}}$', f'$f(n) = {k} \\cdot n$']
    if len(set(o)) < 4:
        continue
    V.append(dict(ctx=ctx, n0=n0, t0=t0, k=k, a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 11–12 im SRDP-Pool
skip(P + '11', 'im-srdp-pool', 'srdp-fa-verdopplungszeit-prozent')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-bewegung-auf-einem-kreis-radius-umlaufzeit')

# ---------------------------------------------------------------- 13 Absolute und relative Änderung
T = Alt(P + '13', 'absolute-relative-aenderung-zusammenhang', 'Absolute und relative Änderung einer Funktion', ['typ 1', 'absolute-änderung', 'relative-änderung'], grade=10, diff=2)
T.mc('a1', 'AN 1.1', 'Die absolute Änderung einer Funktion $[[o.f]]\\colon \\mathbb{R} \\to \\mathbb{R}$ im Intervall $\\lbrack [[o.a]]; [[o.b]] \\rbrack$ wird mit $A$ bezeichnet, die relative Änderung von $[[o.f]]$ in diesem Intervall mit $R$. Dabei gilt: $[[o.f]]([[o.a]]) \\neq 0$ und $[[o.a]] < [[o.b]]$.\n\n'
     'Kreuzen Sie die Gleichung an, die den Zusammenhang zwischen $A$ und $R$ richtig beschreibt.', '$A = [[o.f]]([[o.b]]) - [[o.f]]([[o.a]])$ und $R = \\frac{[[o.f]]([[o.b]]) - [[o.f]]([[o.a]])}{[[o.f]]([[o.a]])}$.', '[[o.a1A]]')
V = []
for f, (a, b), form in grid(['f', 'g', 'N', 'K', 'h'], [('a', 'b'), ('t_1', 't_2'), ('x_1', 'x_2'), ('u', 'v')], range(3)):
    ok = [f'$R = \\frac{{A}}{{{f}({a})}}$', f'$A = R \\cdot {f}({a})$', f'$\\frac{{A}}{{R}} = {f}({a})$'][form]
    w = [[f'$R = \\frac{{A}}{{{f}({b})}}$', f'$R = A \\cdot {f}({a})$', f'$R = \\frac{{A}}{{{b} - {a}}}$'], [f'$A = R \\cdot {f}({b})$', f'$A = \\frac{{R}}{{{f}({a})}}$', f'$A = R \\cdot ({b} - {a})$'],
         [f'$\\frac{{A}}{{R}} = {f}({b})$', f'$\\frac{{R}}{{A}} = {f}({a})$', f'$A \\cdot R = {f}({a})$']][form]
    V.append(dict(f=f, a=a, b=b, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2]))
T.write(V)

# ---------------------------------------------------------------- 14 Ölpreis
T = Alt(P + '14', 'mittlere-aenderungsrate-preis-pro-monat-tabelle', 'Ölpreis', ['typ 1', 'mittlere-änderungsrate', 'tabelle', 'preis'], grade=10, diff=1)
T.mc('a1', 'AN 1.3', 'Die nachstehende Tabelle zeigt den Preis für [[o.what]] jeweils am Monatsersten eines bestimmten Jahres.\n\n[[o.tab]]\n\nKreuzen Sie die mittlere Änderungsrate des Preises pro Monat im Zeitraum vom 1. [[o.m1]] bis 1. [[o.m2]] an.',
     'Mittlere Änderungsrate = Preisänderung / Anzahl der Monate.', '$\\frac{[[o.p2]] - [[o.p1]]}{[[o.dm]]} = [[o.r]]$, also [[o.a1A]]')
MON = ['Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November']
V = []
for (what, u, base), _ in grid([('ein Barrel Rohöl', 'Euro pro Barrel', 75), ('1 000 Liter Heizöl', 'Euro', 850), ('eine Tonne Weizen', 'Euro pro Tonne', 210), ('1 kg Kaffee', 'Euro pro kg', 12)], range(8)):
    for _t in range(50):
        step = base / 25
        pr = [base]
        for _ in range(6):
            pr.append(round(pr[-1] + R.choice([-2, -1, 1, 2, 3]) * step, 0 if base > 50 else 1))
        i, j = sorted(R.sample(range(7), 2))
        if j - i >= 2 and pr[j] != pr[i] and Fr(pr[j] - pr[i]).limit_denominator(100) / (j - i) == Fr(round((pr[j] - pr[i]) / (j - i), 2)).limit_denominator(100):
            break
    r = (pr[j] - pr[i]) / (j - i)
    vals = [r, pr[j] - pr[i], (pr[j] - pr[i]) / (j - i + 1), (pr[j] - pr[i]) / pr[i] * 100 / (j - i)]
    vals = [round(v, 2) for v in vals]
    if len(set(vals)) < 4:
        continue
    tab = '| Datum | ' + ' | '.join(f'1. {m}' for m in MON) + ' |\n|' + '---|' * 8 + f'\n| Preis ({u}) | ' + ' | '.join(f'${num(p)}$' for p in pr) + ' |'
    o = [f'${dm(v)}$ {u} pro Monat' for v in vals[:3]] + [f'${dm(vals[3])}$ % pro Monat']
    V.append(dict(what=what, tab=tab, m1=MON[i], m2=MON[j], p1=num(pr[i]), p2=num(pr[j]), dm=j - i, r=dm(vals[0]), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 15 Population
T = Alt(P + '15', 'differenzengleichung-bestand-nach-zwei-schritten', 'Population', ['typ 1', 'differenzengleichung', 'population'], grade=10, diff=2)
T.mc('a1', 'AN 1.4', 'Die Anzahl der [[o.tier]] in [[o.wo]] am Ende eines Jahres $i$ wird mit $R_i$ bezeichnet. Am Ende des ersten Jahres gibt es $[[o.R1]]$ [[o.tier]].\n\nDie Entwicklung wird durch die Gleichung $R_{i+1} = [[o.q]] \\cdot R_i [[o.cs]]$ für $i = 1, 2$ beschrieben.\n\n'
     'Kreuzen Sie die Anzahl der [[o.tier]] am Ende des dritten Jahres an.', 'Berechnen Sie zuerst $R_2$ und daraus $R_3$.', '$R_2 = [[o.R2]]$, $R_3 = [[o.R3]]$, also [[o.a1A]]')
V = []
for (tier, wo), R1, q, c in grid([('Rehe', 'einem Wald'), ('Störche', 'einer Region'), ('Fische', 'einem Teich'), ('Biber', 'einem Flussgebiet')], [60, 50, 80, 100, 40], [1.2, 1.1, 1.5, 0.9, 1.3], [-2, -5, 3, -10, 4]):
    R2 = q * R1 + c; R3 = q * R2 + c
    vals = [R3, q * q * R1 + c, R2, q * q * R1 + 2 * c]
    vals = [round(v, 4) for v in vals]
    if len(set(vals)) < 4 or any(abs(v - round(v)) > 1e-9 for v in vals) or min(vals) <= 0:
        continue
    V.append(dict(tier=tier, wo=wo, R1=R1, q=dm(q), cs=f'{"+" if c > 0 else "-"} {abs(c)}', R2=num(round(R2, 4)), R3=num(round(R3, 4)), **{f'a1{L}': f'${num(round(vals[i]))}$' for i, L in enumerate('ABCD')}))
T.write(V)

# ---------------------------------------------------------------- 16 Wachstum einer Pflanze (SRDP nur BHS-A)
T = Alt(P + '16', 'aenderungsrate-hoehe-stammfunktion-anfangswert', 'Wachstum einer Pflanze', ['typ 1', 'stammfunktion', 'änderungsrate', 'anfangswert'], grade=12, diff=2)
T.mc('a1', 'AN 3.1', 'Zu Beginn eines [[o.T]]-wöchigen Beobachtungszeitraums ist eine bestimmte Pflanze $[[o.h0]]$ cm hoch. Die momentane Änderungsrate der Höhe wird durch $v(t) = [[o.vt]]$ beschrieben ($t \\in [0; [[o.T]]]$ in Wochen, $v(t)$ in cm/Woche).\n\n'
     'Die Funktion $h$ ordnet jedem Zeitpunkt $t$ die Höhe $h(t)$ der Pflanze zu ($h(t)$ in cm). Kreuzen Sie die zutreffende Funktionsgleichung von $h$ an.', '$h$ ist jene Stammfunktion von $v$, für die $h(0) = [[o.h0]]$ gilt.', '[[o.a1A]]')
V = []
for h0, v0, c, Tw in grid([15, 10, 8, 20, 12], [3, 2, 4, 5], [0.3, 0.2, 0.5, 0.4], [3, 4, 5]):
    if v0 - c * Tw <= 0:
        continue
    vt = poly([-c, v0], 't')
    o = [f'$h(t) = {poly([-c / 2, v0, h0], "t")}$', f'$h(t) = {poly([-c / 2, v0], "t")}$', f'$h(t) = {poly([-c, v0, h0], "t")}$', f'$h(t) = {poly([-c, h0], "t")}$']
    if len(set(o)) < 4:
        continue
    V.append(dict(h0=h0, vt=vt, T=Tw, a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 17–18 im SRDP-Pool
skip(P + '17', 'im-srdp-pool', 'srdp-an-kurvenverlauf-vorzeichen-ableitungen')
skip(P + '18', 'im-srdp-pool', 'srdp-an-integrale-vergleichen-vorzeichen')

# ---------------------------------------------------------------- 19 Leistungsbilanz
T = Alt(P + '19', 'leistungsbilanzsaldo-prozent-des-bip-berechnen', 'BIP 2018', ['typ 1', 'prozentrechnung', 'diagramm', 'tabelle'], grade=10, diff=1)
T.mc('a1', 'WS 1.1', 'Übersteigen die Einnahmen aus Exporten die Ausgaben für Importe, so spricht man von einem Leistungsbilanzüberschuss, andernfalls von einem Leistungsbilanzdefizit. Die nachstehende Tabelle zeigt für einige (fiktive) Länder das Bruttoinlandsprodukt (BIP) und den Leistungsbilanzsaldo in Prozent des BIP für ein bestimmtes Jahr.\n\n[[o.tab]]\n\n'
     'Kreuzen Sie den Betrag des Leistungsbilanz[[o.kind]] von Land [[o.L]] (in Milliarden Euro) an.', 'Der Saldo ist ein Prozentsatz des BIP des jeweiligen Landes; ein negatives Vorzeichen bedeutet ein Defizit.', '[[o.calc]], also [[o.a1A]]')
V = []
for _ in range(60):
    names = 'ABCDE'
    bip = [round(R.uniform(80, 900), 2) for _ in range(5)]
    sal = [round(R.choice([-1, 1]) * R.uniform(0.5, 8), 1) for _ in range(5)]
    i = R.randrange(5)
    val = bip[i] * abs(sal[i]) / 100
    j = (i + 1) % 5
    vals = [val, bip[j] * abs(sal[i]) / 100, bip[i] * abs(sal[i]) / 10, abs(sal[i]) / 100 * bip[i] + bip[i] / 100]
    vals = [round(v, 2) for v in vals]
    if len(set(vals)) < 4:
        continue
    tab = '| Land | ' + ' | '.join(names) + ' |\n|---|---|---|---|---|---|\n| BIP (Mrd. €) | ' + ' | '.join(f'${dm(b, 2)}$' for b in bip) + ' |\n| Saldo (% des BIP) | ' + ' | '.join(f'${dm(s)}$' for s in sal) + ' |'
    V.append(dict(tab=tab, L=names[i], kind='überschusses' if sal[i] > 0 else 'defizits', calc=f'${dm(bip[i], 2)} \\cdot {dm(abs(sal[i]) / 100)} \\approx {dm(vals[0], 2)}$', **{f'a1{L}': f'${dm(vals[k], 2)}$ Mrd. €' for k, L in enumerate('ABCD')}))
T.write(V)

# ---------------------------------------------------------------- 20 Zahlenliste
T = Alt(P + '20', 'median-unveraendert-zahl-hinzufuegen', 'Zahlenliste', ['typ 1', 'median', 'datenliste'], grade=10, diff=2)
T.mc('a1', 'WS 1.4', 'Gegeben ist eine Liste der Zahlen $x_1, x_2, x_3, \\ldots, x_{[[o.N]]}$, für die $x_1 < x_2 < \\ldots < x_{[[o.N]]}$ gilt.\n\nKreuzen Sie diejenige Zahl an, die zu obiger Liste jedenfalls hinzugefügt werden kann, ohne dass sich der Median der Liste ändert.',
     'Bestimmen Sie zuerst den Median der Liste. Fügt man genau den Median hinzu, bleibt er unverändert.', 'Median: [[o.med]], also [[o.a1A]]', keys='ABCDEF')
V = []
for N in list(range(20, 62, 2)) + list(range(21, 45, 2)):
    k = N // 2
    if N % 2 == 0:
        ok = f'\\frac{{x_{{{k}}} + x_{{{k + 1}}}}}{{2}}'
        w = [f'\\frac{{x_1 + x_{{{k}}}}}{{2}}', f'\\frac{{x_1 + x_{{{N}}}}}{{2}}', f'\\frac{{x_{{{k}}} + x_{{{N}}}}}{{2}}', f'x_{{{k}}}', f'x_{{{k + 1}}}']
    else:
        ok = f'x_{{{k + 1}}}'
        w = [f'\\frac{{x_{{{k}}} + x_{{{k + 1}}}}}{{2}}', f'\\frac{{x_1 + x_{{{N}}}}}{{2}}', f'x_{{{k}}}', f'\\frac{{x_{{{k + 1}}} + x_{{{k + 2}}}}}{{2}}', f'x_{{{k + 2}}}']
    V.append(dict(N=N, med=f'${ok}$', a1A=f'${ok}$', **{f'a1{L}': f'${w[i]}$' for i, L in enumerate('BCDEF')}))
T.write(V)

# ---------------------------------------------------------------- 21 Lieblingsfach
T = Alt(P + '21', 'vierfeldertafel-wahrscheinlichkeit-aus-teilgruppe', 'Lieblingsfach', ['typ 1', 'wahrscheinlichkeit', 'vierfeldertafel', 'laplace'], grade=10, diff=1)
T.mc('a1', 'WS 2.3', 'Alle Schulkinder der [[o.g1]] und der [[o.g2]] einer Schule wurden nach ihrem Lieblingsfach befragt; genau ein Lieblingsfach war anzugeben.\n\n'
     '| | [[o.fach]] | anderes Lieblingsfach |\n|---|---|---|\n| Schulkinder der [[o.g1]] | $[[o.a]]$ | $[[o.b]]$ |\n| Schulkinder der [[o.g2]] | $[[o.c]]$ | $[[o.d]]$ |\n\n'
     'Ein Schulkind der [[o.gs]] wird zufällig ausgewählt. Kreuzen Sie die Wahrscheinlichkeit an, dass dieses Schulkind [[o.fach]] als Lieblingsfach angegeben hat.', 'Die Grundmenge sind nur die Schulkinder der [[o.gs]].', '[[o.a1A]]')
V = []
for (g1, g2), fach, sel in grid([('1. Klassen', '2. Klassen'), ('3. Klassen', '4. Klassen'), ('5. Klassen', '6. Klassen')], ['Mathematik', 'Sport', 'Englisch', 'Biologie'], [0, 1]):
    a, c = R.randint(25, 70), R.randint(25, 70)
    b, d = R.randint(150, 300), R.randint(150, 300)
    x, tot = (a, a + b) if sel == 0 else (c, c + d)
    o = [f'$\\frac{{{x}}}{{{tot}}} \\approx {dm(round(x / tot, 4))}$', f'$\\frac{{{x}}}{{{a + c}}} \\approx {dm(round(x / (a + c), 4))}$', f'$\\frac{{{x}}}{{{a + b + c + d}}} \\approx {dm(round(x / (a + b + c + d), 4))}$', f'$\\frac{{{a + c}}}{{{a + b + c + d}}} \\approx {dm(round((a + c) / (a + b + c + d), 4))}$']
    if len(set(o)) < 4:
        continue
    V.append(dict(g1=g1, g2=g2, fach=fach, gs=g1 if sel == 0 else g2, a=a, b=b, c=c, d=d, a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 22 Wahrscheinlichkeitsverteilung
T = Alt(P + '22', 'urne-weisse-kugeln-verteilung-aussagen', 'Wahrscheinlichkeitsverteilung', ['typ 1', 'wahrscheinlichkeitsverteilung', 'zufallsvariable', 'urne'], grade=11, diff=2)
T.mc2('a1', 'WS 3.1', 'In einer Urne befinden sich ausschließlich weiße und schwarze Kugeln. Drei Kugeln werden ohne Zurücklegen gezogen. Die Zufallsvariable $X$ gibt die Anzahl der gezogenen weißen Kugeln an. Die Wahrscheinlichkeitsverteilung von $X$ ist:\n\n[[o.tab]]\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Übersetzen Sie jede Aussage in eine Aussage über $X$ (z. B. „genau zwei schwarze“ bedeutet $X = 1$) und addieren Sie die passenden Wahrscheinlichkeiten.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
DISTS = [[0, 0.3, 0.6, 0.1], [0.1, 0.3, 0.4, 0.2], [0, 0.2, 0.5, 0.3], [0.05, 0.25, 0.5, 0.2], [0.2, 0.4, 0.3, 0.1], [0.1, 0.5, 0.3, 0.1], [0, 0.4, 0.5, 0.1]]
for p in DISTS:
    xs = [i for i in range(4) if p[i] > 0]
    EV = {'höchstens zwei weiße Kugeln': p[0] + p[1] + p[2], 'mindestens eine weiße Kugel': 1 - p[0], 'mehr als eine weiße Kugel': p[2] + p[3], 'genau zwei schwarze Kugeln und eine weiße Kugel': p[1],
          'mindestens eine schwarze Kugel': 1 - p[3], 'genau eine schwarze Kugel': p[2], 'nur weiße Kugeln': p[3], 'höchstens eine schwarze Kugel': p[2] + p[3]}
    st = []
    for e, v in EV.items():
        st.append((f'Die Wahrscheinlichkeit, {e} zu ziehen, ist ${dm(round(v, 2))}$.', True))
        for w in {round(v, 2) for v in [p[1], p[2], 1 - p[1], p[3], p[0] + p[1]]}:
            if abs(w - v) > 1e-9:
                st.append((f'Die Wahrscheinlichkeit, {e} zu ziehen, ist ${dm(w)}$.', False))
    tr = [s for s, b in st if b]; fa = [s for s, b in st if not b]
    tab = '| $x$ | ' + ' | '.join(f'${i}$' for i in xs) + ' |\n|' + '---|' * (len(xs) + 1) + '\n| $P(X = x)$ | ' + ' | '.join(f'${dm(p[i])}$' for i in xs) + ' |'
    for d in pick(tr, fa, 6):
        V.append(dict(tab=tab, **d))
T.write(V)

# ---------------------------------------------------------------- 23 im SRDP-Pool
skip(P + '23', 'im-srdp-pool', 'srdp-ws-zimmerbuchung-hoechstens-prozent-storniert')

# ---------------------------------------------------------------- 24 Konditionierungsexperiment
T = Alt(P + '24', 'symmetrisches-konfidenzintervall-untere-grenze', 'Konditionierungsexperiment', ['typ 1', 'konfidenzintervall', 'relative-häufigkeit'], grade=12, diff=2)
T.mc('a1', 'WS 4.1', '[[o.ctx]] Von $[[o.n]]$ [[o.who]] [[o.succ]].\n\nDer relative Anteil in dieser Stichprobe wird mit $h$ bezeichnet. Aus den Daten wird ein um $h$ symmetrisches Konfidenzintervall $\\lbrack a; [[o.u]] \\rbrack$ für den unbekannten Anteil in der Grundgesamtheit ermittelt.\n\n'
     'Kreuzen Sie die untere Grenze $a$ an.', 'Symmetrisch um $h$ heißt: $h - a = [[o.u]] - h$.', '$h = [[o.h]]$, $a = 2 \\cdot [[o.h]] - [[o.u]] = [[o.a]]$, also [[o.a1A]]')
V = []
for (ctx, who, succ), (n, k), du in grid([('Bei einem Konditionierungsexperiment lernen Schäferhunde, einen Mechanismus zu bedienen, um Futter zu erhalten.', 'trainierten Schäferhunden', 'können $[[k]]$ den Mechanismus danach bedienen'),
                                          ('Eine Gemeinde befragt zufällig ausgewählte Haushalte zu einem Radweg.', 'befragten Haushalten', 'befürworten $[[k]]$ den Radweg'),
                                          ('Ein Saatguthersteller testet die Keimfähigkeit von Samen.', 'ausgesäten Samen', 'keimen $[[k]]$')],
                                         [(50, 40), (80, 60), (200, 130), (120, 30), (40, 18), (250, 75)], [0.11, 0.08, 0.06, 0.09, 0.05]):
    h = k / n; u = round(h + du, 3)
    if u >= 1:
        continue
    a = round(2 * h - u, 3)
    vals = [a, round(u - h, 3), round(h - du / 2, 3), round(1 - u, 3)]
    if len(set(vals)) < 4:
        continue
    V.append(dict(ctx=ctx, who=who, succ=succ.replace('[[k]]', str(k)), n=n, k=k, u=dm(u), h=dm(round(h, 4)), a=dm(a), **{f'a1{L}': f'$a = {dm(vals[i])}$' for i, L in enumerate('ABCD')}))
T.write(V)
