"""Altmatura AHS, Nebentermin 2 2016 (2016-PT3) – Teil 2 (Aufgaben 1–4). Das Diagramm der Medianeinkommen (Netto a1) entfällt;
die Grafik zum Sonnenstrom wird durch eine gerundete Wertetabelle ersetzt."""
import itertools, math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2023)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def fr(q):
    q = Fr(q).limit_denominator(1000)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def poly(cs, var='x'):
    """Koeffizienten (höchster Grad zuerst) als Polynom-Term."""
    n = len(cs) - 1
    out = []
    for i, c in enumerate(cs):
        c = Fr(c)
        if c == 0:
            continue
        e = n - i
        mon = '' if e == 0 else (var if e == 1 else f'{var}^{e}')
        a = abs(c)
        co = fr(a) if (a != 1 or e == 0) else ''
        sgn = '-' if c < 0 else '+'
        out.append((sgn, f'{co} {mon}'.strip() if co and mon else (co or mon)))
    if not out:
        return '0'
    s = ('-' if out[0][0] == '-' else '') + out[0][1]
    for sg, t in out[1:]:
        s += f' {sg} {t}'
    return s


# ---------------------------------------------------------------- 1 Graphen von Polynomfunktionen dritten Grades
T = Alt('ahs-2016-PT3-2-01', 'polynomfunktion-dritten-grades-eigenschaften', 'Graphen von Polynomfunktionen dritten Grades',
        ['typ 2', 'polynomfunktion', 'extremstelle', 'wendestelle', 'symmetrie', 'integral'], grade=12, diff=3, mins=20)
T.context = 'Gegeben ist eine Polynomfunktion $f$ dritten Grades mit $f(x) = a x^3 + b x^2 + c x + d$, $a, b, c, d \\in \\mathbb{R}$, $a \\neq 0$.'
T.mc('a1', 'FA 4.4', 'Wie viele lokale Extremstellen kann $f$ höchstens haben?', '$f\'$ ist eine Polynomfunktion zweiten Grades.', 'Höchstens zwei, weil die quadratische Gleichung $f\'(x) = 0$ höchstens zwei Lösungen hat.')
T.mc('a2', 'AN 3.3', 'Warum hat $f(x) = [[o.f]]$ keine lokale Extremstelle?', '$f\'(x)$ berechnen und untersuchen.', '$f\'(x) = [[o.fp]] = [[o.fq]]$: [[o.a2A]]')
T.mc('b1', 'FA 4.3', 'Welche Werte müssen $b$ und $d$ haben, damit der Graph von $f$ symmetrisch bezüglich des Ursprungs ist?', '$f(-x) = -f(x)$ für alle $x$.', '$b = 0$ und $d = 0$')
T.mc('b2', 'AN 4.3', 'Für $f(x) = [[o.g]]$: Welchen Wert haben $\\int_0^{[[o.x1]]} f(x)\\,\\mathrm{d}x$ und $\\int_{-[[o.x1]]}^{[[o.x1]]} f(x)\\,\\mathrm{d}x$?', 'Punktsymmetrie: Die beiden Flächenstücke heben sich auf.',
     '$\\int_0^{[[o.x1]]} f = [[o.I]]$; $\\int_{-[[o.x1]]}^{[[o.x1]]} f = 0$')
T.mc('c1', 'AN 3.3', 'Welche Bedingung sorgt dafür, dass der Wendepunkt von $f$ auf der senkrechten Achse liegt?', '$f\'\'(x) = 6ax + 2b = 0 \\Rightarrow x = -\\frac{b}{3a}$.', '$b = 0$')
T.mc('c2', 'AN 3.3', 'Welche zusätzliche Bedingung sorgt dafür, dass der Graph im Wendepunkt $W = (0 \\mid f(0))$ eine waagrechte Tangente hat?', '$f\'(0) = c$.', '$c = 0$')
V = []
for (a, k), (ga, gc, x1) in grid([(1, 1), (2, 1), (1, 2), (-1, 1), (3, -1), (1, -2), (Fr(1, 2), 2)],
                                 [(1, -4, 3), (2, -1, 2), (1, 2, 1), (-1, 3, 2), (Fr(1, 2), -2, 4), (3, 1, 1)]):
    a = Fr(a)
    cs = [a, -3 * a * k, 3 * a * k * k, 0]
    fpc = [3 * a, -6 * a * k, 3 * a * k * k]
    I = Fr(ga) * Fr(x1) ** 4 / 4 + Fr(gc) * Fr(x1) ** 2 / 2
    pos = a > 0
    fq = f'{fr(3 * a) if 3 * a != 1 else ""}(x {"-" if k > 0 else "+"} {abs(k)})^2'
    V.append(dict(f=poly(cs), fp=poly(fpc), fq=fq, g=poly([ga, 0, gc, 0]), x1=x1, I=fr(I),
                  a1A='höchstens zwei', a1B='höchstens drei', a1C='höchstens eine', a1D='beliebig viele',
                  a2A=(f'$f\'$ hat nur die doppelte Nullstelle ${k}$ und ist sonst positiv – $f$ ist streng monoton wachsend.' if pos
                       else f'$f\'$ hat nur die doppelte Nullstelle ${k}$ und ist sonst negativ – $f$ ist streng monoton fallend.'),
                  a2B=f'$f\'$ hat keine Nullstelle.', a2C=f'$f\'$ hat zwei Nullstellen mit gleichem Funktionswert.', a2D=f'$f\'\'({k}) \\neq 0$, also liegt bei ${k}$ eine Extremstelle.',
                  b1A='$b = 0$, $d = 0$', b1B='$a = 0$, $c = 0$', b1C='$b = 0$, $c = 0$', b1D='$d = 0$, $b$ beliebig',
                  b2A=f'${fr(I)}$ und $0$', b2B=f'${fr(I)}$ und ${fr(2 * I)}$', b2C=f'${fr(-I)}$ und $0$' if I != 0 else '$1$ und $0$', b2D=f'$0$ und ${fr(2 * I)}$' if I != 0 else '$0$ und $1$',
                  c1A='$b = 0$', c1B='$c = 0$', c1C='$d = 0$', c1D='$a > 0$',
                  c2A='$c = 0$', c2B='$d = 0$', c2C='$a = 0$', c2D='$b \\neq 0$'))
T.write(V)

# ---------------------------------------------------------------- 2 Ebola
T = Alt('ahs-2016-PT3-2-02', 'epidemie-lineares-exponentielles-modell', 'Epidemie: lineares oder exponentielles Modell',
        ['typ 2', 'exponentialfunktion', 'lineare-funktion', 'relative-aenderung', 'logarithmus', 'modellieren'], grade=11, diff=3, mins=20)
T.context = ('Bei einer Epidemie wurde jeweils die Gesamtanzahl der Erkrankten gezählt (im Abstand von einer Woche):\n\n| Zeitpunkt | Tag 0 | Tag 7 | Tag 14 |\n|---|---|---|---|\n'
             '| Erkrankte | [[o.N0]] | [[o.N1]] | [[o.N2]] |')
T.mc('a1', 'FA 2.2', 'Was geben $[[o.N1]] - [[o.N0]]$ und $\\frac{[[o.N1]] - [[o.N0]]}{[[o.N0]]}$ an?', 'Absolute und relative Änderung.',
     'Die absolute bzw. die relative Zunahme der Erkrankungen in der ersten Woche.')
T.mc('a2', 'FA 5.2', 'Welche Werte sagen ein lineares bzw. ein exponentielles Modell (aus Tag 0 und Tag 7) für Tag 14 voraus, und welches ist angemessener?',
     'Linear: gleiche absolute Zunahme; exponentiell: gleiche relative Zunahme.', 'linear $[[o.lin]]$, exponentiell $[[o.exp]]$; tatsächlich [[o.N2]]: [[o.a2A]]')
T.mc('b1', 'FA 5.2', 'Aus Tag 0 und Tag 14 wird $f(t) = a \\cdot b^t$ ($t$ in Tagen) bestimmt. Welchen Wert hat $b$?', '$[[o.N2]] = [[o.N0]] \\cdot b^{14}$.', '$b = \\sqrt[14]{\\frac{[[o.N2]]}{[[o.N0]]}} \\approx [[o.b]]$')
T.mc('b2', 'FA 5.2', 'Nach wie vielen Tagen überschreitet die Anzahl der Erkrankten laut diesem Modell [[o.X]]?', 'Logarithmieren.',
     '$t = \\frac{\\ln([[o.Xm]] / [[o.N0]])}{\\ln([[o.b]])} \\approx [[o.t]]$, also ab dem [[o.td]]. Tag')
DATA = [(4269, 4963, 5843), (1200, 1450, 1790), (3500, 3900, 4400), (820, 1010, 1260), (2600, 3050, 3610), (5100, 5600, 6200)]
V = []
for (N0, N1, N2), Xf in grid(DATA, [2, 3, 4, 5, 2.5]):
    lin = N1 + (N1 - N0)
    ex = N1 * N1 / N0
    expbetter = abs(ex - N2) < abs(lin - N2)
    b = (N2 / N0) ** (1 / 14)
    X = int(round(N0 * Xf, -2))
    t = math.log(X / N0) / math.log(b)
    th = lambda x: f'{x:,}'.replace(',', '.')
    V.append(dict(N0=N0, N1=N1, N2=N2, lin=lin, exp=dm(round(ex)), b=dm(round(b, 4)), X=th(X), Xm=X, t=dm(round(t, 2)), td=math.ceil(t),
                  a1A='absolute und relative Zunahme in der ersten Woche', a1B='relative und absolute Zunahme in der ersten Woche', a1C='absolute Zunahme pro Tag und Wachstumsfaktor',
                  a1D='Anzahl der Erkrankten und Anteil der Genesenen',
                  a2A=('Das exponentielle Modell liegt näher am tatsächlichen Wert.' if expbetter else 'Das lineare Modell liegt näher am tatsächlichen Wert.'),
                  a2B=('Das lineare Modell liegt näher am tatsächlichen Wert.' if expbetter else 'Das exponentielle Modell liegt näher am tatsächlichen Wert.'),
                  a2C='Beide Modelle liefern denselben Wert.', a2D='Keines, weil die Anzahl der Erkrankten zurückgeht.',
                  b1A=f'$b \\approx {dm(round(b, 4))}$', b1B=f'$b \\approx {dm(round(N2 / N0, 4))}$', b1C=f'$b \\approx {dm(round((N2 / N0) ** (1 / 2), 4))}$', b1D=f'$b \\approx {dm(round(1 + (N2 - N0) / N0 / 14, 4))}$',
                  b2A=f'nach rund {math.ceil(t)} Tagen', b2B=f'nach rund {math.ceil((X - N0) / ((N2 - N0) / 14))} Tagen', b2C=f'nach rund {math.ceil(t / 7)} Tagen',
                  b2D=f'nach rund {math.ceil(math.log10(X / N0) / math.log(b))} Tagen' if math.ceil(math.log10(X / N0) / math.log(b)) != math.ceil(t) else f'nach rund {math.ceil(t) + 9} Tagen'))
T.write(V)

# ---------------------------------------------------------------- 3 Nettomonatseinkommen
T = Alt('ahs-2016-PT3-2-03', 'nettomonatseinkommen-statistik', 'Nettomonatseinkommen (Statistik 2010)',
        ['typ 2', 'quartile', 'gewichtetes-mittel', 'median', 'prozentpunkte', 'interpretieren'], grade=11, diff=3, mins=25)
ROWS = [('15–19 Jahre', 173.5, 799.4, 399, 531, 730, 1020, 1315), ('20–29 Jahre', 705.1, 1487.0, 598, 1114, 1506, 1843, 2175),
        ('30–39 Jahre', 803.1, 1885.7, 770, 1252, 1778, 2306, 2997), ('40–49 Jahre', 1020.4, 2086.1, 863, 1338, 1892, 2556, 3442),
        ('50–59 Jahre', 632.8, 2205.0, 893, 1394, 1977, 2779, 3710), ('60+ Jahre', 73.0, 2144.7, 258, 420, 1681, 3254, 4808),
        ('Pflichtschule', 523.4, 1183.0, 439, 677, 1104, 1564, 1985), ('Lehre', 1385.2, 1789.3, 833, 1303, 1724, 2143, 2707),
        ('BMS', 454.4, 1777.1, 733, 1199, 1677, 2231, 2824), ('Höhere Schule', 557.2, 2061.6, 590, 1218, 1824, 2624, 3678),
        ('Universität', 487.7, 2723.4, 1157, 1758, 2480, 3376, 4567), ('Lehrlinge', 134.2, 775.3, 466, 551, 705, 930, 1167),
        ('Angestellte', 1800.3, 2018.1, 705, 1222, 1771, 2489, 3550), ('Arbeiter/innen', 1030.9, 1539.3, 627, 1135, 1554, 1922, 2274),
        ('Beamte und Vertragsbedienstete', 442.5, 2391.4, 1377, 1800, 2295, 2848, 3492)]


def tn(x):
    s = f'{x:,.1f}' if isinstance(x, float) else f'{x:,}'
    return s.replace(',', 'X').replace('.', '{,}').replace('X', '\\,')


T.context = ('Nettomonatseinkommen unselbständig Erwerbstätiger in Österreich 2010 (Anzahl in 1000 Personen, Beträge in Euro; $P_{10}$, $Q_1$, Median, $Q_3$, $P_{90}$: '
             'so viel verdienen 10 %, 25 %, 50 %, 75 %, 90 % höchstens):\n\n| Gruppe | Anzahl | Mittel | $P_{10}$ | $Q_1$ | Median | $Q_3$ | $P_{90}$ |\n|---|---|---|---|---|---|---|---|\n'
             + '| Insgesamt | $3\\,407{,}9$ | $1\\,872{,}7$ | 665 | $1\\,188$ | $1\\,707$ | $2\\,303$ | $3\\,122$ |\n'
             + ''.join(f'| {r[0]} | ${tn(r[1])}$ | ${tn(r[2])}$ | ${tn(r[3])}$ | ${tn(r[4])}$ | ${tn(r[5])}$ | ${tn(r[6])}$ | ${tn(r[7])}$ |\n' for r in ROWS))
T.mc('a1', 'WS 1.3', 'Kann man aus der Tabelle Boxplots der Einkommen von [[o.g1]] und [[o.g2]] erstellen?', 'Welche fünf Kennzahlen braucht ein Boxplot?',
     'Nein: Minimum und Maximum fehlen in der Tabelle.')
T.mc('b1', 'WS 1.3', 'Wie erhält man das arithmetische Mittel aller Einkommen der Gruppen [[o.set]] aus den Gruppenmitteln?', 'Die Gruppen sind verschieden groß.',
     'Gewichtetes Mittel mit den Anzahlen: $\\frac{\\sum n_i \\bar x_i}{\\sum n_i} \\approx [[o.wm]]$ (ungewichtet wären es $[[o.um]]$).')
T.mc('b2', 'WS 1.3', 'Bei [[o.gm]] ist das arithmetische Mittel ($[[o.am]]$ €) deutlich größer als der Median ($[[o.md]]$ €). Was folgt daraus?', 'Wie wirken Ausreißer auf Mittel und Median?',
     'Die sehr hohen Einkommen weichen stärker vom Median ab als die sehr niedrigen.')
T.mc('c1', 'WS 1.3', 'Wie groß ist der Interquartilsabstand der Einkommen bei „[[o.gq]]“?', '$Q_3 - Q_1$.', '$[[o.q3]] - [[o.q1]] = [[o.iqr]]$ €')
T.mc('d1', 'WS 1.3', 'Rund 53 % der Erwerbstätigen sind Angestellte, rund 30 % Arbeiter/innen. Stimmt: „Der Anteil der Angestellten ist um rund 23 % höher“?', 'Prozentpunkte oder Prozent?',
     'Nein: Er ist um rund 23 Prozentpunkte höher, das sind rund $\\frac{23}{30} \\approx 77 \\%$.')
T.mc('d2', 'WS 1.3', 'Welche Aussage über [[o.gd]] ist richtig?', 'Quartile richtig lesen.', '[[o.d2A]]')
V = []
SETS = [('der Altersklassen', range(0, 6)), ('der Schulbildung', range(6, 11)), ('der beruflichen Stellung', range(11, 15)), ('der Altersklassen von 20 bis 59', range(1, 5))]
for (g1, g2), (sn, idx), gq, gd in grid([(1, 2), (0, 3), (7, 10), (12, 13), (6, 9)], SETS, list(range(15)), [13, 12, 14, 11, 7, 10]):
    rs = [ROWS[i] for i in idx]
    wm = sum(r[1] * r[2] for r in rs) / sum(r[1] for r in rs)
    um = sum(r[2] for r in rs) / len(rs)
    q = ROWS[gq]
    iqr = q[6] - q[4]
    d = ROWS[gd]
    V.append(dict(g1=ROWS[g1][0], g2=ROWS[g2][0], set=sn, wm=dm(round(wm, 1)), um=dm(round(um, 1)), gm='der Altersklasse 60+', am=dm(2144.7), md=dm(1681), gq=q[0], q1=q[4], q3=q[6], iqr=iqr, gd=d[0],
                  a1A='Nein, Minimum und Maximum fehlen.', a1B='Ja, alle Quartile sind angegeben.', a1C='Nein, der Median fehlt.', a1D='Ja, wenn man $P_{10}$ und $P_{90}$ als Minimum und Maximum nimmt.',
                  b1A=f'gewichtet mit den Anzahlen: $\\approx {dm(round(wm, 1))}$ €', b1B=f'ungewichtet: $\\approx {dm(round(um, 1))}$ €', b1C=f'Mittel der Mediane: $\\approx {dm(round(sum(r[5] for r in rs) / len(rs), 1))}$ €',
                  b1D=f'gewichtet mit den Medianen: $\\approx {dm(round(sum(r[5] * r[2] for r in rs) / sum(r[5] for r in rs), 1))}$ €',
                  b2A='Die sehr hohen Einkommen weichen stärker vom Median ab als die sehr niedrigen.', b2B='Die sehr niedrigen Einkommen weichen stärker vom Median ab als die sehr hohen.',
                  b2C='Mehr als die Hälfte verdient mehr als das arithmetische Mittel.', b2D='Die Einkommen sind symmetrisch verteilt.',
                  c1A=f'${iqr}$ €', c1B=f'${q[7] - q[3]}$ €', c1C=f'${q[6] - q[5]}$ €', c1D=f'${q[5] - q[4]}$ €',
                  d1A='Nein, es sind rund 23 Prozentpunkte bzw. rund 77 %.', d1B='Ja, $53 \\% - 30 \\% = 23 \\%$.', d1C='Nein, es sind rund 43 %.', d1D='Ja, weil sich Prozentsätze subtrahieren lassen.',
                  d2A=f'Höchstens ein Viertel verdient mehr als € {d[6]:,}.'.replace(',', '.'), d2B=f'Drei Viertel verdienen mindestens € {d[6]:,}.'.replace(',', '.'),
                  d2C=f'Genau die Hälfte verdient exakt € {d[4]:,}.'.replace(',', '.'), d2D=f'Das Maximum beträgt € {d[7]:,}.'.replace(',', '.')))
T.write(V)

# ---------------------------------------------------------------- 4 Sonnenstrom in Österreich
T = Alt('ahs-2016-PT3-2-04', 'sonnenstrom-oesterreich', 'Sonnenstrom in Österreich', ['typ 2', 'differenzenquotient', 'exponentialfunktion', 'integral', 'winkel', 'modellieren'],
        grade=12, diff=3, mins=20)
T.context = ('Installierte Leistung der Fotovoltaikanlagen in Österreich (gerundet, $t$ … Jahre seit 2000):\n\n| $t$ | 0 | 8 | 9 | 10 | 11 | 12 | 13 |\n|---|---|---|---|---|---|---|---|\n'
             '| $f(t)$ in MW | [[o.f0]] | [[o.f8]] | [[o.f9]] | [[o.f10]] | [[o.f11]] | [[o.f12]] | [[o.f13]] |\n\n'
             'Am 21. Juni trifft die Sonne zu Mittag unter dem Einfallswinkel $\\alpha$ auf eine waagrechte Fläche; $\\delta \\approx 23{,}5°$ ist die Neigung der Erdachse, $\\varphi$ die geografische Breite.')
T.mc('a1', 'AN 1.3', 'Wie groß ist $\\frac{f([[o.tb]]) - f([[o.ta]])}{[[o.dt]]}$, und was bedeutet dieser Wert?', 'Differenzenquotient.', '$\\approx [[o.dq]]$: mittlere Zunahme der Leistung in MW pro Jahr zwischen $t = [[o.ta]]$ und $t = [[o.tb]]$.')
T.mc('a2', 'AN 4.3', 'Was gibt $\\int_0^{13} f(t)\\,\\mathrm{d}t$ an?', 'Leistung mal Zeit ergibt Energie.', 'Die in den Jahren 2000 bis 2013 insgesamt erzeugte elektrische Energie (näherungsweise, in MW · Jahre).')
T.mc('b1', 'FA 5.3', 'Warum lässt sich $f$ im Intervall $\\lbrack 9; 12 \\rbrack$ gut durch $g(t) = a \\cdot b^t$ annähern, und welchen Wert hat $\\frac{f([[o.u2]]) - f([[o.u1]])}{f([[o.u1]])} + 1$ in Abhängigkeit von $b$?',
     'Jährliche Wachstumsfaktoren vergleichen.', 'Die Leistung verdoppelt sich ungefähr jedes Jahr (konstanter Faktor); der Ausdruck ist $\\frac{f([[o.u2]])}{f([[o.u1]])} = b^{[[o.du]]}$.')
T.mc('c1', 'AG 4.1', 'Welcher Einfallswinkel $\\alpha$ ergibt sich am 21. Juni zu Mittag in [[o.city]] ($\\varphi \\approx [[o.phi]]°$)?', '$\\alpha = 90° + \\delta - \\varphi$.', '$\\alpha = 90° + 23{,}5° - [[o.phi]]° = [[o.al]]°$')
T.mc('c2', 'AG 4.1', 'Unter welchem Winkel $\\beta_{\\text{opt}}$ gegen die Horizontale müssen die Module dort geneigt sein, damit das Licht rechtwinkelig auftrifft, und wie ändert sich $\\beta_{\\text{opt}}$ im Winter?',
     'Winkelsumme im Dreieck: $\\beta + 90° + \\alpha = 180°$.', '$\\beta_{\\text{opt}} = 90° - \\alpha = [[o.be]]°$; im Winter ist $\\alpha$ kleiner, $\\beta_{\\text{opt}}$ also größer.')
F = {0: 3, 8: 32, 9: 53, 10: 96, 11: 187, 12: 363, 13: 626}
CITIES = [('Wien', 48.2), ('Innsbruck', 47.3), ('Graz', 47.1), ('Linz', 48.3), ('Klagenfurt', 46.6), ('Salzburg', 47.8), ('Bregenz', 47.5)]
V = []
for (ta, tb), (u1, u2), (city, phi) in grid([(0, 13), (8, 13), (9, 12), (0, 10), (10, 13)], [(9, 12), (10, 12), (9, 11), (11, 13), (9, 13)], CITIES):
    dq = (F[tb] - F[ta]) / (tb - ta)
    al = 90 + 23.5 - phi
    be = 90 - al
    V.append(dict(**{f'f{k}': v for k, v in F.items()}, ta=ta, tb=tb, dt=tb - ta, dq=dm(round(dq, 1)), u1=u1, u2=u2, du=u2 - u1, city=city, phi=dm(phi), al=dm(round(al, 1)), be=dm(round(be, 1)),
                  a1A=f'$\\approx {dm(round(dq, 1))}$ MW pro Jahr', a1B=f'$\\approx {dm(F[tb] - F[ta])}$ MW pro Jahr', a1C=f'$\\approx {dm(round(F[tb] / F[ta], 1))}$ MW pro Jahr',
                  a1D=f'$\\approx {dm(round(dq / 2, 1))}$ MW pro Jahr',
                  a2A='die insgesamt erzeugte Energie 2000–2013', a2B='die mittlere Leistung 2000–2013', a2C='die Zunahme der Leistung 2000–2013', a2D='die Leistung im Jahr 2013',
                  b1A=f'konstanter jährlicher Faktor (etwa Verdoppelung); $b^{{{u2 - u1}}}$', b1B=f'konstante jährliche Zunahme; $b^{{{u2 - u1}}}$',
                  b1C=f'konstanter jährlicher Faktor (etwa Verdoppelung); ${u2 - u1} \\cdot b$', b1D=f'konstanter jährlicher Faktor (etwa Verdoppelung); $b^{{{u2 - u1}}} - 1$',
                  c1A=f'${dm(round(al, 1))}°$', c1B=f'${dm(round(90 - phi, 1))}°$', c1C=f'${dm(round(90 - 23.5 + phi, 1))}°$' if round(90 - 23.5 + phi, 1) < 180 else '$90°$', c1D=f'${dm(round(phi + 23.5, 1))}°$',
                  c2A=f'${dm(round(be, 1))}°$; im Winter größer', c2B=f'${dm(round(be, 1))}°$; im Winter kleiner', c2C=f'${dm(round(al, 1))}°$; im Winter größer', c2D=f'${dm(round(phi, 1))}°$; im Winter gleich'))
T.write(V)
