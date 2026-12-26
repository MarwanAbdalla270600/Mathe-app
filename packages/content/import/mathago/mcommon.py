"""Gemeinsame Bausteine für den Mathago-Import (Themen-Sammlungen offizieller BMBWF-Aufgaben).

Wie srdpgen/common.Gen, aber ohne Eintrag in srdp-inventory.json: die SRDP-Nummer steht als Tag
srdp-<Nummer> in der Aufgabe, `inventory.py` erkennt sie daran als „vorhanden“.
"""
import sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'srdpgen'))
from common import *  # noqa: F401,F403
from common import Gen as _Gen
from taskgen import srdp_task
from stathelp import dm, de

GAPTXT = 'Ergänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.'


class Gen(_Gen):
    def write(self, slug, ref, title, diff, mins, tags, body, page, mk, calc=None, orig=None):
        kw = dict(area=self.area) if self.fmt == 'AHS_TYP_1' else {}
        srdp_task(self.fmt, slug, ref, title, self.grade, diff, mins, tags, body, teil='a', calc=calc, orig=orig, **kw)

    def grid(self, *lists, n=60):
        combos = list(itertools.product(*lists))
        self.R.shuffle(combos)
        return combos[:n]


def r(x, d=2):
    v = round(x, d)
    if d <= 0 or float(v).is_integer():
        v = int(round(v))
    return dm(v)


def distinct(*xs):
    return len(set(xs)) == len(xs)


def addmc(V, lab, **kw):
    if distinct(*lab):
        V.append({**kw, 'A': lab[0], 'B': lab[1], 'C': lab[2], 'D': lab[3]})


def addgap(V, g1, g2, **kw):
    if distinct(*g1) and distinct(*g2):
        V.append({**kw, 'g1a': g1[0], 'g1b': g1[1], 'g1c': g1[2], 'g2a': g2[0], 'g2b': g2[1], 'g2c': g2[2]})


def add2(V, R, true, false, nR=2, nF=3, **kw):
    """2 aus 5 aus Pools wahrer/falscher Aussagen."""
    if len(true) >= nR and len(false) >= nF:
        t, f = R.sample(true, nR), R.sample(false, nF)
        d = {**kw, **{f'R{i + 1}': x for i, x in enumerate(t)}, **{f'F{i + 1}': x for i, x in enumerate(f)}}
        if distinct(*t, *f):
            V.append(d)


def e(x, d=6):
    return f'{round(x, d):g}'


def pex(cs):
    """Koeffizienten absteigend -> Ausdruck in x für Funktionsgraphen."""
    n = len(cs) - 1
    s = ''
    for i, c in enumerate(cs):
        if c == 0:
            continue
        p = n - i
        t = e(abs(c), 9) + ('' if p == 0 else ('x' if p == 1 else f'x^{p}'))
        s += ('-' if c < 0 else ('+' if s else '')) + t
    return s or '0'


def ptex(cs, var='x'):
    """Koeffizienten absteigend -> LaTeX mit Dezimalkomma."""
    n = len(cs) - 1
    s = ''
    for i, c in enumerate(cs):
        if c == 0:
            continue
        p = n - i
        co = '' if (abs(c) == 1 and p > 0) else dm(abs(c)) + (' \\cdot ' if p > 0 else '')
        t = co + ('' if p == 0 else (var if p == 1 else f'{var}^{p}'))
        s += (' - ' if c < 0 else (' + ' if s else '')) + t
    return (s.strip() if not s.startswith(' - ') else '-' + s[3:]) or '0'
