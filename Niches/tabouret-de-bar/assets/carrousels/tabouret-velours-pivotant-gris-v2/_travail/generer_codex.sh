#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : génère les images avec Codex (_Scripts/codex_image_cli.sh, sans fenêtre), une après l'autre.
# Copie de ../../tabouret-transparent-pieds-chromes-66-cm-v2/_travail/generer_codex.sh (version du 18-11 en chemins absolus),
# références du pivotant velours gris profond (Temu 601100684549472, coloris Gris profond).
# Sortie : code 3 si Codex répond « usage limit » (quota). En cas de code 3, s'arrêter et reprendre plus tard avec ce même script.
# Pas de secours web pour ce modèle (consigne du 18-11 : Codex seul).
# Garde-temps de 7 min par essai (Codex peut se figer), une seule relance.
#
# Tout en chemins absolus, et rien d'écrit dans le vault pendant la génération : la synchro git (commit puis « pull --rebase »
# des autres sessions) peut recréer les dossiers du vault. On travaille dans $SORTIES (hors vault, dans le scratchpad), puis on
# copie l'image finie dans le dossier v2.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-velours-pivotant-gris-v2"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
SORTIES="${SORTIES:-/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/lot/31-tabouret-velours-pivotant-gris/codex}"
mkdir -p "$SORTIES"; cd "$SORTIES" || exit 1
R3=("$D/refs/1-produit-fournisseur.jpg" "$D/refs/2-client-couleur.jpeg" "$D/refs/3-client-losanges.jpeg")
for n in "$@"; do
  case "$n" in
    09-dos|10-gros-plan-dos) refs=("${R3[@]}" "$D/refs/4-client-dos.jpeg") ;;
    04-macro-velours) refs=("$D/refs/6-client-matiere.jpeg" "$D/refs/3-client-losanges.jpeg") ;;
    *) refs=("${R3[@]}") ;;
  esac
  case "$n" in 03-cotes-base|12-fond-avis) out="$D/_travail/$n.png" ;; *) out="$D/$n.png" ;; esac
  tmp="$SORTIES/$n.png"
  cp "$D/prompts/$n.txt" "$SORTIES/$n.txt"
  for essai in 1 2; do
    rm -f "$tmp"
    "$CLI" "$tmp" "$SORTIES/$n.txt" "${refs[@]}" > "$SORTIES/codex-$n.out" 2>&1 &
    pid=$!; t=0
    while kill -0 $pid 2>/dev/null && [ $t -lt 420 ]; do sleep 5; t=$((t + 5)); done
    if kill -0 $pid 2>/dev/null; then pkill -P $pid; sleep 2; kill $pid 2>/dev/null; code=124; else wait $pid; code=$?; fi
    echo "$n essai $essai codex code $code (${t}s) $(date +%H:%M:%S)"
    if [ $code -eq 0 ] && [ -s "$tmp" ]; then mkdir -p "$(dirname "$out")"; cp "$tmp" "$out"; echo "$n -> $out"; break; fi
    grep -qi "usage limit\|quota" "$tmp.log" 2>/dev/null && { echo "QUOTA CODEX"; exit 3; }
  done
done
echo FINI
