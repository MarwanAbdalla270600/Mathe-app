# ADR-0009: Gleichwertigkeitsprüfung mathematischer Antworten mit Cortex Compute Engine

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Antworten wie `15`, `x=15`, `\frac{30}{2}` oder `2(x+1)` gegenüber `2x+2` sollen als gleichwertig erkannt werden. Ein Textvergleich reicht nicht. Das Feedback soll sofort kommen, auch offline.

## Entscheidung

- Eingabe über **MathLive** (`<math-field>`), Ausgabe als LaTeX bzw. MathJSON.
- Prüfung mit der **Cortex Compute Engine** (gleiche Familie wie MathLive) hinter dem Port `EquivalenceChecker`:
  1. Parsen beider Ausdrücke. Bei Gleichungen der Form `x = …` wird die rechte Seite verglichen, sofern die Aufgabe nach einem Wert fragt.
  2. Symbolisch vereinfachen und vergleichen (`expr.isEqual`).
  3. Ist das Ergebnis unentschieden: numerischer Vergleich an mehreren zufälligen Stellen (für alle freien Variablen) mit relativer Toleranz.
  4. Ist eine Aufgabentoleranz gesetzt (z. B. GeoGebra-Näherungen), wird numerisch mit dieser Toleranz verglichen.
- Die Prüfung läuft **im Client** (sofortiges Feedback, offline) und **autoritativ im Server**. Gespeichert und für Mastery verwendet wird das Server-Ergebnis.
- Formvorgaben („in vollständig gekürzter Form“, „als Dezimalzahl“) werden pro Aufgabe als zusätzliche Regel modelliert, weil Gleichwertigkeit allein sie nicht abdeckt.

## Alternativen

- **SymPy (Python-Service):** sehr mächtig, aber ein zusätzlicher Dienst in einer anderen Sprache und nicht offline im Browser nutzbar.
- **math.js:** gute Numerik, aber schwächere symbolische Vereinfachung und kein LaTeX-Ökosystem wie MathLive.

## Konsequenzen

- Eine Bibliothek für Eingabe, Parsing und Prüfung, die in Browser und Node läuft.
- Für Grenzfälle wird eine Testsuite mit Antwortpaaren pro Aufgabentyp gepflegt (Schritt 5).
