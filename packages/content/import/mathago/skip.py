"""Eintrag im Mathago-Inventar als nicht übernommen markieren: python3 skip.py <ref> <status> <notiz>."""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent / 'inventory.json'


def skip(ref, status, notiz):
    inv = json.loads(P.read_text())
    hits = [e for e in inv if e.get('ref') == ref and e['status'] == 'offen']
    assert hits, ref
    for e in hits:
        e['status'], e['notiz'] = status, notiz
    P.write_text(json.dumps(inv, ensure_ascii=False, indent=1) + '\n')


if __name__ == '__main__':
    skip(*sys.argv[1:4])
