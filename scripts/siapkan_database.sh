#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
set -a
. ./.env
set +a

DB="${1:-${ODOO_DB_NAME:-odoo_app}}"
export ODOO_DB_NAME="$DB"

docker compose up -d db
docker compose stop web
docker compose exec -T db psql -U "$POSTGRES_USER" -d postgres -c "DROP DATABASE IF EXISTS \"$DB\" WITH (FORCE)"
docker compose run --rm web odoo -d "$DB" --load-language=id_ID -i warung_operasional --stop-after-init --without-demo=all
docker compose up -d web
echo "Database $DB siap di http://localhost:${ODOO_PORT:-8069}"
