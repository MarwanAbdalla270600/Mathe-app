# ADR-0002: Monorepo mit pnpm Workspaces und Turborepo

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Frontend (Angular), Backend (Hono) und gemeinsame Pakete (Domäne, Contracts, DB, Content, UI) sollen in einem Repository liegen, Typen teilen und in der CI nur betroffene Projekte bauen und testen.

## Entscheidung

Wir verwenden **pnpm Workspaces** für Abhängigkeiten und **Turborepo** als Task-Runner (Caching, Abhängigkeitsgraph, `--affected` in der CI).

- Jede App bzw. jedes Paket hat eigene `build`, `dev`, `lint`, `typecheck` und `test`-Skripte; `turbo.json` beschreibt nur die Reihenfolge.
- Interne Pakete heißen `@mmp/<name>`, werden mit `tsc` nach `dist/` gebaut und per `workspace:*` eingebunden.
- Angular behält seine native CLI (`ng build`, `ng test`); Turborepo ruft sie nur auf.

## Alternativen

- **Nx:** stärkere Angular-Integration (Generatoren, Modulgrenzen-Lint), aber mehr Konfiguration, eigene Plugins und eigene Executors zwischen uns und den Werkzeugen. Für ein Team, das Standard-Angular-CLI und Standard-Node-Werkzeuge nutzen will, ist das mehr Kopplung, als wir brauchen.
- **Nur pnpm (`pnpm -r`):** kein Caching und kein `--affected`; die CI wird mit der Zeit langsam.

## Konsequenzen

- Einfache, gut lesbare Konfiguration; Werkzeuge sind austauschbar.
- Modulgrenzen müssen wir selbst durchsetzen: ESLint `no-restricted-imports` (z. B. bleibt `packages/domain` framework-frei) und Paket-`exports`.
- Gebaute Pakete müssen vor dem Konsumieren gebaut sein; `dependsOn: ["^build"]` regelt das, `pnpm dev` startet `tsc --watch` für Pakete.
