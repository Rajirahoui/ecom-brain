#!/usr/bin/env bash
# theme_check.sh <THEME_ID> <motif> [chemin]
# Vérifie qu'un motif est présent dans une page rendue par un thème de prévisualisation.
#
# Deux pièges, tous deux rencontrés en production le 2026-09-08 :
#  1. `preview_theme_id` pose un cookie puis redirige. Sans cookie jar, la page revient
#     rendue par le thème PUBLIE et tous les motifs semblent absents.
#  2. Recréer le cookie à chaque appel produit des faux négatifs en rafale. Le jar est
#     donc mis en cache dans /tmp et réutilisé ; ESTRORA_JAR_RESET=1 le force à repartir.
set -euo pipefail

THEME_ID="${1:?usage: theme_check.sh <THEME_ID> <motif> [chemin]}"
MOTIF="${2:?usage: theme_check.sh <THEME_ID> <motif> [chemin]}"
CHEMIN="${3:-/}"
BASE="${ESTRORA_BASE:-https://estrora.com}"
JAR="${ESTRORA_JAR:-/tmp/estrora-preview-${THEME_ID}.cookies}"

if [ "${ESTRORA_JAR_RESET:-0}" = "1" ] || [ ! -s "$JAR" ]; then
  curl -sSL -c "$JAR" -o /dev/null "${BASE}/?preview_theme_id=${THEME_ID}"
fi

HTML=$(curl -sSL -b "$JAR" "${BASE}${CHEMIN}")
[ -n "$HTML" ] || { echo "FAIL page vide : ${BASE}${CHEMIN}" >&2; exit 1; }

if grep -qF -- "$MOTIF" <<< "$HTML"; then
  echo "OK   « $MOTIF »"
else
  echo "FAIL « $MOTIF » absent de ${CHEMIN}" >&2; exit 1
fi
