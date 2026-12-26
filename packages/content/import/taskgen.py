"""Hilfen zum Anlegen von SRDP-Aufgaben als YAML-Vorlage (für die tägliche Erweiterung).

Verwendung in einem kleinen Skript (Beispiel in README.md):

    import sys; sys.path.insert(0, 'packages/content/import')
    from taskgen import srdp_task
    srdp_task('AHS_TYP_1', 'mein-slug', '1_1234', 'Titel', 10, 2, 3, ['tag'], BODY,
              area='fa', mark=('Funktionen/Lineare-Funktion', 7, 'Titelanfang'))

BODY ist der YAML-Teil ab `parameters:` (bzw. `subtasks:`). Platzhalter für Bewertungstexte:
{SC1} eine richtige Option, {SC2} zwei aus fünf, {SCG} Lückentext, {SCM} Zuordnung.
SRDP-Nummer unbekannt (nur Bild in der Sammlung)? Dann einen internen Verweis `ms_<kürzel><seite>`
angeben, z. B. 'ms_lf07c', und mit teil='a' die Teilaufgabe nennen.
`mark` trägt die neue Aufgabe in srdp-inventory.json ein; danach `python3 sync-tracker.py`.
"""
import json, os, re, pathlib

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent / 'tasks'
SCHOOLS = {'AHS': ['AHS'], 'BHS': ['HTL', 'HAK', 'HUM', 'BAFEP']}
DIRS = {'AHS_TYP_2': 'srdp/ahs/typ2', 'BHS_TEIL_A': 'srdp/bhs/teil-a', 'BHS_TEIL_B': 'srdp/bhs/teil-b'}
PREFIX = {'AHS_TYP_2': 'srdp-typ2-', 'BHS_TEIL_A': 'srdp-bhs-a-', 'BHS_TEIL_B': 'srdp-bhs-b-'}

SC1 = 'Ein Punkt ist nur dann zu geben, wenn ausschließlich die zutreffende Antwortmöglichkeit angekreuzt ist.'
SC2 = 'Ein Punkt ist nur dann zu geben, wenn genau die zwei zutreffenden Aussagen angekreuzt sind.'
SCG = 'Ein Punkt ist nur dann zu geben, wenn für jede Lücke ausschließlich der laut Lösungserwartung richtige Satzteil angekreuzt ist.'
SCM = 'Ein Punkt ist nur dann zu geben, wenn jedem Element ausschließlich die laut Lösungserwartung richtige Zuordnung zugewiesen ist.'


def fix_plain(body):
    """Unquotierte Werte mit ': ' oder ' #' als Blockskalar schreiben (YAML-Fallen)."""
    out = []
    for line in body.split('\n'):
        m = re.match(r'^(\s*)(- )?(text|prompt|solution|hint|description|scoring): (.*)$', line)
        if m and m.group(4) and m.group(4)[0] not in "'\"|>{[" and (': ' in m.group(4) or ' #' in m.group(4)):
            ind = m.group(1) + ('  ' if m.group(2) else '')
            out.append(f"{m.group(1)}{m.group(2) or ''}{m.group(3)}: |-")
            out.append(f"{ind}  {m.group(4)}")
        else:
            out.append(line)
    return '\n'.join(out)


GRAFIK_MARK = '# grafik:'


def grafik_locked(path):
    """Zu Zeichen-/Graphaufgaben umgebaute Dateien (srdpgen/b80+) nicht mehr von alten Generatoren überschreiben."""
    return path.exists() and GRAFIK_MARK in path.read_text()


def mark_inv(sammlung, seite, titel, aufgabe, srdp=None):
    p = HERE / 'srdp-inventory.json'
    inv = json.loads(p.read_text())
    hits = [e for e in inv if e['sammlung'].endswith(sammlung) and e['seite'] == seite and e['titel'].startswith(titel)]
    if len(hits) > 1:
        # Gleichnamige Aufgaben auf derselben Seite: die bereits zugeordnete oder die erste freie
        hits = [e for e in hits if e.get('aufgabe') == aufgabe] or [e for e in hits if not e.get('aufgabe')][:1]
    assert len(hits) == 1, f'{len(hits)} Treffer für {sammlung} S. {seite} „{titel}“'
    hits[0]['aufgabe'] = aufgabe
    if srdp:
        hits[0]['srdp'] = srdp
    p.write_text(json.dumps(inv, ensure_ascii=False, indent=2) + '\n')


def srdp_task(fmt, slug, srdp, title, grade, diff, minutes, tags, body, area='ws', calc=None,
              edit='Auswahlformat und wechselnde Zahlen', schools=None, teil=None, orig=None, mark=None):
    if fmt == 'AHS_TYP_1':
        d, prefix = f'srdp/ahs/{area}', f'srdp-{area}-'
    else:
        d, prefix = DIRS[fmt], PREFIX[fmt]
    if calc is None:
        calc = fmt != 'AHS_TYP_1'
    st = schools or SCHOOLS['AHS' if fmt.startswith('AHS') else 'BHS']
    depth = '../' * (d.count('/') + 2)
    aids = '  - FORMELSAMMLUNG\n' + ('  - TASCHENRECHNER\n' if calc else '')
    head = (f'# yaml-language-server: $schema={depth}schema/task.schema.json\n'
            f'id: {prefix}{slug}\nversion: 1\nstatus: review\ntitle: {title}\nformat: {fmt}\nschoolTypes:\n'
            + ''.join(f'  - {s}\n' for s in st)
            + f'schoolGrade: {grade}\ndifficulty: {diff}\nestimatedMinutes: {minutes}\naids:\n{aids}'
            + f"technology: {'allowed' if calc else 'none'}\ntags:\n  - srdp-{srdp}\n"
            + ''.join(f'  - {t}\n' for t in tags))
    if srdp.startswith('ms_'):
        aref = (f'„{orig or title}“' + (f', Teil {teil}' if teil else '')
                + f' (SRDP-Nummer in der Übungssammlung nicht angegeben, interner Verweis {srdp})')
    else:
        aref = f'{srdp} „{orig or title}“'
    lic = ('license:\n  source: srdp\n  license: CC-BY-4.0\n'
           f"  attribution: 'Datenquelle: Bundesministerium für Bildung (SRDP-Aufgabenpool, Aufgabe {aref}; bearbeitet: {edit})'\n"
           '  url: https://aufgabenpool.at/srdp/startseite/\nauthors:\n  - redaktion\nreviewers: []\n')
    for k, v in {'{SC1}': SC1, '{SC2}': SC2, '{SCG}': SCG, '{SCM}': SCM}.items():
        body = body.replace(k, v)
    body = fix_plain(body.strip('\n'))
    os.makedirs(BASE / d, exist_ok=True)
    out = BASE / d / f'{prefix}{slug}.yaml'
    if grafik_locked(out):
        return prefix + slug
    out.write_text(head + body + '\n' + lic)
    if mark:
        mark_inv(mark[0], mark[1], mark[2], prefix + slug, None if srdp.startswith('ms_') else srdp)
    return prefix + slug
