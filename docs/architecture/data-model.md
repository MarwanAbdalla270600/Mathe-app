# Datenmodell (PostgreSQL)

**Grundsätze**

- Ein Postgres-Schema pro Bounded Context (ADR-0005). Fremdschlüssel über Schemagrenzen nur auf `identity.users(id)` und `content.task_versions(id)`.
- Primärschlüssel: `uuid` (UUIDv7, zeitlich sortierbar, auch offline im Client erzeugbar).
- Audit-Felder auf allen veränderlichen Tabellen: `created_at`, `updated_at` (`timestamptz`), bei Bedarf `created_by`.
- Soft Delete (`deleted_at`) nur dort, wo Wiederherstellung fachlich nötig ist (Klassen, Zuweisungen, Aufgaben). Personenbezogene Daten werden bei Kontolöschung **hart** gelöscht.
- Inhalte (`content.*`) und Nutzerdaten (`practice.*`, `assessment.*`, `analytics.*` …) sind getrennt; Versuche verweisen immer auf eine **unveränderliche** `task_version`.
- Antworten sind **append-only** (Grundlage für konfliktfreie Offline-Synchronisation, ADR-0011).
- Alle Zeitpunkte als `timestamptz`; fachliche Tagesgrenzen (Streak, Tagesziel) in `Europe/Vienna`.

## Identity & Curriculum

```mermaid
erDiagram
  identity_users {
    uuid id PK
    citext email UK
    bool email_verified
    text name
    text role "student|teacher|editor|admin|guardian"
    timestamptz created_at
    timestamptz updated_at
    timestamptz deleted_at
  }
  identity_accounts {
    uuid id PK
    uuid user_id FK
    text provider_id "credential|google|microsoft"
    text account_id
    text password_hash "Argon2id, nur credential"
  }
  identity_sessions {
    uuid id PK
    uuid user_id FK
    text token_hash UK
    timestamptz expires_at
    inet ip
    text user_agent
  }
  identity_verifications {
    uuid id PK
    text identifier
    text value_hash
    timestamptz expires_at
  }
  identity_passkeys {
    uuid id PK
    uuid user_id FK
    text credential_id UK
    bytea public_key
  }
  identity_profiles {
    uuid user_id PK
    text school_type
    smallint school_grade "5..13"
    text bhs_cluster
    date matura_date
    smallint birth_year
    jsonb goals
    jsonb settings "Theme, Erinnerungen, Ruhezeiten"
    text timezone "Europe/Vienna"
  }
  identity_consents {
    uuid id PK
    uuid user_id FK
    text purpose "terms|privacy|reminders|analytics|guardian"
    text version
    bool granted
    text granted_by "self|guardian"
    text guardian_email
    timestamptz recorded_at
  }
  identity_users ||--o{ identity_accounts : hat
  identity_users ||--o{ identity_sessions : hat
  identity_users ||--o{ identity_passkeys : hat
  identity_users ||--|| identity_profiles : hat
  identity_users ||--o{ identity_consents : protokolliert

  curriculum_catalogs {
    uuid id PK
    text exam "AHS_MATHEMATIK|BHS_ANGEWANDTE_MATHEMATIK|SEK1"
    text version
    timestamptz published_at
  }
  curriculum_content_areas {
    uuid id PK
    uuid catalog_id FK
    text code "AG, FA, AN, WS, …"
    text name
    smallint sort_order
  }
  curriculum_chapters {
    uuid id PK
    uuid content_area_id FK
    text title
    smallint sort_order
  }
  curriculum_competences {
    uuid id PK
    uuid chapter_id FK
    text code UK "AG 2.1"
    text description
    int4range school_grades
  }
  curriculum_prerequisites {
    uuid competence_id FK
    uuid requires_competence_id FK
  }
  curriculum_catalogs ||--o{ curriculum_content_areas : enthält
  curriculum_content_areas ||--o{ curriculum_chapters : enthält
  curriculum_chapters ||--o{ curriculum_competences : enthält
  curriculum_competences ||--o{ curriculum_prerequisites : setzt_voraus
```

## Content

```mermaid
erDiagram
  content_tasks {
    uuid id PK
    text slug UK "ag-lineare-gleichung-loesen-01"
    text status "draft|review|published|retired"
    uuid current_version_id FK
    timestamptz created_at
    timestamptz updated_at
    timestamptz deleted_at
  }
  content_task_versions {
    uuid id PK
    uuid task_id FK
    int version
    text format
    text[] school_types
    smallint school_grade
    smallint difficulty
    smallint estimated_minutes
    text[] aids
    text technology
    jsonb body "Validiertes Aufgaben-Dokument"
    text content_hash
    text source
    text license
    text attribution
    timestamptz published_at
  }
  content_subtask_competences {
    uuid task_version_id FK
    text subtask_id
    text competence_code
  }
  content_reviews {
    uuid id PK
    uuid task_version_id FK
    uuid reviewer_id FK
    text verdict "approved|changes_requested"
    text comment
  }
  content_task_stats {
    uuid task_version_id PK
    text subtask_id PK
    int attempts
    numeric solve_rate
    numeric discrimination "Trennschärfe (punktbiseriale Korrelation)"
    timestamptz computed_at
  }
  content_tasks ||--o{ content_task_versions : versioniert
  content_task_versions ||--o{ content_subtask_competences : prüft
  content_task_versions ||--o{ content_reviews : erhält
  content_task_versions ||--o{ content_task_stats : misst
```

Index: `content_subtask_competences(competence_code)` für „Aufgaben zu Kompetenz X“; `UNIQUE(task_id, version)`.

## Practice & Assessment

```mermaid
erDiagram
  practice_sessions {
    uuid id PK
    uuid user_id FK
    text mode
    uuid assignment_id
    int version "optimistische Sperre"
    timestamptz started_at
    timestamptz completed_at
  }
  practice_attempts {
    uuid id PK
    uuid session_id FK
    uuid task_version_id FK
    timestamptz started_at
  }
  practice_answers {
    uuid id PK "UUIDv7 aus dem Client → idempotent"
    uuid attempt_id FK
    text subtask_id
    jsonb raw
    smallint hints_used
    numeric score
    numeric max_score
    bool correct
    text detected_mistake
    int duration_ms
    timestamptz submitted_at "Client-Zeit"
    timestamptz received_at "Server-Zeit"
  }
  practice_sessions ||--o{ practice_attempts : enthält
  practice_attempts ||--o{ practice_answers : enthält

  assessment_blueprints {
    uuid id PK
    text exam
    text name
    int duration_minutes
    jsonb parts
    jsonb selection_rules
  }
  assessment_grading_schemes {
    uuid id PK
    text exam
    smallint valid_from_year
    jsonb rules
  }
  assessment_simulations {
    uuid id PK
    uuid user_id FK
    uuid blueprint_id FK
    uuid grading_scheme_id FK
    text state
    timestamptz started_at
    timestamptz deadline
    int paused_seconds
    jsonb result
    smallint grade "1..5"
  }
  assessment_simulation_items {
    uuid simulation_id FK
    smallint position
    text part
    uuid task_version_id FK
  }
  assessment_answers {
    uuid id PK
    uuid simulation_id FK
    uuid task_version_id FK
    text subtask_id
    jsonb raw
    numeric score
    timestamptz saved_at
  }
  assessment_blueprints ||--o{ assessment_simulations : instanziiert
  assessment_grading_schemes ||--o{ assessment_simulations : bewertet
  assessment_simulations ||--o{ assessment_simulation_items : enthält
  assessment_simulations ||--o{ assessment_answers : enthält
```

## Analytics, Coaching, Engagement, Classroom, Infrastruktur

```mermaid
erDiagram
  analytics_mastery {
    uuid user_id PK
    text competence_code PK
    numeric rating
    numeric uncertainty
    int evidence_count
    numeric probability
    timestamptz last_practiced_at
    timestamptz updated_at
  }
  analytics_repetition_cards {
    uuid user_id PK
    text competence_code PK
    jsonb fsrs_state
    timestamptz due_at
  }
  analytics_daily_activity {
    uuid user_id PK
    date day PK
    int seconds_learned
    int answers
    int correct
  }
  coaching_study_plans {
    uuid id PK
    uuid user_id FK
    date matura_date
    int weekly_minutes
    jsonb weeks
    int version
  }
  engagement_profiles {
    uuid user_id PK
    int current_streak
    int longest_streak
    date last_active_day
    int daily_goal_minutes
  }
  engagement_badges {
    uuid user_id PK
    text badge_code PK
    timestamptz earned_at
  }
  engagement_push_subscriptions {
    uuid id PK
    uuid user_id FK
    text endpoint UK
    jsonb keys
  }
  classroom_classrooms {
    uuid id PK
    text name
    smallint school_grade
    text join_code UK
    timestamptz deleted_at
  }
  classroom_members {
    uuid classroom_id PK
    uuid user_id PK
    text role "teacher|student"
  }
  classroom_assignments {
    uuid id PK
    uuid classroom_id FK
    jsonb target
    timestamptz due_at
    timestamptz deleted_at
  }
  outbox_events {
    uuid id PK
    text context
    text type
    jsonb payload
    timestamptz occurred_at
    timestamptz dispatched_at
  }
  classroom_classrooms ||--o{ classroom_members : hat
  classroom_classrooms ||--o{ classroom_assignments : hat
```

`outbox_events` liegt im jeweiligen Context-Schema (z. B. `practice.outbox_events`); pg-boss verwaltet sein eigenes Schema `pgboss`.
