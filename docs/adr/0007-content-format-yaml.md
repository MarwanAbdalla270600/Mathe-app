# ADR-0007: Content-Format – YAML-Dateien mit Zod-Schema, Git-basierter Redaktions-Workflow

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Lehrkräfte und Redakteur:innen sollen Aufgaben anlegen, prüfen und versionieren. Aufgaben enthalten Text mit Formeln (LaTeX), aber auch stark strukturierte Daten (Optionen, richtige Antworten, Punkte, Hinweise, typische Fehler, Lizenz).

## Entscheidung

- **Eine YAML-Datei pro Aufgabe** unter `packages/content/tasks/<schultyp>/<bereich>/<id>.yaml`.
- Textfelder sind **Markdown mit LaTeX** (`$…$`, `$$…$$`), dargestellt mit KaTeX.
- Die Quelle der Wahrheit ist das **Zod-Schema** in `packages/content/src/task-schema.ts`. Daraus wird ein **JSON Schema** generiert (`pnpm --filter @mmp/content schema:json`), das Editoren wie VS Code für Autovervollständigung und Inline-Validierung nutzen.
- **Fachliche Validierung** zusätzlich zum Schema, z. B.: Die richtigen Optionen existieren, „2 aus 5“ hat genau zwei richtige Optionen, veröffentlichte Aufgaben haben ein Review, und fremde Quellen haben einen Link.
- **Redaktions-Workflow:** `status: draft → review → published → retired`. Review per Pull Request (Vier-Augen-Prinzip); `reviewers` wird beim Freigeben gesetzt. Die CI führt `pnpm content:validate` aus.
- **Import:** Ein Job importiert veröffentlichte Aufgaben als **unveränderliche** `task_versions` in die Datenbank (mit `content_hash`). Inhaltliche Änderungen erhöhen `version`.
- Später ist ein Web-Editor im Admin-Bereich möglich, der dasselbe Schema nutzt und Pull Requests erzeugt bzw. Entwürfe in der DB hält.

## Alternativen

- **Markdown + YAML-Frontmatter:** angenehm für Fließtext, aber Antwortoptionen, Lücken und Bewertungsschlüssel müssten in Frontmatter oder in fragile Abschnittskonventionen. Das führt zu schlechteren Fehlermeldungen.
- **Nur Datenbank + CMS-Oberfläche:** Diffs, Reviews und Versionierung müssten wir selbst bauen. Git bietet das bereits.
- **JSON:** schlechter lesbar und mehrzeiliger Text ist mühsam.

## Konsequenzen

- Inhalte sind diffbar, reviewbar und mit dem Code versioniert.
- Redakteur:innen brauchen Grundkenntnisse in Git und YAML; eine Schritt-für-Schritt-Anleitung steht in `docs/content-guide.md`.
