# ADR-0019: Nur Auswahlformate für Lernende

- **Status:** Angenommen
- **Datum:** 2026-12-19

## Kontext

Ergebnisse als Formel einzutippen (`math_input`), Begründungen frei zu formulieren (`open`)
oder Punkte zu setzen (`construction`) kostet am Handy oft mehr Zeit als die eigentliche
Rechnung. Rückmeldung aus der Produktentwicklung: Niemand soll länger tippen als rechnen.

## Entscheidung

Alle Teilaufgaben verwenden **Auswahlformate**: `multiple_choice` (`select: 1` = Single Choice
als Radio-Buttons, `select > 1` = Multiple Choice im SRDP-Stil „2 aus 5“), `gap_fill`
(Dropdowns) und `matching` (Zuordnung).

- Rechenaufgaben bieten das richtige Ergebnis und **mindestens drei Distraktoren**. Die
  Distraktoren stammen bevorzugt aus den typischen Fehlern der Aufgabe. So bleibt die
  gezielte Fehler-Rückmeldung erhalten (`typicalMistakes[].match` verweist auf eine Options-ID).
- Begründungs- und Interpretationsaufgaben bieten eine zutreffende und drei unzutreffende
  Aussagen.
- Der Qualitätstest (`tasks-quality.test.ts`) lehnt andere Formate ab und prüft, dass typische
  Fehler auf falsche Optionen verweisen.
- Schema, Bewertung und UI unterstützen die übrigen Formate weiterhin. Sie können für künftige
  Einsatzzwecke (z. B. Lehrkräfte-Aufgaben) per ADR wieder freigegeben werden.

## Konsequenzen

- Schneller und mobil gut bedienbar. Die Ergebnisse sind eindeutig und ohne Selbsteinschätzung bewertbar.
- Ratewahrscheinlichkeit 25 % bei 1 aus 4: Die Kompetenzschätzung (ADR-0008) gewichtet eine
  einzelne Antwort ohnehin vorsichtig. Wichtige Kompetenzen werden mehrfach geprüft.
- Abweichung vom SRDP-Original: In der Matura gibt es auch offene Formate. Der Hinweis
  „Rechenweg auf Papier“ bleibt im Lösungsweg, die Prüfungssimulation bildet die Zeit- und
  Punktelogik ab, nicht das Eingabeformat.
