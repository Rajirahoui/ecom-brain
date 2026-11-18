#!/bin/bash
# generer_web.sh <nom1> [nom2 ...] : génère les images dans ChatGPT web (Chrome robot 9444), une après l'autre.
# SECOURS seulement, si Codex répond « usage limit » (brief § 4). gpt_image_web.mjs = version corrigée du rouge
# (../../tabouret-simili-rouge-reglable-v2/_travail/gpt_image_web.mjs), qui referme son onglet même en cas d'erreur.
# Références du tabouret pliant effet rotin (Temu 603357506816352) : 3 photos du fournisseur, pas de vue de dos.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-pliant-effet-rotin-marron-80-cm-v2"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-fournisseur-assise.jpg refs/3-fournisseur-pietement.jpg"
for n in "$@"; do
  [ -f "prompts/$n.txt" ] || { echo "$n : prompt introuvable"; continue; }
  case "$n" in
    04-macro-rotin) refs="refs/2-fournisseur-assise.jpg refs/6-fournisseur-matiere.jpg" ;;
    *) refs="$R3" ;;
  esac
  case "$n" in 03-cotes-base|12-fond-avis) out="_travail/$n.png" ;; *) out="$n.png" ;; esac
  for essai in 1 2; do
    node "$D/_travail/gpt_image_web.mjs" "$D/$out" "prompts/$n.txt" $refs > "_travail/web-$n.out" 2>&1; code=$?
    echo "$n essai $essai code $code"
    [ $code -eq 0 ] && break
    [ $code -eq 3 ] && { echo "QUOTA"; exit 3; }
  done
done
echo FINI
