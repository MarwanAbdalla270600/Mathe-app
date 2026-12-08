# CI/CD

GitHub Actions erwartet Workflows unter `.github/workflows/` – dort liegt die eigentliche Pipeline
([`ci.yml`](../../.github/workflows/ci.yml)). Dieser Ordner sammelt CI-bezogene Skripte und
Deployment-Konfiguration, sobald sie gebraucht werden (Schritt 10: Härtung & Deployment).

| Workflow | Auslöser                       | Inhalt                                                                                                                 |
| -------- | ------------------------------ | ---------------------------------------------------------------------------------------------------------------------- |
| `ci.yml` | Push auf `main`, Pull Requests | Format-Check, Lint, Typecheck, Unit-Tests, Build (nur betroffene Projekte via `turbo --affected`), Content-Validierung |

Geplant: Integrationstests gegen Postgres (Testcontainers), Playwright-E2E mit axe, Docker-Image-Build und Deployment in eine EU-Region.
