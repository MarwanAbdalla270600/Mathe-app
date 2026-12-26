"""Altmatura BHS – Teil A: Einträge ohne weitere übernehmbare Teilaufgaben abschließen.
Die SRDP-Aufgaben decken alle rechnerischen Teile ab; was übrig bleibt, ist reines Zeichnen/Ablesen aus Abbildungen."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import skip

GEDECKT = ['bhs-2015-PT1-A-halbwertszeit des wissens', 'bhs-2016-PT2-A-baseball', 'bhs-2017-PT3-A-erfassen der geschwindigkeit', 'bhs-2019-PT1-A-sonnenaufgang',
           'bhs-2019-PT3-A-wandern', 'bhs-2020-PT1-A-fressverhalten von furchenwalen', 'bhs-2020-PT2-A-winterliche fahrbahnverhältnisse im straßenverkehr',
           'bhs-2020-PT3-A-torre de collserola', 'bhs-2020-PT3-A-sauna', 'bhs-2021-PT2-A-bordcomputer', 'bhs-2022-PT3-A-gartensauna', 'bhs-2023-PT1-A-wandern',
           'bhs-2023-PT2-A-san francisco', 'bhs-2023-PT3-A-straßenrad wm', 'bhs-2023-PT3-A-ruderboot', 'bhs-2024-PT1-A-karo', 'bhs-2024-PT1-A-speiseeis',
           'bhs-2024-PT2-A-gitarre', 'bhs-2024-PT2-A-blutzuckerwerte', 'bhs-2025-PT1-A-im kino', 'bhs-2025-PT1-A-zugfahrt', 'bhs-2026-PT1-A-pilze', 'bhs-2026-PT1-A-haunold']
for ref in GEDECKT:
    skip(ref, 'im-srdp-pool', 'Rechnerische Teile im SRDP-Pool; Rest nur Zeichnen/Ablesen aus Abbildungen')
skip('bhs-2019-PT3-A-entwicklung von katzen und hunden', 'grafikgebunden', 'Alle Teilaufgaben beruhen auf Abbildungen (Ablesen/Zeichnen)')
