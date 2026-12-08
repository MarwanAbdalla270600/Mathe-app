# Context Map

```mermaid
flowchart LR
  subgraph Generic
    IAM[Identity & Access]
  end
  subgraph Supporting
    CUR[Curriculum]
    CON[Content]
    CLS[Classroom]
    ENG[Engagement]
  end
  subgraph Core
    PRA[Practice]
    ASM[Assessment]
    LA[Learning Analytics]
    COA[Coaching]
  end

  CUR -- "PL: Kompetenz-Codes" --> CON
  CUR -- PL --> LA
  CUR -- PL --> COA
  CUR -- PL --> ASM

  CON -- "OHS: Task-Query (published versions)" --> PRA
  CON -- OHS --> ASM

  PRA -- "Event: AnswerEvaluated" --> LA
  ASM -- "Event: ExamSimulationGraded" --> LA
  PRA -- "Event: AnswerEvaluated" --> ENG
  PRA -- "Event: AnswerEvaluated (Statistik)" --> CON

  LA -- "CS: Mastery-/Readiness-Query" --> COA
  LA -- "CS: aggregierte Mastery" --> CLS
  COA -- "Event: StudyPlanCreated" --> ENG

  CLS -- "Event: AssignmentCreated" --> PRA
  CLS -- "Event: AssignmentCreated" --> ASM

  IAM -- "Event: AccountRegistered / ProfileUpdated / AccountDeletionRequested" --> LA
  IAM -- Events --> ENG
  IAM -- Events --> CLS
  IAM -- Events --> COA

  COA -. "ACL: TutorProvider-Port" .-> EXT[(Externer KI-Anbieter, optional)]
  IAM -. "ACL: OAuth" .-> OAUTH[(Google / Microsoft 365)]
  ENG -. "ACL: Mailer / Web Push" .-> MAIL[(SMTP / Push-Dienst)]
```

**Legende:** PL = Published Language · OHS = Open Host Service · CS = Customer/Supplier · ACL = Anti-Corruption Layer.
Durchgezogene Pfeile zeigen in Richtung des Datenflusses (Upstream → Downstream).

## Beziehungen im Detail

| Upstream → Downstream                     | Muster                | Schnittstelle                                                              | Anmerkung                                                                                        |
| ----------------------------------------- | --------------------- | -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| Curriculum → alle                         | Published Language    | `CompetenceCode` (`AG 2.1`), `SchoolType`, `SchoolGrade` aus `@mmp/domain` | Stabile, versionierte Codes; Katalogwechsel erzeugen ein Mapping alt → neu                       |
| Content → Practice, Assessment            | Open Host Service     | `content.getPublishedTask(taskVersionId)`, `content.findTasks(criteria)`   | Nur veröffentlichte, unveränderliche Versionen; Versuche referenzieren immer die `taskVersionId` |
| Practice → Analytics, Engagement, Content | Domain Events         | `AnswerEvaluated`                                                          | Analytics aktualisiert Mastery, Engagement die Streak, Content die Aufgabenstatistik             |
| Assessment → Analytics                    | Domain Events         | `ExamSimulationGraded`                                                     | Prüfungsergebnisse werden stärker gewichtet (Prüfungsbedingungen)                                |
| Analytics → Coaching                      | Customer/Supplier     | `analytics.getLearnerSnapshot(userId)`                                     | Coaching ist Kunde und formuliert seine Bedürfnisse                                              |
| Analytics → Classroom                     | Customer/Supplier     | `analytics.getAggregatedMastery(userIds)`                                  | Gibt nur Aggregate mit Mindestgruppengröße zurück (k-Anonymität, k ≥ 5)                          |
| Classroom → Practice, Assessment          | Domain Events         | `AssignmentCreated`                                                        | Zuweisung erscheint bei Schüler:innen als Aufgabe                                                |
| Identity → alle                           | Domain Events         | `AccountRegistered`, `ProfileUpdated`, `AccountDeletionRequested`          | Löschung wird von jedem Context selbst durchgeführt und bestätigt                                |
| Coaching → KI-Anbieter                    | Anti-Corruption Layer | Port `TutorProvider`                                                       | Anbieter austauschbar, per `AI_TUTOR_ENABLED` abschaltbar                                        |

## Kontoübergreifende Löschung (DSGVO Art. 17)

```mermaid
sequenceDiagram
  participant U as Schüler:in
  participant IAM as Identity
  participant Q as Outbox / pg-boss
  participant C as jeder andere Context
  U->>IAM: Konto löschen
  IAM->>IAM: Konto sperren, Sessions beenden
  IAM->>Q: AccountDeletionRequested(userId)
  Q->>C: zustellen
  C->>C: eigene Daten löschen bzw. anonymisieren
  C->>Q: DeletionCompleted(context, userId)
  Q->>IAM: alle Contexts bestätigt
  IAM->>IAM: Konto endgültig löschen, Protokolleintrag ohne Personenbezug
```
