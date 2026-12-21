"""Inventar aller Altmatura-Aufgaben (AHS und BHS) aus den extrahierten Texten (extract.py).

Aufruf: python3 import/altmatura/inventory.py <textdir>
Schreibt import/altmatura/inventory.json; bestehende Status/Verweise bleiben erhalten.
Dubletten: BHS-Teil-A-Aufgaben stehen an einem Termin in mehreren Cluster-Heften – sie werden über
(Termin, Titel) zusammengeführt. Gleich betitelte Aufgaben an verschiedenen Terminen bekommen einen
Hinweis „gleicher Titel wie …“, die Entscheidung trifft der Import (Rerollen ersetzt Fast-Duplikate).
"""
import json, pathlib, re, sys, unicodedata

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / 'inventory.json'
CL = {'HTL1': 'HTL', 'HTL2': 'HTL', 'HAK': 'HAK', 'HLFS-HUM': 'HUM', 'BAfEP-BASOP-BRP': 'BAFEP'}
TERMIN = {'PT1': 'Haupttermin', 'PT2': 'Herbsttermin', 'PT3': 'Wintertermin'}


def norm(s):
    s = unicodedata.normalize('NFKC', s).lower()
    s = re.sub(r'\*|\(.*?\)', '', s)
    return re.sub(r'[^a-zäöüß0-9]+', ' ', s).strip()


def tasks(path):
    """[(nr, zusatz, titel)] aus einem Aufgabenheft"""
    lines = path.read_text().splitlines()
    out = []
    for i, l in enumerate(lines):
        m = re.match(r'^Aufgabe (\d+)\s*(\(.*\))?\s*$', l.strip())
        if not m:
            continue
        title = ''
        for k in range(i + 1, min(i + 8, len(lines))):
            t = lines[k].strip()
            if t and not t.startswith('<<<') and not re.fullmatch(r'\d+', t) and not t.startswith('Aufgabenstellung'):
                title = t
                break
        out.append((int(m.group(1)), m.group(2) or '', title.rstrip(' *')))
    return out


def gks(path):
    """Aufgabennummer -> Grundkompetenz (AHS-Lösungshefte ab 2019)"""
    if not path or not path.exists():
        return {}
    res, cur = {}, None
    for l in path.read_text().splitlines():
        m = re.match(r'^Aufgabe (\d+)', l.strip())
        if m:
            cur = int(m.group(1))
        g = re.search(r'Grundkompetenz(?:en)?: *([A-Z]{2} ?\d+\.\d+(?:[,; ]+[A-Z]{2} ?\d+\.\d+)*)', l)
        if g and cur and cur not in res:
            res[cur] = [re.sub(r'([A-Z]{2}) ?', r'\1 ', x) for x in re.findall(r'[A-Z]{2} ?\d+\.\d+', g.group(1))]
    return res


def main(textdir):
    textdir = pathlib.Path(textdir)
    old = {e['id']: e for e in json.load(open(OUT))} if OUT.exists() else {}
    inv = {}
    srdp = {}
    for x in json.load(open(HERE.parent / 'srdp-inventory.json')):
        if x.get('titel'):
            a = x.get('aufgabe')
            srdp.setdefault(norm(x['titel']), []).append(
                f"{x['sammlung'].split('/')[-1]} S.{x.get('seite')}: {x['status']}" + (f' ({a if isinstance(a, str) else ", ".join(a)})' if a else ''))
    import glob
    typ2 = {}
    for f in glob.glob(str(HERE.parent.parent / 'tasks/srdp/ahs/typ2/*.yaml')):
        t = re.search(r'^title: (.+)$', open(f).read(), re.M).group(1).strip("'")
        typ2[norm(t)] = pathlib.Path(f).stem
    for folder in sorted(textdir.iterdir()):
        bhs = folder.name.startswith('BHS')
        cluster = next((v for k, v in CL.items() if folder.name.endswith(k)), None)
        for f in sorted(folder.glob('KL*_AU*.txt')):
            m = re.match(r'KL(\d\d)_(PT\d)_', f.name)
            if not m:
                continue
            jahr, pt = 2000 + int(m.group(1)), m.group(2)
            termin = f'{jahr}-{pt}'
            lo = next(iter(sorted(folder.glob(f.name.split('_AU')[0] + '_LO*.txt'))), None)
            gk = gks(lo) if not bhs else {}
            ahs_t2_file = '_T2_' in f.name
            for nr, zus, titel in tasks(f):
                if not titel:
                    continue
                if bhs:
                    teil = 'B' if 'Teil B' in zus else 'A'
                    key = f'bhs-{termin}-{teil}-' + (norm(titel) if teil == 'A' else f'{cluster}-{norm(titel)}')
                    fmt = 'BHS_TEIL_B' if teil == 'B' else 'BHS_TEIL_A'
                else:
                    teil = '2' if ahs_t2_file or 'Teil 2' in zus else '1'
                    key = f'ahs-{termin}-{teil}-{nr:02d}'
                    fmt = 'AHS_TYP_2' if teil == '2' else 'AHS_TYP_1'
                e = inv.setdefault(key, {
                    'id': key, 'matura': 'BHS' if bhs else 'AHS', 'termin': termin,
                    'terminName': f'{TERMIN[pt]} {jahr}', 'teil': teil, 'format': fmt, 'titel': titel,
                    'nr': {}, 'cluster': [], 'gk': gk.get(nr, []),
                })
                hk = cluster or 'AHS'
                e['nr'].setdefault(hk if bhs else ('T2' if ahs_t2_file else 'T1'), nr)
                if cluster and cluster not in e['cluster']:
                    e['cluster'].append(cluster)
                if 'best-of' in zus.lower():
                    e['bestOf'] = True
    # gleiche Titel an anderen Terminen / bereits im SRDP-Pool
    first = {}
    for e in sorted(inv.values(), key=lambda x: (x['termin'], x['id'])):
        k = (e['matura'], e['teil'], norm(e['titel']))
        if k in first:
            e['gleicherTitelWie'] = first[k]
        else:
            first[k] = e['id']
        if norm(e['titel']) in srdp:
            e['srdpTreffer'] = srdp[norm(e['titel'])]
        if e['format'] == 'AHS_TYP_2' and norm(e['titel']) in typ2:
            e['srdpTreffer'] = e.get('srdpTreffer', []) + [f"Typ-2-Aufgabe {typ2[norm(e['titel'])]}"]
        o = old.get(e['id'], {})
        e['status'] = o.get('status', 'offen')
        for x in ('aufgabe', 'notiz'):
            if x in o:
                e[x] = o[x]
    data = sorted(inv.values(), key=lambda x: (x['matura'], x['termin'], x['teil'], min(x['nr'].values())))
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
    import collections
    c = collections.Counter((e['matura'], e['teil']) for e in data)
    print(len(data), dict(c), 'gleicher Titel:', sum('gleicherTitelWie' in e for e in data),
          'Titel im SRDP-Pool:', sum('srdpTreffer' in e for e in data))


if __name__ == '__main__':
    main(sys.argv[1])
