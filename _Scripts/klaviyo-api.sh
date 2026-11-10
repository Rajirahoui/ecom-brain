#!/bin/sh
# Accès API Klaviyo — un compte par store.
#
#   _Scripts/klaviyo-api.sh <store> GET    /api/lists/
#   _Scripts/klaviyo-api.sh <store> POST   /api/flows/ payload.json
#   _Scripts/klaviyo-api.sh <store> DELETE /api/flows/XXXX/
#
# La clé privée du store vit dans ~/.claude/<store>-klaviyo.env (hors git, chmod 600),
# avec KLAVIYO_PUBLIC_KEY, KLAVIYO_PRIVATE_KEY et KLAVIYO_REVISION.
# Recette : 05_CERVEAU_META_ADS/Recette montage flows email Klaviyo.md §3.2.
# Tests : python3 _Scripts/test_klaviyo_api.py

set -e
STORE="$1"; METHOD="$2"; PATH_="$3"; BODY="$4"
[ -n "$STORE" ] && [ -n "$METHOD" ] && [ -n "$PATH_" ] || { sed -n '4,6p' "$0" | sed 's/^# *//' >&2; echo "usage : klaviyo-api.sh <store> <METHODE> <chemin> [corps.json]" >&2; exit 1; }

# Le nom du store compose un chemin de fichier : lettres, chiffres et tirets seulement.
case "$STORE" in
  *[!a-z0-9-]*) echo "Nom de store invalide : $STORE" >&2; exit 1 ;;
esac

# La clé ne part que vers l'API Klaviyo : jamais d'URL complète, toujours un chemin /api/.
case "$PATH_" in
  /api/*) ;;
  *) echo "Chemin invalide (doit commencer par /api/) : $PATH_" >&2; exit 1 ;;
esac

ENV_FILE="$HOME/.claude/$STORE-klaviyo.env"
[ -f "$ENV_FILE" ] || { echo "Clé Klaviyo absente : $ENV_FILE" >&2; exit 1; }
. "$ENV_FILE"

set -- -sS -X "$METHOD" "https://a.klaviyo.com${PATH_}" \
  -H "Authorization: Klaviyo-API-Key $KLAVIYO_PRIVATE_KEY" \
  -H "accept: application/vnd.api+json" \
  -H "revision: $KLAVIYO_REVISION"

if [ -n "$BODY" ]; then
  [ -f "$BODY" ] || { echo "Fichier introuvable : $BODY" >&2; exit 1; }
  set -- "$@" -H "content-type: application/vnd.api+json" -d @"$BODY"
fi
curl "$@"
