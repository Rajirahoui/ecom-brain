#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : régénère les vues de dos (09-dos, 10-gros-plan-dos) avec Codex
# (_Scripts/codex_image_cli.sh, sans fenêtre), une après l'autre. Correction du 18-11 : dos UNI (voir README, « Dos corrigé »).
# Copie de ../../tabouret-transparent-pieds-chromes-66-cm-v2/_travail/generer_codex.sh (version du 18-11 en chemins absolus).
# Références : refs/1-produit-fournisseur.jpg (forme, vrai noir, losanges intérieurs) + refs/4-client-dos.jpeg
# (vraie vue de dos d'un client, avis n° 64 coloris Gris profond, structure seulement).
# Sortie : code 3 si Codex répond « usage limit » (quota). Pas de secours web (Codex seul).
# Garde-temps de 7 min par essai (Codex peut se figer), une seule relance.
# ESSAI=<n> (facultatif) : garde aussi une copie <nom>-essai<n>.png dans $SORTIES.
#
# Tout en chemins absolus, rien d'écrit dans le vault pendant la génération (la synchro git peut recréer les dossiers) :
# on travaille dans $SORTIES (scratchpad, hors vault), puis on copie l'image finie dans le dossier v2.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-velours-pivotant-noir-v2"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
SORTIES="${SORTIES:-/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/noir-dos/codex}"
mkdir -p "$SORTIES"; cd "$SORTIES" || exit 1
for n in "$@"; do
  case "$n" in
    09-dos|10-gros-plan-dos) refs=("$D/refs/1-produit-fournisseur.jpg" "$D/refs/4-client-dos.jpeg") ;;
    *) echo "$n : seules 09-dos et 10-gros-plan-dos sont prévues ici"; exit 2 ;;
  esac
  out="$D/$n.png"
  tmp="$SORTIES/$n.png"
  cp "$D/prompts/$n.txt" "$SORTIES/$n.txt"
  for essai in 1 2; do
    rm -f "$tmp"
    "$CLI" "$tmp" "$SORTIES/$n.txt" "${refs[@]}" > "$SORTIES/codex-$n.out" 2>&1 &
    pid=$!; t=0
    while kill -0 $pid 2>/dev/null && [ $t -lt 420 ]; do sleep 5; t=$((t + 5)); done
    if kill -0 $pid 2>/dev/null; then pkill -P $pid; sleep 2; kill $pid 2>/dev/null; code=124; else wait $pid; code=$?; fi
    echo "$n essai $essai codex code $code (${t}s) $(date +%H:%M:%S)"
    if [ $code -eq 0 ] && [ -s "$tmp" ]; then
      [ -n "${ESSAI:-}" ] && cp "$tmp" "$SORTIES/$n-essai$ESSAI.png"
      cp "$tmp" "$out"; echo "$n -> $out"; break
    fi
    grep -qi "usage limit\|quota" "$tmp.log" 2>/dev/null && { echo "QUOTA CODEX"; exit 3; }
  done
done
echo FINI
