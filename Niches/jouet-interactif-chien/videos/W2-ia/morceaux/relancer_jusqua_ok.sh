#!/bin/bash
# Relance les morceaux Wan qui n'ont pas encore de <nom>-wan.mp4, jusqu'à 3 tours.
# Un échec Kie (limite de 25 min) ne coûte rien ; seule une réussite est facturée.
# Usage : KIE_API_KEY=... ./relancer_jusqua_ok.sh P2a P2b P3 P4
cd "$(dirname "$0")"
for tour in 1 2 3; do
  reste=(); for n in "$@"; do [ -f "$n-wan.mp4" ] || reste+=("$n"); done
  [ ${#reste[@]} -eq 0 ] && { echo "$(date +%H:%M) tout est fait"; exit 0; }
  echo "$(date +%H:%M) tour $tour : ${reste[*]}"
  python3 -u lancer_segments.py "${reste[@]}"
done
reste=(); for n in "$@"; do [ -f "$n-wan.mp4" ] || reste+=("$n"); done
echo "$(date +%H:%M) fin des 3 tours, manquent : ${reste[*]:-aucun}"
