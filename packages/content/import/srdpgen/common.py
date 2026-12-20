"""Gemeinsame Bausteine für vorberechnete Varianten (Einfachauswahl, 2 aus 5, Lückentext, Zuordnung)."""
import sys, random
import pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from taskgen import srdp_task
from stathelp import picks, de, dm, num


def yq(x):
    return x.replace("'", "''")


def ind(text, n=6):
    return '\n'.join((' ' * n + l) if l else '' for l in text.strip('\n').split('\n'))


class Gen:
    def __init__(self, sammlung, fmt='AHS_TYP_1', area='an', grade=11, seed=1):
        self.S, self.fmt, self.area, self.grade = sammlung, fmt, area, grade
        self.R = random.Random(seed)

    def write(self, slug, ref, title, diff, mins, tags, body, page, mk, calc=None, orig=None):
        kw = dict(area=self.area) if self.fmt == 'AHS_TYP_1' else {}
        srdp_task(self.fmt, slug, ref, title, self.grade, diff, mins, tags, body, teil='a', calc=calc, orig=orig,
                  mark=(self.S, page, mk), **kw)

    def _head(self, V, comp, prompt, figs, minv=22):
        V = list(V)
        assert len(V) >= minv, (len(V),)
        self.R.shuffle(V)
        return 'parameters:\n' + picks('o', V[:40]) + f'''
subtasks:
  - id: a
    label: a1
    competences:
{''.join(f"      - {c}" + chr(10) for c in ([comp] if isinstance(comp, str) else comp))}    prompt: |-
{ind(prompt)}
{figs}'''

    def _tail(self, hint, sol, scoring, mist):
        s = f'''    points: 1
    hints:
      - '{yq(hint)}'
    solution: '{yq(sol)}'
    scoring: '{scoring}'
'''
        if mist:
            s += '    typicalMistakes:\n' + ''.join(
                f"      - match: {m}\n        description: '{yq(d)}'\n        hint: '{yq(h)}'\n" for m, d, h in mist)
        return s

    def mc(self, slug, ref, title, diff, mins, tags, V, page, mk, comp, prompt, hint, sol, mist=None, figs='', calc=None, keys='ABCD'):
        V = [v for v in V if len({v[k] for k in keys}) == len(keys)]
        body = self._head(V, comp, prompt, figs) + '''    response:
      kind: multiple_choice
      select: 1
      options:
''' + ''.join(f"        - {{ id: {k}, text: '[[o.{k}]]' }}\n" for k in keys) + '''      correct: [A]
''' + self._tail(hint, sol, '{SC1}', mist)
        self.write(slug, ref, title, diff, mins, tags, body, page, mk, calc)

    def mc2(self, slug, ref, title, diff, mins, tags, V, page, mk, comp, prompt, hint, sol, nR, nF, mist=None, figs='', calc=None, select=2):
        """Pool R1..RnR (richtig), F1..FnF (falsch); select aus draw 5."""
        ids = [f'R{i}' for i in range(1, nR + 1)] + [f'F{i}' for i in range(1, nF + 1)]
        V = [v for v in V if len({v[k] for k in ids}) == len(ids)]
        draw = '' if nR + nF == 5 else '      draw: 5\n'
        body = self._head(V, comp, prompt, figs) + f'''    response:
      kind: multiple_choice
      select: {select}
{draw}      options:
''' + ''.join(f"        - {{ id: {k}, text: '[[o.{k}]]' }}\n" for k in ids) + f'''      correct: [{', '.join(ids[:nR])}]
''' + self._tail(hint, sol, '{SC2}' if select == 2 else '{SC1}', mist)
        self.write(slug, ref, title, diff, mins, tags, body, page, mk, calc)

    def gap(self, slug, ref, title, diff, mins, tags, V, page, mk, comp, prompt, hint, sol, mist=None, figs='', calc=None):
        """Felder g1a (richtig), g1b, g1c, g2a (richtig), g2b, g2c."""
        V = [v for v in V if len({v['g1a'], v['g1b'], v['g1c']}) == 3 and len({v['g2a'], v['g2b'], v['g2c']}) == 3]
        body = self._head(V, comp, prompt, figs) + '''    response:
      kind: gap_fill
      gaps:
        - id: '1'
          options:
            - { id: a, text: '[[o.g1a]]' }
            - { id: b, text: '[[o.g1b]]' }
            - { id: c, text: '[[o.g1c]]' }
          correct: a
        - id: '2'
          options:
            - { id: a, text: '[[o.g2a]]' }
            - { id: b, text: '[[o.g2b]]' }
            - { id: c, text: '[[o.g2c]]' }
          correct: a
''' + self._tail(hint, sol, '{SCG}', mist)
        self.write(slug, ref, title, diff, mins, tags, body, page, mk, calc)

    def match(self, slug, ref, title, diff, mins, tags, V, page, mk, comp, prompt, hint, sol, nl=4, nr=6, figs='', calc=None):
        """Links l1..l{nl}, rechts r1..r{nr}; richtig: li -> ri."""
        L = 'ABCDEF'
        V = [v for v in V if len({v[f'r{i}'] for i in range(1, nr + 1)}) == nr and len({v[f'l{i}'] for i in range(1, nl + 1)}) == nl]
        body = self._head(V, comp, prompt, figs) + '''    response:
      kind: matching
      left:
''' + ''.join(f"        - {{ id: '{i}', text: '[[o.l{i}]]' }}\n" for i in range(1, nl + 1)) + '''      right:
''' + ''.join(f"        - {{ id: {L[i - 1]}, text: '[[o.r{i}]]' }}\n" for i in range(1, nr + 1)) + '''      correct:
''' + ''.join(f"        '{i}': {L[i - 1]}\n" for i in range(1, nl + 1)) + self._tail(hint, sol, '{SCM}', None)
        self.write(slug, ref, title, diff, mins, tags, body, page, mk, calc)


def funcfig(desc, exprs, xr, yr, points=None):
    """Funktionsgraph(en) aus Pick-Feldern; exprs = [(feld, label)], xr/yr = (calc, calc)."""
    s = '    figures:\n      - kind: function\n        functions:\n'
    for f, lab, *rest in exprs:
        dash = ', dashed: true' if rest and rest[0] else ''
        s += f"          - {{ expr: '[[o.{f}]]', label: '{lab}'{dash} }}\n"
    if points:
        s += '        points:\n' + ''.join(f"          - {{ x: {{ calc: '{x}' }}, y: {{ calc: '{y}' }}, label: '{l}' }}\n" for x, y, l in points)
    s += f"        xRange: [{{ calc: '{xr[0]}' }}, {{ calc: '{xr[1]}' }}]\n        yRange: [{{ calc: '{yr[0]}' }}, {{ calc: '{yr[1]}' }}]\n"
    s += f"        description: '{yq(desc)}'\n"
    return s
