# ADR-0017: Dokumentation als Markdown im Repository, Storybook im UI-Paket

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Der ursprüngliche Vorschlag sieht `apps/docs` (Docusaurus oder Starlight) und `apps/storybook` vor.

## Entscheidung

- Die **Architektur- und Projektdokumentation** liegt als Markdown mit Mermaid-Diagrammen in `docs/` und wird direkt auf GitHub bzw. in der IDE dargestellt.
- Eine **Docs-Website** (`apps/docs`, Starlight) wird ergänzt, sobald es externe Leser:innen gibt (Lehrkräfte, Redaktion). Sie liest dann dieselben Dateien aus `docs/`, sodass nichts doppelt gepflegt wird.
- **Storybook** liegt direkt im Design-System-Paket `packages/ui` (Schritt 3). Eine eigene App wäre nur eine leere Hülle.
- Die **API-Dokumentation** wird automatisch erzeugt (`/openapi.json`, Swagger UI unter `/docs`).

## Konsequenzen

Es gibt weniger Pakete und keine Doppelpflege. Die Docs-Website ist eine reine Darstellungsfrage und kann jederzeit ergänzt werden.
