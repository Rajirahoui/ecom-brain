#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : génère les images avec Codex (_Scripts/codex_image_cli.sh, sans fenêtre), une après l'autre.
# Copie du kit du rouge (../../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh, via le scandinave coque blanche), références du cannage et bois 66 cm.
# Sortie : code 3 si Codex répond « usage limit » (quota).
# Moteur de secours du brief : ChatGPT web (Chrome 9444) ne chargeait plus le composeur le 17-11 vers 11 h 33
# (« Impossible de charger l'historique », champ « pending-home-input » jamais remplacé), pour les trois agents du lot.
# Garde-temps de 7 min par essai (Codex peut se figer), une seule relance.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-cannage-rotin-bois-66-cm-v2"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-client-trois-quarts.jpeg refs/3-fournisseur-dossier.jpg"
for n in "$@"; do
  case "$n" in
    09-dos|10-gros-plan-dos) refs="$R3 refs/4-fournisseur-dos.jpg" ;;
    04-macro-cannage) refs="refs/6-fournisseur-matiere.jpg refs/2-client-trois-quarts.jpeg" ;;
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
    grep -qi "usage limit\|quota" "$out.codex.png.log" 2>/dev/null && { echo "QUOTA CODEX"; exit 3; }
  done
done
echo FINI
