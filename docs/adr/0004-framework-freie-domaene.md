# ADR-0004: Framework-freie Domänenlogik in `packages/domain`

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Kernlogik wie die Bewertung von Antworten, die Notenberechnung oder das Kompetenzmodell soll ohne Datenbank und HTTP testbar sein. Ein Teil davon soll auch **offline im Browser** laufen (sofortiges Feedback beim Üben, Timer-Logik).

## Entscheidung

- `@mmp/domain` enthält Entities, Value Objects, Aggregate, Domänendienste und Events, gegliedert nach Bounded Context, plus einen Shared Kernel.
- Keine Imports aus Hono, Angular, Drizzle, `pg` oder `node:*`. Das wird per ESLint-Regel im Root (`eslint.config.mjs`) erzwungen.
- Erwartbare Fachfehler werden als `Result<T, DomainError>` zurückgegeben, nicht geworfen. Exceptions sind für Programmierfehler reserviert.
- Zeit und Zufall werden als Abhängigkeit übergeben (`Clock`, `Random`), damit Tests deterministisch sind.

## Konsequenzen

- Die Domäne ist in Millisekunden testbar und läuft in Web und API identisch.
- Persistenz-Mapping (Domäne ↔ Tabelle) ist expliziter Code in den Repositories.
