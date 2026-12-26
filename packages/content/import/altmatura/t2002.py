"""Altmatura AHS, 1. Nebentermin 2020 (September 2020) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(20021)
P = 'ahs-2020-PT2-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))
fr = lambda q: frac(Fr(q).limit_denominator(1000))


def pick(tr, fa, n=4):
    """n zufällige Kombinationen aus 2 wahren und 3 falschen Aussagen."""
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


# ---------------------------------------------------------------- 01 Rechenoperationen
T = Alt(P + '01', 'rechenoperationen-zahlenmenge-abgeschlossen', 'Rechenoperationen', ['typ 1', 'zahlenmengen', 'rechenoperationen'], grade=9, diff=1)
T.mc2('a1', 'AG 1.1', 'Gegeben sind zwei [[o.set]] $a$ und $b$, wobei gilt: $b \\neq 0$.\n\nKreuzen Sie die beiden Ausdrücke an, die auf jeden Fall eine [[o.one]] als Ergebnis liefern.',
      'Suchen Sie für jeden Ausdruck ein Gegenbeispiel (z. B. $a < b$, $a$ nicht durch $b$ teilbar[[o.hx]]).', '[[o.a1R1]] und [[o.a1R2]]')
SETS = [('natürliche Zahlen', 'natürliche Zahl', '',
         ['$a + b$', '$a \\cdot b$', '$a^b$', '$a^2 + b$', '$(a + b)^2$', '$b \\cdot (a + 1)$', '$2 \\cdot a + 3 \\cdot b$'],
         ['$a - b$', '$\\frac{a}{b}$', '$\\sqrt{a}$', '$a - 2 \\cdot b$', '$\\frac{a + 1}{b}$', '$b - a$', '$\\frac{a \\cdot b}{2}$']),
        ('ganze Zahlen', 'ganze Zahl', ', $b$ negativ',
         ['$a - b$', '$a \\cdot b$', '$a^2 - b^2$', '$(a - b)^2$', '$b - a$', '$-a \\cdot b$', '$a^2$'],
         ['$\\frac{a}{b}$', '$a^b$', '$\\sqrt{a^2 + b}$', '$\\frac{a + b}{2}$', '$\\frac{1}{b}$', '$\\sqrt{a \\cdot b}$', '$\\frac{a^2}{b}$'])]
V = []
for st, one, hx, tr, fa in SETS:
    for d in pick(tr, fa, 40):
        V.append(dict(set=st, one=one, hx=hx, **d))
T.write(V)

# ---------------------------------------------------------------- 02 Wirkstoff
T = Alt(P + '02', 'wirkstoffmenge-prozent-berechnen', 'Wirkstoff', ['typ 1', 'prozentrechnung', 'terme', 'medikament'], grade=9, diff=1)
T.mc('a1', 'AG 2.1', 'Ein bestimmtes Medikament wird in flüssiger Form eingenommen. Es beinhaltet pro Milliliter Flüssigkeit $[[o.c]]$ Milligramm eines Wirkstoffs. [[o.who]] nimmt $[[o.V]]$ Milliliter dieses Medikaments ein. Vom Wirkstoff gelangen $[[o.p]]$ % in den Blutkreislauf.\n\n'
     'Kreuzen Sie an, wie viel Milligramm dieses Wirkstoffs in den Blutkreislauf gelangen.', 'Berechnen Sie zuerst die gesamte eingenommene Wirkstoffmenge und davon $[[o.p]]$ %.', '$[[o.c]] \\cdot [[o.V]] \\cdot [[o.pp]] = [[o.r]]$, also [[o.a1A]]')
V = []
for who, c, Vm, p in grid(['Martin', 'Selin', 'Herr Huber', 'Frau Novak'], [30, 25, 12, 40, 8], [85, 20, 15, 50, 120], [10, 15, 8, 25]):
    vals = [c * Vm * p / 100, c * Vm, c * Vm * (1 - p / 100), c * p / 100]
    vals = [round(v, 3) for v in vals]
    if len(set(vals)) < 4:
        continue
    o = [f'${num(v)}$ mg' for v in vals]
    V.append(dict(who=who, c=c, V=Vm, p=p, pp=dm(p / 100), r=num(vals[0]), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 03 Bewegung eines Körpers
T = Alt(P + '03', 'lineare-gleichung-loesung-im-kontext-deuten', 'Bewegung eines Körpers', ['typ 1', 'lineare-gleichung', 'interpretation', 'kontext'], grade=9, diff=1)
T.mc('a1', 'AG 2.2', '[[o.ctx]]\n\nKreuzen Sie die zutreffende Interpretation der Lösung $x$ der Gleichung $[[o.eq]]$ im gegebenen Kontext an.', 'Lösen Sie die Gleichung nach $x$ und überlegen Sie, welche Einheit $x$ hat.', '$x = [[o.xs]]$; [[o.a1A]]')
CX = [('Ein Körper bewegt sich geradlinig mit einer konstanten Geschwindigkeit von $[[r]]$ m/s und legt dabei $[[A]]$ m zurück.',
       ['Die Lösung gibt die Zeit (in s) an, die der Körper für die $[[A]]$ m benötigt.', 'Die Lösung gibt den Weg (in m) an, den der Körper in einer Sekunde zurücklegt.', 'Die Lösung gibt die Geschwindigkeit des Körpers (in m/s) an.', 'Die Lösung gibt den Weg (in m) an, den der Körper in $[[r]]$ Sekunden zurücklegt.', 'Die Lösung gibt die Zeit (in s) an, die der Körper für einen Meter benötigt.']),
      ('Eine Pumpe fördert pro Minute konstant $[[r]]$ Liter Wasser in ein anfangs leeres Becken, das $[[A]]$ Liter fasst.',
       ['Die Lösung gibt die Zeit (in min) an, bis das Becken voll ist.', 'Die Wassermenge (in L), die pro Minute gefördert wird.', 'Die Lösung gibt die Wassermenge (in L) an, die nach $[[r]]$ Minuten im Becken ist.', 'Die Lösung gibt die Zeit (in min) an, die für einen Liter benötigt wird.', 'Die Lösung gibt das Fassungsvermögen des Beckens (in L) an.']),
      ('Ein Drucker druckt pro Minute konstant $[[r]]$ Seiten. Ein Auftrag umfasst $[[A]]$ Seiten.',
       ['Die Lösung gibt die Zeit (in min) an, die der Drucker für den gesamten Auftrag benötigt.', 'Die Lösung gibt die Anzahl der Seiten an, die pro Minute gedruckt werden.', 'Die Lösung gibt die Anzahl der Seiten an, die nach $[[r]]$ Minuten gedruckt sind.', 'Die Lösung gibt die Zeit (in min) an, die für eine Seite benötigt wird.', 'Die Lösung gibt die Anzahl der noch nicht gedruckten Seiten an.']),
      ('Lena spart jeden Monat $[[r]]$ Euro, bis sie $[[A]]$ Euro für ein Fahrrad beisammen hat (Startguthaben: 0 Euro).',
       ['Die Lösung gibt die Anzahl der Monate an, die Lena sparen muss.', 'Die Lösung gibt den Betrag (in Euro) an, den Lena pro Monat spart.', 'Die Lösung gibt den Betrag (in Euro) an, den Lena nach $[[r]]$ Monaten gespart hat.', 'Die Lösung gibt den Preis des Fahrrads (in Euro) an.', 'Die Lösung gibt den Betrag (in Euro) an, der Lena nach einem Monat noch fehlt.'])]
V = []
for (ctx, I), (r, A), form in grid(CX, [(8, 100), (5, 120), (12, 300), (4, 90), (25, 400), (15, 240)], range(3)):
    eq = [f'{r} \\cdot x - {A} = 0', f'{r} \\cdot x = {A}', f'{A} - {r} \\cdot x = 0'][form]
    rep = lambda s: s.replace('[[r]]', str(r)).replace('[[A]]', str(A))
    w = R.sample(I[1:], 3)
    V.append(dict(ctx=rep(ctx), eq=eq, xs=num(Fr(A, r)), a1A=rep(I[0]), a1B=rep(w[0]), a1C=rep(w[1]), a1D=rep(w[2])))
T.write(V)

# ---------------------------------------------------------------- 04 im SRDP-Pool
skip(P + '04', 'im-srdp-pool', 'srdp-ag-vektoren-linearkombination-zuordnen')

# ---------------------------------------------------------------- 05 Geraden in R2
T = Alt(P + '05', 'geraden-normal-parallel-richtungs-normalvektoren', 'Geraden in ℝ²', ['typ 1', 'vektoren', 'normalvektor', 'skalarprodukt'], grade=10, diff=3)
T.mc2('a1', 'AG 3.3', 'Für die zwei Geraden $g$ und $h$ in $\\mathbb{R}^2$ gilt:\n\n- Die Gerade $g$ mit dem Richtungsvektor $\\vec{g}$ hat den Normalvektor $\\vec{n}_g$.\n- Die Gerade $h$ mit dem Richtungsvektor $\\vec{h}$ hat den Normalvektor $\\vec{n}_h$.\n- Die Geraden $g$ und $h$ [[o.rel]].\n\n'
      'Kreuzen Sie die beiden Bedingungen an, die auf jeden Fall gelten.', 'In $\\mathbb{R}^2$ steht der Normalvektor normal auf den Richtungsvektor. Zwei Vektoren stehen genau dann normal aufeinander, wenn ihr Skalarprodukt $0$ ist; parallele Vektoren sind Vielfache voneinander.', '[[o.a1R1]] und [[o.a1R2]]')
vg, vh, ng, nh = '\\vec{g}', '\\vec{h}', '\\vec{n}_g', '\\vec{n}_h'
dot = lambda a, b: f'${a} \\cdot {b} = 0$'
par = lambda a, b: f'${a} = r \\cdot {b}$ mit $r \\in \\mathbb{{R}} \\setminus \\{{0\\}}$'
NORM = ([dot(ng, nh), par(vg, nh), dot(vg, vh), par(ng, vh), par(nh, vg)], [dot(ng, vh), par(vg, vh), dot(vg, nh), par(ng, nh), dot(nh, vg)])
PARA = ([par(vg, vh), dot(ng, vh), dot(vg, nh), par(ng, nh), dot(nh, vg)], [dot(vg, vh), dot(ng, nh), par(vg, nh), par(ng, vh), dot(ng, vg) .replace('= 0', '\\neq 0')])
V = []
for rel, (tr, fa) in [('stehen normal aufeinander', NORM), ('sind zueinander parallel', PARA)]:
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=50):
        V.append(dict(rel=rel, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 06 Leiter
T = Alt(P + '06', 'leiter-mindest-hoechstabstand-winkelbereich', 'Leiter', ['typ 1', 'trigonometrie', 'cosinus', 'rechtwinkeliges-dreieck'], grade=10, diff=2)
T.mc('a1', 'AG 4.1', 'Eine $[[o.L]]$ m lange Leiter wird auf einem waagrechten Boden aufgestellt und an eine senkrechte Hauswand angelegt. Die Leiter muss mit dem Boden einen Winkel zwischen $[[o.a1]]^\\circ$ und $[[o.a2]]^\\circ$ einschließen.\n\n'
     'Kreuzen Sie den Mindestabstand und den Höchstabstand des unteren Endes der Leiter von der Hauswand an (auf zwei Dezimalstellen gerundet).', 'Der Abstand von der Wand ist die Ankathete des Winkels zwischen Leiter und Boden. Je steiler die Leiter, desto kleiner der Abstand.', '$[[o.L]] \\cdot \\cos([[o.a2]]^\\circ)$ bzw. $[[o.L]] \\cdot \\cos([[o.a1]]^\\circ)$, also [[o.a1A]]')
V = []
for L, (a1, a2) in grid([4, 5, 3.5, 6, 4.5, 7], [(65, 75), (60, 70), (68, 78), (62, 72), (70, 80)]):
    c = lambda a: round(L * math.cos(math.radians(a)), 2)
    s = lambda a: round(L * math.sin(math.radians(a)), 2)
    t = lambda a: round(L * math.tan(math.radians(90 - a)), 2)
    pr = lambda u, v: f'Mindestabstand: ${dm(u, 2)}$ m, Höchstabstand: ${dm(v, 2)}$ m'
    ops = [pr(c(a2), c(a1)), pr(s(a1), s(a2)), pr(c(a1), c(a2)), pr(t(a2), t(a1))]
    if len(set(ops)) < 4:
        continue
    V.append(dict(L=dm(L), a1=a1, a2=a2, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 07 Graph einer Polynomfunktion
T = Alt(P + '07', 'polynomfunktion-symmetrie-minimum-folgerungen', 'Graph einer Polynomfunktion', ['typ 1', 'polynomfunktion', 'symmetrie', 'extremstellen'], grade=11, diff=3)
T.mc2('a1', 'FA 1.5', 'Eine Polynomfunktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ hat folgende Eigenschaften:\n\n- Der Graph von $f$ ist symmetrisch bezüglich der senkrechten Achse.\n- Die Funktion $f$ hat im Punkt $([[o.xm]] \\mid [[o.ym]])$ ein lokales Minimum.\n- Der Graph von $f$ schneidet die senkrechte Achse im Punkt $(0 \\mid [[o.y0]])$.\n\n'
      'Kreuzen Sie die beiden Aussagen an, die auf jeden Fall zutreffen.', 'Spiegeln Sie die bekannten Punkte an der senkrechten Achse. Eine achsensymmetrische differenzierbare Funktion hat an der Stelle $0$ eine waagrechte Tangente.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for xm, ym, y0 in grid([2, 1, 3, 4], [1, -2, 0, 2, -1], [3, 4, 5, 6]):
    if y0 <= ym:
        continue
    tr = [f'Die Funktion $f$ hat im Punkt $({-xm} \\mid {ym})$ ein lokales Minimum.', 'Es gilt: $f\'(0) = 0$.', f'Es gilt: $f({-xm}) = {ym}$ und $f\'({-xm}) = 0$.', 'Der Grad von $f$ ist mindestens $4$.',
          f'Im Intervall $({-xm}; {xm})$ hat $f$ mindestens eine lokale Maximumstelle.']
    fa = [f'Die Funktion $f$ hat im Punkt $({-xm} \\mid {ym})$ ein lokales Maximum.', f'Der Graph von $f$ hat im Punkt $(0 \\mid {y0})$ einen Wendepunkt.', f'Der Graph von $f$ verläuft durch den Punkt $({-xm} \\mid {-ym})$.' if ym else f'Der Graph von $f$ verläuft durch den Punkt $({xm} \\mid 1)$.',
          f'Die Funktion $f$ ist im Intervall $\\lbrack 0; {xm} \\rbrack$ streng monoton steigend.', 'Der Grad von $f$ ist ungerade.', f'Es gilt: $f\'({xm}) > 0$.']
    for d in pick(tr, fa, 2):
        V.append(dict(xm=xm, ym=ym, y0=y0, **d))
T.write(V)

# ---------------------------------------------------------------- 08 im SRDP-Pool
skip(P + '08', 'im-srdp-pool', 'srdp-fa-futterbedarf-funktionsgleichung')

# ---------------------------------------------------------------- 09 Potenzfunktion
T = Alt(P + '09', 'potenzfunktion-negativer-exponent-aussagen', 'Potenzfunktion', ['typ 1', 'potenzfunktion', 'symmetrie', 'funktionswerte'], grade=10, diff=3)
T.mc2('a1', 'FA 3.1', 'Gegeben ist eine Potenzfunktion $f\\colon \\mathbb{R} \\setminus \\{0\\} \\to \\mathbb{R}$ mit $f(x) = [[o.fx]]$ mit $a \\in \\mathbb{R} \\setminus \\{0\\}$.\n\nKreuzen Sie die beiden Aussagen an, die auf die Funktion $f$ auf jeden Fall zutreffen.',
      'Setzen Sie das jeweilige Argument in den Funktionsterm ein und vereinfachen Sie.', '[[o.a1R1]] und [[o.a1R2]]')
PF = {1: ('\\frac{a}{x}', ['$f(-x) = -f(x)$', '$f(2 \\cdot x) = \\frac{a}{2 \\cdot x}$', '$f(a) = 1$', '$x \\cdot f(x) = a$', '$f(1) = a$', '$f(\\frac{x}{2}) = \\frac{2 \\cdot a}{x}$'],
          ['$f(-x) = f(x)$', '$f(2 \\cdot x) = \\frac{2 \\cdot a}{x}$', '$f(x + 1) = \\frac{a}{x} + 1$', '$f(2 \\cdot a) = 2$', '$f(a) = a^2$', '$f(\\frac{x}{2}) = \\frac{a}{2 \\cdot x}$']),
      2: ('\\frac{a}{x^2}', ['$f(2 \\cdot x) = \\frac{a}{4 \\cdot x^2}$', '$f(-x) = f(x)$', '$f(a) = \\frac{1}{a}$', '$x^2 \\cdot f(x) = a$', '$f(1) = a$', '$f(\\frac{x}{2}) = \\frac{4 \\cdot a}{x^2}$'],
          ['$f(\\sqrt{a}) = a$', '$f(x + 1) = \\frac{a}{x^2 - 2 \\cdot x + 1}$', '$f(2 \\cdot a) = \\frac{1}{2 \\cdot a}$', '$f(-x) = -f(x)$', '$f(2 \\cdot x) = \\frac{a}{2 \\cdot x^2}$', '$f(a) = 1$']),
      3: ('\\frac{a}{x^3}', ['$f(-x) = -f(x)$', '$f(2 \\cdot x) = \\frac{a}{8 \\cdot x^3}$', '$f(a) = \\frac{1}{a^2}$', '$x^3 \\cdot f(x) = a$', '$f(1) = a$', '$f(-1) = -a$'],
          ['$f(-x) = f(x)$', '$f(2 \\cdot x) = \\frac{a}{6 \\cdot x^3}$', '$f(a) = \\frac{1}{a^3}$', '$f(-1) = a$', '$f(x + 1) = \\frac{a}{x^3 + 1}$', '$f(2 \\cdot a) = \\frac{1}{2 \\cdot a^2}$'])}
V = []
for k, (fx, tr, fa) in PF.items():
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=20):
        V.append(dict(fx=fx, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 10 Druck und Volumen eines idealen Gases
T = Alt(P + '10', 'indirekte-proportionalitaet-druck-volumen-gleichung', 'Druck und Volumen eines idealen Gases', ['typ 1', 'indirekte-proportionalitaet', 'funktionsgleichung', 'physik'], grade=9, diff=2)
T.mc('a1', 'FA 3.4', 'Bei gleichbleibender Temperatur sind der Druck und das Volumen eines idealen Gases zueinander indirekt proportional. Die Funktion $p$ ordnet dem Volumen $V$ den Druck $p(V)$ zu ($V$ in m³, $p(V)$ in Pascal).\n\n'
     'Bei einem Volumen von $[[o.V0]]$ m³ beträgt der Druck $[[o.p0]]$ Pascal.\n\nKreuzen Sie die zutreffende Funktionsgleichung von $p$ an ($V \\in \\mathbb{R}^+$).', 'Bei indirekter Proportionalität ist das Produkt $p(V) \\cdot V$ konstant.', '$[[o.p0]] \\cdot [[o.V0]] = [[o.k]]$, also [[o.a1A]]')
V = []
for V0, p0 in grid([4, 2, 5, 0.5, 8, 2.5], [50000, 100000, 20000, 80000, 120000]):
    k = V0 * p0
    ops = [f'$p(V) = \\frac{{{eu(k, 0)}}}{{V}}$', f'$p(V) = {eu(p0 / V0, 0)} \\cdot V$', f'$p(V) = \\frac{{{eu(p0, 0)}}}{{V}}$', f'$p(V) = \\frac{{{eu(p0 / V0, 0)}}}{{V}}$']
    if len(set(ops)) < 4 or p0 / V0 != int(p0 / V0):
        continue
    V.append(dict(V0=dm(V0), p0=eu(p0, 0), k=eu(k, 0), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 11–12 im SRDP-Pool
skip(P + '11', 'im-srdp-pool', 'srdp-fa-masse-nach-halbwertszeiten')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-wechselstrom-maximalwert-periodenlaenge')

# ---------------------------------------------------------------- 13 Differenzenquotient und Differenzialquotient
T = Alt(P + '13', 'differenzenquotient-gegen-differenzialquotient-kubisch', 'Differenzenquotient und Differenzialquotient', ['typ 1', 'differenzenquotient', 'differenzialquotient', 'polynomfunktion'], grade=11, diff=3)
T.mc2('a1', 'AN 1.2', 'Gegeben ist die Polynomfunktion $f$ mit $f(x) = [[o.fx]]$. Betrachtet wird für $a > 0$ der Differenzenquotient $\\frac{f(a) - f(0)}{a - 0}$ im Vergleich zum Differenzialquotienten $f\'(0)$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Berechnen Sie $\\frac{f(a) - f(0)}{a} - f\'(0)$ allgemein; es ergibt sich ein einfacher Term in $a$.', '$\\frac{f(a) - f(0)}{a} - f\'(0) = [[o.g]]$; [[o.a1R1]] und [[o.a1R2]]')
V = []
for b, c, s in grid([4, 6, 3, 5, 8], [9, 2, 5, -3, 1], [1, -1]):
    fx = poly([s, -s * b, c, 0])
    gtxt = f'{"" if s > 0 else "-"}a \\cdot (a - {b})'
    ivs = [(p, q) for p in range(0, b + 3) for q in range(p + 1, b + 4)]
    st = []
    for p, q in ivs:
        st.append((f'Im Intervall $({p}; {q})$ gibt es eine Stelle $a$, sodass gilt: $\\frac{{f(a) - f(0)}}{{a - 0}} = f\'(0)$.', p < b < q))
        st.append((f'Für alle $a \\in ({p}; {q})$ gilt: Je kleiner $a$ ist, desto weniger unterscheidet sich $\\frac{{f(a) - f(0)}}{{a - 0}}$ von $f\'(0)$.', q <= b / 2 or p >= b))
        st.append((f'Für alle $a \\in ({p}; {q})$ gilt: Je größer $a$ ist, desto weniger unterscheidet sich $\\frac{{f(a) - f(0)}}{{a - 0}}$ von $f\'(0)$.', b / 2 <= p and q <= b))
        st.append((f'Für alle $a \\in ({p}; {q})$ gilt: $\\frac{{f(a) - f(0)}}{{a - 0}} > f\'(0)$.', (s > 0 and p >= b) or (s < 0 and q <= b)))
        st.append((f'Für alle $a \\in ({p}; {q})$ gilt: $\\frac{{f(a) - f(0)}}{{a - 0}} < f\'(0)$.', (s > 0 and q <= b) or (s < 0 and p >= b)))
    tr = [x for x, ok in st if ok]; fa = [x for x, ok in st if not ok]
    for d in pick(tr, fa, 2):
        V.append(dict(fx=fx, g=gtxt, **d))
T.write(V)

# ---------------------------------------------------------------- 14 Änderungsraten
T = Alt(P + '14', 'differenzialquotient-gleich-differenzenquotient-tabelle', 'Änderungsraten', ['typ 1', 'differenzenquotient', 'differenzialquotient', 'mittelwertsatz'], grade=11, diff=3)
T.mc('a1', 'AN 1.3', 'Von einer Polynomfunktion $f$ sind folgende Werte bekannt:\n\n[[o.tab]]\n\nKreuzen Sie die Stelle $x$ an, an der der Differenzialquotient von $f$ dem Differenzenquotienten von $f$ im Intervall $\\lbrack [[o.a]]; [[o.b]] \\rbrack$ entspricht.',
     'Differenzenquotient: $\\frac{f([[o.b]]) - f([[o.a]])}{[[o.b]] - [[o.a]]}$. Gesucht ist die Stelle mit diesem Wert von $f\'$.', 'Differenzenquotient $= [[o.dq]]$, also [[o.a1A]]')
V = []
for c3, c2, c1, (a, b) in itertools.product([1, -1, Fr(1, 3), Fr(-1, 3), Fr(2, 3), 2], range(-9, 10), [2, -4, 5, 0, 1, -3], [(1, 7), (0, 6), (1, 4), (-2, 4), (0, 3), (0, 4), (-1, 5), (0, 5), (-3, 3), (1, 5)]):
    f = lambda x: c3 * x ** 3 + c2 * x ** 2 + c1 * x
    fp = lambda x: 3 * c3 * x ** 2 + 2 * c2 * x + c1
    dq = Fr(f(b) - f(a), b - a)
    xs = list(range(a, b + 1))
    hits = [x for x in xs if fp(x) == dq]
    if len(hits) != 1 or not a < hits[0] < b or any(Fr(v).denominator != 1 for v in [f(x) for x in xs] + [fp(x) for x in xs]):
        continue
    x0 = hits[0]
    tab = '| $x$ | ' + ' | '.join(f'${x}$' for x in xs) + ' |\n|' + '---|' * (len(xs) + 1) + '\n| $f(x)$ | ' + ' | '.join(f'${num(f(x))}$' for x in xs) + ' |\n| $f\'(x)$ | ' + ' | '.join(f'${num(fp(x))}$' for x in xs) + ' |'
    others = [x for x in xs if x != x0]
    for w in itertools.combinations(others, 3):
        V.append(dict(tab=tab, a=a, b=b, dq=num(dq), a1A=f'$x = {x0}$', a1B=f'$x = {w[0]}$', a1C=f'$x = {w[1]}$', a1D=f'$x = {w[2]}$'))
V = R.sample(V, min(120, len(V)))
T.write(V)

# ---------------------------------------------------------------- 15 Bakterienkultur (SRDP nur BHS-A)
T = Alt(P + '15', 'konstante-prozentuelle-aenderung-gleichungen', 'Bakterienkultur', ['typ 1', 'exponentialfunktion', 'differenzengleichung', 'prozentuelle-änderung'], grade=10, diff=2)
T.mc2('a1', 'FA 5.4', '[[o.ctx]] In den unten stehenden Gleichungen ist $N(t)$ [[o.what]] zum Zeitpunkt $t$ (in [[o.u]]) und $k \\in (0; 1)$ eine reelle Zahl.\n\nKreuzen Sie die beiden zutreffenden Gleichungen an.',
      'Eine konstante prozentuelle Änderung bedeutet: Die Änderung pro Zeiteinheit ist proportional zum aktuellen Bestand.', '[[o.a1R1]] und [[o.a1R2]]')
UP = (['$N(t + 1) - N(t) = k \\cdot N(t)$', '$N(t + 1) = N(t) \\cdot (1 + k)$', '$\\frac{N(t + 1)}{N(t)} = 1 + k$', '$N(t) = N(0) \\cdot (1 + k)^t$'],
      ['$N(t + 1) - N(t) = -k \\cdot N(t)$', '$N(t + 1) - N(t) = k$', '$N(t + 1) = k \\cdot N(t)$', '$N(t + 1) = N(t) + k$', '$N(t) = N(0) \\cdot k^t$', '$N(t) = N(0) \\cdot (1 + k \\cdot t)$'])
DOWN = (['$N(t + 1) - N(t) = -k \\cdot N(t)$', '$N(t + 1) = N(t) \\cdot (1 - k)$', '$\\frac{N(t + 1)}{N(t)} = 1 - k$', '$N(t) = N(0) \\cdot (1 - k)^t$'],
        ['$N(t + 1) - N(t) = k \\cdot N(t)$', '$N(t + 1) - N(t) = -k$', '$N(t + 1) = k \\cdot N(t)$', '$N(t + 1) = N(t) - k$', '$N(t) = N(0) \\cdot k^t$', '$N(t) = N(0) \\cdot (1 - k \\cdot t)$'])
CX = [('Es wird die Anzahl der Bakterien in einer Bakterienkultur untersucht. Die Anzahl nimmt jede Minute um den gleichen Prozentsatz zu.', 'die Anzahl der Bakterien', 'Minuten', UP),
      ('Ein Kapital wird jährlich mit dem gleichen Zinssatz verzinst; die Zinsen werden mitverzinst.', 'das Kapital', 'Jahren', UP),
      ('Die Masse eines radioaktiven Stoffes nimmt jedes Jahr um den gleichen Prozentsatz ab.', 'die Masse des Stoffes', 'Jahren', DOWN),
      ('Der Wert eines Autos nimmt jedes Jahr um den gleichen Prozentsatz ab.', 'der Wert des Autos', 'Jahren', DOWN)]
V = []
for ctx, what, u, (tr, fa) in CX:
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=12):
        V.append(dict(ctx=ctx, what=what, u=u, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 16 im SRDP-Pool
skip(P + '16', 'im-srdp-pool', 'srdp-an-weitere-stammfunktionen')

# ---------------------------------------------------------------- 17 Polynomfunktion (x-Achse unbekannt)
T = Alt(P + '17', 'polynomfunktion-vierten-grades-lage-x-achse-unbekannt', 'Polynomfunktion', ['typ 1', 'polynomfunktion', 'ableitung', 'extremstellen'], grade=11, diff=3)
T.mc2('a1', 'AN 3.2', 'Gegeben ist die Polynomfunktion $f$ vierten Grades mit $f(x) = [[o.fx]] + d$, wobei der Wert von $d \\in \\mathbb{R}$ nicht bekannt ist (die Lage der $x$-Achse relativ zum Graphen ist also unbekannt).\n\n'
      'Kreuzen Sie die beiden Aussagen an, die für jeden Wert von $d$ zutreffen.', 'Der Parameter $d$ verschiebt den Graphen nur senkrecht: $f\'$ und $f\'\'$ hängen nicht von $d$ ab, die Anzahl der Nullstellen von $f$ aber schon.', '[[o.a1R1]] und [[o.a1R2]]')
def quad(a, b, c):
    if a == 0:
        return [] if b == 0 else [-c / b]
    D = b * b - 4 * a * c
    if D < 0:
        return []
    if D == 0:
        return [-b / (2 * a)]
    return sorted([(-b - math.sqrt(D)) / (2 * a), (-b + math.sqrt(D)) / (2 * a)])


def roots(cs):
    """Reelle Nullstellen (verschieden) für Grad 2 oder Grad 3 mit Absolutglied 0."""
    if len(cs) == 3:
        return quad(*cs)
    assert cs[3] == 0
    return sorted(set([0.0] + [round(x, 9) for x in quad(*cs[:3])]))


V = []
for base, s in grid([[1, -4, 0, 0, 0], [1, 0, -2, 0, 0], [3, -4, 0, 0, 0], [1, 0, -8, 0, 0], [1, -2, 0, 0, 0], [1, 4, 0, 0, 0], [3, -8, 6, 0, 0], [1, -6, 9, 0, 0]], [1, -1]):
    cs = [s * c for c in base]
    d1 = [4 * cs[0], 3 * cs[1], 2 * cs[2], cs[3]]
    d2 = [12 * cs[0], 6 * cs[1], 2 * cs[2]]
    ev = lambda p, x: sum(c * x ** (len(p) - 1 - i) for i, c in enumerate(p))
    z1, z2 = roots(d1), roots(d2)
    st = []
    for k in [1, 2, 3]:
        st.append((f'Es gibt genau ${k}$ Stelle{"n" if k > 1 else ""} $x$ mit $f\'(x) = 0$.', len(z1) == k))
        st.append((f'Es gibt genau ${k}$ Stelle{"n" if k > 1 else ""} $x$ mit $f\'\'(x) = 0$.', len(z2) == k))
    st.append(('Es gibt genau eine Stelle $x_1$ mit $f\'(x_1) = 0$ und $f\'\'(x_1) > 0$.', sum(1 for x in z1 if ev(d2, x) > 1e-9) == 1))
    st.append(('Es gibt genau eine Stelle $x_1$ mit $f\'(x_1) = 0$ und $f\'\'(x_1) < 0$.', sum(1 for x in z1 if ev(d2, x) < -1e-9) == 1))
    st.append(('Es gibt genau eine Stelle $x_1$ mit $f\'(x_1) > 0$ und $f\'\'(x_1) = 0$.', sum(1 for x in z2 if ev(d1, x) > 1e-9) == 1))
    st.append(('Es gibt genau eine Stelle $x_1$ mit $f\'(x_1) < 0$ und $f\'\'(x_1) = 0$.', sum(1 for x in z2 if ev(d1, x) < -1e-9) == 1))
    st.append(('Es gibt genau zwei Stellen $x_1$ und $x_2$ mit $f(x_1) = 0$ und $f(x_2) = 0$.', False))
    st.append(('Die Funktion $f$ hat mindestens eine Nullstelle.', False))
    st.append(('Die Funktion $f$ hat keine Nullstelle.', False))
    tr = [x for x, ok in st if ok]; fa = [x for x, ok in st if not ok]
    if len(tr) < 2:
        continue
    for d in pick(tr, fa, 3):
        V.append(dict(fx=poly(cs), **d))
T.write(V)

# ---------------------------------------------------------------- 18 Geschwindigkeitsfunktion (SRDP nur BHS-A)
T = Alt(P + '18', 'geschwindigkeit-integral-fragestellung-waehlen', 'Geschwindigkeitsfunktion', ['typ 1', 'integral', 'geschwindigkeit', 'weg'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Die Funktion $v$ mit $v(t) = [[o.vt]]$ ordnet für einen Körper jedem Zeitpunkt $t$ die Geschwindigkeit $v(t)$ zu ($t$ in s, $v(t)$ in m/s).\n\nFolgende Berechnung wird durchgeführt:\n\n$[[o.calc]]$\n\n'
     'Kreuzen Sie diejenige Fragestellung an, die mit dieser Berechnung beantwortet werden kann.', 'Das Integral der Geschwindigkeit ergibt den zurückgelegten Weg; die Division durch die Intervalllänge liefert eine mittlere Geschwindigkeit; eine Differenz von Geschwindigkeiten ist eine Geschwindigkeitsänderung.', '[[o.a1A]]')
V = []
for m, c, (a, b), kind in grid([Fr(1, 2), 1, 2, Fr(3, 2), 3], [2, 1, 4, 0, 5], [(0, 4), (2, 6), (1, 3), (0, 10), (4, 8)], range(3)):
    vt = poly([float(m), c], 't') if Fr(m).denominator > 1 else poly([int(m), c], 't')
    I = m / 2 * (b * b - a * a) + c * (b - a)
    Q = [f'Welchen Weg legt der Körper im Zeitintervall $\\lbrack {a}; {b} \\rbrack$ zurück?', f'Welche mittlere Geschwindigkeit hat der Körper im Zeitintervall $\\lbrack {a}; {b} \\rbrack$?',
         f'Um wie viel nimmt die Geschwindigkeit des Körpers im Zeitintervall $\\lbrack {a}; {b} \\rbrack$ zu?', f'Welche Geschwindigkeit hat der Körper zum Zeitpunkt $t = {b}$?', f'Welche Beschleunigung hat der Körper zum Zeitpunkt $t = {b}$?']
    integ = f'\\int_{{{a}}}^{{{b}}} ({vt}) \\,\\mathrm{{d}}t'
    calc = [f'{integ} = {num(I)}', f'\\frac{{1}}{{{b - a}}} \\cdot {integ} = {num(I / (b - a))}', f'v({b}) - v({a}) = {num(m * (b - a))}'][kind]
    ok = Q[kind]
    rest = [q for i, q in enumerate(Q) if i != kind]
    w = R.sample(rest, 3)
    V.append(dict(vt=vt, calc=calc, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2]))
T.write(V)

# ---------------------------------------------------------------- 19 Boxplots von Körpergrößen
T = Alt(P + '19', 'zwei-boxplots-kennzahlen-vergleichen', 'Boxplots von Körpergrößen', ['typ 1', 'boxplot', 'quartile', 'vergleich'], grade=10, diff=2)
T.mc2('a1', 'WS 1.4', 'Die Verteilung der Körpergrößen (in cm) der Schulkinder zweier Klassen [[o.A]] und [[o.B]] wird jeweils durch einen Boxplot dargestellt. Beide Klassen werden von gleich vielen Schulkindern besucht. Die Kennzahlen der beiden Boxplots sind:\n\n'
      '| Klasse | Minimum | 1. Quartil | Median | 3. Quartil | Maximum |\n|---|---|---|---|---|---|\n| [[o.A]] | [[o.a]] |\n| [[o.B]] | [[o.b]] |\n\nKreuzen Sie die beiden Aussagen an, die auf jeden Fall zutreffen.',
      'Zwischen benachbarten Kennzahlen eines Boxplots liegen jeweils (etwa) 25 % der Daten. Modus und arithmetisches Mittel sind aus einem Boxplot nicht ablesbar.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for (A, B), _ in grid([('4A', '4B'), ('3A', '3C'), ('2B', '2D'), ('1A', '1B')], range(12)):
    while True:
        a = sorted(R.sample(range(132, 176), 5)); b = sorted(R.sample(range(132, 176), 5))
        if a[3] <= b[2] and a[4] - a[0] != b[4] - b[0] and a[4] != b[4] and a[0] != b[0] and a[3] - a[1] != b[3] - b[1] and a[3] < b[3]:
            break
    sa, sb = a[4] - a[0], b[4] - b[0]
    tr, fa = [], []
    (tr if sa > sb else fa).append(f'Die Spannweite der Körpergröße ist in der {A} größer als in der {B}.')
    (tr if sb > sa else fa).append(f'Die Spannweite der Körpergröße ist in der {B} größer als in der {A}.')
    (tr if b[4] > a[4] else fa).append(f'Das größte Schulkind der beiden Klassen besucht die {B}.')
    (tr if a[0] < b[0] else fa).append(f'Das kleinste Schulkind der beiden Klassen besucht die {A}.')
    tr.append(f'In der {B} sind mehr Schulkinder mindestens ${b[2]}$ cm groß als in der {A}.' if a[3] < b[2] else f'Mindestens die Hälfte der Schulkinder der {B} ist mindestens ${b[2]}$ cm groß.')
    (tr if (b[3] - b[1]) > (a[3] - a[1]) else fa).append(f'Der Quartilsabstand ist in der {B} größer als in der {A}.')
    fa.append(f'In der {A} ist ${a[2]}$ cm die häufigste Körpergröße.')
    fa.append(f'Das arithmetische Mittel der Körpergrößen der {B} beträgt ${b[2]}$ cm.')
    fa.append(f'In der {A} ist mehr als die Hälfte der Schulkinder kleiner als ${a[1]}$ cm.')
    for d in pick(tr, fa, 1):
        V.append(dict(A=A, B=B, a=' | '.join(f'${x}$' for x in a), b=' | '.join(f'${x}$' for x in b), **d))
T.write(V)

# ---------------------------------------------------------------- 20 Schätzwert für eine Wahrscheinlichkeit
T = Alt(P + '20', 'schaetzwert-wahrscheinlichkeit-zwei-wurfserien', 'Schätzwert für eine Wahrscheinlichkeit', ['typ 1', 'relative-häufigkeit', 'schätzwert', 'würfel'], grade=10, diff=1)
T.mc('a1', 'WS 2.2', 'Bei einem Würfel mit den Augenzahlen 1 bis 6 ist eine Ecke beschädigt. Jemand führt mit diesem Würfel zwei Wurfserien mit jeweils $[[o.n]]$ Würfen durch und notiert die absoluten Häufigkeiten:\n\n'
     '| Augenzahl | 1 | 2 | 3 | 4 | 5 | 6 |\n|---|---|---|---|---|---|---|\n| Wurfserie 1 | [[o.s1]] |\n| Wurfserie 2 | [[o.s2]] |\n\nKreuzen Sie den Schätzwert für die Wahrscheinlichkeit $p$ an, mit diesem Würfel die Augenzahl $[[o.z]]$ zu werfen (anhand beider Wurfserien).',
     'Fassen Sie beide Serien zusammen: relative Häufigkeit = Anzahl der Treffer / Anzahl aller Würfe.', '$p = \\frac{[[o.k]]}{[[o.N]]}$, also [[o.a1A]]')
def split(n):
    while True:
        c = [R.randint(n // 9, n // 4) for _ in range(5)]
        if 0 < n - sum(c) <= n // 3:
            return c + [n - sum(c)]
V = []
for n, z, _ in grid([50, 40, 60, 100, 30], [6, 1, 3, 5], range(3)):
    s1, s2 = split(n), split(n)
    k = s1[z - 1] + s2[z - 1]
    vals = [k / (2 * n) * 100, s1[z - 1] / n * 100, k / n * 100, 100 / 6]
    vals = [round(v, 1) for v in vals]
    if len(set(vals)) < 4:
        continue
    V.append(dict(n=n, z=z, s1=' | '.join(map(str, s1)), s2=' | '.join(map(str, s2)), k=k, N=2 * n, a1A=f'$p = {dm(vals[0])}$ %', a1B=f'$p = {dm(vals[1])}$ %', a1C=f'$p = {dm(vals[2])}$ %', a1D=f'$p \\approx {dm(vals[3])}$ %'))
T.write(V)

# ---------------------------------------------------------------- 21 Testaufgaben
T = Alt(P + '21', 'zweistufiges-verwerfen-wahrscheinlichkeit', 'Testaufgaben', ['typ 1', 'wahrscheinlichkeit', 'baumdiagramm', 'gegenereignis'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', '[[o.ctx]] Erfahrungsgemäß werden in einem ersten Prüfverfahren $[[o.p1]]$ % [[o.obj]] [[o.v]]. Die übrigen durchlaufen ein zweites Prüfverfahren, in dem erfahrungsgemäß $[[o.p2]]$ % von ihnen [[o.v]] werden.\n\n'
     'Kreuzen Sie die Wahrscheinlichkeit an, dass [[o.one]] [[o.v]] wird.', 'Der Prozentsatz im zweiten Verfahren bezieht sich nur auf die Stücke, die das erste Verfahren bestanden haben. Alternativ: Gegenereignis „wird in keinem Verfahren …“.', '$[[o.calc]]$, also [[o.a1A]]')
V = []
for (ctx, obj, one, vv), p1, p2 in grid([('Für eine internationale Vergleichsstudie wird eine große Anzahl an Testaufgaben erstellt.', 'der Aufgaben', 'eine erstellte Aufgabe', 'verworfen'),
                                         ('Ein Betrieb produziert Bauteile, die zwei Qualitätskontrollen durchlaufen.', 'der Bauteile', 'ein produziertes Bauteil', 'aussortiert'),
                                         ('Für ein Stipendium gehen viele Bewerbungen ein.', 'der Bewerbungen', 'eine eingegangene Bewerbung', 'abgelehnt')],
                                        [20, 10, 15, 30, 25], [10, 20, 5, 40, 12]):
    q1, q2 = p1 / 100, p2 / 100
    vals = [q1 + (1 - q1) * q2, q1 + q2, q1 * q2, (1 - q1) * (1 - q2)]
    vals = [round(v, 4) for v in vals]
    if len(set(vals)) < 4:
        continue
    o = [f'${dm(round(v * 100, 2))}$ %' for v in vals]
    V.append(dict(ctx=ctx, obj=obj, one=one, v=vv, p1=p1, p2=p2, calc=f'{dm(q1)} + {dm(round(1 - q1, 2))} \\cdot {dm(q2)} = {dm(vals[0])}', a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 22–23 im SRDP-Pool
skip(P + '22', 'im-srdp-pool', 'srdp-ws-binomialkoeffizient-referat')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-muenzwurf-genau-k-mal-kopf')

# ---------------------------------------------------------------- 24 Konfidenzintervall
T = Alt(P + '24', 'konfidenzintervall-stichprobenumfang-breite', 'Konfidenzintervall', ['typ 1', 'konfidenzintervall', 'stichprobenumfang'], grade=12, diff=3)
T.mc('a1', 'WS 4.1', 'Anhand der relativen Stichprobenhäufigkeit $h$ bei einer repräsentativen Befragung von $[[o.n1]]$ Personen wurde für den unbekannten Anteil der [[o.who]] das [[o.g]]-%-Konfidenzintervall $\\lbrack h - [[o.e]]; h + [[o.e]] \\rbrack$ ermittelt.\n\n'
     'Eine zweite repräsentative Befragung von $[[o.n2]]$ Personen ergibt die gleiche relative Stichprobenhäufigkeit $h$.\n\nKreuzen Sie das um $h$ symmetrische [[o.g]]-%-Konfidenzintervall für diese zweite Befragung an.',
     'Die halbe Intervallbreite ist proportional zu $\\frac{1}{\\sqrt{n}}$.', 'Faktor $\\sqrt{\\frac{[[o.n1]]}{[[o.n2]]}}$, also [[o.a1A]]')
V = []
for who, n1, f, e, g in grid(['Befürworter/innen einer Umfahrungsstraße', 'Gegner/innen eines Bauprojekts', 'Nutzer/innen eines Radwegs', 'Abonnent/innen einer Zeitung'], [500, 400, 300, 1000, 200], [4, 9, Fr(1, 4), 16], [0.04, 0.03, 0.06, 0.05], [95, 90, 99]):
    n2 = n1 * f
    if Fr(n2).denominator != 1:
        continue
    k = math.sqrt(float(f))
    vals = [e / k, e / float(f), e * k, e / 2 if k != 2 else e / 3]
    vals = [round(v, 4) for v in vals]
    if len(set(vals)) < 4:
        continue
    o = [f'$\\lbrack h - {dm(v)}; h + {dm(v)} \\rbrack$' for v in vals]
    V.append(dict(who=who, n1=eu(n1, 0), n2=eu(int(n2), 0), e=dm(e), g=g, a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)
