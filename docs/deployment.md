# Deployment und Betrieb

MatheMaturaPilot läuft in Produktion als Docker-Compose-Stack auf **einem Server in der EU**
(ADR-0015). Das reicht für einige tausend aktive Lernende; wie man später skaliert, steht am Ende.

```text
Internet ──443──▶ caddy (TLS, HSTS) ──▶ web (nginx: SPA, CSP) ──/api──▶ api (Node/Hono) ──▶ postgres
                                                                         ▲
                                         migrate (einmalig: Migrationen + Inhalte)   backup (täglich pg_dump)
```

| Dienst     | Image                | Aufgabe                                                                     |
| ---------- | -------------------- | --------------------------------------------------------------------------- |
| `caddy`    | `caddy:2-alpine`     | TLS mit automatischen Let's-Encrypt-Zertifikaten, HSTS, Zugriffslog ohne IP |
| `web`      | `mmp-web` (nginx)    | Angular-SPA, Sicherheits-Header (CSP), Proxy `/api`, `/health` zur API      |
| `api`      | `mmp-api` (Node 24)  | REST-API, Auth (Better Auth), Hintergrundjobs                               |
| `migrate`  | `mmp-api`            | vor jedem Start: Migrationen und Inhalte (Aufgaben, Lernmodule) einspielen  |
| `postgres` | `postgres:18-alpine` | Datenbank, nur im internen Netz                                             |
| `backup`   | `postgres:18-alpine` | tägliche komprimierte Sicherung nach `BACKUP_DIR`, Aufbewahrung 14 Tage     |

## Voraussetzungen

- Server in der EU (z. B. 2 vCPU, 4 GB RAM, 40 GB SSD), Linux mit Docker Engine ≥ 27 und Compose.
- Domain mit A-/AAAA-Eintrag auf den Server; Ports 80 und 443 offen (Firewall sonst zu).
- SMTP-Zugang eines Anbieters mit Servern in der EU (für Anmelde- und Passwort-Mails).
- Auftragsverarbeitungsverträge (Art. 28 DSGVO) mit Hosting- und Mail-Anbieter.

## Erstinstallation

```bash
git clone <repo> mathe-app && cd mathe-app
cp infra/docker/.env.production.example .env.production
# ausfüllen: DOMAIN, POSTGRES_PASSWORD, AUTH_SECRET (je: openssl rand -hex 32), SMTP_*, MAIL_FROM, LEGAL_*
chmod 600 .env.production

docker compose -f infra/docker/docker-compose.prod.yml --env-file .env.production up -d --build
docker compose -f infra/docker/docker-compose.prod.yml --env-file .env.production logs -f migrate api
```

Danach `https://<DOMAIN>/health/ready` aufrufen; die Antwort muss `"status":"ok"` enthalten.

Die API **startet in Produktion nicht**, wenn die Konfiguration unsicher ist: Beispielwert in
`AUTH_SECRET`, URLs ohne `https`, fehlende Betreiberangaben (`LEGAL_OPERATOR`, `LEGAL_ADDRESS`,
`LEGAL_EMAIL`). Diese Angaben erscheinen in Impressum, Datenschutzerklärung und
Barrierefreiheitserklärung.

### Welche Aufgaben sind sichtbar?

Standard ist `CONTENT_VISIBLE_STATUSES=published`: Lernende sehen nur fachdidaktisch freigegebene
Aufgaben. Die Aufgaben stehen derzeit auf `status: review`. Bis sie geprüft und auf `published`
gesetzt sind, gibt es zwei Möglichkeiten:

- Aufgaben nach Durchsicht im YAML auf `status: published` setzen (empfohlen, auch schrittweise).
- Für einen Testbetrieb `CONTENT_VISIBLE_STATUSES=published,review` setzen.

## Updates

```bash
git pull
docker compose -f infra/docker/docker-compose.prod.yml --env-file .env.production up -d --build
```

`migrate` läuft bei jedem `up` erneut. Migrationen und Inhalts-Import sind idempotent; neue Aufgaben
aus der täglichen Erweiterung kommen so ohne weiteren Schritt in die Datenbank. Die API startet
erst, wenn `migrate` erfolgreich beendet ist.

Für reproduzierbare Stände `APP_VERSION` auf den Git-Tag setzen (die Images werden dann z. B. als
`mmp-api:v1.2.0` gebaut); zum Zurückrollen die vorige Version setzen und `up -d` ausführen.
Migrationen sind nur vorwärts gerichtet: vor einem Update mit neuen Migrationen eine Sicherung
ziehen (siehe unten).

## Sicherung und Wiederherstellung

Der Dienst `backup` schreibt täglich `mmp-JJJJMMTT-HHMM.sql.gz` nach `BACKUP_DIR` und löscht
Sicherungen, die älter als `BACKUP_KEEP_DAYS` (Standard 14) sind. Die Datenschutzerklärung sagt zu,
dass gelöschte Konten nach spätestens 30 Tagen auch aus Sicherungen verschwunden sind. Längere
Aufbewahrung braucht deshalb eine Anpassung der Erklärung.

**Wichtig:** Die Sicherungen zusätzlich verschlüsselt auf ein zweites System in der EU kopieren
(z. B. per `restic` oder `rclone` auf einen Objektspeicher), sonst gehen sie mit dem Server verloren.

Sofortige Sicherung:

```bash
docker compose -f infra/docker/docker-compose.prod.yml --env-file .env.production exec backup \
  sh -c 'pg_dump --no-owner | gzip > /backups/mmp-manuell-$(date +%Y%m%d-%H%M).sql.gz'
```

Wiederherstellung (überschreibt die Datenbank):

```bash
docker compose -f infra/docker/docker-compose.prod.yml --env-file .env.production stop api
gunzip -c backups/mmp-20270101-0300.sql.gz | docker compose -f infra/docker/docker-compose.prod.yml \
  --env-file .env.production exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -v ON_ERROR_STOP=1'
docker compose -f infra/docker/docker-compose.prod.yml --env-file .env.production start api
```

Die Wiederherstellung mindestens einmal pro Quartal auf einer Testinstanz üben.

## Überwachung

- **Erreichbarkeit:** externer Uptime-Check auf `https://<DOMAIN>/health/ready` (prüft auch die
  Datenbank), z. B. mit einem EU-Anbieter.
- **Logs:** JSON auf stdout (`docker compose logs`). Die API protokolliert Methode, Pfad, Status
  und Dauer, aber keine IP-Adressen und keine Inhalte. Caddy entfernt IP, Cookies und
  Authorization-Header aus dem Zugriffslog. Docker-Logrotation in `/etc/docker/daemon.json`
  einstellen (`"log-opts": {"max-size": "20m", "max-file": "5"}`).
- **Speicherplatz:** Datenbank-Volume und `BACKUP_DIR` beobachten.

## Login mit Google oder Microsoft (optional)

`GOOGLE_CLIENT_ID`/`_SECRET` bzw. `MICROSOFT_CLIENT_ID`/`_SECRET` setzen. Redirect-URI in der
Konsole des Anbieters: `https://<DOMAIN>/api/auth/callback/google` bzw. `/microsoft`. Vorher die
Datenschutzerklärung um den Anbieter ergänzen.

## KI-Tutor (optional)

Standardmäßig aus. Aktivieren nur nach Datenschutz-Folgenabschätzung: `AI_TUTOR_ENABLED=true` und
`ANTHROPIC_API_KEY`. Übertragen werden nur Aufgabentext und Frage (siehe Datenschutzerklärung).

## Checkliste vor dem Livegang

- [ ] `.env.production` vollständig, Rechte `600`, nicht im Repository
- [ ] Betreiberangaben (`LEGAL_*`) korrekt; Rechtstexte juristisch geprüft
- [ ] Auftragsverarbeitungsverträge mit Hosting- und Mail-Anbieter
- [ ] SMTP getestet (Registrierung mit echter Adresse, Mail kommt an, SPF/DKIM für die Absenderdomain)
- [ ] Aufgaben fachdidaktisch durchgesehen und auf `published` gesetzt (oder bewusst `published,review`)
- [ ] Notenschlüssel geprüft (`packages/content/exams`, derzeit Beispielwerte)
- [ ] Externe Kopie der Sicherungen eingerichtet, Wiederherstellung einmal geübt
- [ ] Uptime-Check eingerichtet
- [ ] Firewall: nur 22 (SSH, nur Schlüssel), 80, 443

## Später skalieren

- Mehrere API-Instanzen brauchen einen gemeinsamen Speicher für das Rate Limiting der API
  (`apps/api/src/shared/http/rate-limit.ts`, derzeit im Speicher); das Login-Rate-Limit liegt
  bereits in der Datenbank.
- Postgres auf einen verwalteten Dienst in der EU verlagern (`DATABASE_URL` anpassen, `postgres`
  und `backup` aus dem Stack nehmen).
- Die Images in einer Registry bauen (CI) statt auf dem Server.
