# Leitfaden für Aufgaben-Autor:innen

Dieser Leitfaden richtet sich an Lehrkräfte und Redakteur:innen, die Aufgaben für MatheMaturaPilot schreiben.

## 1. Urheberrecht – zuerst lesen

- **Schreibe ausschließlich eigene, originale Aufgaben.** Übernimm keine Aufgaben, Texte, Grafiken oder Zahlenbeispiele aus Schulbüchern, Lernheften, Websites oder Nachhilfeunterlagen, auch nicht leicht abgewandelt.
- Schulbücher und der SRDP-Aufgabenpool dienen **nur als Orientierung** für Themenumfang, Format und Niveau.
- **Offizielle SRDP-Aufgaben** dürfen nur übernommen werden, wenn ihre Lizenz das ausdrücklich erlaubt. Dann gilt `source: srdp`, die genaue Lizenz, eine Urheberangabe und der Link. Ist das nicht erlaubt, darf die Aufgabe nur verlinkt werden.
- Jede Aufgabe enthält `license.source`, `license.license` und `license.attribution`. Eigene Aufgaben stehen unter `CC-BY-SA-4.0` mit der Urheberangabe „MatheMaturaPilot-Redaktion“.

## 2. Datei anlegen

1. Datei unter `packages/content/tasks/<quelle>/<schultyp>/<bereich>/<id>.yaml` anlegen, z. B. `tasks/eigene/ahs/fa/fa-lineare-funktion-steigung-03.yaml`. Quellen: `eigene/` (Redaktion, inkl. `basis/`-Lernaufgaben), `srdp/` (SRDP-Aufgabenpool), `altmatura/` (Aufgaben aus Klausuren früherer Matura-Termine).
2. Erste Zeile für Autovervollständigung in VS Code (Erweiterung „YAML“ von Red Hat):
   ```yaml
   # yaml-language-server: $schema=../../../schema/task.schema.json
   ```
3. Vorlage: [`ag-lineare-gleichung-loesen-01.yaml`](../packages/content/tasks/eigene/ahs/ag/ag-lineare-gleichung-loesen-01.yaml).
4. Prüfen: `pnpm content:validate`.

**ID-Regeln:** Kleinbuchstaben, Ziffern und Bindestriche. Präfix ist der Inhaltsbereich, dann das Thema und eine laufende Nummer. Die ID ändert sich nie, auch nicht bei neuen Versionen.

## 3. Felder

| Feld                              | Pflicht | Beschreibung                                                                    |
| --------------------------------- | ------- | ------------------------------------------------------------------------------- |
| `id`, `version`, `status`         | ✓       | `status`: `draft` → `review` → `published` (→ `retired`)                        |
| `title`                           | ✓       | Kurzer, sachlicher Titel                                                        |
| `format`                          | ✓       | `AHS_TYP_1`, `AHS_TYP_2`, `BHS_TEIL_A`, `BHS_TEIL_B`                            |
| `schoolTypes`, `schoolGrade`      | ✓       | Für welche Schultypen; Schulstufe (9–13) nur als Einordnung                     |
| `difficulty`                      | ✓       | 1 (Grundlage) … 5 (anspruchsvoll, oberes Matura-Niveau)                         |
| `estimatedMinutes`                | ✓       | Realistische Bearbeitungszeit unter Prüfungsbedingungen                         |
| `aids`, `technology`              |         | Erlaubte Hilfsmittel; `technology: required`, wenn GeoGebra/TI-Nspire nötig ist |
| `context`                         |         | Einleitungstext bei mehrteiligen Aufgaben (Typ 2, BHS)                          |
| `subtasks[]`                      | ✓       | Mindestens eine Teilaufgabe, siehe unten                                        |
| `license`, `authors`, `reviewers` | ✓       | Veröffentlichte Aufgaben brauchen mindestens ein Review                         |

**Teilaufgabe (`subtasks[]`):** `label` (z. B. `a1`), `competences` (z. B. `['FA 2.3']`), `prompt`, `response`, `points`, `hints` (max. 3, vom kleinen Anstoß zum fast vollständigen Weg), `solution` (vollständiger Lösungsweg), `scoring` (Bewertungsschlüssel) und `typicalMistakes`.

## 4. Antwortformate

> **Nur Auswahlformate (ADR-0019):** Lernende tippen keine Ergebnisse ein. Rechenaufgaben werden als
> Single Choice (`multiple_choice` mit `select: 1`) mit dem richtigen Ergebnis und mindestens drei
> Distraktoren gestellt. Distraktoren möglichst aus den typischen Fehlern ableiten und diese per
> `match: <Options-ID>` verknüpfen. Begründen und Interpretieren: eine zutreffende und drei unzutreffende
> Aussagen. Der Qualitätstest erzwingt das.
>
> **Zeichenaufgaben (ADR-0024):** `construction` mit `mode: points | line | interval`, `tolerance`, `snap`
> (Raster) und optional `from` (Pfeil vom Startpunkt). Die Zeichenfläche ist die erste `function`-Abbildung
> der Teilaufgabe. „Graph skizzieren“ als Auswahl aus vier Graphen mit `caption: Graph 1` … `Graph 4`.
> Generator-Bausteine: `import/altmatura/grafik.py`.

| `response.kind`             | SRDP-Entsprechung             | Besonderheiten                                                                                                        |
| --------------------------- | ----------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `multiple_choice`           | „1 aus 6“, „2 aus 5“          | `select` = Anzahl richtiger Optionen; `correct` muss genau so viele IDs enthalten                                     |
| `gap_fill`                  | Lückentext / Satzergänzung    | Pro Lücke meist 3 Optionen, genau eine richtig                                                                        |
| `matching`                  | Zuordnung                     | Mehr rechte als linke Optionen erschweren das Raten                                                                   |
| `math_input` _(gesperrt)_   | Offenes Format mit Ergebnis   | `answer` als LaTeX; geprüft wird **Gleichwertigkeit** (`\frac{30}{2}` = `15`). Bei Näherungswerten `tolerance` setzen |
| `open` _(gesperrt)_         | Begründen, Interpretieren     | `sampleAnswer` als Musterantwort; Bewertung per Selbsteinschätzung bzw. Lehrkraft                                     |
| `construction` _(gesperrt)_ | Graph zeichnen / Punkt setzen | `target` und `tolerance`                                                                                              |

## 4a. Vorlagen statt fester Zahlen (ADR-0020)

Jede Aufgabe ist eine **Vorlage**. Bei jedem Üben werden neue Zahlen gezogen und die Optionen
daraus berechnet. **Keine fixen Zahlen** in Angabe und Optionen: Der Qualitätstest verlangt
mindestens 20 verschiedene Varianten.

```yaml
parameters:
  a: { int: [2, 9] } # ganze Zahl von 2 bis 9
  x: { int: [-12, 12], not: [0, 1] } # Lösung (vorab gewählt → „schönes“ Ergebnis)
  c: { int: [1, 20] }
  d: '= a * x + c' # abgeleitet
  ort: { pick: [Graz, Linz, Salzburg] }
constraints:
  - 'd != 0'
subtasks:
  - prompt: |-
      Gegeben ist die Gleichung $[[a]]x [[pm(c)]] = [[d]]$.

      Kreuzen Sie die Lösung an.
    response:
      kind: multiple_choice
      select: 1
      options:
        - { id: A, text: '$x = [[x]]$' } # richtig
        - { id: B, text: '$x = [[(d + c) / a]]$' } # Fehler: Vorzeichen beim Umformen
        - { id: C, text: '$x = [[d / a - c]]$' } # Fehler: falsche Reihenfolge
        - { id: D, text: '$x = [[-x]]$' }
      correct: [A]
    solution: '$[[a]]x = [[d - c]] \Rightarrow x = [[x]]$'
    typicalMistakes:
      - { match: B, description: Vorzeichenfehler, hint: '…' }
```

- **Rückwärts denken:** Zuerst die Lösung ziehen (`x`), dann die Angabe daraus berechnen. So bleiben
  Ergebnisse ganzzahlig oder „schön“. Sonst mit `constraints` absichern, z. B. `isInt(x)`.
- **Distraktoren = typische Fehler als Formel.** Gleich aussehende Optionen werden automatisch
  verworfen. Es lohnt sich trotzdem, Kollisionen mit `constraints` zu vermeiden, z. B. `a != 2`,
  wenn `2x` und `x²` sonst gleich wären.
- **Formatierung:**

  | Funktion                  | Ausgabe                                 |
  | ------------------------- | --------------------------------------- |
  | `[[x]]` / `[[num(x, 2)]]` | `2{,}5` (höchstens 2 Nachkommastellen)  |
  | `[[fix(x, 2)]]`           | `2{,}50`                                |
  | `[[txt(x)]]`              | `2,5` für Fließtext außerhalb von `$…$` |
  | `[[pm(b)]]`               | `+ 3` / `- 3`                           |
  | `[[coef(a)]]x`            | `x`, `-x`, `3x`                         |
  | `[[pmcoef(b)]]x`          | `+ x`, `- 3x`                           |
  | `[[frac(p, q)]]`          | gekürzter Bruch                         |

- **Verständnisaufgaben ohne Zahlen:** Optionen-Pool mit `draw`, z. B. 4 richtige und 6 falsche
  Aussagen, davon pro Variante `select: 2` richtige und `draw: 5` Optionen insgesamt. Kontexte
  lassen sich mit `pick` über Objekte variieren:
  `ctx: { pick: [{ name: Kerze, einheit: cm }, …] }` → `[[ctx.name]]`.
- **Abbildungen:** Zahlenfelder mit `{ calc: "2*a" }`, Funktionsterme als Text mit Platzhaltern.
  Jede Abbildung braucht eine `description` (Alternativtext). Verfügbare Arten:

  | `kind`      | Zweck                                                                                          |
  | ----------- | ---------------------------------------------------------------------------------------------- |
  | `function`  | Funktionsgraphen; `fill: [a, b]` färbt die Fläche unter dem Graphen (z. B. Normalverteilung)   |
  | `chart`     | Säulen-, Linien- und Kreisdiagramme                                                            |
  | `table`     | Tabellen (Zellen sind reiner Text, kein LaTeX)                                                 |
  | `tree`      | Baumdiagramme: `root` mit `children`, je Knoten `label` und Kantenbeschriftung `edge` in LaTeX |
  | `boxplot`   | ein oder mehrere Boxplots (`min`, `q1`, `median`, `q3`, `max`) auf gemeinsamer Achse           |
  | `histogram` | Histogramm mit beliebigen, auch ungleich breiten Klassen (`from`, `to`, `height`)              |

| `diagram` | geometrische Zeichnungen im gleichen Maßstab: `point`, `segment` (auch Pfeil), `polygon`, `circle`, `angle` (auch rechter Winkel), `text` |

Elemente einer Zeichnung haben `tone` (0–4, Farbe) und `dashed`; Beschriftungen stehen mit
`pos` (`n`, `ne`, … `c`) neben ihrem Ankerpunkt. Beispiele zeigt Storybook unter
„Lernen/Abbildungen“.

- **Ausprobieren:** `pnpm --filter @mmp/content test` erzeugt 150 Varianten je Aufgabe und
  meldet die erste fehlerhafte. Die Redaktionsansicht zeigt beliebige Varianten mit Lösung.

## 5. Qualitätskriterien

- **Ein klarer Kompetenzbezug:** Jede Teilaufgabe prüft die angegebene(n) Grundkompetenz(en) und nichts Zusätzliches, das nicht ausgewiesen ist.
- **SRDP-Sprache:** Operatoren wie in der Matura („Berechnen Sie …“, „Geben Sie … an“, „Begründen Sie …“, „Kreuzen Sie die beiden zutreffenden Aussagen an“), Sie-Form in der Aufgabenstellung.
- **Eindeutigkeit:** Es gibt genau eine korrekte Lösung bzw. Lösungsmenge, und Rundungsvorgaben sind angegeben.
- **Plausible Distraktoren:** Falsche Optionen beruhen auf echten typischen Fehlern, nicht auf offensichtlichem Unsinn.
- **Typische Fehler:** Mindestens ein typischer Fehler mit Hinweis pro Teilaufgabe, wenn er vorhersehbar ist.
- **Realistische Kontexte** aus der Lebenswelt in Österreich (Euro, km/h, ÖBB, Wiener Linien, Schulalltag), aber ohne Markennamen in wertender Weise.
- **Barrierefreiheit:** Grafiken brauchen einen Alternativtext, der die mathematisch relevante Information enthält. Farbe darf nie die einzige Informationsquelle sein.
- **Formeln:** LaTeX in `$…$`; Dezimalkomma wie in Österreich (`{,}` in LaTeX: `3{,}5`, Platzhalter formatieren automatisch).
- **Niveau:** `difficulty` ehrlich vergeben. Später kalibrieren die echten Lösungsquoten den Wert.

## 6. Review-Checkliste

- [ ] Originalität und Lizenz geprüft (keine Übernahme aus geschützten Quellen)
- [ ] Mathematisch korrekt; Lösung für **mehrere Varianten** nachgerechnet (Redaktion → „Andere Variante“)
- [ ] Kompetenz-Codes passen
- [ ] Bewertungsschlüssel ist eindeutig
- [ ] Hinweise verraten nicht sofort die Lösung
- [ ] Rechtschreibung (österreichisches Deutsch), Operatoren wie bei der SRDP
- [ ] `pnpm content:validate` ist grün
- [ ] `reviewers` ergänzt, `status: published`
