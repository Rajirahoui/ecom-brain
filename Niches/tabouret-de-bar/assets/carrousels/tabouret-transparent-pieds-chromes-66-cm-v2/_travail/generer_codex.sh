#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : génère les images avec Codex (_Scripts/codex_image_cli.sh, sans fenêtre), une après l'autre.
# Copie du kit du rouge (../../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh, via le cannage et bois 66 cm), références du tabouret transparent à pieds chromés 66 cm.
# 12-situation (pas d'avis sur la fiche) sort dans le dossier v2, comme les autres images.
# Sortie : code 3 si Codex répond « usage limit » (quota).
# Pas de secours web pour ce modèle : le Chrome 9444 de ChatGPT web a épuisé son quota d'images (consigne du 18-11).
# En cas de code 3, s'arrêter et reprendre plus tard avec ce même script (voir README, « Reprise »).
# Garde-temps de 7 min par essai (Codex peut se figer), une seule relance.
#
# Version du 18-11 (8 h 40), tout en chemins absolus, et rien d'écrit dans le vault pendant la génération :
# la synchro git (commit puis « pull --rebase » des autres sessions) recrée les fichiers et les dossiers du vault.
# Le 18-11 à 8 h 04, elle a recréé ce dossier pendant la 1re passe : les deux files, lancées par « cd "$D" » avec des chemins
# relatifs, sont restées dans l'ancien dossier supprimé et ont échoué sur tout le reste (journaux perdus avec lui).
# Désormais : on travaille dans $SORTIES (hors vault, dans le scratchpad), puis on copie l'image finie dans le dossier v2.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-transparent-pieds-chromes-66-cm-v2"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
SORTIES="${SORTIES:-/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/lot/23-tabouret-transparent-pieds-chromes-66-cm/codex}"
mkdir -p "$SORTIES"; cd "$SORTIES" || exit 1
R3=("$D/refs/1-produit-fournisseur.jpg" "$D/refs/2-fournisseur-situation.jpg" "$D/refs/3-fournisseur-dessous.jpg")
for n in "$@"; do
  case "$n" in
    09-dos|10-gros-plan-dos) refs=("${R3[@]}" "$D/refs/4-fournisseur-dos.jpg") ;;
    04-macro-coque) refs=("$D/refs/6-fournisseur-matiere.jpg" "$D/refs/3-fournisseur-dessous.jpg") ;;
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
