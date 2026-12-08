# ADR-0011: Offline-Lernen und Synchronisation

- **Status:** Angenommen
- **Datum:** 2026-12-08

## Kontext

Schüler:innen lernen im Bus, mit schlechtem Netz und auf mehreren Geräten. Antworten müssen offline möglich sein und später ohne Datenverlust synchronisiert werden.

## Entscheidung

- Die PWA cacht die App-Shell (Angular Service Worker) und **Aufgabenpakete** (veröffentlichte Versionen passend zum Profil) in IndexedDB.
- Antworten erhalten eine **im Client erzeugte UUIDv7** und landen in einer **Outbox** in IndexedDB. Die Synchronisation sendet sie als Batch an `POST /api/v1/practice/answers:sync`.
- Antworten sind **append-only**. Der Server speichert per `INSERT … ON CONFLICT (id) DO NOTHING`, Doppelsendungen sind dadurch harmlos. Es gibt keine Konflikte, weil keine bestehenden Daten überschrieben werden.
- **Abgeleiteter Zustand** (Mastery, Streak, Statistik) wird ausschließlich serverseitig aus den Antworten berechnet. Der Client zeigt bis zur Synchronisation eine lokale Vorschau.
- Für **veränderlichen Zustand** (Profil, Lernplan, Sitzungsfortschritt) nutzen wir eine Versionsnummer mit optimistischem Sperren. Bei einem Konflikt gewinnt der Server, und der Client übernimmt dessen Stand und informiert die Person.
- **Prüfungssimulationen** setzen eine Verbindung beim Start und bei der Abgabe voraus. Zwischenstände werden lokal und regelmäßig serverseitig gesichert. Die maßgebliche Zeit ist die Serverzeit.
- Für Streaks zählt der Client-Zeitstempel `submitted_at`, sofern er plausibel ist (nicht in der Zukunft und höchstens 7 Tage alt).

## Konsequenzen

- Robustes Offline-Verhalten ohne komplexe CRDTs.
- Das Datenmodell muss strikt zwischen Ereignissen (append-only) und abgeleitetem Zustand trennen.

## Nachtrag (Schritt 5)

- **Bewertung nur serverseitig:** Die Aufgaben-DTOs enthalten keine Lösungen (sonst könnte man sie im Netzwerk-Tab ablesen). Offline beantwortete Aufgaben werden deshalb erst beim Sync bewertet. Die Oberfläche zeigt „wird ausgewertet, sobald wieder eine Verbindung besteht“. Hinweise sind Teil des DTOs, ihre Nutzung meldet der Client mit (`hintsUsed`).
- Endpunkt: `POST /api/v1/practice/answers/sync` (statt `answers:sync`, weil `:` in Hono einen Pfadparameter einleitet).
- Funktionsgraphen werden vom Server als Stützstellen geliefert (`samples`). Der Browser braucht dafür keine Computer-Algebra und zeichnet Graphen auch offline.
- Die Outbox liegt bis Schritt 10 im `localStorage`, danach in IndexedDB.
