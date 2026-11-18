#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : génère les images avec Codex (_Scripts/codex_image_cli.sh, sans fenêtre), une après l'autre.
# Copie de ../../tabouret-transparent-pieds-chromes-66-cm-v2/_travail/generer_codex.sh (version du 18-11, chemins absolus),
# références du tabouret de bar pliant noir 80 cm (Temu 608917560108173).
# 03-cotes-base et 12-fond-avis sortent dans _travail/ ; les autres dans le dossier v2.
# Sortie : code 3 si Codex répond « usage limit » (quota).
# Pas de secours web pour ce modèle : le Chrome 9444 de ChatGPT web a épuisé son quota d'images (consigne du 18-11).
# En cas de code 3, s'arrêter et reprendre plus tard avec ce même script (voir README).
# Garde-temps de 7 min par essai (Codex peut se figer), une seule relance.
#
# Tout en chemins absolus, et rien d'écrit dans le vault pendant la génération : la synchro git (commit puis
# « pull --rebase » des autres sessions) peut recréer les dossiers du vault. On travaille dans $SORTIES (hors vault, dans le
# scratchpad du lot), puis on copie l'image finie dans le dossier v2.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-pliant-noir-80-cm-v2"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
SORTIES="${SORTIES:-/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/lot/27-tabouret-pliant-noir-80-cm/codex}"
mkdir -p "$SORTIES"; cd "$SORTIES" || exit 1
R3=("$D/refs/1-produit-fournisseur.jpg" "$D/refs/2-fournisseur-face.jpg" "$D/refs/3-fournisseur-dessous.jpg")
for n in "$@"; do
  case "$n" in
    04-macro-resine) refs=("$D/refs/6-fournisseur-matiere.jpg" "$D/refs/3-fournisseur-dessous.jpg") ;;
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
    if [ $code -eq 0 ] && [ -s "$tmp" ]; then cp "$tmp" "$out"; echo "$n -> $out"; break; fi
    grep -qi "usage limit\|quota" "$tmp.log" 2>/dev/null && { echo "QUOTA CODEX"; exit 3; }
  done
done
echo FINI
