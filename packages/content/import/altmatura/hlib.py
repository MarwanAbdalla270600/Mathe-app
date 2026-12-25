"""Gemeinsame Rechen- und Formathelfer für die BHS-Teil-B-Batches (h07 ff.)."""
import itertools, math, random

from altgen import dm

R = random.Random(0)


def seed(s):
    R.seed(s)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def eu(x, d=2):
    """Zahl mit Tausendertrennung für Mathe-Modus."""
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', '{,}').replace(' ', '\\,')


def et(x, d=2):
    """Zahl mit Tausendertrennung für Fließtext."""
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')


def solve(f, lo, hi):
    for _ in range(200):
        m = (lo + hi) / 2
        if (f(lo) > 0) == (f(m) > 0):
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def roots(f, lo, hi, n=2000):
    out, h = [], (hi - lo) / n
    for i in range(n):
        a, b = lo + i * h, lo + (i + 1) * h
        if f(a) == 0 or (f(a) > 0) != (f(b) > 0):
            out.append(solve(f, a, b))
    return out


def gauss(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def Phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def zq(p):
    return solve(lambda z: Phi(z) - p, -10, 10)


def sci(x, d=2):
    e = math.floor(math.log10(abs(x)))
    return f'{dm(round(x / 10 ** e, d))} \\cdot 10^{{{e}}}'


def linreg(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    k = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return k, my - k * mx


def r0(v):
    return dm(round(v))


def r1(v):
    return dm(round(v, 1))


def r2(v):
    return dm(round(v, 2))


def r3(v):
    return dm(round(v, 3))


def r4(v):
    return dm(round(v, 4))
