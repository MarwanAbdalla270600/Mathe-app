# ADR-0022: Lernpfad – erst verstehen, dann üben, erst Breite, dann Tiefe

- **Status:** Angenommen
- **Datum:** 2026-12-19

## Kontext

Bisher setzte die Plattform voraus, dass man ein Thema schon kann. Es gab Matura-Aufgaben,
Wiederholungen und Simulationen. Wer bei einer Grundkompetenz ganz von vorn beginnt, bekam aber
sofort Aufgaben auf Prüfungsniveau. Gewünscht ist ein Weg, der auch ohne Vorwissen funktioniert:
erst Theorie und leichte Beispiele, dann Matura-Aufgaben, dann Textaufgaben. Und er soll so
priorisieren, dass am Ende die bestmögliche Note herauskommt.

Für die Note gilt bei der Zentralmatura (vereinfacht): Die Grundkompetenz-Aufgaben (AHS Typ 1,
BHS Teil A) entscheiden über das Bestehen. Die Textaufgaben (AHS Typ 2, BHS Teil B) bringen die
Punkte für Befriedigend bis Sehr gut.

## Entscheidung

### Stufen je Grundkompetenz

Die Stufe folgt aus der geschätzten Beherrschung (`mastery`, 0–1) und der Zahl der Antworten
(`learningStage` in `packages/domain/src/analytics/learning-path.ts`):

| Stufe        | Bedingung                                            | Was als Nächstes kommt                            |
| ------------ | ---------------------------------------------------- | ------------------------------------------------- |
| `verstehen`  | noch nie geübt                                       | Theorie und Musterbeispiel, dann leichte Aufgaben |
| `grundlagen` | Beherrschung < 0,5                                   | leichte Aufgaben (Niveau `basis`)                 |
| `matura`     | 0,5 bis < 0,75                                       | Aufgaben auf Matura-Niveau (`matura`)             |
| `anwenden`   | ab 0,75, aber unter 0,9 oder weniger als 3 Antworten | Textaufgaben (`anwenden`)                         |
| `sicher`     | ≥ 0,9 und mindestens 3 Antworten                     | nur noch Wiederholungen                           |

Ab `anwenden` gilt eine Kompetenz als „auf Matura-Niveau“ (`isPassLevel`).

### Niveau einer Aufgabe

Das Niveau wird abgeleitet, nicht gepflegt (`levelOfTask`): Typ-2- und Teil-B-Aufgaben sind
`anwenden`. Sonst ist Schwierigkeit 1–2 `basis` und 3–5 `matura`. Eine Übung kann mit `level`
gestartet werden. Gibt es für eine Kompetenz keine leichte Aufgabe, nimmt `basis` die leichtesten
vorhandenen, damit der Einstieg nie ins Leere läuft.

### Strategie „erst Breite, dann Tiefe“

`buildLearningPath` (Endpunkt `GET /api/v1/coaching/path`):

1. **Phase „breite“:** Zuerst kommt jede Grundkompetenz auf Matura-Niveau, denn das sichert die
   positive Note. Begonnene Kompetenzen kommen vor neuen, damit nichts halb liegen bleibt. Die
   Reihenfolge folgt dem Lehrplan, Voraussetzungen zuerst (stabile topologische Sortierung).
2. **Phase „tiefe“:** Ab 80 % der Kompetenzen auf Matura-Niveau stehen Textaufgaben im
   Vordergrund. Die Wiederholungen der Spaced Repetition laufen in beiden Phasen weiter.
3. Eine Kompetenz ist **gesperrt** (nur als Hinweis), solange eine geübte Voraussetzung unter
   Matura-Niveau liegt. Man darf trotzdem anfangen, der Pfad schlägt sie aber nicht vor.

### Lernmodule

Zu jedem Kapitel (z. B. „AG 2“) gibt es ein eigenes Lernmodul in
`packages/content/theory/{ahs,bhs}/*.yaml` mit Einführung, Abschnitten je Grundkompetenz, einem
„Merke“-Satz, Musterbeispielen mit Lösungsschritten und typischen Fehlern. Alle sind eigene
Texte (CC BY-SA 4.0). `theory.test.ts` prüft, dass alle Grundkompetenzen abgedeckt sind, dass
die Verweise stimmen und dass jede Formel mit KaTeX rendert.

### Oberfläche

- **Lernseite einer Kompetenz** (`/lernen/kompetenz/:code`): zeigt die vier Schritte mit dem
  aktuellen hervorgehoben, je Schritt einen Button, der die Übung auf dem passenden Niveau
  startet, und darunter die Theorie zu genau dieser Kompetenz. Das ganze Kapitel lässt sich
  aufklappen.
- **Lehrplan** (`/lernen`): zeigt die Stufe je Kompetenz und einen Link „Lernen“.
- **Übersicht:** Die Karte „Dein nächster Schritt“ zeigt die Kompetenz, die Stufe und eine
  Begründung, dazu den Anteil auf Matura-Niveau und die Phase. Empfehlungen für neue
  Kompetenzen führen zur Lernseite statt direkt zum Üben.

## Konsequenzen

- Die Schwellen sind Annahmen (siehe ADR-0018) und sollten mit echten Nutzungsdaten geprüft
  werden. Ein Kandidat dafür ist die Lösungsquote von Simulationen je Stufe.
- Die Lernmodule brauchen noch ein didaktisches Review durch eine Lehrkraft.
- Für die Note zählen auch Kompetenzen, die nie geübt wurden. Die Breite-Phase sorgt dafür, dass
  sie früh drankommen und nicht erst kurz vor der Matura auffallen.
