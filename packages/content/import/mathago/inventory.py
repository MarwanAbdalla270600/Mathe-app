"""Inventar der Themen-Sammlungen aus ~/Documents/mathago (Zusammenstellungen offizieller BMBWF-Aufgaben).

Liest die Inhaltsverzeichnisse (Titel, SRDP-Nummer, Stufe), führt doppelte Nummern zusammen und
gleicht mit dem Bestand ab: schon importiert (Tag srdp-<Nummer>, gleicher Titel im SRDP-Tracker
oder in den Altmaturen) = „vorhanden“. Die Aufgabentexte sind in den PDFs Bilder → Import über
gerenderte Seiten wie beim SRDP-Import.
Aufruf: python3 import/mathago/inventory.py [<pdf-ordner>]
"""
import collections, json, pathlib, re, subprocess, sys, unicodedata

HERE = pathlib.Path(__file__).resolve().parent
CONTENT = HERE.parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.home() / 'Documents/mathago'
OUT = HERE / 'inventory.json'


def norm(s):
    s = unicodedata.normalize('NFKC', s).lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss')):
        s = s.replace(a, b)
    s = re.sub(r'\(\d+\)', '', s)
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def toc(pdf):
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(str(pdf))
    text = '\n'.join(doc[i].get_textpage().get_text_range() for i in range(min(6, len(doc))))
    level, out = None, []
    for line in text.split('Lösungen.....')[0].splitlines():
        m = re.match(r'^(.+?)\s*\.{5,}\s*(\d+)\s*$', line.strip())
        if not m:
            continue
        name, page = m.group(1).strip(), int(m.group(2))
        if '(' not in name and ' - ' not in name:
            level = name
            continue
        ref = re.search(r'\(([^()]*_[^()]*)\)', name) or re.search(r'-\s*(\d_\d+)\s*,', name)
        gk = re.search(r'\b([A-Z]{2}) ?(\d+\.\d+)\b', name)
        title = re.split(r'\*|\s\(|\s-\s', name)[0].strip()
        out.append(dict(sammlung=pdf.stem, stufe=level, seite=page, titel=title, ref=ref.group(1).strip() if ref else None,
                        gk=f'{gk.group(1)} {gk.group(2)}' if gk else None, stern='*' in name))
    return out


def main():
    items = [x for pdf in sorted(SRC.glob('*.pdf')) for x in toc(pdf)]
    tags = subprocess.run(['grep', '-rhoE', r'^  - srdp-[^ ]+$', str(CONTENT / 'tasks')], capture_output=True, text=True).stdout.split()
    have_ref = {t[5:] for t in tags if t.startswith('srdp-')}
    srdp = {norm(e['titel']): e for e in json.load(open(CONTENT / 'import/srdp-inventory.json')) if e['status'] == 'übernommen'}
    alt = {norm(e['titel']): e for e in json.load(open(CONTENT / 'import/altmatura/inventory.json')) if e['status'] == 'übernommen'}
    old = {(e['sammlung'], e['titel'], e.get('ref')): e for e in json.load(open(OUT))} if OUT.exists() else {}
    seen = {}
    for x in items:
        key = x['ref'] or f"{x['sammlung']}:{norm(x['titel'])}"
        o = old.get((x['sammlung'], x['titel'], x['ref']), {})
        if key in seen:
            x['status'], x['notiz'] = 'dublette', f'auch in {seen[key]}'
        elif x['ref'] and x['ref'] in have_ref:
            x['status'], x['notiz'] = 'vorhanden', f"Tag srdp-{x['ref']}"
        elif norm(x['titel']) in srdp:
            x['status'], x['notiz'] = 'vorhanden', f"SRDP-Import: {srdp[norm(x['titel'])].get('aufgabe')}"
        elif norm(x['titel']) in alt:
            x['status'], x['notiz'] = 'vorhanden', f"Altmatura: {alt[norm(x['titel'])].get('aufgabe')}"
        else:
            x['status'] = o.get('status', 'offen')
            if 'aufgabe' in o:
                x['aufgabe'] = o['aufgabe']
        seen.setdefault(key, x['sammlung'])
    OUT.write_text(json.dumps(items, ensure_ascii=False, indent=1) + '\n')
    c = collections.Counter(x['status'] for x in items)
    print(len(items), dict(c))
    print(collections.Counter(x['sammlung'] for x in items if x['status'] == 'offen').most_common())


if __name__ == '__main__':
    main()
