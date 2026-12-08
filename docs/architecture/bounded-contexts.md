# Bounded Contexts

Die Anwendung ist ein **modularer Monolith** (ADR-0003): ein Deployment, aber klar getrennte
Bounded Contexts. Jeder Context hat

- seine **Domänenlogik** in `packages/domain/src/<context>/` (framework-frei, auch im Browser nutzbar),
- seine **Application-, Infrastructure- und Interface-Schicht** in `apps/api/src/modules/<context>/`,
- ein **eigenes Postgres-Schema** (`identity`, `curriculum`, …) in `packages/db` (ADR-0005).

```
apps/api/src/modules/<context>/
  application/      Use Cases (Commands/Queries), Ports (Interfaces für Repos & Dienste)
  infrastructure/   Adapter: Drizzle-Repositories, Mailer, KI-Provider …
  interface/        Hono-Routen (OpenAPI), Mapping DTO ↔ Use Case
  index.ts          Öffentliche API des Moduls (nur das darf von außen importiert werden)
```

## Kern-, Unterstützungs- und generische Domänen

| Typ                        | Contexts                                           | Warum                                                                            |
| -------------------------- | -------------------------------------------------- | -------------------------------------------------------------------------------- |
| **Kern** (Differenzierung) | Practice, Assessment, Learning Analytics, Coaching | Hier entsteht der Mehrwert: SRDP-nahes Üben, präzise Diagnose, gezielte Tipps    |
| **Unterstützend**          | Curriculum, Content, Classroom, Engagement         | Notwendig und fachlich spezifisch, aber kein Alleinstellungsmerkmal              |
| **Generisch**              | Identity & Access                                  | Standardlösung (Better Auth, ADR-0006) plus österreichische DSGVO-Besonderheiten |

## Übersicht

### Identity & Access (`identity`)

- **Verantwortung:** Konten, Anmeldung, Sessions, Rollen (RBAC), Profil, Einwilligungen, Elternzustimmung, Datenexport, Kontolöschung.
- **Aggregate:** `Account` (inkl. Credentials, verknüpfte Logins), `Profile` (Schultyp, Schulstufe, BHS-Cluster, Maturatermin, Einstellungen), `ConsentRecord`.
- **Events:** `AccountRegistered`, `EmailVerified`, `ProfileUpdated`, `ConsentGranted`, `ConsentRevoked`, `AccountDeletionRequested`, `GuestAccountMerged`.
- **Invarianten:** Unter 14 Jahren keine Datenverarbeitung über den Minimalumfang hinaus ohne bestätigte Elternzustimmung (§ 4 Abs. 4 DSG). Rollen werden nie aus dem Client übernommen.

### Curriculum (`curriculum`)

- **Verantwortung:** Struktur des Lernstoffs: Schultyp → Schulstufe → Inhaltsbereich → Kapitel → Grundkompetenz; BHS-Teil-A-Kompetenzen und Teil-B-Cluster; Unterstufen-Grundlagen und Voraussetzungs-Beziehungen zwischen Kompetenzen.
- **Aggregate:** `CompetenceCatalog` (versioniert; enthält `ContentArea`, `Chapter`, `Competence`), `PrerequisiteGraph`.
- **Events:** `CompetenceCatalogPublished`.
- **Charakter:** Weitgehend Referenzdaten, wird selten geändert und von fast allen anderen Contexts gelesen → **Published Language** (Kompetenz-Codes wie `AG 2.1`).

### Content (`content`)

- **Verantwortung:** Aufgaben, Lerneinheiten, Formelsammlung; Versionierung, Redaktions-Workflow (Entwurf → Review → veröffentlicht → zurückgezogen), Quellen und Lizenzen, Qualitätsstatistik (Lösungsquote, Trennschärfe).
- **Aggregate:** `Task` (mit `Subtask`s, unveränderlich je `TaskVersion`), `Lesson`, `FormulaSheet`.
- **Events:** `TaskPublished`, `TaskRetired`, `TaskStatisticsUpdated`.
- **Invarianten:** Eine veröffentlichte Version wird nie verändert, nur durch eine neue Version ersetzt. Jede Aufgabe hat `source`, `license`, `attribution`. Veröffentlichen erfordert mindestens ein Review (Vier-Augen-Prinzip).

### Practice (`practice`)

- **Verantwortung:** Übungssitzungen, Antworten, gestufte Hinweise, Auswertung einzelner Teilaufgaben inkl. Gleichwertigkeitsprüfung und Erkennung typischer Fehler; Offline-Synchronisation von Antworten.
- **Aggregate:** `PracticeSession` (mit `Attempt`s und `Answer`s).
- **Domänendienste:** `AnswerEvaluator` (pro `ResponseKind`), `EquivalenceChecker` (Port, Adapter: Compute Engine – ADR-0009), `MistakeDetector`.
- **Events:** `AnswerSubmitted`, `AnswerEvaluated` (mit Kompetenz-Codes, Punkten, Hinweisnutzung), `PracticeSessionCompleted`.

### Assessment (`assessment`)

- **Verantwortung:** Prüfungssimulationen (voll und kurz), Zeitlimits, Aufgabenauswahl nach `ExamBlueprint`, Punktevergabe, Notenschlüssel, Hinweis auf Kompensationsprüfung, Vergleich mit früheren Versuchen, Fortsetzen unterbrochener Simulationen.
- **Aggregate:** `ExamBlueprint`, `ExamSimulation` (Zustandsautomat: `started → paused → resumed → submitted → graded` bzw. `expired`), `GradingScheme` (versioniert pro Prüfungsjahr).
- **Events:** `ExamSimulationStarted`, `ExamSimulationSubmitted`, `ExamSimulationGraded`.
- **Invarianten:** Die Zeit läuft serverseitig (Startzeit + Limit); der Client-Timer ist nur Anzeige. Nach Abgabe keine Änderungen mehr.

### Learning Analytics (`analytics`)

- **Verantwortung:** Kompetenzmodell (`Mastery` pro Schüler:in × Kompetenz), Stärken/Schwächen, Matura-Bereitschaft, Spaced-Repetition-Planung (FSRS), Lernzeit, Verläufe.
- **Aggregate:** `LearnerModel` (pro Schüler:in; enthält `CompetenceMastery`-Werte), `RepetitionSchedule`.
- **Events:** `MasteryUpdated`, `RepetitionDue`, `ReadinessRecalculated`.
- **Charakter:** Reiner Konsument von `AnswerEvaluated` und `ExamSimulationGraded`; ändert nie fremde Daten. Erklärbarkeit ist Pflicht (ADR-0008).

### Coaching (`coaching`)

- **Verantwortung:** Empfehlungen („Übe als Nächstes …“), Lernpfad, Lernplan-Generator bis zum Maturatermin, Erklärungen typischer Fehler, optionaler KI-Tutor (Port/Adapter, abschaltbar).
- **Aggregate:** `StudyPlan`, `LearningPath`; `Recommendation` ist ein berechnetes Read-Model.
- **Events:** `StudyPlanCreated`, `StudyPlanAdjusted`.
- **Ports:** `TutorProvider` (Adapter: `none` als Standard, später z. B. ein LLM-Anbieter mit EU-Datenverarbeitung).

### Engagement (`engagement`)

- **Verantwortung:** Streaks, Tagesziele, Abzeichen, Meilensteine, Erinnerungen (Web Push, E-Mail) inkl. Abmeldung.
- **Aggregate:** `EngagementProfile` (Streak, Tagesziel, verdiente Abzeichen), `ReminderSubscription`.
- **Events:** `StreakExtended`, `StreakBroken`, `BadgeEarned`, `ReminderSent`.
- **Invarianten:** Streaks rechnen in der Zeitzone `Europe/Vienna` bzw. der Profil-Zeitzone; keine Erinnerungen ohne Einwilligung; keine Erinnerungen in der Nacht (Ruhezeiten).

### Classroom (`classroom`)

- **Verantwortung:** Klassen anlegen, Beitritt per Code, Zuweisungen (Übungen, Simulationen) mit Fälligkeit, aggregierte Klassenauswertungen.
- **Aggregate:** `Classroom` (Lehrkräfte, Mitglieder), `Assignment`.
- **Events:** `StudentJoinedClassroom`, `AssignmentCreated`, `AssignmentCompleted`.
- **Datenschutz:** Lehrkräfte sehen standardmäßig **Aggregate** (z. B. Anteil der Klasse mit Schwäche in `FA 1.4`). Einzelergebnisse nur für zugewiesene Aufgaben und nur mit Wissen der Schüler:innen.

## Cross-Cutting

- **Shared Kernel** (`packages/domain/src/shared-kernel`): `Result`, `DomainError`, `DomainEvent`, `Brand`, sowie die Published Language des Curriculums (Schultyp, Schulstufe, Kompetenz-Codes, österreichische Noten).
- **Integration:** Domain Events werden in derselben Transaktion in eine Outbox-Tabelle geschrieben und per pg-boss zugestellt (ADR-0010). Synchrone Abfragen zwischen Contexts nur über die öffentliche `index.ts` eines Moduls (Query-Schnittstellen), nie über fremde Tabellen.
