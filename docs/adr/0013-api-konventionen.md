# ADR-0013: API-Konventionen – REST, OpenAPI aus Zod, Problem Details

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Entscheidung

- **REST/JSON** unter `/api/v1/<context>/…`. System-Endpunkte (`/health/live`, `/health/ready`, `/openapi.json`, `/docs`) liegen außerhalb der Versionierung.
- Request- und Response-Schemas sind **Zod-Schemas in `@mmp/contracts`**. Die API registriert sie mit `@hono/zod-openapi`, daraus entstehen OpenAPI 3.1 und Swagger UI (`/docs`) automatisch. Das Web nutzt dieselben Typen.
- **Fehler** werden nach **RFC 9457** (`application/problem+json`) ausgeliefert, Validierungsfehler mit Status 422 und einer `errors[]`-Liste. Fachfehler (`DomainError.code`) werden auf eigene `type`-URIs abgebildet.
- **Health Checks:** `live` (Prozess läuft) und `ready` (Datenbank erreichbar → sonst 503).
- **Logging:** strukturiert mit pino, Request-ID pro Anfrage, keine personenbezogenen Daten in Logs (Redaction).
- **Observability:** Die Einbindung von OpenTelemetry (Traces über HTTP, DB und Jobs) ist vorbereitet und wird in Schritt 10 aktiviert.

## Konsequenzen

Es gibt einen Vertrag für Server, Client und Dokumentation. Breaking Changes erfordern `/api/v2` oder eine Übergangsphase.
