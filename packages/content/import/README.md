# Übernahme von SRDP-Aufgaben

Aufgaben aus dem SRDP-Aufgabenpool des Bundesministeriums für Bildung (BMB) dürfen übernommen
werden. Grundlage ist die Nutzungsregelung auf https://aufgabenpool.at/srdp/startseite/
(Abschnitt 9, „Urheberrechtliche Nutzungsregelung“):

- **Lizenz:** CC BY 4.0. Die Nutzung ist ausdrücklich auch kommerziell erlaubt, „zum Beispiel
  durch Verlage oder Lernplattformbetreiber“.
- **Namensnennung:** „Datenquelle: Bundesministerium für Bildung“.
- **Ausgenommen** sind Originaltexte, Abbildungen und Tondateien Dritter in den Aufgaben. Diese
  übernehmen wir nie. Abbildungen werden mit den eigenen Abbildungstypen neu erstellt, fremde
  Texte (Zeitungsartikel o. Ä.) durch eigene ersetzt.

## Vorgehen

1. Die Aufgabe im Original lesen. Die Nummer (z. B. `1_1613`) steht im Aufgabenpool.
2. Sie als **Vorlage** neu schreiben (ADR-0020): Zahlen werden zu Parametern, der Kontext darf
   variieren.
3. Sie in ein **Auswahlformat** bringen (ADR-0019). Die Distraktoren sind typische Fehler mit
   passender Rückmeldung.
4. Die Lizenz eintragen:

   ```yaml
   tags:
     - srdp-1_1613
   license:
     source: srdp
     license: CC-BY-4.0
     attribution: 'Datenquelle: Bundesministerium für Bildung (SRDP-Aufgabenpool, Aufgabe 1_1613 „Spielwürfel“; bearbeitet: Auswahlformat und wechselnde Zahlen)'
     url: https://aufgabenpool.at/srdp/startseite/
   ```

   `tasks-quality.test.ts` prüft Lizenz, Namensnennung, Link und das Tag `srdp-<Nummer>`.
   Außerdem prüft er, dass keine SRDP-Aufgabe doppelt übernommen wird.

5. Lösung und Varianten nachrechnen. Die Redaktionsansicht hat dafür „Andere Variante“.
6. `python3 sync-tracker.py` ausführen. Einträge mit SRDP-Nummer (ohne Teilaufgaben) werden über das
   Tag automatisch abgehakt. Bei Einträgen mit Teilaufgaben oder ohne Nummer vorher in
   `srdp-inventory.json` die Felder `aufgabe` (ID der neuen Aufgabe) und `srdp` eintragen.

## Bestandsliste und Fortschritt

- **`FORTSCHRITT.md`** ist die Checkliste aller Aufgaben aus den 27 Übungssammlungen (ohne
  Formelsammlung), gruppiert nach Sammlung und Stufe (T, ★ bis ★★★). Sie wird erzeugt, nicht von
  Hand bearbeitet.
- **`srdp-inventory.json`** enthält die Daten dazu: Sammlung, Seite, Stufe, Titel, Teilaufgaben,
  SRDP-Nummer (falls in der Sammlung angegeben), Quelle (z. B. „AHS-Matura 2024, Aufgabe 19“),
  Status (`offen`, `übernommen`, `zurückgestellt` mit `grund`) und die übernommene Aufgabe.
- **`scan-collections.py`** hat die Liste aus den Überschriften der PDFs erzeugt (braucht
  `pypdfium2`). Mit `sync-tracker.py --merge <scan.json>` lassen sich neue Sammlungen einarbeiten,
  ohne vorhandene Status zu verlieren.

Viele Sammlungen nennen die SRDP-Nummer nicht im Text; sie steht dann nur im Bild der Aufgabe und
wird beim Übernehmen nachgetragen.

## Tägliche Erweiterung (Arbeitsablauf)

1. In `FORTSCHRITT.md` offene Einträge wählen (Seite und Sammlung stehen dabei) und die Seiten der
   PDF-Sammlung lesen.
2. Ein kurzes Python-Skript mit `taskgen.srdp_task(...)` schreiben (Beispiel unten) und ausführen.
   Abbildungen werden mit den eigenen Abbildungstypen nachgebaut (siehe `docs/content-guide.md`).
3. Prüfen:
   - `pnpm --filter @mmp/content build && pnpm --filter @mmp/content preview <id> 1,2,3`
   - `cd packages/content && npx vitest run src/tasks-quality.test.ts` (mind. 20 Varianten,
     eindeutige Optionen, Lizenzangaben)
4. `python3 packages/content/import/sync-tracker.py` hakt die Aufgaben in `FORTSCHRITT.md` ab.
5. Committen.

```python
import sys; sys.path.insert(0, 'packages/content/import')
from taskgen import srdp_task

srdp_task('AHS_TYP_1', 'kerzenhoehe-vorzeichen', 'ms_lf07c', 'Kerzenhöhe', 9, 1, 2,
          ['lineare-funktion'], r'''
parameters:
  ...
subtasks:
  - id: a
    ...
''', area='fa', teil='a', mark=('Funktionen/Lineare-Funktion', 7, 'Kerzenhöhe'))
```

Ist die SRDP-Nummer in der Sammlung nicht angegeben, bekommt die Aufgabe einen internen Verweis
`ms_<Kürzel><Seite><Buchstabe>` als Tag (`srdp-ms_lf07c`). Die Namensnennung nennt dann Titel und
Teilaufgabe.
