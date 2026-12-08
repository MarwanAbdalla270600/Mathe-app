# ADR-0008: Kompetenzmodell – Elo-artiges Rating pro Grundkompetenz, FSRS für Wiederholungen

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Wir wollen pro Schüler:in und Grundkompetenz schätzen, wie sicher sie beherrscht wird. Daraus leiten wir Stärken/Schwächen, Empfehlungen und eine **erklärbare** Matura-Bereitschaft ab. Aufgaben sind unterschiedlich schwer; Hinweise und Offline-Antworten sollen sauber einfließen.

## Entscheidung

### Mastery (Learning Analytics)

Wir verwenden ein **Elo-/Rasch-artiges Online-Modell**, wie es adaptive Lernsysteme seit Jahren nutzen:

- Jede Kompetenz hat pro Person ein Fähigkeitsrating θ, jede Teilaufgabe eine Schwierigkeit β.
- Die erwartete Lösungswahrscheinlichkeit ist `P = 1 / (1 + e^-(θ − β))`.
- Nach einer Antwort mit Ergebnis `s ∈ [0, 1]` (Teilpunkte, reduziert um 25 % pro benutztem Hinweis) gilt: `θ ← θ + K_θ · (s − P)` und `β ← β − K_β · (s − P)`.
- `K_θ` sinkt mit der Anzahl der Belege (Unsicherheit nimmt ab), `K_β` ist klein, damit Aufgabenschwierigkeiten stabil bleiben.
- Prüft eine Teilaufgabe mehrere Kompetenzen, wird die Aktualisierung gleichmäßig auf sie verteilt.
- Ergebnisse aus Prüfungssimulationen werden mit Faktor 1,5 gewichtet, da sie unter Prüfungsbedingungen entstehen.
- Startwert β: abgeleitet aus dem redaktionellen `difficulty` (1–5) und später aus echten Lösungsquoten kalibriert.
- Angezeigt wird die **Beherrschung** `p_c = P` für eine Aufgabe mittlerer Schwierigkeit (β = 0), dazu die Unsicherheit als „wenig Daten“-Hinweis.

### Matura-Bereitschaft

```
Abdeckung_c   = min(1, Belege_c / 3)
Bereitschaft  = Σ_c (Gewicht_c · p_c · Abdeckung_c) / Σ_c Gewicht_c
```

- Das Gewicht einer Kompetenz ergibt sich aus ihrem Anteil an den Punkten typischer Klausuren (konfigurierbar, zu Beginn gleichverteilt pro Inhaltsbereich).
- Berechnet pro Inhaltsbereich und gesamt. Liegen Simulationen der letzten 30 Tage vor, fließt deren Punkteanteil mit 30 % ein.
- In der UI steht immer, **woraus** sich der Wert zusammensetzt („Du hast 31 von 72 Grundkompetenzen geübt; in FA fehlen noch …“). Der Wert ist eine Orientierung und keine Notenprognose.

### Spaced Repetition (FSRS)

- Wir nutzen **FSRS** (Bibliothek `ts-fsrs`) **pro Kompetenz**, nicht pro Einzelaufgabe. So werden für Wiederholungen jeweils neue Aufgaben gezogen und nicht dieselbe auswendig gelernte Aufgabe.
- Die Bewertung wird aus dem Ergebnis abgeleitet: falsch → _Again_, richtig mit Hinweis → _Hard_, richtig → _Good_, schnell und richtig → _Easy_.

## Alternativen

- **Bayesian Knowledge Tracing (BKT):** etabliert, aber binär (gekonnt/nicht gekonnt), ohne Aufgabenschwierigkeit und mit vier Parametern pro Kompetenz, die man erst schätzen muss. Schwerer zu erklären.
- **Volles IRT (2PL/3PL), offline kalibriert:** präziser, braucht aber große Datenmengen vor dem Start. Wir können später darauf umsteigen, weil die Antwortdaten vollständig gespeichert werden.
- **Deep Knowledge Tracing:** Blackbox, nicht erklärbar und für Minderjährige ungeeignet zu begründen.

## Konsequenzen

- Das Modell funktioniert ab der ersten Antwort, ist in wenigen Zeilen testbar (`packages/domain/src/analytics`) und erklärbar.
- Parameter (K-Werte, Hinweis-Abzug, Gewichte) sind Konfiguration und werden mit echten Daten nachjustiert. Da alle Antworten gespeichert sind, kann das Modell jederzeit neu berechnet werden.
