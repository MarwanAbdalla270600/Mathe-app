# Testserver

Hetzner-Server `5.222.0.163` (Ubuntu, 1 vCPU, 2 GB RAM + 2 GB Swap), erreichbar unter
**https://5-222-0-163.sslip.io**. Das Mailpit-Postfach liegt unter https://mail.5-222-0-163.sslip.io.
Beides ist mit Basic Auth geschützt (Zugangsdaten in `/opt/mmp/.env.test` am Server).

## Deployment

Jeder Push oder Merge auf den Branch **`test`** wird automatisch ausgerollt:
`mmp-deploy.timer` prüft jede Minute, ob `origin/test` einen neuen Commit hat, und führt dann
[`deploy.sh`](deploy.sh) aus. Es baut die Images am Server und startet die Container neu
(Migrationen und Aufgaben-Import laufen im `migrate`-Container). Ein Build dauert einige Minuten.

```sh
ssh root@5.222.0.163
journalctl -u mmp-deploy -f              # Deploy-Protokoll
FORCE=1 /opt/mmp/app/infra/test-server/deploy.sh   # Neuaufbau ohne neuen Commit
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
