# Architecture Decision Records

| Nr.                                          | Entscheidung                                                   | Status      |
| -------------------------------------------- | -------------------------------------------------------------- | ----------- |
| [0001](0001-adrs-verwenden.md)               | Architekturentscheidungen als ADRs festhalten                  | Angenommen  |
| [0002](0002-monorepo-pnpm-turborepo.md)      | Monorepo mit pnpm Workspaces und Turborepo                     | Angenommen  |
| [0003](0003-modularer-monolith-hexagonal.md) | Modularer Monolith, hexagonale Architektur pro Bounded Context | Angenommen  |
| [0004](0004-framework-freie-domaene.md)      | Framework-freie Domänenlogik in `packages/domain`              | Angenommen  |
| [0005](0005-postgres-drizzle.md)             | PostgreSQL mit Drizzle ORM, ein Schema pro Context             | Angenommen  |
| [0006](0006-auth-better-auth.md)             | Authentifizierung mit Better Auth, Cookie-Sessions, RBAC       | Angenommen  |
| [0007](0007-content-format-yaml.md)          | Content-Format: YAML + Zod-Schema, Git-Redaktions-Workflow     | Angenommen  |
| [0008](0008-kompetenzmodell.md)              | Kompetenzmodell: Elo-artiges Rating + FSRS                     | Angenommen  |
| [0009](0009-gleichwertigkeitspruefung.md)    | Gleichwertigkeitsprüfung mit Cortex Compute Engine             | Angenommen  |
| [0010](0010-domain-events-outbox-pg-boss.md) | Domain Events über Transactional Outbox und pg-boss            | Angenommen  |
| [0011](0011-offline-sync.md)                 | Offline-Lernen und Synchronisation                             | Angenommen  |
| [0012](0012-frontend-angular.md)             | Frontend mit Angular (zoneless, Signals) und Tailwind          | Angenommen  |
| [0013](0013-api-konventionen.md)             | API-Konventionen: REST, OpenAPI aus Zod, Problem Details       | Angenommen  |
| [0014](0014-notenschluessel-als-daten.md)    | Notenschlüssel als versionierte Daten                          | Angenommen  |
| [0015](0015-datenschutz-hosting.md)          | Datenschutz, Minderjährige, Hosting in der EU                  | Angenommen  |
| [0016](0016-typescript-6.md)                 | TypeScript 6.0 statt 7.x                                       | Angenommen  |
| [0017](0017-dokumentation.md)                | Dokumentation als Markdown, Storybook im UI-Paket              | Angenommen  |
| [0018](0018-annahmen.md)                     | Getroffene Annahmen                                            | Fortlaufend |
| [0019](0019-nur-auswahlformate.md)           | Nur Auswahlformate für Lernende (ergänzt durch 0024)           | Angenommen  |
| [0020](0020-parametrisierte-aufgaben.md)     | Parametrisierte Aufgaben – jede Übung mit neuen Zahlen         | Angenommen  |
| [0021](0021-fokus-zentralmatura.md)          | Fokus Zentralmatura – nur Schülerkonten, Schultyp              | Angenommen  |
| [0022](0022-lernpfad.md)                     | Lernpfad – erst verstehen, dann üben, erst Breite, dann Tiefe  | Angenommen  |
| [0023](0023-mehrsprachigkeit.md)             | Oberfläche zweisprachig (DE/EN) mit Übersetzungsdateien        | Angenommen  |
| [0024](0024-zeichenaufgaben.md)              | Zeichenaufgaben (Punkt, Gerade, Intervall) zusätzlich erlaubt  | Angenommen  |

Neue ADRs: `0000-template.md` kopieren, nächste freie Nummer vergeben, im selben PR wie die Änderung einreichen.
