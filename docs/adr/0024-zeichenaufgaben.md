# ADR-0024: Zeichenaufgaben (Punkt, Gerade, Intervall) als Ergänzung zu den Auswahlformaten

- **Status:** Angenommen
- **Datum:** 2026-12-27
- **Ergänzt:** [ADR-0019](0019-nur-auswahlformate.md)

## Kontext

ADR-0019 hat `construction` ausgeschlossen, weil Punkte setzen am Handy mühsam war: Ein Tippen
setzte einen Punkt auf 0,1 genau, Korrigieren hieß neu tippen. Viele Matura-Aufgaben verlangen
aber genau das: einen Vektorpfeil, einen Schnittpunkt, die Nullstellen von f′ oder ein Intervall
einzeichnen. Als Auswahlaufgabe umgedeutet gehen diese Kompetenzen (grafisch arbeiten) verloren,
und 38 Altmatura-Aufgaben waren nur grafisch sinnvoll.

## Entscheidung

`construction` ist wieder zugelassen, mit drei Modi:

- `points` – Punkte setzen (Ziel: Toleranzradius je Punkt). Mit `from` wird ein Pfeil vom
  Startpunkt zum gesetzten Punkt gezeichnet (Vektor einzeichnen).
- `line` – Gerade durch zwei gezogene Punkte. Richtig, wenn beide Zielpunkte höchstens
  `tolerance` von der Geraden entfernt sind (jede Lage der zwei Punkte auf der Geraden zählt).
- `interval` – Bereich auf der x-Achse markieren (linke und rechte Grenze, Reihenfolge egal).

Bedienung: Tippen setzt, Ziehen verschiebt, Punkte rasten auf `snap` ein (z. B. 0,5 oder 1);
Rückgängig/Alles löschen; Tastatur mit Pfeiltasten. Nach der Abgabe wird die Lösung grün
eingezeichnet. „Skizzieren Sie den Graphen …“ wird weiterhin als Auswahl aus vier
gerenderten Graphen gestellt (freihändiges Skizzieren ist nicht fair bewertbar).

`math_input` und `open` bleiben ausgeschlossen. Der Qualitätstest prüft zusätzlich, dass die
Zielpunkte in der Zeichenfläche liegen und bei Gerade/Intervall weit genug auseinander sind.

## Konsequenzen

- Grafische Grundkompetenzen (AG 3.3, AN 3.2/3.3, FA 1.7 …) werden wie in der Matura geübt.
- Eingabe bleibt kurz: höchstens zwei Tipps plus Feinjustieren.
- Abbildungen werden aus den Variantenzahlen gerendert; der Varianten-Fingerprint zählt
  Abbildungen und Zielpunkte mit.
