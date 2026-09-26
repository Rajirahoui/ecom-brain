#!/bin/sh
# Accès API Klaviyo — compte OLYVOR.
#
#   ./_Scripts/klaviyo-api.sh GET  /api/lists/
#   ./_Scripts/klaviyo-api.sh POST /api/flows/ payload.json
#   ./_Scripts/klaviyo-api.sh DELETE /api/flows/XXXX/
#
# La clé privée vit dans ~/.claude/olyvor-klaviyo.env (hors repo git, chmod 600).

set -e
ENV_FILE="$HOME/.claude/olyvor-klaviyo.env"
[ -f "$ENV_FILE" ] || { echo "Clé Klaviyo absente : $ENV_FILE" >&2; exit 1; }
. "$ENV_FILE"

METHOD="$1"; PATH_="$2"; BODY="$3"
[ -n "$METHOD" ] && [ -n "$PATH_" ] || { sed -n '2,9p' "$0"; exit 1; }

set -- -sS -X "$METHOD" "https://a.klaviyo.com${PATH_}" \
  -H "Authorization: Klaviyo-API-Key $KLAVIYO_PRIVATE_KEY" \
  -H "accept: application/vnd.api+json" \
  -H "revision: $KLAVIYO_REVISION"

if [ -n "$BODY" ]; then
  [ -f "$BODY" ] || { echo "Fichier introuvable : $BODY" >&2; exit 1; }
  set -- "$@" -H "content-type: application/vnd.api+json" -d @"$BODY"
fi
curl "$@"
