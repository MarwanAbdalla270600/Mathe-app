# ADR-0021: Fokus Zentralmatura – nur Schülerkonten, Schultyp statt Schulstufe

- **Status:** Angenommen
- **Datum:** 2026-12-19
- **Löst teilweise ab:** ADR-0006 (Rollen), ADR-0015 (Elternzustimmung, Lehrkräfte), ADR-0018 (A2, A12 für die Unterstufe)

## Kontext

Die Plattform deckte bisher die 5. bis 13. Schulstufe ab, mit Lehrer- und Elternkonten, Klassen,
Aufträgen und einem Unterstufenkatalog. Im Test zeigte sich:

- Die Lehrpläne der einzelnen Schulen unterscheiden sich stark. Eine Auswahl nach Schulstufe
  passt deshalb selten zu dem, was tatsächlich gerade im Unterricht dran ist (z. B. bekamen
  Unterstufen-Profile in der Mini-Klausur quadratische Funktionen).
- Die Zentralmatura ist dagegen für alle gleich: AHS mit Typ 1 und Typ 2, BHS mit Teil A und
  Teil B je Cluster.
- Lehrer-, Eltern- und Klassenfunktionen machen die Oberfläche unübersichtlich und bringen für
  die Kernaufgabe, die Vorbereitung auf die Matura, keinen Nutzen.

## Entscheidung

- Zielgruppe sind **Schüler:innen im Maturajahr**, die sich auf die schriftliche Zentralmatura
  in Mathematik vorbereiten.
- **Rollen:** `student` ist die einzige Rolle, die man selbst registrieren kann. `editor` und
  `admin` bleiben für die Redaktion. Sie werden nur intern vergeben. Die Rollen `teacher` und
  `guardian` entfallen. Bestehende Konten mit diesen Rollen werden zu `student` (Migration
  `0007_matura_fokus`).
- **Profil:** nur der **Schultyp** (AHS, HTL, HAK, HUM, BAfEP), ein optionaler Maturatermin und
  Ziele. Schulstufe, Geburtsjahr und ein separater BHS-Cluster entfallen. Der Cluster für Teil B
  folgt aus dem Schultyp (`bhsClusterOf`).
- **Alter:** Mit der Registrierung bestätigt man, mindestens 14 Jahre alt zu sein. Damit willigt
  man selbst ein (§ 4 Abs. 4 DSG). Der Ablauf zur Elternzustimmung entfällt.
- **Entfernt:** der Classroom-Context (Klassen, Beitrittscodes, Aufträge, Übungsmodus
  `assignment`), der Unterstufenkatalog `SEK1` samt Aufgaben, Bauplan und Notenschlüssel, die
  Rate-Limits für Klassencodes und Eltern-Mails sowie diese Daten im Datenexport.
- Simulationen und Empfehlungen richten sich nur nach der Prüfung des Schultyps (AHS oder BHS),
  bei BHS nach Teil A und dem eigenen Cluster.

## Alternativen

- **Schulstufe behalten und die Aufgaben nach Stufe filtern:** Das scheitert an den
  unterschiedlichen Lehrplänen. Die Pflege wäre für jede Stufe sehr aufwendig.
- **Klassen nur ausblenden:** Toter Code und Daten, für die wir trotzdem Löschpflichten und
  Datenschutzerklärungen pflegen müssten.

## Konsequenzen

- Onboarding, Profil und Rechte werden deutlich einfacher, und die Angriffsfläche wird kleiner
  (keine Eltern-Mails, keine Beitrittscodes).
- Wer Grundlagen nachholen muss, lernt sie über die Theorie und die leichten Einstiegsaufgaben
  der jeweiligen Grundkompetenz, nicht über einen eigenen Unterstufenkatalog.
- Die Migration ist destruktiv: Klassen, Aufträge und Elternzustimmungen werden gelöscht.
