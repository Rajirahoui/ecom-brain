#!/bin/bash
# Génère les 4 images des cadeaux (Codex, compte 2) en parallèle. Usage : bash generer.sh [noms...]
cd "$(dirname "$0")"
export CODEX_BIN=~/AppData/Local/OpenAI/Codex/bin/f71a721e0e6193a9/codex.exe CODEX_HOME=~/.codex-compte2
S="/c/Users/redle/OneDrive/Bureau/Ecom Brain Reda/_Scripts/codex_image_cli.sh"
noms=("$@"); [ ${#noms[@]} -eq 0 ] && noms=(livraison pochette dessin mystere)
for n in "${noms[@]}"; do
  refs=(); [ "$n" = pochette ] && refs=(refs/lumizou-pochette.jpg); [ "$n" = mystere ] && refs=(refs/lumizou-cadeau-mystere.jpg)
  bash "$S" "images-ia/$n.png" "briefs/$n.txt" "${refs[@]}" > "images-ia/$n.out" 2>&1 &
done
wait
for n in "${noms[@]}"; do echo "$n : $(tail -1 images-ia/$n.out)"; done
