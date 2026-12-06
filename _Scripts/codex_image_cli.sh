#!/bin/bash
# codex_image_cli.sh — génère UNE image avec Codex, SANS AUCUNE FENÊTRE.
#
# Remplace le pilotage de l'app ChatGPT au clavier (activate + clics + cmd+V),
# qui passait l'app devant l'écran de Raji. Ordre de Raji du 2026-11-08 :
# « elle ne doit pas apparaître tout court, tu dois travailler par derrière ».
# C'est le même moteur que l'onglet Codex de l'app (même compte, même quota),
# appelé en ligne de commande : rien ne s'affiche, rien ne prend le focus.
#
# Usage : codex_image_cli.sh <sortie.png> <brief.txt | -> [image_ref ...]
#   brief  : fichier texte du brief (UTF-8), ou « - » pour le lire sur stdin
#   refs   : images de référence jointes au prompt (photo produit, exemples…)
#
# Sortie : la PNG pleine résolution copiée vers <sortie.png>, et une ligne
#   « image -> <sortie.png> (thread <id>) ». Code 1 si aucune image n'est sortie
#   (quota, refus, panne) : le journal JSON reste dans <sortie.png>.log.
#
# Pièges connus (mémoire chatgpt-quota-images-free-partage) :
#   - le modèle du config.toml (gpt-5.6-sol) est refusé avec un compte ChatGPT :
#     on force gpt-5.6-terra et service_tier=default ;
#   - le prompt passe APRÈS « -- » : -i/--image est variadique et avalerait le prompt ;
#   - deux runs en parallèle : chacun prend SON image dans
#     ~/.codex/generated_images/<thread_id>/, jamais « la plus récente ».
#   - notify=[] : le config.toml lance le client Computer Use à chaque fin de tour.
set -euo pipefail

CODEX="${CODEX_BIN:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex}"
SORTIE="${1:?chemin de sortie .png attendu}"
BRIEF="${2:?brief attendu (fichier ou -)}"
shift 2

if [ "$BRIEF" = "-" ]; then TEXTE=$(cat); else TEXTE=$(cat "$BRIEF"); fi
[ -n "$TEXTE" ] || { echo "brief vide" >&2; exit 1; }

REFS=()
for r in "$@"; do
  [ -f "$r" ] || { echo "image de reference introuvable : $r" >&2; exit 1; }
  REFS+=(-i "$r")
done

# Options du PC Windows (2026-11-12), toutes facultatives :
#   CODEX_CWD=<dossier>  la conversation travaille dans ce dossier (le cerveau
#                        Ecom Brain Reda) et se range sous ce projet dans l'app ;
#   CODEX_PERSIST=1      conversation gardée (pas --ephemeral), donc visible dans l'app ;
#   CODEX_MODEL=config   garde le modèle du config.toml au lieu de forcer gpt-5.6-terra.
if [ -n "${CODEX_CWD:-}" ]; then TRAVAIL="$CODEX_CWD"; GARDER_DOSSIER=1
else TRAVAIL=$(mktemp -d "${TMPDIR:-/tmp}/codex-image.XXXXXX"); GARDER_DOSSIER=0; fi
EPHEMERE=(--ephemeral); [ "${CODEX_PERSIST:-0}" = 1 ] && EPHEMERE=()
MODELE=(-m gpt-5.6-terra -c service_tier=default)
[ "${CODEX_MODEL:-}" = config ] && MODELE=(-c model_reasoning_effort=low)
JOURNAL="${SORTIE}.log"
mkdir -p "$(dirname "$SORTIE")"

# Windows (2026-12-06) : le config.toml de l'app dit [windows] sandbox = "elevated",
# qui ouvrait la fenêtre Windows « Voulez-vous autoriser cette application… » à
# CHAQUE image. « unelevated » garde la lecture seule sans aucun droit admin.
# Test : _Scripts/test_codex_image_cli.sh
BAC_WINDOWS=()
case "${OSTYPE:-}" in msys*|cygwin*|win*) BAC_WINDOWS=(-c 'windows.sandbox="unelevated"') ;; esac

CONSIGNE="Genere UNE image avec ton outil de generation d'images, d'apres le brief ci-dessous. Ne cree, ne modifie et ne supprime aucun fichier : l'image generee suffit. Reponds seulement « fait » une fois l'image generee.

BRIEF :
$TEXTE"

set +e
"$CODEX" exec --json --skip-git-repo-check ${EPHEMERE[@]+"${EPHEMERE[@]}"} -s read-only -C "$TRAVAIL" \
  "${MODELE[@]}" -c 'notify=[]' ${BAC_WINDOWS[@]+"${BAC_WINDOWS[@]}"} \
  ${REFS[@]+"${REFS[@]}"} -- "$CONSIGNE" < /dev/null > "$JOURNAL" 2>&1
CODE=$?
set -e
[ "$GARDER_DOSSIER" = 1 ] || rmdir "$TRAVAIL" 2>/dev/null || true

THREAD=$(grep -o '"thread_id":"[^"]*"' "$JOURNAL" | head -1 | cut -d'"' -f4 || true)
DOSSIER="${CODEX_HOME:-$HOME/.codex}/generated_images/$THREAD"   # CODEX_HOME = 2e compte ChatGPT (14/11)
IMAGE=""
if [ -n "$THREAD" ] && [ -d "$DOSSIER" ]; then
  IMAGE=$(ls -t "$DOSSIER"/*.png 2>/dev/null | head -1 || true)
fi

if [ -z "$IMAGE" ]; then
  echo "AUCUNE IMAGE (codex code $CODE, thread ${THREAD:-inconnu}). Lire $JOURNAL — chercher « quota »." >&2
  exit 1
fi
cp "$IMAGE" "$SORTIE"
echo "image -> $SORTIE (thread $THREAD)"
