#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : génère les images avec Codex (_Scripts/codex_image_cli.sh, sans fenêtre), une après l'autre.
# Copie du kit du rouge (../../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh), par le pliant effet rotin et le cannage.
# Garde-temps de 7 min par essai (Codex peut se figer), une seule relance. Code 3 = quota Codex (« usage limit »).
# Tabouret pliant noir à haut dossier (Temu 604195763654611) : 3 références du fournisseur, plus la vue arrière réelle
# (refs/4-fournisseur-dos.jpg) pour les images 09 et 10.
# Précision du 18-11 : la synchro git du vault peut remplacer un fichier en cours d'écriture. Les journaux (sortie de Codex,
# JSON de chaque appel) vont donc dans L, un dossier hors du vault ; D peut aussi pointer une copie de travail hors du vault.
#   D=<dossier v2> L=<dossier des journaux> bash _travail/generer_codex.sh 01-ilot-deux-tabourets 02-fond-blanc-deux-angles
D="${D:-/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-pliant-noir-haut-dossier-77-cm-v2}"
L="${L:-$D/_travail}"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
cd "$D" || exit 1
mkdir -p "$L"
R3="refs/1-produit-fournisseur.jpg refs/2-fournisseur-profil.jpg refs/3-fournisseur-assise.jpg"
for n in "$@"; do
  [ -f "prompts/$n.txt" ] || { echo "$n : prompt introuvable"; continue; }
  case "$n" in
    09-dos|10-gros-plan-dos) refs="$R3 refs/4-fournisseur-dos.jpg" ;;
    04-macro-resine) refs="refs/6-fournisseur-matiere.jpg refs/3-fournisseur-assise.jpg" ;;
    *) refs="$R3" ;;
  esac
  case "$n" in 03-cotes-base|12-fond-avis) out="$D/_travail/$n.png" ;; *) out="$D/$n.png" ;; esac
  tmp="$L/$n.codex.png"            # image brute de Codex ; son journal JSON : $tmp.log
  for essai in 1 2; do
    debut=$(date +%H:%M:%S)
    bash -c "\"$CLI\" \"$tmp\" \"prompts/$n.txt\" $refs" > "$L/codex-$n.out" 2>&1 &
    pid=$!; t=0
    while kill -0 $pid 2>/dev/null && [ $t -lt 420 ]; do sleep 5; t=$((t + 5)); done
    if kill -0 $pid 2>/dev/null; then pkill -P $pid; sleep 2; kill $pid 2>/dev/null; code=124; else wait $pid; code=$?; fi
    echo "$n essai $essai codex code $code (${t}s, lancé à $debut)"
    if [ $code -eq 0 ] && [ -s "$tmp" ]; then cp "$tmp" "$out" && rm -f "$tmp"; break; fi
    grep -qi "usage limit\|usage_limit" "$tmp.log" "$L/codex-$n.out" 2>/dev/null && { echo "QUOTA CODEX"; exit 3; }
  done
done
echo FINI
