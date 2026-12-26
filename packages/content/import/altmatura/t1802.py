"""Altmatura AHS, 1. Nebentermin 2018 (September 2018) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(18021)
P = 'ahs-2018-PT2-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
cv = lambda v: f'\\begin{{pmatrix}} {v[0]} \\\\ {v[1]} \\end{{pmatrix}}'
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- 01 Zahlenmengen
T = Alt(P + '01', 'zahlenmengen-allgemeine-aussagen-z-q-r-c', 'Zahlenmengen', ['typ 1', 'zahlenmengen', 'rationale zahlen', 'komplexe zahlen'], grade=9, diff=1)
T.mc2('a1', 'AG 1.1', 'Nachstehend sind Aussagen über Zahlen aus den Mengen $\\mathbb{N}$, $\\mathbb{Z}$, $\\mathbb{Q}$, $\\mathbb{R}$ und $\\mathbb{C}$ angeführt.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Überlegen Sie für jede Aussage, ob es ein Gegenbeispiel gibt.', SOL2)
TR = ['Jede rationale Zahl kann in endlicher oder periodischer Dezimalschreibweise geschrieben werden.', 'Jede Bruchzahl ist eine komplexe Zahl.', 'Jede natürliche Zahl ist eine ganze Zahl.',
      'Jede reelle Zahl ist auch eine komplexe Zahl.', 'Es gibt reelle Zahlen, die nicht rational sind.', 'Die Summe zweier ganzer Zahlen ist stets eine ganze Zahl.',
      'Zwischen zwei verschiedenen rationalen Zahlen liegt stets eine weitere rationale Zahl.', 'Jede ganze Zahl ist auch eine rationale Zahl.']
FA = ['Irrationale Zahlen lassen sich in der Form $\\frac{a}{b}$ mit $a, b \\in \\mathbb{Z}$ und $b \\neq 0$ darstellen.', 'Die Menge der rationalen Zahlen besteht ausschließlich aus positiven Bruchzahlen.',
      'Jede reelle Zahl ist auch eine rationale Zahl.', 'Jede komplexe Zahl ist eine reelle Zahl.', 'Der Quotient zweier ganzer Zahlen (Divisor ungleich null) ist stets eine ganze Zahl.',
      'Die Quadratwurzel jeder natürlichen Zahl ist irrational.', 'Es gibt eine größte negative rationale Zahl.', 'Periodische Dezimalzahlen sind irrationale Zahlen.', 'Die Differenz zweier natürlicher Zahlen ist stets eine natürliche Zahl.']
T.write(pick(TR, FA, 60))

# ---------------------------------------------------------------- 02 Lösungsmenge einer quadratischen Gleichung
T = Alt(P + '02', 'quadratische-gleichung-ohne-konstante-parameter-aus-loesungsmenge', 'Lösungsmenge einer quadratischen Gleichung', ['typ 1', 'quadratische gleichung', 'lösungsmenge', 'parameter'], grade=9, diff=2)
T.mc('a1', 'AG 2.3', 'Gegeben ist eine quadratische Gleichung der Form $[[o.eq]] = 0$ in $x$ mit $a \\in \\mathbb{R}$.\n\nKreuzen Sie denjenigen Wert für $a$ an, für den die Gleichung die Lösungsmenge $L = \\{0; [[o.s]]\\}$ hat.',
     'Heben Sie $x$ heraus: Die zweite Lösung ergibt sich aus dem Ausdruck in der Klammer.', '[[o.why]], also [[o.a1A]]')
V = []
for s, k in grid([Fr(6, 7), Fr(3, 4), Fr(-2, 5), Fr(5, 3), Fr(-7, 2), Fr(4), Fr(-3), Fr(9, 4), Fr(-5, 6), Fr(2, 9), Fr(7, 5)], [1, 2, 3, 5]):
    eq = 'x^2 + a \\cdot x' if k == 1 else f'{k} \\cdot x^2 + a \\cdot x'
    a = -k * s
    why = f'$x \\cdot ({"x" if k == 1 else f"{k} \\cdot x"} + a) = 0$ liefert $x = {fr(-1 if k == 1 else Fr(-1, k))} \\cdot a = {fr(s)}$'.replace('= 1 \\cdot a', '= -a') if False else f'$x \\cdot ({"x" if k == 1 else f"{k} \\cdot x"} + a) = 0$ liefert die zweite Lösung $x = {"-a" if k == 1 else f"-\\frac{{a}}{{{k}}}"} = {fr(s)}$'
    o = four(f'$a = {fr(a)}$', [f'$a = {fr(x)}$' for x in (-a, 1 / a, -1 / a, s, -s, a / k ** 2 if k > 1 else 2 * a)])
    if o:
        V.append(dict(eq=eq, s=fr(s), why=why, **o))
T.write(V)

# ---------------------------------------------------------------- 03 Erdgasanbieter
T = Alt(P + '03', 'anbietervergleich-ungleichung-loesen-interpretieren', 'Erdgasanbieter', ['typ 1', 'ungleichungen', 'lineare funktion', 'kostenvergleich'], grade=9, diff=2)
T.mc('a1', 'AG 2.4', 'Ein Haushalt vergleicht zwei Anbieter für [[o.was]]. Anbieter A verrechnet jährlich eine fixe Gebühr von $[[o.fA]]$ Euro und $[[o.pA]]$ Cent pro [[o.u]], Anbieter B eine fixe Gebühr von $[[o.fB]]$ Euro und $[[o.pB]]$ Cent pro [[o.u]].\n\nDie Ungleichung $[[o.ineq]]$ dient dem Vergleich der jährlichen Kosten ($x$ … Verbrauch in [[o.u]]).\n\nKreuzen Sie die zutreffende Interpretation der Lösung dieser Ungleichung an.',
     'Die linke Seite beschreibt die Kosten bei Anbieter [[o.L]], die rechte Seite jene bei Anbieter [[o.Rr]].', 'Die Lösung ist $x [[o.rel]] [[o.x0]]$, also [[o.a1A]]')
V = []
for (was, u), fA, dF, pA, dp, sw in grid([('Erdgas', 'kWh'), ('Strom', 'kWh'), ('Fernwärme', 'kWh'), ('Wasser', 'm³')], [240, 300, 340, 420], [30, 60, 90, 120], [Fr(29, 10), Fr(31, 10), Fr(25, 10), Fr(35, 10)], [Fr(2, 10), Fr(4, 10), Fr(5, 10)], [0, 1]):
    if u == 'm³':
        pA = pA * 50; dp = dp * 50
    fB, pB = fA + dF, pA - dp  # B: höhere Grundgebühr, niedrigerer Arbeitspreis
    x0 = Fr(dF * 100) / dp
    if x0.denominator != 1:
        continue
    cB = f'{dm(float(pB / 100))} \\cdot x + {fB}'; cA = f'{dm(float(pA / 100))} \\cdot x + {fA}'
    if sw == 0:  # B < A
        ineq, L, Rr, rel = f'{cB} < {cA}', 'B', 'A', '>'
        ok = f'Bei einem Jahresverbrauch von mehr als ${eu(int(x0), 0)}$ {u} ist Anbieter B günstiger als Anbieter A.'
        wr = [f'Bei einem Jahresverbrauch von weniger als ${eu(int(x0), 0)}$ {u} ist Anbieter B günstiger als Anbieter A.',
              f'Bei einem Jahresverbrauch von mehr als ${eu(int(x0), 0)}$ {u} ist Anbieter A günstiger als Anbieter B.',
              f'Bei einem Jahresverbrauch von genau ${eu(int(x0), 0)}$ {u} ist Anbieter B um ${dF}$ Euro günstiger.',
              f'Anbieter B ist bei jedem Verbrauch um ${dF}$ Euro teurer als Anbieter A.']
    else:  # A < B
        ineq, L, Rr, rel = f'{cA} < {cB}', 'A', 'B', '<'
        ok = f'Bei einem Jahresverbrauch von weniger als ${eu(int(x0), 0)}$ {u} ist Anbieter A günstiger als Anbieter B.'
        wr = [f'Bei einem Jahresverbrauch von mehr als ${eu(int(x0), 0)}$ {u} ist Anbieter A günstiger als Anbieter B.',
              f'Bei einem Jahresverbrauch von weniger als ${eu(int(x0), 0)}$ {u} ist Anbieter B günstiger als Anbieter A.',
              f'Bei einem Jahresverbrauch von genau ${eu(int(x0), 0)}$ {u} ist Anbieter A um ${dF}$ Euro günstiger.',
              f'Anbieter A ist bei jedem Verbrauch um ${dF}$ Euro günstiger als Anbieter B.']
    V.append(dict(was=was, u=u, fA=fA, fB=fB, pA=dm(float(pA)), pB=dm(float(pB)), ineq=ineq, L=L, Rr=Rr, rel=rel, x0=eu(int(x0), 0), **four(ok, wr)))
T.write(V)

# ---------------------------------------------------------------- 04 Verkaufszahlen
T = Alt(P + '04', 'lagerbestand-preisvektor-terme-zuordnen', 'Verkaufszahlen', ['typ 1', 'vektoren', 'skalarprodukt', 'zuordnen', 'modellierung'], grade=10, diff=2)
T.match('a1', 'AG 3.2', 'Ein Geschäft bietet $n$ verschiedene Artikel an. Die Vektoren $B$, $C$ und $P$ (mit $B, C, P \\in \\mathbb{R}^n$) haben folgende Bedeutung:\n\n- $B$: Die Komponente $b_i$ gibt den Lagerbestand des $i$-ten Artikels am [[o.start]] einer bestimmten Woche an.\n- $C$: Die Komponente $c_i$ gibt den Lagerbestand des $i$-ten Artikels am [[o.end]] dieser Woche an.\n- $P$: Die Komponente $p_i$ gibt den Stückpreis (in Euro) des $i$-ten Artikels in dieser Woche an.\n\nDas Geschäft ist in dieser Woche an $[[o.d]]$ Tagen geöffnet; es werden weder Artikel nachgeliefert noch Preise verändert.\n\nOrdnen Sie den vier gesuchten Größen jeweils den zutreffenden Term zu.',
        '$B - C$ ist der Vektor der verkauften Stückzahlen. Ein Skalarprodukt mit $P$ liefert einen Geldbetrag.', '[[o.sol]]')
V = []
for (start, end, d), sel in grid([('Montagmorgen', 'Samstagabend', 6), ('Montagmorgen', 'Freitagabend', 5), ('Dienstagmorgen', 'Samstagabend', 5), ('Montagmorgen', 'Sonntagabend', 7)], list(itertools.permutations(range(6), 4))):
    Q = [('durchschnittliche Verkaufszahlen (pro Artikel) pro Tag in dieser Woche', f'$\\frac{{1}}{{{d}}} \\cdot (B - C)$'),
         ('Gesamteinnahmen durch den Verkauf in dieser Woche', '$P \\cdot (B - C)$'),
         ('Verkaufszahlen (pro Artikel) in dieser Woche', '$B - C$'),
         ('Verkaufswert des Lagerbestands am Ende dieser Woche', '$P \\cdot C$'),
         ('Verkaufswert des Lagerbestands zu Beginn dieser Woche', '$P \\cdot B$'),
         ('durchschnittliche Tageseinnahmen in dieser Woche', f'$\\frac{{1}}{{{d}}} \\cdot P \\cdot (B - C)$')]
    chosen = [Q[i] for i in sel]
    pool = [q[1] for i, q in enumerate(Q) if i not in sel] + [f'${d} \\cdot (B - C)$', f'${d} \\cdot P \\cdot (B - C)$', '$C - B$']
    dis = R.sample(pool, 2)
    V.append(dict(start=start, end=end, d=d, sol='; '.join(f'{q[0]} ↔ {q[1]}' for q in chosen), **{f'a1l{i + 1}': q[0] for i, q in enumerate(chosen)}, **{f'a1r{i + 1}': q[1] for i, q in enumerate(chosen)}, a1r5=dis[0], a1r6=dis[1]))
T.write(V)

# ---------------------------------------------------------------- 05 Zur x-Achse parallele Gerade
T = Alt(P + '05', 'gerade-parallel-zu-koordinatenachse-richtungsvektor', 'Zur x-Achse parallele Gerade', ['typ 1', 'vektoren', 'parameterdarstellung', 'richtungsvektor'], grade=10, diff=1)
T.mc('a1', 'AG 3.4', 'Gegeben ist eine Gerade $g$ mit der Parameterdarstellung $g\\colon X = [[o.P]] + t \\cdot \\vec{a}$ mit $t \\in \\mathbb{R}$.\n\nKreuzen Sie einen Vektor $\\vec{a} \\neq \\vec{0}$ an, für den die Gerade $g$ [[o.cond]].',
     'Eine Gerade parallel zur $x$-Achse hat einen Richtungsvektor mit $y$-Komponente $0$; eine Gerade parallel zur $y$-Achse einen mit $x$-Komponente $0$.', '[[o.why]], also [[o.a1A]]')
V = []
for (px, py), k, ax in grid([(1, 2), (3, -1), (-2, 4), (0, 5), (4, 4), (-3, -2), (2, 7)], [1, 2, 3, -1, -4, 5], ['x', 'y', 'nx', 'ny']):
    Pp = cv((px, py))
    if ax in ('x', 'ny'):
        ok, cond = (k, 0), ('parallel zur $x$-Achse verläuft' if ax == 'x' else 'normal auf die $y$-Achse steht')
        why = 'Die $y$-Komponente des Richtungsvektors muss $0$ sein'
    else:
        ok, cond = (0, k), ('parallel zur $y$-Achse verläuft' if ax == 'y' else 'normal auf die $x$-Achse steht')
        why = 'Die $x$-Komponente des Richtungsvektors muss $0$ sein'
    wr = [(ok[1], ok[0]), (k, k), (px, py), (py, px), (k, -k), (0, 0) if False else (k, 1)]
    zi = 1 if ok[1] == 0 else 0
    o = four(f'$\\vec{{a}} = {cv(ok)}$', [f'$\\vec{{a}} = {cv(w)}$' for w in wr if w != (0, 0) and w[zi] != 0])
    if o:
        V.append(dict(P=Pp, cond=cond, why=why, **o))
T.write(V)

# ---------------------------------------------------------------- 06 Rechtwinkeliges Dreieck
T = Alt(P + '06', 'rechtwinkeliges-dreieck-seite-aus-seite-und-winkel-term', 'Rechtwinkeliges Dreieck', ['typ 1', 'trigonometrie', 'rechtwinkeliges dreieck', 'winkelfunktionen'], grade=10, diff=2)
T.mc('a1', 'AG 4.1', 'Gegeben ist ein rechtwinkeliges Dreieck $ABC$ mit dem rechten Winkel bei $[[o.Rv]]$. Die Seiten werden wie üblich mit $a = \\overline{BC}$, $b = \\overline{AC}$ und $c = \\overline{AB}$ bezeichnet, die Winkel bei $A$, $B$ und $C$ mit $\\alpha$, $\\beta$ und $\\gamma$.\n\nKreuzen Sie einen Term zur Berechnung der Länge der Seite $[[o.tg]]$ mithilfe von $[[o.kn]]$ und $[[o.ang]]$ an.',
     'Bestimmen Sie, welche Seite bezüglich des Winkels $[[o.ang]]$ Hypotenuse, Gegenkathete bzw. Ankathete ist.', 'Bezüglich $[[o.ang]]$ ist $[[o.kn]]$ die [[o.kr]] und $[[o.tg]]$ die [[o.tr]], also [[o.a1A]]')
ANG = {'A': '\\alpha', 'B': '\\beta', 'C': '\\gamma'}
SIDE = {'A': 'a', 'B': 'b', 'C': 'c'}
ROLE = {'opp': 'Gegenkathete', 'adj': 'Ankathete', 'hyp': 'Hypotenuse'}
FORM = {('hyp', 'opp'): '{k} \\cdot \\sin({w})', ('hyp', 'adj'): '{k} \\cdot \\cos({w})', ('opp', 'hyp'): '\\frac{{{k}}}{{\\sin({w})}}', ('adj', 'hyp'): '\\frac{{{k}}}{{\\cos({w})}}',
        ('adj', 'opp'): '{k} \\cdot \\tan({w})', ('opp', 'adj'): '\\frac{{{k}}}{{\\tan({w})}}'}
V = []
for Rv in 'ABC':
    for Wv in 'ABC':
        if Wv == Rv:
            continue
        Ov = next(v for v in 'ABC' if v not in (Rv, Wv))
        role = {SIDE[Rv]: 'hyp', SIDE[Wv]: 'opp', SIDE[Ov]: 'adj'}
        for kn, tg in itertools.permutations(role, 2):
            for rep in range(3):
                ok = FORM[(role[kn], role[tg])].format(k=kn, w=ANG[Wv])
                wr = [f.format(k=kn, w=ANG[Wv]) for f in FORM.values()] + [FORM[(role[kn], role[tg])].format(k=kn, w=ANG[Ov])]
                o = four(f'${tg} = {ok}$', [f'${tg} = {x}$' for x in wr])
                V.append(dict(Rv=Rv, tg=tg, kn=kn, ang=ANG[Wv], kr=ROLE[role[kn]], tr=ROLE[role[tg]], **o))
T.write(V)

# ---------------------------------------------------------------- 07 Grafisches Lösen einer quadratischen Gleichung
T = Alt(P + '07', 'quadratische-gleichung-grafisch-zweite-funktion-waehlen', 'Grafisches Lösen einer quadratischen Gleichung', ['typ 1', 'quadratische gleichung', 'grafisches lösen', 'funktionen'], grade=9, diff=2)
T.mc('a1', 'FA 1.4', 'Gegeben ist die quadratische Gleichung $[[o.eq]] = 0$.\n\nMan kann diese Gleichung grafisch lösen, indem man die Gleichung $f(x) = g(x)$ betrachtet und die Schnittstellen der Graphen von $f$ und $g$ bestimmt. Dabei ist $f(x) = [[o.f]]$.\n\nKreuzen Sie den Funktionsterm $g(x)$ an, mit dem dies möglich ist.',
     'Formen Sie die Gleichung so um, dass auf der linken Seite $[[o.f]]$ steht.', '$[[o.eq]] = 0 \\iff [[o.f]] = [[o.g]]$, also [[o.a1A]]')
V = []
for p, q, mode in grid([1, -1, 2, -2, 3, -3, 4, -4, 5], [-2, -3, -6, 1, 2, 4, -8, -5], ['x2', 'x2p', 'x2q']):
    eq = poly([1, p, q])
    if mode == 'x2':
        f, g = 'x^2', poly([-p, -q]); wr = [poly([p, q]), poly([-p, q]), poly([p, -q]), poly([-q, -p])]
    elif mode == 'x2p':
        f, g = poly([1, p, 0]), poly([-q]); wr = [poly([q]), poly([-p, -q]), poly([p, q]), poly([1, -q])]
    else:
        f, g = poly([1, q]), poly([-p, 0]); wr = [poly([p, 0]), poly([-p, -q]), poly([-q, 0]), poly([p, q])]
    o = four(f'$g(x) = {g}$', [f'$g(x) = {w}$' for w in wr])
    if o:
        V.append(dict(eq=eq, f=f, g=g, **o))
T.write(V)

# ---------------------------------------------------------------- 08 Volumen eines Drehzylinders
T = Alt(P + '08', 'volumen-zylinder-kegel-radius-hoehe-skalieren-faktor', 'Volumen eines Drehzylinders', ['typ 1', 'funktionen mehrerer variablen', 'volumen', 'skalierung'], grade=9, diff=2)
T.mc('a1', 'FA 1.9', 'Das Volumen eines [[o.k]] kann als Funktion $V$ der Höhe $h$ und des Radius $r$ der Grundfläche aufgefasst werden: $V(r, h) = [[o.V]]$.\n\n[[o.chg]] So erhält man einen Körper, dessen Volumen $x$-mal so groß wie jenes des ursprünglichen Körpers ist.\n\nKreuzen Sie den zutreffenden Wert von $x$ an.',
     'Setzen Sie die veränderten Größen in die Formel ein und vergleichen Sie mit dem ursprünglichen Volumen.', '$V = [[o.V]]$ ändert sich um den Faktor $[[o.calc]]$, also [[o.a1A]]')
WD = {2: 'verdoppelt', 3: 'verdreifacht', Fr(1, 2): 'halbiert', 4: 'vervierfacht'}
V = []
for (k, Vf), s, u in grid([('Drehzylinders', '\\pi \\cdot r^2 \\cdot h'), ('Drehkegels', '\\frac{1}{3} \\cdot \\pi \\cdot r^2 \\cdot h')], [2, 3, Fr(1, 2), 4], [2, 3, Fr(1, 2), 4, 1]):
    chg = f'Man {WD[s]} den Radius $r$' + (f' und {WD[u]} die Höhe $h$.' if u != 1 else ' und lässt die Höhe $h$ unverändert.')
    x = s * s * u
    o = four(f'$x = {fr(x)}$', [f'$x = {fr(y)}$' for y in (s * u, s * u * u, s * s * u * u, 2 * s * u, s + u, s * s)])
    if o:
        V.append(dict(k=k, V=Vf, chg=chg, calc=f'{fr(s)}^2 \\cdot {fr(u)}'.replace('\\frac', '\\left(\\frac').replace('}^2', '}\\right)^2') if Fr(s).denominator > 1 else f'{fr(s)}^2 \\cdot {fr(u)}', **o))
T.write(V)

skip(P + '09', 'im-srdp-pool', 'srdp-fa-lineare-zusammenhaenge-erkennen')
skip(P + '10', 'im-srdp-pool', 'srdp-fa-eigenschaften-polynom-dritten-grades')

# ---------------------------------------------------------------- 11 Exponentialfunktion
T = Alt(P + '11', 'exponentialfunktion-lambda-aus-faktor-bei-verschiebung', 'Exponentialfunktion', ['typ 1', 'exponentialfunktion', 'logarithmus', 'parameter'], grade=10, diff=2)
T.mc('a1', 'FA 5.3', 'Für eine Exponentialfunktion $f$ mit $f(x) = [[o.c]] \\cdot \\mathrm{e}^{\\lambda \\cdot x}$ gilt: $f(x + [[o.m]]) = [[o.k]] \\cdot f(x)$ für alle $x \\in \\mathbb{R}$.\n\nKreuzen Sie den Wert von $\\lambda$ an.',
     'Setzen Sie ein: $\\mathrm{e}^{\\lambda \\cdot (x + [[o.m]])} = \\mathrm{e}^{\\lambda \\cdot x} \\cdot \\mathrm{e}^{[[o.m]] \\cdot \\lambda}$.', '$\\mathrm{e}^{[[o.m]] \\cdot \\lambda} = [[o.k]] \\Rightarrow \\lambda = [[o.lt]] \\approx [[o.l]]$, also [[o.a1A]]')
V = []
for c, m, k in grid([2, 3, 5, 8, 10], [1, 2, 3, 4, 5], [2, 3, 4, Fr(1, 2), Fr(1, 3), 5, Fr(3, 2), 10]):
    kf = float(k); lam = math.log(kf) / m
    vals = [lam, math.log(kf) * m, kf / m, math.log(m) / kf if m > 1 else math.log(kf) / (m + 1), -lam, math.log10(kf) / m, math.exp(kf) / m]
    vals = [round(v, 4) for v in vals]
    o = four(f'$\\lambda \\approx {dm(vals[0])}$', [f'$\\lambda \\approx {dm(v)}$' for v in vals[1:] if abs(v) < 100])
    if o:
        lt = f'\\ln({fr(k)})' if m == 1 else f'\\frac{{\\ln({fr(k)})}}{{{m}}}'
        V.append(dict(c=c, m=m, k=fr(k), lt=lt, l=dm(vals[0]), **o))
T.write(V)

# ---------------------------------------------------------------- 12 Halbwertszeit
T = Alt(P + '12', 'halbwertszeit-aus-zwei-messwerten-berechnen', 'Halbwertszeit', ['typ 1', 'exponentialfunktion', 'halbwertszeit', 'logarithmus'], grade=10, diff=2)
T.mc('a1', 'FA 5.5', 'Die Masse $m(t)$ einer radioaktiven Substanz kann durch eine Exponentialfunktion in Abhängigkeit von der Zeit $t$ beschrieben werden. Zu Beginn einer Messung sind $[[o.m0]]$ mg der Substanz vorhanden, nach $[[o.t1]]$ [[o.u]] misst man noch $[[o.m1]]$ mg.\n\nKreuzen Sie die Halbwertszeit $t_H$ dieser Substanz an.',
     'Aus $m(t) = [[o.m0]] \\cdot a^t$ und $m([[o.t1]]) = [[o.m1]]$ folgt $a$. Die Halbwertszeit erfüllt $a^{t_H} = \\frac{1}{2}$.', '$t_H = [[o.t1]] \\cdot \\frac{\\ln(0{,}5)}{\\ln([[o.q]])} \\approx [[o.th]]$, also [[o.a1A]]')
V = []
for m0, r, t1, u in grid([100, 80, 200, 50, 120], [Fr(3, 4), Fr(4, 5), Fr(9, 10), Fr(3, 5), Fr(7, 10), Fr(2, 3)], [2, 3, 4, 5, 6, 8], ['Stunden', 'Tagen', 'Minuten']):
    m1 = m0 * r
    if m1.denominator != 1:
        continue
    th = t1 * math.log(.5) / math.log(float(r))
    vals = [th, t1 * float(m0) / 2 / float(m0 - m1), t1 * math.log(float(r)) / math.log(.5), t1 / float(r) / 2, 2 * t1 * float(r), th / 2]
    vals = [round(v, 2) for v in vals]
    ud = {'Stunden': 'h', 'Tagen': 'Tage', 'Minuten': 'min'}[u]
    o = four(f'$t_H \\approx {dm(vals[0])}$ {ud}', [f'$t_H \\approx {dm(v)}$ {ud}' for v in vals[1:]])
    if o:
        V.append(dict(m0=m0, m1=int(m1), t1=t1, u=u, q=dm(float(r), 4), th=dm(vals[0]), **o))
T.write(V)

# ---------------------------------------------------------------- 13 Wasserstand eines Flusses
T = Alt(P + '13', 'wasserstand-differenzenquotient-grenzwert-deuten', 'Wasserstand eines Flusses', ['typ 1', 'änderungsmaße', 'differentialquotient', 'deutung'], grade=11, diff=2)
T.mc('a1', 'AN 1.3', 'Die Funktion $[[o.F]]\\colon \\lbrack 0; 24 \\rbrack \\to \\mathbb{R}$ ordnet jedem Zeitpunkt $t$ [[o.what]] zu. Dabei wird $t$ in Stunden und $[[o.F]](t)$ in [[o.U]] angegeben.\n\nKreuzen Sie die zutreffende Interpretation des Ausdrucks $[[o.ex]]$ an.',
     'Unterscheiden Sie: absolute Änderung (Differenz), mittlere Änderungsrate (Differenzenquotient), momentane Änderungsrate (Grenzwert des Differenzenquotienten) und relative Änderung.', '[[o.a1A]]')
CT = [('W', 'den Wasserstand $W(t)$ eines Flusses an einer Messstelle', 'Metern', 'm', 'des Wasserstands'), ('T', 'die Lufttemperatur $T(t)$ an einer Wetterstation', 'Grad Celsius', '°C', 'der Temperatur'),
      ('S', 'die Schneehöhe $S(t)$ an einer Messstelle', 'Zentimetern', 'cm', 'der Schneehöhe'), ('V', 'das Wasservolumen $V(t)$ in einem Speicherbecken', 'Kubikmetern', 'm³', 'des Volumens')]
V = []
for (F, what, U, u, nm), a, d, kind in grid(CT, [2, 5, 6, 9, 14, 18], [1, 2, 3, 4], ['lim', 'mean', 'diff', 'rel']):
    b = a + d
    texts = {'lim': f'die momentane Änderungsrate {nm} zum Zeitpunkt $t = {a}$ in {u} pro Stunde',
             'mean': f'die mittlere Änderungsrate {nm} im Zeitintervall $\\lbrack {a}; {b} \\rbrack$ in {u} pro Stunde',
             'diff': f'die absolute Änderung {nm} im Zeitintervall $\\lbrack {a}; {b} \\rbrack$ in {u}',
             'rel': f'die relative Änderung {nm} im Zeitintervall $\\lbrack {a}; {b} \\rbrack$'}
    texts['mom_b'] = f'die momentane Änderungsrate {nm} zum Zeitpunkt $t = {b}$ in {u} pro Stunde'
    texts['val'] = f'den Wert {nm} zum Zeitpunkt $t = {a}$ in {u}'
    ex = {'lim': f'\\lim\\limits_{{\\Delta t \\to 0}} \\frac{{{F}({a} + \\Delta t) - {F}({a})}}{{\\Delta t}}', 'mean': f'\\frac{{{F}({b}) - {F}({a})}}{{{d}}}' if d > 1 else f'{F}({b}) - {F}({a})',
          'diff': f'{F}({b}) - {F}({a})', 'rel': f'\\frac{{{F}({b}) - {F}({a})}}{{{F}({a})}}'}[kind]
    if kind == 'mean' and d == 1:
        continue
    ok = texts[kind]
    wr = [texts[x] for x in texts if x != kind and not (kind == 'diff' and x == 'mean' and d == 1)]
    o = four(ok[0].upper() + ok[1:] if kind == 'xx' else 'Der Ausdruck beschreibt ' + ok + '.', ['Der Ausdruck beschreibt ' + w + '.' for w in wr])
    V.append(dict(F=F, what=what, U=U, ex=ex, **o))
T.write(V)

# ---------------------------------------------------------------- 14 Mittlere Änderungsrate
T = Alt(P + '14', 'wertetabelle-mittlere-aenderungsrate-null-intervallgrenze', 'Mittlere Änderungsrate', ['typ 1', 'mittlere änderungsrate', 'wertetabelle', 'differenzenquotient'], grade=10, diff=1)
T.mc('a1', 'AN 1.1', 'Von einer Funktion $f$ ist die folgende Wertetabelle gegeben:\n\n| $x$ | [[o.hx]] |\n|---|---|---|---|---|---|---|---|---|\n| $f(x)$ | [[o.hy]] |\n\nDie mittlere Änderungsrate der Funktion $f$ ist im Intervall $\\lbrack [[o.x0]]; b \\rbrack$ für genau ein $b \\in \\{[[o.bs]]\\}$ gleich null.\n\nKreuzen Sie dieses $b$ an.',
     'Die mittlere Änderungsrate ist null, wenn $f(b) = f([[o.x0]])$ gilt.', '$f([[o.b]]) = f([[o.x0]]) = [[o.y0]]$, also [[o.a1A]]')
V = []
for _ in range(400):
    x0 = R.choice([-1, -2, 0, 1]); xs = list(range(x0, x0 + 8))
    ys = [R.randint(-6, 9) for _ in xs]
    hits = [x for x, y in zip(xs[1:], ys[1:]) if y == ys[0]]
    if len(hits) != 1:
        continue
    b = hits[0]
    wr = [x for x in xs[1:] if x != b]
    V.append(dict(hx=' | '.join(f'${x}$' for x in xs), hy=' | '.join(f'${y}$' for y in ys), x0=x0, bs='; '.join(str(x) for x in xs[1:]), b=b, y0=ys[0],
                  **{f'a1{k}': f'$b = {v}$' for k, v in zip('ABCD', [b] + R.sample(wr, 3))}))
    if len(V) >= 50:
        break
T.write(V)

# ---------------------------------------------------------------- 15 Eigenschaften von Stammfunktionen
T = Alt(P + '15', 'lineare-funktion-stammfunktionen-eigenschaften', 'Eigenschaften von Stammfunktionen', ['typ 1', 'stammfunktion', 'lineare funktion', 'monotonie', 'extremstellen'], grade=12, diff=2)
T.mc2('a1', 'AN 3.3', 'Gegeben ist die lineare Funktion $g$ mit $g(x) = [[o.g]]$.\n\nKreuzen Sie die beiden für die Funktion $g$ zutreffenden Aussagen an.',
      'Jede Stammfunktion $G$ erfüllt $G\' = g$. Die Nullstelle von $g$ ist die Extremstelle von $G$; das Vorzeichen von $g$ bestimmt die Monotonie von $G$.', 'Die Nullstelle von $g$ ist $x = [[o.x0]]$. ' + SOL2)
V = []
for m, x0 in grid([Fr(1, 2), Fr(-1, 2), 1, -1, 2, -2, 3, Fr(-3, 2)], [-3, -2, -1, 1, 2, 3, 4]):
    c = -m * x0
    gstr = poly([float(m) if Fr(m).denominator > 1 else int(m), float(c) if Fr(c).denominator > 1 else int(c)])
    g = lambda x: m * x + c
    st = [('Jede Stammfunktion von $g$ ist eine Polynomfunktion zweiten Grades.', True),
          (f'Jede Stammfunktion von $g$ hat an der Stelle $x = {x0}$ ein lokales Minimum.', m > 0),
          (f'Jede Stammfunktion von $g$ hat an der Stelle $x = {x0}$ ein lokales Maximum.', m < 0),
          ('Die Funktion $G$ mit $G(x) = -0{,}5$ ist eine Stammfunktion von $g$.', False),
          ('Jede Stammfunktion von $g$ hat mindestens eine Nullstelle.', False),
          (f'Jede Stammfunktion von $g$ hat an der Stelle $x = {x0 + 1}$ eine Extremstelle.', False)]
    for u, v in [(x0 - 3, x0 - 1), (x0 + 1, x0 + 3), (x0 - 1, x0 + 1)]:
        dec = g(u) <= 0 and g(v) <= 0; inc = g(u) >= 0 and g(v) >= 0
        st.append((f'Jede Stammfunktion von $g$ ist im Intervall $({u}; {v})$ streng monoton fallend.', dec))
        st.append((f'Jede Stammfunktion von $g$ ist im Intervall $({u}; {v})$ streng monoton steigend.', inc))
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    for d in pick(tr, fa, 2):
        V.append(dict(g=gstr, x0=x0, **d))
T.write(V)

skip(P + '16', 'dublette', 'am-ahs1-polynom-dritten-grades-extremstellen-ableitungsaussagen')
skip(P + '17', 'im-srdp-pool', 'srdp-an-integral-abschnittsweise-linear')

# ---------------------------------------------------------------- 18 Beschleunigung
T = Alt(P + '18', 'integral-beschleunigung-geschwindigkeit-deuten', 'Beschleunigung', ['typ 1', 'integral', 'beschleunigung', 'geschwindigkeit', 'deutung'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Die Funktion $[[o.fn]]$ beschreibt [[o.what]] eines sich bewegenden Objekts in Abhängigkeit von der Zeit $t$ im Zeitintervall $\\lbrack t_1; t_1 + [[o.d]] \\rbrack$. Dabei wird $[[o.fn]](t)$ in [[o.U]] und $t$ in s angegeben. Es gilt:\n\n$$\\int_{t_1}^{t_1 + [[o.d]]} [[o.fn]](t) \\, \\mathrm{d}t = [[o.c]]$$\n\nKreuzen Sie die zutreffende Interpretation an.',
     'Das Integral einer Änderungsrate über ein Zeitintervall liefert die Änderung der zugehörigen Größe in diesem Intervall.', '[[o.why]], also [[o.a1A]]')
V = []
for kind, c, d in grid(['a', 'v'], [2, 3, 5, 6, 8, 12, 15], [2, 3, 4, 5, 6]):
    cd = fr(Fr(c, d))
    if kind == 'a':
        ok = f'Die Geschwindigkeit des Objekts hat in diesem Zeitintervall um ${c}$ m/s zugenommen.'
        wr = [f'Das Objekt legt in diesem Zeitintervall ${c}$ m zurück.', f'Die Geschwindigkeit des Objekts beträgt am Ende des Zeitintervalls ${c}$ m/s.',
              f'Die Beschleunigung des Objekts ist am Ende des Zeitintervalls um ${c}$ m/s² höher als am Anfang.', f'Im Mittel erhöht sich die Geschwindigkeit pro Sekunde um ${c}$ m/s.',
              f'In diesem Zeitintervall erhöht sich die Beschleunigung pro Sekunde um ${cd}$ m/s².']
        V.append(dict(fn='a', what='die Beschleunigung', U='m/s²', d=d, c=c, why='Das Integral der Beschleunigung ist die Änderung der Geschwindigkeit', **four(ok, wr)))
    else:
        ok = f'Das Objekt legt in diesem Zeitintervall ${c}$ m zurück.'
        wr = [f'Die Geschwindigkeit des Objekts hat in diesem Zeitintervall um ${c}$ m/s zugenommen.', f'Die Geschwindigkeit des Objekts beträgt am Ende des Zeitintervalls ${c}$ m/s.',
              f'Das Objekt legt in diesem Zeitintervall pro Sekunde ${c}$ m zurück.', f'Die mittlere Beschleunigung des Objekts beträgt ${cd}$ m/s².', f'Das Objekt befindet sich am Ende des Zeitintervalls ${c}$ m vom Startpunkt der Bewegung entfernt.']
        V.append(dict(fn='v', what='die Geschwindigkeit (mit $v(t) \\geq 0$)', U='m/s', d=d, c=c, why='Das Integral der (nichtnegativen) Geschwindigkeit ist der zurückgelegte Weg', **four(ok, wr)))
T.write(V)

# ---------------------------------------------------------------- 19 Bruttoinlandsprodukt
T = Alt(P + '19', 'bip-pro-kopf-relative-aenderung-bevoelkerung', 'Bruttoinlandsprodukt', ['typ 1', 'relative änderung', 'prozent', 'wirtschaft'], grade=10, diff=3)
T.mc('a1', 'AN 1.1', 'Dividiert man das nominale Bruttoinlandsprodukt (BIP) einer Volkswirtschaft durch die Einwohnerzahl, so erhält man das BIP pro Kopf.\n\nIn einem Land ist das BIP pro Kopf von $[[o.y1]]$ bis $[[o.y2]]$ um $[[o.p]]\\,\\%$ gestiegen. [[o.info]]\n\nKreuzen Sie die zutreffende Aussage über die relative Änderung des nominalen BIP von $[[o.y1]]$ bis $[[o.y2]]$ an.',
     'Es gilt $\\text{BIP} = (\\text{BIP pro Kopf}) \\cdot (\\text{Einwohnerzahl})$; die Änderungsfaktoren multiplizieren sich.', '[[o.why]], also [[o.a1A]]')
V = []
for p, q, y1, mode in grid([12, 18, 25, 30, 35, 40], [3, 5, 6, 8, 10, -2, -4], [2002, 2005, 2008, 2010], ['known', 'unknown']):
    y2 = y1 + 10
    if mode == 'known':
        info = f'Die Einwohnerzahl hat sich im selben Zeitraum um ${abs(q)}\\,\\%$ {"erhöht" if q > 0 else "verringert"}.'
        r = (1 + p / 100) * (1 + q / 100) - 1
        ok = f'Das nominale BIP ist um ca. ${dm(round(100 * r, 1))}\\,\\%$ gestiegen.'
        wr = [f'Das nominale BIP ist um ca. ${dm(round(p + q, 1))}\\,\\%$ gestiegen.' if p + q != round(100 * r, 1) else f'Das nominale BIP ist um ca. ${dm(round(p * (1 + q / 100) - q, 1))}\\,\\%$ gestiegen.',
              f'Das nominale BIP ist um ca. ${dm(round(100 * ((1 + p / 100) / (1 + q / 100) - 1), 1))}\\,\\%$ gestiegen.', f'Das nominale BIP ist um ca. ${p}\\,\\%$ gestiegen.',
              'Die relative Änderung des nominalen BIP lässt sich aus diesen Angaben nicht ermitteln.']
        why = f'$(1 + {dm(p / 100)}) \\cdot (1 {"+" if q > 0 else "-"} {dm(abs(q) / 100)}) - 1 \\approx {dm(round(r, 4))}$'
    else:
        info = 'Über die Entwicklung der Einwohnerzahl liegen keine Angaben vor.'
        ok = 'Die relative Änderung des nominalen BIP lässt sich aus diesen Angaben nicht ermitteln, weil die Änderung der Einwohnerzahl unbekannt ist.'
        wr = [f'Das nominale BIP ist ebenfalls um ${p}\\,\\%$ gestiegen.', f'Das nominale BIP ist um mehr als ${p}\\,\\%$ gestiegen.',
              f'Das nominale BIP ist um weniger als ${p}\\,\\%$ gestiegen.', 'Das nominale BIP ist gleich geblieben, weil sich nur das BIP pro Kopf verändert hat.']
        why = 'Ohne die Änderung der Einwohnerzahl kann vom BIP pro Kopf nicht auf das BIP geschlossen werden'
    o = four(ok, wr)
    if o:
        V.append(dict(p=p, y1=y1, y2=y2, info=info, why=why, **o))
T.write(V)

# ---------------------------------------------------------------- 20 Änderung einer Datenliste
T = Alt(P + '20', 'datenliste-ergaenzen-gleiches-arithmetisches-mittel', 'Änderung einer Datenliste', ['typ 1', 'arithmetisches mittel', 'datenliste', 'statistik'], grade=10, diff=2)
T.mc('a1', 'WS 1.3', 'Gegeben ist eine Datenliste $x_1, x_2, \\ldots, x_n$ mit $n$ Werten und dem arithmetischen Mittel $a$. Diese Datenliste wird um [[o.kw]] ergänzt. [[o.cond]]\n\nKreuzen Sie den zutreffenden Zusammenhang an.',
     'Die Summe aller Werte ist das Produkt aus Anzahl und arithmetischem Mittel.', '[[o.why]], also [[o.a1A]]')
NW = {1: 'einen Wert $x_{n+1}$', 2: 'zwei Werte $x_{n+1}$ und $x_{n+2}$', 3: 'drei Werte $x_{n+1}$, $x_{n+2}$ und $x_{n+3}$'}
SUM = {1: 'x_{n+1}', 2: 'x_{n+1} + x_{n+2}', 3: 'x_{n+1} + x_{n+2} + x_{n+3}'}
V = []
for k, mode, nnum, an, bn in grid([1, 2, 3], ['same', 'num'], [8, 10, 12, 15, 20], [12, 15, 20, 24, 30], [14, 18, 22, 25, 28]):
    S = SUM[k]
    if mode == 'same':
        cond = 'Das arithmetische Mittel der neuen Datenliste ist ebenfalls $a$.'
        ok = f'${S} = {k if k > 1 else ""}{" \\cdot " if k > 1 else ""}a$'
        wr = [f'${S} = a$' if k > 1 else '$x_{n+1} = 2 \\cdot a$', f'${S} = n \\cdot a$', f'${S} = (n + {k}) \\cdot a$', f'${S} = \\frac{{a}}{{{k}}}$' if k > 1 else '$x_{n+1} = \\frac{a}{n}$', f'${S} = 0$']
        why = f'$(n + {k}) \\cdot a = n \\cdot a + ({S})$'
        V.append(dict(kw=NW[k], cond=cond, why=why, **four(ok, wr)))
    else:
        if an == bn:
            continue
        cond = f'Es gilt $n = {nnum}$ und $a = {an}$; das arithmetische Mittel der neuen Datenliste beträgt ${bn}$.'
        val = (nnum + k) * bn - nnum * an
        ok = f'${S} = {val}$'
        wr = [f'${S} = {x}$' for x in (k * bn, (nnum + k) * bn, k * (bn - an), val + an, val - bn, nnum * (bn - an))]
        why = f'${nnum + k} \\cdot {bn} - {nnum} \\cdot {an} = {val}$'
        o = four(ok, wr)
        if o:
            V.append(dict(kw=NW[k], cond=cond, why=why, **o))
T.write(V)

# ---------------------------------------------------------------- 21 Rot-Grün-Sehschwäche
T = Alt(P + '21', 'sehschwaeche-totale-wahrscheinlichkeit-maenner-frauen', 'Rot-Grün-Sehschwäche', ['typ 1', 'wahrscheinlichkeit', 'totale wahrscheinlichkeit', 'baumdiagramm'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', 'Von einem bestimmten Merkmal ([[o.m]]) sind etwa $[[o.pm]]\\,\\%$ aller Männer und etwa $[[o.pf]]\\,\\%$ aller Frauen betroffen. Der Anteil von Frauen an der betrachteten Bevölkerung liegt bei $[[o.f]]\\,\\%$.\n\nKreuzen Sie die Wahrscheinlichkeit an, dass eine zufällig ausgewählte Person dieser Bevölkerung das Merkmal aufweist.',
     'Verwenden Sie ein Baumdiagramm: erste Stufe Geschlecht, zweite Stufe Merkmal.', '$[[o.fm]] \\cdot [[o.pmd]] + [[o.fd]] \\cdot [[o.pfd]] \\approx [[o.r]]$, also [[o.a1A]]')
V = []
for (m, pm, pf), f in grid([('Rot-Grün-Sehschwäche', 9, .8), ('Rot-Grün-Sehschwäche', 8, .5), ('Farbenblindheit', 5, .4), ('Linkshändigkeit', 12, 9), ('Glatzenbildung bis 50', 40, 4), ('Migräne', 6, 18)], [49, 50.5, 51, 52, 48]):
    fd, fmd, pmd, pfd = f / 100, 1 - f / 100, pm / 100, pf / 100
    r = fmd * pmd + fd * pfd
    vals = [r, (pmd + pfd) / 2, fd * pmd + fmd * pfd, pmd * pfd, pmd + pfd, fmd * pmd]
    vals = [round(v, 4) for v in vals]
    o = four(f'$\\approx {dm(vals[0])}$', [f'$\\approx {dm(v)}$' for v in vals[1:]])
    if o:
        V.append(dict(m=m, pm=dm(pm), pf=dm(pf), f=dm(f), fm=dm(round(fmd, 3)), fd=dm(fd), pmd=dm(pmd), pfd=dm(pfd), r=dm(vals[0]), **o))
T.write(V)

# ---------------------------------------------------------------- 22 Anzahl an Möglichkeiten
T = Alt(P + '22', 'binomialkoeffizienten-gleich-anzahl-bestimmen', 'Anzahl an Möglichkeiten', ['typ 1', 'kombinatorik', 'binomialkoeffizient'], grade=11, diff=2)
T.mc('a1', 'WS 3.2', 'Eine [[o.grp]] besteht aus $n$ [[o.who]]. Aus diesen werden an einem Tag $[[o.k1]]$, an einem anderen Tag $[[o.k2]]$ [[o.who]] ausgewählt, wobei es auf die Reihenfolge nicht ankommt. In beiden Fällen ist die Anzahl der Auswahlmöglichkeiten gleich groß.\n\nKreuzen Sie den Wert von $n$ an.',
     'Es gilt $\\binom{n}{k} = \\binom{n}{n - k}$.', '$\\binom{n}{[[o.k1]]} = \\binom{n}{[[o.k2]]}$ mit $[[o.k1]] \\neq [[o.k2]]$ gilt für $n = [[o.k1]] + [[o.k2]]$, also [[o.a1A]]')
V = []
for (grp, who), k1, k2 in grid([('Mannschaft', 'Spielerinnen'), ('Klasse', 'Schülerinnen und Schülern'), ('Chorgruppe', 'Sängerinnen und Sängern'), ('Jury', 'Personen')], range(2, 9), range(3, 13)):
    if k2 <= k1:
        continue
    n = k1 + k2
    wr = [k1 * k2, k2 - k1, n - 1, n + 1, 2 * k2, max(k1, k2) + 1]
    o = four(f'$n = {n}$', [f'$n = {w}$' for w in wr if w > k2 or w == k2 - k1])
    if o:
        V.append(dict(grp=grp, who=who, k1=k1, k2=k2, **o))
T.write(V)

skip(P + '23', 'im-srdp-pool', 'srdp-ws-blutgruppe-terme-zuordnen')

# ---------------------------------------------------------------- 24 Konfidenzintervall verkürzen
T = Alt(P + '24', 'konfidenzintervall-breite-stichprobenumfang-vergleichen', 'Konfidenzintervall verkürzen', ['typ 1', 'konfidenzintervall', 'stichprobenumfang', 'breite'], grade=12, diff=2)
T.mc('a1', 'WS 4.1', 'Ein Unternehmen befragt $[[o.n0]]$ zufällig ausgewählte Haushalte und erhält ein symmetrisches $[[o.g]]$-%-Konfidenzintervall für den unbekannten Anteil aller Haushalte, die seine Produkte kennen.\n\nBei einer anderen Befragung von $n$ zufällig ausgewählten Haushalten ergibt sich derselbe Wert für die relative Häufigkeit. Das mit derselben Methode ermittelte $[[o.g]]$-%-Konfidenzintervall ist [[o.cond]] als jenes der ersten Befragung.\n\nKreuzen Sie die zutreffende Angabe für $n$ an.',
     'Die Breite des Konfidenzintervalls ist proportional zu $\\frac{1}{\\sqrt{n}}$.', '[[o.why]], also [[o.a1A]]')
V = []
for n0, g, mode in grid([200, 400, 500, 600, 800, 900, 1000, 1200], [90, 95, 99], ['kleiner', 'groesser', 'halb', 'doppelt', 'drittel']):
    if mode == 'kleiner':
        cond, ok, why = 'schmäler', f'$n > {n0}$', 'Eine geringere Breite erfordert einen größeren Stichprobenumfang'
    elif mode == 'groesser':
        cond, ok, why = 'breiter', f'$n < {n0}$', 'Eine größere Breite ergibt sich bei einem kleineren Stichprobenumfang'
    elif mode == 'halb':
        cond, ok, why = 'halb so breit', f'$n = {4 * n0}$', 'Halbe Breite erfordert den vierfachen Stichprobenumfang'
    elif mode == 'doppelt':
        if n0 % 4:
            continue
        cond, ok, why = 'doppelt so breit', f'$n = {n0 // 4}$', 'Doppelte Breite ergibt sich bei einem Viertel des Stichprobenumfangs'
    else:
        cond, ok, why = 'nur ein Drittel so breit', f'$n = {9 * n0}$', 'Ein Drittel der Breite erfordert den neunfachen Stichprobenumfang'
    wr = [f'$n > {n0}$', f'$n < {n0}$', f'$n = {n0}$', f'$n = {2 * n0}$', f'$n = {4 * n0}$', f'$n = {n0 // 2}$', f'$n = {3 * n0}$', f'$n = {9 * n0}$']
    V.append(dict(n0=n0, g=g, cond=cond, why=why, **four(ok, wr)))
T.write(V)
