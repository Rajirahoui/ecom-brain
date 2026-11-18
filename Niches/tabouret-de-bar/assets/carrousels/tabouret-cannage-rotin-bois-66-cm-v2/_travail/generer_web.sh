#!/bin/bash
# generer_web.sh <nom1> [nom2 ...] : génère les images dans ChatGPT web (Chrome robot 9444), une après l'autre.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/generer_web.sh, version du rouge), références du cannage et bois 66 cm.
# Secours seulement : à lancer si generer_codex.sh sort avec le code 3 (usage limit).
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-cannage-rotin-bois-66-cm-v2"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-client-trois-quarts.jpeg refs/3-fournisseur-dossier.jpg"
for n in "$@"; do
  case "$n" in
    09-dos|10-gros-plan-dos) refs="$R3 refs/4-fournisseur-dos.jpg" ;;
    04-macro-cannage) refs="refs/6-fournisseur-matiere.jpg refs/2-client-trois-quarts.jpeg" ;;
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
