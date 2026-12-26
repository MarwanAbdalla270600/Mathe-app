"""Altmatura AHS, Haupttermin 2015 (Mai 2015) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid
from t1lib import frac, poly

seed(15011)
P = 'ahs-2015-PT1-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'


def vec(*xs):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(fr(x) for x in xs) + ' \\end{pmatrix}'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- 01 Taschengeld
T = Alt(P + '01', 'terme-gewichteter-durchschnitt-deuten', 'Taschengeld', ['typ 1', 'terme', 'deutung', 'mittelwert'], grade=9, diff=1)
T.mc('a1', 'AG 2.1', '[[o.ctx]]\n\nKreuzen Sie an, was in diesem Zusammenhang durch den Term $[[o.term]]$ dargestellt wird.',
     'Überlegen Sie, was Zähler und Nenner jeweils bedeuten: Produkte aus Anzahl und Betrag ergeben Gesamtbeträge, Summen von Anzahlen ergeben Gesamtanzahlen.', '[[o.a1A]]')
V = []
CT = [('Tim hat $x$ Wochen lang wöchentlich € $[[a]]$, $y$ Wochen lang wöchentlich € $[[b]]$ und $z$ Wochen lang wöchentlich € $[[c]]$ Taschengeld erhalten.',
       {'avg': 'das durchschnittliche wöchentliche Taschengeld (in Euro)', 'tot': 'das gesamte Taschengeld (in Euro), das Tim in diesem Zeitraum erhalten hat', 'n': 'die Anzahl der Wochen, in denen Tim Taschengeld erhalten hat',
        'part': 'das Taschengeld (in Euro), das Tim in den ersten $x + y$ Wochen erhalten hat', 'x1': 'den Durchschnitt der drei wöchentlichen Taschengeldbeträge (in Euro)', 'x2': 'die Zunahme des wöchentlichen Taschengeldes (in Euro)'}),
      ('Ein Kino verkauft an einem Tag $x$ Kinderkarten zu je € $[[a]]$, $y$ ermäßigte Karten zu je € $[[b]]$ und $z$ Normalkarten zu je € $[[c]]$.',
       {'avg': 'den durchschnittlichen Preis (in Euro) einer an diesem Tag verkauften Karte', 'tot': 'die gesamten Einnahmen (in Euro) aus dem Kartenverkauf an diesem Tag', 'n': 'die Anzahl der an diesem Tag verkauften Karten',
        'part': 'die Einnahmen (in Euro) aus den Kinderkarten und den ermäßigten Karten', 'x1': 'den Durchschnitt der drei Kartenpreise (in Euro)', 'x2': 'den Preisunterschied (in Euro) zwischen Normalkarte und Kinderkarte'}),
      ('Eine Läuferin trainiert $x$ Tage lang mit je $[[a]]$ km, $y$ Tage lang mit je $[[b]]$ km und $z$ Tage lang mit je $[[c]]$ km pro Tag.',
       {'avg': 'die durchschnittliche Laufstrecke (in km) pro Trainingstag', 'tot': 'die gesamte Laufstrecke (in km) in diesem Zeitraum', 'n': 'die Anzahl der Trainingstage',
        'part': 'die Laufstrecke (in km) an den ersten $x + y$ Trainingstagen', 'x1': 'den Durchschnitt der drei täglichen Laufstrecken (in km)', 'x2': 'die Zunahme der täglichen Laufstrecke (in km)'})]
for ctx, txt in CT:
    for a, b, c in [(8, 10, 12), (5, 7, 9), (6, 10, 15), (4, 6, 8)]:
        terms = {'avg': f'\\frac{{{a} \\cdot x + {b} \\cdot y + {c} \\cdot z}}{{x + y + z}}', 'tot': f'{a} \\cdot x + {b} \\cdot y + {c} \\cdot z', 'n': 'x + y + z', 'part': f'{a} \\cdot x + {b} \\cdot y'}
        for kind in terms:
            o = four('Der Term stellt ' + txt[kind] + ' dar.', ['Der Term stellt ' + txt[k] + ' dar.' for k in txt if k != kind])
            V.append(dict(ctx=ctx.replace('[[a]]', str(a)).replace('[[b]]', str(b)).replace('[[c]]', str(c)), term=terms[kind], **o))
T.write(V)

# ---------------------------------------------------------------- 02 Fahrenheit und Celsius
T = Alt(P + '02', 'fahrenheit-celsius-linearer-zusammenhang', 'Fahrenheit und Celsius', ['typ 1', 'lineare funktion', 'formel aufstellen', 'umrechnung'], grade=9, diff=2)
T.mc('a1', 'FA 2.2', 'Zwischen der Temperatur $T_F$ in Grad Fahrenheit (°F) und der Temperatur $T_C$ in Grad Celsius (°C) besteht ein linearer Zusammenhang. Es gilt:\n\n- $32\\,°\\text{F}$ entsprechen $0\\,°\\text{C}$.\n- Eine Temperaturzunahme um $1\\,°\\text{F}$ entspricht einer Zunahme um $\\frac{5}{9}\\,°\\text{C}$.\n\n[[o.ask]]',
     'Die Celsius-Temperatur ist proportional zum Abstand der Fahrenheit-Temperatur von $32\\,°\\text{F}$; der Proportionalitätsfaktor ist $\\frac{5}{9}$.', '[[o.a1A]]')
V = []
FC = ['$T_C = \\frac{5}{9} \\cdot (T_F - 32)$', '$T_F = \\frac{9}{5} \\cdot T_C + 32$']
WR = ['$T_C = \\frac{5}{9} \\cdot T_F - 32$', '$T_C = \\frac{9}{5} \\cdot (T_F - 32)$', '$T_F = \\frac{5}{9} \\cdot T_C + 32$', '$T_C = \\frac{5}{9} \\cdot (T_F + 32)$', '$T_F = \\frac{9}{5} \\cdot (T_C + 32)$', '$T_F = \\frac{9}{5} \\cdot T_C - 32$']
for ok in FC:
    for _ in range(4):
        V.append(dict(ask='Kreuzen Sie die Gleichung an, die den Zusammenhang zwischen $T_F$ und $T_C$ beschreibt.', **four(ok, WR)))
for tf in [98.6, 50, 212, 14, 77, 104, -4, 59, 86, 23, 113, 41, 68, 95, 5, 122]:
    tc = (tf - 32) * 5 / 9
    g = lambda x: f'${dm(round(x, 1))}\\,°\\text{{C}}$'
    o = four(g(tc), [g(tf * 5 / 9 - 32), g((tf - 32) * 9 / 5), g((tf + 32) * 5 / 9), g(tf * 9 / 5 + 32)])
    if o:
        V.append(dict(ask=f'Kreuzen Sie die Temperatur in °C an, die ${dm(tf)}\\,°\\text{{F}}$ entspricht.', **o))
T.write(V)

# ---------------------------------------------------------------- 03 Gehälter
T = Alt(P + '03', 'skalarprodukt-mit-einsvektor-im-kontext-deuten', 'Gehälter', ['typ 1', 'vektoren', 'skalarprodukt', 'deutung'], grade=10, diff=2)
T.mc('a1', 'AG 3.2', '[[o.ctx]]\n\nKreuzen Sie an, was der Ausdruck $[[o.expr]]$ in diesem Kontext bedeutet.',
     'Beim Skalarprodukt werden entsprechende Koordinaten multipliziert und die Produkte addiert. Ein Vektor aus lauter Einsen addiert also die Koordinaten des anderen Vektors.', '[[o.a1A]]')
V = []
CT = [('Die Gehälter (in Euro) der $[[n]]$ Mitarbeiter/innen eines Kleinunternehmens sind im Vektor $G = \\begin{pmatrix} G_1 \\\\ G_2 \\\\ \\vdots \\\\ G_{[[n]]} \\end{pmatrix}$ dargestellt. Der Vektor $E \\in \\mathbb{R}^{[[n]]}$ hat lauter Koordinaten $1$.',
       'G', {'sum': 'die Summe der Gehälter aller Mitarbeiter/innen', 'mean': 'das durchschnittliche Gehalt (arithmetisches Mittel) der Mitarbeiter/innen', 'raise': 'den Vektor der um $3\\,\\%$ erhöhten Gehälter',
             'diff': 'den Vektor, der angibt, um wie viel Euro jedes Gehalt über bzw. unter $2000$ Euro liegt', 'x1': 'die Anzahl der Mitarbeiter/innen', 'x2': 'das höchste Gehalt im Unternehmen'}),
      ('Die Anzahlen der in den $[[n]]$ Filialen einer Bäckerei an einem Tag verkauften Brote sind im Vektor $B = \\begin{pmatrix} B_1 \\\\ B_2 \\\\ \\vdots \\\\ B_{[[n]]} \\end{pmatrix}$ dargestellt. Der Vektor $E \\in \\mathbb{R}^{[[n]]}$ hat lauter Koordinaten $1$.',
       'B', {'sum': 'die Gesamtzahl der an diesem Tag in allen Filialen verkauften Brote', 'mean': 'die durchschnittliche Anzahl verkaufter Brote pro Filiale', 'raise': 'den Vektor der um $3\\,\\%$ gesteigerten Verkaufszahlen',
             'diff': 'den Vektor, der angibt, um wie viele Brote jede Filiale über bzw. unter $2000$ verkauften Broten liegt', 'x1': 'die Anzahl der Filialen', 'x2': 'die größte Anzahl verkaufter Brote in einer Filiale'})]
for ctx, X, txt in CT:
    for n in [8, 6, 5, 10, 12]:
        exprs = {'sum': f'{X} \\cdot E', 'mean': f'\\frac{{1}}{{{n}}} \\cdot {X} \\cdot E', 'raise': f'1{{,}}03 \\cdot {X}', 'diff': f'{X} - 2000 \\cdot E'}
        for kind in exprs:
            o = four(f'Der Ausdruck gibt {txt[kind]} an.', [f'Der Ausdruck gibt {txt[k]} an.' for k in txt if k != kind])
            V.append(dict(ctx=ctx.replace('[[n]]', str(n)), expr=exprs[kind], **o))
T.write(V)

# ---------------------------------------------------------------- 04 Parameterdarstellung einer Geraden
T = Alt(P + '04', 'parameterdarstellung-gerade-durch-zwei-punkte-r3', 'Parameterdarstellung einer Geraden', ['typ 1', 'vektoren', 'parameterdarstellung', 'gerade im raum'], grade=10, diff=1)
T.mc('a1', 'AG 3.4', 'Die zwei Punkte $A = ([[o.A]])$ und $B = ([[o.B]])$ liegen auf einer Geraden $g$ in $\\mathbb{R}^3$.\n\nKreuzen Sie eine Parameterdarstellung dieser Geraden $g$ an.',
     'Eine Parameterdarstellung hat die Form $X = \\text{Punkt} + t \\cdot \\text{Richtungsvektor}$; als Richtungsvektor eignet sich $\\overrightarrow{AB} = B - A$.', '[[o.a1A]]')
V = []
for _ in range(40):
    A = [R.randint(-6, 6) for _ in range(3)]
    B = [R.randint(-6, 6) for _ in range(3)]
    if A == B:
        continue
    d = [b - a for a, b in zip(A, B)]
    s = [a + b for a, b in zip(A, B)]
    base, dr = (A, d) if R.random() < 0.5 else (B, [-x for x in d])
    ok = f'$g\\colon X = {vec(*base)} + t \\cdot {vec(*dr)}$'
    wr = [f'$g\\colon X = {vec(*A)} + t \\cdot {vec(*B)}$', f'$g\\colon X = {vec(*B)} + t \\cdot {vec(*A)}$', f'$g\\colon X = {vec(*A)} + t \\cdot {vec(*s)}$', f'$g\\colon X = {vec(*d)} + t \\cdot {vec(*A)}$']
    if any(x == 0 for x in s) and s == [0, 0, 0]:
        continue
    o = four(ok, wr)
    if o:
        V.append(dict(A=' \\mid '.join(map(str, A)), B=' \\mid '.join(map(str, B)), **o))
T.write(V)

skip(P + '05', 'dublette', 'am-ahs1-normalvektor-fehlende-koordinate')

# ---------------------------------------------------------------- 06 Sehwinkel
T = Alt(P + '06', 'sehwinkel-reale-ausdehnung-formel', 'Sehwinkel', ['typ 1', 'trigonometrie', 'tangens', 'gleichschenkeliges dreieck'], grade=10, diff=2)
T.mc('a1', 'AG 4.1', 'Der Sehwinkel $\\alpha$ ist derjenige Winkel, unter dem ein Objekt von einem Beobachter wahrgenommen wird. Der Beobachter befindet sich in der Entfernung $r$ vom Mittelpunkt des Objekts, das die reale Ausdehnung $g$ hat; die Verbindungsstrecke vom Beobachter zum Mittelpunkt steht normal auf das Objekt und halbiert den Sehwinkel.\n\n[[o.ask]]',
     'Die Verbindungsstrecke teilt die Figur in zwei rechtwinklige Dreiecke mit dem Winkel $\\frac{\\alpha}{2}$, der Ankathete $r$ und der Gegenkathete $\\frac{g}{2}$.', '[[o.a1A]]')
V = []
FS = {'g': ('$g = 2 \\cdot r \\cdot \\tan\\left(\\frac{\\alpha}{2}\\right)$', ['$g = r \\cdot \\tan\\left(\\frac{\\alpha}{2}\\right)$', '$g = 2 \\cdot r \\cdot \\tan(\\alpha)$', '$g = 2 \\cdot r \\cdot \\sin\\left(\\frac{\\alpha}{2}\\right)$', '$g = \\frac{2 \\cdot r}{\\tan\\left(\\frac{\\alpha}{2}\\right)}$', '$g = r \\cdot \\tan(\\alpha)$']),
      'r': ('$r = \\frac{g}{2 \\cdot \\tan\\left(\\frac{\\alpha}{2}\\right)}$', ['$r = \\frac{g \\cdot \\tan\\left(\\frac{\\alpha}{2}\\right)}{2}$', '$r = \\frac{g}{\\tan\\left(\\frac{\\alpha}{2}\\right)}$', '$r = \\frac{g}{2 \\cdot \\tan(\\alpha)}$', '$r = \\frac{g}{2 \\cdot \\sin\\left(\\frac{\\alpha}{2}\\right)}$']),
      'a': ('$\\alpha = 2 \\cdot \\arctan\\left(\\frac{g}{2 \\cdot r}\\right)$', ['$\\alpha = \\arctan\\left(\\frac{g}{2 \\cdot r}\\right)$', '$\\alpha = 2 \\cdot \\arctan\\left(\\frac{g}{r}\\right)$', '$\\alpha = 2 \\cdot \\arcsin\\left(\\frac{g}{2 \\cdot r}\\right)$', '$\\alpha = \\frac{1}{2} \\cdot \\arctan\\left(\\frac{2 \\cdot r}{g}\\right)$'])}
for tg, (ok, wr) in FS.items():
    nm = {'g': 'die reale Ausdehnung $g$ mithilfe von $\\alpha$ und $r$', 'r': 'die Entfernung $r$ mithilfe von $g$ und $\\alpha$', 'a': 'den Sehwinkel $\\alpha$ mithilfe von $g$ und $r$'}[tg]
    for _ in range(3):
        V.append(dict(ask=f'Kreuzen Sie die Formel an, mit der {nm} berechnet werden kann.', **four(ok, wr)))
for obj, r, al, unit in [('Ein Kirchturm', 800, 4.5, 'm'), ('Ein Baum', 60, 12, 'm'), ('Der Mond', 384400, 0.52, 'km'), ('Ein Haus', 150, 8, 'm'), ('Ein Plakat', 25, 6, 'm'), ('Ein Berggipfelkreuz', 2000, 0.15, 'm'), ('Ein Segelboot', 1200, 0.6, 'm')]:
    h = lambda x: math.tan(math.radians(x))
    g = 2 * r * h(al / 2)
    fmt = lambda x: f'$g \\approx {dm(round(x, 1 if x < 1000 else 0))}\\,\\text{{{unit}}}$'
    o = four(fmt(g), [fmt(r * h(al / 2)), fmt(2 * r * h(al)), fmt(r * h(al) * 4), fmt(g * 10)])
    if o:
        for _ in range(2):
            V.append(dict(ask=f'{obj} wird aus der Entfernung $r = {dm(r) if r < 10000 else f"{r:,}".replace(",", "\\,")}\\,\\text{{{unit}}}$ unter dem Sehwinkel $\\alpha = {dm(al)}^\\circ$ gesehen. Kreuzen Sie den gerundeten Wert der realen Ausdehnung $g$ an.', **four(fmt(g), [fmt(r * h(al / 2)), fmt(2 * r * h(al)), fmt(r * h(al) * 4), fmt(g * 10)])))
T.write(V)

skip(P + '07', 'dublette', 'am-ahs1-formel-funktion-einer-groesse-funktionstyp-erkennen')
skip(P + '08', 'grafikgebunden', 'Aussagen über eine nur grafisch gegebene Lorenz-Kurve')
skip(P + '09', 'grafikgebunden', 'Skizze eines Polynomgraphen aus Monotonie- und Extremwerteigenschaften')
skip(P + '10', 'im-srdp-pool', 'srdp-fa-kostenfunktion-variable-kosten-fixkosten')
skip(P + '11', 'im-srdp-pool', 'srdp-fa-masse-nach-halbwertszeiten')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-sinusfunktion-parameter-aus-nullstellen')

# ---------------------------------------------------------------- 13 Preisänderungen
T = Alt(P + '13', 'absolute-und-relative-aenderung-terme-zuordnen', 'Preisänderungen', ['typ 1', 'absolute änderung', 'relative änderung', 'terme'], grade=10, diff=1)
T.gap('a1', 'AN 1.1', '[[o.ctx]]\n\nErgänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.\n\nDer Term **(1)** gibt die absolute Änderung [[o.span]] an, der Term **(2)** die relative Änderung [[o.span]].',
      'Die absolute Änderung ist „neuer Wert minus alter Wert“; die relative Änderung ist die absolute Änderung bezogen auf den alten Wert.', 'Der Term [[o.a1g1a]] gibt die absolute Änderung an, der Term [[o.a1g2a]] die relative Änderung.')
V = []
CT = [('Ein Fernsehgerät wurde im Jahr $[[y1]]$ zum Preis $[[A]]$ verkauft, das gleiche Gerät im Jahr $[[y2]]$ zum Preis $[[B]]$.', 'des Preises von [[y1]] auf [[y2]]'),
      ('Eine Gemeinde hatte im Jahr $[[y1]]$ genau $[[A]]$ Einwohner/innen, im Jahr $[[y2]]$ waren es $[[B]]$.', 'der Einwohnerzahl von [[y1]] auf [[y2]]'),
      ('Der Wert einer Aktie betrug am Jahresanfang $[[y1]]$ genau $[[A]]$ Euro, am Jahresanfang $[[y2]]$ betrug er $[[B]]$ Euro.', 'des Aktienwerts von [[y1]] auf [[y2]]')]
for ctx, span in CT:
    for (A, B), (y1, y2) in grid([('P_0', 'P_2'), ('a', 'b'), ('W_1', 'W_2'), ('N_0', 'N_5')], [(2012, 2014), (2019, 2023), (2010, 2015)], n=8):
        fa = f'\\frac{{{B} - {A}}}{{{A}}}'
        g1 = [f'${B} - {A}$', f'${A} - {B}$', f'$\\frac{{{B}}}{{{A}}}$', f'$\\frac{{{B} - {A}}}{{{y2 - y1}}}$']
        g2 = [f'${fa}$', f'$\\frac{{{B} - {A}}}{{{B}}}$', f'$\\frac{{{B}}}{{{A}}}$', f'$\\frac{{{A} - {B}}}{{{A}}}$', f'$\\frac{{{A}}}{{{B}}}$']
        w1 = R.sample(g1[1:], 2); w2 = R.sample(g2[1:], 2)
        sp = span.replace('[[y1]]', str(y1)).replace('[[y2]]', str(y2))
        V.append(dict(ctx=ctx.replace('[[y1]]', str(y1)).replace('[[y2]]', str(y2)).replace('[[A]]', A).replace('[[B]]', B), span=sp,
                      a1g1a=g1[0], a1g1b=w1[0], a1g1c=w1[1], a1g2a=g2[0], a1g2b=w2[0], a1g2c=w2[1]))
T.write(V)

skip(P + '14', 'im-srdp-pool', 'srdp-an-experiment-temperatur-mittlere-aenderungsrate')
skip(P + '15', 'dublette', 'am-ahs1-rekursive-kapitalentwicklung-aussagen')
skip(P + '16', 'grafikgebunden', 'Vorzeichen der Ableitung aus einem nur grafisch gegebenen Polynomgraphen')
skip(P + '17', 'im-srdp-pool', 'srdp-an-graph-einer-ableitungsfunktion-aussagen-ueber-f')

# ---------------------------------------------------------------- 18 Integral einer Funktion f
T = Alt(P + '18', 'flaecheninhalt-zwischen-graph-und-achse-integralausdruck', 'Integral einer Funktion f', ['typ 1', 'integral', 'flächeninhalt', 'vorzeichen'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Gegeben ist die Polynomfunktion $f$ mit $f(x) = [[o.f]]$. Ihre Nullstellen sind $[[o.a]]$, $[[o.b]]$ und $[[o.c]]$. Mit $A$ wird der Inhalt der Fläche bezeichnet, die vom Graphen von $f$ und der $x$-Achse im Intervall $\\lbrack [[o.a]]; [[o.c]] \\rbrack$ eingeschlossen wird.\n\nKreuzen Sie den Ausdruck an, der $A$ korrekt angibt.',
     'Bestimmen Sie das Vorzeichen von $f$ zwischen den Nullstellen. Integrale über Bereiche unterhalb der $x$-Achse sind negativ und müssen mit $-1$ multipliziert werden.', '$f$ ist in $\\lbrack [[o.a]]; [[o.b]] \\rbrack$ [[o.s1]] und in $\\lbrack [[o.b]]; [[o.c]] \\rbrack$ [[o.s2]], also [[o.a1A]]')
V = []
I = lambda lo, hi: f'\\int_{{{lo}}}^{{{hi}}} f(x)\\,\\mathrm{{d}}x'
for (a, b, c), k in grid([(-2, 1, 2), (-1, 0, 3), (-3, -1, 2), (0, 2, 4), (-2, 0, 1), (-4, -1, 1), (1, 3, 4), (-3, 0, 2), (-1, 2, 3), (-2, -1, 3), (0, 1, 3)], [1, -1]):
    cs = [k, -k * (a + b + c), k * (a * b + a * c + b * c), -k * a * b * c]
    mid = (a + b) / 2
    pos1 = k * (mid - a) * (mid - b) * (mid - c) > 0
    first, second = (I(a, b), I(b, c))
    ok = f'$A = {first} - {second}$' if pos1 else f'$A = {second} - {first}$'
    wr = [f'$A = {I(a, c)}$', f'$A = {first} + {second}$', f'$A = {second} - {first}$' if pos1 else f'$A = {first} - {second}$', f'$A = -{I(a, c)}$', f'$A = {I(a, b)} - {I(c, b)}$' if pos1 else f'$A = {I(c, b)} - {I(a, b)}$']
    o = four(ok, wr)
    if o:
        V.append(dict(f=poly(cs), a=a, b=b, c=c, s1='positiv' if pos1 else 'negativ', s2='negativ' if pos1 else 'positiv', **o))
for _ in range(1):
    pass
T.write(V)

skip(P + '19', 'dublette', 'am-ahs1-zwei-boxplots-kennzahlen-vergleichen')
skip(P + '20', 'dublette', 'am-ahs1-gewichtetes-arithmetisches-mittel-aus-gruppenmitteln')

# ---------------------------------------------------------------- 21 Mehrere Wahrscheinlichkeiten
T = Alt(P + '21', 'auswahl-ohne-zuruecklegen-wahrscheinlichkeitsterme', 'Mehrere Wahrscheinlichkeiten', ['typ 1', 'wahrscheinlichkeit', 'ziehen ohne zurücklegen', 'baumdiagramm'], grade=10, diff=2)
T.mc2('a1', 'WS 2.3', 'In einer Unterrichtsstunde sind $[[o.g]]$ Schülerinnen und $[[o.b]]$ Schüler anwesend. Die Lehrperson wählt nacheinander zufällig drei verschiedene Personen aus dieser Klasse für Überprüfungen aus; jede Person wird höchstens einmal ausgewählt.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Es wird ohne Zurücklegen ausgewählt: Nach jeder Auswahl verringert sich die Gesamtzahl um $1$. Ohne Information über die erste Auswahl ist jede Position gleich wahrscheinlich eine Schülerin.', SOL2)
V = []
for g, b in [(15, 10), (12, 13), (14, 8), (11, 7), (16, 6), (10, 12), (13, 9)]:
    n = g + b
    F = lambda p, q: f'\\frac{{{p}}}{{{q}}}'
    tr = [f'Die Wahrscheinlichkeit, dass als erste Person ein Schüler ausgewählt wird, ist ${F(b, n)}$.',
          f'Die Wahrscheinlichkeit, dass drei Schüler ausgewählt werden, kann mittels ${F(b, n)} \\cdot {F(b - 1, n - 1)} \\cdot {F(b - 2, n - 2)}$ berechnet werden.',
          f'Die Wahrscheinlichkeit, dass als zweite Person eine Schülerin ausgewählt wird, ist ${F(g, n)}$.',
          f'Die Wahrscheinlichkeit, dass genau zwei Schülerinnen ausgewählt werden, kann mittels $3 \\cdot {F(g, n)} \\cdot {F(g - 1, n - 1)} \\cdot {F(b, n - 2)}$ berechnet werden.',
          f'Die Wahrscheinlichkeit, dass drei Schülerinnen ausgewählt werden, kann mittels ${F(g, n)} \\cdot {F(g - 1, n - 1)} \\cdot {F(g - 2, n - 2)}$ berechnet werden.']
    fa = [f'Die Wahrscheinlichkeit, dass drei Schülerinnen ausgewählt werden, kann mittels ${F(g, n)} \\cdot {F(g, n)} \\cdot {F(g, n)}$ berechnet werden.',
          f'Die Wahrscheinlichkeit, dass als zweite Person eine Schülerin ausgewählt wird, ist ${F(g, n - 1)}$.',
          f'Die Wahrscheinlichkeit, dass genau zwei Schülerinnen ausgewählt werden, kann mittels ${F(g, n)} \\cdot {F(g - 1, n - 1)} \\cdot {F(b, n - 2)}$ berechnet werden.',
          f'Die Wahrscheinlichkeit, dass als erste Person ein Schüler ausgewählt wird, ist ${F(b, g)}$.',
          f'Die Wahrscheinlichkeit, dass drei Schüler ausgewählt werden, kann mittels ${F(b, n)} \\cdot {F(b - 1, n)} \\cdot {F(b - 2, n)}$ berechnet werden.',
          f'Die Wahrscheinlichkeit, dass mindestens eine Schülerin ausgewählt wird, kann mittels $1 - {F(g, n)} \\cdot {F(g - 1, n - 1)} \\cdot {F(g - 2, n - 2)}$ berechnet werden.']
    V += [dict(g=g, b=b, **x) for x in pick(tr, fa, 4)]
T.write(V)

skip(P + '22', 'im-srdp-pool', 'srdp-ws-binomialkoeffizient-referat')
skip(P + '23', 'dublette', 'am-ahs1-gluecksspiel-einsatz-aus-erwartungswert')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-tennisspiel-wert-deuten')
