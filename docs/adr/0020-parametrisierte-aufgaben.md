# ADR-0020: Parametrisierte Aufgaben – jede Übung mit neuen Zahlen

- **Status:** Angenommen
- **Datum:** 2026-12-19

## Kontext

Mit festen Zahlen merkt man sich nach zwei, drei Durchgängen die richtige Option, statt zu
rechnen. Bei Auswahlformaten (ADR-0019) verstärkt sich der Effekt: Man erkennt die richtige
Antwort wieder. Gewünscht ist, dass jede Aufgabe bei jedem Üben eine neue Herausforderung ist.
Die YAML-Dateien sollen das Schema der Aufgabe enthalten, aber keine fixen Zahlen.

## Entscheidung

Aufgaben sind **Vorlagen**. Eine konkrete **Variante** entsteht deterministisch aus Vorlage und
Seed (`instantiateTask(template, seed)` in `@mmp/content`).

- **Parameter** (`parameters`) werden in der angegebenen Reihenfolge gezogen:
  - `{ int: [min, max], not: [...] }`: ganze Zahl
  - `{ range: [min, max], step }`: Zahl im Raster
  - `{ pick: [...] }`: Element einer Liste, auch Objekte wie Kontexte mit Name und Einheit
  - `"= ausdruck"`: abgeleiteter Wert
- **Bedingungen** (`constraints`) verwerfen ungeeignete Varianten, z. B. `isInt(x)` oder
  `a != b`.
- **Platzhalter** `[[ausdruck]]` stehen in allen Texten: Angabe, Optionen, Hinweise, Lösung und
  Bewertung. Zahlen erscheinen in österreichischer Schreibweise. Hilfsfunktionen für die
  Darstellung: `num`, `fix`, `txt`, `pm`, `coef`, `pmcoef`, `frac`. Zahlenfelder in Abbildungen
  werden mit `{ calc: "ausdruck" }` berechnet.
- **Distraktoren werden berechnet:** Jede falsche Option ist die Formel eines typischen Fehlers,
  z. B. Vorzeichenfehler oder falsche Umkehroperation. Die Fehlerrückmeldung
  (`typicalMistakes[].match`) bleibt dadurch für jede Variante gültig.
- **Optionen-Pools** (`draw`): Aus mehr richtigen und falschen Aussagen werden pro Variante
  `select` richtige und `draw − select` falsche gezogen. Das ist für Verständnisaufgaben ohne
  Zahlen gedacht.
- **Mischen:** Die Optionen werden pro Variante gemischt. Varianten, in denen zwei Optionen
  gleich aussehen, werden verworfen.
- **Seeds:**
  - In Übungseinheiten und Simulationen gilt `variantSeed(kontextId, aufgabenId)`. Beim Neuladen
    bleibt die Variante gleich, jede neue Einheit bringt neue Zahlen. Dafür braucht es keine
    zusätzliche Speicherung.
  - Die Antwort schickt `variant` mit, und der Versuch speichert sie (`practice.attempts.variant`).
    So wird genau die angezeigte Variante ausgewertet, auch nach einem Offline-Sync.
- **Ausdruckssprache:** Ein eigener kleiner Parser, kein `eval`. Er kennt nur Rechenoperationen,
  Vergleiche und eine feste Liste von Funktionen. Tippfehler in Variablennamen brechen sofort ab.
- **Qualitätstest:**
  - Je Aufgabe werden 150 Varianten erzeugt. Jede muss gültig sein, ohne offene Platzhalter und
    ohne `{,}` außerhalb von Formeln, mit eindeutigen Optionen.
  - Es müssen **mindestens 20 verschiedene Varianten** entstehen. Aufgaben mit festen Zahlen
    fallen damit durch.

## Konsequenzen

- Auswendiglernen der Optionen lohnt sich nicht mehr, Wiederholungen (FSRS) trainieren das
  Rechnen statt das Wiedererkennen.
- Autor:innen müssen allgemein denken: Für die Werte ist sicherzustellen, dass das Ergebnis
  „schön“ bleibt (Bedingungen) und die Distraktoren für alle Werte falsch sind (Qualitätstest).
- Das Review prüft mehrere Varianten. Die Redaktionsansicht zeigt eine zufällige Variante mit
  Lösung und bietet „Andere Variante“.
- Statistiken (Lösungsquote, Schwierigkeit) beziehen sich auf die Vorlage, nicht auf einzelne
  Zahlen. Das ist gewollt, weil die Varianten gleich schwer sein sollen. Bedingungen halten zu
  schwere Ausreißer fern.
- Erhöht eine Vorlage ihre `version`, ändern sich auch die Varianten. Alte Versuche behalten
  `taskVersion` und `variant`.
