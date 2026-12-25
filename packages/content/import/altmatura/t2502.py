"""Altmatura AHS, 1. Nebentermin 2025 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Koordinaten als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, roots, r0, r1, r2, r3, r4
from t1lib import frac, col, poly

seed(25021)
P = 'ahs-2025-PT2-1-'

# ---------------------------------------------------------------- 01 Definitionsmengen von Termen
T = Alt(P + '01', 'definitionsmengen-wurzel-bruchterme', 'Definitionsmengen von Termen', ['typ 1', 'definitionsmenge', 'wurzel', 'bruchterm'], grade=9, diff=2)
T.match('a1', 'AG 1.2', 'Gegeben sind vier Terme über der Grundmenge $\\mathbb{R}$.\n\nOrdnen Sie diesen vier Termen jeweils die größtmögliche Definitionsmenge aus A bis F zu.',
        'Unter einer Wurzel darf nichts Negatives stehen, durch 0 darf nicht dividiert werden.', '[[o.sol]]')
V = []
for c, pick, sh in grid([1, 2, 3, 4, 5], list(itertools.combinations(range(6), 4)), [0, 1], n=300):
    TERMS = [(f'$\\sqrt{{x - {c}}}$', f'$\\lbrack {c}; \\infty)$'), (f'$\\frac{{\\sqrt{{x}}}}{{1}} - {c}$' if False else f'$\\sqrt{{x}} - {c}$', '$\\lbrack 0; \\infty)$'),
             (f'$\\frac{{x}}{{x - {c}}}$', f'$\\mathbb{{R}} \\setminus \\{{{c}\\}}$'), (f'$\\frac{{x - {c}}}{{x}}$', '$\\mathbb{R} \\setminus \\{0\\}$'),
             (f'$\\frac{{x}}{{-x - {c}}}$', f'$\\mathbb{{R}} \\setminus \\{{-{c}\\}}$'), (f'$\\sqrt{{x + {c}}}$', f'$\\lbrack -{c}; \\infty)$')]
    if sh:
        TERMS[1] = (f'$\\frac{{1}}{{\\sqrt{{x}}}}$', '$(0; \\infty)$')
    rest = [i for i in range(6) if i not in pick]
    v = dict(sol='; '.join(f'{TERMS[i][0]}: {TERMS[i][1]}' for i in pick))
    for j, i in enumerate(pick):
        v[f'a1l{j + 1}'], v[f'a1r{j + 1}'] = TERMS[i]
    v['a1r5'], v['a1r6'] = TERMS[rest[0]][1], TERMS[rest[1]][1]
    V.append(v)
T.write(V)

# ---------------------------------------------------------------- 02 Preisreduktion
T = Alt(P + '02', 'preisreduktion-mehrfach-formel', 'Preisreduktion', ['typ 1', 'prozentrechnung', 'formel', 'wiederholte-aenderung'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', 'Der Preis eines Produkts beträgt $[[o.A]]$ Euro. Dieser Preis wird [[o.n]]-mal hintereinander jeweils um $[[o.p]]\\,\\%$ [[o.art]]. Danach beträgt der Preis $[[o.B]]$ Euro.\n\n'
     'Kreuzen Sie die auf jeden Fall zutreffende Formel zur Berechnung von $[[o.B]]$ an.', 'Jede Änderung um denselben Prozentsatz entspricht einer Multiplikation mit demselben Faktor.', '[[o.a1A]]', keys='ABCDEF')
V = []
for n, (art, s), (A, B, p) in grid([2, 3, 4, 5], [('reduziert', '-'), ('erhöht', '+')], [('a', 'b', 'p'), ('K', 'E', 'q'), ('x', 'y', 'r')]):
    o = '+' if s == '-' else '-'
    V.append(dict(n=n, art=art, A=A, B=B, p=p, a1A=f'${B} = {A} \\cdot \\left(1 {s} \\frac{{{p}}}{{100}}\\right)^{n}$', a1B=f'${B} = {A} {s} {n} \\cdot {A} \\cdot \\frac{{{p}}}{{100}}$',
                  a1C=f'${B} = {A} {o} {A} \\cdot \\left(1 {s} \\frac{{{p}}}{{100}}\\right)^{n}$', a1D=f'${B} = {A} {s} {n} \\cdot {A} \\cdot {p}$', a1E=f'${B} = {A} \\cdot (1 {s} {p})^{n}$',
                  a1F=f'${B} = {A} {s} \\left({A} \\cdot \\frac{{{p}}}{{100}}\\right)^{n}$'))
T.write(V)

# ---------------------------------------------------------------- 03 Quadratische Gleichungen
T = Alt(P + '03', 'quadratische-gleichungen-ohne-reelle-loesung', 'Quadratische Gleichungen', ['typ 1', 'quadratische-gleichung', 'loesungsfaelle', 'diskriminante'], grade=9, diff=2)
T.mc2('a1', 'AG 2.3', 'Gegeben sind fünf quadratische Gleichungen in der Variablen $x$ mit $a, b \\in \\mathbb{R}^+$.\n\nKreuzen Sie die beiden Gleichungen an, die [[o.was]].',
      'Bringen Sie die Gleichungen auf die Form $x^2 = \\ldots$ bzw. prüfen Sie die Diskriminante.', '[[o.a1R1]] und [[o.a1R2]]')
NOSOL = ['$a \\cdot x^2 + b = 0$', '$x^2 + a = -b$', '$(x - a)^2 = -b$', '$-a \\cdot x^2 = b$', '$x^2 + b = 0$', '$a - x^2 = -a - b - x^2 \\cdot 2$' if False else '$(x + b)^2 + a = 0$']
SOL = ['$(x + a)^2 = b$', '$a \\cdot x^2 = b$', '$x^2 + a \\cdot x = b$', '$x^2 - a = b$', '$a \\cdot x^2 - b = 0$', '$(x - b)^2 = a$']
V = []
for r, f, kind in grid(list(itertools.combinations(range(6), 2)), list(itertools.combinations(range(6), 3)), [0, 1], n=200):
    if kind == 0:
        V.append(dict(was='keine reelle Lösung haben', a1R1=NOSOL[r[0]], a1R2=NOSOL[r[1]], a1F1=SOL[f[0]], a1F2=SOL[f[1]], a1F3=SOL[f[2]]))
    else:
        V.append(dict(was='mindestens eine reelle Lösung haben', a1R1=SOL[r[0]], a1R2=SOL[r[1]], a1F1=NOSOL[f[0]], a1F2=NOSOL[f[1]], a1F3=NOSOL[f[2]]))
T.write(V)

skip(P + '04', 'im-srdp-pool', 'srdp-ag-quader-vektor-zwischen-eckpunkten')

# ---------------------------------------------------------------- 05 Einzeichnen eines Vektors
T = Alt(P + '05', 'normalvektor-gleich-lang-endpunkt', 'Einzeichnen eines Vektors', ['typ 1', 'vektoren', 'normalvektor', 'betrag'], grade=10, diff=2)
T.mc('a1', 'AG 3.5', 'Gegeben sind der Vektor $\\vec{a} = [[o.a]]$ und der Punkt $P = ([[o.px]] \\mid [[o.py]])$. Für einen Vektor $\\vec{b}$ gilt: $\\vec{a}$ und $\\vec{b}$ haben die gleiche Länge, und $\\vec{a} \\cdot \\vec{b} = 0$.\n\n'
     'Der Vektor $\\vec{b}$ wird als Pfeil ausgehend von $P$ eingezeichnet. Kreuzen Sie einen möglichen Endpunkt an.', 'Ein gleich langer Normalvektor zu $\\begin{pmatrix} a_1 \\\\ a_2 \\end{pmatrix}$ ist $\\begin{pmatrix} -a_2 \\\\ a_1 \\end{pmatrix}$.', '$\\vec{b} = [[o.b]]$, Endpunkt [[o.a1A]]')
V = []
for (a1, a2), (px, py), sg in grid([(3, 1), (2, 4), (1, -3), (4, 2), (-2, 3), (3, -2), (1, 4)], [(2, 1), (5, 3), (1, 6), (4, 4)], [1, -1]):
    b = (-a2 * sg, a1 * sg)
    pt = lambda q: f'$({q[0]} \\mid {q[1]})$'
    V.append(dict(a=col(a1, a2), px=px, py=py, b=col(*b), a1A=pt((px + b[0], py + b[1])), a1B=pt((px + a1, py + a2)), a1C=pt((px + a2, py + a1)), a1D=pt((px - 2 * b[0], py - 2 * b[1]))))
T.write(V)

# ---------------------------------------------------------------- 06 Bewegung eines Objekts
T = Alt(P + '06', 'bewegung-winkel-tangens-formel', 'Bewegung eines Objekts', ['typ 1', 'trigonometrie', 'rechtwinkeliges-dreieck', 'formel'], grade=10, diff=3)
T.mc('a1', 'AG 4.1', 'Ein Objekt bewegt sich von einem Startpunkt aus zuerst $a$ Meter nach [[o.r1]], dann $b$ Meter nach [[o.r2]] und schließlich $c$ Meter wieder nach [[o.r1]] ($a, b, c > 0$, geradlinig). '
     'Der Winkel zwischen der direkten Verbindung von Start- und Endpunkt und der Richtung nach [[o.r2]] wird mit $\\beta$ bezeichnet.\n\nKreuzen Sie die zutreffende Gleichung zur Berechnung von $\\beta$ an.',
     'Die Bewegung nach [[o.r1]] beträgt insgesamt $a + c$, die nach [[o.r2]] $b$. Der Winkel liegt an der Kathete $b$ an.', '[[o.a1A]]')
V = []
for (r1_, r2_), (u, w) in grid([('Osten', 'Norden'), ('Westen', 'Norden'), ('Osten', 'Süden'), ('Westen', 'Süden'), ('Norden', 'Osten'), ('Süden', 'Westen')],
                              [('a', 'c'), ('a', 'c')]):
    V.append(dict(r1=r1_, r2=r2_, a1A='$\\beta = \\arctan\\left(\\frac{a + c}{b}\\right)$', a1B='$\\beta = \\arctan\\left(\\frac{b}{a + c}\\right)$',
                  a1C='$\\beta = \\arcsin\\left(\\frac{a + c}{b}\\right)$', a1D='$\\beta = \\arctan\\left(\\frac{a \\cdot c}{b}\\right)$'))
V2 = []
for v in V:
    for alt in range(4):
        w = dict(v)
        if alt == 1:
            w['a1D'] = '$\\beta = \\arccos\\left(\\frac{b}{a + c}\\right)$'
        elif alt == 2:
            w['a1C'] = '$\\beta = \\arctan\\left(\\frac{a + b}{c}\\right)$'
        elif alt == 3:
            w['a1B'] = '$\\beta = 90° - \\arctan\\left(\\frac{a + c}{b}\\right)$'
        V2.append(w)
T.write(V2)

# ---------------------------------------------------------------- 07 Temperaturverlauf (Umkehrfunktion)
T = Alt(P + '07', 'umkehrbarkeit-streng-monoton-begruendung', 'Temperaturverlauf', ['typ 1', 'funktionsbegriff', 'monotonie', 'umkehrfunktion'], grade=9, diff=2)
T.mc('a1', 'FA 1.1', 'Während eines Experiments [[o.ctx]] Der Verlauf im Intervall $\\lbrack 0 \\, \\text{s}; [[o.te]] \\, \\text{s} \\rbrack$ wird durch eine stetige Funktion beschrieben, deren Werte [[o.mono]] von [[o.y0]] auf [[o.y1]] [[o.unit]].\n\n'
     'Kreuzen Sie die zutreffende Begründung an, warum auch die Zeit in Abhängigkeit von [[o.groesse]] als Funktion betrachtet werden kann.', 'Eine Zuordnung ist eine Funktion, wenn jedem Argument genau ein Wert zugeordnet wird.', '[[o.a1A]]')
V = []
for (ctx, groesse, unit), (y0, y1), te in grid([('wird eine Flüssigkeit erwärmt.', 'der Temperatur', '°C'), ('kühlt ein Werkstück ab.', 'der Temperatur', '°C'),
                                               ('wird ein Ballon aufgeblasen.', 'dem Volumen', 'Liter'), ('läuft ein Wassertank aus.', 'der Füllhöhe', 'cm')],
                                              [(10, 40), (20, 80), (5, 25), (12, 60)], [20, 30, 60]):
    dec = 'kühlt' in ctx or 'läuft' in ctx
    if dec:
        y0, y1 = y1, y0
    mono = 'streng monoton fallend' if dec else 'streng monoton steigend'
    V.append(dict(ctx=ctx, groesse=groesse, unit=unit, y0=y0, y1=y1, te=te, mono=mono,
                  a1A=f'Die Funktion ist {mono}; daher gehört zu jedem Wert von {groesse.split()[-1]} im Intervall genau ein Zeitpunkt.',
                  a1B=f'Die Funktion ist stetig; daher gehört zu jedem Zeitpunkt genau ein Wert von {groesse.split()[-1]}.',
                  a1C=f'Der Anfangswert {y0} {unit} und der Endwert {y1} {unit} sind verschieden.',
                  a1D=f'Zu jedem Wert von {groesse.split()[-1]} gehören höchstens zwei Zeitpunkte.'))
T.write(V)

# ---------------------------------------------------------------- 08 Umfang eines Rechtecks
T = Alt(P + '08', 'umfang-rechteck-lineare-funktion', 'Umfang eines Rechtecks', ['typ 1', 'lineare-funktion', 'umfang', 'funktionsgleichung'], grade=9, diff=1)
T.mc('a1', 'FA 2.1', 'Ein Rechteck hat die Seitenlängen $a$ und $[[o.b]]$ mit $a \\in \\mathbb{R}^+$. Der Umfang $u$ dieses Rechtecks wird in Abhängigkeit von $a$ als lineare Funktion beschrieben.\n\n'
     'Kreuzen Sie die zutreffende Funktionsgleichung an.', '$u = 2 \\cdot (\\text{Länge} + \\text{Breite})$', '$u(a) = 2 \\cdot (a + [[o.b]]) = [[o.u]]$')
V = []
for k, d in grid([1, 2, 3, Fr(1, 2)], [5, 3, 7, 4, 2, -1]):
    if k == 1:
        b = f'a + {d}' if d > 0 else f'a - {-d}'
    else:
        b = f'{frac(k)} \\cdot a + {d}' if d > 0 else f'{frac(k)} \\cdot a - {-d}'
    m, c = 2 * (1 + k), 2 * d
    u = lambda m, c: f'{frac(m)} \\cdot a {"+" if c > 0 else "-"} {abs(c)}'
    V.append(dict(b=b, u=u(m, c), a1A=f'$u(a) = {u(m, c)}$', a1B=f'$u(a) = {u(1 + k, d)}$', a1C=f'$u(a) = {u(m, d)}$', a1D=f'$u(a) = {u(2 * k + 1, c)}$'))
T.write(V)

# ---------------------------------------------------------------- 09 Direkte Proportionalität
T = Alt(P + '09', 'direkte-proportionalitaet-funktionswert', 'Direkte Proportionalität', ['typ 1', 'direkte-proportionalitaet', 'lineare-funktion', 'funktionswert'], grade=9, diff=1)
T.mc('a1', 'FA 2.6', 'Die reelle Funktion $f$ beschreibt eine direkte Proportionalität. Es gilt $f([[o.x1]]) = [[o.y1]]$ und $f([[o.x2]]) = c$ mit $c \\in \\mathbb{R}$.\n\nKreuzen Sie den Wert von $c$ an.',
     'Bei direkter Proportionalität gilt $f(x) = k \\cdot x$.', '$k = \\frac{[[o.y1]]}{[[o.x1]]}$, also $c = [[o.c]]$')
V = []
for (x1, y1), x2 in grid([(2, 5), (3, 7), (4, 10), (5, 3), (2, -6), (6, 9), (3, 4)], [3, 5, 7, 10, -2]):
    if x2 == x1:
        continue
    k = Fr(y1, x1)
    c = k * x2
    V.append(dict(x1=x1, y1=y1, x2=x2, c=frac(c), a1A=f'$c = {frac(c)}$', a1B=f'$c = {frac(y1 + (x2 - x1))}$', a1C=f'$c = {frac(Fr(x1 * x2, y1))}$' if Fr(x1 * x2, y1) != c else f'$c = {frac(c + 1)}$', a1D=f'$c = {frac(Fr(y1 * x1, x2))}$'))
T.write(V)

# ---------------------------------------------------------------- 10 Höhe eines Körpers über dem Boden
T = Alt(P + '10', 'fallender-koerper-hoehe-werte', 'Höhe eines Körpers über dem Boden', ['typ 1', 'quadratische-funktion', 'funktionswerte', 'freier-fall'], grade=9, diff=2)
T.mc('a1', 'FA 1.4', 'Die Höhe eines Körpers über dem Boden wird durch $h(t) = -5 \\cdot t^2 + h_0$ beschrieben ($t$ in s, $h(t)$ in m, $h_0$ … Höhe zum Zeitpunkt $t = 0$). '
     'Zum Zeitpunkt $t = [[o.t1]]$ s befindet sich der Körper in einer Höhe von [[o.H]] m.\n\nKreuzen Sie die zutreffenden Werte für den Graphen von $h$ im Intervall $\\lbrack 0; [[o.te]] \\rbrack$ an.',
     'Bestimmen Sie zuerst $h_0$ aus $h([[o.t1]]) = [[o.H]]$.', '$h_0 = [[o.h0]]$: [[o.a1A]]')
V = []
for t1, H, te in grid([1, 2, Fr(1, 2)], [40, 30, 25, 50, 15, 60, 35], [2, 3]):
    h0 = H + 5 * t1 ** 2
    h = lambda t: h0 - 5 * t * t
    if h(te) < 0:
        continue
    t = lambda vals: ', '.join(f'$h({x}) = {frac(y)}$' for x, y in vals)
    pts = [0, 1, te]
    V.append(dict(t1=frac(t1), H=H, te=te, h0=frac(h0), a1A=t([(x, h(x)) for x in pts]), a1B=t([(x, H - 5 * x * x) for x in pts]),
                  a1C=t([(x, h0 - 5 * x) for x in pts]), a1D=t([(x, h0 - 10 * x * x) for x in pts])))
T.write(V)

# ---------------------------------------------------------------- 11 Potenzfunktion
T = Alt(P + '11', 'potenzfunktion-parameter-aus-bedingungen', 'Potenzfunktion', ['typ 1', 'potenzfunktion', 'parameter', 'skalierung'], grade=10, diff=3)
T.mc('a1', 'FA 3.2', 'Gegeben ist eine Potenzfunktion $f$ mit $f(x) = a \\cdot x^z$ mit $a \\in \\mathbb{R} \\setminus \\{0\\}$ und $z \\in \\mathbb{Z}$. Es gilt:\n\n- $f(1) = [[o.f1]]$\n- $f([[o.k]] \\cdot x) = [[o.fk]] \\cdot f(x)$ für alle $x \\neq 0$\n\n'
     'Kreuzen Sie die zutreffenden Werte von $a$ und $z$ an.', '$f(1) = a$; außerdem $a \\cdot ([[o.k]]x)^z = [[o.k]]^z \\cdot a x^z$.', '$a = [[o.f1]]$, $[[o.k]]^z = [[o.fk]]$, also $z = [[o.z]]$')
V = []
for f1, k, z in grid([8, 3, -2, 5, 12, -4], [2, 3], [-2, -1, 2, 3, -3]):
    fk = Fr(k) ** z
    t = lambda A, Z: f'$a = {A}$, $z = {Z}$'
    V.append(dict(f1=f1, k=k, fk=frac(fk), z=z, a1A=t(f1, z), a1B=t(f1, -z), a1C=t(frac(Fr(f1) * fk), z), a1D=t(f1, z + (1 if z > 0 else -1))))
T.write(V)

# ---------------------------------------------------------------- 12 Polynomfunktion vom Grad n
T = Alt(P + '12', 'polynomfunktion-grad-null-extrem-wendestellen', 'Polynomfunktion vom Grad n', ['typ 1', 'polynomfunktion', 'nullstellen', 'extremstellen', 'wendestellen'], grade=11, diff=3)
T.mc2('a1', 'FA 4.4', 'Gegeben ist eine Polynomfunktion $f$ vom Grad $n$.\n\nKreuzen Sie die beiden Aussagen an, die auf jeden Fall zutreffen.',
      'Grad $n$: höchstens $n$ Nullstellen, höchstens $n - 1$ Extremstellen, höchstens $n - 2$ Wendestellen. Ungerader Grad: mindestens 1 Nullstelle; gerader Grad: mindestens 1 Extremstelle.', '[[o.a1R1]] [[o.a1R2]]')


def facts(n):
    """(Aussage, trifft auf jeden Fall zu?) für Grad n."""
    out = []
    odd = n % 2 == 1
    W = lambda k: f'{k} Wendestelle' if k == 1 else f'{k} Wendestellen'
    E = lambda k: f'{k} Extremstelle' if k == 1 else f'{k} Extremstellen'
    out.append((f'Ist $n = {n}$, so hat $f$ höchstens {E(n - 1)} und höchstens {W(n - 2)}.', True))
    out.append((f'Ist $n = {n}$, so hat $f$ mindestens 1 Nullstelle und höchstens {n} Nullstellen.', odd))
    out.append((f'Ist $n = {n}$, so hat $f$ mindestens 1 Extremstelle und höchstens {W(n - 2)}.', not odd))
    out.append((f'Ist $n = {n}$, so hat $f$ genau {E(n - 1)}.', False))
    out.append((f'Ist $n = {n}$, so hat $f$ mindestens 2 Nullstellen.', False))
    out.append((f'Ist $n = {n}$, so hat $f$ höchstens {W(n - 3)}.', False))
    return out


V = []
for n1, n2, sh in grid([3, 4, 5, 6], [3, 4, 5, 6], range(6)):
    if n1 == n2:
        continue
    st = facts(n1) + facts(n2)
    tr = [s for s, ok in st if ok]
    fa = [s for s, ok in st if not ok]
    R.shuffle(tr); R.shuffle(fa)
    V.append(dict(a1R1=tr[0], a1R2=tr[1], a1F1=fa[0], a1F2=fa[1], a1F3=fa[2]))
T.write(V)

skip(P + '13', 'im-srdp-pool', 'srdp-an-wassertank-relative-aenderung')
skip(P + '14', 'im-srdp-pool', 'srdp-bhs-a-zurueckgelegter-weg-differenzenquotient-vergleich')

# ---------------------------------------------------------------- 15 Ableitungsfunktionen
T = Alt(P + '15', 'ableitungen-vielfache-zuordnen', 'Ableitungsfunktionen', ['typ 1', 'ableitung', 'faktorregel', 'summenregel'], grade=11, diff=2)
T.match('a1', 'AN 2.1', 'Gegeben sind die Funktionen $f$, $g$, $h$ mit $a \\in \\mathbb{R} \\setminus \\{0\\}$: $f(x) = a \\cdot x^3$, $g(x) = [[o.m]] \\cdot a \\cdot x^3$, $h(x) = a \\cdot x^2$.\n\n'
        'Ordnen Sie den vier Ableitungen jeweils den passenden Term aus A bis F zu.', 'Es gilt $f\'(x) = 3 \\cdot a \\cdot x^2 = 3 \\cdot h(x)$.', '[[o.sol]]')
V = []
for m, k, pick in grid([2, 3, 4, 5], [2, 3], [(0, 1, 2, 3), (0, 1, 2, 4), (0, 2, 3, 4), (1, 2, 3, 4), (0, 1, 3, 4)]):
    ex = [("$f'(x)$", 3), (f"$({k} \\cdot g(x))'$", 3 * m * k), ("$(f(x) + g(x))'$", 3 * (1 + m)), ("$(g(x) - f(x))'$", 3 * (m - 1)), (f"$({k} \\cdot f(x) - g(x))'$", 3 * (k - m))]
    vals = [ex[i][1] for i in pick]
    if len(set(vals)) < 4 or 0 in vals:
        continue
    dis = [x for x in (6, 9, 12, 15, 18, 24, 27, 36, -3, -6) if x not in vals][:2]
    t = lambda c: f'${c} \\cdot h(x)$'
    v = dict(m=m, sol='; '.join(f'{ex[i][0]} $= {ex[i][1]} \\cdot h(x)$' for i in pick))
    for j, i in enumerate(pick):
        v[f'a1l{j + 1}'], v[f'a1r{j + 1}'] = ex[i][0], t(ex[i][1])
    v['a1r5'], v['a1r6'] = t(dis[0]), t(dis[1])
    V.append(v)
T.write(V)

# ---------------------------------------------------------------- 16 Funktion und Stammfunktion
T = Alt(P + '16', 'stammfunktionen-ableitungen-aussagen', 'Funktion und Stammfunktion', ['typ 1', 'stammfunktion', 'ableitung', 'integrationskonstante'], grade=12, diff=2)
T.mc2('a1', 'AN 3.1', 'Gegeben ist eine Polynomfunktion $f$ vom Grad $n \\geq 1$. Die Funktionen $F_1$ und $F_2$ sind zwei verschiedene Stammfunktionen von $f$.\n\nKreuzen Sie die beiden Aussagen an, die in jedem Fall auf alle $x \\in \\mathbb{R}$ zutreffen.',
      'Stammfunktionen unterscheiden sich nur durch eine additive Konstante; ihre Ableitung ist jeweils $f$.', '[[o.a1R1]] [[o.a1R2]]')
TR = ["$f(x) = F_1'(x)$", "$F_1'(x) - F_2'(x) = 0$", 'Es gibt eine Zahl $c \\neq 0$ mit $F_1(x) = F_2(x) + c$.', "$F_2'(x) = f(x)$", "$F_1''(x) = f'(x)$"]
FA = ["$f'(x) = F_1'(x)$", "Es gibt eine Zahl $c \\neq 1$ mit $F_2'(x) = c \\cdot F_1'(x)$.", "Es gibt eine Zahl $c \\neq 0$ mit $f'(x) = F_2'(x) + c$.", '$F_1(x) = F_2(x)$', '$F_1(x) - F_2(x) = f(x)$', "$F_1'(x) = F_2(x)$"]
V = []
for t2, f3 in grid(list(itertools.combinations(TR, 2)), list(itertools.combinations(FA, 3)), n=200):
    V.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 17 Größter Funktionswert in einem Intervall
T = Alt(P + '17', 'groesster-funktionswert-aus-ableitung', 'Größter Funktionswert in einem Intervall', ['typ 1', 'ableitung', 'extremstelle', 'randextremum'], grade=11, diff=3)
T.mc('a1', 'AN 3.3', 'Gegeben ist die differenzierbare Funktion $g\\colon \\lbrack 0; [[o.b]] \\rbrack \\to \\mathbb{R}$. Für ihre Ableitungsfunktion gilt $g\'(t) = [[o.gs]]$.\n\n'
     'An der Stelle $t_1$ nimmt $g$ den größten Funktionswert im Intervall $\\lbrack 0; [[o.b]] \\rbrack$ an. Kreuzen Sie $t_1$ an.',
     'Wo $g\' > 0$ ist, steigt $g$; wo $g\' < 0$ ist, fällt $g$. Vergleichen Sie lokale Maxima und Randwerte.', '$t_1 = [[o.t1]]$')
V = []
for (p, q), k, b in grid([(1, 4), (2, 5), (1, 3), (2, 6), (3, 5)], [1, -1, 2, -2, Fr(1, 2)], [6, 7, 8]):
    if q >= b:
        continue
    # g'(t) = k (t - p)(t - q)
    gp = lambda t: float(k) * (t - p) * (t - q)
    G = lambda t: float(k) * (t ** 3 / 3 - (p + q) * t ** 2 / 2 + p * q * t)
    cand = [0, p, q, b]
    t1 = max(cand, key=G)
    if sorted(G(c) for c in cand)[-1] - sorted(G(c) for c in cand)[-2] < 0.3:
        continue
    gs = poly([float(k) if Fr(k).denominator != 1 else int(k), float(-k * (p + q)) if Fr(k).denominator != 1 else int(-k * (p + q)), float(k * p * q) if Fr(k).denominator != 1 else int(k * p * q)], 't')
    others = [c for c in cand if c != t1]
    V.append(dict(b=b, gs=gs, t1=t1, a1A=f'$t_1 = {t1}$', a1B=f'$t_1 = {others[0]}$', a1C=f'$t_1 = {others[1]}$', a1D=f'$t_1 = {others[2]}$'))
T.write(V)

# ---------------------------------------------------------------- 18 Bestimmtes Integral
T = Alt(P + '18', 'integral-differenz-punktsymmetrischer-funktionen', 'Bestimmtes Integral', ['typ 1', 'bestimmtes-integral', 'flaeche-zwischen-kurven', 'symmetrie'], grade=12, diff=3)
T.mc2('a1', 'AN 4.3', 'Gegeben sind $f(x) = [[o.f]]$ und $g(x) = [[o.g]]$. Die Graphen schneiden einander an den Stellen $a = -[[o.s]]$, $0$ und $x_3 = [[o.s]]$. Es gilt $I = \\int_a^b (f(x) - g(x)) \\, \\mathrm{d}x$ für $b > a$.\n\n'
      'Kreuzen Sie die beiden zutreffenden Aussagen an.', 'Untersuchen Sie das Vorzeichen von $f - g$ zwischen den Schnittstellen und nutzen Sie die Punktsymmetrie.', '[[o.a1R1]] [[o.a1R2]]')
V = []
for c, s, sg in grid([Fr(1, 2), 1, Fr(1, 4), 2, Fr(1, 3)], [2, 3, 4, 1], [1, -1]):
    # f(x) - g(x) = sg * c * (x^3 - s^2 x)
    A = float(c) * s ** 4 / 4  # |Integral| über [-s, 0]
    I = lambda b: sg * float(c) * ((b ** 4 / 4 - s * s * b * b / 2) - (s ** 4 / 4 - s ** 4 / 2))
    gcoef = R.choice([1, 2, -1, 3])
    fs = poly([float(sg * c) if Fr(c).denominator != 1 else sg * int(c), 0, float(gcoef - sg * c * s * s) if Fr(sg * c * s * s).denominator != 1 else int(gcoef - sg * c * s * s), 0])
    gs = poly([gcoef, 0])
    x1, x2 = -s / 2, s / 2
    cand = [(f'Für $b = 0$ ist $I = 0$.', abs(I(0)) < 1e-9), (f'Für $b = {s}$ ist $I = 0$.', abs(I(s)) < 1e-9),
            (f'Für $b = {dm(x1)}$ ist $I {"> 0" if sg > 0 else "< 0"}$.', I(x1) * sg > 0 and True), (f'Für $b = {dm(x1)}$ ist $I {"< 0" if sg > 0 else "> 0"}$.', I(x1) * sg < 0),
            (f'Für $b = {dm(x2)}$ ist $I {"< 0" if sg > 0 else "> 0"}$.', I(x2) * sg < 0), (f'Für $b = {s + 1}$ ist $I {"> 0" if sg > 0 else "< 0"}$.', I(s + 1) * sg > 0),
            (f'Für $b = {s + 1}$ ist $I {"< 0" if sg > 0 else "> 0"}$.', I(s + 1) * sg < 0)]
    tr = [x for x, ok in cand if ok]
    fa = [x for x, ok in cand if not ok]
    if len(tr) < 2 or len(fa) < 3:
        continue
    R.shuffle(tr); R.shuffle(fa)
    V.append(dict(f=fs, g=gs, s=s, a1R1=tr[0], a1R2=tr[1], a1F1=fa[0], a1F2=fa[1], a1F3=fa[2]))
T.write(V)

# ---------------------------------------------------------------- 19 Studium
T = Alt(P + '19', 'studium-prozentuelle-zunahme-anteil', 'Studium', ['typ 1', 'prozentuelle-aenderung', 'relativer-anteil', 'tabelle'], grade=9, diff=2)
T.gap('a1', 'WS 1.1', 'Die Tabelle zeigt die Anzahl der Personen, die ein Studium begonnen haben, und die Anzahl derer, die es im ersten Semester abgebrochen haben:\n\n[[o.tab]]\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Die prozentuelle Zunahme der Anfänger/innen war im Zeitraum **(1)** am größten; der relative Anteil der Abbrecher/innen ist von [[o.y0]] bis [[o.y3]] **(2)**.',
      'Prozentuelle Zunahme = Zunahme : Vorjahreswert. Anteil = Abbrecher/innen : Anfänger/innen.', 'Zunahmen: [[o.zun]]; Anteile [[o.y0]]: [[o.q0]], [[o.y3]]: [[o.q3]].')
V = []
for y0, beg, rate in grid([2016, 2018, 2020], [(400, 480, 600, 660), (500, 550, 650, 700), (300, 390, 450, 480), (600, 640, 760, 800), (250, 300, 330, 420)], [(0.2, 0.2), (0.25, 0.2), (0.15, 0.2), (0.3, 0.3)]):
    ab0 = round(beg[0] * rate[0])
    ab3 = round(beg[3] * rate[1])
    abs_ = [ab0, round(beg[1] * (rate[0] + rate[1]) / 2), round(beg[2] * (rate[0] + rate[1]) / 2), ab3]
    zun = [(beg[i + 1] - beg[i]) / beg[i] for i in range(3)]
    best = max(range(3), key=lambda i: zun[i])
    if sorted(zun)[-1] - sorted(zun)[-2] < 0.01:
        continue
    q0, q3 = ab0 / beg[0], ab3 / beg[3]
    trend = 'gleich geblieben' if abs(q0 - q3) < 1e-9 else ('gesunken' if q3 < q0 else 'gestiegen')
    per = [f'von {y0 + i} bis {y0 + i + 1}' for i in range(3)]
    tab = ' | '.join(f'{y0 + i}: {beg[i]} begonnen, {abs_[i]} abgebrochen' for i in range(4))
    o1 = [p for i, p in enumerate(per) if i != best]
    o2 = [x for x in ['gleich geblieben', 'gesunken', 'gestiegen'] if x != trend]
    V.append(dict(tab=tab, y0=y0, y3=y0 + 3, zun=', '.join(de(round(z * 100, 1)) + ' %' for z in zun), q0=de(round(q0, 3)), q3=de(round(q3, 3)),
                  a1g1a=per[best], a1g1b=o1[0], a1g1c=o1[1], a1g2a=trend, a1g2b=o2[0], a1g2c=o2[1]))
T.write(V)

for nr, src in [('20', 'srdp-ws-histogramm-rechteckshoehen'), ('21', 'srdp-ws-median-nach-entfernen-zweier-werte'), ('22', 'srdp-ws-wahlpflichtgegenstaende'),
                ('23', 'srdp-ws-erwartungswert-tabelle-fehlende-wahrscheinlichkeit'), ('24', 'srdp-ws-elektrobauteile-hoechstens-k-defekt')]:
    skip(P + nr, 'im-srdp-pool', src)
