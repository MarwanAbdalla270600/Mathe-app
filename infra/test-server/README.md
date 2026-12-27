# Testserver und CI/CD

Hier steht alles, was für den Testserver und die Pipelines eingerichtet wurde: was wo läuft,
wie ein Deployment abläuft und was im Fehlerfall zu tun ist.

- **App:** https://5-222-0-163.sslip.io (öffentlich, für Suchmaschinen gesperrt)
- **Mailpit-Postfach:** https://mail.5-222-0-163.sslip.io (Basic Auth, Zugangsdaten in `/opt/mmp/.env.test`)
- **Demo-Konten:** nur Schüler-Konten aus dem Seed (`SEED_DEMO_ACCOUNTS=students`), keine Editor- oder Admin-Konten
- **Server:** Hetzner, IP `5.222.0.163`, Zugang `ssh root@5.222.0.163`, nur per SSH-Schlüssel

## Überblick

```
 git push origin main ──► GitHub Actions „CI“ ──► prüft nur, deployt nichts
 git push origin test ──► GitHub Actions „Deploy Testserver“
                              1. verify: Lint, Typecheck, Tests, Inhalte
                              2. deploy: ssh root@5.222.0.163 "<commit>"
                                           │  (Deploy-Schlüssel, erzwungener Befehl)
                                           ▼
                              /usr/local/bin/mmp-deploy-ssh  ──►  deploy.sh
                                 git checkout <commit> → docker compose build → up -d
                                 → Caddy neu erstellen → warten auf /health/ready
```

Übliche Arbeitsweise: auf `main` entwickeln und, wenn ein Stand auf den Testserver soll,
`git push origin main:test` (oder einen PR nach `test` mergen).

## GitHub Actions

### CI ([`.github/workflows/ci.yml`](../../.github/workflows/ci.yml))

Läuft bei jedem Push auf `main` und bei jedem Pull Request. Ein neuer Lauf bricht den alten auf
demselben Branch ab.

| Job                        | Inhalt                                                                                                                                                                                                                |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `verify`                   | `pnpm format:check`, `turbo run lint typecheck test build --affected` (nur betroffene Pakete), `pnpm content:validate`                                                                                                |
| `E2E und Barrierefreiheit` | Postgres und Mailpit als Service-Container, Migration und Seed, API-Integrationstests, API und Web im Dev-Modus starten, Playwright-Tests mit axe-Prüfung. Bei Fehlern wird der Report 7 Tage als Artefakt aufbewahrt |
| `Produktions-Images bauen` | baut `api.Dockerfile` und `web.Dockerfile` und prüft `docker-compose.prod.yml`                                                                                                                                        |

`pnpm content:validate` baut zuerst das Paket `@mmp/content`, weil der Validator aus `dist/` läuft.

### Deploy Testserver ([`.github/workflows/deploy-test.yml`](../../.github/workflows/deploy-test.yml))

Läuft bei jedem Push auf `test` oder von Hand (Actions → Deploy Testserver → _Run workflow_).

- **Reihenfolge:** `concurrency: deploy-test` mit `cancel-in-progress: false`, also laufen Deployments immer nacheinander und werden nie mittendrin abgebrochen.
- **`verify`:** Lint, Typecheck, Unit-Tests und Inhaltsvalidierung. Schlägt etwas fehl, wird nicht deployt.
- **`deploy`:**
  - läuft in der GitHub-Environment **`test`**; der Link zur App erscheint direkt im Lauf
  - schreibt das Secret `TEST_SSH_KEY` nach `~/.ssh/deploy`
  - pinnt den Hostschlüssel des Servers fest in `known_hosts` (Schutz vor Man-in-the-Middle)
  - ruft `ssh root@5.222.0.163 "$GITHUB_SHA"` auf; das komplette Server-Protokoll steht danach im Actions-Log
- **E2E:** Die E2E-Tests laufen hier nicht, nur in der CI auf `main`.

### Einstellungen in GitHub

| Was                   | Wo                                         | Wert                                                                                            |
| --------------------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------- |
| Secret `TEST_SSH_KEY` | Settings → Secrets and variables → Actions | privater Ed25519-Schlüssel (Kommentar `github-actions-deploy-test`), nur bei GitHub gespeichert |
| Environment `test`    | Settings → Environments                    | wird beim ersten Deploy automatisch angelegt                                                    |
| Branch `test`         | –                                          | Deploy-Branch                                                                                   |

Lokal ist die GitHub CLI (`gh`) installiert und angemeldet. Nützliche Befehle:

```sh
gh run list --limit 5                 # letzte Läufe
gh run watch <id> --exit-status       # Lauf live verfolgen
gh run view <id> --log-failed         # nur die fehlgeschlagenen Schritte
gh workflow run "Deploy Testserver" --ref test   # Deployment von Hand starten
```

## Der Server

### System

- **Hardware/OS:** Ubuntu 26.04 LTS, 1 vCPU, 1,9 GB RAM, 38 GB Platte.
- **Swap:** 2 GB als `/swapfile`, eingetragen in `/etc/fstab`. Der Build auf dem Server braucht den Swap.
- **Docker:** Engine und Compose-Plugin aus dem offiziellen Docker-Repository.
- **Firewall (ufw):** nur 22/tcp (SSH), 80/tcp, 443/tcp und 443/udp (HTTP/3) sind offen. Postgres, API und Mailpit haben keinen öffentlichen Port.
- **fail2ban:** sperrt IPs nach wiederholten fehlgeschlagenen SSH-Logins.
- **Updates:** `unattended-upgrades` installiert Sicherheitsupdates automatisch.
- **SSH-Härtung** in `/etc/ssh/sshd_config.d/10-hardening.conf`:
  ```
  PasswordAuthentication no
  KbdInteractiveAuthentication no
  PermitRootLogin prohibit-password
  ```
  Das Root-Passwort wurde bei der Einrichtung neu gesetzt; Login ist trotzdem nur per Schlüssel möglich.

### SSH-Schlüssel (`/root/.ssh/authorized_keys`)

1. **Persönlicher Schlüssel** des Entwicklers: voller Zugang.
2. **Deploy-Schlüssel** `github-actions-deploy-test`: darf nur einen einzigen Befehl ausführen.
   ```
   command="/usr/local/bin/mmp-deploy-ssh",no-port-forwarding,no-agent-forwarding,no-X11-forwarding,no-pty ssh-ed25519 … github-actions-deploy-test
   ```
   [`mmp-deploy-ssh`](mmp-deploy-ssh) (Kopie unter `/usr/local/bin/`) nimmt nur einen 40-stelligen
   Commit-Hash an und startet damit `deploy.sh`. Ein gestohlener Schlüssel kann also nur einen
   Commit aus diesem Repository ausrollen, sonst nichts.

### Verzeichnisse

| Pfad                            | Inhalt                                                                            |
| ------------------------------- | --------------------------------------------------------------------------------- |
| `/opt/mmp/app`                  | Klon dieses (öffentlichen) Repositorys, steht auf dem zuletzt ausgerollten Commit |
| `/opt/mmp/.env.test`            | Geheimnisse und Einstellungen (Rechte `600`, **nicht** im Repository)             |
| `/opt/mmp/deployed-commit`      | zuletzt erfolgreich ausgerollter Commit                                           |
| `/opt/mmp/deploy.lock`          | Sperre, damit nie zwei Deployments gleichzeitig laufen (`flock`)                  |
| `/opt/mmp/backups`              | tägliche Datenbank-Sicherungen `mmp-JJJJMMTT-HHMM.sql.gz`                         |
| `/opt/mmp/first-deploy.log`     | Protokoll der Ersteinrichtung                                                     |
| `/usr/local/bin/mmp-deploy-ssh` | erzwungener Befehl für den Deploy-Schlüssel                                       |

### `/opt/mmp/.env.test`

Die Variablen stehen hier nur mit Namen. Die Werte gibt es ausschließlich am Server.

| Variable                                                            | Bedeutung                                                                                                                 |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `DOMAIN`                                                            | `5-222-0-163.sslip.io`; sslip.io löst den Namen auf die IP auf, Caddy holt dafür automatisch ein Let's-Encrypt-Zertifikat |
| `POSTGRES_USER`, `POSTGRES_DB`, `POSTGRES_PASSWORD`                 | Datenbank                                                                                                                 |
| `AUTH_SECRET`                                                       | Signaturschlüssel für better-auth (zufällig erzeugt)                                                                      |
| `AUTH_REQUIRE_EMAIL_VERIFICATION`                                   | `true` (Standard): Registrierung mit Bestätigungsmail. `false`: neue Konten gelten sofort als bestätigt, keine Mail       |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `MAIL_FROM` | E-Mail-Versand; derzeit `mailpit:1025` ohne Anmeldung                                                                     |
| `BACKUP_DIR`, `BACKUP_KEEP_DAYS`                                    | `/opt/mmp/backups`, 7 Tage                                                                                                |
| `CONTENT_VISIBLE_STATUSES`                                          | `published,review`: auch Aufgaben im Review sind sichtbar                                                                 |
| `LEGAL_*`                                                           | Platzhalter für das Impressum                                                                                             |
| `LOG_LEVEL`, `AI_TUTOR_ENABLED`                                     | Logging, KI-Tutor aus                                                                                                     |
| `BASIC_AUTH_USER`, `BASIC_AUTH_HASH`                                | Zugang zum Mailpit-Postfach (bcrypt-Hash)                                                                                 |

Wer eine Variable ändert, muss die Container mit dieser Datei neu starten (siehe [Befehle](#befehle)).
Ein neuer Basic-Auth-Hash lässt sich so erzeugen:
`docker run --rm caddy:2 caddy hash-password --plaintext '<passwort>'`.

### Admin-Konto

Ein Admin-Konto sieht im Aufgabenpool alle Aufgaben aller Schultypen und unter `/admin/konten`
alle Konten (Rolle ändern, E-Mail bestätigen, löschen). Anlegen oder hochstufen – das Passwort
nur in der Shell, nie im Repository:

```sh
dc exec -e ADMIN_EMAIL=admin@… -e ADMIN_PASSWORD='…' api node dist/scripts/create-admin.js
```

Ein bestehendes Konto behält sein Passwort; mit `-e ADMIN_RESET_PASSWORD=true` wird es neu gesetzt.

### Container

Grundlage ist [`docker-compose.prod.yml`](../docker/docker-compose.prod.yml), ergänzt durch
[`docker-compose.test.yml`](../docker/docker-compose.test.yml). Projektname: `mathe-matura-pilot-prod`.

| Dienst     | Aufgabe                                                                                                                                                    |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `postgres` | Datenbank (Volume `postgres-data`)                                                                                                                         |
| `migrate`  | läuft bei jedem Start einmal: Migrationen, Aufgaben-Import, Schüler-Demo-Konten; nicht mehr im Repository vorhandene Aufgaben werden auf `retired` gesetzt |
| `api`      | Hono-API (Port 3000, nur intern)                                                                                                                           |
| `web`      | Angular-App hinter nginx (Port 80, nur intern)                                                                                                             |
| `caddy`    | TLS, HTTP/3, Weiterleitung; nutzt [`Caddyfile.test`](../docker/Caddyfile.test)                                                                             |
| `mailpit`  | fängt alle ausgehenden Mails ab (SMTP 1025 intern, Weboberfläche nur über Caddy)                                                                           |
| `backup`   | `pg_dump` alle 24 Stunden nach `/opt/mmp/backups`; ältere Sicherungen werden nach `BACKUP_KEEP_DAYS` gelöscht                                              |

Unterschiede zu [`Caddyfile`](../docker/Caddyfile) (Produktion) in `Caddyfile.test`:

- `X-Robots-Tag: noindex, nofollow` für alle Antworten
- zusätzliche Site `mail.{$DOMAIN}` für Mailpit, mit Basic Auth
- die App selbst ist ohne Anmeldung erreichbar

### Ablauf von [`deploy.sh`](deploy.sh)

1. Sperre `/opt/mmp/deploy.lock` holen (wartet bis zu 1 Stunde auf ein laufendes Deployment).
2. `git fetch origin test` und den gewünschten Commit holen; ohne `TARGET` wird der neueste Stand von `origin/test` genommen.
3. `git checkout --force <commit>`.
4. `docker compose build --pull`: Die Images werden auf dem Server gebaut. Das dauert mit 1 vCPU etwa 3–6 Minuten.
5. `docker compose up -d --remove-orphans`. Dabei läuft `migrate` vor dem Start der API.
6. `caddy` mit `--force-recreate` neu erstellen. Der Caddyfile ist als Einzeldatei gemountet, und nach `git checkout` zeigt der Mount sonst weiter auf die alte Datei.
7. Bis zu 3 Minuten auf `GET /health/ready` der API warten, dann den Commit in `/opt/mmp/deployed-commit` schreiben und alte Images (älter als 72 Stunden) löschen.
8. Wird die API nicht bereit: die letzten Logs von `migrate` und `api` ausgeben und mit Fehler enden. Der Actions-Lauf wird dann rot.

## Befehle

Am Server (`ssh root@5.222.0.163`) zuerst:

```sh
cd /opt/mmp/app/infra/docker
alias dc='docker compose -f docker-compose.prod.yml -f docker-compose.test.yml --env-file /opt/mmp/.env.test'
```

| Aufgabe                                     | Befehl                                                                                                    |
| ------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| Status                                      | `dc ps`                                                                                                   |
| Logs verfolgen                              | `dc logs -f api` (oder `migrate`, `caddy`, `web`, `postgres`)                                             |
| Neuesten Stand von `test` ausrollen         | `/opt/mmp/app/infra/test-server/deploy.sh`                                                                |
| Bestimmten Commit ausrollen (auch Rollback) | `TARGET=<sha> /opt/mmp/app/infra/test-server/deploy.sh`                                                   |
| Nach Änderung an `.env.test`                | `dc up -d --force-recreate`                                                                               |
| Datenbank-Konsole                           | `dc exec postgres psql -U mmp mmp`                                                                        |
| Sofortige Sicherung                         | `dc exec -T postgres pg_dump -U mmp --no-owner mmp \| gzip > /opt/mmp/backups/manuell-$(date +%F).sql.gz` |
| Welcher Commit läuft?                       | `cat /opt/mmp/deployed-commit`                                                                            |
| Speicher/Platte                             | `free -h`, `df -h /`, `docker system df`                                                                  |

**Rollback:** Am einfachsten setzt man `test` auf einen alten Commit zurück
(`git push --force origin <sha>:test`). Alternativ rollt man den Commit direkt am Server mit
`TARGET=<sha> …/deploy.sh` aus. Datenbank-Migrationen werden dabei nicht zurückgedreht.

**Sicherung einspielen** (überschreibt die Testdatenbank):

```sh
dc stop api
gunzip -c /opt/mmp/backups/mmp-JJJJMMTT-HHMM.sql.gz | dc exec -T postgres psql -U mmp -d mmp -v ON_ERROR_STOP=1 \
  -c 'DROP SCHEMA public CASCADE; CREATE SCHEMA public;' -f -
dc up -d
```

## Fehlerbehebung

| Symptom                              | Ursache / Lösung                                                                                                                                         |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Deploy-Lauf rot im Schritt `verify`  | Lint, Typecheck, Tests oder Inhaltsvalidierung schlagen fehl. Lokal mit `pnpm turbo run lint typecheck test` und `pnpm content:validate` nachstellen     |
| `Secret TEST_SSH_KEY fehlt`          | Secret in GitHub neu anlegen (siehe [Deploy-Schlüssel erneuern](#deploy-schlüssel-erneuern))                                                             |
| `Host key verification failed`       | Server wurde neu installiert und hat einen neuen Hostschlüssel. Neuen Schlüssel mit `ssh-keyscan -t ed25519 5.222.0.163` holen und im Workflow eintragen |
| `Erwartet: 40-stelliger Commit-Hash` | Der Deploy-Schlüssel wurde ohne Commit benutzt; das ist gewollt                                                                                          |
| „API wurde nicht bereit“             | Die Logs im Actions-Lauf zeigen den Grund, meist eine fehlgeschlagene Migration oder ein ungültiger Inhalt im `migrate`-Container                        |
| Änderung am Caddyfile wirkt nicht    | `dc up -d --force-recreate --no-deps caddy` (passiert beim Deploy automatisch)                                                                           |
| Build bricht ab (Out of Memory)      | Swap prüfen (`swapon --show`), `docker builder prune -af`                                                                                                |
| Platte voll                          | `docker system prune -af`, alte Sicherungen löschen                                                                                                      |
| Kein Zertifikat / TLS-Fehler         | `dc logs caddy`; Ports 80 und 443 müssen offen sein (`ufw status`)                                                                                       |

## Deploy-Schlüssel erneuern

```sh
ssh-keygen -t ed25519 -N '' -C github-actions-deploy-test -f /tmp/deploy   # lokal
gh secret set TEST_SSH_KEY < /tmp/deploy                                    # privat → GitHub
# öffentlichen Teil am Server in /root/.ssh/authorized_keys eintragen, die alte Zeile ersetzen:
#   command="/usr/local/bin/mmp-deploy-ssh",no-port-forwarding,no-agent-forwarding,no-X11-forwarding,no-pty <Inhalt von /tmp/deploy.pub>
rm /tmp/deploy /tmp/deploy.pub
```

## Server neu aufsetzen

Die Schritte entsprechen der ursprünglichen Einrichtung:

1. Ubuntu-Server bei Hetzner anlegen und den persönlichen SSH-Schlüssel hinterlegen.
2. System einrichten:
   - Pakete: `apt update && apt full-upgrade`, dann `apt install ufw fail2ban unattended-upgrades git`
   - Swap: 2 GB unter `/swapfile` anlegen und in `/etc/fstab` eintragen
   - SSH: `10-hardening.conf` (siehe oben) anlegen und `systemctl reload ssh`
   - Firewall: `ufw allow OpenSSH && ufw allow 80/tcp && ufw allow 443 && ufw enable`
3. Docker aus dem offiziellen Repository installieren (`docker-ce`, `docker-compose-plugin`).
4. App vorbereiten:
   - Repository klonen: `git clone <repo-url> /opt/mmp/app`
   - `/opt/mmp/.env.test` mit den Variablen von oben anlegen; Geheimnisse mit `openssl rand -base64 48` erzeugen, dann `chmod 600`
5. Deploy-Zugang einrichten:
   - `install -m 755 /opt/mmp/app/infra/test-server/mmp-deploy-ssh /usr/local/bin/`
   - Deploy-Schlüssel eintragen (siehe [Deploy-Schlüssel erneuern](#deploy-schlüssel-erneuern))
   - neuen Hostschlüssel im Workflow `deploy-test.yml` eintragen
6. Ersten Stand ausrollen: `/opt/mmp/app/infra/test-server/deploy.sh`.

## Offene Punkte

- **Echte E-Mails:** Mails landen derzeit in Mailpit. Für echte Mails müssen in `.env.test` die
  SMTP-Daten eines Anbieters stehen, z. B. ein Gmail-App-Passwort oder Brevo. Danach kann der
  Dienst `mailpit` samt der Site `mail.{$DOMAIN}` entfallen.
