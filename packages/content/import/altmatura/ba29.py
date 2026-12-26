"""Altmatura BHS – Teil A 2022-PT2, Teilaufgaben ohne SRDP-Gegenstück: Obst (a, b), Stau (c), Mit Pfeil und Bogen (b), Baumstammwerfen (a, c1)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, sci, r0, r1, r2, r3, r4

seed(42729)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def binc(n, p, k0):
    return sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(k0, n + 1))


# ---------------------------------------------------------------- Obst (a, b)
T = Alt('bhs-2022-PT2-A-obst', 'obst-apfelsaft-aepfelmenge-gleitkomma-mischverhaeltnis', 'Obst: benötigte Äpfelmenge in Gleitkommadarstellung und Mischverhältnis',
        ['teil a', 'gleitkommadarstellung', 'proportionalitaet', 'verhaeltnis'], grade=9, diff=1)
T.context = 'Apfelsaft ist der beliebteste Fruchtsaft in Deutschland.'
T.mc('a1', 'A1 1.3', 'Der Jahresverbrauch beträgt durchschnittlich [[o.v]] Liter pro Person. Aus 100 kg Äpfeln kann man [[o.L]] L Apfelsaft herstellen. In Deutschland leben [[o.M]] Millionen Menschen. Wie viele Tonnen Äpfel werden für den Jahresverbrauch benötigt?',
     'Gesamtverbrauch in Litern, dann über $\\frac{100 \\text{ kg}}{[[o.L]] \\text{ L}}$ in kg und schließlich in t umrechnen.', '[[o.a1A]]')
T.mc('b1', 'A1 1.1', 'Es wird empfohlen, unverdünnten Apfelsaft mit der [[o.ftxt]] Menge an Leitungswasser zu mischen. Welche Aussage trifft zu?',
     'Auf 1 Teil Saft kommen [[o.f]] Teile Wasser.', '[[o.b1A]]')
V = []
for v, L, M, f in grid([7.6, 8.2, 6.9, 7.1, 8.5, 9.0], [65, 70, 60, 68, 72], [83, 84, 82], [2, 3, 4]):
    t = v * M * 1e6 * 100 / L / 1000
    o = dict(v=de(v), L=L, M=M, f=f, ftxt={2: 'doppelten', 3: 'dreifachen', 4: 'vierfachen'}[f])
    o.update(four('a1', f'${sci(t)}$ t', [f'${sci(t * 1000)}$ t', f'${sci(v * M * 1e6 * L / 100 / 1000)}$ t', f'${sci(t / 1000)}$ t', f'${sci(t / 100)}$ t']))
    n = f + 1
    ok = f'Die Mischung besteht zu $\\frac{{{f}}}{{{n}}}$ aus Leitungswasser.'
    wr = [f'Das Verhältnis von Apfelsaft zu Leitungswasser beträgt $1 : {n}$.', f'Das Verhältnis von Apfelsaft zu Leitungswasser beträgt ${f} : 1$.',
          f'Die Mischung besteht zu $\\frac{{{f}}}{{{n}}}$ aus Apfelsaft.', f'Die Mischung besteht zu $\\frac{{1}}{{{f}}}$ aus Apfelsaft.', f'Das Verhältnis von Apfelsaft zu Leitungswasser beträgt ${n} : 1$.']
    if (v * 10 + L) % 2:
        ok = f'Das Verhältnis von Apfelsaft zu Leitungswasser beträgt $1 : {f}$.'
        wr[0] = f'Die Mischung besteht zu $\\frac{{1}}{{{f}}}$ aus Leitungswasser.'
    o.update(four('b1', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Stau (c)
T = Alt('bhs-2022-PT2-A-stau', 'stau-arbeitsweg-zusatzzeit-prozent', 'Stau: zusätzliche Fahrzeit durch starkes Verkehrsaufkommen',
        ['teil a', 'prozent', 'einheiten'], grade=9, diff=1)
T.context = 'Frau Maier fährt mit dem Auto zu ihrem Arbeitsplatz und zurück.'
T.mc('c1', 'A1 1.5', 'Bei geringem Verkehrsaufkommen benötigt sie für Hin- und Rückweg zusammen [[o.m]] min, bei starkem Verkehrsaufkommen um [[o.p]] % länger. An [[o.d]] Arbeitstagen im Jahr gibt es starkes Verkehrsaufkommen. Wie viele Stunden benötigt sie dadurch im Jahr zusätzlich?',
     'Zusatzzeit pro Tag: $[[o.m]] \\cdot [[o.pd]]$ min.', '[[o.c1A]]')
V = []
for m, p, d in grid([40, 50, 36, 45, 60, 30], [31, 25, 40, 18, 35], [185, 160, 200, 140, 175]):
    h = m * p / 100 * d / 60
    o = dict(m=m, p=p, d=d, pd=dm(p / 100))
    o.update(four('c1', f'rund {de(round(h, 1))} h', [f'rund {de(round(m * (1 + p / 100) * d / 60, 1))} h', f'rund {et(m * p / 100 * d, 0)} h', f'rund {de(round(h / 2, 1))} h', f'rund {de(round(m * p / 100 * 365 / 60, 1))} h']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Mit Pfeil und Bogen (b)
T = Alt('bhs-2022-PT2-A-mit pfeil und bogen', 'bogenschiessen-trefferwahrscheinlichkeit-ereignis-binomial', 'Mit Pfeil und Bogen: Ereignis zu einem Term und Binomialverteilung',
        ['teil a', 'binomialverteilung', 'gegenereignis', 'wahrscheinlichkeit'], grade=11, diff=1)
T.context = 'Ein Bogenschütze trifft bei jedem Schuss mit der konstanten Wahrscheinlichkeit $p = [[o.p]]$ den schwarzen Bereich der Zielscheibe. Die Schüsse sind unabhängig voneinander.'
T.mc('b1', 'A5 5.4', 'Welches Ereignis $E$ bei $n$ Schüssen hat die Wahrscheinlichkeit $P(E) = [[o.term]]$?', '$[[o.q]]$ ist die Wahrscheinlichkeit, bei einem Schuss nicht zu treffen.', '[[o.b1A]]')
T.mc('b2', 'A5 5.4', 'Er schießt [[o.n]]-mal. Mit welcher Wahrscheinlichkeit trifft er mindestens [[o.k]]-mal den schwarzen Bereich?', 'Binomialverteilung: $P(X \\geq [[o.k]])$.', '[[o.b2A]]')
V = []
for p, (n, k), typ in grid([0.8, 0.75, 0.85, 0.7, 0.9], [(20, 17), (15, 12), (25, 21), (10, 8), (20, 15)], [0, 1]):
    q = round(1 - p, 2)
    o = dict(p=dm(p), q=dm(q), n=n, k=k)
    if typ == 0:
        o['term'] = f'1 - {dm(q)}^n'
        ok = 'Er trifft mindestens einmal den schwarzen Bereich.'
        wr = ['Er trifft kein einziges Mal den schwarzen Bereich.', 'Er trifft bei jedem Schuss den schwarzen Bereich.', 'Er verfehlt mindestens einmal den schwarzen Bereich.', 'Er trifft genau einmal den schwarzen Bereich.']
    else:
        o['term'] = f'1 - {dm(p)}^n'
        ok = 'Er verfehlt mindestens einmal den schwarzen Bereich.'
        wr = ['Er trifft kein einziges Mal den schwarzen Bereich.', 'Er trifft bei jedem Schuss den schwarzen Bereich.', 'Er trifft mindestens einmal den schwarzen Bereich.', 'Er verfehlt genau einmal den schwarzen Bereich.']
    o.update(four('b1', ok, wr))
    P = binc(n, p, k)
    o.update(four('b2', f'$\\approx {r4(P)}$', [f'$\\approx {r4(binc(n, p, k + 1))}$', f'$\\approx {r4(1 - P)}$', f'$\\approx {r4(math.comb(n, k) * p ** k * (1 - p) ** (n - k))}$', f'$\\approx {r4(p ** k)}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Baumstammwerfen (a, c1)
T = Alt('bhs-2022-PT2-A-baumstammwerfen', 'baumstammwerfen-masse-zoll-fuss-boxplot-minimum', 'Baumstammwerfen: Masse eines Baumstamms (Fuß und Zoll) und Kennzahlen eines Boxplots',
        ['teil a', 'zylinder', 'einheiten', 'boxplot', 'kennzahlen'], grade=10, diff=1)
T.context = 'Baumstammwerfen ist ein traditioneller schottischer Wettkampf.'
T.mc('a1', ['A1 1.3', 'A2 2.5'], 'Ein annähernd zylinderförmiger Baumstamm aus [[o.holz]] ist [[o.ft]] Fuß [[o.zo]] Zoll lang und hat einen Durchmesser von [[o.dz]] Zoll (1 Fuß = 12 Zoll, 1 Zoll = 2,54 cm). Das Holz hat eine Dichte von [[o.rho]] kg/m³. Wie groß ist die Masse des Baumstamms?',
     'Länge und Durchmesser in m umrechnen, $V = r^2 \\pi h$, $m = \\varrho \\cdot V$.', '[[o.a1A]]')
T.mc('c1', 'A5 5.1', 'Für die Anzahlen der in drei Minuten geworfenen Baumstämme sind bekannt: Maximum [[o.mx]], Spannweite [[o.sp]], Median [[o.md]]. Welche Aussage trifft sicher zu?',
     'Spannweite = Maximum − Minimum.', '[[o.c1A]]')
V = []
for (holz, rho), (ft, zo), dz, (mx, sp, md) in grid([('Lärchenholz', 570), ('Fichtenholz', 470), ('Kiefernholz', 520), ('Douglasienholz', 530)], [(19, 6), (18, 0), (17, 6), (20, 3), (16, 9)], [6, 7, 5],
                                                 [(16, 12, 9), (18, 13, 10), (15, 10, 8), (20, 14, 12), (17, 11, 9)]):
    h = (ft * 12 + zo) * 0.0254
    r = dz * 0.0254 / 2
    m = rho * r * r * math.pi * h
    o = dict(holz=holz, rho=rho, ft=ft, zo=zo, dz=dz, mx=mx, sp=sp, md=md)
    o.update(four('a1', f'rund {de(round(m, 1))} kg', [f'rund {de(round(m * 4, 1))} kg', f'rund {de(round(rho * r * r * math.pi * (ft + zo) * 0.3048, 1))} kg',
                                                     f'rund {de(round(m / 2.54, 1))} kg', f'rund {de(round(rho * 2 * r * math.pi * h, 1))} kg']))
    mn = mx - sp
    o.update(four('c1', f'Das Minimum beträgt {mn}; mindestens die Hälfte der Personen warf höchstens {md} Baumstämme.',
                  [f'Das Minimum beträgt {sp}; mindestens die Hälfte der Personen warf höchstens {md} Baumstämme.', f'Das Minimum beträgt {mn}; genau ein Viertel der Personen warf weniger als {md} Baumstämme.',
                   f'Das Minimum beträgt {md - sp // 2}; der Median liegt genau in der Mitte zwischen Minimum und Maximum.', f'Das Minimum beträgt {mn}; alle Personen warfen mindestens {md} Baumstämme.']))
    V.append(o)
T.write(V)
