#!/usr/bin/env bash
# Deployt den Branch `test`, sobald er sich auf GitHub geändert hat. Läuft per systemd-Timer
# (mmp-deploy.timer) jede Minute; ein Lauf ohne neuen Commit tut nichts.
#   FORCE=1 /opt/mmp/app/infra/test-server/deploy.sh   # Neuaufbau erzwingen
set -euo pipefail
BRANCH=${BRANCH:-test}
APP=/opt/mmp/app
ENV_FILE=/opt/mmp/.env.test
STATE=/opt/mmp/deployed-commit
exec 9>/opt/mmp/deploy.lock
flock -n 9 || exit 0

cd "$APP"
git fetch --quiet origin "$BRANCH"
NEW=$(git rev-parse "origin/$BRANCH")
OLD=$(cat "$STATE" 2>/dev/null || true)
[ "${FORCE:-0}" = 1 ] || [ "$NEW" != "$OLD" ] || exit 0

echo "$(date -Is) Deploy $NEW (vorher ${OLD:-–})"
git checkout --quiet --force "$NEW"
cd infra/docker
export APP_VERSION=${NEW:0:12}
docker compose -f docker-compose.prod.yml -f docker-compose.test.yml --env-file "$ENV_FILE" \
  build --pull
docker compose -f docker-compose.prod.yml -f docker-compose.test.yml --env-file "$ENV_FILE" \
  up -d --remove-orphans
echo "$NEW" > "$STATE"
# Alte Images aufräumen (Platz auf der Platte)
docker image prune -af --filter "until=72h" >/dev/null || true
echo "$(date -Is) Fertig: $APP_VERSION"
