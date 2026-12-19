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
6. In `srdp-inventory.json` den Status auf `übernommen` setzen und die Aufgaben-ID eintragen.

## Bestandsliste

`srdp-inventory.json` listet die Aufgaben aus den Übungssammlungen, die als Vorlage dienen. Das
sind thematisch geordnete Zusammenstellungen von Aufgaben aus dem Aufgabenpool. Erfasst sind
Sammlung, Seite, Schwierigkeitsstufe der Sammlung (T, ★ bis ★★★), Titel, SRDP-Nummer (falls
angegeben) und Status (`offen`, `übernommen`, `zurückgestellt` mit Grund).

Die Liste wurde aus den Inhaltsverzeichnissen erzeugt und ist noch unvollständig: Bei einigen
Sammlungen (Trigonometrie, Statistik, bedingte Wahrscheinlichkeit) ließ sich das
Inhaltsverzeichnis nicht automatisch lesen. Die Aufgaben selbst liegen in den Sammlungen nur als
Bild vor und müssen einzeln gelesen werden.
