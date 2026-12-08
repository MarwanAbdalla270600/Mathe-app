# Mitarbeiten

## Workflow

1. Issue anlegen bzw. auswählen.
2. Branch von `main`: `feat/<context>-<kurzbeschreibung>`, `fix/…`, `docs/…`, `content/…` (für Aufgaben).
3. Kleine, fokussierte Commits nach **Conventional Commits** (siehe unten).
4. Pull Request gegen `main`. Die CI muss grün sein, und es braucht mindestens ein Review. Aufgaben brauchen ein fachdidaktisches Review ([Content-Leitfaden](docs/content-guide.md)).
5. Squash-Merge. `main` ist immer deploybar.

## Commit-Konventionen

```
<typ>(<scope>): <beschreibung im Imperativ>

feat(practice): Hinweise stufenweise freischalten
fix(api): Readiness meldet 503 ohne Datenbank
docs(adr): ADR-0019 Push-Dienst
content(fa): drei Aufgaben zu FA 2.3
```

Typen: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `build`, `ci`, `perf`, `style`, `revert`.
Scopes: App/Paket (`web`, `api`, `domain`, …) oder Bounded Context (`practice`, `assessment`, …).
Husky prüft das Format mit commitlint, und lint-staged formatiert geänderte Dateien vor dem Commit.

## Code-Standards

- **TypeScript strict** überall, kein `any` (`unknown` + Validierung stattdessen).
- **Englisch im Code, Deutsch (de-AT) in der UI.** Begriffe stehen im [Glossar](docs/architecture/glossary.md). Ein neuer Begriff kommt zuerst dorthin.
- **Architektur:** Die Domäne in `packages/domain` bleibt framework-frei. Module der API importieren voneinander nur die öffentliche `index.ts`. Kontextübergreifende Änderungen laufen über Domain Events.
- **Fehler:** Erwartbare Fachfehler werden als `Result` zurückgegeben, HTTP-Fehler als Problem Details (RFC 9457).
- **Angular:** Standalone, `OnPush`, Signals, `@if`/`@for`. Smart-Komponenten heißen `*.page.ts`, Presentational-Komponenten haben nur Inputs/Outputs.
- **Kommentare** nur, wo das _Warum_ nicht offensichtlich ist.
- **Tests:** Domänenlogik mit Unit-Tests, Repositories mit Integrationstests gegen Postgres (Testcontainers), kritische Flows mit Playwright inklusive axe.
- **Barrierefreiheit:** Tastaturbedienung, sichtbarer Fokus, Kontraste nach WCAG 2.2 AA und Alternativtexte für Grafiken.
- **Datenschutz:** Keine personenbezogenen Daten in Logs, keine Drittanbieter-Skripte, neue Datenfelder nur mit Zweck (siehe ADR-0015).
- **Entscheidungen** mit Langzeitwirkung werden als [ADR](docs/adr/README.md) im selben PR dokumentiert.

## Lokale Prüfungen vor dem PR

```bash
pnpm lint && pnpm typecheck && pnpm test && pnpm build && pnpm content:validate
```
