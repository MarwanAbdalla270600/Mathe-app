"""Liest alle Aufgabenüberschriften aus den Übungssammlungen (PDF) und schreibt die Rohliste.

Einmaliger Scan, braucht pypdfium2 (pip install pypdfium2). Aufruf:
    python scan-collections.py <Ordner mit den Sammlungen> > scan.json
Danach `python sync-tracker.py --merge scan.json` übernimmt neue Einträge in srdp-inventory.json.

Erkannt werden drei Layouts:
- Überschriften mit SRDP-Nummer, z. B. „Glücksspiel* (A_282)“
- Überschrift in 11,5 pt mit Quellzeile darunter („AHS-Matura (Aufgabenpool, 1_1460)“)
- Überschrift mit Teilaufgaben, z. B. „Deepfakes* a)“ (Aufgabentext nur als Bild)
Seiten ab „Lösungen …“ zählen nicht.
"""
import json, re, sys, pathlib
import pypdfium2 as pdfium
import pypdfium2.raw as R

ID = r'(?:[AB]_\d{3}|\d_\d{2,4})'
STUFE = re.compile(r'^(T|★{1,3})\s*Aufgaben\s*$')
HEAD = re.compile(r'^(?P<t>.+?)\s*(?P<star>\*)?\s*(?:\(\s*(?P<id>' + ID + r')\s*\)\s*\*?)?\s*(?P<teile>[a-e]\d?\)(?:\s*[–-]\s*[a-e]\d?\))?)?\s*$')


def lines(page):
    tp = page.get_textpage(); n = tp.count_chars()
    cur, sizes, out = '', {}, []
    def flush():
        if cur.strip():
            out.append((max(sizes, key=sizes.get) if sizes else 0, cur.strip()))
    for i in range(n):
        ch = chr(R.FPDFText_GetUnicode(tp.raw, i))
        if ch in '\r\n':
            flush(); cur, sizes = '', {}; continue
        cur += ch
        if not ch.isspace():
            s = round(R.FPDFText_GetFontSize(tp.raw, i), 1); sizes[s] = sizes.get(s, 0) + 1
    flush()
    return out


def fix(s):  # Ligaturen, die der Textlayer falsch liefert
    return s.replace('J', 'ff') if re.search(r'[a-zäöü]J[a-zäöü]', s) else s.replace('7', 'ff') if re.search(r'[a-zäöü]7[a-zäöü]', s) else s


def scan(pdf, rel):
    doc = pdfium.PdfDocument(str(pdf))
    out, stufe, started = [], None, False
    for pi in range(1, len(doc)):
        ls = [(s, l) for s, l in lines(doc[pi]) if not l.isdigit() and '. . .' not in l and '....' not in l]
        if started and any(l.startswith('Lösungen') or (re.search(r'Aufgaben\s*[–-]\s*Lösungen', l)) for _, l in ls):
            break
        if any(l.startswith('Inhaltsverzeichnis') for _, l in ls):
            continue
        sized = any(s == 11.5 for s, _ in ls)
        for k, (s, l) in enumerate(ls):
            m = STUFE.match(l)
            if m:
                stufe = m.group(1); started = True; continue
            if not started or l.startswith(('Aufgabensammlung', 'Mathe mit David', 'Geeignet für')):
                continue
            if sized and s != 11.5:
                continue
            if s in (8.0, 8.5, 9.0) or len(l) > 90:
                continue
            h = HEAD.match(l)
            if not h:
                continue
            e = {'sammlung': rel, 'seite': pi + 1, 'stufe': stufe, 'titel': fix(h.group('t')).strip(' *')}
            if h.group('teile'): e['teile'] = h.group('teile').replace(' ', '')
            if h.group('id'): e['srdp'] = h.group('id')
            if sized and k + 1 < len(ls) and ls[k + 1][0] == 8.5:
                q = ls[k + 1][1]; e['quelle'] = q
                m2 = re.search(ID, q)
                if m2 and 'Aufgabenpool' in q: e['srdp'] = m2.group(0)
            out.append(e)
    return out


if __name__ == '__main__':
    root = pathlib.Path(sys.argv[1])
    res = []
    for pdf in sorted(root.rglob('*.pdf')):
        rel = str(pdf.relative_to(root))[:-4]
        if 'formelsammlung' in rel.lower():
            continue
        res += scan(pdf, rel)
    json.dump(res, sys.stdout, ensure_ascii=False, indent=1)
