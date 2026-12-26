"""Altmatura BHS – Teil B 2023-PT3, Teile ohne SRDP-Gegenstück: Swimmingpool HAK/HUM (a, b, d), Stuttgarter Fernsehturm HTL (a, b2, b3),
Erde BAfEP (a3, b2, c), Kraftfahrzeug-Bestand HAK (a1, a3, b2, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et

seed(33477)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


eur = lambda v: f'€ {et(round(v, 2), 2)}'

# ---------------------------------------------------------------- Swimmingpool (HAK, HUM)
T = Alt('bhs-2023-PT3-B-HAK-swimmingpool', 'swimmingpool-sparen-zinssatz-ablesen-zeitwerte-tilgungsplan-annuitaet', 'Swimmingpool: Zinssatz aus einer Sparrechnung, Werte von Einzahlungen zu verschiedenen Zeitpunkten, Tilgungsplan',
        ['teil b', 'zinseszins', 'aequivalenzprinzip', 'zeitachse', 'tilgungsplan'], grade=12, diff=2, mins=16, also=['bhs-2023-PT3-B-HUM-swimmingpool'])
T.context = 'Mehrere Personen sparen bzw. finanzieren den Kauf eines Pools.'
T.mc('a1', ['B-HAK 3.2', 'B-HUM 3.1'], 'Lea hat 4 Einzahlungen $Z$ getätigt und heute € [[o.S]] gespart. Es gilt $Z + Z \\cdot [[o.q]]^{[[o.e1]]} + Z \\cdot [[o.q]]^{[[o.e2]]} + Z \\cdot [[o.q]]^{[[o.e3]]} = [[o.Sm]]$. Wie hoch sind der Jahreszinssatz und $Z$?', '$q = 1 + i$; nach $Z$ auflösen', '[[o.a1A]]')
T.mc('b1', ['B-HAK 3.1', 'B-HUM 3.1'], 'Melisa zahlt jeweils den Betrag $X$ zu den Zeitpunkten [[o.ts]] (in Jahren) ein ($q$ … jährlicher Aufzinsungsfaktor). Welcher Ausdruck gibt den Wert aller Einzahlungen zum Zeitpunkt [[o.t]] an?', 'Spätere Zahlungen abzinsen, frühere aufzinsen', '[[o.b1A]]')
T.mc('d1', ['B-HAK 3.4', 'B-HUM 3.3'], 'Ausschnitt aus einem Tilgungsplan mit veränderlichen monatlichen Annuitäten (Monatszinssatz $i_{12}$), Restschulden: Monat [[o.m1]]: € [[o.K1]], Monat [[o.m2]]: € [[o.K2]], Monat [[o.m3]]: € [[o.K2]], Monat [[o.m4]]: € [[o.K4]]. In welchem Monat ist der Tilgungsanteil null, und wie berechnet man die Annuität $A_{[[o.m4]]}$?', 'Tilgungsanteil = Abnahme der Restschuld', '[[o.d1A]]')
TS = [(0, 1, 3, 5), (0, 2, 3, 6), (0, 1, 4, 5), (0, 2, 4, 5)]


def val(ts, t):
    parts = []
    for s in ts:
        e = t - s
        if e == 0:
            parts.append('X')
        elif e > 0:
            parts.append('X \\cdot q' if e == 1 else f'X \\cdot q^{{{e}}}')
        else:
            parts.append(f'\\frac{{X}}{{q}}' if e == -1 else f'\\frac{{X}}{{q^{{{-e}}}}}')
    return '$' + ' + '.join(parts) + '$'


V = []
for (i, (e1, e2, e3)), ts, tt, (K1, m1) in grid([(1.02, (2, 4, 5)), (1.5, (1, 3, 5)), (2.1, (2, 3, 5)), (0.8, (1, 4, 5))], TS, [1, 3, 2], [(6766.03, 12), (5410.5, 18), (8120.4, 7)]):
    q = 1 + i / 100
    Zt = R.choice([450, 500, 550, 600])
    S = Zt * (1 + q ** e1 + q ** e2 + q ** e3)
    Sr = round(S, 2)
    o = dict(S=et(Sr, 2), q=dm(round(q, 4)), e1=e1, e2=e2, e3=e3, Sm=dm(Sr), ts=', '.join(str(s) for s in ts), t=tt)
    r = lambda ii, z: f'$i = {dm(ii)}\\,\\%$; $Z \\approx$ {eur(z)}'
    o.update(four('a1', r(i, Sr / (1 + q ** e1 + q ** e2 + q ** e3)), [r(round(q, 4), Sr / (1 + q ** e1 + q ** e2 + q ** e3)), r(i, Sr / 4), r(i * 10, Sr / (1 + q ** e1 + q ** e2 + q ** e3)), r(i, Sr / (q ** e1 + q ** e2 + q ** e3))]))
    ok = val(ts, tt)
    o.update(four('b1', ok, [val(ts, t2) for t2 in range(0, 7) if t2 != tt] + [val(ts, tt).replace('\\frac{X}{q}', 'X \\cdot q')]))
    K2 = round(K1 * 0.96, 2)
    K4 = round(K2 - (K1 - K2), 2)
    m4 = m1 + 3
    f_ok = f'$A_{{{m4}}} = {dm(K2)} \\cdot i_{{12}} + ({dm(K2)} - {dm(K4)})$'
    o.update(dict(m1=m1, m2=m1 + 1, m3=m1 + 2, m4=m4, K1=et(K1, 2), K2=et(K2, 2), K4=et(K4, 2)))
    o.update(four('d1', f'Monat {m1 + 2}, weil sich die Restschuld von Monat {m1 + 1} auf Monat {m1 + 2} nicht ändert; {f_ok}',
                  [f'Monat {m1 + 1}, weil die Restschuld dort erstmals {et(K2, 2)} € beträgt; {f_ok}', f'Monat {m1 + 2}, weil sich die Restschuld von Monat {m1 + 1} auf Monat {m1 + 2} nicht ändert; $A_{{{m4}}} = {dm(K4)} \\cdot i_{{12}} + ({dm(K2)} - {dm(K4)})$',
                   f'Monat {m1 + 2}, weil sich die Restschuld von Monat {m1 + 1} auf Monat {m1 + 2} nicht ändert; $A_{{{m4}}} = {dm(K2)} \\cdot i_{{12}} - ({dm(K2)} - {dm(K4)})$', f'Monat {m1 + 3}, weil dort die Annuität am kleinsten ist; {f_ok}']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Stuttgarter Fernsehturm (HTL)
T = Alt('bhs-2023-PT3-B-HTL-stuttgarter fernsehturm', 'fernsehturm-hoehe-zwei-hoehenwinkel-beton-druckfestigkeit-parameter', 'Fernsehturm: Höhe aus zwei Höhenwinkeln und Druckfestigkeit von Beton',
        ['teil b', 'trigonometrie', 'hoehenwinkel', 'exponentialfunktion', 'asymptote', 'parameter-bestimmen'], grade=11, diff=2, mins=12)
T.context = 'Es geht um einen Fernsehturm und den beim Bau verwendeten Beton.'
T.mc('a1', ['B-HTL 2.1', 'A2 2.11'], 'Von einem Punkt aus sieht man die Turmspitze unter dem Höhenwinkel $\\gamma = [[o.g]]°$. Nach [[o.d]] m geradlinig in Richtung des Turms (auf gleicher Höhe wie der Turmfuß) beträgt der Höhenwinkel $\\delta = [[o.dl]]°$. Wie hoch ist der Turm?', 'Zwei rechtwinkelige Dreiecke oder Sinussatz im schiefwinkeligen Dreieck', '[[o.a1A]]')
T.mc('b2', ['B-HTL 2.2', 'A3 3.3'], 'Die mittlere Druckfestigkeit von Beton nach $t$ Tagen ist $R(t) = [[o.a]] - [[o.a]] \\cdot c^t$ (in N/mm²). Nach [[o.t]] Tagen beträgt sie $[[o.R]]$ N/mm². Wie groß ist $c$, und warum nähert sich $R$ für $t \\to \\infty$ dem Wert $[[o.a]]$?', '$c^{[[o.t]]} = \\frac{[[o.a]] - [[o.R]]}{[[o.a]]}$', '[[o.b2A]]')
V = []
for (g, dl), d, (a, t, Rv) in grid([(36.1, 47.7), (30, 42), (25.5, 38.2), (40, 52)], [100, 120, 80], [(48.2, 7, 36.2), (45, 7, 33), (52, 5, 35), (40, 10, 34)]):
    tg, td = math.tan(math.radians(g)), math.tan(math.radians(dl))
    h = d * tg * td / (td - tg)
    c = ((a - Rv) / a) ** (1 / t)
    o = dict(g=dm(g), dl=dm(dl), d=d, a=dm(a), t=t, R=dm(Rv))
    m = lambda v: f'rund ${dm(round(v, 1))}$ m'
    o.update(four('a1', m(h), [m(d * tg * td / (td + tg)), m(d * td), m(d * math.sin(math.radians(g)) * math.sin(math.radians(dl)) / math.sin(math.radians(dl - g))), m(d / (td - tg))]))
    why = 'weil $0 < c < 1$ und damit $c^t \\to 0$ gilt'
    cc = lambda v, w: f'$c \\approx {dm(round(v, 4))}$; {w}'
    o.update(four('b2', cc(c, why), [cc((Rv / a) ** (1 / t), why), cc(c, 'weil $c > 1$ und damit $c^t \\to \\infty$ gilt'), cc(c ** t, why), cc(c, f'weil $R(0) = {dm(a)}$ gilt')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Erde (BAfEP)
T = Alt('bhs-2023-PT3-B-BAFEP-erde', 'erde-gegenvektor-sinussatz-triangulation-kugelvolumen-skalierung', 'Erde: Gegenvektoren, Sinussatz bei der Triangulation und Volumen bei vergrößertem Durchmesser',
        ['teil b', 'vektoren', 'gegenvektor', 'sinussatz', 'kugel', 'skalierung'], grade=11, diff=2, mins=10)
T.context = 'Es werden Überlegungen zur Erde und zum Mond angestellt.'
T.mc('a3', ['B-BAFEP 2.1'], 'Im Erdmittelpunkt ist der Vektor der Trägheitskraft $\\vec{f}$ der Gegenvektor zur Anziehungskraft $\\vec{a}$ des Mondes ($\\vec{f}, \\vec{a} \\neq \\vec{0}$). Welche Aussage ist **nicht** zutreffend?', 'Gegenvektor: gleiche Länge, entgegengesetzte Richtung', '[[o.a3A]]')
T.mc('b2', ['B-BAFEP 2.2'], 'Bei der Triangulation bilden der Erdmittelpunkt $M$, ein Punkt $P$ auf der Erdoberfläche und der Mond $E$ ein Dreieck mit $\\overline{MP} = r$ und $\\overline{ME} = e$. Der Winkel bei $P$ ist $\\alpha$, der Winkel bei $E$ ist $\\varepsilon_1$. Welche Formel gilt für $\\sin(\\varepsilon_1)$?', 'Sinussatz: $\\frac{\\sin(\\varepsilon_1)}{r} = \\frac{\\sin(\\alpha)}{e}$', '[[o.b2A]]')
T.mc('c1', ['A2 2.7'], '[[o.ch]] man den Durchmesser einer Kugel, so … ', '$V = \\frac{4}{3} \\pi r^3$', '[[o.c1A]]')
a3w = ['$\\vec{f} = -\\vec{a}$', '$|\\vec{f}| = |\\vec{a}|$', '$\\vec{f} + \\vec{a} = \\vec{0}$', '$\\vec{f} - \\vec{a} = 2 \\cdot \\vec{f}$', '$\\vec{a} - \\vec{f} = 2 \\cdot \\vec{a}$']
a3bad = ['$\\vec{f} \\cdot \\vec{a} = 0$', '$\\vec{f} = \\vec{a}$', '$\\vec{f} + \\vec{a} = 2 \\cdot \\vec{a}$', '$|\\vec{f} + \\vec{a}| = 2 \\cdot |\\vec{a}|$']
scal = [('Verdoppelt', 2), ('Verdreifacht', 3), ('Vervierfacht', 4), ('Halbiert', 0.5), ('Verfünffacht', 5), ('Verzehnfacht', 10)]
sinf = ['\\frac{r \\cdot \\sin(\\alpha)}{e}', '\\frac{e \\cdot \\sin(\\alpha)}{r}', '\\frac{r}{e \\cdot \\sin(\\alpha)}', '\\frac{r \\cdot \\cos(\\alpha)}{e}', '\\frac{\\sin(\\alpha)}{r \\cdot e}']
V = []
for bad, (ch, k), rep in grid(a3bad, scal, [0]):
    o = dict(ch=ch)
    o.update(four('a3', bad, a3w))
    o.update(four('b2', f'$\\sin(\\varepsilon_1) = {sinf[0]}$', [f'$\\sin(\\varepsilon_1) = {s}$' for s in sinf[1:]]))
    fac = k ** 3
    t = lambda v: f'wird ihr Volumen mit dem Faktor ${dm(round(v, 4))}$ multipliziert.'
    o.update(four('c1', t(fac), [t(k), t(k * k), t(2 * k), t(k ** 3 / 2), t(k ** 3 * 2), t(k + 1)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kraftfahrzeug-Bestand (HAK)
T = Alt('bhs-2023-PT3-B-HAK-kraftfahrzeug bestand', 'kfz-bestand-prozentzunahme-steigung-logistischer-grenzwert-mittlere-aenderung', 'Kraftfahrzeug-Bestand: relative Zunahme, Steigung deuten, Grenzwert der logistischen Funktion, mittlere prozentuelle Änderung',
        ['teil b', 'relative-aenderung', 'regression', 'logistisches-wachstum', 'mittlere-wachstumsrate'], grade=12, diff=2, mins=14)
T.context = 'Es wird die Entwicklung des Kraftfahrzeug-Bestands betrachtet.'
T.mc('a1', ['B-HAK 3.5', 'A3 3.2'], 'Ende [[o.y1]] betrug der Bestand $[[o.B1]]$ Mio., Ende [[o.y2]] $[[o.B2]]$ Mio. Stück. Was bedeutet $\\frac{[[o.B2]] - [[o.B1]]}{[[o.B1]]} \\approx [[o.r]]$?', 'Relative Änderung', '[[o.a1A]]')
T.mc('a3', ['B-HAK 3.5', 'A3 3.2'], 'Die Regressionsgerade lautet $K(t) = [[o.k]] \\cdot t + [[o.d]]$ ($t$ in Jahren, $K(t)$ in Millionen Stück). Was bedeutet die Steigung?', 'Einheit beachten: Millionen Stück pro Jahr', '[[o.a3A]]')
T.mc('b2', ['B-HAK 3.5', 'A3 3.3'], 'Für die logistische Funktion $f(t) = \\frac{a}{b + c \\cdot d^t}$ mit positiven Parametern und $0 < d < 1$: Welchem Wert nähern sich die Funktionswerte für $t \\to \\infty$?', '$d^t \\to 0$', '[[o.b2A]]')
T.mc('c1', ['B-HAK 3.5', 'A3 3.2'], 'Prozentuelle Änderungen des Elektro-PKW-Bestands gegenüber dem Vorjahr: [[o.ch]]. Wie groß ist die mittlere jährliche prozentuelle Änderung in diesem Zeitraum, und wie berechnet man den Bestand $X$ ein Jahr vor dem letzten Wert $E$?', 'Geometrisches Mittel der Wachstumsfaktoren', '[[o.c1A]]')
V = []
for (y1, B1, y2, B2), (k, d), chs in grid([(2012, 6.3, 2018, 6.9), (2010, 5.9, 2016, 6.6), (2013, 6.4, 2019, 7.0), (2011, 6.1, 2017, 6.8)], [(0.1, 5.88), (0.08, 5.95), (0.12, 5.7)],
                                          [(49, 80, 61, 43), (35, 52, 70, 28), (60, 45, 38, 55)]):
    r = (B2 - B1) / B1
    o = dict(y1=y1, y2=y2, B1=dm(B1), B2=dm(B2), r=dm(round(r, 3)), k=dm(k), d=dm(d), ch=', '.join(f'$+{c}\\,\\%$' for c in chs))
    o.update(four('a1', f'Der Bestand ist von Ende {y1} bis Ende {y2} um rund {de(round(r * 100, 1))} % gestiegen.',
                  [f'Der Bestand ist pro Jahr um rund {de(round(r * 100, 1))} % gestiegen.', f'Der Bestand ist von Ende {y1} bis Ende {y2} um rund {de(round(r, 3))} Millionen Stück gestiegen.', f'Der Bestand ist von Ende {y1} bis Ende {y2} auf rund {de(round(r * 100, 1))} % gesunken.', f'Der Bestand Ende {y2} beträgt rund {de(round(r * 100, 1))} % des Bestands Ende {y1}.']))
    st = round(k * 1e6)
    o.update(four('a3', f'Gemäß dem Modell steigt der Bestand um {et(st, 0)} Stück pro Jahr.',
                  [f'Gemäß dem Modell steigt der Bestand um {de(k)} Stück pro Jahr.', f'Gemäß dem Modell steigt der Bestand um {de(k * 100)} % pro Jahr.', f'Gemäß dem Modell betrug der Bestand zur Zeit $t = 0$ {de(k)} Millionen Stück.', f'Gemäß dem Modell steigt der Bestand um {et(st * 10, 0)} Stück pro Jahr.']))
    o.update(four('b2', '$\\frac{a}{b}$', ['$\\frac{a}{c}$', '$\\frac{a}{c \\cdot d}$', '$\\frac{a}{b + c}$', '$\\frac{a}{b + c \\cdot d}$']))
    g = math.prod(1 + c / 100 for c in chs) ** (1 / len(chs)) - 1
    last = chs[-1]
    rr = lambda v, f: f'rund ${dm(round(v * 100, 1))}\\,\\%$ pro Jahr; ${f}$'
    fx = f'X = \\frac{{E}}{{{dm(1 + last / 100)}}}'
    o.update(four('c1', rr(g, fx), [rr(sum(chs) / len(chs) / 100, fx), rr(g, f'X = E \\cdot {dm(1 - last / 100)}'), rr(g, f'X = E - {dm(last / 100)}'), rr(math.prod(1 + c / 100 for c in chs) - 1, fx)]))
    V.append(o)
T.write(V)
