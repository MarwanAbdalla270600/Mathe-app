"""Altmatura BHS – Teil A 2015-PT1, Teilaufgaben ohne SRDP-Gegenstück: Gold (a, b, d), Brettspiele (a), Lernen (a).
Grafikteile sind im SRDP-Pool bzw. werden ausgelassen."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, linreg, r0, r1, r2, r3, r4

seed(41616)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def fr(q):
    q = Fr(q)
    return str(q.numerator) if q.denominator == 1 else f'\\frac{{{q.numerator}}}{{{q.denominator}}}'


C3 = ['BAFEP', 'HAK', 'HTL']

# ---------------------------------------------------------------- Gold
T = Alt('bhs-2015-PT1-A-gold', 'gold-wuerfel-kantenlaenge-nuggetwert-prozentsteigerung', 'Gold: Würfel aus der Weltfördermenge, Wert eines Nuggets und aufeinanderfolgende Wertsteigerungen',
        ['teil a', 'einheiten', 'gleitkommazahl', 'formel-aufstellen', 'prozent'], grade=10, diff=1, schools=C3)
T.context = 'Das Edelmetall [[o.met]] gilt als besonders wertvoll. Die Masse eines Körpers ist das Produkt aus Volumen und Dichte.'
T.mc('a1', ['A1 1.2', 'A1 1.3'], 'Die bis heute weltweit geförderte Menge an [[o.met]] wird auf rund $[[o.M]]$ kg geschätzt; die Dichte beträgt [[o.rho]] g/cm³. Die gesamte Menge wird in einen Würfel gegossen. Wie lang ist die Kante dieses Würfels?',
     'Volumen = Masse : Dichte; 1 kg = 1000 g, 1 m³ = $10^6$ cm³; Kantenlänge = $\\sqrt[3]{V}$.', '[[o.a1A]]')
T.mc('b1', 'A2 2.6', '[[o.met]] wird in Feinunzen gehandelt; 1 Feinunze entspricht [[o.oz]] g. Welche Formel gibt den Wert $W$ (in Euro) eines Nuggets der Masse $m$ (in g) an, wenn eine Feinunze $p$ Euro kostet?',
     'Masse in Feinunzen umrechnen und mit dem Preis pro Feinunze multiplizieren.', '[[o.b1A]]')
T.mc('d1', 'A1 1.5', 'Eine Zeitung schreibt: „Der Wert einer Münze stieg im ersten Jahr um [[o.p1]] %, im zweiten Jahr um [[o.p2]] %. Insgesamt ist der Wert also um [[o.s]] % gestiegen.“ Wie hoch war die Steigerung tatsächlich?',
     'Prozentuelle Änderungen werden multipliziert: $(1 + p_1) \\cdot (1 + p_2) - 1$.', '[[o.d1A]]')
V = []
for (met, rho), (Mm, Me), (p1, p2) in grid([('Gold', 19.3), ('Platin', 21.45), ('Silber', 10.5)], [(1.713, 8), (1.9, 8), (2.05, 8), (1.55, 8), (2.4, 8)], [(20, 10), (15, 8), (25, 12), (10, 30), (12, 6)]):
    if met == 'Platin':
        Me -= 2
    if met == 'Silber':
        Me += 1
    M = Mm * 10 ** Me
    Vm = M * 1000 / rho / 1e6
    a = Vm ** (1 / 3)
    tot = ((1 + p1 / 100) * (1 + p2 / 100) - 1) * 100
    Mt = f'{dm(Mm)} \\cdot 10^{{{Me}}}'
    o = dict(met=met, rho=de(rho), M=Mt, oz=de(31.1035), p1=p1, p2=p2, s=p1 + p2)
    o.update(four('a1', f'rund {et(a, 1)} m', [f'rund {et((M / rho) ** (1 / 3), 1)} m', f'rund {et((Vm * 1000) ** (1 / 3), 1)} m', f'rund {et(math.sqrt(Vm), 1)} m', f'rund {et(Vm / 6, 1)} m']))
    o.update(four('b1', '$W = \\frac{m}{' + dm(31.1035) + '} \\cdot p$', ['$W = m \\cdot ' + dm(31.1035) + ' \\cdot p$', '$W = \\frac{' + dm(31.1035) + '}{m} \\cdot p$', '$W = \\frac{m \\cdot ' + dm(31.1035) + '}{p}$', '$W = \\frac{p}{' + dm(31.1035) + ' \\cdot m}$']))
    o.update(four('d1', f'um {de(round(tot, 1))} %', [f'um {p1 + p2} %', f'um {de(round(p1 * p2 / 100, 1))} %', f'um {de(round(tot - p1 * p2 / 100 * 2, 1))} %' if p1 * p2 > 0 else f'um {p1 + p2 + 1} %', f'um {de(round((p1 + p2) / 2, 1))} %']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Brettspiele
T = Alt('bhs-2015-PT1-A-brettspiele', 'brettspiele-start-in-hoechstens-n-versuchen', 'Brettspiele: Spielbeginn mit höchstens drei Würfelversuchen',
        ['teil a', 'baumdiagramm', 'gegenwahrscheinlichkeit', 'wahrscheinlichkeit'], grade=10, diff=1, schools=['BAFEP'])
T.context = 'Bei einem Brettspiel muss man zu Beginn mit einem fairen Spielwürfel [[o.ev]] würfeln, um starten zu können. In einem Durchgang hat man höchstens [[o.n]] Versuche; sobald es gelingt, ist die nächste Person an der Reihe.'
T.mc('a1', 'A5 5.4', 'Mit welcher Wahrscheinlichkeit kann eine Person in einem Durchgang das Spiel beginnen?', 'Gegenereignis: In allen [[o.n]] Versuchen gelingt es nicht.', '[[o.a1A]]')
T.mc('a2', 'A5 5.4', 'Mit welcher Wahrscheinlichkeit gelingt der Start genau beim [[o.k]]. Versuch?', 'Pfad im Baumdiagramm: [[o.km]]-mal kein Erfolg, dann Erfolg.', '[[o.a2A]]')
V = []
for (ev, p), n, k in grid([('einen Sechser', Fr(1, 6)), ('einen Einser oder einen Sechser', Fr(1, 3)), ('eine gerade Augenzahl', Fr(1, 2)), ('eine Augenzahl größer als 4', Fr(1, 3)), ('eine Primzahl', Fr(1, 2))], [2, 3, 4], [2, 3, 4]):
    if k > n:
        continue
    q = 1 - p
    P = 1 - q ** n
    Pk = q ** (k - 1) * p
    o = dict(ev=ev, n=n, k=k, km=k - 1)
    L = lambda e, v: f'$P = {e} \\approx {r4(float(v))}$'
    o.update(four('a1', L(f'1 - \\left({fr(q)}\\right)^{n}', P), [L(f'\\left({fr(q)}\\right)^{n}', q ** n), L(f'1 - \\left({fr(q)}\\right)^{n - 1}', 1 - q ** (n - 1)), L(f'1 - \\left({fr(q)}\\right)^{n + 1}', 1 - q ** (n + 1)),
                                                                   L(f'{n} \\cdot {fr(p)}', n * p) if n * p < 1 else L(f'{fr(p)}', p)]))
    cand = [1 - q ** k, p, q ** (k - 1), p / k, q ** k * p, p ** (k - 1) * q, k * p if k * p < 1 else q ** k]
    o.update(four('a2', f'$\\approx {r4(float(Pk))}$', [f'$\\approx {r4(float(c))}$' for c in cand]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Lernen
T = Alt('bhs-2015-PT1-A-lernen', 'lernen-lernzeit-punkte-regressionsgerade', 'Lernen: Regressionsgerade für Lernzeit und Punktezahl',
        ['teil a', 'regression', 'lineare-funktion', 'interpretation'], grade=11, diff=1, schools=['BAFEP'])
T.context = 'In einer Schülergruppe wurden die Lernzeit (in Minuten) und die erreichte Punktezahl bei einer Leistungsüberprüfung notiert: [[o.tab]].'
T.mc('a1', 'A5 5.1', 'Wie lautet die Gleichung der Regressionsgeraden (Punktezahl in Abhängigkeit von der Lernzeit $x$)?', 'Lineare Regression mit Technologieeinsatz.', '[[o.a1A]]')
T.mc('a2', 'A3 3.2', 'Was bedeutet die Steigung dieser Regressionsgeraden, und welche Punktezahl ist laut Modell bei [[o.x0]] Minuten Lernzeit zu erwarten?', 'Steigung = Änderung der Punktezahl pro zusätzlicher Minute.', '[[o.a2A]]')
V = []
base = ([20, 34, 27, 18, 16, 23, 32, 22], [64, 84, 88, 72, 61, 70, 92, 77])
sets = [base]
while len(sets) < 30:
    xs = R.sample(range(12, 40), 8)
    k, d = R.uniform(1.0, 2.2), R.uniform(30, 50)
    ys = [min(100, round(k * x + d + R.uniform(-8, 8))) for x in xs]
    sets.append((xs, ys))
for xs, ys in sets:
    k, d = linreg(xs, ys)
    if k <= 0:
        continue
    kd, dd = linreg(ys, xs)
    x0 = R.choice([25, 28, 30, 35])
    y0 = k * x0 + d
    tab = '; '.join(f'({x} min, {y} P.)' for x, y in zip(xs, ys))
    g = lambda a, b: f'$y = {r2(a)} x {"+" if b >= 0 else "-"} {r2(abs(b))}$'
    o = dict(tab=tab, x0=x0)
    o.update(four('a1', g(k, d), [g(d / 10, k * 10) if abs(d / 10 - k) > 0.01 else g(k + 0.5, d), g(kd, dd), g(k, d + 10), g((max(ys) - min(ys)) / (max(xs) - min(xs)), d)]))
    o.update(four('a2', f'Pro zusätzlicher Lernminute steigt die Punktezahl um rund {de(round(k, 2))}; etwa {de(round(y0, 1))} Punkte.', [f'Pro zusätzlicher Lernminute steigt die Punktezahl um rund {de(round(k, 2))}; etwa {de(round(k * x0, 1))} Punkte.',
                                                                                                                                f'Pro zusätzlichem Punkt steigt die Lernzeit um rund {de(round(k, 2))} Minuten; etwa {de(round(y0, 1))} Punkte.', f'Ohne Lernen erreicht man rund {de(round(k, 2))} Punkte; etwa {de(round(y0, 1))} Punkte.',
                                                                                                                                f'Pro zusätzlicher Lernminute steigt die Punktezahl um rund {de(round(k, 2))} %; etwa {de(round(y0, 1))} Punkte.']))
    V.append(o)
T.write(V)
