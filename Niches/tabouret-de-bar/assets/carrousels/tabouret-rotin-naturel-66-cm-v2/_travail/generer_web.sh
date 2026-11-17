#!/bin/bash
# generer_web.sh <nom1> [nom2 ...] : génère les images dans ChatGPT web (Chrome robot 9444), une après l'autre. SECOURS seulement (Codex en « usage limit »).
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/generer_web.sh), références du rotin naturel ;
# gpt_image_web.mjs = version corrigée du rouge (referme son onglet même en cas d'erreur).
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-rotin-naturel-66-cm-v2"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-client-profil.jpeg refs/3-client-couleur.jpeg"
for n in "$@"; do
  case "$n" in
    09-dos|10-gros-plan-dos) refs="$R3 refs/4-client-dos.jpeg" ;;
    04-macro-rotin) refs="refs/3-client-couleur.jpeg refs/6-client-matiere.jpeg" ;;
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
