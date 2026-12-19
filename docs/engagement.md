# Engagement und Klassen (Schritt 8)

## Engagement

| Element      | Regel                                                                                                                                                       |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Serie        | Aufeinanderfolgende Tage (Europe/Vienna) mit mindestens einer beantworteten Teilaufgabe. „Heute noch offen“ unterbricht die Serie nicht (`computeStreak`).  |
| Tagesziel    | Frei wählbar 1–100 Teilaufgaben (Profil), Standard 5.                                                                                                       |
| Abzeichen    | Definiert in `packages/domain/src/engagement/badges.ts`, belohnen Dranbleiben und Breite, nicht nur Ergebnisse.                                             |
| Erinnerungen | Nur mit Opt-in (`settings.emailReminders`), höchstens eine pro Tag, 18–22 Uhr Wien, nur wenn die Serie gestern aktiv war und heute noch nichts geübt wurde. |

Abzeichen werden vom Outbox-Konsumenten `engagement` nach `practice.answer_recorded`,
`practice.session_completed` und `assessment.simulation_graded` geprüft. Er läuft nach dem
Analytics-Projektor und liest dessen Daten. Zusätzlich holt `GET /api/v1/engagement` die Prüfung
idempotent nach. So bekommen auch Lernstände, die vor Einführung der Abzeichen entstanden sind,
ihre Abzeichen.

Bewusst **nicht** umgesetzt (Minderjährige, ADR-0015): Ranglisten, Vergleiche mit anderen,
Verlustangst-Mechaniken („Serie verloren!“), Push-Benachrichtigungen ohne Opt-in.

## Klassen

- Eine Lehrkraft legt Klassen an. Schüler:innen treten mit einem 6-stelligen Code bei (ohne
  verwechselbare Zeichen, Groß- und Kleinschreibung egal). Ein neuer Code macht den alten
  ungültig, archivierte Klassen nehmen niemanden mehr auf.
- **Sichtbarkeit für Lehrkräfte:** Name, letzter aktiver Tag, Anzahl der Antworten der letzten
  7 Tage, erledigte Aufträge. Keine einzelnen Antworten und keine individuellen
  Kompetenzwerte.
- **Klassendurchschnitt pro Kompetenz** erst ab `MIN_GROUP_SIZE = 5` beitragenden Personen
  (k-Anonymität, `aggregateIfAnonymous`).
- **Aufträge:** Kompetenzen (höchstens 10), Anzahl der Aufgaben, optionales Fälligkeitsdatum. Die
  Schüler:in startet eine Übung im Modus `assignment`. Der Abschluss (`practice.session_completed`
  mit `assignmentId`, mindestens eine Antwort) wird vom Konsumenten `classroom` einmalig
  verbucht.

## Redaktion

`/redaktion` (Recht `content:review`): alle Aufgaben in allen Status mit Herkunft und Lizenz,
Anzahl der Antworten und einer geschätzten Lösungsquote aus der kalibrierten Schwierigkeit β.
Die Detailansicht zeigt Lösung, Bewertungsschlüssel und typische Fehler. Freigegeben wird
weiterhin per Pull Request im Content-Repository (ADR-0007): `status: published` und
`reviewers` eintragen.
