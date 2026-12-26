"""Altmatura-Aufgaben als Generatoren: eine Aufgabe (Kontext + Teilaufgaben) mit gemeinsamem Variantenpool.

Jede Teilaufgabe benennt ihre Felder mit ihrer id als Präfix, z. B. a1A..a1D (Einfachauswahl),
a1R1/a1F1 (2 aus 5), a1g1a..a1g2c (Lückentext), a1l1/a1r1 (Zuordnung). Richtig ist immer A, R*, g*a, li→ri.
Kontext und Angaben greifen mit [[o.feld]] auf die Variante zu.

Verwendung (siehe aNN.py):
    T = Alt('ahs-2024-PT1-2-26', 'stausee', 'Stausee', tags=[...], grade=12, diff=3, mins=20)
    T.context = '...'
    T.mc('a1', 'AN 1.3', 'Angabe', 'Hinweis', 'Lösung')
    T.write(V)
"""
import json, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent.parent / 'tasks' / 'altmatura'
INV = HERE / 'inventory.json'
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / 'srdpgen'))
from taskgen import SC1, SC2, SCG, SCM, fix_plain  # noqa: E402
from stathelp import de, dm  # noqa: E402

SCHOOLS = {'AHS': ['AHS'], 'BHS': ['HTL', 'HAK', 'HUM', 'BAFEP']}
DIRS = {'AHS_TYP_1': 'ahs/teil-1/{area}', 'AHS_TYP_2': 'ahs/teil-2', 'BHS_TEIL_A': 'bhs/teil-a', 'BHS_TEIL_B': 'bhs/teil-b'}
PREFIX = {'AHS_TYP_1': 'am-ahs1-', 'AHS_TYP_2': 'am-ahs2-', 'BHS_TEIL_A': 'am-bhs-a-', 'BHS_TEIL_B': 'am-bhs-b-'}


# Wortgleiche Teil-B-Aufgaben, die in mehreren Clustern gestellt wurden (Textvergleich der Aufgabenhefte):
# Haupteintrag -> weitere Inventar-Einträge. Sie werden als Dublette markiert, die Schultypen vereinigt.
CLUSTER_DUPS = json.loads((HERE / 'cluster-dubletten.json').read_text()) if (HERE / 'cluster-dubletten.json').exists() else {}


def yq(x):
    return str(x).replace("'", "''")


def ind(text, n):
    return '\n'.join((' ' * n + l) if l else '' for l in str(text).strip('\n').split('\n'))


def inventory():
    return {e['id']: e for e in json.load(open(INV))}


class Alt:
    def __init__(self, ref, slug, title, tags, grade=11, diff=2, mins=None, also=(), seed=None, calc=None, schools=None):
        self.inv = inventory()
        self.ref, self.e = ref, self.inv[ref]
        self.fmt = self.e['format']
        self.slug, self.title, self.tags, self.grade, self.diff = slug, title, tags, grade, diff
        self.mins, self.also, self.calc, self.schools = mins, list(also), calc, schools
        self.also += [x for x in CLUSTER_DUPS.get(ref, []) if x not in self.also]
        self.R = random.Random(seed if seed is not None else sum(map(ord, ref)))
        self.context, self.cfigs, self.subs = '', '', []
        self.keys = []  # (Feldgruppen, die je Teilaufgabe verschieden sein müssen)
        self.edit = 'Auswahlformat und wechselnde Zahlen'

    # ---------------------------------------------------------------- Teilaufgaben
    def _sub(self, sid, comp, prompt, response, hint, sol, scoring, mist, figs, points=1):
        comps = [comp] if isinstance(comp, str) else comp
        s = f'  - id: {sid}\n    label: {sid}\n    competences:\n' + ''.join(f'      - {c}\n' for c in comps)
        s += f'    prompt: |-\n{ind(prompt, 6)}\n'
        if figs:
            s += figs.rstrip('\n') + '\n'
        s += response + f'    points: {points}\n'
        if hint:
            s += f"    hints:\n      - '{yq(hint)}'\n"
        s += f"    solution: |-\n{ind(sol, 6)}\n    scoring: '{yq(scoring)}'\n"
        if mist:
            s += '    typicalMistakes:\n' + ''.join(
                f"      - match: {m}\n        description: '{yq(d)}'\n        hint: '{yq(h)}'\n" for m, d, h in mist)
        self.subs.append(s)

    def mc(self, sid, comp, prompt, hint, sol, keys='ABCD', mist=None, figs=''):
        f = [f'{sid}{k}' for k in keys]
        self.keys.append(f)
        r = ('    response:\n      kind: multiple_choice\n      select: 1\n      options:\n'
             + ''.join(f"        - {{ id: {k}, text: '[[o.{sid}{k}]]' }}\n" for k in keys) + '      correct: [A]\n')
        self._sub(sid, comp, prompt, r, hint, sol, SC1, mist, figs)

    def mc2(self, sid, comp, prompt, hint, sol, nR=2, nF=3, mist=None, figs='', select=None):
        ids = [f'R{i}' for i in range(1, nR + 1)] + [f'F{i}' for i in range(1, nF + 1)]
        self.keys.append([f'{sid}{k}' for k in ids])
        sel = select or 2
        draw = '' if nR + nF == 5 else '      draw: 5\n'
        r = (f'    response:\n      kind: multiple_choice\n      select: {sel}\n{draw}      options:\n'
             + ''.join(f"        - {{ id: {k}, text: '[[o.{sid}{k}]]' }}\n" for k in ids)
             + f"      correct: [{', '.join(ids[:nR])}]\n")
        self._sub(sid, comp, prompt, r, hint, sol, SC2 if sel == 2 else SC1, mist, figs)

    def gap(self, sid, comp, prompt, hint, sol, mist=None, figs=''):
        self.keys += [[f'{sid}g1{x}' for x in 'abc'], [f'{sid}g2{x}' for x in 'abc']]
        r = '    response:\n      kind: gap_fill\n      gaps:\n'
        for g in '12':
            r += f"        - id: '{g}'\n          options:\n" + ''.join(
                f"            - {{ id: {x}, text: '[[o.{sid}g{g}{x}]]' }}\n" for x in 'abc') + '          correct: a\n'
        self._sub(sid, comp, prompt, r, hint, sol, SCG, mist, figs)

    def match(self, sid, comp, prompt, hint, sol, nl=4, nr=6, figs=''):
        L = 'ABCDEF'
        self.keys += [[f'{sid}l{i}' for i in range(1, nl + 1)], [f'{sid}r{i}' for i in range(1, nr + 1)]]
        r = ('    response:\n      kind: matching\n      left:\n'
             + ''.join(f"        - {{ id: '{i}', text: '[[o.{sid}l{i}]]' }}\n" for i in range(1, nl + 1))
             + '      right:\n' + ''.join(f"        - {{ id: {L[i - 1]}, text: '[[o.{sid}r{i}]]' }}\n" for i in range(1, nr + 1))
             + '      correct:\n' + ''.join(f"        '{i}': {L[i - 1]}\n" for i in range(1, nl + 1)))
        self._sub(sid, comp, prompt, r, hint, sol, SCM, None, figs)

    # ---------------------------------------------------------------- Ausgabe
    def write(self, V, minv=22, n=40):
        V = [v for v in V if all(len({str(v[k]) for k in g}) == len(g) for g in self.keys)]
        uniq = {json.dumps(v, sort_keys=True): v for v in V}
        V = list(uniq.values())
        assert len(V) >= minv, (self.slug, len(V))
        self.R.shuffle(V)
        e, fmt = self.e, self.fmt
        comps = re.findall(r'^      - (\S+ \S+)$', ''.join(self.subs), re.M)
        area = comps[0].split()[0].lower() if fmt == 'AHS_TYP_1' else None
        d = DIRS[fmt].format(area=area)
        sid = PREFIX[fmt] + self.slug
        calc = self.calc if self.calc is not None else fmt != 'AHS_TYP_1'
        depth = '../' * (d.count('/') + 3)
        mins = self.mins or (5 if fmt == 'AHS_TYP_1' else 10 * len(self.subs))
        if fmt == 'BHS_TEIL_B' and not self.schools:
            cl = set(e['cluster']) | {c for x in self.also if x in self.inv for c in self.inv[x]['cluster']}
            st = [c for c in SCHOOLS['BHS'] if c in cl]
        else:
            st = self.schools or SCHOOLS[e['matura']] if fmt != 'BHS_TEIL_B' else self.schools
        nr = e['nr'].get('T1') or e['nr'].get('T2') or e['nr'].get('AHS') or next(iter(e['nr'].values()))
        heft = '' if e['matura'] == 'AHS' else ' (' + ', '.join(sorted(set(e['cluster']))) + ')'
        quelle = (f"Reifeprüfung {'AHS Mathematik' if e['matura'] == 'AHS' else 'BHS Angewandte Mathematik'}{heft}, "
                  f"{e['terminName']}, Aufgabe {nr} „{e['titel']}“")
        head = (f'# yaml-language-server: $schema={depth}schema/task.schema.json\n'
                f"id: {sid}\nversion: {getattr(self, 'version', 1)}\nstatus: review\ntitle: '{yq(self.title)}'\nformat: {fmt}\nschoolTypes:\n"
                + ''.join(f'  - {s}\n' for s in st)
                + f'schoolGrade: {self.grade}\ndifficulty: {self.diff}\nestimatedMinutes: {mins}\naids:\n  - FORMELSAMMLUNG\n'
                + ('  - TASCHENRECHNER\n' if calc else '') + f"technology: {'allowed' if calc else 'none'}\ntags:\n"
                + f"  - altmatura-{e['termin'].lower()}\n" + ''.join(f'  - {t}\n' for t in self.tags))
        body = 'parameters:\n  o:\n    pick:\n' + ''.join('      - ' + json.dumps(v, ensure_ascii=False) + '\n' for v in V[:n])
        if self.cfigs:
            body += 'contextFigures:\n' + self.cfigs.rstrip('\n') + '\n'
        if self.context:
            body += f'context: |-\n{ind(self.context, 2)}\n'
        body += 'subtasks:\n' + ''.join(self.subs)
        lic = ('license:\n  source: altmatura\n  license: Amtliches Werk (§ 7 UrhG)\n'
               f"  attribution: 'Datenquelle: Bundesministerium für Bildung ({yq(quelle)}; bearbeitet: {self.edit})'\n"
               '  url: https://www.matura.gv.at/srdp/ueberblick\nauthors:\n  - redaktion\nreviewers: []\n')
        out = BASE / d / f'{sid}.yaml'
        out.parent.mkdir(parents=True, exist_ok=True)
        if out.exists() and '# grafik:' in out.read_text() and not getattr(self, 'lock', None):
            return sid  # zu einer Zeichenaufgabe umgebaut (altmatura/g03) – nicht zurückbauen
        if getattr(self, 'lock', None):
            head = head.replace('\nid: ', f'\n# grafik: {self.lock} (alte Generatoren überschreiben diese Datei nicht)\nid: ', 1)
        out.write_text(head + fix_plain(body.rstrip('\n')) + '\n' + lic)
        self.mark(sid)
        return sid

    def mark(self, sid):
        data = json.load(open(INV))
        for x in data:
            if x['id'] == self.ref:
                x['status'], x['aufgabe'] = 'übernommen', sid
            elif x['id'] in self.also:
                x['status'], x['aufgabe'] = 'dublette', sid
        INV.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')


def skip(ref, status, notiz):
    """Eintrag als übersprungen markieren (z. B. 'im-srdp-pool', 'dublette', 'zeichnung')."""
    data = json.load(open(INV))
    for x in data:
        if x['id'] == ref:
            x['status'], x['notiz'] = status, notiz
    INV.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
