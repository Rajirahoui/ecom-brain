#!/bin/bash
# Relance lot_humaines apres une coupure passagere ; arret net sur quota, session ou acces Shopify.
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/doudou-peluche/build-theme"
L="${TMPDIR:-/tmp}/lot_humaines_run.log"
for i in $(seq 1 10); do
  echo "=== essai $i $(date +%H:%M)"
  python3 outils/lot_humaines.py > "$L" 2>&1
  grep -E "^\[|galerie conforme" "$L" | tail -1
  grep -q LOT_FINI "$L" && { echo LOT_FINI; exit 0; }
  if tail -5 "$L" | grep -qE "aucun rendu|session ChatGPT|401|limite"; then tail -3 "$L"; exit 2; fi
  tail -1 "$L" | grep -v '^$'; tail -2 "$L" | head -1
  sleep 30
done
exit 1
