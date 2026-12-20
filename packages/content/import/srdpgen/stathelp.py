import json, math, random

def picks(name, items):
    """YAML-Zeile `name: { pick: [ {...}, ... ] }` aus vorberechneten Varianten."""
    out = [f'  {name}:', '    pick:']
    for it in items:
        out.append('      - ' + json.dumps(it, ensure_ascii=False))
    return '\n'.join(out)

def de(x, d=None):
    """Zahl mit Dezimalkomma (Text außerhalb von Mathe)."""
    if d is not None:
        s = f'{x:.{d}f}'
    else:
        s = f'{x:.10f}'.rstrip('0').rstrip('.') if isinstance(x, float) else str(x)
    return s.replace('.', ',')

def dm(x, d=None):
    return de(x, d).replace(',', '{,}')

def eur(x, d=0):
    s = f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return '€ ' + s

def median(xs):
    s = sorted(xs); n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2

def quart(xs, p):
    """SRDP-Quartil: x_ceil(n p); bei ganzzahligem n p nur eindeutig, wenn x_np = x_np+1 (sonst None)."""
    s = sorted(xs); n = len(s); k = n * p
    if abs(k - round(k)) < 1e-9:
        k = int(round(k))
        return s[k - 1] if s[k - 1] == s[k] else None
    return s[math.ceil(k) - 1]

def num(x):
    return int(x) if float(x).is_integer() else x

def stemleaf(xs):
    rows = {}
    for v in sorted(xs):
        rows.setdefault(v // 10, []).append(str(v % 10))
    return rows
