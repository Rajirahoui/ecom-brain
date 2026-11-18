#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : génère les images avec Codex (_Scripts/codex_image_cli.sh, sans fenêtre), une après l'autre.
# Copie du kit du rouge (../../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh), par l'acacia : moteur principal du lot.
# Garde-temps de 7 min par essai (Codex peut se figer), une seule relance. Code 3 = quota Codex.
# Tabouret pliant effet rotin (Temu 603357506816352) : pas de photo client ni de vue de dos réelle, donc pas de 4e référence
# (images 09 et 10 = autres positions, mêmes 3 références du fournisseur).
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-pliant-effet-rotin-marron-80-cm-v2"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-fournisseur-assise.jpg refs/3-fournisseur-pietement.jpg"
for n in "$@"; do
  [ -f "prompts/$n.txt" ] || { echo "$n : prompt introuvable"; continue; }
  case "$n" in
    04-macro-rotin) refs="refs/2-fournisseur-assise.jpg refs/6-fournisseur-matiere.jpg" ;;
    *) refs="$R3" ;;
  esac
  case "$n" in 03-cotes-base|12-fond-avis) out="$D/_travail/$n.png" ;; *) out="$D/$n.png" ;; esac
  for essai in 1 2; do
    bash -c "\"$CLI\" \"$out.codex.png\" \"prompts/$n.txt\" $refs" > "_travail/codex-$n.out" 2>&1 &
    pid=$!; t=0
    while kill -0 $pid 2>/dev/null && [ $t -lt 420 ]; do sleep 5; t=$((t + 5)); done
    if kill -0 $pid 2>/dev/null; then pkill -P $pid; sleep 2; kill $pid 2>/dev/null; code=124; else wait $pid; code=$?; fi
    echo "$n essai $essai codex code $code (${t}s)"
    if [ $code -eq 0 ] && [ -s "$out.codex.png" ]; then mv "$out.codex.png" "$out"; break; fi
    grep -qi "usage limit\|usage_limit\|quota" "$out.codex.png.log" "_travail/codex-$n.out" 2>/dev/null && { echo "QUOTA CODEX"; exit 3; }
  done
done
echo FINI
