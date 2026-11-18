#!/bin/bash
# generer_web.sh <nom1> [nom2 ...] : génère les images dans ChatGPT web (Chrome robot 9444), une après l'autre.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/generer_web.sh), références de ce modèle. Secours seulement.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-bois-assise-selle-reglable-v2"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-client-profil.jpeg refs/3-client-assise.jpeg"
for n in "$@"; do
  case "$n" in
    04-macro-bois) refs="refs/3-client-assise.jpeg refs/6-client-matiere.jpeg" ;;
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
