"""Altmatura BHS – Teil B: Einträge, deren Text vollständig in einer bereits umgesetzten Clusterfassung enthalten ist (Teilmenge) → dublette.
Die Schultypen ergänzt import/school-types.py anhand der Cluster aller verknüpften Einträge."""
import json, pathlib

INV = pathlib.Path(__file__).resolve().parent / 'inventory.json'
DUP = {
    'bhs-2017-PT2-B-BAFEP-wohnungen': 'am-bhs-b-wohnungen-regression-mittelwert-vierfeldertafel',
    'bhs-2017-PT2-B-HUM-wohnungen': 'am-bhs-b-wohnungen-regression-mittelwert-vierfeldertafel',
    'bhs-2017-PT3-B-HUM-epidemie': 'am-bhs-b-epidemie-verdopplung-logistisch',
    'bhs-2019-PT2-B-BAFEP-brücken zwischen gebäuden': 'am-bhs-b-bruecken-stuetzen-parabelbogen',
}
data = json.load(open(INV))
for x in data:
    if x['id'] in DUP:
        x['status'], x['aufgabe'] = 'dublette', DUP[x['id']]
        x['notiz'] = 'Text ist Teilmenge der HAK-/BAfEP-Fassung (gleiche Teilaufgaben)'
INV.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
