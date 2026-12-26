"""Altmatura AHS, 2. Nebentermin 2018 (Jänner 2019) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu, Phi
from t1lib import frac, col, poly

seed(18031)
P = 'ahs-2018-PT3-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
pc = lambda x, d=1: f'{dm(round(100 * x, d))}\\,\\%'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


# ---------------------------------------------------------------- 01 Zahlen und Zahlenmengen
T = Alt(P + '01', 'konkrete-zahlen-zahlenmengen-zugehoerigkeit', 'Zahlen und Zahlenmengen', ['typ 1', 'zahlenmengen', 'komplexe zahlen', 'irrationale zahlen'], grade=9, diff=1)
T.mc2('a1', 'AG 1.1', 'Nachstehend sind Aussagen über Zahlen und Zahlenmengen angeführt.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Vereinfachen Sie jede Zahl zuerst und ordnen Sie sie der kleinsten Zahlenmenge $\\mathbb{N} \\subset \\mathbb{Z} \\subset \\mathbb{Q} \\subset \\mathbb{R} \\subset \\mathbb{C}$ zu.', 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“')
SETS = ['N', 'Z', 'Q', 'R', 'C']
NUMS = [('-\\sqrt{9}', 'Z'), ('\\sqrt{-4}', 'C'), ('\\sqrt{-2}', 'C'), ('1{,}\\dot{5}', 'Q'), ('0{,}\\dot{3}', 'Q'), ('\\pi', 'R'), ('\\sqrt{2}', 'R'), ('\\sqrt{12}', 'R'),
        ('3', 'N'), ('\\frac{-8}{2}', 'Z'), ('\\sqrt{2} \\cdot \\sqrt{8}', 'N'), ('0{,}25', 'Q'), ('\\sqrt{\\frac{4}{9}}', 'Q'), ('-\\frac{3}{7}', 'Q'), ('\\mathrm{i}^2', 'Z'), ('\\sqrt[3]{-8}', 'Z')]
mem = lambda m, s: SETS.index(m) <= SETS.index(s)
V = []
for _ in range(60):
    st = []
    for x, m in R.sample(NUMS, 8):
        kind = R.choice(['in', 'nur', 'irr', 'notin'])
        if kind == 'in':
            s = R.choice(SETS[:4] if m != 'C' else SETS); st.append((f'Die Zahl ${x}$ ist ein Element der Menge $\\mathbb{{{s}}}$.', mem(m, s)))
        elif kind == 'nur':
            i = R.randrange(1, 5); s1, s0 = SETS[i], SETS[i - 1]
            st.append((f'${x}$ ist in $\\mathbb{{{s1}}}$ enthalten, nicht aber in $\\mathbb{{{s0}}}$.', m == s1))
        elif kind == 'irr':
            st.append((f'${x}$ ist eine irrationale Zahl.', m == 'R'))
        else:
            s = R.choice(SETS[:4]); st.append((f'${x}$ ist nicht in $\\mathbb{{{s}}}$ enthalten.', not mem(m, s)))
    st += [('Es gibt mindestens eine Zahl, die in $\\mathbb{N}$ enthalten ist, nicht aber in $\\mathbb{Z}$.', False), ('Jede ganze Zahl ist auch eine rationale Zahl.', True)]
    tr = list(dict.fromkeys(s for s, t in st if t)); fa = list(dict.fromkeys(s for s, t in st if not t))
    if len(tr) >= 2 and len(fa) >= 3:
        V += pick(tr, fa, 1)
T.write(V)

# ---------------------------------------------------------------- 02 Zusammenhänge durch Gleichungen
T = Alt(P + '02', 'zusammenhaenge-zweier-zahlen-gleichungen-zuordnen', 'Darstellung von Zusammenhängen durch Gleichungen', ['typ 1', 'gleichungen', 'prozent', 'zuordnen'], grade=9, diff=1)
T.match('a1', 'AG 2.1', 'Ordnen Sie den vier Beschreibungen eines Zusammenhangs zweier Zahlen $a$ und $b$ mit $a, b \\in \\mathbb{R}^+$ jeweils die entsprechende Gleichung zu.',
        'Übersetzen Sie jede Beschreibung Wort für Wort: „$p\\,\\%$ von $a$“ bedeutet $\\frac{p}{100} \\cdot a$, „um $p\\,\\%$ größer als $b$“ bedeutet $(1 + \\frac{p}{100}) \\cdot b$.', '[[o.l1]] ↔ [[o.r1]]; [[o.l2]] ↔ [[o.r2]]; [[o.l3]] ↔ [[o.r3]]; [[o.l4]] ↔ [[o.r4]]')
V = []
WORD = {2: ('halb', 'doppelt'), 3: ('ein Drittel', 'dreimal'), 4: ('ein Viertel', 'viermal')}
for k, p, sw in grid([2, 3, 4], [2, 3, 4, 5, 6, 8, 12, 15, 20, 25], [0, 1, 2, 3]):
    q = dm(p / 100); up = dm(1 + p / 100); dn = dm(1 - p / 100)
    x, y = ('a', 'b') if sw % 2 == 0 else ('b', 'a')
    small = f'${x}$ ist {WORD[k][0]} so groß wie ${y}$.' if sw < 2 else f'${y}$ ist {WORD[k][1]} so groß wie ${x}$.'
    L = [(small, f'${k} \\cdot {x} = {y}$'),
         (f'${y}$ ist ${p}\\,\\%$ von ${x}$.', f'${y} = {q} \\cdot {x}$'),
         (f'${x}$ ist um ${p}\\,\\%$ größer als ${y}$.', f'${x} = {up} \\cdot {y}$'),
         (f'${y}$ ist um ${p}\\,\\%$ kleiner als ${x}$.', f'${y} = {dn} \\cdot {x}$')]
    dis = [f'${k} \\cdot {y} = {x}$', f'${x} = {q} \\cdot {y}$', f'${y} = {up} \\cdot {x}$', f'${dm(1 + p / 10)} \\cdot {y} = {x}$']
    dis = [d for d in dis if d not in [l[1] for l in L]]
    d2 = R.sample(dis, 2)
    V.append(dict(**{f'a1l{i + 1}': L[i][0] for i in range(4)}, **{f'a1r{i + 1}': L[i][1] for i in range(4)}, a1r5=d2[0], a1r6=d2[1],
                  l1=L[0][0], l2=L[1][0], l3=L[2][0], l4=L[3][0], r1=L[0][1], r2=L[1][1], r3=L[2][1], r4=L[3][1]))
T.write(V)

skip(P + '03', 'im-srdp-pool', 'srdp-ag-gleichungssystem-unendlich-viele-loesungen-a-und-b')

# ---------------------------------------------------------------- 04 Parallele Geraden
T = Alt(P + '04', 'parallele-nicht-identische-geraden-aussagen', 'Parallele Geraden', ['typ 1', 'vektoren', 'parameterdarstellung', 'lagebeziehung'], grade=10, diff=2)
T.mc2('a1', 'AG 3.4', 'Gegeben sind die Parameterdarstellungen zweier Geraden $g\\colon X = P + t \\cdot \\vec{u}$ und $h\\colon X = Q + s \\cdot \\vec{v}$ mit $s, t \\in \\mathbb{R}$ und $\\vec{u}, \\vec{v} \\neq \\vec{0}$.\n\nKreuzen Sie die beiden Aussagen an, die unter der Voraussetzung, dass die beiden Geraden [[o.cond]], stets zutreffen.',
      'Parallele Geraden haben parallele Richtungsvektoren. Identische Geraden haben zusätzlich alle Punkte gemeinsam.', 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“')
PAR_T = ['$\\vec{u} = a \\cdot \\vec{v}$ für ein $a \\in \\mathbb{R} \\setminus \\{0\\}$', '$Q \\notin g$', '$P \\notin h$', '$g$ und $h$ haben keinen gemeinsamen Punkt', '$\\overrightarrow{PQ}$ ist kein Vielfaches von $\\vec{u}$']
PAR_F = ['$P = Q$', '$P \\in h$', '$\\vec{u} \\cdot \\vec{v} = 0$', '$Q \\in g$', '$\\vec{u} = \\vec{v}$', '$g$ und $h$ schneiden einander in genau einem Punkt', '$\\overrightarrow{PQ} = a \\cdot \\vec{v}$ für ein $a \\in \\mathbb{R}$']
ID_T = ['$\\vec{u} = a \\cdot \\vec{v}$ für ein $a \\in \\mathbb{R} \\setminus \\{0\\}$', '$Q \\in g$', '$P \\in h$', '$\\overrightarrow{PQ} = a \\cdot \\vec{u}$ für ein $a \\in \\mathbb{R}$']
ID_F = ['$P = Q$', '$Q \\notin g$', '$\\vec{u} \\cdot \\vec{v} = 0$', '$\\vec{u} = \\vec{v}$', '$g$ und $h$ haben keinen gemeinsamen Punkt', '$g$ und $h$ schneiden einander in genau einem Punkt']
V = [dict(cond='zueinander parallel, aber nicht identisch sind', **d) for d in pick(PAR_T, PAR_F, 40)]
V += [dict(cond='identisch sind', **d) for d in pick(ID_T, ID_F, 20)]
T.write(V)

# ---------------------------------------------------------------- 05 Beziehung zwischen Vektoren
T = Alt(P + '05', 'normale-vektoren-parameter-in-abhaengigkeit', 'Beziehung zwischen Vektoren', ['typ 1', 'vektoren', 'skalarprodukt', 'normal'], grade=10, diff=2)
T.mc('a1', 'AG 3.3', 'Gegeben sind die Vektoren $\\vec{a} = [[o.a]]$ und $\\vec{b} = [[o.b]]$ mit $m, n \\in \\mathbb{R} \\setminus \\{0\\}$.\n\nDie Vektoren $\\vec{a}$ und $\\vec{b}$ sollen aufeinander normal stehen. Kreuzen Sie an, wie $n$ in diesem Fall von $m$ abhängt.',
     'Zwei Vektoren stehen genau dann normal aufeinander, wenn ihr Skalarprodukt null ist.', '$\\vec{a} \\cdot \\vec{b} = [[o.sp]] = 0$, also [[o.a1A]]')
term = lambda q: ('m' if q == 1 else '-m' if q == -1 else f'{fr(q)} \\cdot m')
V = []
for p, q, r in grid([1, 2, 3, 4, 5, -2, -3], [1, 2, 3, 4, 5, 6, -2], [2, 3, 5, 10, -4]):
    if p == q:
        continue
    c = Fr(-p * r, q)
    opts = [c, -c, Fr(-q, p * r), Fr(-q * r, p)]
    if len(set(opts)) < 4:
        continue
    V.append(dict(a=f'\\begin{{pmatrix}} {p} \\\\ {q} \\end{{pmatrix}}', b=f'\\begin{{pmatrix}} {r} \\cdot m \\\\ n \\end{{pmatrix}}', sp=f'{p * r} \\cdot m {"+" if q > 0 else "-"} {abs(q)} \\cdot n',
                  **{f'a1{k}': f'$n = {term(o)}$' for k, o in zip('ABCD', opts)}))
T.write(V)

skip(P + '06', 'im-srdp-pool', 'srdp-ag-viereck-winkelfunktion-trapez')

# ---------------------------------------------------------------- 07 Eigenschaften von Funktionsgraphen
T = Alt(P + '07', 'eigenschaften-monotonie-kruemmung-funktionsterme-zuordnen', 'Eigenschaften von Funktionsgraphen', ['typ 1', 'monotonie', 'krümmung', 'funktionen', 'zuordnen'], grade=11, diff=2)
T.match('a1', 'FA 1.5', 'Nachstehend sind Eigenschaften von Funktionen $f\\colon \\mathbb{R} \\to \\mathbb{R}$ sowie Funktionsterme angeführt.\n\nOrdnen Sie den vier Eigenschaften jeweils den passenden Funktionsterm zu.',
        'Untersuchen Sie das Vorzeichen von $f\'$ (Monotonie) und $f\'\'$ (Krümmung) auf dem jeweiligen Intervall.', '[[o.sol]]')
FN = [('x^3', lambda x: 3 * x * x, lambda x: 6 * x), ('-x^3', lambda x: -3 * x * x, lambda x: -6 * x), ('x^2', lambda x: 2 * x, lambda x: 2), ('-x^2', lambda x: -2 * x, lambda x: -2),
      ('\\mathrm{e}^x', math.exp, math.exp), ('-\\mathrm{e}^x', lambda x: -math.exp(x), lambda x: -math.exp(x)), ('\\mathrm{e}^{-x}', lambda x: -math.exp(-x), lambda x: math.exp(-x)),
      ('-\\mathrm{e}^{-x}', lambda x: math.exp(-x), lambda x: -math.exp(-x)), ('2 \\cdot x + 1', lambda x: 2, lambda x: 0), ('-x + 3', lambda x: -1, lambda x: 0),
      ('(x - 1)^2', lambda x: 2 * (x - 1), lambda x: 2), ('-(x + 1)^2', lambda x: -2 * (x + 1), lambda x: -2), ('x^3 + 3 \\cdot x', lambda x: 3 * x * x + 3, lambda x: 6 * x), ('x^4', lambda x: 4 * x ** 3, lambda x: 12 * x * x),
      ('x^3 - 3 \\cdot x', lambda x: 3 * x * x - 3, lambda x: 6 * x), ('-x^3 + 3 \\cdot x', lambda x: -3 * x * x + 3, lambda x: -6 * x), ('x^2 - 4 \\cdot x', lambda x: 2 * x - 4, lambda x: 2),
      ('(x + 2)^2', lambda x: 2 * x + 4, lambda x: 2), ('-x^2 + 2 \\cdot x', lambda x: -2 * x + 2, lambda x: -2), ('-(x - 2)^2', lambda x: -2 * x + 4, lambda x: -2)]
XS_ALL = [i / 10 for i in range(-60, 61) if i]
XS_NEG = [x for x in XS_ALL if x < 0]
PROPS = [('Die Funktion ist auf ihrem gesamten Definitionsbereich monoton steigend.', lambda d1, d2: all(d1(x) >= 0 for x in XS_ALL)),
         ('Die Funktion ist auf ihrem gesamten Definitionsbereich monoton fallend.', lambda d1, d2: all(d1(x) <= 0 for x in XS_ALL)),
         ('Die Funktion ist auf ihrem gesamten Definitionsbereich negativ gekrümmt (rechtsgekrümmt).', lambda d1, d2: all(d2(x) < 0 for x in XS_ALL)),
         ('Die Funktion ist auf ihrem gesamten Definitionsbereich positiv gekrümmt (linksgekrümmt).', lambda d1, d2: all(d2(x) > 0 for x in XS_ALL)),
         ('Die Funktion ist auf dem Intervall $(-\\infty; 0)$ positiv gekrümmt (linksgekrümmt).', lambda d1, d2: all(d2(x) > 0 for x in XS_NEG)),
         ('Die Funktion ist auf dem Intervall $(-\\infty; 0)$ monoton fallend.', lambda d1, d2: all(d1(x) <= 0 for x in XS_NEG)),
         ('Die Funktion ist auf dem Intervall $(-\\infty; 0)$ negativ gekrümmt (rechtsgekrümmt).', lambda d1, d2: all(d2(x) < 0 for x in XS_NEG))]
HAS = {(i, j): PROPS[j][1](FN[i][1], FN[i][2]) for i in range(len(FN)) for j in range(len(PROPS))}
V = []
ALLC = [(pj, fi) for pj in itertools.combinations(range(len(PROPS)), 4) for fi in itertools.combinations(range(len(FN)), 6)]
R.shuffle(ALLC)
for pj, fi in ALLC:
    pj = R.sample(pj, 4)
    owner = []
    for j in pj:
        hs = [i for i in fi if HAS[(i, j)]]
        if len(hs) != 1:
            break
        owner.append(hs[0])
    else:
        if len(set(owner)) == 4:
            rest = [i for i in fi if i not in owner]
            d = {f'a1l{n + 1}': PROPS[j][0] for n, j in enumerate(pj)}
            d.update({f'a1r{n + 1}': f'$f(x) = {FN[i][0]}$' for n, i in enumerate(owner + rest)})
            d['sol'] = '; '.join(f'{PROPS[j][0][:-1]} ↔ $f(x) = {FN[i][0]}$' for j, i in zip(pj, owner))
            V.append(d)
    if len(V) > 80:
        break
T.write(V)

skip(P + '08', 'im-srdp-pool', 'srdp-fa-kosten-und-erloes-schnittpunkt-deuten')

# ---------------------------------------------------------------- 09 Deutung einer Gleichung
T = Alt(P + '09', 'lineare-funktion-differenz-h-t-plus-1-deuten', 'Deutung einer Gleichung', ['typ 1', 'lineare funktion', 'änderung', 'deutung'], grade=9, diff=1)
T.mc('a1', 'FA 2.3', '[[o.ctx]] kann durch eine lineare Funktion $[[o.f]]$ in Abhängigkeit von der Zeit $t$ modelliert werden. Dabei wird $[[o.f]](t)$ in [[o.U]] und $t$ in [[o.T]] gemessen.\n\nKreuzen Sie die zutreffende Deutung der Gleichung $[[o.f]](t + 1) - [[o.f]](t) = [[o.c]]$ an.',
     '$[[o.f]](t + 1) - [[o.f]](t)$ ist die Änderung des Funktionswerts, wenn $t$ um $1$ zunimmt.', 'Bei linearen Funktionen ist diese Änderung konstant, also [[o.a1A]]')
CT = [('Die Höhe eines lotrecht fahrenden Ballons über dem Boden', 'h', 'Metern', 'Sekunden', 'Sekunde', 'steigt der Ballon um {a} m', 'sinkt der Ballon um {a} m', 'm'),
      ('Die Höhe eines Aufzugs über dem Erdgeschoß', 'a', 'Metern', 'Sekunden', 'Sekunde', 'steigt der Aufzug um {a} m', 'sinkt der Aufzug um {a} m', 'm'),
      ('Der Wasserstand in einem Becken', 'w', 'Zentimetern', 'Minuten', 'Minute', 'steigt der Wasserstand um {a} cm', 'sinkt der Wasserstand um {a} cm', 'cm'),
      ('Die Tiefe eines Tauchroboters unter der Wasseroberfläche', 'd', 'Metern', 'Sekunden', 'Sekunde', 'nimmt die Tiefe um {a} m zu', 'nimmt die Tiefe um {a} m ab', 'm'),
      ('Der Füllstand eines Treibstofftanks', 'V', 'Litern', 'Minuten', 'Minute', 'nimmt der Füllstand um {a} Liter zu', 'nimmt der Füllstand um {a} Liter ab', 'Liter')]
V = []
for (ctx, f, U, Tn, t1, up, dn, u), c in grid(CT, [-6, -4, -3, -2, -1.5, -0.5, 0.5, 1.5, 2, 3, 4, 5]):
    a = f'${dm(abs(c))}$'; tp, tn = (up, dn) if c > 0 else (dn, up)
    ok = f'Pro {t1} {tp.format(a=a)}.'
    wrong = [f'Nach $t + 1$ {Tn} beträgt der Funktionswert ${dm(c)}$ {u}.', f'In {a} {Tn} {tp.format(a="$1$")}.', f'Pro {t1} {tn.format(a=a)}.', f'Insgesamt {tp.format(a=a)}.']
    w3 = R.sample(wrong, 3)
    V.append(dict(ctx=ctx, f=f, U=U, T=Tn, c=dm(c), a1A=ok, **{f'a1{k}': w for k, w in zip('BCD', w3)}))
T.write(V)

# ---------------------------------------------------------------- 10 Polynomfunktionen dritten Grades
T = Alt(P + '10', 'polynom-dritten-grades-monotoniewechsel-term-waehlen', 'Polynomfunktionen dritten Grades', ['typ 1', 'polynomfunktion', 'monotonie', 'extremstellen'], grade=11, diff=2)
T.mc('a1', 'FA 4.3', 'Eine Polynomfunktion dritten Grades $f$ ändert an den Stellen $x = [[o.p]]$ und $x = [[o.q]]$ ihr Monotonieverhalten (und an keinen anderen Stellen).\n\nKreuzen Sie den Funktionsterm an, der zu einer solchen Funktion gehören kann.',
     'An den Stellen, an denen sich das Monotonieverhalten ändert, gilt $f\'(x) = 0$. Bestimmen Sie für jede Option die Ableitung.', '$f\'(x) = [[o.fd]]$ hat die Nullstellen $[[o.p]]$ und $[[o.q]]$, also [[o.a1A]]')
V = []
def cub(a, p, q, d):
    return [a, Fr(-3 * a * (p + q), 2), 3 * a * p * q, d]
for p, q, a, d in grid(range(-5, 3), range(-2, 6), [1, -1, 2, -2], [0, 2, -4, 5]):
    if q <= p or (p + q) % 2:
        continue
    pl = lambda cs: poly([int(c) if Fr(c).denominator == 1 else float(c) for c in cs])
    ok = cub(a, p, q, d)
    w1 = cub(a, -p, -q, d); w2 = [a, 0, 3 * a * p * q, d]; w3 = [a, ok[1], -ok[2], d]
    opts = [pl(ok), pl(w1), pl(w2), pl(w3)]
    if len(set(opts)) < 4 or any(Fr(c).denominator != 1 for c in ok + w1 + w2 + w3):
        continue
    fd = poly([3 * int(a), -3 * int(a) * (p + q), 3 * int(a) * p * q])
    V.append(dict(p=p, q=q, fd=fd, **{f'a1{k}': f'$f(x) = {o}$' for k, o in zip('ABCD', opts)}))
T.write(V)

# ---------------------------------------------------------------- 11 Dicke einer Bleiplatte
T = Alt(P + '11', 'bleiplatte-strahlungsintensitaet-dicke-berechnen', 'Dicke einer Bleiplatte', ['typ 1', 'exponentialfunktion', 'logarithmus', 'abnahme'], grade=10, diff=2)
T.mc('a1', 'FA 5.2', 'Durch Bleiplatten in Schutzwänden sollen Personen vor Röntgenstrahlen geschützt werden. Man geht davon aus, dass pro $1$ mm Dicke der Bleiplatte die Strahlungsintensität um $[[o.p]]\\,\\%$ abnimmt.\n\nKreuzen Sie die notwendige Dicke $x$ (in mm) einer Bleiplatte an, wenn die Strahlungsintensität auf $[[o.z]]\\,\\%$ der ursprünglichen Intensität gesenkt werden soll.',
     'Lösen Sie die Gleichung $[[o.q]]^x = [[o.zq]]$ mithilfe des Logarithmus.', '$x = \\frac{\\ln([[o.zq]])}{\\ln([[o.q]])} \\approx [[o.x]]$, also [[o.a1A]]')
V = []
for p, z in grid([2, 3, 4, 5, 6, 8, 10, 12, 15], [5, 10, 20, 25, 30, 40, 50]):
    q = 1 - p / 100
    x = math.log(z / 100) / math.log(q)
    vals = [x, (100 - z) / p, math.log(1 - z / 100) / math.log(q), math.log(z / 100) / math.log(p / 100), z / p]
    vals = [round(v, 1) for v in vals if v > 0]
    vals = list(dict.fromkeys(vals))
    if len(vals) < 4 or vals[0] != round(x, 1):
        continue
    four = [vals[0]] + R.sample(vals[1:], 3)
    V.append(dict(p=p, z=z, q=dm(q), zq=dm(z / 100), x=dm(round(x, 2)), **{f'a1{k}': f'$x \\approx {dm(v)}$ mm' for k, v in zip('ABCD', four)}))
T.write(V)

# ---------------------------------------------------------------- 12 Winkelfunktionen
T = Alt(P + '12', 'sinus-cosinus-gleiche-werte-stellenabstand-k-pi', 'Winkelfunktionen', ['typ 1', 'winkelfunktionen', 'sinus', 'cosinus', 'einheitskreis'], grade=11, diff=3)
T.mc('a1', 'FA 6.4', 'Gegeben sind die Funktionen $f$ und $g$ mit $f(x) = \\sin(x)$ und $g(x) = \\cos(x)$.\n\nFür die Stelle $a = [[o.a]]$ und die Stelle $b$ gilt: $[[o.eq]]$. Dabei ist $b$ die [[o.which]] Stelle im Intervall $(a; 2\\pi)$ mit dieser Eigenschaft.\n\nKreuzen Sie den Wert $k \\in \\mathbb{R}$ an, für den $b - a = k \\cdot \\pi$ gilt.',
     'Bestimmen Sie den Wert $[[o.lhs]]$ und suchen Sie im Intervall $(a; 2\\pi)$ alle Stellen $b$, an denen die rechte Seite diesen Wert annimmt.', '$[[o.lhs]] = [[o.val]]$; die gesuchte Stelle ist $b = [[o.b]]$, also $b - a = [[o.d]]$ und damit [[o.a1A]]')
VAL = {0: '0', 1: '\\frac{1}{2}', 2: '\\frac{\\sqrt{2}}{2}', 3: '\\frac{\\sqrt{3}}{2}', 4: '1'}
SN = lambda m: math.sin(m * math.pi / 12)
CS = lambda m: math.cos(m * math.pi / 12)
def vstr(v):
    for k, s in VAL.items():
        if abs(abs(v) - [0, .5, math.sqrt(2) / 2, math.sqrt(3) / 2, 1][k]) < 1e-9:
            return ('-' if v < -1e-9 else '') + s
pis = lambda q: '0' if q == 0 else ('\\pi' if q == 1 else f'{fr(q)} \\cdot \\pi' if Fr(q).denominator != 1 else f'{q} \\cdot \\pi')
V = []
for m, (eq, lf, rf, ln_), wh in grid([1, 2, 3, 4, 6, 8, 9, 10, 14, 15, 16], [('\\cos(a) = \\sin(b)', CS, SN, '\\cos(a)'), ('\\sin(a) = \\cos(b)', SN, CS, '\\sin(a)'), ('\\sin(a) = \\sin(b)', SN, SN, '\\sin(a)'), ('\\cos(a) = \\cos(b)', CS, CS, '\\cos(a)')], ['kleinste', 'größte']):
    v = lf(m)
    if vstr(v) is None:
        continue
    sols = [n for n in range(m + 1, 24) if abs(rf(n) - v) < 1e-9]
    if not sols:
        continue
    n = sols[0] if wh == 'kleinste' else sols[-1]
    k = Fr(n - m, 12)
    cand = [Fr(x - m, 12) for x in range(m + 1, 24) if Fr(x - m, 12) != k] + [Fr(1, 2), Fr(1), Fr(3, 2), Fr(1, 4)]
    cand = list(dict.fromkeys(c for c in cand if c != k))
    w = R.sample(cand, 3)
    V.append(dict(a=pis(Fr(m, 12)), eq=eq, which=wh, lhs=ln_, val=vstr(v), b=pis(Fr(n, 12)), d=pis(k), **{f'a1{c}': f'$k = {fr(x)}$' for c, x in zip('ABCD', [k] + w)}))
T.write(V)

# ---------------------------------------------------------------- 13 Nächtigungen
T = Alt(P + '13', 'quotient-zweier-jahreswerte-prozentuelle-aenderung-deuten', 'Nächtigungen in österreichischen Jugendherbergen', ['typ 1', 'änderungsmaße', 'änderungsfaktor', 'prozent'], grade=10, diff=1)
T.mc('a1', 'AN 1.1', 'Der Wert $[[o.A]]$ gibt [[o.what]] im Jahr $[[o.y1]]$ an, der Wert $[[o.B]]$ jene im Jahr $[[o.y2]]$.\n\nKreuzen Sie die zutreffende Deutung der Gleichung $\\frac{[[o.B]]}{[[o.A]]} = [[o.q]]$ an.',
     'Ein Änderungsfaktor $q$ entspricht einer prozentuellen Änderung um $(q - 1) \\cdot 100\\,\\%$.', '$[[o.q]] - 1 = [[o.qd]]$, also [[o.a1A]]')
CTX = [('die Anzahl der Nächtigungen in österreichischen Jugendherbergen', 'Nächtigungen', 'N'), ('die Anzahl der Besucher/innen eines Museums', 'Besucher/innen', 'B'),
       ('die Anzahl der Fahrgäste einer Straßenbahnlinie', 'Fahrgäste', 'F'), ('die Anzahl der Neuzulassungen von Elektroautos', 'Neuzulassungen', 'Z'), ('die Anzahl der verkauften Bücher eines Verlags', 'verkaufte Bücher', 'V')]
V = []
for (what, pl, L), y, q in grid(CTX, [2012, 2015, 2018, 2021], [1.012, 1.05, 1.18, 1.007, 0.985, 0.92, 0.88, 1.25, 0.996]):
    A, B = f'{L}_{{{y % 100}}}', f'{L}_{{{(y + 1) % 100}}}'
    pr = abs(q - 1) * 100; mehr = 'mehr' if q > 1 else 'weniger'
    ok = f'Im Jahr ${y + 1}$ gab es um ${dm(round(pr, 1))}\\,\\%$ {mehr} {pl} als im Jahr ${y}$.'
    wr = [f'Im Jahr ${y + 1}$ gab es um ${dm(round(pr, 1))}\\,\\%$ {"weniger" if q > 1 else "mehr"} {pl} als im Jahr ${y}$.',
          f'Im Jahr ${y + 1}$ gab es um ${dm(round(pr * 10, 1))}\\,\\%$ {mehr} {pl} als im Jahr ${y}$.',
          f'Im Jahr ${y + 1}$ gab es um ${dm(round(q * 100, 1))}\\,\\%$ {mehr} {pl} als im Jahr ${y}$.',
          f'Im Jahr ${y}$ gab es um ${dm(round(pr, 1))}\\,\\%$ {mehr} {pl} als im Jahr ${y + 1}$.']
    w3 = R.sample(wr, 3)
    V.append(dict(A=A, B=B, what=what, y1=y, y2=y + 1, q=dm(q), qd=dm(round(q - 1, 3)), a1A=ok, **{f'a1{k}': w for k, w in zip('BCD', w3)}))
T.write(V)

# ---------------------------------------------------------------- 14 Veränderung eines Flüssigkeitsvolumens
T = Alt(P + '14', 'aenderungsrate-volumen-tabelle-aussagen', 'Veränderung eines Flüssigkeitsvolumens', ['typ 1', 'änderungsrate', 'ableitung', 'integral', 'deutung'], grade=12, diff=3)
T.mc2('a1', 'AN 1.3', 'Das in einem Gefäß enthaltene Flüssigkeitsvolumen $V$ ändert sich im Zeitintervall $\\lbrack t_0; t_4 \\rbrack$. Die momentane Änderungsrate $V\'$ (in Litern pro Minute) hat zu den Zeitpunkten $t_0 = 0$, $t_1 = 1$, $t_2 = 2$, $t_3 = 3$ und $t_4 = 4$ (in Minuten) die folgenden Werte und verläuft zwischen diesen Zeitpunkten jeweils linear:\n\n| $t$ | $t_0$ | $t_1$ | $t_2$ | $t_3$ | $t_4$ |\n|---|---|---|---|---|---|\n| $V\'(t)$ | $[[o.v0]]$ | $[[o.v1]]$ | $[[o.v2]]$ | $[[o.v3]]$ | $[[o.v4]]$ |\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Wo $V\' > 0$ ist, nimmt das Volumen zu. Die Volumsänderung zwischen zwei Zeitpunkten ist das Integral von $V\'$ (hier Trapezflächen).', 'Volumsänderungen gegenüber $t_0$: [[o.cum]]. Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“')
V = []
for vs in grid(*[range(-3, 4)] * 5, n=4000):
    seg = [Fr(vs[i] + vs[i + 1], 2) for i in range(4)]
    cum = [Fr(0)] + list(itertools.accumulate(seg))
    # globales Maximum von V auf [0;4] (inkl. Nulldurchgänge innerhalb der Segmente)
    pts = [(Fr(i), cum[i]) for i in range(5)]
    for i in range(4):
        a, b = vs[i], vs[i + 1]
        if a > 0 > b:
            s = Fr(a, a - b); pts.append((i + s, cum[i] + a * s / 2))
    mx = max(c for _, c in pts)
    argmx = [t for t, c in pts if c == mx]
    st = []
    for i, j in itertools.combinations(range(5), 2):
        dec = all(x <= 0 for x in vs[i:j + 1]) and any(x < 0 for x in vs[i:j + 1])
        inc = all(x >= 0 for x in vs[i:j + 1]) and any(x > 0 for x in vs[i:j + 1])
        st.append((f'Das Volumen nimmt im Zeitintervall $\\lbrack t_{i}; t_{j} \\rbrack$ ab.', dec))
        st.append((f'Das Volumen nimmt im Zeitintervall $\\lbrack t_{i}; t_{j} \\rbrack$ zu.', inc))
        st.append((f'Das Volumen ist zum Zeitpunkt $t_{i}$ kleiner als zum Zeitpunkt $t_{j}$.', cum[i] < cum[j]))
        st.append((f'Das Volumen ist zu den Zeitpunkten $t_{i}$ und $t_{j}$ gleich groß.', cum[i] == cum[j]))
    mn = min(vs)
    for i in range(5):
        st.append((f'Das Volumen weist zum Zeitpunkt $t_{i}$ die niedrigste momentane Änderungsrate auf.', vs[i] == mn and vs.count(mn) == 1))
        st.append((f'Das Volumen ist zum Zeitpunkt $t_{i}$ am größten.', argmx == [Fr(i)]))
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    tr_int = [s for s in tr if 'gleich groß' in s or 'am größten' in s or 'kleiner' in s]
    if len(tr_int) < 1 or len(tr) < 2 or 0 not in vs and len(set(x > 0 for x in vs)) < 2:
        continue
    if len(set(x > 0 for x in vs if x)) < 2:
        continue
    d = pick(tr, fa, 1)[0]
    if not any(d[k] in tr_int for k in ('a1R1', 'a1R2')):
        d['a1R1'] = R.choice(tr_int)
        if d['a1R1'] == d['a1R2']:
            continue
    V.append(dict(**{f'v{i}': vs[i] for i in range(5)}, cum=', '.join(f'$V(t_{i}) - V(t_0) = {fr(cum[i])}$' for i in range(1, 5)), **d))
    if len(V) >= 60:
        break
T.write(V)

skip(P + '15', 'dublette', 'am-ahs1-stammfunktionen-ableitungen-aussagen')
skip(P + '16', 'dublette', 'am-ahs1-polynom-dritten-grades-extremstellen-ableitungsaussagen')

# ---------------------------------------------------------------- 17 Untersumme und Obersumme
T = Alt(P + '17', 'mittelwert-ober-untersumme-gleich-integral', 'Untersumme und Obersumme', ['typ 1', 'integral', 'untersumme', 'obersumme', 'symmetrie'], grade=12, diff=3)
T.mc2('a1', 'AN 4.1', 'Für eine Funktion $f$ werden im Intervall $\\lbrack -a; a \\rbrack$ mit $a = [[o.a]]$ eine Untersumme $U$ und eine Obersumme $O$ mit jeweils $[[o.n]]$ gleich breiten Rechtecken gebildet.\n\nKreuzen Sie die beiden Funktionen an, für die die Beziehung $\\int_{-a}^{a} f(x) \\, \\mathrm{d}x = \\frac{O + U}{2}$ erfüllt ist.',
      'Bei streng monotonen Funktionen, deren Graph punktsymmetrisch bezüglich des Punktes $(0 \\mid f(0))$ ist (z. B. lineare Funktionen), gleichen sich die Fehler von Ober- und Untersumme genau aus.', 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“')
FS = [('{k} \\cdot x + {d}', lambda x, k, d: k * x + d), ('-{k} \\cdot x + {d}', lambda x, k, d: -k * x + d), ('x^3 + {d}', lambda x, k, d: x ** 3 + d), ('{k} \\cdot x^3 + x + {d}', lambda x, k, d: k * x ** 3 + x + d),
      ('x^2 + {d}', lambda x, k, d: x * x + d), ('\\mathrm{{e}}^x', lambda x, k, d: math.exp(x)), ('{k} \\cdot x^2 + x', lambda x, k, d: k * x * x + x), ('x^3 + x^2 + {d}', lambda x, k, d: x ** 3 + x * x + d),
      ('\\sqrt{{x + {a2}}}', lambda x, k, d, a=None: math.sqrt(x + 10)), ('2^x + {d}', lambda x, k, d: 2 ** x + d), ('-x^2 + {d}', lambda x, k, d: -x * x + d)]
def check(f, a, n, k, d):
    h = 2 * a / n; O = U = 0
    for i in range(n):
        xs = [-a + i * h + h * j / 100 for j in range(101)]
        ys = [f(x, k, d) for x in xs]
        O += max(ys) * h; U += min(ys) * h
    m = 4000; I = sum(f(-a + (i + .5) * 2 * a / m, k, d) for i in range(m)) * 2 * a / m
    return abs(I - (O + U) / 2) < 1e-4 * max(1, abs(I))
V = []
for a, n, k, d in grid([1, 2, 3], [4, 6, 8], [2, 3], [1, 2, 5], n=40):
    st = []
    for tpl, f in FS:
        ok = check(f, a, n, k, d) and check(f, a, n + 2, k, d)
        st.append((f'$f(x) = {tpl.format(k=k, d=d, a2=10)}$', ok))
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    for dd in pick(tr, fa, 2):
        V.append(dict(a=a, n=n, **dd))
T.write(V)

# ---------------------------------------------------------------- 18 Wert eines bestimmten Integrals
T = Alt(P + '18', 'integral-aus-zwei-flaechen-ober-unterhalb', 'Wert eines bestimmten Integrals', ['typ 1', 'integral', 'flächeninhalt', 'orientierter flächeninhalt'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Der Graph einer Funktion $f$ schließt mit der $x$-Achse im Intervall $\\lbrack 0; [[o.z]] \\rbrack$ eine Fläche $A_1$ mit dem Inhalt $[[o.A1]]$ Flächeneinheiten ein, wobei der Graph dort [[o.pos1]] der $x$-Achse liegt. Im Intervall $\\lbrack [[o.z]]; [[o.e]] \\rbrack$ schließt er mit der $x$-Achse eine Fläche $A_2$ mit dem Inhalt $[[o.A2]]$ Flächeneinheiten ein und liegt dort [[o.pos2]] der $x$-Achse.\n\nKreuzen Sie den Wert des bestimmten Integrals $\\int_{[[o.lo]]}^{[[o.hi]]} f(x) \\, \\mathrm{d}x$ an.',
     'Flächen unterhalb der $x$-Achse liefern einen negativen Beitrag. Vertauschte Grenzen ändern das Vorzeichen.', '[[o.calc]], also [[o.a1A]]')
V = []
for z, w, A1, A2, s, rev in grid([2, 3, 4, 5], [1, 2, 3], [Fr(16, 3), Fr(9, 2), Fr(8, 3), Fr(7), Fr(32, 3)], [Fr(7, 3), Fr(5, 6), Fr(4, 3), Fr(3, 2), Fr(5)], [1, -1], [False, True]):
    if A1 == A2:
        continue
    val = s * A1 - s * A2
    if rev:
        val = -val
    cand = [val, -val, A1 + A2, -(A1 + A2)]
    if len(set(cand)) < 4:
        continue
    calc = f'{"-" if s < 0 else ""}{fr(A1)} {"+" if s < 0 else "-"} {fr(A2)} = {fr(s * (A1 - A2))}'
    if rev:
        calc = f'$\\int_{{{z + w}}}^{{0}} f(x)\\,\\mathrm{{d}}x = -({calc})$'
    else:
        calc = f'${calc}$'
    V.append(dict(z=z, e=z + w, A1=fr(A1), A2=fr(A2), pos1='oberhalb' if s > 0 else 'unterhalb', pos2='unterhalb' if s > 0 else 'oberhalb',
                  lo=z + w if rev else 0, hi=0 if rev else z + w, calc=calc, **{f'a1{k}': f'${fr(c)}$' for k, c in zip('ABCD', cand)}))
T.write(V)

skip(P + '19', 'grafikgebunden', 'Aussagen über ein Balkendiagramm mit realen Daten (Statistik Austria) – ohne Diagramm nicht sinnvoll umsetzbar')

# ---------------------------------------------------------------- 20 Median
T = Alt(P + '20', 'median-aus-haeufigkeitstabelle-klassenschuelerzahl', 'Median von Klassenschülerzahlen', ['typ 1', 'median', 'häufigkeitstabelle', 'statistik'], grade=10, diff=1)
T.mc('a1', 'WS 1.3', 'In einer Schule wurden in den $[[o.N]]$ [[o.ctx]] folgende Klassenschülerzahlen erhoben:\n\n| Klassenschülerzahl | [[o.hx]] |\n|---|[[o.sep]]\n| Anzahl der Klassen | [[o.hn]] |\n\nKreuzen Sie den Median der Klassenschülerzahlen an.',
     'Ordnen Sie alle $[[o.N]]$ Werte der Größe nach und bestimmen Sie den mittleren Wert (bei gerader Anzahl das arithmetische Mittel der beiden mittleren Werte).', '[[o.why]], also [[o.a1A]]')
V = []
for _ in range(400):
    lo = R.randint(18, 22); xs = list(range(lo, lo + R.randint(6, 9)))
    hs = [R.randint(0, 6) for _ in xs]
    hs[0] = max(hs[0], 1); hs[-1] = max(hs[-1], 1)
    data = sorted(x for x, h in zip(xs, hs) for _ in range(h))
    N = len(data)
    if N < 12:
        continue
    med = Fr(data[N // 2]) if N % 2 else Fr(data[N // 2 - 1] + data[N // 2], 2)
    mean = Fr(sum(data), N); mode = max(xs, key=lambda x: hs[xs.index(x)])
    cands = [round(float(mean), 2), mode, Fr(xs[0] + xs[-1], 2), xs[len(xs) // 2], med + 1, med - 1]
    cands = list(dict.fromkeys(float(c) for c in cands if float(c) != float(med)))
    if len(cands) < 3 or hs.count(max(hs)) > 1:
        continue
    why = f'Bei $N = {N}$ Werten ist der Median der ${N // 2 + 1}$. Wert' if N % 2 else f'Bei $N = {N}$ Werten ist der Median das Mittel aus dem ${N // 2}$. und dem ${N // 2 + 1}$. Wert'
    V.append(dict(N=N, ctx=R.choice(['Unterstufenklassen', 'Oberstufenklassen', 'Klassen']), hx=' | '.join(f'${x}$' for x in xs), sep='---|' * len(xs), hn=' | '.join(f'${h}$' for h in hs),
                  why=why, **{f'a1{k}': f'${dm(float(v))}$' for k, v in zip('ABCD', [med] + R.sample(cands, 3))}))
    if len(V) >= 60:
        break
T.write(V)

# ---------------------------------------------------------------- 21 Jetons
T = Alt(P + '21', 'jetons-zwei-schachteln-gleicher-betrag-wahrscheinlichkeit', 'Jetons', ['typ 1', 'wahrscheinlichkeit', 'baumdiagramm', 'unabhängigkeit'], grade=10, diff=3)
T.mc('a1', 'WS 2.3', 'In Schachtel I befinden sich $[[o.a]]$ 2-Euro-Jetons und $[[o.b]]$ 1-Euro-Jetons, in Schachtel II $[[o.c]]$ 2-Euro-Jetons und $[[o.d]]$ 1-Euro-Jetons. Aus jeder Schachtel wird unabhängig voneinander zufällig je ein Jeton entnommen.\n\nKreuzen Sie die Wahrscheinlichkeit an, dass nach der Entnahme in beiden Schachteln der gleiche Geldbetrag vorhanden ist.',
     'Vor der Entnahme enthält Schachtel I $[[o.SI]]$ Euro und Schachtel II $[[o.SII]]$ Euro. Prüfen Sie, welche Kombinationen der entnommenen Jetons zu gleichen Beträgen führen.', '[[o.why]], also [[o.a1A]]')
V = []
for a, b, c, d in grid(range(1, 7), range(1, 7), range(1, 7), range(1, 7), n=1296):
    SI, SII = 2 * a + b, 2 * c + d
    pI = {2: Fr(a, a + b), 1: Fr(b, a + b)}; pII = {2: Fr(c, c + d), 1: Fr(d, c + d)}
    good = [(x, y) for x in (1, 2) for y in (1, 2) if SI - x == SII - y]
    if not good or SI == SII:
        continue
    p = sum(pI[x] * pII[y] for x, y in good)
    (x, y), = good
    alt = [pI[3 - x] * pII[3 - y], pI[x] + pII[y], pI[x] * pII[3 - y], pI[3 - x] * pII[y]]
    vals = list(dict.fromkeys(round(float(v), 3) for v in [p] + alt if 0 < v <= 1))
    if len(vals) < 4 or vals[0] != round(float(p), 3):
        continue
    why = f'Gleicher Betrag nur, wenn aus I ein {x}-Euro-Jeton und aus II ein {y}-Euro-Jeton entnommen wird: ${fr(pI[x])} \\cdot {fr(pII[y])} \\approx {dm(round(float(p), 3))}$'
    V.append(dict(a=a, b=b, c=c, d=d, SI=SI, SII=SII, why=why, **{f'a1{k}': f'$\\approx {dm(v)}$' for k, v in zip('ABCD', [vals[0]] + R.sample(vals[1:], 3))}))
    if len(V) >= 60:
        break
T.write(V)

skip(P + '22', 'im-srdp-pool', 'srdp-ws-computerchips-erwartungswert-standardabweichung')

# ---------------------------------------------------------------- 23 Pfandflaschen
T = Alt(P + '23', 'normalverteilung-flaeche-dichte-deuten-pfandflaschen', 'Pfandflaschen', ['typ 1', 'normalverteilung', 'dichtefunktion', 'deutung'], grade=12, diff=2)
T.mc('a1', 'WS 3.4', 'Die Rücklaufquote von Pfandflaschen einer bestimmten Sorte beträgt $[[o.r]]\\,\\%$. In einem Monat werden $[[o.n]]$ dieser Pfandflaschen verkauft. Die Zufallsvariable $X$ gibt die Anzahl derjenigen Pfandflaschen an, die nicht mehr zurückgegeben werden; $X$ kann durch eine Normalverteilung approximiert werden.\n\nDie Fläche unter dem Graphen der zugehörigen Dichtefunktion [[o.side]] der Stelle $x = [[o.k]]$ hat den Inhalt $[[o.A]]$.\n\nKreuzen Sie die zutreffende Deutung dieses Werts an.',
     'Die Fläche unter der Dichtefunktion über einem Bereich ist die Wahrscheinlichkeit, dass $X$ in diesem Bereich liegt.', 'Die Fläche [[o.side]] von $[[o.k]]$ entspricht $[[o.ev]] \\approx [[o.A]]$, also [[o.a1A]]')
V = []
for r, n, dk, right in grid([90, 92, 94, 95, 96], [10000, 12000, 15000, 20000, 25000], [-40, -25, -15, 15, 20, 30, 45], [True, False]):
    p = 1 - r / 100; mu = n * p; sg = math.sqrt(n * p * (1 - p)); k = int(mu + dk)
    A = 1 - Phi((k - mu) / sg) if right else Phi((k - mu) / sg)
    if not .02 < A < .98:
        continue
    A = round(A, 2)
    mehr = 'mindestens' if right else 'höchstens'
    ok = f'Die Wahrscheinlichkeit, dass {mehr} ${eu(k, 0)}$ Pfandflaschen nicht zurückgegeben werden, beträgt ca. ${dm(A)}$.'
    wr = [f'Die Wahrscheinlichkeit, dass {mehr} ${eu(k, 0)}$ Pfandflaschen zurückgegeben werden, beträgt ca. ${dm(A)}$.',
          f'Die Wahrscheinlichkeit, dass {"höchstens" if right else "mindestens"} ${eu(k, 0)}$ Pfandflaschen nicht zurückgegeben werden, beträgt ca. ${dm(A)}$.',
          f'Ca. ${dm(round(100 * A))}\\,\\%$ der verkauften Pfandflaschen werden nicht zurückgegeben.',
          f'Die Wahrscheinlichkeit, dass genau ${eu(k, 0)}$ Pfandflaschen nicht zurückgegeben werden, beträgt ca. ${dm(A)}$.']
    V.append(dict(r=r, n=eu(n, 0), k=eu(k, 0), side='rechts' if right else 'links', A=dm(A), ev=f'P(X \\geq {eu(k, 0)})' if right else f'P(X \\leq {eu(k, 0)})', a1A=ok, **{f'a1{c}': w for c, w in zip('BCD', R.sample(wr, 3))}))
T.write(V)

# ---------------------------------------------------------------- 24 Telefonumfrage
T = Alt(P + '24', 'telefonumfrage-symmetrisches-konfidenzintervall-bestimmen', 'Telefonumfrage', ['typ 1', 'konfidenzintervall', 'relativer anteil', 'schätzen'], grade=12, diff=2)
T.mc('a1', 'WS 4.1', 'Bei einer repräsentativen Telefonumfrage mit $[[o.n]]$ zufällig ausgewählten Personen erhält man für den relativen Anteil der Befürworter/innen [[o.ctx]] den Wert $[[o.h]]\\,\\%$.\n\nKreuzen Sie das symmetrische $[[o.g]]$-%-Konfidenzintervall für den relativen Anteil $p$ in der gesamten Bevölkerung an (Grenzen gerundet).',
     'Verwenden Sie $h \\pm z \\cdot \\sqrt{\\frac{h \\cdot (1 - h)}{n}}$ mit $z \\approx [[o.z]]$.', '$[[o.hd]] \\pm [[o.z]] \\cdot \\sqrt{\\frac{[[o.hd]] \\cdot [[o.hq]]}{[[o.n]]}} \\approx [[o.hd]] \\pm [[o.e]]$, also [[o.a1A]]')
ZS = {90: 1.645, 95: 1.96, 99: 2.576}
CX = ['von kürzeren Sommerferien', 'eines Tempolimits auf Autobahnen', 'eines neuen Einkaufszentrums', 'einer Verlängerung der Öffnungszeiten']
V = []
for ctx, n, h, g in grid(CX, [200, 400, 500, 600, 800, 1000, 1500], [12, 20, 25, 30, 35, 40, 55, 60], [90, 95, 99]):
    hd = h / 100; z = ZS[g]
    e = z * math.sqrt(hd * (1 - hd) / n)
    ivs = [e] + [ZS[x] * math.sqrt(hd * (1 - hd) / n) for x in ZS if x != g] + [z * hd * (1 - hd) / math.sqrt(n), z * math.sqrt(hd / n)]
    txt = list(dict.fromkeys(f'$\\lbrack {dm(round(100 * (hd - x), 1))}\\,\\%; {dm(round(100 * (hd + x), 1))}\\,\\% \\rbrack$' for x in ivs if hd - x > 0))
    if len(txt) < 4 or not txt[0].startswith(f'$\\lbrack {dm(round(100 * (hd - e), 1))}'):
        continue
    V.append(dict(ctx=ctx, n=n, h=h, g=g, z=dm(z), hd=dm(hd), hq=dm(round(1 - hd, 2)), e=dm(round(e, 4)), **{f'a1{k}': t for k, t in zip('ABCD', [txt[0]] + R.sample(txt[1:], 3))}))
T.write(V)
