#!/bin/bash
# usage : KIE_API_KEY=… lancer_grok.sh <id> [--dry-run] ; un seul tirage par segment (règle de la mission)
cd "$(dirname "$0")"
ID="$1"; shift
read A B PROMPT < <(python3 -c "
import json,sys
s=[x for x in json.load(open('segments.json')) if x['id']=='$ID'][0]
print(s['a'],s['b'],s['prompt'])")
if [ -z "$*" ] && [ -f "clips/$ID.mp4" ]; then echo "$ID deja tire"; exit 0; fi
mkdir -p "clips/$ID"
python3 ~/AgentsAds/outils/kie.py video "$PROMPT" --modele grok --resolution 480p --ratio 9:16 --sans-audio \
  --image-debut "cles/cle-$(printf %05d $A).png" --image-fin "cles/cle-$(printf %05d $B).png" --duree 1 \
  --projet TDL-W2-GROK --plan "$ID" --essai 1 --sortie "clips/$ID" "$@" > "clips/$ID.log" 2>&1
code=$?
f=$(ls clips/$ID/*.mp4 2>/dev/null | head -1)
[ -n "$f" ] && cp "$f" "clips/$ID.mp4"
echo "$ID code $code fichier ${f:-aucun}"
