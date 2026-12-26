"""Altmatura AHS, 1. Nebentermin 2016 (September 2016) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid
from t1lib import frac, poly

seed(16021)
P = 'ahs-2016-PT2-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'
v2 = lambda a, b: f'\\begin{{pmatrix}} {fr(a)} \\\\ {fr(b)} \\end{{pmatrix}}'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


skip(P + '01', 'dublette', 'am-ahs1-zahlen-zahlenmengen-aussagen-wurzeln')
skip(P + '02', 'im-srdp-pool', 'srdp-ag-gleichungssystem-unendlich-viele-loesungen-a-und-c')

# ---------------------------------------------------------------- 03 Vektoren
T = Alt(P + '03', 'punkte-in-gleichen-abstaenden-auf-gerade-vektoren', 'Vektoren', ['typ 1', 'vektoren', 'punkte', 'vektorrechnung'], grade=10, diff=2)
T.mc('a1', 'AG 3.3', 'In der Ebene werden auf einer Geraden in gleichen Abständen nacheinander die Punkte $A$, $B$, $C$ und $D$ markiert. Es gilt also $\\overrightarrow{AB} = \\overrightarrow{BC} = \\overrightarrow{CD}$.\n\nDie Koordinaten der Punkte $[[o.p]]$ und $[[o.q]]$ sind bekannt: $[[o.p]] = ([[o.p0]] \\mid [[o.p1]])$, $[[o.q]] = ([[o.q0]] \\mid [[o.q1]])$.\n\nKreuzen Sie die Koordinaten des Punktes $[[o.t]]$ an.',
     'Bestimmen Sie zuerst den Vektor $\\overrightarrow{AB}$, indem Sie den Verbindungsvektor der gegebenen Punkte durch die Anzahl der dazwischenliegenden Schritte dividieren.', '$\\overrightarrow{AB} = [[o.ab]]$, also [[o.a1A]]')
V = []
NM = 'ABCD'
for (i, j, k), d in grid([(0, 2, 3), (1, 3, 0), (0, 3, 1), (0, 1, 3), (2, 3, 0), (1, 2, 3), (0, 2, 1), (1, 3, 2)], [(2, 3), (4, 7), (-2, 5), (3, -4), (5, 1), (-3, -2), (6, 2), (1, -5)], n=80):
    A = (R.randint(-5, 6), R.randint(-5, 6))
    pt = lambda m: (A[0] + m * d[0], A[1] + m * d[1])
    Pp, Q, Tt = pt(i), pt(j), pt(k)
    s = lambda X: f'${NM[k]} = ({X[0]} \\mid {X[1]})$'
    wr = [pt(k + 1), pt(k - 1), (Q[0] + (Q[0] - Pp[0]), Q[1] + (Q[1] - Pp[1])), (Pp[0] + Q[0] - Tt[0] + Tt[0] - Pp[0] + d[1], Q[1]), ((Pp[0] + Q[0]) // 2 if (Pp[0] + Q[0]) % 2 == 0 else Q[0] + d[0] + 1, (Pp[1] + Q[1]) // 2 if (Pp[1] + Q[1]) % 2 == 0 else Q[1] - 1)]
    o = four(s(Tt), [s(w) for w in wr if w != Tt])
    if o:
        V.append(dict(p=NM[i], q=NM[j], t=NM[k], p0=Pp[0], p1=Pp[1], q0=Q[0], q1=Q[1], ab=v2(*d), **o))
T.write(V)

# ---------------------------------------------------------------- 04 Geradengleichung
T = Alt(P + '04', 'normale-gerade-koeffizienten-aus-richtungsvektor', 'Geradengleichung', ['typ 1', 'vektoren', 'geradengleichung', 'normalvektor', 'normal'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Die Gerade $g$ ist durch die Parameterdarstellung $g\\colon X = \\begin{pmatrix} [[o.p0]] \\\\ [[o.p1]] \\end{pmatrix} + t \\cdot \\begin{pmatrix} [[o.d0]] \\\\ [[o.d1]] \\end{pmatrix}$ mit $t \\in \\mathbb{R}$ gegeben.\n\nKreuzen Sie die Werte von $a$ und $b$ an, für die die durch die Gleichung $a \\cdot x + b \\cdot y = [[o.c]]$ gegebene Gerade $h$ [[o.rel]] zur Geraden $g$ ist.',
     'Der Vektor $\\begin{pmatrix} a \\\\ b \\end{pmatrix}$ ist ein Normalvektor von $h$. [[o.hint]]', '[[o.a1A]]')
V = []
for d, p, k, rel, c in grid([(3, -5), (2, 1), (1, 4), (4, -3), (-2, 5), (5, 2), (1, -2), (3, 7)], [(2, 6), (1, -1), (-3, 0)], [1, 2, -1, 3], ['normal', 'parallel'], [1, 5, 0, 2], n=120):
    if rel == 'normal':
        ok = (k * d[0], k * d[1])
        hint = 'Wenn $h$ normal zu $g$ ist, muss der Normalvektor von $h$ parallel zum Richtungsvektor von $g$ sein.'
        wr = [(d[1], -d[0]), (-d[1], d[0]), (d[0], -d[1]), (d[1], d[0]), (k * d[1], -k * d[0])]
    else:
        ok = (k * d[1], -k * d[0])
        hint = 'Wenn $h$ parallel zu $g$ ist, muss der Normalvektor von $h$ normal auf den Richtungsvektor von $g$ stehen.'
        wr = [d, (-d[0], -d[1]), (d[1], d[0]), (d[0], -d[1]), (k * d[0], k * d[1])]
    ab = lambda v: f'$a = {v[0]}$, $b = {v[1]}$'
    o = four(ab(ok), [ab(w) for w in wr if (w[0] * ok[1] - w[1] * ok[0]) != 0])
    if o:
        V.append(dict(p0=p[0], p1=p[1], d0=d[0], d1=d[1], c=c, rel=rel, hint=hint, **o))
T.write(V)

# ---------------------------------------------------------------- 05 Aufwölbung des Bodensees
T = Alt(P + '05', 'aufwoelbung-see-erdkruemmung-cosinus', 'Aufwölbung des Bodensees', ['typ 1', 'trigonometrie', 'kreis', 'cosinus', 'modellierung'], grade=10, diff=3)
T.mc('a1', 'AG 4.1', 'Aufgrund der Erdkrümmung ist die Oberfläche eines großen Sees gewölbt. Die Erde wird modellhaft als Kugel mit dem Radius $R = 6370\\,\\text{km}$ und dem Mittelpunkt $M$ angenommen. Die beiden Endpunkte der Längsausdehnung des [[o.lake]] liegen auf der Kugeloberfläche; die von $M$ zu diesen Endpunkten gezogenen Radien schließen den Winkel $\\varphi = [[o.phi]]^\\circ$ ein.\n\nDie Aufwölbung ist der Abstand zwischen der Mitte der geradlinigen Verbindungsstrecke (Sehne) der beiden Endpunkte und der Kugeloberfläche, gemessen entlang des Radius durch diese Mitte.\n\nKreuzen Sie den Wert an, der die Aufwölbung am besten angibt.',
     'Der Radius durch die Mitte der Sehne halbiert den Winkel $\\varphi$. Der Abstand von $M$ zur Sehnenmitte beträgt $R \\cdot \\cos\\left(\\frac{\\varphi}{2}\\right)$.', 'Aufwölbung $= R - R \\cdot \\cos\\left(\\frac{\\varphi}{2}\\right) \\approx [[o.h]]\\,\\text{m}$, also [[o.a1A]]')
V = []
LK = [('Bodensees', 0.5846), ('Neusiedler Sees', 0.3238), ('Gardasees', 0.4677), ('Genfersees', 0.6386), ('Balatons', 0.6926), ('Attersees', 0.1798), ('Chiemsees', 0.1349), ('Lago Maggiore', 0.5576)]
for lake, phi in LK:
    Rm = 6370000
    h = Rm * (1 - math.cos(math.radians(phi / 2)))
    wr = [Rm * (1 - math.cos(math.radians(phi))), h / 1000 * 1000 * 2 if False else Rm * math.sin(math.radians(phi / 2)) / 1000, Rm * (1 - math.cos(math.radians(phi / 4))), h * 10, h / 10, Rm * math.tan(math.radians(phi / 2)) / 100]
    for _ in range(3):
        o = four(f'${dm(round(h))}\\,\\text{{m}}$', [f'${dm(round(w))}\\,\\text{{m}}$' for w in wr if abs(w - h) > 2])
        V.append(dict(lake=lake, phi=dm(phi), h=dm(round(h, 1)), **o))
T.write(V, minv=22)

# ---------------------------------------------------------------- 06 Winkel bestimmen
T = Alt(P + '06', 'winkel-aus-sinus-und-vorzeichen-des-cosinus', 'Winkel bestimmen', ['typ 1', 'trigonometrie', 'einheitskreis', 'winkel'], grade=10, diff=2)
T.mc('a1', 'AG 4.2', 'Für einen Winkel $\\alpha \\in \\lbrack 0^\\circ; 360^\\circ \\lbrack$ gilt:\n\n$[[o.f1]]$ und $[[o.f2]]$\n\nKreuzen Sie den gerundeten Wert von $\\alpha$ an.',
     'Die Gleichung hat in $\\lbrack 0^\\circ; 360^\\circ \\lbrack$ zwei Lösungen. Entscheiden Sie mithilfe der Vorzeichenbedingung am Einheitskreis, in welchem Quadranten $\\alpha$ liegt.', '[[o.a1A]]')
V = []
for fn, val, sg in grid(['sin', 'cos'], [0.4, 0.25, 0.7, -0.4, -0.6, 0.85, -0.2, 0.55], ['<', '>']):
    if fn == 'sin':
        b = math.degrees(math.asin(val))
        sols = [b % 360, (180 - b) % 360]
        other = lambda a: math.cos(math.radians(a))
        f2 = f'\\cos(\\alpha) {sg} 0'
    else:
        b = math.degrees(math.acos(val))
        sols = [b, 360 - b]
        other = lambda a: math.sin(math.radians(a))
        f2 = f'\\sin(\\alpha) {sg} 0'
    ok = [a for a in sols if (other(a) < 0) == (sg == '<')][0]
    cand = sols + [180 + abs(b), 360 - abs(b) if fn == 'sin' else 180 - b, abs(b), 180 - abs(b), 90 + abs(b)]
    g = lambda a: f'$\\alpha \\approx {dm(round(a % 360, 1), 1)}^\\circ$'
    o = four(g(ok), [g(c) for c in cand if abs((c - ok) % 360) > 0.5])
    if o:
        V.append(dict(f1=f'\\{fn}(\\alpha) = {dm(val)}', f2=f2, **o))
T.write(V)

# ---------------------------------------------------------------- 07 Zeit-Weg-Zusammenhang
T = Alt(P + '07', 'zeit-weg-funktionen-zwei-fahrzeuge-aussagen', 'Daten aus einem Diagramm ablesen', ['typ 1', 'lineare funktion', 'zeit-weg', 'geschwindigkeit', 'deutung'], grade=9, diff=2)
T.mc2('a1', 'FA 2.2', 'Ein Motorradfahrer fährt dieselbe Strecke ($[[o.D]]\\,\\text{km}$) wie ein Autofahrer. Die beiden Bewegungen werden modellhaft durch die linearen Funktionen $s_A$ (Auto) und $s_M$ (Motorrad) beschrieben ($t$ in Stunden ab der Abfahrt des Autos, $s$ in km):\n\n$s_A(t) = [[o.vA]] \\cdot t$ für $0 \\leq t \\leq [[o.TA]]$\n\n$s_M(t) = [[o.vM]] \\cdot (t - [[o.d]])$ für $[[o.d]] \\leq t \\leq [[o.TM]]$\n\nKreuzen Sie die beiden Aussagen an, die eine korrekte Interpretation dieses Modells darstellen.',
      'Die Steigung einer Zeit-Weg-Funktion ist die (Durchschnitts-)Geschwindigkeit. Setzen Sie für Vergleiche passende Zeitpunkte in beide Funktionen ein.', SOL2)
V = []
for vA, vM, d in grid([70, 80], [100, 112, 140, 80], [1, 2, 3]):
    D = 560
    if vM <= vA:
        continue
    TA, TM = Fr(D, vA), d + Fr(D, vM)
    st = []
    st += [(f'Der Motorradfahrer fährt ${d}$ Stunden nach der Abfahrt des Autofahrers los.', True)]
    st += [(f'Der Motorradfahrer fährt ${dd}$ Stunden nach der Abfahrt des Autofahrers los.', False) for dd in (d + 1, d - 1) if dd > 0]
    st += [(f'Das Motorrad hat eine Durchschnittsgeschwindigkeit von ${vM}\\,\\text{{km/h}}$.', True), (f'Das Motorrad hat eine Durchschnittsgeschwindigkeit von ${fr(Fr(D) / TM)}\\,\\text{{km/h}}$.' if (Fr(D) / TM).denominator == 1 else f'Das Motorrad hat eine Durchschnittsgeschwindigkeit von ${vM - 20}\\,\\text{{km/h}}$.', False)]
    st += [(f'Die Durchschnittsgeschwindigkeit des Autos ist um ${vM - vA}\\,\\text{{km/h}}$ niedriger als jene des Motorrads.', True), (f'Die Durchschnittsgeschwindigkeit des Autos ist um ${vM - vA + 10}\\,\\text{{km/h}}$ niedriger als jene des Motorrads.', False)]
    rest = D - vM * (TA - d)
    if rest > 0:
        st += [(f'Wenn der Autofahrer sein Ziel erreicht, ist das Motorrad davon noch ${fr(rest)}\\,\\text{{km}}$ entfernt.', True), (f'Wenn der Autofahrer sein Ziel erreicht, ist das Motorrad davon noch ${fr(rest + 40)}\\,\\text{{km}}$ entfernt.', False),
               ('Die Gesamtfahrzeit des Motorradfahrers ist für diese Strecke größer als jene des Autofahrers.', vM * 0 + Fr(D, vM) > TA), ('Das Motorrad holt das Auto vor dem Ziel ein.', False)]
    elif rest < 0:
        ts = Fr(vM * d, vM - vA)
        st += [(f'Das Motorrad holt das Auto zum Zeitpunkt $t = {dm(float(ts))}$ ein.' if ts.denominator in (1, 2, 4, 5) else 'Das Motorrad holt das Auto vor dem Ziel ein.', True),
               (f'Wenn der Autofahrer sein Ziel erreicht, ist das Motorrad davon noch ${fr(-rest)}\\,\\text{{km}}$ entfernt.', False),
               ('Das Motorrad erreicht das Ziel nach dem Auto.', False)]
    st += [(f'Die reine Fahrzeit des Motorradfahrers ist um ${dm(float(TA - Fr(D, vM)))}$ Stunden kürzer als jene des Autofahrers.' if (TA - Fr(D, vM)).denominator in (1, 2, 4, 5) else 'Die reine Fahrzeit des Motorradfahrers ist kürzer als jene des Autofahrers.', True),
           ('Die Gesamtfahrzeit des Motorradfahrers ist für diese Strecke größer als jene des Autofahrers.', Fr(D, vM) > TA)]
    st = list(dict.fromkeys(st))
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    if len(tr) >= 2 and len(fa) >= 3:
        V += [dict(D=D, vA=vA, vM=vM, d=d, TA=dm(float(TA)), TM=dm(float(TM)), **x) for x in pick(tr, fa, 5)]
T.write(V)

skip(P + '08', 'dublette', 'am-ahs1-funktionsgleichungen-grapheneigenschaften-zuordnen')
skip(P + '09', 'im-srdp-pool', 'srdp-fa-funktionsgleichung-lineare-funktion-aus-aenderung')

# ---------------------------------------------------------------- 10 Polynomfunktion vom Grad n
T = Alt(P + '10', 'polynomgrad-aus-charakteristischen-punkten-begruenden', 'Polynomfunktion vom Grad n', ['typ 1', 'polynomfunktion', 'grad', 'extremstellen', 'wendestellen'], grade=11, diff=2)
T.gap('a1', 'FA 4.4', 'Von einer Polynomfunktion $f$ sind alle charakteristischen Punkte des Graphen bekannt: Der Graph hat [[o.desc]].\n\nErgänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.\n\nDie Polynomfunktion $f$ ist mindestens vom Grad **(1)**, weil $f$ genau **(2)** hat.',
      'Eine Polynomfunktion vom Grad $n$ hat höchstens $n$ Nullstellen, höchstens $n - 1$ Extremstellen und höchstens $n - 2$ Wendestellen.', 'Die Polynomfunktion $f$ ist mindestens vom Grad [[o.a1g1a]], weil $f$ genau [[o.a1g2a]] hat.')
V = []
WORD = {0: 'keine', 1: 'eine', 2: 'zwei', 3: 'drei', 4: 'vier', 5: 'fünf'}
NOUN = {'N': ('Nullstelle', 'Nullstellen', 0), 'E': ('Extremstelle', 'Extremstellen', 1), 'W': ('Wendestelle', 'Wendestellen', 2)}
CONF = [(1, 0, 1), (0, 1, 2), (1, 1, 2), (2, 1, 2), (1, 2, 3), (2, 2, 3), (3, 2, 3), (1, 0, 3), (2, 1, 4), (0, 1, 4), (2, 3, 4)]
nf = lambda k, key: f'{WORD[k]} {NOUN[key][0] if k == 1 else NOUN[key][1]}'
for nN, nE, nW in CONF:
    lb = {'N': nN, 'E': nE + 1, 'W': nW + 2}
    m = max(lb.values())
    best = [k for k in lb if lb[k] == m]
    if len(best) != 1:
        continue
    key = best[0]
    cnt = {'N': nN, 'E': nE, 'W': nW}
    desc = f'{nf(nN, "N")}, {nf(nE, "E")} und {nf(nW, "W")}'
    others = [k for k in 'NEW' if k != key and cnt[k] > 0]
    g2w = [nf(cnt[k], k) for k in others] + [nf(cnt[key] + 1, key)]
    g1w = [str(x) for x in (m - 1, m + 1, m + 2) if x > 0]
    for _ in range(3):
        a, b = R.sample(g1w, 2)
        c, e = R.sample(g2w, 2) if len(g2w) >= 2 else (g2w[0], nf(max(cnt[key] - 1, 0), key))
        V.append(dict(desc=desc, a1g1a=str(m), a1g1b=a, a1g1c=b, a1g2a=nf(cnt[key], key), a1g2b=c, a1g2c=e))
T.write(V)

# ---------------------------------------------------------------- 11 Bienenbestand
T = Alt(P + '11', 'taeglicher-prozentsatz-aus-gesamtverlust', 'Bienenbestand', ['typ 1', 'exponentialfunktion', 'prozent', 'abnahme', 'wachstumsfaktor'], grade=11, diff=2)
T.mc('a1', 'FA 5.3', '[[o.ctx]] Innerhalb von $[[o.n]]$ [[o.unit]] [[o.res]].\n\nKreuzen Sie den [[o.what]] an.',
     'Bei konstantem Prozentsatz gilt $N(n) = N_0 \\cdot a^n$. Bestimmen Sie den Faktor $a$ pro Zeiteinheit über eine $n$-te Wurzel.', '$a = [[o.root]] \\approx [[o.a]]$, also [[o.a1A]]')
V = []
CT = [('Wegen eines Umweltgifts nimmt der Bienenbestand eines Imkers täglich um einen fixen Prozentsatz ab.', 'Tagen', 'täglichen relativen Bestandsverlust', 'dec', 'hat er einen Bestandsverlust von $[[p]]\\,\\%$ erlitten'),
      ('Die Anzahl der Abonnent/innen eines Kanals wächst wöchentlich um einen fixen Prozentsatz.', 'Wochen', 'wöchentlichen prozentuellen Zuwachs', 'inc', 'ist die Anzahl um $[[p]]\\,\\%$ gestiegen'),
      ('Der Wert einer Maschine nimmt jährlich um einen fixen Prozentsatz ab.', 'Jahren', 'jährlichen relativen Wertverlust', 'dec', 'hat sie $[[p]]\\,\\%$ ihres Wertes verloren'),
      ('Eine Algenfläche auf einem Teich wächst täglich um einen fixen Prozentsatz.', 'Tagen', 'täglichen prozentuellen Zuwachs', 'inc', 'hat sich ihr Flächeninhalt um $[[p]]\\,\\%$ vergrößert')]
for (ctx, unit, what, kind, res), n, p in grid(CT, [14, 10, 7, 20, 5, 12], [50, 30, 25, 60, 40, 80]):
    if kind == 'inc' and p < 30:
        continue
    F = 1 - p / 100 if kind == 'dec' else 1 + p / 100
    a = F ** (1 / n)
    r = abs(a - 1) * 100
    wr = [p / n, abs(F ** n - 1) * 100 if abs(F ** n - 1) < 1 else (p / n) * 1.3, abs(1 - (1 - p / 100) ** (1 / n)) * 100 if kind == 'inc' else abs((1 + p / 100) ** (1 / n) - 1) * 100, a * 100, (1 - F ** (1 / (n - 1))) * 100 if kind == 'dec' else (F ** (1 / (n + 1)) - 1) * 100]
    pc = lambda x: f'${dm(round(x, 2), 2)}\\,\\%$'
    o = four(pc(r), [pc(w) for w in wr if abs(w - r) > 0.02])
    if o:
        V.append(dict(ctx=ctx, n=n, unit=unit, res=res.replace('[[p]]', str(p)), what=what, root=f'\\sqrt[{n}]{{{dm(F)}}}', a=dm(round(a, 4), 4), **o))
T.write(V)

skip(P + '12', 'im-srdp-pool', 'srdp-fa-periodische-funktion-kleinste-periode')

# ---------------------------------------------------------------- 13 Aktienkurs
T = Alt(P + '13', 'aktienkurs-aenderungsmasse-deuten', 'Aktienkurs', ['typ 1', 'änderungsmaße', 'differenzenquotient', 'deutung'], grade=11, diff=2)
T.mc('a1', 'AN 1.3', 'Ab dem Zeitpunkt $t = 0$ wird der Kurs einer Aktie (in Euro) beobachtet. $A(t)$ beschreibt den Kurs der Aktie nach $t$ Tagen.\n\nEs wird folgender Wert berechnet: $[[o.expr]] = [[o.v]]$\n\nKreuzen Sie die zutreffende Aussage über die Entwicklung des Aktienkurses an.',
     'Unterscheiden Sie absolute Änderung, relative Änderung, mittlere Änderungsrate (pro Tag) und momentane Änderungsrate.', '[[o.a1A]]')
V = []
for (t1, t2), v, kind in grid([(0, 10), (0, 5), (5, 20), (10, 30), (0, 4), (2, 12)], [2, 3, Fr(1, 2), -1, 4, Fr(3, 2)], ['mean', 'abs', 'rel', 'inst']):
    L = t2 - t1
    vs = dm(float(v))
    up = 'gestiegen' if v > 0 else 'gefallen'
    av = dm(float(abs(v)))
    pv = dm(float(abs(v) * 100))
    if kind == 'rel' and abs(v) > 1:
        continue
    T_ = {'mean': f'Der Kurs der Aktie ist in den Tagen von $t = {t1}$ bis $t = {t2}$ um durchschnittlich ${av}$ Euro pro Tag {up}.',
          'abs': f'Der Kurs der Aktie ist von $t = {t1}$ bis $t = {t2}$ insgesamt um ${av}$ Euro {up}.',
          'rel': f'Der Kurs der Aktie ist von $t = {t1}$ bis $t = {t2}$ um ${pv}\\,\\%$ {up}.',
          'inst': f'Der Kurs der Aktie ändert sich zum Zeitpunkt $t = {t2}$ momentan mit einer Rate von ${vs}$ Euro pro Tag.',
          'x1': f'Der Kurs der Aktie ist an jedem Tag von $t = {t1}$ bis $t = {t2}$ um genau ${av}$ Euro {up}.',
          'x2': f'Der Kurs der Aktie beträgt zum Zeitpunkt $t = {t2}$ genau ${av}$ Euro.'}
    E_ = {'mean': f'\\frac{{A({t2}) - A({t1})}}{{{L}}}', 'abs': f'A({t2}) - A({t1})', 'rel': f'\\frac{{A({t2}) - A({t1})}}{{A({t1})}}', 'inst': f"A'({t2})"}
    o = four(T_[kind], [T_[k] for k in T_ if k != kind])
    V.append(dict(expr=E_[kind], v=vs, **o))
T.write(V)

# ---------------------------------------------------------------- 14 Ableitungsregeln
T = Alt(P + '14', 'ableitung-aus-linearem-zusammenhang-zweier-funktionen', 'Ableitungsregeln', ['typ 1', 'ableitungsregeln', 'faktorregel', 'summenregel'], grade=11, diff=1)
T.mc('a1', 'AN 2.1', 'Über zwei Polynomfunktionen $f$ und $g$ ist bekannt, dass für alle $x \\in \\mathbb{R}$ gilt:\n\n$g(x) = [[o.g]]$\n\nKreuzen Sie die Aussage an, die jedenfalls für alle $x \\in \\mathbb{R}$ wahr ist.',
     'Konstante Faktoren bleiben beim Ableiten erhalten, additive Konstanten fallen weg; Summen werden gliedweise abgeleitet.', '[[o.a1A]]')
V = []
sg = lambda c: f'+ {c}' if c > 0 else f'- {-c}'
for a, b, form in grid([3, 2, 5, -2, 4, Fr(1, 2), -3], [2, -2, 5, -4, 7, 1], ['c', 'x', 'x2', 'c', 'neg']):
    A = fr(a)
    if form == 'c':
        g = f'{A} \\cdot f(x) {sg(b)}'
        ok = f"$g'(x) = {A} \\cdot f'(x)$"
        wr = [f"$g'(x) = f'(x)$", f"$g'(x) = f'(x) {sg(b)}$", f"$g'(x) = {A} \\cdot f'(x) {sg(b)}$", f"$g'(x) = {A} \\cdot f'(x) {sg(b)} \\cdot x$", f"$g'(x) = {fr(b)} \\cdot f'(x)$"]
    elif form == 'x':
        g = f'{A} \\cdot f(x) {sg(b)} \\cdot x'
        ok = f"$g'(x) = {A} \\cdot f'(x) {sg(b)}$"
        wr = [f"$g'(x) = {A} \\cdot f'(x)$", f"$g'(x) = {A} \\cdot f'(x) {sg(b)} \\cdot x$", f"$g'(x) = f'(x) {sg(b)}$", f"$g'(x) = {fr(a * b)} \\cdot f'(x)$", f"$g'(x) = {A} {sg(b)}$"]
    elif form == 'x2':
        g = f'{A} \\cdot f(x) {sg(b)} \\cdot x^2'
        ok = f"$g'(x) = {A} \\cdot f'(x) {sg(2 * b)} \\cdot x$"
        wr = [f"$g'(x) = {A} \\cdot f'(x) {sg(b)} \\cdot x$", f"$g'(x) = {A} \\cdot f'(x) {sg(b)} \\cdot x^2$", f"$g'(x) = {A} \\cdot f'(x) {sg(2 * b)}$", f"$g'(x) = f'(x) {sg(2 * b)} \\cdot x$", f"$g'(x) = {A} \\cdot f'(x)$"]
    else:
        g = f'{fr(b)} - {A} \\cdot f(x)' if a > 0 else f'{fr(b)} + {fr(-a)} \\cdot f(x)'
        ok = f"$g'(x) = {fr(-a)} \\cdot f'(x)$"
        wr = [f"$g'(x) = {A} \\cdot f'(x)$", f"$g'(x) = {fr(b)} - {A} \\cdot f'(x)$" if a > 0 else f"$g'(x) = {fr(b)} + {fr(-a)} \\cdot f'(x)$", f"$g'(x) = -f'(x)$", f"$g'(x) = {fr(b - a)} \\cdot f'(x)$", f"$g'(x) = {fr(b)} \\cdot f'(x)$"]
    o = four(ok, wr)
    if o:
        V.append(dict(g=g, **o))
T.write(V)

# ---------------------------------------------------------------- 15 Ableitungsfunktionen erkennen
T = Alt(P + '15', 'funktion-erste-und-zweite-ableitung-erkennen', 'Graphen von Ableitungsfunktionen', ['typ 1', 'ableitung', 'zweite ableitung', 'ableitungsregeln'], grade=11, diff=2)
T.mc('a1', 'AN 3.1', 'In jeder der nachstehenden Zeilen sind drei Funktionen $f$, $g$ und $h$ angegeben. In genau einer Zeile ist $g$ die erste Ableitung von $f$ und $h$ die zweite Ableitung von $f$.\n\nKreuzen Sie diese Zeile an.',
     'Leiten Sie $f$ ab und vergleichen Sie mit $g$; leiten Sie dann $g$ ab und vergleichen Sie mit $h$.', '[[o.a1A]]')
FAM = [('x^3 - 3 \\cdot x', '3 \\cdot x^2 - 3', '6 \\cdot x', '6', '3 \\cdot x^2 - 3 \\cdot x'),
       ('x^4 - 2 \\cdot x^2', '4 \\cdot x^3 - 4 \\cdot x', '12 \\cdot x^2 - 4', '24 \\cdot x', '4 \\cdot x^3 - 2 \\cdot x'),
       ('\\sin(x)', '\\cos(x)', '-\\sin(x)', '-\\cos(x)', '-\\cos(x)'),
       ('\\mathrm{e}^{2 \\cdot x}', '2 \\cdot \\mathrm{e}^{2 \\cdot x}', '4 \\cdot \\mathrm{e}^{2 \\cdot x}', '8 \\cdot \\mathrm{e}^{2 \\cdot x}', '\\mathrm{e}^{2 \\cdot x}'),
       ('2 \\cdot x^3 + x^2', '6 \\cdot x^2 + 2 \\cdot x', '12 \\cdot x + 2', '12', '6 \\cdot x^2 + x'),
       ('\\cos(2 \\cdot x)', '-2 \\cdot \\sin(2 \\cdot x)', '-4 \\cdot \\cos(2 \\cdot x)', '8 \\cdot \\sin(2 \\cdot x)', '2 \\cdot \\sin(2 \\cdot x)'),
       ('x^3 + 6 \\cdot x^2', '3 \\cdot x^2 + 12 \\cdot x', '6 \\cdot x + 12', '6', '3 \\cdot x^2 + 6 \\cdot x'),
       ('x^5 - x', '5 \\cdot x^4 - 1', '20 \\cdot x^3', '60 \\cdot x^2', '5 \\cdot x^4 - x'),
       ('-x^2 + 4 \\cdot x', '-2 \\cdot x + 4', '-2', '0', '-x + 4'),
       ('\\mathrm{e}^{-x}', '-\\mathrm{e}^{-x}', '\\mathrm{e}^{-x}', '-\\mathrm{e}^{-x}', '\\mathrm{e}^{-x} \\cdot (-x)')]
V = []
row = lambda f, g, h: f'$f(x) = {f}$, $g(x) = {g}$, $h(x) = {h}$'
for f0, f1, f2, f3, w in FAM:
    wr = [row(f0, f2, f1), row(f0, f1, f3), row(f0, w, f2), row(f1, f0, f2), row(f2, f1, f0), row(f0, w, '0' if 'x' not in w else f3)]
    for _ in range(3):
        V.append(dict(**four(row(f0, f1, f2), wr)))
T.write(V)

# ---------------------------------------------------------------- 16 Differenzierbare Funktion
T = Alt(P + '16', 'maximale-tangentensteigung-ableitungsaussagen', 'Differenzierbare Funktion', ['typ 1', 'ableitung', 'wendestelle', 'zweite ableitung', 'polynomfunktion'], grade=11, diff=3)
T.mc2('a1', 'AN 3.3', 'Von einer Polynomfunktion $f$ dritten Grades ist bekannt, dass die Tangentensteigung an der Stelle $x = [[o.x0]]$ [[o.mm]] ist.\n\nKreuzen Sie die beiden für die Funktion $f$ zutreffenden Aussagen an.',
      'Die Tangentensteigung ist $f\'(x)$. Wo $f\'$ ein Extremum hat, gilt $f\'\'(x) = 0$. Bei einer Polynomfunktion dritten Grades ist $f\'\'$ linear.', SOL2)
V = []
for x0, mm in grid([6, 2, -1, 4, 0, 3, -3, 5], ['maximal', 'minimal']):
    s = -1 if mm == 'maximal' else 1  # Vorzeichen von f''' (f'' = s*(x - x0))
    f2 = lambda x: s * (x - x0)
    f1 = lambda x: s * (x - x0) ** 2 / 2  # bis auf additive Konstante
    st = [(f"$f''({x0}) = 0$", True), (f"$f'({x0}) = 0$", False)]
    for _ in range(6):
        k = R.choice([1, 2, 3, 4, 5])
        a, b = x0 + R.choice([-4, -2, -1, 1, 2, 4]), x0 + R.choice([-5, -3, 1, 3, 5])
        if a == b:
            continue
        lo, hi = min(a, b), max(a, b)
        xr = x0 + k
        cmp = R.choice(['<', '>'])
        st.append((f"$f''({xr}) {cmp} 0$", (f2(xr) < 0) == (cmp == '<')))
        st.append((f"$f''({lo}) {cmp} f''({hi})$", (f2(lo) < f2(hi)) == (cmp == '<')))
        if f1(lo) != f1(hi):
            st.append((f"$f'({lo}) {cmp} f'({hi})$", (f1(lo) < f1(hi)) == (cmp == '<')))
    st = list(dict.fromkeys(st))
    tr = [x for x, t in st if t]; fa = [x for x, t in st if not t]
    if len(tr) >= 2 and len(fa) >= 3:
        V += [dict(x0=x0, mm=mm, **x) for x in pick(tr, fa, 3)]
T.write(V)

skip(P + '17', 'im-srdp-pool', 'srdp-an-integral-linearitaet')

# ---------------------------------------------------------------- 18 Halbierung einer Fläche
T = Alt(P + '18', 'flaeche-unter-potenzfunktion-halbieren-stelle-b', 'Halbierung einer Fläche', ['typ 1', 'integral', 'flächeninhalt', 'gleichung'], grade=12, diff=3)
T.mc('a1', 'AN 4.3', 'Gegeben ist die reelle Funktion $f$ mit $f(x) = [[o.f]]$.\n\nDie Fläche zwischen der $x$-Achse und dem Graphen von $f$ im Intervall $\\lbrack [[o.a]]; [[o.c]] \\rbrack$ wird durch die Gerade $x = b$ in zwei gleich große Flächen $A_1$ (links) und $A_2$ (rechts) geteilt.\n\nKreuzen Sie den gerundeten Wert von $b$ an.',
     'Setzen Sie $\\int_{[[o.a]]}^{b} f(x)\\,\\mathrm{d}x = \\int_{b}^{[[o.c]]} f(x)\\,\\mathrm{d}x$ an und lösen Sie nach $b$.', '[[o.a1A]]')
V = []
for n, (a, c), k in grid([2, 3, 1], [(2, 4), (1, 3), (0, 2), (1, 4), (2, 5), (0, 3), (3, 5)], [1, 2, 3]):
    if n == 1 and k > 1:
        continue
    Fp = lambda x: x ** (n + 1) / (n + 1)
    tgt = (Fp(a) + Fp(c)) / 2
    b = (tgt * (n + 1)) ** (1 / (n + 1))
    fs = {1: 'x', 2: 'x^2', 3: 'x^3'}[n]
    f = fs if k == 1 else f'{k} \\cdot {fs}'
    wr = [(a + c) / 2, ((a ** n + c ** n) / 2) ** (1 / n) if n > 1 else math.sqrt((a * a + c * c) / 2) + 0.1, (tgt) ** (1 / (n + 1)), ((a ** (n + 1) + c ** (n + 1))) ** (1 / (n + 1)) / 1.5, b + 0.25]
    g = lambda x: f'$b \\approx {dm(round(x, 2), 2)}$'
    o = four(g(b), [g(w) for w in wr if a < w < c and abs(w - b) > 0.02])
    if o:
        V.append(dict(f=f, a=a, c=c, **o))
T.write(V)

skip(P + '19', 'grafikgebunden', 'Anzahl der Jugendlichen aus zwei abgebildeten Datenreihen (Statistik Austria) ablesen')
skip(P + '20', 'dublette', 'am-ahs1-wahrscheinlichkeit-aus-relativer-haeufigkeit-schaetzen')

# ---------------------------------------------------------------- 21 Einlasskontrolle
T = Alt(P + '21', 'unabhaengige-kontrollen-entdeckungswahrscheinlichkeit', 'Einlasskontrolle', ['typ 1', 'wahrscheinlichkeit', 'unabhängigkeit', 'gegenereignis'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', 'Beim Einlass zu einer Veranstaltung führt eine Person $P$ einen unerlaubten Gegenstand mit sich. Bei einer Sicherheitskontrolle wird ein unerlaubter Gegenstand mit einer Wahrscheinlichkeit von $[[o.p]]$ entdeckt. Jede Person muss $[[o.n]]$ voneinander unabhängige derartige Kontrollen durchlaufen.\n\nKreuzen Sie die Wahrscheinlichkeit an, dass [[o.ev]].',
     'Betrachten Sie das Gegenereignis bzw. die einzelnen Pfade im Baumdiagramm; die Kontrollen sind unabhängig, die Wahrscheinlichkeiten werden multipliziert.', '[[o.a1A]]')
V = []
for p, n, ev in grid([0.9, 0.8, 0.85, 0.7, 0.95, 0.6], [2, 3], ['min1', 'none', 'all', 'exact1']):
    q = 1 - p
    val = {'min1': 1 - q ** n, 'none': q ** n, 'all': p ** n, 'exact1': n * p * q ** (n - 1)}
    txt = {'min1': 'der unerlaubte Gegenstand bei der Person $P$ im Zuge dieser Kontrollen entdeckt wird',
           'none': 'der unerlaubte Gegenstand bei keiner der Kontrollen entdeckt wird',
           'all': 'der unerlaubte Gegenstand bei jeder der Kontrollen entdeckt wird',
           'exact1': 'der unerlaubte Gegenstand bei genau einer der Kontrollen entdeckt wird'}
    wr = list(val.values()) + [p * q, n * p if n * p < 1 else 1 - n * q, p ** n * q, q * n]
    g = lambda x: f'${dm(round(x, 4))}$'
    o = four(g(val[ev]), [g(w) for w in wr if 0 < w < 1 and abs(w - val[ev]) > 1e-6])
    if o:
        V.append(dict(p=dm(p), n=n, ev=txt[ev], **o))
T.write(V)

# ---------------------------------------------------------------- 22 Zufallsvariable
T = Alt(P + '22', 'wuerfel-symbole-wahrscheinlichkeitsverteilung', 'Zufallsvariable', ['typ 1', 'zufallsvariable', 'wahrscheinlichkeitsverteilung', 'würfel'], grade=11, diff=1)
T.mc('a1', 'WS 3.1', 'Auf den sechs Seitenflächen eines fairen Spielwürfels sind jeweils drei Symbole dargestellt. Die Anzahl der Sterne auf den sechs Seitenflächen beträgt der Reihe nach $[[o.faces]]$.\n\nBei einem Zufallsversuch wird der Würfel einmal geworfen. Die Zufallsvariable $X$ beschreibt die Anzahl der Sterne auf der nach oben zeigenden Seitenfläche.\n\nKreuzen Sie die [[o.ask]] an.',
     'Zählen Sie, auf wie vielen der sechs gleich wahrscheinlichen Seitenflächen jeweils $0$, $1$, $2$ bzw. $3$ Sterne zu sehen sind.', '[[o.a1A]]')
V = []
seen = set()
for _ in range(400):
    faces = sorted(R.choice([0, 1, 2, 3]) for _ in range(6))
    vals = sorted(set(faces))
    if len(vals) < 2 or tuple(faces) in seen:
        continue
    seen.add(tuple(faces))
    R.shuffle(faces)
    cnt = {v: faces.count(v) for v in vals}
    dist = lambda d: ', '.join(f'$P(X = {v}) = {fr(d[v])}$' for v in sorted(d))
    ok = {v: Fr(cnt[v], 6) for v in vals}
    S = sum(faces)
    kind = R.choice(['dist', 'dist', 'E'])
    if kind == 'dist':
        wr = [{v: Fr(1, len(vals)) for v in vals}, {v: Fr(cnt[v], 6 + 1) for v in vals}, {v: Fr(v * cnt[v], S) for v in vals} if S else {}, {v: Fr(cnt[v], 3) if cnt[v] < 3 else Fr(cnt[v] - 1, 6) for v in vals}, {v: Fr(cnt[vals[(i + 1) % len(vals)]], 6) for i, v in enumerate(vals)}]
        o = four(dist(ok), [dist(d) for d in wr if d and d != ok])
        ask = 'Wahrscheinlichkeitsverteilung von $X$'
    else:
        E = Fr(S, 6)
        g = lambda x: f'$E(X) = {fr(x)}$'
        o = four(g(E), [g(x) for x in (Fr(sum(vals), len(vals)), Fr(S, 3), Fr(max(vals), 2), E + Fr(1, 2), Fr(S, 18), E + Fr(1, 6))])
        ask = 'Erwartungswert von $X$'
    if o:
        V.append(dict(faces='; '.join(map(str, faces)), ask=ask, **o))
    if len(V) >= 40:
        break
T.write(V)

skip(P + '23', 'im-srdp-pool', 'srdp-ws-parameter-n-aus-sigma')
skip(P + '24', 'dublette', 'am-ahs1-konfidenzintervall-95-prozent-aus-stichprobe')
