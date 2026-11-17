#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : génère les images avec Codex (_Scripts/codex_image_cli.sh, sans fenêtre), une après l'autre.
# Copie du kit du rouge (../../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh), références du marron.
# Moteur principal du lot (brief du 17-11) ; ChatGPT web (generer_web.sh) seulement si Codex répond « usage limit ».
# Garde-temps de 7 min par essai (Codex peut se figer), une seule relance. Sortie 3 = quota.
# Les fichiers temporaires et journaux Codex vont dans _travail/ (dossier principal propre).
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-velours-pivotant-marron-v2"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-client-couleur.jpeg refs/3-client-losanges.jpeg"
for n in "$@"; do
  case "$n" in
    09-dos|10-gros-plan-dos) refs="$R3 refs/4-client-dos.jpeg" ;;
    04-macro-velours) refs="refs/3-client-losanges.jpeg refs/6-client-matiere.jpeg" ;;
    *) refs="$R3" ;;
  esac
  case "$n" in 03-cotes-base|12-fond-avis) out="$D/_travail/$n.png" ;; *) out="$D/$n.png" ;; esac
  tmp="$D/_travail/$n.codex.png"
  for essai in 1 2; do
    bash -c "\"$CLI\" \"$tmp\" \"prompts/$n.txt\" $refs" > "_travail/codex-$n.out" 2>&1 &
    pid=$!; t=0
    while kill -0 $pid 2>/dev/null && [ $t -lt 420 ]; do sleep 5; t=$((t + 5)); done
    if kill -0 $pid 2>/dev/null; then pkill -P $pid; sleep 2; kill $pid 2>/dev/null; code=124; else wait $pid; code=$?; fi
    echo "$n essai $essai codex code $code (${t}s)"
    if [ $code -eq 0 ] && [ -s "$tmp" ]; then mv "$tmp" "$out"; break; fi
    grep -qi "usage limit\|quota" "$tmp.log" 2>/dev/null && { echo "QUOTA CODEX"; exit 3; }
  done
done
echo FINI
