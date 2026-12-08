# Domänenmodell

Aggregate sind fett umrandet gedacht: Änderungen laufen immer über die Aggregatwurzel,
Referenzen auf andere Aggregate nur per ID.

## Curriculum & Content

```mermaid
classDiagram
  class CompetenceCatalog {
    <<Aggregate>>
    +id
    +exam: MaturaExam
    +version: string
    +publishedAt
  }
  class ContentArea {
    +code: AG|FA|AN|WS|…
    +name
    +colorToken
  }
  class Chapter { +id +title +order }
  class Competence {
    +code: CompetenceCode
    +description
    +schoolGrades: SchoolGrade[]
    +prerequisites: CompetenceCode[]
  }
  CompetenceCatalog "1" *-- "*" ContentArea
  ContentArea "1" *-- "*" Chapter
  Chapter "1" *-- "*" Competence

  class Task {
    <<Aggregate>>
    +id: TaskId
    +status: draft|review|published|retired
    +currentVersion
  }
  class TaskVersion {
    <<immutable>>
    +version: int
    +format: TaskFormat
    +schoolTypes
    +schoolGrade
    +difficulty 1–5
    +estimatedMinutes
    +aids: Aid[]
    +technology
    +license: License
    +contentHash
  }
  class Subtask {
    +label
    +competences: CompetenceCode[]
    +prompt
    +response: Response
    +points
    +hints[0..3]
    +solution
    +scoring
    +typicalMistakes
  }
  class Response {
    <<union>>
    multiple_choice | gap_fill | matching | math_input | open | construction
  }
  Task "1" *-- "1..*" TaskVersion
  TaskVersion "1" *-- "1..*" Subtask
  Subtask --> Response
  Subtask ..> Competence : referenziert per Code
```

## Practice & Assessment

```mermaid
classDiagram
  class PracticeSession {
    <<Aggregate>>
    +id: UUIDv7
    +userId
    +mode: free|competence|review|assignment
    +startedAt
    +completedAt?
    +submitAnswer(subtask, raw) Evaluation
    +revealHint(subtask) Hint
  }
  class Attempt {
    +id
    +taskVersionId
    +startedAt
  }
  class Answer {
    <<immutable>>
    +id: UUIDv7 (Client-generiert)
    +subtaskId
    +raw: JSON
    +hintsUsed: 0–3
    +submittedAt (Client)
    +receivedAt (Server)
  }
  class Evaluation {
    <<Value Object>>
    +correct: bool
    +score: 0..points
    +detectedMistake?
    +feedback
  }
  PracticeSession "1" *-- "*" Attempt
  Attempt "1" *-- "*" Answer
  Answer --> Evaluation

  class ExamBlueprint {
    <<Aggregate>>
    +exam: MaturaExam
    +parts: ExamPartSpec[]
    +durationMinutes
    +selectionRules
  }
  class ExamSimulation {
    <<Aggregate>>
    +id
    +userId
    +blueprintId
    +state: started|paused|submitted|graded|expired
    +startedAt
    +deadline
    +taskVersionIds[]
    +submit()
    +grade(GradingScheme) ExamResult
  }
  class GradingScheme {
    <<Aggregate, versioniert>>
    +exam
    +validFrom (Prüfungsjahr)
    +rules
    +gradeFor(points) AustrianGrade
  }
  class ExamResult {
    <<Value Object>>
    +pointsByPart
    +pointsByCompetence
    +grade: AustrianGrade
    +compensationExamPossible
  }
  ExamSimulation --> ExamBlueprint
  ExamSimulation --> ExamResult
  ExamResult ..> GradingScheme
```

## Learning Analytics, Coaching, Engagement, Classroom

```mermaid
classDiagram
  class LearnerModel {
    <<Aggregate>>
    +userId
    +apply(AnswerEvaluated)
    +apply(ExamSimulationGraded)
    +readiness() MaturaReadiness
  }
  class CompetenceMastery {
    +competenceCode
    +rating (Elo-artig)
    +uncertainty
    +evidenceCount
    +probabilityCorrect() 0..1
    +lastPracticedAt
  }
  class RepetitionCard {
    +competenceCode
    +fsrsState
    +due
  }
  LearnerModel "1" *-- "*" CompetenceMastery
  LearnerModel "1" *-- "*" RepetitionCard

  class StudyPlan {
    <<Aggregate>>
    +userId
    +maturaDate
    +weeklyMinutes
    +weeks: StudyWeek[]
    +adjust(LearnerSnapshot)
  }
  class EngagementProfile {
    <<Aggregate>>
    +userId
    +streak
    +dailyGoalMinutes
    +badges
    +timezone = Europe/Vienna
  }
  class Classroom {
    <<Aggregate>>
    +id
    +name
    +schoolGrade
    +joinCode
    +teacherIds
    +studentIds
  }
  class Assignment {
    <<Aggregate>>
    +classroomId
    +target: tasks|competences|blueprint
    +dueAt
  }
  Classroom "1" o-- "*" Assignment
```

## Zentrale Domain Events

| Event                      | Producer   | Payload (Auszug)                                                                               | Consumer                         |
| -------------------------- | ---------- | ---------------------------------------------------------------------------------------------- | -------------------------------- |
| `AccountRegistered`        | Identity   | userId, birthYear?, schoolType?                                                                | Engagement, Analytics            |
| `ProfileUpdated`           | Identity   | userId, schoolType, schoolGrade, maturaDate                                                    | Coaching, Analytics              |
| `AccountDeletionRequested` | Identity   | userId                                                                                         | alle                             |
| `TaskPublished`            | Content    | taskId, taskVersionId, competences                                                             | Practice, Assessment (Cache)     |
| `AnswerEvaluated`          | Practice   | userId, taskVersionId, subtaskId, competences, score, maxScore, hintsUsed, durationMs, offline | Analytics, Engagement, Content   |
| `ExamSimulationGraded`     | Assessment | userId, simulationId, pointsByCompetence, grade                                                | Analytics, Engagement, Classroom |
| `MasteryUpdated`           | Analytics  | userId, competenceCode, probability                                                            | Coaching                         |
| `AssignmentCreated`        | Classroom  | assignmentId, studentIds, target, dueAt                                                        | Practice, Assessment, Engagement |
