# Testserver

Hetzner-Server `5.222.0.163` (Ubuntu, 1 vCPU, 2 GB RAM + 2 GB Swap), erreichbar unter
**https://5-222-0-163.sslip.io**. Das Mailpit-Postfach liegt unter https://mail.5-222-0-163.sslip.io.
Beides ist mit Basic Auth geschützt (Zugangsdaten in `/opt/mmp/.env.test` am Server).

## Deployment

Jeder Push oder Merge auf den Branch **`test`** startet in GitHub Actions den Workflow
[„Deploy Testserver“](../../.github/workflows/deploy-test.yml):

1. **Prüfen:** Lint, Typecheck, Unit-Tests und Inhaltsvalidierung. Schlägt etwas fehl, wird nicht deployt.
2. **Ausrollen:** Per SSH mit dem Deploy-Schlüssel (Secret `TEST_SSH_KEY`) auf den Server. Der
   Schlüssel darf dort nur `/usr/local/bin/mmp-deploy-ssh <commit>` ausführen
   (erzwungener Befehl in `authorized_keys`), das [`deploy.sh`](deploy.sh) startet: Images am
   Server bauen, Container neu starten (Migrationen und Aufgaben-Import im `migrate`-Container),
   warten bis die API bereit ist. Das ganze Protokoll steht im Actions-Lauf.

Von Hand: GitHub → Actions → Deploy Testserver → _Run workflow_, oder am Server:

```sh
ssh root@5.222.0.163
/opt/mmp/app/infra/test-server/deploy.sh             # neuesten Stand von origin/test ausrollen
cd /opt/mmp/app/infra/docker && docker compose -f docker-compose.prod.yml -f docker-compose.test.yml \
  --env-file /opt/mmp/.env.test logs -f api
```

## Aufbau am Server

| Pfad                       | Inhalt                                              |
| -------------------------- | --------------------------------------------------- |
| `/opt/mmp/app`             | Klon dieses Repositorys (Branch `test`)             |
| `/opt/mmp/.env.test`       | Geheimnisse und Einstellungen (nicht im Repository) |
| `/opt/mmp/deployed-commit` | zuletzt ausgerollter Commit                         |

Konfiguration: [`docker-compose.test.yml`](../docker/docker-compose.test.yml) ergänzt
`docker-compose.prod.yml` um Mailpit, Basic Auth ([`Caddyfile.test`](../docker/Caddyfile.test)),
Demo-Konten und sichtbare Aufgaben im Status `review`.

Härtung: SSH nur mit Schlüssel, Firewall (ufw: 22, 80, 443), fail2ban, automatische
Sicherheitsupdates.
