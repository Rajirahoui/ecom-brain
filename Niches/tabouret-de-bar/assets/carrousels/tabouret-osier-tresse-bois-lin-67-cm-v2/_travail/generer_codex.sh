#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : génère les images avec Codex (_Scripts/codex_image_cli.sh, sans fenêtre), une après l'autre.
# Copie du kit du rouge (../../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh, via ../../tabouret-pliant-noir-dossier-60-cm-v2/).
# Garde-temps de 7 min par essai (Codex peut se figer), une seule relance. Code 3 = quota.
# Pas de photo client pour ce modèle (0 avis) : toutes les références viennent du fournisseur (refs/temu-606996266883677/galerie/).
# Vue de dos réelle du fournisseur (galerie/11.jpg) : 4e référence pour 09-dos et 10-gros-plan-dos.
# Sorties et journaux dans un dossier de travail HORS du vault (OUT, par défaut le dossier temporaire de la session du lot) :
# la synchro git du vault fait des pull --rebase --autostash qui peuvent remplacer un fichier en cours d'écriture.
# Les images sont copiées dans le vault après contrôle.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-osier-tresse-bois-lin-67-cm-v2"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
OUT="${OUT:-/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/lot/25-tabouret-osier-tresse-bois-lin-67-cm/gen}"
mkdir -p "$OUT"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-fournisseur-profil.jpg refs/3-fournisseur-face.jpg"
for n in "$@"; do
  case "$n" in
    09-dos*|10-gros-plan-dos*) refs="$R3 refs/4-fournisseur-dos.jpg" ;;
    04-macro-tressage*) refs="refs/3-fournisseur-face.jpg refs/6-fournisseur-matiere.jpg" ;;
    *) refs="$R3" ;;
  esac
  # nom de prompt : sans suffixe d'essai (« 01-ilot-deux-tabourets-e2 » lit prompts/01-ilot-deux-tabourets.txt sauf s'il existe)
  pr="prompts/$n.txt"; [ -f "$pr" ] || pr="prompts/${n%-e[0-9]}.txt"
  out="$OUT/$n.png"
  for essai in 1 2; do
    bash -c "\"$CLI\" \"$out.codex.png\" \"$pr\" $refs" > "$OUT/codex-$n.out" 2>&1 &
    pid=$!; t=0
    while kill -0 $pid 2>/dev/null && [ $t -lt 420 ]; do sleep 5; t=$((t + 5)); done
    if kill -0 $pid 2>/dev/null; then pkill -P $pid; sleep 2; kill $pid 2>/dev/null; code=124; else wait $pid; code=$?; fi
    echo "$n essai $essai codex code $code (${t}s) $(date +%H:%M:%S)"
    if [ $code -eq 0 ] && [ -s "$out.codex.png" ]; then mv "$out.codex.png" "$out"; break; fi
    grep -qi "usage limit\|usage_limit\|quota" "$out.codex.png.log" 2>/dev/null && { echo "QUOTA CODEX"; exit 3; }
  done
done
echo FINI
