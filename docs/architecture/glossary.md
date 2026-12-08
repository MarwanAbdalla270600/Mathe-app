# Ubiquitous Language – Glossar

**Regel:** Code, Datenbank und API sprechen Englisch, die Oberfläche spricht Deutsch (Österreich, `de-AT`).
Jeder Begriff hat **genau einen** englischen Namen im Code. Neue Begriffe kommen zuerst hierher und erst dann in den Code.

## Schule & Curriculum

| UI (de-AT)                       | Code (en)                                           | Bedeutung                                                             |
| -------------------------------- | --------------------------------------------------- | --------------------------------------------------------------------- |
| Schultyp                         | `SchoolType`                                        | AHS, HTL, HAK, HUM (z. B. HLW), BAfEP                                 |
| Schulstufe                       | `SchoolGrade`                                       | 5.–13. Schulstufe (österreichische Zählung, nicht „Klasse“)           |
| Klasse                           | `Class` (Classroom-Context) / `classLabel`          | Konkrete Schulklasse, z. B. „7B“                                      |
| Sekundarstufe I / Unterstufe     | `LowerSecondary`                                    | 5.–8. Schulstufe                                                      |
| Lehrplan                         | `Curriculum`                                        | Struktur Schultyp → Schulstufe → Inhaltsbereich → Kapitel → Kompetenz |
| Inhaltsbereich                   | `ContentArea`                                       | AHS: AG, FA, AN, WS                                                   |
| Algebra und Geometrie            | `AG`                                                |                                                                       |
| Funktionale Abhängigkeiten       | `FA`                                                |                                                                       |
| Analysis                         | `AN`                                                |                                                                       |
| Wahrscheinlichkeit und Statistik | `WS`                                                |                                                                       |
| Kapitel                          | `Chapter`                                           | Didaktische Gruppierung innerhalb eines Inhaltsbereichs               |
| Grundkompetenz                   | `Competence` (mit `CompetenceCode`, z. B. `AG 2.1`) | Kleinste prüfbare Einheit des AHS-Katalogs                            |
| Grundkompetenzkatalog            | `CompetenceCatalog`                                 | Versionierte Liste aller Grundkompetenzen                             |
| Cluster (BHS Teil B)             | `BhsCluster`                                        | Schultypspezifischer Teil der Angewandten Mathematik                  |
| Kompetenzbereich (BHS)           | `Competence` (gleiches Konzept, anderer Katalog)    |                                                                       |

## Matura & Prüfung

| UI (de-AT)                              | Code (en)                                  | Bedeutung                                                       |
| --------------------------------------- | ------------------------------------------ | --------------------------------------------------------------- |
| Matura / Reifeprüfung                   | `Matura`                                   | AHS-Abschlussprüfung                                            |
| Reife- und Diplomprüfung                | `Matura` (BHS-Variante)                    | BHS-Abschlussprüfung                                            |
| SRDP                                    | `Srdp`                                     | Standardisierte Reife- und Diplomprüfung                        |
| Klausur                                 | `Exam`                                     | Schriftliche Prüfung (Original)                                 |
| Prüfungssimulation                      | `ExamSimulation`                           | Nachbildung einer Klausur in der App                            |
| Kurz-Simulation                         | `MiniExam`                                 | Zeitlich verkürzte Simulation, z. B. 30 min, ein Inhaltsbereich |
| Prüfungsvorlage                         | `ExamBlueprint`                            | Aufbau einer Simulation (Teile, Zeit, Aufgabenauswahl-Regeln)   |
| Teil 1 / Teil 2 (AHS)                   | `ExamPart` (`PART_1`, `PART_2`)            |                                                                 |
| Teil A / Teil B (BHS)                   | `ExamPart` (`PART_A`, `PART_B`)            |                                                                 |
| Haupttermin, Herbsttermin, Wintertermin | `ExamSession` (`MAIN`, `AUTUMN`, `WINTER`) |                                                                 |
| Maturatermin                            | `MaturaDate`                               | Vom/von der Schüler:in geplanter Prüfungstag                    |
| Note                                    | `Grade` (`AustrianGrade` 1–5)              | 1 Sehr gut … 5 Nicht genügend                                   |
| Notenschlüssel                          | `GradingScheme`                            | Abbildung Punkte → Note, versioniert pro Prüfungsjahr           |
| Kompensationsprüfung                    | `CompensationExam`                         | Mündliche Prüfung nach negativer Klausur                        |
| Nachprüfung                             | `ResitExam`                                | Wiederholungsprüfung                                            |
| Hilfsmittel                             | `Aid`                                      | Formelsammlung, GeoGebra, TI-Nspire, Tabellenkalkulation        |
| Technologieeinsatz                      | `TechnologyUse`                            | `none` / `allowed` / `required`                                 |

## Inhalte & Aufgaben

| UI (de-AT)                                        | Code (en)                                    | Bedeutung                                                                       |
| ------------------------------------------------- | -------------------------------------------- | ------------------------------------------------------------------------------- |
| Aufgabe                                           | `Task`                                       | Versionierte Einheit mit ≥ 1 Teilaufgabe                                        |
| Teilaufgabe                                       | `Subtask`                                    | Einzeln bewertbarer Teil, z. B. „a1“                                            |
| Aufgabenformat                                    | `TaskFormat`                                 | `AHS_TYP_1`, `AHS_TYP_2`, `BHS_TEIL_A`, `BHS_TEIL_B`, `SEK1`                    |
| Typ-1-Aufgabe                                     | `AHS_TYP_1`                                  | Grundkompetenz-Aufgabe                                                          |
| Typ-2-Aufgabe                                     | `AHS_TYP_2`                                  | Mehrteilige Kontextaufgabe                                                      |
| Antwortformat                                     | `ResponseKind`                               | `multiple_choice`, `gap_fill`, `matching`, `math_input`, `open`, `construction` |
| „2 aus 5“, „1 aus 6“                              | `multiple_choice` mit `select`               |                                                                                 |
| Lückentext / Satzergänzung                        | `gap_fill`                                   |                                                                                 |
| Zuordnung                                         | `matching`                                   |                                                                                 |
| Konstruktion                                      | `construction`                               | Graph zeichnen/verschieben                                                      |
| Lösung                                            | `solution`                                   | Kurzlösung                                                                      |
| Lösungsweg                                        | `solution` (Markdown, schrittweise)          |                                                                                 |
| Bewertungsschlüssel                               | `scoring`                                    | Wann gibt es wie viele Punkte                                                   |
| Typischer Fehler                                  | `TypicalMistake`                             | Fehlermuster + gezielter Hinweis                                                |
| Hinweis                                           | `Hint`                                       | Gestufte Hilfe (Hinweis 1 → 2 → Lösungsweg)                                     |
| Lerneinheit                                       | `Lesson`                                     | Erklärung + Beispiele + Übungen zu einer Kompetenz                              |
| Formelsammlung                                    | `FormulaSheet`                               |                                                                                 |
| Redaktion                                         | `Editorial`                                  |                                                                                 |
| Entwurf / Review / Veröffentlicht / Zurückgezogen | `draft` / `review` / `published` / `retired` | Redaktions-Workflow                                                             |
| Quelle, Lizenz, Urheberangabe                     | `source`, `license`, `attribution`           | Pflichtfelder jeder Aufgabe                                                     |

## Üben, Lernen & Analyse

| UI (de-AT)               | Code (en)                    | Bedeutung                                                          |
| ------------------------ | ---------------------------- | ------------------------------------------------------------------ |
| Übung / Übungssitzung    | `PracticeSession`            | Folge von Aufgaben im Lernmodus                                    |
| Antwort                  | `Answer`                     | Eine abgegebene Antwort auf eine Teilaufgabe                       |
| Versuch                  | `Attempt`                    | Bearbeitung einer Aufgabe (Übung oder Prüfung)                     |
| Auswertung               | `Evaluation`                 | Ergebnis der automatischen Prüfung einer Antwort                   |
| Gleichwertigkeitsprüfung | `EquivalenceCheck`           | Mathematischer Vergleich statt Textvergleich                       |
| Kompetenzstand           | `Mastery`                    | Geschätzte Beherrschung einer Kompetenz (0–1)                      |
| Kompetenzmodell          | `MasteryModel`               | Rechenverfahren für `Mastery` (siehe ADR-0008)                     |
| Stärken / Schwächen      | `Strengths` / `Weaknesses`   |                                                                    |
| Matura-Bereitschaft      | `MaturaReadiness`            | Prognose gesamt und pro Inhaltsbereich                             |
| Wiederholung             | `Review` (Spaced Repetition) | Nicht verwechseln mit Redaktions-Review → im Code `RepetitionCard` |
| Wiederholungsplan        | `RepetitionSchedule`         | FSRS-Planung pro Kompetenz                                         |
| Empfehlung               | `Recommendation`             | „Übe als Nächstes …“                                               |
| Lernpfad                 | `LearningPath`               | Geordnete Abfolge von Kompetenzen                                  |
| Lernplan                 | `StudyPlan`                  | Wochenplan bis zum Maturatermin                                    |
| KI-Tutor                 | `Tutor`                      | Optional, gibt Hinweise statt Lösungen                             |

## Motivation & Klasse

| UI (de-AT)              | Code (en)    | Bedeutung                                                 |
| ----------------------- | ------------ | --------------------------------------------------------- |
| Lernserie / Streak      | `Streak`     | Aufeinanderfolgende Lerntage                              |
| Tagesziel               | `DailyGoal`  |                                                           |
| Abzeichen               | `Badge`      |                                                           |
| Meilenstein             | `Milestone`  |                                                           |
| Erinnerung              | `Reminder`   | Web Push / E-Mail                                         |
| Lehrkraft               | `Teacher`    | Rolle `teacher`                                           |
| Schüler:in              | `Student`    | Rolle `student`                                           |
| Erziehungsberechtigte:r | `Guardian`   | Rolle `guardian`, Eltern-Ansicht                          |
| Redakteur:in            | `Editor`     | Rolle `editor`                                            |
| Zuweisung               | `Assignment` | Von Lehrkraft zugewiesene Übung/Simulation                |
| Einwilligung            | `Consent`    | DSGVO-Einwilligung inkl. Elternzustimmung bei < 14 Jahren |

## Bewusst vermiedene Begriffe

- **„Level“, „XP“** – wirkt verspielt; wir sprechen von Kompetenzstand und Fortschritt.
- **„Test“** in der UI – mehrdeutig (Schularbeit, Test, Klausur). Wir sagen _Übung_, _Simulation_, _Klausur_.
- **„Klasse“ für Schulstufe** – „7. Klasse AHS“ ist die 11. Schulstufe. Im Code immer `SchoolGrade`; die UI zeigt beides („7. Klasse · 11. Schulstufe“).
