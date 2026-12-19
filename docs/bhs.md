# BHS Angewandte Mathematik und Unterstufe (Schritt 9)

## Kataloge

| Datei                  | Inhalt                                                                                        |
| ---------------------- | --------------------------------------------------------------------------------------------- |
| `curriculum/bhs.yaml`  | Teil A (A1–A5, gemeinsamer Kern) und Teil B je Cluster (`B-HTL`, `B-HAK`, `B-HUM`, `B-BAFEP`) |
| `curriculum/sek1.yaml` | Unterstufe (5.–8. Schulstufe): `S1-Z`, `S1-V`, `S1-G`, `S1-S`                                 |

Die Code-Konvention ist in ADR-0018 (A12) beschrieben. Teil-B-Kompetenzen tragen `cluster`.
Bei BHS-Schüler:innen zählen für Dashboard, Bereitschaft, Empfehlungen und Lernplan nur Teil A
und der eigene Cluster (`profile.bhsCluster`, sonst der Schultyp), siehe `scopeOf`.

## Simulationen

| Bauplan      | Inhalt                                                                           |
| ------------ | -------------------------------------------------------------------------------- |
| `bhs-mini`   | 5 Teil-A-Aufgaben aus A1–A5 und 1 Teil-B-Aufgabe aus dem eigenen Cluster, 50 min |
| `bhs-teil-a` | 10 Teil-A-Aufgaben, 60 min                                                       |
| `sek1-check` | 8 Unterstufen-Aufgaben, 25 min, wird allen angeboten                             |

Die Notenschlüssel `bhs-demo` und `sek1-demo` sind **Demo-Werte** (`official: false`).

## Unterstufe als Lückenschluss

Alle Lernenden sehen auf „Üben“ den Abschnitt „Grundlagen auffrischen“ und in der
Simulationsliste den Grundlagen-Check. Die Unterstufe fließt nicht in die Matura-Bereitschaft ein.

## Offene Punkte

- Teil B: je Cluster zwei Aufgaben. Für Simulationen mit mehreren Teil-B-Aufgaben braucht es
  mehr Inhalte. HTL 1 und HTL 2 sind noch nicht getrennt.
- Katalog und Notenschlüssel vor jedem Schuljahr mit den Veröffentlichungen auf matura.gv.at
  abgleichen.
