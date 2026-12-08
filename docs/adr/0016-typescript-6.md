# ADR-0016: TypeScript 6.0 statt 7.x

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

TypeScript 7 (nativer Compiler) ist als `latest` verfügbar. Angular 22 (`@angular/compiler-cli`) und `typescript-eslint` unterstützen offiziell jedoch nur `>=6.0 <6.1`.

## Entscheidung

Wir pinnen das gesamte Monorepo auf **TypeScript ~6.0**. Ein Upgrade auf 7.x erfolgt, sobald Angular und typescript-eslint es offiziell unterstützen.

## Konsequenzen

Es gibt eine einheitliche Compiler-Version in allen Projekten und keine Peer-Dependency-Konflikte. Die Build-Geschwindigkeit von TS 7 bleibt vorerst ungenutzt.
