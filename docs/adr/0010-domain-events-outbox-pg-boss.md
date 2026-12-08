# ADR-0010: Domain Events über Transactional Outbox und pg-boss

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Contexts reagieren aufeinander (eine Antwort aktualisiert Mastery, Streak und Aufgabenstatistik). Ereignisse dürfen nicht verloren gehen, wenn ein Prozess abstürzt. Außerdem brauchen wir zeitgesteuerte Jobs (Erinnerungen, nächtliche Neuberechnungen, DSGVO-Löschungen).

## Entscheidung

- Use Cases schreiben Events **in derselben Transaktion** wie die Zustandsänderung in eine Outbox-Tabelle ihres Schemas.
- Der Worker überträgt Outbox-Einträge nach **pg-boss** (Queue auf Postgres) und markiert sie als zugestellt. Consumer sind idempotent (Event-ID als Schlüssel).
- pg-boss übernimmt auch geplante Jobs (`schedule`) und Wiederholungen mit Backoff.

## Alternativen

- **Redis/BullMQ, RabbitMQ, Kafka:** eine weitere Infrastrukturkomponente, die betrieben werden muss. Postgres ist ohnehin vorhanden und reicht für unsere Last bei Weitem.
- **Direkte In-Process-Aufrufe:** Sie koppeln die Contexts und verlieren bei einem Absturz Ereignisse.

## Konsequenzen

- „At-least-once“-Zustellung, Consumer müssen idempotent sein.
- Kleine Verzögerung (Sekunden) zwischen Antwort und aktualisiertem Dashboard. Das direkte Feedback zur Antwort kommt synchron aus Practice.

## Nachtrag (Schritt 5)

- Statt einer Outbox pro Schema gibt es **eine** Tabelle `platform.outbox` (Position als `bigserial`, `event_id` eindeutig). Das vereinfacht den Dispatcher. Die Context-Grenze bleibt gewahrt, weil nur Events (Published Language) hineingeschrieben werden.
- Erstes Event: `practice.answer_recorded` (siehe `packages/domain/src/practice/events.ts`).

## Nachtrag (Schritt 7)

- Für die Event-Verteilung reicht ein **In-Process-Dispatcher** direkt auf `platform.outbox` (`SELECT … FOR UPDATE SKIP LOCKED`, `apps/api/src/shared/events/outbox-dispatcher.ts`). Mehrere Instanzen sind möglich, und Reihenfolge sowie Wiederholung bleiben erhalten. pg-boss wäre eine zweite Queue ohne Mehrwert. Es bleibt für zeitgesteuerte Jobs vorgesehen.
- Konsumenten sind über `analytics.processed_events` idempotent. Eine Fremdschlüsselverletzung (z. B. Konto inzwischen gelöscht) verwirft das Event, statt es endlos zu wiederholen.
