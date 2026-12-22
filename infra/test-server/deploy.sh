#!/usr/bin/env bash
# Rollt einen Commit des Branches `test` aus. Aufgerufen von GitHub Actions
# (.github/workflows/deploy-test.yml) über SSH; der Deploy-Schlüssel darf am Server nur
# /usr/local/bin/mmp-deploy-ssh ausführen, das diesen Skript mit TARGET=<Commit> startet.
#   TARGET=<sha> /opt/mmp/app/infra/test-server/deploy.sh   # von Hand ausrollen
#   /opt/mmp/app/infra/test-server/deploy.sh                # neuesten Stand von origin/test
set -euo pipefail
BRANCH=${BRANCH:-test}
APP=/opt/mmp/app
ENV_FILE=/opt/mmp/.env.test
STATE=/opt/mmp/deployed-commit
exec 9>/opt/mmp/deploy.lock
echo "Warte auf laufende Deployments …"
flock -w 3600 9

cd "$APP"
git fetch --quiet origin "$BRANCH"
NEW=${TARGET:-$(git rev-parse "origin/$BRANCH")}
git cat-file -e "$NEW^{commit}" 2>/dev/null || git fetch --quiet origin "$NEW"
OLD=$(cat "$STATE" 2>/dev/null || true)

echo "$(date -Is) Deploy $NEW (vorher ${OLD:-–})"
git checkout --quiet --force "$NEW"
cd infra/docker
export APP_VERSION=${NEW:0:12}
COMPOSE=(docker compose -f docker-compose.prod.yml -f docker-compose.test.yml --env-file "$ENV_FILE")
"${COMPOSE[@]}" build --pull
"${COMPOSE[@]}" up -d --remove-orphans
# Caddyfile ist als Einzeldatei gemountet; nach git checkout zeigt der Mount auf die alte Datei.
"${COMPOSE[@]}" up -d --force-recreate --no-deps caddy

echo "Warte, bis die API bereit ist …"
for i in $(seq 1 60); do
  if "${COMPOSE[@]}" exec -T api wget -qO- http://localhost:3000/health/ready >/dev/null 2>&1; then
    echo "$NEW" > "$STATE"
    docker image prune -af --filter "until=72h" >/dev/null || true
    echo "$(date -Is) Fertig: $APP_VERSION ist online"
    exit 0
  fi
  sleep 3
done
echo "API wurde nicht bereit – letzte Logs:"
"${COMPOSE[@]}" logs --tail 80 migrate api
exit 1
