# ADR-0014: Notenschlüssel als versionierte Daten

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Die Beurteilung der SRDP-Klausuren (Punktegrenzen, Regeln zur Anrechnung zwischen Teil 1 und Teil 2 bzw. Teil A und Teil B) wird vom Bildungsministerium festgelegt und kann sich zwischen Prüfungsjahren ändern.

## Entscheidung

- Der Notenschlüssel ist ein **`GradingScheme`-Aggregat**, das als Daten gespeichert wird (Prüfung, gültig ab Prüfungsjahr, Regeln) und keine Konstante im Code ist.
- Die Domäne stellt generische Regelbausteine bereit (Punktegrenzen pro Note, Mindestpunkte in einem Teil, Anrechnung von Punkten aus einem anderen Teil). Die konkreten Werte werden aus den **offiziellen Unterlagen des jeweiligen Prüfungsjahres** übernommen und mit Quelle versehen.
- Jede Simulation speichert, mit welchem Schlüssel sie bewertet wurde. Alte Ergebnisse bleiben dadurch reproduzierbar.
- Die UI kennzeichnet die Note als **„voraussichtliche Note nach Notenschlüssel <Jahr>“** und weist bei „Nicht genügend“ auf die Kompensationsprüfung hin.

## Konsequenzen

Änderungen des Ministeriums erfordern einen neuen Datensatz, aber kein Deployment. Die Werte müssen vor jedem Schuljahr redaktionell geprüft werden (Checkliste in Schritt 6).
