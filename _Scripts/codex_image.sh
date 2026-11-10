#!/bin/bash
# codex_image.sh — génère UNE image par Codex et l'écrit au chemin donné, SANS FENÊTRE.
#
# 2026-11-08 : ce script pilotait l'app ChatGPT au clavier (activate, menu
# « Nouveau chat », clic, cmd+V, Entrée) et la passait devant l'écran de Raji.
# Ordre de Raji : « l'application ChatGPT ne doit pas apparaître tout court ».
# Il délègue maintenant à codex_image_cli.sh (Codex en ligne de commande, même
# compte, aucune fenêtre). Usage inchangé.
#
# Usage : codex_image.sh <chemin_relatif_png> <description>
#   ex. codex_image.sh _Systeme/maquettes/pizza/img/braises.png "gros plan sur un lit de braises..."
set -euo pipefail

CIBLE="${1:?chemin du png attendu}"
DESC="${2:?description attendue}"
RACINE="$(cd "$(dirname "$0")/.." && pwd)"

COMMUN="Photographie culinaire realiste, pas d'illustration ni de rendu 3D. Aucune personne visible, aucun visage, aucune femme. Aucun texte, aucun logo, aucun filigrane. Aucune charcuterie de porc."

printf '%s. %s' "$DESC" "$COMMUN" | "$RACINE/_Scripts/codex_image_cli.sh" "$RACINE/$CIBLE" -
