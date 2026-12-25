"""Altmatura AHS, 2. Nebentermin 2022 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2
from t1lib import frac, col, poly

seed(22031)
P = 'ahs-2022-PT3-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))
nm = lambda x: int(x) if Fr(x).denominator == 1 else float(x)

# ---------------------------------------------------------------- 01 Summe und Produkt zweier Zahlen
T = Alt(P + '01', 'summe-gleich-produkt-vorzeichen-begruendung', 'Summe und Produkt zweier Zahlen', ['typ 1', 'zahlenmengen', 'vorzeichen', 'begruendung'], grade=9, diff=2)
T.mc('a1', 'AG 1.1', 'Für zwei Zahlen $[[o.a]]$ und $[[o.b]]$ mit $[[o.a]], [[o.b]] \\in \\mathbb{R}$ gilt: $[[o.eq]]$\n\nUnter dieser Voraussetzung ist es nicht möglich, dass [[o.was]].\n\nKreuzen Sie die zutreffende Begründung an.',
     'Überlegen Sie, welches Vorzeichen die linke und die rechte Seite der Gleichung im angegebenen Fall hätten.', '[[o.a1A]]')
V = []
for (a, b), kind in grid([('a', 'b'), ('x', 'y'), ('u', 'v'), ('p', 'q'), ('m', 'n'), ('r', 's')], range(4)):
    S, Pr, D = f'{a} + {b}', f'{a} \\cdot {b}', f'{a} - {b}'
    if kind == 0:
        eq, was = f'{S} = {Pr}', f'sowohl ${a}$ als auch ${b}$ negativ sind'
        ok = f'Wären ${a}$ und ${b}$ beide negativ, so wäre ${S}$ negativ, ${Pr}$ aber positiv.'
        w = [f'Wären ${a}$ und ${b}$ beide negativ, so wäre ${S}$ positiv, ${Pr}$ aber negativ.', f'Die Gleichung ist nur für ${a} = {b} = 0$ erfüllt.', f'Wären ${a}$ und ${b}$ beide negativ, so wären ${S}$ und ${Pr}$ beide negativ.']
    elif kind == 1:
        eq, was = f'{S} = -{Pr}', f'sowohl ${a}$ als auch ${b}$ positiv sind'
        ok = f'Wären ${a}$ und ${b}$ beide positiv, so wäre ${S}$ positiv, $-{Pr}$ aber negativ.'
        w = [f'Wären ${a}$ und ${b}$ beide positiv, so wäre ${S}$ negativ, $-{Pr}$ aber positiv.', f'Die Gleichung ist nur für ${a} = {b} = 0$ erfüllt.', f'Wären ${a}$ und ${b}$ beide positiv, so wären ${S}$ und $-{Pr}$ beide positiv.']
    elif kind == 2:
        eq, was = f'{D} = {Pr}', f'${a}$ positiv und ${b}$ negativ ist'
        ok = f'Wäre ${a}$ positiv und ${b}$ negativ, so wäre ${D}$ positiv, ${Pr}$ aber negativ.'
        w = [f'Wäre ${a}$ positiv und ${b}$ negativ, so wäre ${D}$ negativ, ${Pr}$ aber positiv.', f'Die Gleichung ist nur für ${a} = {b}$ erfüllt.', f'Wäre ${a}$ positiv und ${b}$ negativ, so wären ${D}$ und ${Pr}$ beide negativ.']
    else:
        eq, was = f'{a}^2 + {b}^2 = {Pr}', f'${a}$ und ${b}$ verschiedene Vorzeichen haben'
        ok = f'Bei verschiedenen Vorzeichen wäre ${Pr}$ negativ, ${a}^2 + {b}^2$ aber nicht negativ.'
        w = [f'Bei verschiedenen Vorzeichen wäre ${Pr}$ positiv, ${a}^2 + {b}^2$ aber negativ.', f'Die Gleichung ist für alle ${a} = {b}$ erfüllt.', f'Bei verschiedenen Vorzeichen wären ${Pr}$ und ${a}^2 + {b}^2$ beide negativ.']
    V.append(dict(a=a, b=b, eq=eq, was=was, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2]))
T.write(V)

# ---------------------------------------------------------------- 02 Reines Wasser
T = Alt(P + '02', 'molekuelanzahl-gleitkommadarstellung', 'Reines Wasser', ['typ 1', 'zehnerpotenzen', 'gleitkommadarstellung', 'einheiten'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', '[[o.stoff]] besteht ausschließlich aus [[o.mol]]. Modellhaft wird angenommen, dass ein solches Molekül eine Masse von $[[o.m]]$ g hat.\n\nKreuzen Sie die Anzahl der Moleküle in [[o.M]] [[o.stoff2]] an.',
     'Rechnen Sie die Gesamtmasse in Gramm um und dividieren Sie durch die Masse eines Moleküls.', '$[[o.calc]]$, also [[o.a1A]]')
V = []
SUB = [('Reines Wasser', 'Wassermolekülen', 'reinem Wasser', 3), ('Reiner Sauerstoff', 'Sauerstoffmolekülen', 'reinem Sauerstoff', 5), ('Reines Kohlendioxid', 'Kohlendioxidmolekülen', 'reinem Kohlendioxid', 7),
       ('Reiner Stickstoff', 'Stickstoffmolekülen', 'reinem Stickstoff', 4)]
for (st, mo, st2, c), (Mt, Mg), e in grid(SUB, [('3 kg', 3000), ('6 kg', 6000), ('1,5 kg', 1500), ('600 g', 600), ('12 kg', 12000), ('900 g', 900)], [23, 22]):
    N = Fr(Mg) / (c * Fr(10) ** -e)
    k = math.floor(math.log10(float(N)))
    mant = N / Fr(10) ** k
    if Fr(mant * 100).denominator != 1:
        continue
    g = lambda mm, kk: f'${num(mm)} \\cdot 10^{{{kk}}}$' if mm != 1 else f'$10^{{{kk}}}$'
    ops = [g(mant, k), g(mant, k - 3), g(mant, -k), g(mant, k + e - 20) if k + e - 20 not in (k, k - 3, -k) else g(mant, k + 1)]
    if len(set(ops)) < 4:
        continue
    V.append(dict(stoff=st, mol=mo, stoff2=st2, m=f'{c} \\cdot 10^{{-{e}}}', M=Mt, calc=f'\\frac{{{Mg}}}{{{c} \\cdot 10^{{-{e}}}}}', a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 03 Vermietung
T = Alt(P + '03', 'vermietung-gewinnvektor', 'Vermietung', ['typ 1', 'vektor', 'kontext', 'prozent'], grade=10, diff=2)
T.mc('a1', 'AG 3.1', '[[o.name]] vermietet vier Wohnungen. Für ein bestimmtes Jahr gilt (in €):\n\n| | Bruttomiete | Betriebskosten |\n|---|---|---|\n[[o.tab]]\n\n'
     'Die Spalten der Tabelle werden als Vektoren $B$ (Bruttomieten) und $K$ (Betriebskosten) angeschrieben. Die Bruttomieten sind die Summe aus Nettomieten und Betriebskosten. Der Gewinn (nach Abzug der Steuern) beträgt [[o.p]] % der Nettomieten.\n\n'
     'Kreuzen Sie den Vektor $G$ an, dessen Komponenten die Gewinne aus der Vermietung der vier Wohnungen sind.', 'Nettomieten: $B - K$. Davon [[o.p]] %.', '$G = [[o.f]] \\cdot (B - K)$, also [[o.a1A]]')
V = []
for name, p, shift in grid(['Alexander', 'Petra', 'Ömer', 'Lina'], [60, 70, 55, 65, 75], range(4)):
    Bs = [4800 + 300 * shift, 5500, 6000 + 200 * shift, 7000]
    Ks = [1200, 1400 + 100 * shift, 1800, 1900 - 100 * shift]
    f = Fr(p, 100)
    vec = lambda xs: '$G = ' + col(*[nm(x) for x in xs]) + '$'
    ops = [vec([f * (b - k) for b, k in zip(Bs, Ks)]), vec([f * b - k for b, k in zip(Bs, Ks)]), vec([(1 - f) * (b - k) for b, k in zip(Bs, Ks)]), vec([f * (b + k) for b, k in zip(Bs, Ks)])]
    if len(set(ops)) < 4:
        continue
    tab = '\n'.join(f'| Wohnung {i} | {b} | {k} |' for i, (b, k) in enumerate(zip(Bs, Ks), 1))
    V.append(dict(name=name, p=p, f=num(f), tab=tab, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 04 im SRDP-Pool
skip(P + '04', 'im-srdp-pool', 'srdp-ag-teilungspunkt-rechteckseite-parameter')

# ---------------------------------------------------------------- 05 Zwei Geraden im Raum
T = Alt(P + '05', 'lagebeziehung-geraden-bedingungen', 'Zwei Geraden im Raum', ['typ 1', 'gerade', 'lagebeziehung', 'raum'], grade=10, diff=3)
T.gap('a1', 'AG 3.4', 'Gegeben sind zwei Geraden $g$ und $h$ in $\\mathbb{R}^3$:\n\n- $g\\colon X = [[o.A]] + t \\cdot \\vec{[[o.a]]}$ mit $t \\in \\mathbb{R}$\n- $h\\colon X = [[o.B]] + s \\cdot \\vec{[[o.b]]}$ mit $s \\in \\mathbb{R}$\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Falls **(1)** gilt, sind die Geraden $g$ und $h$ auf jeden Fall **(2)**.',
      'Prüfen Sie für jede Bedingung, ob die Richtungsvektoren parallel sind und ob die Geraden einen gemeinsamen Punkt haben.', 'Falls [[o.a1g1a]] gilt, sind $g$ und $h$ auf jeden Fall [[o.a1g2a]].')
V = []
for (A, B, a, b), kind in grid([('A', 'B', 'a', 'b'), ('P', 'Q', 'u', 'v'), ('P', 'R', 'p', 'r'), ('C', 'D', 'c', 'd'), ('A', 'C', 'g', 'h'), ('S', 'T', 's', 't')], range(4)):
    va, vb = f'\\vec{{{a}}}', f'\\vec{{{b}}}'
    par = f'{va} = k \\cdot {vb}$ mit $k \\in \\mathbb{{R}} \\setminus \\{{0\\}}'
    if kind == 0:
        g1 = [f'${B} \\in g$ und ${va} \\cdot {vb} = 0$', f'${A} \\notin h$ und ${va} = {vb}$', f'${par}$ und ${B} \\notin g$']
        g2 = ['schneidend', 'identisch', 'windschief']
    elif kind == 1:
        g1 = [f'${par}$ und ${B} \\in g$', f'${va} \\cdot {vb} = 0$ und ${B} \\notin g$', f'${A} \\in h$ und ${B} \\in g$']
        g2 = ['identisch', 'windschief', 'schneidend']
    elif kind == 2:
        g1 = [f'${par}$ und ${B} \\notin g$', f'${A} \\in h$ und ${B} \\in g$', f'${va} \\cdot {vb} = 0$']
        g2 = ['parallel, aber nicht identisch', 'identisch', 'schneidend']
    else:
        g1 = [f'${A} \\in h$ und ${va}$ ist kein Vielfaches von ${vb}$', f'${A} \\notin h$ und ${B} \\notin g$', f'${va} = {vb}$']
        g2 = ['schneidend', 'windschief', 'identisch']
    V.append(dict(A=A, B=B, a=a, b=b, a1g1a=g1[0], a1g1b=g1[1], a1g1c=g1[2], a1g2a=g2[0], a1g2b=g2[1], a1g2c=g2[2]))
T.write(V)

# ---------------------------------------------------------------- 06 im SRDP-Pool
skip(P + '06', 'im-srdp-pool', 'srdp-ag-viereck-winkelfunktion-trapez')

# ---------------------------------------------------------------- 07 Behälter
T = Alt(P + '07', 'behaelter-volumen-indirekt-proportional', 'Behälter', ['typ 1', 'indirekte-proportionalitaet', 'volumen', 'funktionswert'], grade=10, diff=2)
T.mc('a1', 'FA 1.4', 'Es werden zylindrische Behälter produziert, die alle das gleiche Volumen $V_0$ haben. Die Funktion $h$ beschreibt die Höhe eines solchen Behälters in Abhängigkeit vom Inhalt $G$ seiner Grundfläche ($G$ in cm², $h(G)$ in cm). '
     'Der Graph von $h$ verläuft durch den Punkt $([[o.G]] \\mid [[o.h]])$.\n\nKreuzen Sie den zutreffenden Wert von $V_0$ an.', 'Für einen Zylinder gilt $V = G \\cdot h$.', '$V_0 = [[o.G]] \\cdot [[o.h]] = [[o.V]]$ cm³, also [[o.a1A]]')
V = []
for G, h in grid([20, 10, 25, 40, 15, 50, 30], [Fr(25, 2), 20, 8, 5, 15, 12, 6]):
    Vv = G * h
    ops = [Vv, G + h, Fr(G, h) if G > h else Fr(h, G), Vv / 2]
    if len({round(float(x), 2) for x in ops}) < 4 or Fr(ops[2] * 100).denominator != 1:
        continue
    V.append(dict(G=G, h=num(h), V=num(Vv), a1A=f'$V_0 = {num(ops[0])}$ cm³', a1B=f'$V_0 = {num(ops[1])}$ cm³', a1C=f'$V_0 = {num(ops[2])}$ cm³', a1D=f'$V_0 = {num(ops[3])}$ cm³'))
T.write(V)

# ---------------------------------------------------------------- 08 im SRDP-Pool
skip(P + '08', 'im-srdp-pool', 'srdp-an-funktionseigenschaften-aus-ableitungsgraph')

# ---------------------------------------------------------------- 09 Fallender Ball
T = Alt(P + '09', 'fallender-ball-zeitpunkt-hoehe', 'Fallender Ball', ['typ 1', 'quadratische-funktion', 'gleichung', 'kontext'], grade=10, diff=2)
T.mc('a1', 'FA 3.2', 'Ein Ball fällt von einer Aussichtsplattform. Die Funktion $h$ beschreibt modellhaft die Höhe des fallenden Balles über dem Boden in Abhängigkeit von der Zeit $t$: $h(t) = [[o.H]] - 4{,}9 \\cdot t^2$ ($t$ in s, $h(t)$ in m).\n\n'
     'Kreuzen Sie denjenigen Zeitpunkt an, zu dem sich der Ball $[[o.y]]$ m über dem Boden befindet.', 'Lösen Sie die Gleichung $h(t) = [[o.y]]$ nach $t$ (mit $t \\geq 0$).', '$t = \\sqrt{\\frac{[[o.H]] - [[o.y]]}{4{,}9}} \\approx [[o.t]]$ s, also [[o.a1A]]')
V = []
for H, y in grid([30, 45, 20, 60, 25, 80, 50], [4, 10, 5, 2, 15, 12]):
    if y >= H:
        continue
    t = math.sqrt((H - y) / 4.9)
    w1 = math.sqrt(H / 4.9)
    w2 = (H - y) / 4.9
    w3 = math.sqrt(y / 4.9)
    ops = [round(x, 2) for x in (t, w1, w2, w3)]
    if len(set(ops)) < 4:
        continue
    V.append(dict(H=H, y=y, t=dm(ops[0]), a1A=f'$t \\approx {dm(ops[0])}$ s', a1B=f'$t \\approx {dm(ops[1])}$ s', a1C=f'$t \\approx {dm(ops[2])}$ s', a1D=f'$t \\approx {dm(ops[3])}$ s'))
T.write(V)

# ---------------------------------------------------------------- 10 Kosten eines Betriebs
T = Alt(P + '10', 'kostenfunktion-menge-bei-kostenzuwachs', 'Kosten eines Betriebs', ['typ 1', 'kostenfunktion', 'polynomfunktion', 'fixkosten'], grade=11, diff=3)
T.mc('a1', 'FA 4.3', 'Die Funktion $K$ mit $K(x) = [[o.K]]$ gibt die Gesamtkosten in Euro an, die für einen Betrieb bei der Erzeugung von $x$ Tonnen eines bestimmten Produkts entstehen.\n\n'
     'Kreuzen Sie diejenige Produktionsmenge an, bei der die Gesamtkosten um € [[o.Dt]] höher als die Fixkosten sind.', 'Die Fixkosten sind $K(0) = [[o.F]]$. Lösen Sie $K(x) = [[o.F]] + [[o.D]]$.', '$K([[o.x0]]) - K(0) = [[o.D]]$, also [[o.a1A]]')
V = []
for (a, b, c), F, x0 in grid([(100, -1800, 11200), (50, -900, 6000), (20, -480, 4000), (10, -300, 3500), (100, -2400, 20000)], [20000, 15000, 30000, 12000], [12, 10, 8, 15, 6]):
    Kf = lambda x: a * x ** 3 + b * x ** 2 + c * x
    if any(3 * a * x * x + 2 * b * x + c <= 0 for x in range(0, 30)):
        continue
    D = Kf(x0)
    # Fehlvorstellung: Fixkosten nicht berücksichtigt → K(x) = D
    lo, hi = 0, 100
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if a * mid ** 3 + b * mid ** 2 + c * mid + F < D else (lo, mid)
    w1 = round(lo, 2)
    w2 = round(D / c, 2)
    ops = [x0, w1, w2, x0 + 2]
    if len({round(float(x), 1) for x in ops}) < 4 or w1 <= 0:
        continue
    t = lambda x: f'$x \\approx {dm(x)}$ t' if isinstance(x, float) and x != int(x) else f'$x = {int(x)}$ t'
    V.append(dict(K=poly([a, b, c, F]), F=F, D=D, Dt=f'{D:,}'.replace(',', '.'), x0=x0, a1A=t(x0), a1B=t(w1), a1C=t(w2), a1D=t(x0 + 2)))
T.write(V)

# ---------------------------------------------------------------- 11–15 im SRDP-Pool
skip(P + '11', 'im-srdp-pool', 'srdp-fa-baumhoehe-anfangswert')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-graph-einer-sinusfunktion-parameter-aus-punkten')
skip(P + '13', 'im-srdp-pool', 'srdp-an-bevoelkerung-relative-aenderung')
skip(P + '14', 'im-srdp-pool', 'srdp-an-treibstoffverbrauch-term')
skip(P + '15', 'im-srdp-pool', 'srdp-an-ableitungsregeln-aussagen')

# ---------------------------------------------------------------- 16 Überholvorgang
T = Alt(P + '16', 'ueberholvorgang-geschwindigkeit-aus-beschleunigung', 'Überholvorgang', ['typ 1', 'stammfunktion', 'beschleunigung', 'geschwindigkeit'], grade=12, diff=2)
T.mc('a1', 'AN 3.1', 'Die Beschleunigung eines bestimmten Fahrzeugs während eines Überholvorgangs wird durch die Funktion $a$ mit $a(t) = [[o.a]]$ mit $0 \\leq t \\leq [[o.D]]$ beschrieben ($t$ in s, $a(t)$ in m/s²). '
     'Die Funktion $v$ ordnet jeder Zeit $t$ die Geschwindigkeit des Fahrzeugs (in m/s) zu. Zu Beginn des Überholvorgangs gilt $v(0) = [[o.v0]]$ m/s.\n\nKreuzen Sie die zutreffende Funktionsgleichung von $v$ an.',
     '$v$ ist diejenige Stammfunktion von $a$, für die $v(0) = [[o.v0]]$ gilt.', '[[o.a1A]]')
V = []
for (p, q), v0, D in grid([(-1, 3), (-2, 6), (-1, 2), (-4, 12), (-1, 4), (-2, 3)], [20, 25, 15, 30, 18], [3, 2, 4]):
    D = min(D, int(-q / p))
    if D < 2:
        continue
    vs = lambda cs: '$v(t) = ' + poly([nm(x) for x in cs], 't') + '$'
    ops = [vs([Fr(p, 4), Fr(q, 3), 0, 0, v0]), vs([3 * p, 2 * q, v0]), vs([Fr(p, 4), Fr(q, 3), 0, 0, 0]), vs([Fr(p, 4), Fr(q, 3), 0, v0, 0])]
    if len(set(ops)) < 4 or any(Fr(x * 1000).denominator != 1 for x in (Fr(p, 4), Fr(q, 3))):
        continue
    V.append(dict(a=poly([p, q, 0, 0], 't'), D=D, v0=v0, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 17–24 im SRDP-Pool
skip(P + '17', 'im-srdp-pool', 'srdp-an-zweite-ableitung-gerade-aussagen')
skip(P + '18', 'im-srdp-pool', 'srdp-an-bestimmte-integrale-flaechen')
skip(P + '19', 'im-srdp-pool', 'srdp-ws-kursbesuche-fehlender-wert')
skip(P + '20', 'im-srdp-pool', 'srdp-ws-erfolg-und-misserfolg')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-muenzwurf-bis-zum-zweiten-mal')
skip(P + '22', 'im-srdp-pool', 'srdp-ws-binomialkoeffizient-anzahlen')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-wahrscheinlichkeitsverteilung-erwartungswert-aus-graph')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-gluecksrad-erwartungswert-preise')
