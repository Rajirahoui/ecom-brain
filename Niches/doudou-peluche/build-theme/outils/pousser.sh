#!/usr/bin/env bash
# Pousse le thème Calinuage en NON PUBLIÉ. Jamais --live, jamais --allow-live.
set -euo pipefail
ICI="$(cd "$(dirname "$0")/.." && pwd)"
bash "$ICI/../../../_Scripts/shopify_token.sh" calinuage >/dev/null
source "$HOME/.shopify-calinuage.env"
[ "$SHOPIFY_SHOP" = "016bth-kb.myshopify.com" ] || { echo "Boutique inattendue : $SHOPIFY_SHOP" >&2; exit 1; }
shopify theme check --path "$ICI/theme" --fail-level error >/dev/null
SORTIE="$(mktemp)"; trap 'rm -f "$SORTIE"' EXIT
if [ "${1:-}" = "--nouveau" ] || [ ! -f "$ICI/theme/.theme_id" ]; then
  shopify theme push --path "$ICI/theme" --store "$SHOPIFY_SHOP" --password "$SHOPIFY_ACCESS_TOKEN" \
    --unpublished --theme "Calinuage v2" --json > "$SORTIE"
  python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["theme"]["id"])' "$SORTIE" > "$ICI/theme/.theme_id"
else
  shopify theme push --path "$ICI/theme" --store "$SHOPIFY_SHOP" --password "$SHOPIFY_ACCESS_TOKEN" \
    --theme "$(cat "$ICI/theme/.theme_id")"
fi
echo "Aperçu : https://$SHOPIFY_SHOP/?preview_theme_id=$(cat "$ICI/theme/.theme_id")"
