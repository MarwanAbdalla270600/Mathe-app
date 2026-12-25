"""Altmatura AHS, 1. Nebentermin 2024 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Koordinaten als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2
from t1lib import frac, col, poly

seed(24021)
P = 'ahs-2024-PT2-1-'

# ---------------------------------------------------------------- 01 Wissen über Zahlenmengen
T = Alt(P + '01', 'zahlenmengen-terme-natuerlicher-zahlen', 'Wissen über Zahlenmengen', ['typ 1', 'zahlenmengen', 'natuerliche-zahlen', 'ganze-zahlen'], grade=9, diff=2)
T.gap('a1', 'AG 1.1', 'Gegeben sind zwei natürliche Zahlen $a$ und $b$ mit $b > a > 0$.\n\nErgänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. In jedem Fall ist $[[o.e1]]$ eine **(1)** und $[[o.e2]]$ eine **(2)**.',
      'Überlegen Sie für jeden Term das Vorzeichen und ob das Ergebnis ganzzahlig sein muss.', '$[[o.e1]]$ ist eine [[o.a1g1a]], $[[o.e2]]$ ist eine [[o.a1g2a]].')
CAT = {'N': 'natürliche Zahl', 'Z': 'ganze, aber keine natürliche Zahl', 'Q': 'rationale, aber keine ganze Zahl'}
EX = [('b - a', 'N'), ('a + b', 'N'), ('a \\cdot b', 'N'), ('(a - b)^2', 'N'), ('b^2 - a^2', 'N'), ('a \\cdot (b - a)', 'N'),
      ('a - b', 'Z'), ('-a \\cdot b', 'Z'), ('a^2 - b^2', 'Z'), ('a - 2 \\cdot b', 'Z'), ('(a - b) \\cdot b', 'Z'),
      ('\\frac{a}{b}', 'Q'), ('\\frac{a}{a + b}', 'Q'), ('\\frac{b - a}{2 \\cdot b}', 'Q')]
V = []
for (e1, c1), (e2, c2) in itertools.permutations(EX, 2):
    if c1 == c2 and R.random() < 0.6:
        continue
    o1 = [CAT[c1]] + [CAT[c] for c in CAT if c != c1]
    o2 = [CAT[c2]] + [CAT[c] for c in CAT if c != c2]
    V.append(dict(e1=e1, e2=e2, a1g1a=o1[0], a1g1b=o1[1], a1g1c=o1[2], a1g2a=o2[0], a1g2b=o2[1], a1g2c=o2[2]))
T.write(V)

# ---------------------------------------------------------------- 02 Kugelvolumen
T = Alt(P + '02', 'volumen-skalierung-faktor', 'Kugelvolumen', ['typ 1', 'volumen', 'formel', 'skalierung'], grade=9, diff=2)
T.mc('a1', 'FA 1.8', '[[o.ctx]]\n\nKreuzen Sie den zutreffenden Wert von $k$ an.', 'Setzen Sie die neuen Maße in die Volumsformel ein und vergleichen Sie mit dem ursprünglichen Volumen.', '[[o.why]], also [[o.a1A]]')
V = []
for body, c, d in grid(['kugel', 'wuerfel', 'zylinder', 'kegel'], [2, 3, 4, Fr(1, 2), 5], [1, 2, 3, Fr(1, 2), 4]):
    if body in ('kugel', 'wuerfel'):
        if d != 1:
            continue
        k = Fr(c) ** 3
        nm, f, m = ('Kugel', 'V = \\frac{4}{3} \\cdot \\pi \\cdot r^3', 'den Radius') if body == 'kugel' else ('Würfel', 'V = a^3', 'die Kantenlänge')
        var = 'r' if body == 'kugel' else 'a'
        ctx = f'{"Eine bestimmte Kugel hat den Radius $r$" if body == "kugel" else "Ein bestimmter Würfel hat die Kantenlänge $a$"} und das Volumen $V$ (${var}, V \\in \\mathbb{{R}}^+$). {"Eine andere Kugel" if body == "kugel" else "Ein anderer Würfel"} hat {m} ${frac(c)} \\cdot {var}$ und das Volumen $k \\cdot V$.'
        why = f'${f}$; mit ${frac(c)} \\cdot {var}$ statt ${var}$ wird das Volumen mit $({frac(c)})^3$ multipliziert'
        w = [Fr(c) ** 2, 3 * Fr(c), Fr(c)]
    else:
        if d == 1 and c in (Fr(1, 2), 5):
            continue
        k = Fr(c) ** 2 * Fr(d)
        nm = 'Drehzylinder' if body == 'zylinder' else 'Drehkegel'
        f = 'V = r^2 \\cdot \\pi \\cdot h' if body == 'zylinder' else 'V = \\frac{1}{3} \\cdot r^2 \\cdot \\pi \\cdot h'
        ctx = f'Ein bestimmter {nm} hat den Radius $r$, die Höhe $h$ und das Volumen $V$ ($r, h, V \\in \\mathbb{{R}}^+$). Ein anderer {nm} hat den Radius ${frac(c)} \\cdot r$, die Höhe ${frac(d)} \\cdot h$ und das Volumen $k \\cdot V$.'
        why = f'${f}$; der Radius geht quadratisch, die Höhe linear ein: $k = ({frac(c)})^2 \\cdot {frac(d)}$'
        w = [Fr(c) * Fr(d), Fr(c) ** 2 * Fr(d) ** 2, Fr(c) * Fr(d) ** 2, Fr(c) ** 3 * Fr(d)]
    w = [x for x in dict.fromkeys(w) if x != k][:3]
    if len(w) < 3:
        continue
    V.append(dict(ctx=ctx, why=why, a1A=f'$k = {frac(k)}$', a1B=f'$k = {frac(w[0])}$', a1C=f'$k = {frac(w[1])}$', a1D=f'$k = {frac(w[2])}$'))
T.write(V)

# ---------------------------------------------------------------- 03 Sprachreise
T = Alt(P + '03', 'ungleichung-teilnehmende-begleitpersonen', 'Sprachreise', ['typ 1', 'ungleichung', 'text-in-term', 'modellieren'], grade=9, diff=2)
T.mc('a1', 'AG 2.4', 'An [[o.ev]] nehmen $U$ Schüler/innen der Unterstufe, $O$ Schüler/innen der Oberstufe und $B$ Begleitpersonen teil. Die Gesamtanzahl der Schüler/innen (Unterstufe und Oberstufe) ist [[o.rel]] das [[o.n]]-Fache der Anzahl der Begleitpersonen.\n\n'
     'Kreuzen Sie die Ungleichung an, die diesen Zusammenhang beschreibt.', 'Die Gesamtanzahl der Schüler/innen ist $U + O$; „das [[o.n]]-Fache der Anzahl der Begleitpersonen“ ist $[[o.n]] \\cdot B$.', '[[o.a1A]]')
REL = {'mindestens so groß wie': '\\geq', 'höchstens so groß wie': '\\leq', 'größer als': '>', 'kleiner als': '<'}
FLIP = {'\\geq': '\\leq', '\\leq': '\\geq', '>': '<', '<': '>'}
V = []
for ev, rel, n in grid(['einer Sprachreise', 'einer Skiwoche', 'einem Schulausflug', 'einer Projektwoche'], list(REL), [5, 6, 8, 10, 12, 4]):
    s = REL[rel]
    V.append(dict(ev=ev, rel=rel, n=n, a1A=f'$U + O {s} {n} \\cdot B$', a1B=f'${n} \\cdot (U + O) {s} B$', a1C=f'$U + O {FLIP[s]} {n} \\cdot B$', a1D=f'$U + O {s} B + {n}$'))
T.write(V)

# ---------------------------------------------------------------- 04–06 im SRDP-Pool
skip(P + '04', 'im-srdp-pool', 'srdp-ag-vektoren-in-r3-normalvektor-aussagen')
skip(P + '05', 'im-srdp-pool', 'srdp-ag-wegbeschreibung-rechter-winkel')
skip(P + '06', 'im-srdp-pool', 'srdp-ag-sinus-und-cosinus-groesstes-intervall')

# ---------------------------------------------------------------- 07 Gewinn
T = Alt(P + '07', 'gewinn-gewinnschwelle-gewinnmaximum', 'Gewinn', ['typ 1', 'kostenfunktion', 'erloesfunktion', 'gewinn'], grade=10, diff=3)
T.gap('a1', 'FA 1.7', 'Für ein bestimmtes Produkt gilt mit der Erlösfunktion $E$ und der Kostenfunktion $K$:\n\n$E(x) = [[o.E]]$ und $K(x) = [[o.K]]$\n\n($x$ in Mengeneinheiten, $E(x)$, $K(x)$ in Geldeinheiten). Alle produzierten Mengeneinheiten werden auch verkauft.\n\n'
      'Ein positiver Gewinn wird erstmals bei mehr als $x_1$ Mengeneinheiten erzielt. Der Gewinn ist bei $x_2$ Mengeneinheiten maximal.\n\nErgänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Es gilt **(1)** und **(2)**.',
      'Stellen Sie die Gewinnfunktion $G(x) = E(x) - K(x)$ auf. $x_1$ ist die kleinere Nullstelle von $G$, $x_2$ die Extremstelle von $G$.', '$G(x) = [[o.G]]$ hat die Nullstellen $[[o.u]]$ und $[[o.w]]$ und die Maximumstelle $[[o.v]]$, also [[o.a1g1a]] und [[o.a1g2a]].')
V = []
for a, (u, w), c in grid([Fr(1, 1000), Fr(1, 500), Fr(1, 2000)], [(50, 250), (75, 275), (50, 300), (100, 300), (25, 225), (60, 260), (40, 320)], [Fr(1, 10), Fr(1, 5), Fr(3, 10), Fr(1, 4)]):
    b = c + a * (u + w)
    F = a * u * w
    v = Fr(u + w, 2)
    emax = b / (2 * a)
    if F.denominator > 100 or b.denominator > 1000:
        continue
    E = f'-{dm(float(a))} \\cdot x^2 + {dm(float(b))} \\cdot x'
    K = f'{dm(float(c))} \\cdot x + {dm(float(F))}'
    G = f'-{dm(float(a))} \\cdot x^2 + {dm(float(b - c))} \\cdot x - {dm(float(F))}'
    g1 = [u, w, round(float(F / c))]
    g2 = [v, round(float(emax), 1), w]
    V.append(dict(E=E, K=K, G=G, u=u, w=w, v=dm(float(v)), a1g1a=f'$x_1 = {g1[0]}$', a1g1b=f'$x_1 = {g1[1]}$', a1g1c=f'$x_1 = {dm(g1[2])}$',
                  a1g2a=f'$x_2 = {dm(float(g2[0]))}$', a1g2b=f'$x_2 = {dm(g2[1])}$', a1g2c=f'$x_2 = {g2[2]}$'))
T.write(V)

# ---------------------------------------------------------------- 08, 09 im SRDP-Pool
skip(P + '08', 'im-srdp-pool', 'srdp-fa-parameter-lineare-funktion')
skip(P + '09', 'im-srdp-pool', 'srdp-fa-wassermenge-differenz-interpretieren')

# ---------------------------------------------------------------- 10 Sauerstoff
T = Alt(P + '10', 'sauerstoff-exponentialfunktion-halbierung', 'Sauerstoff', ['typ 1', 'exponentialfunktion', 'halbwertszeit', 'tabelle'], grade=10, diff=3)
T.mc('a1', 'FA 5.5', 'Die Funktion $S$ ordnet der Temperatur $T$ von Wasser die maximale Aufnahmefähigkeit $S(T)$ von reinem Sauerstoff zu ($T$ in °C, $S(T)$ in mg/L).\n\n'
     '| Temperatur $T$ (in °C) | $0$ | $[[o.t1]]$ |\n|---|---|---|\n| $S(T)$ (in mg/L) | $[[o.s0]]$ | $[[o.s1]]$ |\n\nEs wird angenommen, dass $S$ eine Exponentialfunktion ist.\n\n'
     'Kreuzen Sie die Temperatur $T_1$ an, bei der $S(T_1)$ nur mehr halb so groß wie $S(0)$ ist.', 'Mit $S(T) = [[o.s0]] \\cdot b^T$ folgt $b^{[[o.t1]]} = \\frac{[[o.s1]]}{[[o.s0]]}$. Lösen Sie dann $b^{T_1} = 0{,}5$.',
     '$T_1 = [[o.t1]] \\cdot \\frac{\\ln(0{,}5)}{\\ln\\left(\\frac{[[o.s1]]}{[[o.s0]]}\\right)} \\approx [[o.T]]$, also [[o.a1A]]')
V = []
for s0, ratio, t1 in grid([14.6, 12.8, 10.4, 16.2, 9.6, 11.0], [0.62, 0.7, 0.55, 0.8, 0.75], [10, 20, 15, 25]):
    s1 = round(s0 * ratio, 1)
    T1 = t1 * math.log(0.5) / math.log(s1 / s0)
    lin = t1 * (s0 / 2) / (s0 - s1)
    w2 = t1 * math.log(s1 / s0) / math.log(0.5)
    w3 = 2 * t1 * (s1 / s0)
    opts = [round(T1, 1), round(lin, 1), round(w2, 1), round(w3, 1)]
    if len(set(opts)) < 4:
        continue
    V.append(dict(t1=t1, s0=dm(s0), s1=dm(s1), T=dm(opts[0]), a1A=f'$T_1 \\approx {dm(opts[0])}$ °C', a1B=f'$T_1 \\approx {dm(opts[1])}$ °C', a1C=f'$T_1 \\approx {dm(opts[2])}$ °C', a1D=f'$T_1 \\approx {dm(opts[3])}$ °C'))
T.write(V)

# ---------------------------------------------------------------- 11–13 im SRDP-Pool
skip(P + '11', 'im-srdp-pool', 'srdp-fa-gammastrahlung-abnahme-pro-cm')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-periodenlaengen-verhaeltnis-lueckentext')
skip(P + '13', 'im-srdp-pool', 'srdp-an-preisunterschied-relativ')

# ---------------------------------------------------------------- 14 Differenzen- und Differenzialquotient
T = Alt(P + '14', 'differenzenquotient-differenzialquotient-polynom-3-grades', 'Differenzen- und Differenzialquotient', ['typ 1', 'differenzenquotient', 'differenzialquotient', 'polynomfunktion'], grade=11, diff=3)
T.mc2('a1', 'AN 1.2', 'Gegeben ist die Polynomfunktion 3. Grades $f$ mit $f(x) = [[o.f]]$.\n\nKreuzen Sie die beiden auf die Funktion $f$ zutreffenden Aussagen an.',
      'Berechnen Sie die benötigten Funktionswerte und $f\'(x) = [[o.d]]$. Der Differenzenquotient ist die Steigung der Sekante, der Differenzialquotient die Steigung der Tangente.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for cs in [(1, 0, -3, 0), (1, -3, 0, 2), (-1, 0, 3, 1), (1, 0, -12, 0), (-1, 3, 0, -2), (1, -6, 9, 0), (-1, 6, -9, 1), (1, 3, 0, -1)]:
    f = lambda x: sum(c * x ** (3 - i) for i, c in enumerate(cs))
    d = lambda x: sum(c * (3 - i) * x ** (2 - i) for i, c in enumerate(cs[:3]))
    dstr = poly([c * (3 - i) for i, c in enumerate(cs[:3])])
    xs = range(-4, 5)
    S = []
    for p, q in itertools.combinations(xs, 2):
        dq = Fr(f(q) - f(p), q - p)
        S.append((f'$\\frac{{f({q}) - f({p})}}{{{q} - {"(" + str(p) + ")" if p < 0 else p}}} > 0$', dq > 0, dq == 0))
        S.append((f'$\\frac{{f({q}) - f({p})}}{{{q} - {"(" + str(p) + ")" if p < 0 else p}}} > f\'({p})$', dq > d(p), dq == d(p)))
        S.append((f'$f\'({q}) < f\'({p})$', d(q) < d(p), d(q) == d(p)))
    for p in xs:
        S.append((f'$f\'({p}) < 0$', d(p) < 0, d(p) == 0))
    S = [(s, t) for s, t, z in S if not z]
    tr = [s for s, t in S if t]
    fa = [s for s, t in S if not t]
    for _ in range(12):
        a2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        V.append(dict(f=poly(list(cs)), d=dstr, a1R1=a2[0], a1R2=a2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 15–18 im SRDP-Pool
skip(P + '15', 'im-srdp-pool', 'srdp-an-stammfunktionswerte-aus-flaechen')
skip(P + '16', 'im-srdp-pool', 'srdp-an-ableitungen-zweier-funktionen-graphisch')
skip(P + '17', 'im-srdp-pool', 'srdp-an-integral-null-obere-grenze')
skip(P + '18', 'im-srdp-pool', 'srdp-an-summenregel-geometrisch')

# ---------------------------------------------------------------- 19 Mailadressen
T = Alt(P + '19', 'mailadressen-relative-anteile-vierfeldertafel', 'Mailadressen', ['typ 1', 'relative-haeufigkeit', 'tabelle', 'anteil'], grade=9, diff=2)
T.gap('a1', 'WS 1.1', 'Bei einer Umfrage wurden Jugendliche und Erwachsene dazu befragt, wie viele [[o.ding]] sie verwenden:\n\n| | höchstens [[o.g]] | mehr als [[o.g]] |\n|---|---|---|\n| Jugendliche | $[[o.j1]]$ | $[[o.j2]]$ |\n| Erwachsene | $[[o.e1]]$ | $[[o.e2]]$ |\n\n'
      '$p$ ist der relative Anteil aller befragten Personen, die mehr als [[o.g]] [[o.ding]] verwenden; $q$ ist der relative Anteil der befragten Jugendlichen, die mehr als [[o.g]] [[o.ding]] verwenden.\n\nErgänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Es gilt **(1)** und **(2)**.',
      'Achten Sie bei jedem Anteil darauf, worauf er sich bezieht (Grundwert): auf alle Befragten oder nur auf die Jugendlichen.', '$p = \\frac{[[o.j2]] + [[o.e2]]}{[[o.n]]}$, $q = \\frac{[[o.j2]]}{[[o.j1]] + [[o.j2]]}$, also [[o.a1g1a]] und [[o.a1g2a]].')
V = []
for (ding, g), (j1, j2), (e1, e2) in grid([('Mailadressen', 2), ('Social-Media-Accounts', 3), ('Streamingdienste', 2), ('Messenger-Apps', 3)],
                                          [(205, 295), (150, 350), (240, 160), (180, 220), (120, 280), (300, 200)], [(935, 565), (700, 800), (1020, 480), (640, 360), (880, 720)]):
    n = j1 + j2 + e1 + e2
    p = Fr(j2 + e2, n)
    q = Fr(j2, j1 + j2)
    gp = [p, Fr(j2 + e2, e1 + e2), Fr(j2, n)]
    gq = [q, Fr(j2, j2 + e2), Fr(j1, j1 + j2)]
    pc = lambda v, x: f'${v} = {dm(float(x))}$' if Fr(x * 1000).denominator == 1 else f'${v} \\approx {dm(round(float(x), 3))}$'
    V.append(dict(ding=ding, g=g, j1=j1, j2=j2, e1=e1, e2=e2, n=n, a1g1a=pc('p', gp[0]), a1g1b=pc('p', gp[1]), a1g1c=pc('p', gp[2]),
                  a1g2a=pc('q', gq[0]), a1g2b=pc('q', gq[1]), a1g2c=pc('q', gq[2])))
T.write(V)

# ---------------------------------------------------------------- 20–24 im SRDP-Pool
skip(P + '20', 'im-srdp-pool', 'srdp-ws-statistische-kennzahlen-geordnete-liste')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-fussballmannschaft-koerpergroessen')
skip(P + '22', 'im-srdp-pool', 'srdp-ws-kugeln-im-gefaess')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-erwartungswerte-standardabweichungen-parameter-a')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-experiment-term-hoechstens-k')
