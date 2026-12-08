# ADR-0001: Architekturentscheidungen als ADRs festhalten

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Das Projekt wird schrittweise von mehreren Personen (Entwicklung, Fachdidaktik, Redaktion) aufgebaut. Entscheidungen müssen nachvollziehbar bleiben, auch wenn die beteiligten Personen wechseln.

## Entscheidung

Wir dokumentieren jede Entscheidung mit langfristiger Wirkung als ADR in `docs/adr/` (nummeriert, Vorlage `0000-template.md`, Sprache Deutsch). Unklare Anforderungen lösen wir mit einer begründeten **Annahme**, die als ADR festgehalten wird ([ADR-0018](0018-annahmen.md)). ADRs werden nicht umgeschrieben, sondern durch neue abgelöst.

## Konsequenzen

Leichtgewichtig, versioniert mit dem Code, im Review sichtbar. Erfordert Disziplin bei Pull Requests: Wer eine Architekturentscheidung trifft, schreibt den ADR im selben PR.
