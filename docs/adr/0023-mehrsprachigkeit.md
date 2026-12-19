# ADR-0023: Oberfläche zweisprachig (Deutsch/Englisch) mit Übersetzungsdateien

- **Status:** Angenommen
- **Datum:** 2026-12-19

## Kontext

Alle Texte der Oberfläche standen fest im Code. Das erschwert Korrekturen, weil Texte über viele
Komponenten verstreut sind, und schließt Lernende aus, die lieber auf Englisch lesen, etwa
Austauschschüler:innen oder Schüler:innen mit anderer Erstsprache. Eine fertige Bibliothek wie
`@angular/localize` baut pro Sprache eine eigene Anwendung. Damit lässt sich die Sprache nicht
zur Laufzeit wechseln.

## Entscheidung

- **Übersetzungsdateien:** `apps/web/src/i18n/de.json` und `en.json`. Beide sind verschachtelt
  nach Bereichen (`nav`, `practice`, `sim`, `ui` …). Sie enthalten auch die Texte der
  UI-Bibliothek (`ui.*`), weil die Bibliothek nur zusammen mit der App ausgeliefert wird.
- **Laufzeit-Umschaltung:** Der Dienst `I18n` in `@mmp/ui` hält die Sprache als Signal. Die Pipe
  `t` und `i18n.t()` aktualisieren sich beim Umschalten von selbst. Seitentitel werden ebenfalls
  übersetzt (`TranslatedTitleStrategy`). Datum und Zahlen werden über `i18n.date()` und
  `i18n.number()` im Gebietsschema der Sprache formatiert (de-AT bzw. en-GB).
- **Sprachwahl:** Es zählt die gespeicherte Wahl (`localStorage` `mmp.lang`), sonst die
  Browsersprache. Ist sie nicht Englisch, wird Deutsch verwendet. Der Umschalter sitzt im
  Kopfbereich. `<html lang>` wird mitgesetzt.
- **Fallback:** Fehlt ein Text auf Englisch, wird Deutsch angezeigt, sonst der Schlüssel selbst.
  So fällt ein fehlender Text im Review auf.
- **Platzhalter und Mehrzahl:** Platzhalter werden als `{name}` geschrieben. Für die Mehrzahl
  gibt es Objekte `{ "one": …, "other": … }`, die über den Parameter `count` gewählt werden.
- **Prüfung:** `apps/web/scripts/check-i18n.mjs` läuft mit `pnpm lint`. Es prüft, dass de und en
  dieselben Schlüssel haben, dass kein englischer Text leer ist und dass jeder im Code verwendete
  Schlüssel existiert. Dynamische Schlüssel wie `'grade.' + n` werden über ihr Präfix geprüft.
- **Rechtstexte** stehen nicht in den JSON-Dateien, sondern sind je Sprache als eigener Block in
  `legal.pages.ts` geschrieben, weil es lange Fließtexte sind. Die englische Fassung trägt den
  Hinweis, dass nur die deutsche rechtsverbindlich ist.

## Bewusst (noch) nicht übersetzt

- **Aufgaben, Theorie, Kompetenzbeschreibungen:** Das sind Inhalte der Zentralmatura, und die
  ist auf Deutsch. Fachbegriffe sollen so geübt werden, wie sie in der Prüfung stehen.
- **Texte vom Server:** Fehlermeldungen der API, Begründungen der Note, Empfehlungen, Lernplan
  und Bereitschaftserklärungen bleiben vorerst deutsch. Der nächste Schritt dafür ist, dass die
  API Codes mit Parametern liefert statt fertiger Sätze, die der Client dann übersetzt. Die
  Alternative wäre `Accept-Language` auf dem Server.

## Konsequenzen

- Neue Oberflächentexte kommen immer als Schlüssel in beide Dateien. Die Prüfung in `pnpm lint`
  schlägt sonst fehl.
- E2E-Tests laufen mit `locale: 'de-AT'` und finden Elemente deshalb weiter über ihre deutschen
  Texte.
