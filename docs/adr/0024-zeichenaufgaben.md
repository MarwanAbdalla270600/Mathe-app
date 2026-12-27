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

## Nachtrag: verschieden skalierte Achsen, Strecken, Umbau bestehender Aufgaben

- `toleranceY`/`snapY`: eigene Toleranz und eigenes Raster für y, wenn die Achsen verschieden
  skaliert sind (z. B. t in s von 0 bis 5, v in m/s von 0 bis 40). Bewertet wird in einem
  Koordinatensystem, in dem y so gestreckt ist, dass beide Toleranzen gleich groß sind.
- Funktionsabbildungen können `segments` (Strecken, z. B. Dreiecke, schräge Unterlagen) und
  ein `xLabel` (z. B. „t in s“) tragen – damit taugen sie als Zeichenfeld für geometrische
  Aufgaben, die vorher als `diagram` gerendert wurden.
- Bestehende Auswahlaufgaben, deren Original eine Zeichenaufgabe war („Zeichnen Sie … ein“,
  „Markieren Sie …“), werden zurück ins Koordinatensystem geholt: Altmatura über die
  Generatoren `altmatura/g0N.py`, SRDP-Dateien über `import/umbau/uNN.mjs` (baut die
  gespeicherte Ursprungsfassung in `import/umbau/orig/` idempotent um). Beide markieren die
  Datei mit `# grafik:`, damit die ursprünglichen Generatoren sie nicht zurückbauen.
