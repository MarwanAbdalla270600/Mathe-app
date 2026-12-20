# MatheMaturaPilot

Lernplattform für die **österreichische Mathematik-Matura**: AHS (Reifeprüfung) und BHS (Reife- und Diplomprüfung, Angewandte Mathematik). Gezielt für Schüler:innen im Maturajahr – nur Schülerkonten, Auswahl nur nach Schultyp (ADR-0021). Ein Lernpfad führt von Theorie und leichten Beispielen über Matura-Aufgaben zu Textaufgaben, erst alle Grundkompetenzen, dann die Tiefe (ADR-0022). Die Oberfläche gibt es auf Deutsch und Englisch, umschaltbar im Kopfbereich (`apps/web/src/i18n/`, ADR-0023).

- Aufgaben im Format des SRDP-Aufgabenpools (eigene, originale Inhalte)
- Prüfungssimulationen mit Zeitlimit, Punkten und Notenschlüssel 1–5
- Kompetenzmodell pro Grundkompetenz, Matura-Bereitschaft, Spaced Repetition
- Persönlicher Lernplan bis zum Maturatermin
- DSGVO-konform, Hosting in der EU, barrierefrei (WCAG 2.2 AA)

## Schnellstart

Voraussetzungen: **Node.js ≥ 24**, **pnpm 12** (`npm i -g pnpm`), **Docker** (für Postgres und Mailpit).

```bash
pnpm run setup   # .env anlegen, Abhängigkeiten installieren, Postgres + Mailpit starten, alles bauen
pnpm dev     # Web, API und Pakete im Watch-Modus
```

| Dienst                  | URL                                |
| ----------------------- | ---------------------------------- |
| Web-App                 | http://localhost:4200              |
| API (Swagger UI)        | http://localhost:3000/docs         |
| OpenAPI-Dokument        | http://localhost:3000/openapi.json |
| Health Check            | http://localhost:3000/health/ready |
| Mailpit (E-Mails lokal) | http://localhost:8025              |

Alles in Containern: `docker compose -f infra/docker/docker-compose.yml --profile apps up --build`

### Demo-Konten (nach `pnpm db:seed`)

Passwort für alle: `Matura-Demo-2026`

| Rolle            | E-Mail                               |
| ---------------- | ------------------------------------ |
| Schüler:in (AHS) | `schueler@demo.mathematurapilot.at`  |
| Schüler:in (HTL) | `htl@demo.mathematurapilot.at`       |
| Redaktion        | `redaktion@demo.mathematurapilot.at` |
| Admin            | `admin@demo.mathematurapilot.at`     |

## Projektstruktur

```
apps/
  web/          Angular-Frontend (zoneless, Signals, Tailwind, PWA)
  api/          Hono-Backend – modularer Monolith, ein Modul pro Bounded Context
packages/
  domain/       Reine Domänenlogik (framework-frei, läuft in Browser und Node)
  contracts/    Zod-Schemas und DTOs, geteilt von API und Web
  db/           Drizzle-Schema (ein Postgres-Schema pro Context), Migrationen, Seeds
  content/      Aufgaben als YAML, Content-Schema und Validator
  config/       Gemeinsame TypeScript- und ESLint-Konfiguration
  testing/      Test-Utilities und Fixtures
  ui/           Design-System: Tokens, Angular-Komponenten, Storybook
infra/
  docker/       docker-compose, Dockerfiles, nginx
  ci/           CI/CD-Doku (Workflows unter .github/workflows)
docs/
  architecture/ Glossar, Bounded Contexts, Context Map, C4, Domänen- und Datenmodell
  adr/          Architecture Decision Records
  content-guide.md   Leitfaden für Aufgaben-Autor:innen
```

## Skripte

| Befehl                                 | Wirkung                                       |
| -------------------------------------- | --------------------------------------------- |
| `pnpm dev`                             | Alle Apps und Pakete im Watch-Modus           |
| `pnpm build`                           | Alles bauen (Turborepo, mit Cache)            |
| `pnpm test`                            | Unit-Tests (Vitest) in allen Projekten        |
| `pnpm lint` / `pnpm typecheck`         | ESLint / TypeScript-Prüfung                   |
| `pnpm format`                          | Prettier                                      |
| `pnpm db:up` / `pnpm db:down`          | Postgres + Mailpit starten/stoppen            |
| `pnpm db:generate` / `pnpm db:migrate` | Migration aus Schema erzeugen / anwenden      |
| `pnpm content:validate`                | Alle Aufgaben gegen das Content-Schema prüfen |
| `pnpm --filter @mmp/<paket> <skript>`  | Skript in einem einzelnen Projekt             |

## Fahrplan

| Schritt | Inhalt                                                                 | Stand |
| ------- | ---------------------------------------------------------------------- | ----- |
| 1       | Konzept: Glossar, Bounded Contexts, Context Map, Datenmodell, C4, ADRs | ✅    |
| 2       | Monorepo-Grundgerüst: Tooling, Docker Compose, CI, startfähige Apps    | ✅    |
| 3       | Design-System: Tokens, Basiskomponenten, Storybook                     | ✅    |
| 4       | Identity & Curriculum                                                  | ✅    |
| 5       | Content & Practice (AHS-MVP, ≥ 40 Aufgaben)                            | ✅    |
| 6       | Assessment (Simulation, Timer, Notenschlüssel)                         | ✅    |
| 7       | Learning Analytics & Coaching                                          | ✅    |
| 8       | Engagement (Klassen mit ADR-0021 entfernt)                             | ✅    |
| 9       | BHS Angewandte Mathematik (Unterstufe mit ADR-0021 entfernt)           | ✅    |
| 10      | Härtung: Tests, a11y, Performance, Sicherheit, DSGVO, Deployment       | ✅    |

## Aufgaben und Freigabe

Mitgeliefert sind 153 Aufgaben. 78 davon sind **eigene Originalaufgaben** im SRDP-Format (CC BY-SA 4.0). 75 sind **bearbeitete Aufgaben aus dem SRDP-Aufgabenpool** (CC BY 4.0, Datenquelle: Bundesministerium für Bildung): AHS Teil 1 in allen vier Inhaltsbereichen, AHS Typ 2 sowie BHS Teil A und B. Welche Aufgaben der Übungssammlungen schon übernommen sind und welche fehlen, zeigt die Checkliste [`packages/content/import/FORTSCHRITT.md`](packages/content/import/FORTSCHRITT.md). Das Vorgehen beschreibt [`packages/content/import/README.md`](packages/content/import/README.md). **Alle werden durch Ankreuzen beantwortet** (Single Choice, Multiple Choice, Lückentext oder Zuordnung, siehe ADR-0019). Niemand muss Ergebnisse eintippen. Die Aufgaben stehen auf `status: review`: Sie sind fachlich geprüft und automatisch getestet (`tasks-quality.test.ts` prüft Formate, richtige Antworten, typische Fehler und Graphen), haben aber noch **kein didaktisches Review durch eine Lehrkraft**. In der Entwicklung sind sie sichtbar. In Produktion sieht man nur `published` (konfigurierbar über `CONTENT_VISIBLE_STATUSES`).

## Weiterführend

- [Deployment und Betrieb](docs/deployment.md) · [Sicherheit und Datenschutz](docs/security.md)
- [Architektur](docs/architecture/README.md) · [ADRs](docs/adr/README.md) · [Content-Leitfaden](docs/content-guide.md) · [Mitarbeiten](CONTRIBUTING.md)
