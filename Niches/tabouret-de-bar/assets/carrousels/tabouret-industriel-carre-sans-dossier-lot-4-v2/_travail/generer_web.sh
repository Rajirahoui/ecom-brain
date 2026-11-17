#!/bin/bash
# generer_web.sh <nom1> [nom2 ...] : génère les images dans ChatGPT web (Chrome robot 9444), une après l'autre.
# Moteur de SECOURS seulement, si Codex répond « usage limit » (brief du lot, § 4).
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/generer_web.sh) ; gpt_image_web.mjs = version corrigée du rouge,
# qui referme son propre onglet même en cas d'erreur (jamais browser.close(), jamais l'onglet d'un autre agent).
# Pas de vue de dos réelle pour ce modèle : pas de 4e référence (images 09 et 10 = autres positions, mêmes 3 références).
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-industriel-carre-sans-dossier-lot-4-v2"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-client-couleur.jpeg refs/3-client-rangee.jpeg"
for n in "$@"; do
  case "$n" in
    04-macro-bois) refs="refs/2-client-couleur.jpeg refs/6-client-matiere.jpeg" ;;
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
