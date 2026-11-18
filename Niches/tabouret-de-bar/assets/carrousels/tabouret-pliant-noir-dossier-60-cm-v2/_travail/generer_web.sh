#!/bin/bash
# generer_web.sh <nom1> [nom2 ...] : génère les images dans ChatGPT web (Chrome robot 9444), une après l'autre.
# Copie du kit du rouge (../../tabouret-simili-rouge-reglable-v2/_travail/generer_web.sh), références de ce modèle. Secours seulement : non utilisé si Codex passe.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-pliant-noir-dossier-60-cm-v2"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-fournisseur-profil.jpg refs/3-fournisseur-dossier-assise.jpg"
for n in "$@"; do
  case "$n" in
    09-dos|10-gros-plan-dos) refs="$R3 refs/4-fournisseur-dos.jpg" ;;
    04-macro-veinage) refs="refs/3-fournisseur-dossier-assise.jpg refs/6-fournisseur-matiere.jpg" ;;
    *) refs="$R3" ;;
  esac
  case "$n" in 03-cotes-base) out="_travail/$n.png" ;; *) out="$n.png" ;; esac
  for essai in 1 2; do
    node "$D/_travail/gpt_image_web.mjs" "$D/$out" "prompts/$n.txt" $refs > "_travail/web-$n.out" 2>&1; code=$?
    echo "$n essai $essai code $code"
    [ $code -eq 0 ] && break
    [ $code -eq 3 ] && { echo "QUOTA"; exit 3; }
  done
done
echo FINI
