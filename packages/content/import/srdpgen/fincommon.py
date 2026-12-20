"""Finanzmathematik-Helfer."""


def bw(R, i, n):
    """Barwert nachschüssiger Renten."""
    if i == 0:
        return R * n
    q = 1 + i
    return R * (q ** n - 1) / (q - 1) / q ** n


def ew(R, i, n):
    if i == 0:
        return R * n
    q = 1 + i
    return R * (q ** n - 1) / (q - 1)


def rate(K, i, n):
    """Rate einer nachschüssigen Annuität zum Barwert K."""
    q = 1 + i
    return K * q ** n * (q - 1) / (q ** n - 1)


def solve_i(f, lo=1e-9, hi=1.0):
    """Nullstelle einer monoton fallenden Funktion f(i) per Bisektion."""
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m) > 0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def eur(x):
    """Betrag mit Tausenderpunkt und Dezimalkomma, Mathe-tauglich."""
    s = f'{x:,.2f}'.replace(',', 'X').replace('.', '{,}').replace('X', '.')
    return s


def eurt(x):
    return f'{x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def big(x):
    """Ganzzahl mit Tausenderpunkt."""
    return f'{int(x):,}'.replace(',', '.')
