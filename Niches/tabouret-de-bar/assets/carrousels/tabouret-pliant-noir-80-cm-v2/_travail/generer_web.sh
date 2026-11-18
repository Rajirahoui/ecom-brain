#!/bin/bash
# generer_web.sh <nom1> [nom2 ...] : génère les images dans ChatGPT web (Chrome robot 9444), une après l'autre.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/generer_web.sh), références du pliant noir 80 cm.
# NON UTILISÉ pour ce modèle : le Chrome 9444 a épuisé son quota d'images (consigne du 18-11), Codex seul.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-pliant-noir-80-cm-v2"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-fournisseur-face.jpg refs/3-fournisseur-dessous.jpg"
for n in "$@"; do
  case "$n" in
    04-macro-resine) refs="refs/6-fournisseur-matiere.jpg refs/3-fournisseur-dessous.jpg" ;;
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
