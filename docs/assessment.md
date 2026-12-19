# Prüfungssimulation und Notenschlüssel

## Ablauf

1. Lernende wählen einen **Bauplan** (`packages/content/exams/blueprints/*.yaml`). Der Server zieht passende veröffentlichte Aufgaben – bei Typ 1 reihum aus den Inhaltsbereichen – und setzt die **Deadline nach Serverzeit**.
2. Antworten werden alle paar Sekunden gespeichert (`PUT …/answers`, optimistisches Sperren über `revision`). Wer auf einem anderen Gerät weitermacht, übernimmt den Serverstand.
3. Abgabe ist bis 60 Sekunden nach der Deadline möglich (Kulanz für Netzverzögerungen). Danach wird beim nächsten Abruf automatisch mit dem letzten gespeicherten Stand bewertet (`expired`).
4. Die Bewertung folgt der SRDP-Logik: geschlossene Formate nur ganz oder gar nicht. Offene Antworten schätzen Lernende nach der Abgabe anhand der Musterantwort selbst ein; bis dahin ist die Note **vorläufig**.
5. Das Ergebnis enthält die Note mit Begründung, Punkte pro Teil und Inhaltsbereich, den Vergleich mit dem letzten Versuch desselben Bauplans, den Hinweis auf die Kompensationsprüfung bei „Nicht genügend“ und den Lösungsweg zu jeder Aufgabe.
6. Events `assessment.simulation_graded` und `assessment.self_assessed` fließen in das Kompetenzmodell ein (Gewicht 1,5, ADR-0008).

## Eigene Klausur

Baupläne mit `custom: true` (`ahs-eigene`, `bhs-eigene`) erscheinen als Bereich „Eigene Klausur“.
Lernende kreuzen Themen an und wählen die Anzahl der Aufgaben je Teil (höchstens `maxCount`).

- **Themen:** ganze Inhaltsbereiche (`AG`, `A2`) oder einzelne Grundkompetenzen (`FA 1.4`).
  Eine Aufgabe passt, wenn eine ihrer Kompetenzen passt (`matchesTopic`). Bei Teil B zählt
  zusätzlich der eigene Cluster.
- Gibt es weniger passende Aufgaben als gewünscht, nehmen wir alle passenden.
- **Dauer:** Summe aus `minutesPerTask` je Aufgabe, auf 5 Minuten aufgerundet. Das sind 5 min je
  Typ-1-Aufgabe, 25 min je Typ-2-Aufgabe, 9 min je Teil-A-Aufgabe und 20 min je Teil-B-Aufgabe.
- Den tatsächlich gewählten Bauplan speichern wir an der Simulation (`custom_blueprint`).
  Bewertung und Neubewertung bleiben so reproduzierbar. Es gibt keinen Vergleich mit der letzten
  Simulation, weil sich die Themen unterscheiden.

## Notenschlüssel (ADR-0014)

Die mitgelieferten Schlüssel (`exams/grading/*-demo.yaml`) sind **Annahmen** (`official: false`). Die Oberfläche kennzeichnet sie ausdrücklich als nicht offiziell.

### Checkliste vor jedem Schuljahr

- [ ] Offizielle Beurteilungsunterlagen des Prüfungsjahres von <https://www.matura.gv.at> beschaffen
- [ ] Grenzen als Anteile (`minShare`) und gegebenenfalls `passRule` (Mindestanteil in Teil 1, Anrechnung aus Teil 2) übertragen
- [ ] Neue Datei mit neuer `id` anlegen (alte Ergebnisse bleiben mit dem alten Schlüssel reproduzierbar), `official: true`, Quelle eintragen
- [ ] Baupläne auf den neuen Schlüssel umstellen, `pnpm content:validate` und `pnpm db:seed` ausführen
- [ ] Vier-Augen-Prüfung durch eine Mathematik-Lehrkraft
