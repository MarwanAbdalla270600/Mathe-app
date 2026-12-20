"""Mengen/Venn-Helfer: Ausdrucks-/Beschreibungs-Paare, Venn-Abbildungen."""
import itertools, random

CAP, CUP, SM = '\\cap', '\\cup', '\\setminus'


def templates3(X, Y, Z, a, b, c, U):
    """(LaTeX, Beschreibung, Prädikat über Mitgliedschaft m=dict)"""
    return [
        (f'{X} {SM} ({Y} {CUP} {Z})', f'die {a}, aber weder {b} noch {c}', lambda m: m[X] and not m[Y] and not m[Z]),
        (f'({X} {CAP} {Y}) {SM} {Z}', f'die {a} und {b}, aber nicht {c}', lambda m: m[X] and m[Y] and not m[Z]),
        (f'{X} {CAP} {Y} {CAP} {Z}', f'die {a}, {b} und {c}', lambda m: m[X] and m[Y] and m[Z]),
        (f'{U} {SM} ({X} {CUP} {Y} {CUP} {Z})', f'die weder {a} noch {b} noch {c}', lambda m: not (m[X] or m[Y] or m[Z])),
        (f'({X} {CUP} {Y}) {SM} {Z}', f'die {a} oder {b}, aber nicht {c}', lambda m: (m[X] or m[Y]) and not m[Z]),
        (f'{X} {SM} {Y}', f'die {a}, aber nicht {b}', lambda m: m[X] and not m[Y]),
        (f'{X} {CAP} {Y}', f'die sowohl {a} als auch {b}', lambda m: m[X] and m[Y]),
        (f'{X} {SM} ({Y} {CAP} {Z})', f'die {a}, aber nicht sowohl {b} als auch {c}', lambda m: m[X] and not (m[Y] and m[Z])),
    ]


def templates2(X, Y, a, b, U):
    return [
        (f'{X} {SM} {Y}', f'die {a}, aber nicht {b}', lambda m: m[X] and not m[Y]),
        (f'{X} {CAP} {Y}', f'die sowohl {a} als auch {b}', lambda m: m[X] and m[Y]),
        (f'{X} {CUP} {Y}', f'die {a} oder {b} (oder beides)', lambda m: m[X] or m[Y]),
        (f'{U} {SM} ({X} {CUP} {Y})', f'die weder {a} noch {b}', lambda m: not (m[X] or m[Y])),
        (f'({X} {CUP} {Y}) {SM} ({X} {CAP} {Y})', f'die entweder {a} oder {b} (aber nicht beides)', lambda m: (m[X] or m[Y]) and not (m[X] and m[Y])),
        (f'{U} {SM} {X}', f'die nicht {a}', lambda m: not m[X]),
    ]


def pool(names, phrases, U):
    """Alle Paare (expr, desc, regionset) über alle Permutationen der Mengen."""
    n = len(names)
    regs = list(itertools.product([False, True], repeat=n))
    out, seen = [], set()
    for perm in itertools.permutations(range(n)):
        N = [names[i] for i in perm]
        P = [phrases[i] for i in perm]
        T = templates3(*N, *P, U) if n == 3 else templates2(*N, *P, U)
        for e, d, f in T:
            if e in seen:
                continue
            seen.add(e)
            rs = frozenset(r for r in regs if f(dict(zip(names, r))))
            out.append((e, d, rs))
    return out


def expr_desc_variants(names, phrases, U='G', seed=1, n=200, extra=None):
    """Varianten: d1 (Beschreibung) → g1 Ausdrücke; e2 (Ausdruck) → g2 Beschreibungen."""
    R = random.Random(seed)
    P = pool(names, phrases, U)
    V = []
    for _ in range(n * 3):
        i, j = R.sample(range(len(P)), 2)
        e1, d1, r1 = P[i]
        e2, d2, r2 = P[j]
        o1 = [p for p in P if p[2] != r1]
        o2 = [p for p in P if p[2] != r2]
        # Ablenker bevorzugt mit gleichen Mengen (ähnlich aussehend)
        w1 = R.sample(o1, 2)
        w2 = R.sample(o2, 2)
        if w1[0][2] == w1[1][2] or w2[0][2] == w2[1][2]:
            continue
        v = dict(d1=d1, e2=e2,
                 g1a=f'${e1}$', g1b=f'${w1[0][0]}$', g1c=f'${w1[1][0]}$',
                 g2a=d2, g2b=w2[0][1], g2c=w2[1][1])
        if extra:
            v.update(extra)
        if len({v['g1a'], v['g1b'], v['g1c']}) == 3 and len({v['g2a'], v['g2b'], v['g2c']}) == 3:
            V.append(v)
        if len(V) >= n:
            break
    return V


# ---------------------------------------------------------------- Abbildungen
C3 = [(-0.5, -0.3), (0, 0.5), (0.5, -0.3)]
POS3 = {  # Mitgliedschaft (A, B, C) → Textposition
    (1, 0, 0): (-0.85, -0.5), (0, 1, 0): (0, 0.95), (0, 0, 1): (0.85, -0.5),
    (1, 1, 0): (-0.45, 0.25), (0, 1, 1): (0.45, 0.25), (1, 0, 1): (0, -0.65), (1, 1, 1): (0, 0),
    (0, 0, 0): (-1.25, -1.1),
}
LAB3 = [(-1.35, 0.3), (0.6, 1.25), (1.35, 0.3)]
C2 = [(-0.45, 0), (0.45, 0)]
POS2 = {(1, 0): (-0.75, 0), (1, 1): (0, 0), (0, 1): (0.75, 0), (0, 0): (-1.3, -0.8)}
LAB2 = [(-1.0, 0.8), (1.0, 0.8)]


def venn_fig(names, desc, U=None, counts=None, rect=True):
    """names: 2 oder 3 Mengenbezeichnungen; counts: dict Mitgliedschaftstupel → Text (z. B. '[[o.n1]]')."""
    n = len(names)
    if n == 3:
        C, LAB, POS, xr, yr = C3, LAB3, POS3, (-1.6, 1.6), (-1.35, 1.5)
    else:
        C, LAB, POS, xr, yr = C2, LAB2, POS2, (-1.6, 1.6), (-1.05, 1.1)
    el = []
    if rect or U:
        el.append(f'{{ type: polygon, points: [[{xr[0] + 0.05}, {yr[0] + 0.05}], [{xr[1] - 0.05}, {yr[0] + 0.05}], [{xr[1] - 0.05}, {yr[1] - 0.05}], [{xr[0] + 0.05}, {yr[1] - 0.05}]] }}')
    for (x, y) in C:
        el.append(f'{{ type: circle, center: [{x}, {y}], r: 0.75 }}')
    for (x, y), nm in zip(LAB, names):
        el.append(f"{{ type: text, at: [{x}, {y}], text: '{nm}' }}")
    if U:
        el.append(f"{{ type: text, at: [{xr[0] + 0.2}, {yr[1] - 0.2}], text: '{U}' }}")
    for k, t in (counts or {}).items():
        x, y = POS[k]
        el.append(f"{{ type: text, at: [{x}, {y}], text: '{t}' }}")
    s = '    figures:\n      - kind: diagram\n'
    s += f'        xRange: [{xr[0]}, {xr[1]}]\n        yRange: [{yr[0]}, {yr[1]}]\n        elements:\n'
    s += ''.join(f'          - {e}\n' for e in el)
    s += f"        description: '{desc}'\n"
    return s
