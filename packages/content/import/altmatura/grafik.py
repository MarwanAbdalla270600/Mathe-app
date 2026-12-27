"""Bausteine für Grafik-Aufgaben: Funktionsgraphen aus Variantenfeldern, Zeichenaufgaben (Punkt, Gerade,
Intervall, Vektorpfeil) und „Welcher Graph passt?“-Auswahl mit mehreren Graphen.

Die Graphen werden aus den Zahlen der Variante gerendert – dadurch bleiben auch grafisch gegebene
Aufgaben variierbar. Zeichenaufgaben werden über `construction` mit Toleranz bewertet.
"""
import math
from altgen import Alt, yq, ind  # noqa: F401


def L(x):
    """Zahl für LaTeX-Funktionsterme (Dezimalpunkt, Klammern bei negativen Zahlen)."""
    x = round(float(x), 6)
    s = str(int(x)) if x.is_integer() else repr(x)
    return f'({s})' if x < 0 else s


def yrange(f, a, b, lo=None, hi=None, pad=0.15):
    ys = [f(a + (b - a) * i / 200) for i in range(201)]
    m, M = min(ys), max(ys)
    m, M = min(m, 0), max(M, 0)  # x-Achse immer sichtbar
    if lo is not None:
        m = min(m, lo)
    if hi is not None:
        M = max(M, hi)
    d = (M - m) * pad or 1
    return math.floor(m - d), math.ceil(M + d)

SCC = {
    'points': 'Ein Punkt ist nur dann zu geben, wenn der Punkt (bzw. die Punkte) im Rahmen der Zeichengenauigkeit richtig gesetzt ist.',
    'line': 'Ein Punkt ist nur dann zu geben, wenn die Gerade im Rahmen der Zeichengenauigkeit richtig eingezeichnet ist.',
    'interval': 'Ein Punkt ist nur dann zu geben, wenn der Bereich im Rahmen der Zeichengenauigkeit richtig markiert ist.',
    'vector': 'Ein Punkt ist nur dann zu geben, wenn der Pfeil vom angegebenen Punkt ausgeht und der Endpunkt im Rahmen der Zeichengenauigkeit richtig ist.',
}


def val(x):
    """Zahl oder Ausdruck über Variantenfelder (z. B. 'o.a1x1') als YAML-Wert."""
    if isinstance(x, str):
        return f"{{ calc: '{x}' }}"
    x = float(x)
    return str(int(x)) if x.is_integer() else repr(round(x, 6))


def fn(expr, label, domain=None, fill=None, dashed=False):
    return dict(expr=expr, label=label, domain=domain, fill=fill, dashed=dashed)


def ffig(fns, xr, yr, desc, points=(), arrows=(), caption=None, ylabel=None, n=6, xlabel=None, segments=()):
    """Eine Funktionsabbildung (YAML-Listeneintrag, Einrückung n)."""
    p = ' ' * n
    s = f'{p}- kind: function\n{p}  functions:\n'
    if not fns:
        s = f'{p}- kind: function\n{p}  functions: []\n'
    for f in fns:
        extra = ''
        if f['dashed']:
            extra += ', dashed: true'
        if f['domain']:
            extra += f", domain: [{val(f['domain'][0])}, {val(f['domain'][1])}]"
        if f['fill']:
            extra += f", fill: [{val(f['fill'][0])}, {val(f['fill'][1])}]"
        s += f"{p}    - {{ expr: '{yq(f['expr'])}', label: '{yq(f['label'])}'{extra} }}\n"
    if points:
        s += f'{p}  points:\n' + ''.join(
            f"{p}    - {{ x: {val(x)}, y: {val(y)}" + (f", label: '{yq(l)}'" if l else '') + ' }\n' for x, y, l in points)
    if arrows:
        s += f'{p}  arrows:\n' + ''.join(
            f"{p}    - {{ from: [{val(a[0])}, {val(a[1])}], to: [{val(a[2])}, {val(a[3])}]"
            + (f", label: '{yq(a[4])}'" if len(a) > 4 and a[4] else '') + ' }\n' for a in arrows)
    if segments:
        s += f'{p}  segments:\n' + ''.join(
            f"{p}    - {{ from: [{val(a[0])}, {val(a[1])}], to: [{val(a[2])}, {val(a[3])}] }}\n" for a in segments)
    s += f'{p}  xRange: [{val(xr[0])}, {val(xr[1])}]\n{p}  yRange: [{val(yr[0])}, {val(yr[1])}]\n'
    if xlabel:
        s += f"{p}  xLabel: '{yq(xlabel)}'\n"
    if ylabel:
        s += f"{p}  yLabel: '{yq(ylabel)}'\n"
    s += f"{p}  description: '{yq(desc)}'\n"
    if caption:
        s += f"{p}  caption: '{yq(caption)}'\n"
    return s


def figs(*items):
    return '    figures:\n' + ''.join(items)


def graph_options(sid, n=4):
    """Vier Auswahlgraphen „Graph 1“ … „Graph 4“; die Variante legt fest, welcher richtig ist."""
    return [f'[[o.{sid}G{i}]]' for i in range(1, n + 1)]


def place_graphs(v, sid, correct, wrong, R):
    """Graphen zufällig auf die Plätze 1–4 verteilen; Option A = richtiger Platz."""
    exprs = [correct] + list(wrong)
    order = list(range(len(exprs)))
    R.shuffle(order)
    names = {}
    for slot, k in enumerate(order, 1):
        v[f'{sid}G{slot}'] = exprs[k]
        names[k] = f'Graph {slot}'
    for k, key in enumerate('ABCD'[:len(exprs)]):
        v[f'{sid}{key}'] = names[k]
    return v


class GAlt(Alt):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.edit = 'gerenderte Abbildungen, Zeichen- bzw. Graphauswahl und wechselnde Zahlen'

    def construct(self, sid, comp, prompt, hint, sol, figs, mode='points', n=1, tol=0.3, snap=0.5, frm=None, mist=None, alt=False, toly=None, snapy=None):
        """Zeichenaufgabe: Zielpunkte aus den Feldern {sid}x1/{sid}y1 …; frm = Startpunkt eines Pfeils (Felder oder Zahlen)."""
        cnt = 2 if mode in ('line', 'interval') else n
        r = f'    response:\n      kind: construction\n      mode: {mode}\n      target:\n'
        r += ''.join(f"        - {{ x: {val(f'o.{sid}x{i}')}, y: {val(f'o.{sid}y{i}')} }}\n" for i in range(1, cnt + 1))
        r += f'      tolerance: {val(tol)}\n      snap: {val(snap)}\n'
        if toly is not None:
            r += f'      toleranceY: {val(toly)}\n'
        if snapy is not None:
            r += f'      snapY: {val(snapy)}\n'
        if frm:
            r += f'      from: {{ x: {val(frm[0])}, y: {val(frm[1])} }}\n'
        if alt:  # eine weitere richtige Lösung aus {sid}ax1/{sid}ay1 …
            r += '      alternatives:\n        - ' + ''.join(
                f"{'' if i == 1 else '          '}- {{ x: {val(f'o.{sid}ax{i}')}, y: {val(f'o.{sid}ay{i}')} }}\n" for i in range(1, cnt + 1))
        self._sub(sid, comp, prompt, r, hint, sol, SCC['vector' if frm else mode], mist, figs)

    def graphmc(self, sid, comp, prompt, hint, sol, base_figs, xr, yr, desc, ylabel=None, mist=None, label='f'):
        """„Welcher Graph passt?“: Grundabbildungen (base_figs) + vier Auswahlgraphen „Graph 1“ … „Graph 4“.
        Die Varianten brauchen {sid}G1..G4 (Terme) und {sid}A..D (Namen, A = richtig) – siehe place_graphs."""
        items = base_figs
        for i, e in enumerate(graph_options(sid), 1):
            items += ffig([fn(e, label)], xr, yr, f'{desc} (Graph {i})', caption=f'Graph {i}', ylabel=ylabel)
        self.mc(sid, comp, prompt, hint, sol, mist=mist, figs='    figures:\n' + items)
