# ADR-0018: Getroffene Annahmen

- **Status:** Angenommen (wird fortgeschrieben)
- **Datum:** 2026-12-08

Wo die Anforderungen offen sind, haben wir folgende Annahmen getroffen. Jede kann durch einen eigenen ADR revidiert werden.

| #   | Annahme                                                                                                                          | Begründung                                                                                                  |
| --- | -------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| A1  | Produktname „MatheMaturaPilot“, Paket-Präfix `@mmp/`                                                                             | Aus der Aufgabenstellung übernommen                                                                         |
| A2  | Mindestalter 10 Jahre (5. Schulstufe), ab 14 Jahren eigene Einwilligung                                                          | Unterstufe ist im Umfang enthalten; § 4 Abs. 4 DSG                                                          |
| A3  | Die Grundkompetenz-Codes werden im Format `AG 2.1` geführt, Eingaben wie `ag2.1` werden normalisiert                             | Entspricht der Schreibweise im veröffentlichten Katalog                                                     |
| A4  | Die Inhalte des Grundkompetenzkatalogs (Beschreibungstexte) werden in eigenen Worten zusammengefasst und mit der Quelle verlinkt | Urheberrecht; die Codes selbst sind als Ordnungsschema frei verwendbar                                      |
| A5  | BHS-Typen: HTL, HAK, HUM (inkl. HLW), BAfEP; Cluster-Zuordnung folgt in Schritt 9                                                | Die Clusterstruktur der Angewandten Mathematik wird bei Schritt 9 aus den offiziellen Unterlagen übernommen |
| A6  | Zeitzone für Streaks, Tagesziele und Erinnerungen ist `Europe/Vienna`, pro Profil änderbar                                       | Zielgruppe in Österreich                                                                                    |
| A7  | Die erste Release unterstützt nur Deutsch (Österreich); i18n ist technisch vorbereitet                                           | Vorgabe `de-AT`                                                                                             |
| A8  | Node.js ≥ 24 LTS, lokal mit Node 26 getestet                                                                                     | Unterstützte Node-Versionen von Angular 22                                                                  |
| A9  | GitHub als Code-Hosting und CI                                                                                                   | `.github/workflows`; `infra/ci` enthält ergänzende Doku/Skripte                                             |
| A10 | Gastmodus über anonyme Konten (Better-Auth-Plugin `anonymous`), Übernahme bei Registrierung                                      | Fortschritt bleibt serverseitig erhalten, keine Sonderlogik für lokale Daten                                |
| A11 | Die mündliche Matura ist nicht im MVP                                                                                            | Laut Aufgabenstellung optional                                                                              |
