# Leitfaden für Aufgaben-Autor:innen

Dieser Leitfaden richtet sich an Lehrkräfte und Redakteur:innen, die Aufgaben für MatheMaturaPilot schreiben.

## 1. Urheberrecht – zuerst lesen

- **Schreibe ausschließlich eigene, originale Aufgaben.** Übernimm keine Aufgaben, Texte, Grafiken oder Zahlenbeispiele aus Schulbüchern, Lernheften, Websites oder Nachhilfeunterlagen, auch nicht leicht abgewandelt.
- Schulbücher und der SRDP-Aufgabenpool dienen **nur als Orientierung** für Themenumfang, Format und Niveau.
- **Offizielle SRDP-Aufgaben** dürfen nur übernommen werden, wenn ihre Lizenz das ausdrücklich erlaubt. Dann gilt `source: srdp`, die genaue Lizenz, eine Urheberangabe und der Link. Ist das nicht erlaubt, darf die Aufgabe nur verlinkt werden.
- Jede Aufgabe enthält `license.source`, `license.license` und `license.attribution`. Eigene Aufgaben stehen unter `CC-BY-SA-4.0` mit der Urheberangabe „MatheMaturaPilot-Redaktion“.

## 2. Datei anlegen

1. Datei unter `packages/content/tasks/<schultyp>/<bereich>/<id>.yaml` anlegen, z. B. `tasks/ahs/fa/fa-lineare-funktion-steigung-03.yaml`.
2. Erste Zeile für Autovervollständigung in VS Code (Erweiterung „YAML“ von Red Hat):
   ```yaml
   # yaml-language-server: $schema=../../../schema/task.schema.json
   ```
3. Vorlage: [`ag-lineare-gleichung-loesen-01.yaml`](../packages/content/tasks/ahs/ag/ag-lineare-gleichung-loesen-01.yaml).
4. Prüfen: `pnpm content:validate`.

**ID-Regeln:** Kleinbuchstaben, Ziffern und Bindestriche. Präfix ist der Inhaltsbereich, dann das Thema und eine laufende Nummer. Die ID ändert sich nie, auch nicht bei neuen Versionen.

## 3. Felder

| Feld                              | Pflicht | Beschreibung                                                                    |
| --------------------------------- | ------- | ------------------------------------------------------------------------------- |
| `id`, `version`, `status`         | ✓       | `status`: `draft` → `review` → `published` (→ `retired`)                        |
| `title`                           | ✓       | Kurzer, sachlicher Titel                                                        |
| `format`                          | ✓       | `AHS_TYP_1`, `AHS_TYP_2`, `BHS_TEIL_A`, `BHS_TEIL_B`, `SEK1`                    |
| `schoolTypes`, `schoolGrade`      | ✓       | Für wen und ab welcher Schulstufe                                               |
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

| `response.kind`             | SRDP-Entsprechung             | Besonderheiten                                                                                                        |
| --------------------------- | ----------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `multiple_choice`           | „1 aus 6“, „2 aus 5“          | `select` = Anzahl richtiger Optionen; `correct` muss genau so viele IDs enthalten                                     |
| `gap_fill`                  | Lückentext / Satzergänzung    | Pro Lücke meist 3 Optionen, genau eine richtig                                                                        |
| `matching`                  | Zuordnung                     | Mehr rechte als linke Optionen erschweren das Raten                                                                   |
| `math_input` _(gesperrt)_   | Offenes Format mit Ergebnis   | `answer` als LaTeX; geprüft wird **Gleichwertigkeit** (`\frac{30}{2}` = `15`). Bei Näherungswerten `tolerance` setzen |
| `open` _(gesperrt)_         | Begründen, Interpretieren     | `sampleAnswer` als Musterantwort; Bewertung per Selbsteinschätzung bzw. Lehrkraft                                     |
| `construction` _(gesperrt)_ | Graph zeichnen / Punkt setzen | `target` und `tolerance`                                                                                              |

## 5. Qualitätskriterien

- **Ein klarer Kompetenzbezug:** Jede Teilaufgabe prüft die angegebene(n) Grundkompetenz(en) und nichts Zusätzliches, das nicht ausgewiesen ist.
- **SRDP-Sprache:** Operatoren wie in der Matura („Berechnen Sie …“, „Geben Sie … an“, „Begründen Sie …“, „Kreuzen Sie die beiden zutreffenden Aussagen an“), Sie-Form in der Aufgabenstellung.
- **Eindeutigkeit:** Es gibt genau eine korrekte Lösung bzw. Lösungsmenge, und Rundungsvorgaben sind angegeben.
- **Plausible Distraktoren:** Falsche Optionen beruhen auf echten typischen Fehlern, nicht auf offensichtlichem Unsinn.
- **Typische Fehler:** Mindestens ein typischer Fehler mit Hinweis pro Teilaufgabe, wenn er vorhersehbar ist.
- **Realistische Kontexte** aus der Lebenswelt in Österreich (Euro, km/h, ÖBB, Wiener Linien, Schulalltag), aber ohne Markennamen in wertender Weise.
- **Barrierefreiheit:** Grafiken brauchen einen Alternativtext, der die mathematisch relevante Information enthält. Farbe darf nie die einzige Informationsquelle sein.
- **Formeln:** LaTeX in `$…$`; Dezimalkomma wie in Österreich (`{,}` in LaTeX: `3{,}5`).
- **Niveau:** `difficulty` ehrlich vergeben. Später kalibrieren die echten Lösungsquoten den Wert.

## 6. Review-Checkliste

- [ ] Originalität und Lizenz geprüft (keine Übernahme aus geschützten Quellen)
- [ ] Mathematisch korrekt; Lösung selbst nachgerechnet
- [ ] Kompetenz-Codes passen
- [ ] Bewertungsschlüssel ist eindeutig
- [ ] Hinweise verraten nicht sofort die Lösung
- [ ] Rechtschreibung (österreichisches Deutsch), Operatoren wie bei der SRDP
- [ ] `pnpm content:validate` ist grün
- [ ] `reviewers` ergänzt, `status: published`
