"""Einstiegsaufgaben (`level: basis`) als YAML-Vorlagen erzeugen.

Basis-Aufgaben sind leichter als das Matura-Niveau und dienen nur zum Lernen und Üben eines
Themas. Sie kommen nie in Simulationen oder Klausuren (siehe `examOnly` im Aufgaben-Repository).

Verwendung (aus packages/content):

    import sys; sys.path.insert(0, 'import')
    from basisgen import task, mc, gap, match
    task('ag', 'bruchrechnen', 'Brüche addieren', 'AG 1.1', grade=9, minutes=2,
         tags=['bruchrechnen'], params=\"\"\"a: { int: [2, 9] }\"\"\", prompt='…',
         response=mc('richtig', ['falsch 1', 'falsch 2', 'falsch 3']), hints=['…'], solution='…')

Strings mit `[[…]]` sind Vorlagen-Platzhalter wie in allen anderen Aufgaben.
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent / 'tasks'

SC1 = 'Ein Punkt ist nur dann zu geben, wenn ausschließlich die zutreffende Antwortmöglichkeit angekreuzt ist.'
SC2 = 'Ein Punkt ist nur dann zu geben, wenn genau die zwei zutreffenden Aussagen angekreuzt sind.'
SCG = 'Ein Punkt ist nur dann zu geben, wenn für jede Lücke ausschließlich der laut Lösungserwartung richtige Satzteil angekreuzt ist.'
SCM = 'Ein Punkt ist nur dann zu geben, wenn jedem Element ausschließlich die laut Lösungserwartung richtige Zuordnung zugewiesen ist.'

AHS = ['AHS']
BHS = ['HTL', 'HAK', 'HUM', 'BAFEP']


def q(s):
    """Skalar als YAML: mehrzeilig als Blockskalar, sonst in einfachen Anführungszeichen."""
    if isinstance(s, bool):
        return 'true' if s else 'false'
    if isinstance(s, (int, float)):
        return str(s)
    return "'" + str(s).replace("'", "''") + "'"


def block(key, s, ind):
    s = str(s).strip('\n')
    pad = ' ' * ind
    if '\n' in s:
        body = '\n'.join((pad + '  ' + line) if line else '' for line in s.split('\n'))
        return f'{pad}{key}: |-\n{body}\n'
    return f'{pad}{key}: {q(s)}\n'


def mc(correct, wrong, select=1, draw=None):
    """Multiple Choice: `correct` (Text oder Liste), `wrong` Liste; Optionen werden gemischt."""
    rs = correct if isinstance(correct, list) else [correct]
    return {'kind': 'multiple_choice', 'select': select, 'draw': draw,
            'options': [(f'R{i + 1}', t) for i, t in enumerate(rs)]
            + [(f'F{i + 1}', t) for i, t in enumerate(wrong)],
            'correct': [f'R{i + 1}' for i in range(len(rs))]}


def mc2(right, wrong):
    """„2 aus 5“ aus einem Pool richtiger und falscher Aussagen."""
    return mc(right, wrong, select=2, draw=5 if len(right) + len(wrong) > 5 else None)


def gap(*gaps):
    """Lückentext: je Lücke (richtig, falsch1, falsch2)."""
    return {'kind': 'gap_fill', 'gaps': gaps}


def match(pairs, extra=()):
    """Zuordnung: Liste (links, rechts) plus zusätzliche falsche rechte Optionen."""
    return {'kind': 'matching', 'pairs': pairs, 'extra': list(extra)}


def _response(r):
    out = '    response:\n'
    k = r['kind']
    out += f'      kind: {k}\n'
    if k == 'multiple_choice':
        out += f"      select: {r['select']}\n"
        if r.get('draw'):
            out += f"      draw: {r['draw']}\n"
        out += '      options:\n'
        for i, t in r['options']:
            out += f'        - id: {i}\n' + block('text', t, 10)
        out += '      correct:\n' + ''.join(f'        - {c}\n' for c in r['correct'])
        return out, (SC1 if r['select'] == 1 else SC2)
    if k == 'gap_fill':
        out += '      gaps:\n'
        for n, g in enumerate(r['gaps'], 1):
            out += f"        - id: '{n}'\n          options:\n"
            for i, t in zip('abc', g):
                out += f'            - id: {i}\n' + block('text', t, 14)
            out += '          correct: a\n'
        return out, SCG
    if k == 'matching':
        letters = 'ABCDEF'
        out += '      left:\n'
        for n, (l, _) in enumerate(r['pairs'], 1):
            out += f"        - id: '{n}'\n" + block('text', l, 10)
        out += '      right:\n'
        rights = [rr for _, rr in r['pairs']] + r['extra']
        for i, t in zip(letters, rights):
            out += f'        - id: {i}\n' + block('text', t, 10)
        out += '      correct:\n' + ''.join(
            f"        '{n}': {letters[n - 1]}\n" for n in range(1, len(r['pairs']) + 1))
        return out, SCM
    raise ValueError(k)


# AHS-Basisaufgabe → passende BHS-Kompetenz: Es entsteht zusätzlich eine BHS-Fassung (basis-bhs-…).
BHS_TWIN = {
    'gleichung-aufstellen': 'A2 1.1', 'lineare-gleichung': 'A2 1.1', 'gleichungssystem': 'A2 1.2',
    'vektor-zwei-punkte': 'A2 2.3', 'vektor-rechnen': 'A2 2.3', 'vektor-laenge': 'A2 2.3',
    'trig-rechtwinklig': 'A2 2.2', 'funktionswert': 'A3 1.2', 'nullstellen-faktorform': 'A3 1.2',
    'steigung-zwei-punkte': 'A3 1.1', 'lineare-funktion-deuten': 'A3 1.1',
    'lineare-funktion-aufstellen': 'A3 1.1', 'schnittpunkt-geraden': 'A3 1.1',
    'aenderungsrate-linear': 'A3 1.1', 'exponential-wert': 'A3 1.3', 'wachstumsfaktor': 'A3 1.3',
    'verdoppelung': 'A3 1.3', 'sinus-parameter': 'A3 1.4', 'absolute-relative-aenderung': 'A1 1.3',
    'differenzenquotient': 'A4 1.1', 'momentangeschwindigkeit': 'A4 1.1',
    'polynom-ableiten': 'A4 1.2', 'extremstelle-parabel': 'A4 1.2', 'potenzregel': 'A4 1.2',
    'monotonie-ableitung': 'A4 1.2', 'stammfunktion': 'A4 1.3', 'integral-flaeche': 'A4 1.3',
    'mittelwert': 'A5 1.1', 'median': 'A5 1.1', 'laplace-urne': 'A5 2.1',
    'zweimal-drehen': 'A5 2.1', 'gegenwahrscheinlichkeit': 'A5 2.1',
    'erwartungswert-binomial': 'A5 2.2',
}


def task(area, slug, title, comp, **kw):
    """Schreibt die Basis-Aufgabe (und ggf. ihre BHS-Fassung) und gibt die ID zurück."""
    c0 = comp if isinstance(comp, str) else comp[0]
    if not (c0[0] == 'A' and c0[1].isdigit()) and slug in BHS_TWIN:
        _task(area, slug, title, BHS_TWIN[slug], **kw)
    return _task(area, slug, title, comp, **kw)


def _task(area, slug, title, comp, *, grade, minutes, tags, params, prompt, response, hints,
          solution, mistakes=(), constraints=(), schools=None, calc=False, difficulty=1):
    c0 = comp if isinstance(comp, str) else comp[0]
    bhs = c0[0] == 'A' and c0[1].isdigit()
    if bhs:
        schools = None
    schools = schools or (BHS if bhs else AHS)
    d = BASE / ('eigene/bhs/teil-a/basis' if bhs else f'eigene/ahs/{area}/basis')
    tid = f"basis-{'bhs-' if bhs else ''}{slug}"
    depth = '../' * 5
    aids = '  - FORMELSAMMLUNG\n' + ('  - TASCHENRECHNER\n' if calc else '')
    resp, scoring = _response(response)
    out = (f'# yaml-language-server: $schema={depth}schema/task.schema.json\n'
           f'id: {tid}\nversion: 1\nstatus: review\ntitle: {q(title)}\n'
           f"format: {'BHS_TEIL_A' if bhs else 'AHS_TYP_1'}\nschoolTypes:\n"
           + ''.join(f'  - {s}\n' for s in schools)
           + f'schoolGrade: {grade}\ndifficulty: {difficulty}\nestimatedMinutes: {minutes}\n'
           + f"aids:\n{aids}technology: {'allowed' if calc else 'none'}\n"
           + 'tags:\n  - basis\n' + ''.join(f'  - {t}\n' for t in tags)
           + 'level: basis\n')
    out += 'parameters:\n' + '\n'.join('  ' + line for line in params.strip('\n').split('\n')) + '\n'
    if constraints:
        out += 'constraints:\n' + ''.join(f'  - {q(c)}\n' for c in constraints)
    out += ('subtasks:\n  - id: a\n    label: a1\n    competences:\n'
            + ''.join(f'      - {c}\n' for c in ([comp] if isinstance(comp, str) else comp)))
    out += block('prompt', prompt, 4) + resp + '    points: 1\n'
    out += '    hints:\n' + ''.join(block('- x', h, 6).replace('- x:', '-', 1) for h in hints)
    out += block('solution', solution, 4) + block('scoring', scoring, 4)
    if mistakes:
        out += '    typicalMistakes:\n'
        for m, desc, hint in mistakes:
            out += f'      - match: {m}\n' + block('description', desc, 8) + block('hint', hint, 8)
    out += ('license:\n  source: original\n  license: CC-BY-SA-4.0\n'
            '  attribution: MatheMaturaPilot-Redaktion\nauthors:\n  - redaktion\nreviewers: []\n')
    d.mkdir(parents=True, exist_ok=True)
    (d / f'{tid}.yaml').write_text(out)
    return tid
