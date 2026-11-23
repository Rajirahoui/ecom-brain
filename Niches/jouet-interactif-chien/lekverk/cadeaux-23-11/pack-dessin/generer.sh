#!/bin/bash
# Génère les 10 pages du pack de dessin (Codex), 3 à la fois. Usage : bash generer.sh [noms...] ; COMPTE=1 pour le compte principal.
cd "$(dirname "$0")"
export CODEX_BIN=~/AppData/Local/OpenAI/Codex/bin/f71a721e0e6193a9/codex.exe
[ "${COMPTE:-2}" = 2 ] && export CODEX_HOME=~/.codex-compte2
S="/c/Users/redle/OneDrive/Bureau/Ecom Brain Reda/_Scripts/codex_image_cli.sh"
mkdir -p brut
if [ $# -eq 0 ]; then set -- $(ls briefs | sed 's/\.txt$//'); fi
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'bash "$0" "brut/{}.png" "briefs/{}.txt" > "brut/{}.out" 2>&1; echo "{} : $(tail -1 brut/{}.out)"' "$S"
