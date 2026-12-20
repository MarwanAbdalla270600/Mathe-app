# Sicherheit und Datenschutz – technische Maßnahmen

Überblick über die umgesetzten Maßnahmen und offene Punkte. Hosting und Datenschutz-Grundsätze:
ADR-0015; Betrieb: [deployment.md](deployment.md).

## Konten und Anmeldung

- **Better Auth** mit E-Mail und Passwort; E-Mail-Bestätigung ist Pflicht.
- Passwörter: 10–128 Zeichen, gespeichert als **Argon2id**-Hash (`@node-rs/argon2`).
- Passwort-Reset-Links gelten 1 Stunde; nach einem Reset werden alle Sitzungen beendet.
- Sitzungs-Cookie `mmp.*`: `HttpOnly`, `SameSite=Lax`, in Produktion `Secure`; Laufzeit 30 Tage.
- Rollen (`student`, `editor`, `admin`) setzt nur der Server (`input: false`); Redaktions-Endpunkte
  prüfen die Rolle.
- Login-Rate-Limit von Better Auth, gespeichert in der Datenbank. Die Client-IP kommt aus
  `X-Real-IP`, das nginx selbst setzt (nicht vom Client fälschbar).

## HTTP-Schicht

- **CSRF:** `SameSite=Lax` plus Origin-Prüfung für alle schreibenden Anfragen
  (`apps/api/src/shared/http/origin-check.ts`). Nur Origins aus `CORS_ORIGINS` sind erlaubt.
- **CORS:** nur die eigene Web-Origin, mit Credentials.
- **Header:**
  - nginx setzt für die SPA eine strikte CSP: nur `'self'`, keine Fremd-Skripte, `frame-ancestors
'none'`. Dazu `nosniff`, `Referrer-Policy` und `Permissions-Policy`.
  - Die API setzt `secure-headers`.
  - Caddy setzt HSTS (1 Jahr).
- **Rate Limiting der API** (`rate-limit.ts`):
  - allgemein 300 Anfragen pro Minute;
  - teure oder sensible Endpunkte strenger: KI-Tutor, Datenexport, Konto löschen.
- **Eingaben:** Jede Route validiert Body, Query und Pfad mit Zod (OpenAPI-Schemas). Fehler kommen
  als RFC-9457-Problem-Details ohne Stacktrace.
- **Datenbank:** nur parametrisierte Abfragen über Drizzle ORM; Postgres ist im internen
  Docker-Netz ohne veröffentlichten Port.
- **Größenlimit:** Anfragen an die API sind am Proxy auf 1 MB begrenzt.

## Geheimnisse und Konfiguration

- Keine Geheimnisse im Repository: `.env*` ist ignoriert, nur Beispieldateien sind versioniert.
- Die API prüft die Umgebung beim Start (`apps/api/src/config/env.ts`). In Produktion bricht sie
  ab bei:
  - einem Beispielwert in `AUTH_SECRET`;
  - URLs ohne https;
  - fehlenden Betreiberangaben.
- Container laufen als unprivilegierter Benutzer (`USER node`). Das API-Image enthält nur
  Produktionsabhängigkeiten (`pnpm deploy --prod`).

## Datenschutz (DSGVO, DSG)

- **Datenminimierung:**
  - Geburtsjahr statt Datum.
  - Kein Tracking, keine Werbung, keine Fremd-Ressourcen; Schriften liegen lokal.
  - API- und Caddy-Logs enthalten keine IP-Adressen, Cookies oder Inhalte.
- **Betroffenenrechte im Profil:** Datenexport (JSON) und Kontolöschung (sofort, mit
  Passwortbestätigung).
- **Aufbewahrung:** Sicherungen werden nach 14 Tagen gelöscht; die Datenschutzerklärung sagt
  höchstens 30 Tage zu.
- **Hosting:** ausschließlich in der EU.
- **Optionale Dienste (Google-/Microsoft-Login, KI-Tutor):** standardmäßig aus. Der KI-Tutor
  überträgt nur Aufgabentext und Frage.
- **Altersgrenze:** Die Plattform richtet sich an Personen ab 14 Jahren (§ 4 Abs. 4 DSG).

## Abhängigkeiten

- CI prüft Lint, Typen und Tests; vor einem Release `pnpm audit --prod` ausführen.
- Für die Installation gilt eine Mindestwartezeit für neue Paketversionen (pnpm
  `minimumReleaseAge`, Schutz vor kompromittierten Releases). Ausnahmen stehen in
  `pnpm-workspace.yaml`.
- **Stand 19.12.2026:**
  - **Produktionsabhängigkeiten:** 1 Meldung, mittlere Schwere. `esbuild` ≤ 0.24 wird über
    `better-auth → drizzle-kit` mitinstalliert. Die Lücke betrifft nur den Entwicklungsserver von
    esbuild (`serve`), der zur Laufzeit nicht verwendet wird. Das Risiko ist akzeptiert, bis
    better-auth bzw. drizzle-kit die Abhängigkeit aktualisieren.
  - **Nur Entwicklung:** `minimatch` und `css-what` in Storybook bzw. Angular-Build-Werkzeugen.
    Sie kommen nicht in die ausgelieferten Artefakte. `http-proxy-middleware` und `terser` sind
    per Override auf gepatchte Versionen gehoben.

## Offene Punkte

- Externer Penetrationstest vor größerem Rollout.
- Rate Limiting der API bei mehreren Instanzen in einen gemeinsamen Speicher verlagern.
- Datenschutz-Folgenabschätzung vor Aktivierung des KI-Tutors.
- Juristische Prüfung der Rechtstexte.
