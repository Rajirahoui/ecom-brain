#!/usr/bin/env bash
# Renouvelle le token Admin API de la boutique (client credentials, valide 24 h).
# Les identifiants vivent dans ~/.shopify-ecombrain.env, jamais dans le vault.
set -euo pipefail

ENV_FILE="${SHOPIFY_ENV_FILE:-$HOME/.shopify-ecombrain.env}"
[ -f "$ENV_FILE" ] || { echo "Absent : $ENV_FILE" >&2; exit 1; }
# shellcheck disable=SC1090
source "$ENV_FILE"

token=$(curl -sS -X POST "https://${SHOPIFY_SHOP}/admin/oauth/access_token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials" \
  -d "client_id=${SHOPIFY_CLIENT_ID}" \
  -d "client_secret=${SHOPIFY_CLIENT_SECRET}" \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["access_token"])')

tmp=$(mktemp)
sed "s|^SHOPIFY_ACCESS_TOKEN=.*|SHOPIFY_ACCESS_TOKEN=${token}|" "$ENV_FILE" > "$tmp"
mv "$tmp" "$ENV_FILE"
chmod 600 "$ENV_FILE"
echo "Token renouvele pour ${SHOPIFY_SHOP} (24 h)."
