#!/usr/bin/env bash
set -euo pipefail

ENV_NAME="${1:?environment name required}"
SITE_SRC=/tmp/acme-site.conf
SITE_DST=/etc/nginx/sites-available/acme

sed "s/__ACME_ENV__/${ENV_NAME}/g" "$SITE_SRC" > "$SITE_DST"
ln -sf "$SITE_DST" /etc/nginx/sites-enabled/acme
rm -f /etc/nginx/sites-enabled/default
nginx -t

echo "configure-web: site rendered for environment '${ENV_NAME}'"
