# ADR-0003: Modularer Monolith mit hexagonaler Architektur pro Bounded Context

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Wir haben neun Bounded Contexts, ein kleines Team und eine Anwendung, die anfangs moderate Last trägt (Lastspitzen vor Maturaterminen). Microservices brächten verteilte Transaktionen, mehr Betrieb und mehr Latenz ohne entsprechenden Nutzen.

## Entscheidung

- **Ein Backend-Deployable** (`apps/api`) mit einem Modul pro Bounded Context unter `src/modules/<context>/`.
- Pro Modul die Schichten **Domain → Application → Infrastructure → Interface**:
  - Domain liegt in `packages/domain/src/<context>/` ([ADR-0004](0004-framework-freie-domaene.md)).
  - Application: Use Cases und Ports (TypeScript-Interfaces).
  - Infrastructure: Adapter (Drizzle-Repositories, Mailer, KI-Provider).
  - Interface: Hono-Routen mit Zod-OpenAPI.
- Module importieren voneinander **nur** die öffentliche `index.ts` (Query-Schnittstellen); Zustandsänderungen über Contexts hinweg laufen über Domain Events ([ADR-0010](0010-domain-events-outbox-pg-boss.md)).
- Derselbe Code startet in zwei Rollen: **API** (`main.ts`) und **Worker** (`worker.ts`, ab Schritt 4) für Jobs und Event-Zustellung.
- Composition Root in `main.ts`: Abhängigkeiten werden explizit verdrahtet (kein DI-Container, keine Magie).

## Alternativen

- **Microservices:** Zu viel Betriebsaufwand für den aktuellen Bedarf. Die Modulgrenzen und das Schema pro Context ([ADR-0005](0005-postgres-drizzle.md)) halten eine spätere Herauslösung offen.
- **Schichten-Monolith ohne Contexts:** Das ist anfangs schneller, führt aber zu Kopplung zwischen fachfremden Teilen (z. B. Engagement-Code in der Practice-Logik).

## Konsequenzen

- Einfaches Deployment, lokale Transaktionen und schnelle Integrationstests.
- Grenzen müssen per Lint-Regeln und im Review geschützt werden.
