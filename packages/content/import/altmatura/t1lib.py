"""Gemeinsame Formathelfer für die AHS-Teil-1-Batches (t2502 ff.)."""
from fractions import Fraction as Fr
from altgen import dm


def frac(q):
    q = Fr(q).limit_denominator(100000)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def col(*xs):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(dm(x) for x in xs) + ' \\end{pmatrix}'


def poly(cs, var='x'):
    """Polynom aus Koeffizienten (höchste Potenz zuerst) als LaTeX."""
    n = len(cs) - 1
    out = ''
    for i, c in enumerate(cs):
        e = n - i
        if c == 0:
            continue
        sgn = '-' if c < 0 else '+'
        a = abs(c)
        cstr = '' if (a == 1 and e > 0) else dm(a)
        term = cstr + (f' \\cdot {var}' if cstr and e > 0 else (var if e > 0 else '')) + (f'^{e}' if e > 1 else '')
        out += (f' {sgn} ' if out else ('-' if c < 0 else '')) + term
    return out
