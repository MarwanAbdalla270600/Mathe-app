# ADR-0006: Authentifizierung mit Better Auth, Cookie-Sessions und RBAC

- **Status:** Angenommen (teilweise abgelöst durch [ADR-0021](0021-fokus-zentralmatura.md))
- **Datum:** 2026-12-08

## Kontext

Wir brauchen Registrierung, Login, E-Mail-Bestätigung, Passwort-Reset, optional Google/Microsoft-Login (viele Schulen nutzen Microsoft 365) und Passkeys. Die Nutzer:innen sind großteils minderjährig, deshalb hat Sicherheit hohe Priorität.

## Entscheidung

- **Better Auth** als Bibliothek im API-Prozess, mit Drizzle-Adapter, Tabellen im Schema `identity`.
- **Server-seitige Sessions** über `HttpOnly`-, `Secure`- und `SameSite=Lax`-Cookies, keine Tokens im `localStorage`.
- Passwort-Hashing mit **Argon2id** (`@node-rs/argon2`, OWASP-Parameter) über die Hash-Konfiguration von Better Auth.
- **CSRF-Schutz:** Origin-Prüfung (Better Auth) plus `SameSite`; zustandsändernde Endpunkte nur per `POST/PUT/PATCH/DELETE`.
- **Rate Limiting** für Login, Registrierung und Passwort-Reset (Better-Auth-Rate-Limiter mit Postgres-Speicher).
- **RBAC:** Rollen `student`, `teacher`, `editor`, `admin`, `guardian`. Rechte sind im Code als Matrix Rolle → Berechtigung definiert, Ressourcen-Prüfungen (z. B. „Lehrkraft dieser Klasse“) erfolgen im Use Case.
- Plugins: E-Mail-Verifizierung, Social Login (Google, Microsoft Entra ID), Passkey, anonymer Gastmodus mit späterer Verknüpfung.

## Alternativen

- **Eigenbau:** fehleranfällig (Token-Handling, Timing-Angriffe, Reset-Flows).
- **Externer IdP (Auth0, Clerk):** Datenhaltung außerhalb der EU bzw. Auftragsverarbeitung mit Minderjährigendaten. Keycloak wäre DSGVO-tauglich, ist aber ein zusätzlicher Betriebsbaustein.

## Konsequenzen

- Auth-Daten liegen in unserer EU-Datenbank.
- Das Datenmodell von Better Auth bestimmt Teile des Schemas `identity`. Fachliche Profildaten liegen getrennt in `identity.profiles`.
