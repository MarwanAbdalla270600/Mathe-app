"""Altmatura-Aufgaben, die im Original Skizzieraufgaben sind („Skizzieren Sie … den Graphen …“) und bisher
als Auswahl von Funktionstermen umgedeutet waren. Jetzt wählt man – wie beim Skizzieren – einen Graphen:
vier gerenderte Graphen, genau einer erfüllt alle Bedingungen. Die falschen Graphen verletzen jeweils genau
eine typische Bedingung (Monotonie, Lage des Extrempunkts, Symmetrie, Verschiebung …).
Markiert mit `# grafik:`, damit die alten Generatoren sie nicht zurückbauen."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import dm  # noqa: E402
from grafik import GAlt, L, ffig, fn, place_graphs  # noqa: E402

R = random.Random(8086)
LOCK = 'altmatura/g06.py'
ASK = 'Welcher der Graphen 1 bis 4 ist ein möglicher Graph {}? Kreuzen Sie den zutreffenden Graphen an.'


def task(ref, slug, title, tags, grade, diff):
    T = GAlt(ref, slug, title, tags + ['skizzieren', 'grafik'], grade=grade, diff=diff, calc=False)
    T.lock = LOCK
    T.version = 2
    return T


def grid(*lists, n=400):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def opts(sid, xr, yr, desc, label='f', base=(), points=(), ylabel=None, xlabel=None, domain=None):
    """Vier Auswahlgraphen; base = gegebene (gestrichelte) Graphen, die in jeder Abbildung mitgezeigt werden."""
    s = ''
    for i in range(1, 5):
        s += ffig(list(base) + [fn(f'[[o.{sid}G{i}]]', label, domain=domain)], xr, yr, f'{desc} (Graph {i})',
                  points=points, caption=f'Graph {i}', ylabel=ylabel, xlabel=xlabel)
    return '    figures:\n' + s


def differ(fs, a, b, eps):
    """Alle Funktionen paarweise sichtbar verschieden auf [a; b]."""
    xs = [a + (b - a) * i / 100 for i in range(101)]
    for f, g in itertools.combinations(fs, 2):
        if max(abs(f(x) - g(x)) for x in xs) < eps:
            return False
    return True


def put(V, v, correct, wrong):
    """correct/wrong: (Ausdruck, Python-Funktion). Ausdrücke auf die Plätze 1–4 verteilen."""
    V.append(place_graphs(v, 'a1', correct[0], [w[0] for w in wrong], R))


# ---------------------------------------------------------------- 2018-PT1-17 Funktionsgraph (Sattelpunkt, monoton)
T = task('ahs-2018-PT1-1-17', 'sattelpunkt-monoton-fallend-funktionsterm-waehlen', 'Funktionsgraph',
         ['typ 1', 'ableitung', 'sattelpunkt', 'monotonie'], 11, 2)
T.mc('a1', 'AN 3.3', 'Eine nicht konstante Funktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ hat die folgenden Eigenschaften:\n\n'
     '- $f([[o.p]]) = [[o.q]]$\n- $f\'([[o.p]]) = 0$\n- $f\'\'([[o.p]]) = 0$\n- $f\'(x) [[o.rel]] 0$ für alle $x \\in \\mathbb{R}$\n\n' + ASK.format('einer solchen Funktion $f$'),
     'Waagrechte Tangente und Krümmungswechsel an derselben Stelle: Sattelpunkt in $([[o.p]] \\mid [[o.q]])$. '
     'Wegen $f\'(x) [[o.rel]] 0$ ist $f$ überall monoton [[o.mono]].',
     '[[o.a1A]] hat in $([[o.p]] \\mid [[o.q]])$ einen Sattelpunkt (waagrechte Tangente, Wendepunkt) und ist überall monoton [[o.mono]].',
     figs=opts('a1', (-6, 6), (-6, 6), 'Möglicher Graph von f', ylabel='f(x)'))
V = []
for p, q, s, k in grid([-2, -1, 0, 1, 2, 3, 4], [-2, -1, 0, 1, 2, 3], [1, -1], [0.15, 0.25]):
    cub = lambda x, sh=0, dy=0, sg=s: q + dy - sg * k * (x - p - sh) ** 3  # noqa: E731
    e = lambda sh=0, dy=0, sg=s: f'{L(q + dy)} + {L(-sg * k)} \\cdot (x - ({L(p + sh)}))^3'  # noqa: E731
    correct = (e(), cub)
    pool = [(e(sg=-s), lambda x: cub(x, sg=-s)),  # falsche Monotonie
            (e(sh=2 if p < 2 else -2), lambda x: cub(x, sh=2 if p < 2 else -2)),  # Sattelpunkt an falscher Stelle
            (e(dy=2 if q < 2 else -3), lambda x: cub(x, dy=2 if q < 2 else -3)),  # Sattelpunkt auf falscher Höhe
            (f'{L(q)} + {L(-s * 0.8)} \\cdot (x - ({L(p)}))', lambda x: q - s * 0.8 * (x - p))]  # monoton, aber f′(p) ≠ 0
    for wrong in itertools.combinations(pool, 3):
        if not differ([correct[1]] + [w[1] for w in wrong], -6, 6, 0.8):
            continue
        put(V, dict(p=p, q=q, rel='\\leq' if s > 0 else '\\geq', mono='fallend' if s > 0 else 'steigend'), correct, wrong)
R.shuffle(V)
T.write(V[:200])

# ---------------------------------------------------------------- 2018-PT3-10 Polynomfunktionen dritten Grades (Monotoniewechsel)
T = task('ahs-2018-PT3-1-10', 'polynom-dritten-grades-monotoniewechsel-term-waehlen', 'Polynomfunktionen dritten Grades',
         ['typ 1', 'polynomfunktion', 'monotonie', 'extremstellen'], 11, 2)
T.mc('a1', 'FA 4.3', 'Eine Polynomfunktion dritten Grades ändert an höchstens zwei Stellen ihr Monotonieverhalten.\n\n'
     + ASK.format('einer Polynomfunktion dritten Grades $f$, die an den Stellen $x = [[o.a]]$ und $x = [[o.b]]$ ihr Monotonieverhalten ändert'),
     'Monotoniewechsel heißt: Dort liegen die Extrempunkte (Hoch- bzw. Tiefpunkt). Lesen Sie die $x$-Koordinaten der Extrempunkte ab.',
     '[[o.a1A]] hat genau bei $x = [[o.a]]$ und $x = [[o.b]]$ seine Extrempunkte, ist also ein Graph dritten Grades mit Monotoniewechseln an diesen Stellen.',
     figs=opts('a1', (-5, 5), ('o.y0', 'o.y1'), 'Möglicher Graph von f', ylabel='f(x)'))
V = []


def cubx(p, q, a, c):
    return (f'{L(a / 3)} \\cdot x^3 + {L(-a * (p + q) / 2)} \\cdot x^2 + {L(a * p * q)} \\cdot x + {L(c)}',
            lambda x: a * (x ** 3 / 3 - (p + q) * x ** 2 / 2 + p * q * x) + c)


for a, b, k in grid([-3, -2, -1], [1, 2, 3], [0.3, -0.3, 0.5, -0.5, 0.2, -0.2]):
    f0 = cubx(a, b, k, 0)[1]
    mid = (f0(a) + f0(b)) / 2
    c = round(-mid)
    correct = cubx(a, b, k, c)
    span = abs(f0(a) - f0(b))
    if not 2 <= span <= 9:
        continue
    pool = [cubx(a - 1, b + 1, k * span / abs(cubx(a - 1, b + 1, 1, 0)[1](a - 1) - cubx(a - 1, b + 1, 1, 0)[1](b + 1)), c),  # falsche Stellen
            cubx(a + 1, b + 1, k * span / abs(cubx(a + 1, b + 1, 1, 0)[1](a + 1) - cubx(a + 1, b + 1, 1, 0)[1](b + 1)), c),  # verschoben
            (f'{L(-k * 0.6)} \\cdot (x - ({L(a)}))^2 + {L(c + span / 2 * (1 if k > 0 else -1))}',
             lambda x: -k * 0.6 * (x - a) ** 2 + c + span / 2 * (1 if k > 0 else -1)),  # nur ein Monotoniewechsel (Parabel)
            (f'{L(k * 0.15)} \\cdot (x - ({L((a + b) / 2)}))^3 + {L(c)}', lambda x: k * 0.15 * (x - (a + b) / 2) ** 3 + c)]  # gar kein Wechsel
    ys = [correct[1](x / 10) for x in range(10 * a - 15, 10 * b + 16)]
    y0, y1 = math.floor(min(ys)) - 1, math.ceil(max(ys)) + 1
    for wrong in itertools.combinations(pool, 3):
        if not differ([correct[1]] + [w[1] for w in wrong], a, b, 0.8):
            continue
        put(V, dict(a=a, b=b, y0=y0, y1=y1), correct, wrong)
R.shuffle(V)
T.write(V[:200])

# ---------------------------------------------------------------- 2023-PT1-07 Graph einer Polynomfunktion (4. Grad, symmetrisch, Maximum)
T = task('ahs-2023-PT1-1-07', 'polynom-4-grades-symmetrie-maximum', 'Graph einer Polynomfunktion',
         ['typ 1', 'polynomfunktion', 'symmetrie', 'extremstelle'], 11, 3)
T.mc('a1', 'AN 3.3', 'Eine Polynomfunktion 4. Grades $f$ hat folgende Eigenschaften:\n\n'
     '- $f$ hat an der Stelle $x = -[[o.m]]$ ein lokales Maximum.\n- Der Graph von $f$ ist symmetrisch bezüglich der senkrechten Achse.\n\n'
     + ASK.format('einer solchen Polynomfunktion $f$ im Intervall $\\lbrack -4; 4 \\rbrack$'),
     'Wegen der Symmetrie hat $f$ auch bei $x = [[o.m]]$ ein lokales Maximum. Zwischen zwei Maxima liegt ein Minimum – bei einer symmetrischen Funktion bei $x = 0$.',
     '[[o.a1A]] ist symmetrisch zur senkrechten Achse und hat Hochpunkte bei $x = -[[o.m]]$ und $x = [[o.m]]$ (dazwischen den Tiefpunkt bei $x = 0$).',
     figs=opts('a1', (-4, 4), ('o.y0', 'o.y1'), 'Möglicher Graph von f', ylabel='f(x)', domain=(-4, 4)))
V = []
for m, c, h in grid([1.5, 2, 2.5, 3], [1, 2, 3, 4, -1], [3, 4, 5]):
    k = h / m ** 4
    M = lambda x, mm=m, kk=k: c - kk * (x * x - mm * mm) ** 2  # noqa: E731
    eM = lambda mm, kk: f'{L(c)} + {L(-kk)} \\cdot (x^2 - {L(mm * mm)})^2'  # noqa: E731
    correct = (eM(m, k), M)
    m2 = m + 1 if m <= 2 else m - 1
    k2 = h / m2 ** 4
    r = m - 1.5 if m > 1.5 else m + 1  # zweiter Hochpunkt an anderer Stelle
    k3 = h / ((m + r) / 2) ** 4
    pool = [(f'{L(c - h)} + {L(k)} \\cdot (x^2 - {L(m * m)})^2', lambda x: c - h + k * (x * x - m * m) ** 2),  # Tiefpunkte statt Hochpunkte
            (eM(m2, k2), lambda x: M(x, m2, k2)),  # Hochpunkte an falscher Stelle
            (f'{L(c)} + {L(-k3)} \\cdot (x + {L(m)})^2 \\cdot (x - {L(r)})^2', lambda x: c - k3 * (x + m) ** 2 * (x - r) ** 2)]  # nicht symmetrisch
    ys = [M(x / 10) for x in range(-40, 41)]
    y0, y1 = max(math.floor(min(ys)) - 1, c - h - 6), c + 2
    if not differ([correct[1]] + [p[1] for p in pool], -m, m, 0.8):
        continue
    put(V, dict(m=dm(m), y0=y0, y1=y1), correct, pool)
T.write(V)

# ---------------------------------------------------------------- 2021-PT1-07 Ideales Gas (Graph von p(T))
T = task('ahs-2021-PT1-1-07', 'ideales-gas-formel-als-funktion-graph', 'Ideales Gas', ['typ 1', 'formel', 'proportionalität', 'funktionsgraph'], 9, 2)
T.mc('a1', 'FA 1.2', 'Die Gleichung $p \\cdot V = n \\cdot R \\cdot T$ beschreibt modellhaft den Zusammenhang zwischen dem Druck $p$, dem Volumen $V$, '
     'der Stoffmenge $n$ und der absoluten Temperatur $T$ eines idealen Gases, wobei $R$ eine Konstante ist '
     '($V, n, R \\in \\mathbb{R}^+$ und $p, T \\in \\mathbb{R}_0^+$).\n\n'
     'Die Funktion $p$ modelliert in Abhängigkeit von der Temperatur $T$ den Druck $p(T)$, wenn die anderen in der Gleichung vorkommenden Größen konstant bleiben.\n\n'
     + ASK.format('einer solchen Funktion $p$'),
     'Formen Sie nach $p$ um: $p(T) = \\frac{n \\cdot R}{V} \\cdot T$. Welche Art von Funktion ist das?',
     '$p(T) = \\frac{n \\cdot R}{V} \\cdot T$ ist direkt proportional zu $T$: Der Graph ist eine steigende Gerade durch den Ursprung, also [[o.a1A]].',
     figs=opts('a1', (0, 10), (0, 10), 'Möglicher Graph von p', label='p', ylabel='p(T)', xlabel='T', domain=(0.05, 10)))
V = []
for c, d in grid([0.5, 0.6, 0.8, 1], [2, 3, 4]):
    correct = (f'{L(c)} \\cdot x', lambda x: c * x)
    pool = [(f'\\frac{{{L(c * 8)}}}{{x}}', lambda x: c * 8 / x),  # indirekt proportional (wie p(V))
            (f'{L(c * 0.7)} \\cdot x + {L(d)}', lambda x: c * 0.7 * x + d),  # linear, aber nicht durch den Ursprung
            (f'{L(d + 5)} + {L(-c)} \\cdot x', lambda x: d + 5 - c * x),  # fallend
            (f'{L(d + 2)}', lambda x: d + 2)]  # konstant
    for wrong in itertools.combinations(pool, 3):
        put(V, dict(), correct, wrong)
T.write(V)

# ---------------------------------------------------------------- 2025-PT1-15 Polynomfunktion dritten Grades (Sattelpunkt)
T = task('ahs-2025-PT1-1-15', 'polynom-dritten-grades-sattelpunkt', 'Polynomfunktion dritten Grades',
         ['typ 1', 'polynomfunktion', 'sattelpunkt', 'ableitung'], 11, 3)
T.mc('a1', 'AN 3.3', 'Gegeben ist eine Polynomfunktion 3. Grades $f$, für die gilt:\n\n'
     '- $f([[o.p]]) = [[o.q]]$\n- $f\'([[o.p]]) = 0$\n- $f\'\'([[o.p]]) = 0$\n\n' + ASK.format('einer solchen Polynomfunktion 3. Grades'),
     '$f\'([[o.p]]) = 0$: waagrechte Tangente. $f\'\'([[o.p]]) = 0$ bei einer Funktion 3. Grades: Wendepunkt. Beides zusammen ergibt einen Sattelpunkt.',
     '[[o.a1A]] hat im Punkt $([[o.p]] \\mid [[o.q]])$ einen Sattelpunkt: Die Tangente ist dort waagrecht und der Graph wechselt sein Krümmungsverhalten.',
     figs=opts('a1', (-5, 5), (-5, 5), 'Möglicher Graph von f', ylabel='f(x)'))
V = []
for p, q, s, k in grid([-2, -1, 0, 1, 2], [-3, -2, -1, 1, 2, 3], [1, -1], [0.2, 0.3]):
    correct = (f'{L(q)} + {L(s * k)} \\cdot (x - ({L(p)}))^3', lambda x: q + s * k * (x - p) ** 3)
    pool = [(f'{L(q)} + {L(s * k)} \\cdot ((x - ({L(p)}))^3 + 4 \\cdot (x - ({L(p)})))',
             lambda x: q + s * k * ((x - p) ** 3 + 4 * (x - p))),  # Wendepunkt, aber keine waagrechte Tangente
            (f'{L(-q)} + {L(s * k)} \\cdot (x - ({L(p)}))^3', lambda x: -q + s * k * (x - p) ** 3),  # Sattelpunkt auf falscher Höhe
            (f'{L(q)} + {L(s * k)} \\cdot (x - ({L(p)}))^2 \\cdot (x - ({L(p + 3)}))',
             lambda x: q + s * k * (x - p) ** 2 * (x - p - 3)),  # waagrechte Tangente, aber Extrempunkt statt Wendepunkt
            (f'{L(q)} + {L(s * k)} \\cdot (x - ({L(p + 2 if p < 1 else p - 2)}))^3',
             lambda x: q + s * k * (x - (p + 2 if p < 1 else p - 2)) ** 3)]  # Sattelpunkt an falscher Stelle
    for wrong in itertools.combinations(pool, 3):
        if not differ([correct[1]] + [w[1] for w in wrong], -5, 5, 0.8):
            continue
        put(V, dict(p=p, q=q), correct, wrong)
R.shuffle(V)
T.write(V[:200])

# ---------------------------------------------------------------- 2023-PT3-09 Graph einer quadratischen Funktion (c < −a und d > b)
T = task('ahs-2023-PT3-1-09', 'quadratische-funktion-parameter-bedingungen', 'Graph einer quadratischen Funktion',
         ['typ 1', 'quadratische-funktion', 'parameter', 'graph'], 10, 3)
T.mc('a1', 'FA 3.3', 'Gegeben ist der Graph einer Funktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ der Form $f(x) = a \\cdot x^2 + b$ mit $a, b \\in \\mathbb{R}$ '
     '(in jeder Abbildung gestrichelt dargestellt).\n\n'
     'Für eine Funktion $g\\colon \\mathbb{R} \\to \\mathbb{R}$ der Form $g(x) = c \\cdot x^2 + d$ mit $c, d \\in \\mathbb{R}$ gilt: $c < -a$ und $d > b$\n\n'
     + ASK.format('einer solchen Funktion $g$'),
     '$d > b$: Der Scheitel von $g$ liegt höher als jener von $f$. $c < -a$: $g$ ist [[o.open]] und dabei stärker gekrümmt als der an der $x$-Achse gespiegelte Graph von $f$.',
     'Aus dem Graphen von $f$: $a = [[o.ad]]$, $b = [[o.b]]$. Gesucht ist also $c < [[o.na]]$ und $d > [[o.b]]$. '
     'Nur bei [[o.a1A]] liegt der Scheitel höher und die Parabel ist [[o.open]] und schmäler als der gespiegelte Graph von $f$ (z. B. $g(x) = [[o.gt]]$).',
     figs=opts('a1', (-4, 4), (-8, 8), 'Graph von f (gestrichelt) und möglicher Graph von g', label='g',
               base=[fn('[[o.fe]]', 'f', dashed=True)], ylabel='f(x), g(x)'))
V = []
for a, b, dc, dd in grid([0.5, 1, -0.5, -1, 0.25, -0.25], [-3, -2, -1, 0, 1, 2], [0.5, 1, 1.5], [2, 3, 4]):
    c, d = -a - dc, b + dd
    if c == 0 or abs(c) > 3:
        continue
    q = lambda cc, dd_: (f'{L(cc)} \\cdot x^2 + {L(dd_)}', lambda x: cc * x * x + dd_)  # noqa: E731
    correct = q(c, d)
    c_wide = -a + (0.5 if -a + 0.5 != 0 else 0.75)  # c > −a: zu flach bzw. falsch geöffnet
    c_far = -a + 1.5 if -a + 1.5 != 0 else -a + 2
    pool = [q(c_wide, d), q(c, b - dd), q(c_far, b + 1)]
    fs = [correct[1]] + [p[1] for p in pool] + [lambda x: a * x * x + b]
    if not differ(fs, -3, 3, 0.8):
        continue
    put(V, dict(fe=f'{L(a)} \\cdot x^2 + {L(b)}', ad=dm(a), b=b, na=dm(-a), gt=f"{dm(c)} \\cdot x^2 {'+' if d >= 0 else '-'} {dm(abs(d))}",
                open='nach unten offen' if c < 0 else 'nach oben offen'), correct, pool)
T.write(V)

# ---------------------------------------------------------------- 2025-PT3-08 Kostenfunktion (K = Kv + F)
T = task('ahs-2025-PT3-1-08', 'kostenfunktion-variable-kosten-fixkosten', 'Kostenfunktion', ['typ 1', 'kostenfunktion', 'fixkosten', 'verschiebung'], 11, 1)
T.mc('a1', 'FA 1.7', 'Gegeben ist die Kostenfunktion $K\\colon \\lbrack 0; [[o.a]] \\rbrack \\to \\mathbb{R}^+$ mit $K(x) = K_v(x) + F$.\n\n'
     '- $x$ … produzierte Menge in ME\n- $K(x)$ … Gesamtkosten für die produzierte Menge $x$ in GE\n'
     '- $K_v(x)$ … variable Kosten für die produzierte Menge $x$ in GE\n- $F$ … Fixkosten in GE\n\n'
     'In den nachstehenden Abbildungen sind jeweils $F$ (auf der senkrechten Achse) und der Graph von $K_v$ (gestrichelt) dargestellt.\n\n'
     + ASK.format('der Kostenfunktion $K$ im Intervall $\\lbrack 0; [[o.a]] \\rbrack$'),
     'Zu jedem Wert $K_v(x)$ kommen dieselben Fixkosten $F$ dazu: Der Graph von $K_v$ wird um $F$ nach oben verschoben.',
     '$K(x) = K_v(x) + F$: Der Graph von $K$ ist der um $F = [[o.F]]$ GE nach oben verschobene Graph von $K_v$ – er beginnt bei $(0 \\mid [[o.F]])$ und hat überall dieselbe Form wie $K_v$, also [[o.a1A]].',
     figs=opts('a1', (0, 'o.a'), (0, 'o.ym'), 'Graph von K_v (gestrichelt), Fixkosten F und möglicher Graph von K', label='K',
               base=[fn('[[o.kv]]', 'Kv', dashed=True, domain=(0, 'o.a'))], points=[(0, 'o.F', 'F')],
               ylabel='Kv(x), K(x) in GE', xlabel='x in ME', domain=(0, 'o.a')))
V = []
KV = [(0.05, -0.6, 3), (0.03, -0.4, 2.5), (0.04, -0.5, 2.8)]
for (u, v, w), F, a in grid(KV, [4, 5, 6, 8], [8, 10]):
    kv = lambda x: u * x ** 3 + v * x ** 2 + w * x  # noqa: E731
    if any(3 * u * x * x + 2 * v * x + w <= 0.1 for x in [i / 10 for i in range(0, 10 * a + 1)]):
        continue
    E = kv(a)
    ekv = f'{L(u)} \\cdot x^3 + {L(v)} \\cdot x^2 + {L(w)} \\cdot x'
    correct = (f'{ekv} + {L(F)}', lambda x: kv(x) + F)
    pool = [(f'{L(F)} + {L(E / a)} \\cdot x', lambda x: F + E / a * x),  # Gerade statt verschobener Kurve
            (f'{ekv} + {L(F / 2)}', lambda x: kv(x) + F / 2),  # falsch weit verschoben
            (f'{L((E + F) / E)} \\cdot ({ekv})', lambda x: kv(x) * (E + F) / E),  # gestreckt statt verschoben
            (f'{ekv} + {L(2 * F)}', lambda x: kv(x) + 2 * F)]
    ym = 5 * math.ceil((E + 2 * F + 2) / 5)
    for wrong in itertools.combinations(pool, 3):
        put(V, dict(a=a, F=F, kv=ekv, ym=ym), correct, wrong)
T.write(V)

# ---------------------------------------------------------------- 2020-PT2-07 Graph einer Polynomfunktion (symmetrisch, Minimum, Achsenschnitt)
T = task('ahs-2020-PT2-1-07', 'polynomfunktion-symmetrie-minimum-folgerungen', 'Graph einer Polynomfunktion',
         ['typ 1', 'polynomfunktion', 'symmetrie', 'extremstellen'], 11, 3)
T.mc('a1', 'FA 1.5', 'Eine Polynomfunktion $f\\colon \\lbrack -3; 3 \\rbrack \\to \\mathbb{R}$, $x \\mapsto f(x)$ hat folgende Eigenschaften:\n\n'
     '- Der Graph von $f$ ist symmetrisch bezüglich der senkrechten Achse.\n- Die Funktion $f$ hat im Punkt $([[o.m]] \\mid [[o.y1]])$ ein lokales Minimum.\n'
     '- Der Graph von $f$ schneidet die senkrechte Achse im Punkt $(0 \\mid [[o.y0]])$.\n\n' + ASK.format('einer solchen Funktion $f$ im Intervall $\\lbrack -3; 3 \\rbrack$'),
     'Wegen der Symmetrie liegt ein zweiter Tiefpunkt bei $(-[[o.m]] \\mid [[o.y1]])$. Prüfen Sie außerdem den Schnittpunkt mit der senkrechten Achse.',
     '[[o.a1A]] ist symmetrisch zur senkrechten Achse, hat Tiefpunkte in $(\\pm [[o.m]] \\mid [[o.y1]])$ und geht durch $(0 \\mid [[o.y0]])$.',
     figs=opts('a1', (-3, 3), ('o.g0', 'o.g1'), 'Möglicher Graph von f', ylabel='f(x)', domain=(-3, 3)))
V = []
for m, y0, y1 in grid([1, 1.5, 2], [2, 3, 4, 5], [-1, 0, 1, 2]):
    if y0 - y1 < 2:
        continue
    k = (y0 - y1) / m ** 4
    W = lambda x, mm=m, kk=k, yy=y1: kk * (x * x - mm * mm) ** 2 + yy  # noqa: E731
    eW = lambda mm, kk, yy: f'{L(kk)} \\cdot (x^2 - {L(mm * mm)})^2 + {L(yy)}'  # noqa: E731
    if W(3) > y0 + 9:
        continue
    correct = (eW(m, k, y1), W)
    m2 = m + 0.5 if m < 2 else m - 0.5
    k2 = (y0 - y1) / m2 ** 4
    k3 = (y0 - y1 - 1) / m ** 4
    b4 = (y0 - y1) / (m * m * (m + 1) ** 2)
    pool = [(eW(m2, k2, y1), lambda x: W(x, m2, k2, y1)),  # Tiefpunkt an falscher Stelle
            (eW(m, k3, y1 + 1), lambda x: W(x, m, k3, y1 + 1)),  # Tiefpunkt auf falscher Höhe
            (f'{L(b4)} \\cdot (x - {L(m)})^2 \\cdot (x + {L(m + 1)})^2 + {L(y1)}', lambda x: b4 * (x - m) ** 2 * (x + m + 1) ** 2 + y1),  # nicht symmetrisch
            (f'{L(y0)} + {L((y1 - y0) / m ** 2)} \\cdot x^2', lambda x: y0 + (y1 - y0) / m ** 2 * x * x)]  # durch die Punkte, aber kein Minimum
    ys = [W(x / 10) for x in range(-30, 31)]
    g0, g1 = math.floor(min(ys)) - 2, math.ceil(max(ys)) + 1
    for wrong in itertools.combinations(pool, 3):
        if not differ([correct[1]] + [w[1] for w in wrong], -3, 3, 0.8):
            continue
        put(V, dict(m=dm(m), y0=y0, y1=y1, g0=g0, g1=g1), correct, wrong)
R.shuffle(V)
T.write(V[:200])

# ---------------------------------------------------------------- 2025-PT2-10 Höhe eines Körpers über dem Boden
T = task('ahs-2025-PT2-1-10', 'fallender-koerper-hoehe-werte', 'Höhe eines Körpers über dem Boden',
         ['typ 1', 'quadratische-funktion', 'funktionswerte', 'freier-fall'], 9, 2)
T.mc('a1', 'FA 1.4', 'Die Funktion $h\\colon \\mathbb{R}_0^+ \\to \\mathbb{R}_0^+$ beschreibt modellhaft die Höhe eines Körpers über dem Boden in Abhängigkeit von der Zeit $t$. Es gilt:\n\n'
     '$h(t) = -5 \\cdot t^2 + h_0$\n\n- $t$ … Zeit in s\n- $h(t)$ … Höhe des Körpers über dem Boden zum Zeitpunkt $t$ in m\n'
     '- $h_0$ … Höhe des Körpers über dem Boden zum Zeitpunkt $t = 0$ in m\n\n'
     'Zum Zeitpunkt $t = [[o.t1]]$ s befindet sich der Körper in einer Höhe von $[[o.H]]$ m.\n\n' + ASK.format('von $h$ im Intervall $\\lbrack 0; 3 \\rbrack$'),
     'Bestimmen Sie zuerst $h_0$ aus $h([[o.t1]]) = [[o.H]]$. Der Graph ist eine nach unten offene Parabel mit dem Scheitel bei $t = 0$.',
     '$[[o.H]] = -5 \\cdot [[o.t1]]^2 + h_0$ liefert $h_0 = [[o.h0]]$. Der Graph von $h(t) = -5 \\cdot t^2 + [[o.h0]]$ beginnt bei $(0 \\mid [[o.h0]])$ mit waagrechter Tangente, '
     'geht durch $([[o.t1]] \\mid [[o.H]])$ und fällt immer steiler, also [[o.a1A]].',
     figs=opts('a1', (0, 3), (0, 'o.ym'), 'Möglicher Graph von h', label='h', ylabel='h(t) in m', xlabel='t in s', domain=(0, 3)))
V = []
for t1, H in grid([1, 2], [25, 30, 35, 40, 45, 50, 55, 60]):
    h0 = H + 5 * t1 * t1
    if h0 < 50:
        continue
    correct = (f'-5 \\cdot x^2 + {h0}', lambda x: -5 * x * x + h0)
    pool = [(f'{h0} + {L(-5 * t1)} \\cdot x', lambda x: h0 - 5 * t1 * x),  # linear durch dieselben Punkte
            (f'-5 \\cdot x^2 + {H}', lambda x: -5 * x * x + H),  # h0 = H verwechselt
            (f'-5 \\cdot (x - {t1})^2 + {H + 5 * t1 * t1 if t1 == 1 else H + 10}', lambda x: -5 * (x - t1) ** 2 + (H + 5 * t1 * t1 if t1 == 1 else H + 10)),  # Scheitel verschoben
            (f'{L(5 / (t1 + 1))} \\cdot x^2 + {L(H - 5 / (t1 + 1) * t1 * t1)}', lambda x: 5 / (t1 + 1) * x * x + H - 5 / (t1 + 1) * t1 * t1)]  # steigend
    ym = 10 * math.ceil((max(h0, correct[1](0)) + 10) / 10)
    for wrong in itertools.combinations(pool, 3):
        if not differ([correct[1]] + [w[1] for w in wrong], 0, 3, 3):
            continue
        put(V, dict(t1=t1, H=H, h0=h0, ym=ym), correct, wrong)
T.write(V)
