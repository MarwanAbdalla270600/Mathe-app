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


def tablefig(columns, rows, desc=None):
    """Tabelle; Zellen dürfen Platzhalter [[o.x]] enthalten."""
    s = '    figures:\n      - kind: table\n        columns: [' + ', '.join(f"'{yq(c)}'" for c in columns) + ']\n        rows:\n'
    for row in rows:
        s += '          - [' + ', '.join(f"'{yq(str(c))}'" for c in row) + ']\n'
    return s


def boxfig(boxes, rng, step, desc, unit=None):
    """boxes: [(label, prefix)] mit Feldern prefix+mi/q1/md/q3/ma."""
    s = '    figures:\n      - kind: boxplot\n        boxes:\n'
    for lab, p in boxes:
        s += (f"          - {{ label: '{yq(lab)}', min: {{ calc: 'o.{p}mi' }}, q1: {{ calc: 'o.{p}q1' }}, median: {{ calc: 'o.{p}md' }}, "
              f"q3: {{ calc: 'o.{p}q3' }}, max: {{ calc: 'o.{p}ma' }} }}\n")
    s += f"        range: [{{ calc: '{rng[0]}' }}, {{ calc: '{rng[1]}' }}]\n        step: {step}\n"
    if unit:
        s += f"        unit: '{yq(unit)}'\n"
    return s + f"        description: '{yq(desc)}'\n"


def barsfig(labels, fields, desc):
    s = '    figures:\n      - kind: bars\n        data:\n'
    for l, f in zip(labels, fields):
        s += f"          - {{ label: '{yq(str(l))}', value: {{ calc: 'o.{f}' }} }}\n"
    return s + f"        description: '{yq(desc)}'\n"


def scatterfig(n, xr, yr, desc, pre='p', yl=None):
    """Punktwolke aus Feldern {pre}{i}x / {pre}{i}y, i = 0..n-1 (Funktionsabbildung ohne Graphen, Achsen unabhängig skaliert)."""
    s = '    figures:\n      - kind: function\n        functions: []\n        points:\n'
    for i in range(n):
        s += f"          - {{ x: {{ calc: 'o.{pre}{i}x' }}, y: {{ calc: 'o.{pre}{i}y' }} }}\n"
    s += f"        xRange: [{{ calc: '{xr[0]}' }}, {{ calc: '{xr[1]}' }}]\n        yRange: [{{ calc: '{yr[0]}' }}, {{ calc: '{yr[1]}' }}]\n"
    if yl:
        s += f"        yLabel: '{yq(yl)}'\n"
    return s + f"        description: '{yq(desc)}'\n"


def th(n):
    """Tausendertrennzeichen (schmales Leerzeichen) für Zahlen in $…$."""
    return f'{int(n):,}'.replace(',', '\\,')


def merge(fmt, slugs, area=None):
    """Mehrere generierte Einzelaufgaben derselben SRDP-Nummer zu einer Aufgabe mit Teilaufgaben a1, a2, … zusammenführen."""
    import re
    from taskgen import BASE, DIRS, PREFIX
    d, prefix = (f'srdp/ahs/{area}', f'srdp-{area}-') if fmt == 'AHS_TYP_1' else (DIRS[fmt], PREFIX[fmt])
    paths = [BASE / d / f'{prefix}{s}.yaml' for s in slugs]
    txt = [p.read_text() for p in paths]
    base = txt[0]
    tags = re.search(r'\ntags:\n((?:  - .*\n)+)', base).group(1).splitlines()
    mins = int(re.search(r'estimatedMinutes: (\d+)', base).group(1))
    calc = 'technology: allowed' in base
    for i, t in enumerate(txt[1:], 1):
        params = t.split('\nparameters:\n', 1)[1].split('\nsubtasks:\n', 1)[0].replace('  o:\n', f'  o{i}:\n', 1)
        subs = t.split('\nsubtasks:\n', 1)[1].split('\nlicense:', 1)[0].replace('[[o.', f'[[o{i}.')
        subs = subs.replace('  - id: a\n    label: a1\n', f'  - id: {chr(97 + i)}\n    label: a{i + 1}\n', 1)
        base = base.replace('\nsubtasks:\n', f'\n{params}\nsubtasks:\n', 1).replace('\nlicense:', f'\n{subs}\nlicense:', 1)
        tags += [x for x in re.search(r'\ntags:\n((?:  - .*\n)+)', t).group(1).splitlines() if x not in tags]
        mins += int(re.search(r'estimatedMinutes: (\d+)', t).group(1))
        calc = calc or 'technology: allowed' in t
    base = re.sub(r'\ntags:\n(?:  - .*\n)+', '\ntags:\n' + '\n'.join(tags) + '\n', base, count=1)
    base = re.sub(r'estimatedMinutes: \d+', f'estimatedMinutes: {mins}', base, count=1)
    if calc and 'technology: allowed' not in base:
        base = base.replace('  - FORMELSAMMLUNG\n', '  - FORMELSAMMLUNG\n  - TASCHENRECHNER\n', 1).replace('technology: none', 'technology: allowed')
    paths[0].write_text(base)
    for p in paths[1:]:
        p.unlink()
