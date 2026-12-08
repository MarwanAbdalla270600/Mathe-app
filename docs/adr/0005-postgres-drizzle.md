# ADR-0005: PostgreSQL mit Drizzle ORM, ein Schema pro Bounded Context

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Der gesamte Lernstand soll dauerhaft in PostgreSQL liegen. Wir wollen typsichere Abfragen, versionierte SQL-Migrationen und klare Grenzen zwischen den Contexts.

## Entscheidung

- **Drizzle ORM** mit `node-postgres` (`pg`) und **drizzle-kit** für generierte, eingecheckte SQL-Migrationen (`packages/db/migrations`).
- **Ein Postgres-Schema pro Bounded Context** (`identity`, `curriculum`, `content`, `practice`, `assessment`, `analytics`, `coaching`, `engagement`, `classroom`).
- Spaltennamen in `snake_case` (`casing: 'snake_case'`), Primärschlüssel UUIDv7.
- Migrationen laufen beim Deployment als eigener Schritt, nie automatisch beim API-Start.
- Integrationstests laufen gegen ein echtes Postgres (Testcontainers), nicht gegen Mocks.

## Alternativen

- **Prisma:** gutes Tooling, aber eigene Schema-Sprache, ein schwererer Client und weniger Kontrolle über SQL. Postgres-Spezifika (Schemas, `citext`, Range-Typen, partielle Indizes) sind in Drizzle direkter umsetzbar.
- **Kysely:** ein hervorragender Query Builder, aber ohne integrierte Schema-/Migrationsgenerierung.

## Konsequenzen

- Das Schema ist TypeScript-Code und damit typsicher bis in die Repositories.
- Fremdschlüssel über Schemagrenzen sind nur auf `identity.users` und `content.task_versions` erlaubt (siehe Datenmodell).
