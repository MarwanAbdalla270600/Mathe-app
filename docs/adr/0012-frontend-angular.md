# ADR-0012: Frontend mit Angular (zoneless, Signals) und Tailwind

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Vorgabe ist Angular. Ziele sind gute Performance auf schwachen Schul-Geräten, Offline-Fähigkeit, Barrierefreiheit und eine klare Struktur.

## Entscheidung

- **Angular 22**, Standalone Components, **zoneless** Change Detection, `OnPush` überall (per Lint erzwungen), neue Control-Flow-Syntax (`@if`, `@for`).
- **State:** Signals für lokalen Zustand, **NgRx Signal Store** für Feature-State (Practice-Session, Simulation, Dashboard). HTTP über `httpResource` bzw. `HttpClient` mit Typen aus `@mmp/contracts`.
- **Struktur:** `src/app/core` (App-weite Dienste, API-Clients), `src/app/features/<feature>` (lazy geladene Routen). Pro Feature gibt es Smart-Komponenten (`*.page.ts`) und Presentational-Komponenten (nur Inputs/Outputs).
- **Formulare:** Typed Reactive Forms.
- **Styling:** Tailwind CSS 4 mit Design Tokens als CSS-Variablen (`@theme`) aus `@mmp/ui` (Schritt 3), Hell- und Dunkelmodus.
- **PWA:** `@angular/service-worker` plus IndexedDB-Outbox ([ADR-0011](0011-offline-sync.md)).
- **i18n:** Angular i18n vorbereitet, `sourceLocale: de-AT`, `LOCALE_ID` `de-AT` (Datums- und Zahlenformate, „Jänner“).
- **Tests:** Vitest über den Angular-Unit-Test-Builder, Playwright für E2E mit axe-core.

## Konsequenzen

- Moderne, schlanke Angular-Codebasis ohne `zone.js`.
- Drittbibliotheken, die auf Zone-basierte Change Detection angewiesen sind, sind ausgeschlossen.
