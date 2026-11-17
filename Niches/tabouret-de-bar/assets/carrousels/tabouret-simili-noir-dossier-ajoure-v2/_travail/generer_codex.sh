#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : génère les images avec Codex (_Scripts/codex_image_cli.sh, sans fenêtre), une après l'autre.
# Copie du kit du rouge (../../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh). Moteur principal du lot depuis le 17-11 :
# ChatGPT web (Chrome 9444) a saturé vers 11 h 33 (composeur jamais chargé, connexions qui expirent) ; il ne sert plus qu'en secours.
# Garde-temps de 7 min par essai (Codex peut se figer), une seule relance.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-simili-noir-dossier-ajoure-v2"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-client-couleur.jpeg refs/3-client-coutures.jpeg"
for n in "$@"; do
  case "$n" in
    09-dos|10-gros-plan-dos) refs="$R3 refs/4-client-dos.jpeg" ;;
    04-macro-simili) refs="refs/2-client-couleur.jpeg refs/6-client-matiere.jpeg" ;;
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
