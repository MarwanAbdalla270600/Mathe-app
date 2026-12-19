# Lernanalyse und Coaching

## Datenfluss

```
Practice ──practice.answer_recorded──┐
Assessment ─assessment.simulation_graded / self_assessed─┤→ platform.outbox → Dispatcher → Analytics-Projektor
                                                          └→ (Schritt 8: Engagement)
```

Der Projektor (`modules/analytics/infrastructure/analytics-projector.ts`) leitet daraus ab:

| Tabelle                        | Inhalt                                                      |
| ------------------------------ | ----------------------------------------------------------- |
| `analytics.competence_mastery` | θ, Belege, Versuche, FSRS-Karte und Fälligkeit je Kompetenz |
| `analytics.subtask_difficulty` | kalibrierte Schwierigkeit β je Teilaufgabe                  |
| `analytics.daily_activity`     | Antworten, Richtige, Punkte und Zeit je Tag (Europe/Vienna) |
| `analytics.simulation_results` | Punkteanteil und Note je Simulation                         |

Alle Werte sind **abgeleitet**: Weil Antworten append-only gespeichert werden, lassen sie sich jederzeit neu berechnen (z. B. nach einer Änderung der Modellparameter in `MASTERY_CONFIG`).

## Modell (ADR-0008)

- Beherrschung: Elo-/Rasch-Update. Jeder Hinweis zieht 25 % vom Ergebnis ab, Simulationen zählen 1,5-fach.
- Bereitschaft: Beherrschung × Abdeckung, jeder Inhaltsbereich gleich gewichtet. Simulationen der letzten 30 Tage fließen zu 30 % ein. Die UI zeigt immer die Begründung.
- Wiederholung: FSRS (`ts-fsrs`) **pro Kompetenz**, ohne Kurzzeit-Lernschritte. Der Modus „Fällige Wiederholungen“ zieht frische Aufgaben zu fälligen Kompetenzen.

## Coaching

- **Empfehlungen** sind regelbasiert und erklärbar: fällige Wiederholungen, Schwächen, nächste Kompetenz mit erfüllten Voraussetzungen (führt zur Lernseite mit Theorie) und eine Simulation, wenn die letzte länger als 14 Tage zurückliegt.
- **Lernpfad** (ADR-0022): Stufe je Grundkompetenz (verstehen → grundlagen → matura → anwenden → sicher) und der nächste Schritt nach der Strategie „erst Breite, dann Tiefe“ (`GET /api/v1/coaching/path`). Übungen lassen sich mit `level` (`basis`, `matura`, `anwenden`) starten.
- **Lernplan:** Offene Kompetenzen werden bis zum Maturatermin aus dem Profil auf Wochen verteilt (40 Minuten pro Kompetenz, Bereiche abwechselnd). Die letzten zwei Wochen sind für Simulationen reserviert. Fehlende Profilangaben werden als Annahme ausgewiesen.
- **KI-Tutor** (`TutorPort`): **standardmäßig aus**. Aktivieren mit `AI_TUTOR_ENABLED=true` und `ANTHROPIC_API_KEY`. Übertragen werden nur Aufgabentext, Hinweise und die Frage, keine personenbezogenen Daten. Der Tutor gibt Denkanstöße statt Lösungen. Vor der Aktivierung für Minderjährige ist eine Datenschutz-Folgenabschätzung nötig (Auftragsverarbeitung, Drittlandtransfer).
