#!/bin/bash
# lancer_wan.sh — remplace le jouet de TinyFetch_W1.gif par le vrai jouet (Wan 2.7 Video Edit, kie.ai).
# La vidéo source garde ses mouvements, sa caméra, le chien et le décor : seul le jouet change.
# Usage : KIE_API_KEY=... ./lancer_wan.sh            (lancement réel, PAYANT)
#         KIE_API_KEY=... ./lancer_wan.sh --dry-run  (affiche la requête, rien n'est envoyé)
set -euo pipefail
ICI="$(cd "$(dirname "$0")" && pwd)"
KIE="$HOME/AgentsAds/outils/kie.py"
: "${KIE_API_KEY:?KIE_API_KEY manquante}"
DRY="${1:-}"

url_de() {  # téléverse un fichier local chez kie.ai (gratuit) et renvoie son URL
  python3 "$KIE" televerser "$1" | grep -oE 'https?://[^ ]+' | tail -1
}

if [ "$DRY" = "--dry-run" ]; then
  VIDEO_URL="https://exemple/source.mp4"; REF_URL="https://exemple/ref-jouet-propre.png"
else
  # URL déjà téléversées : VIDEO_URL=… REF_URL=… ./lancer_wan.sh (le téléversement de la vidéo prend ~2 min 30)
  VIDEO_URL="${VIDEO_URL:-$(url_de "$ICI/../W1-wan/source-gif-30fps.mp4")}"
  REF_URL="${REF_URL:-$(url_de "$ICI/ref-jouet-propre.png")}"
  [ -n "$VIDEO_URL" ] && [ -n "$REF_URL" ] || { echo "téléversement raté (URL vide)" >&2; exit 1; }
  echo "vidéo  : $VIDEO_URL"; echo "réf    : $REF_URL"
fi

CORPS=$(python3 - "$ICI" "$VIDEO_URL" "$REF_URL" <<'EOF'
import json, sys
ici, video, ref = sys.argv[1:4]
print(json.dumps({
  "model": "wan/2-7-videoedit",
  "input": {
    "prompt": open(f"{ici}/prompt-wan.txt", encoding="utf-8").read().strip(),
    "negative_prompt": open(f"{ici}/negatif-wan.txt", encoding="utf-8").read().strip(),
    "video_url": video,
    "reference_image": ref,
    "resolution": "720p",
    "aspect_ratio": "9:16",
    "duration": 0,
    "audio_setting": "auto",
    "prompt_extend": False,
    "watermark": False,
  }
}, ensure_ascii=False))
EOF
)

if [ "$DRY" = "--dry-run" ]; then echo "$CORPS" | python3 -m json.tool; echo "DRY-RUN : rien envoyé."; exit 0; fi

echo "solde avant : $(curl -s -H "Authorization: Bearer $KIE_API_KEY" https://api.kie.ai/api/v1/chat/credit)"
REP=$(curl -s -m 60 -X POST https://api.kie.ai/api/v1/jobs/createTask \
  -H "Authorization: Bearer $KIE_API_KEY" -H "Content-Type: application/json" -d "$CORPS")
echo "réponse : $REP"
TACHE=$(echo "$REP" | python3 -c 'import json,sys; print(json.load(sys.stdin)["data"]["taskId"])')
echo "tâche : $TACHE"
for i in $(seq 1 180); do   # 15 min max, une vérification toutes les 5 s (appel gratuit)
  ETAT=$(curl -s -m 30 -H "Authorization: Bearer $KIE_API_KEY" "https://api.kie.ai/api/v1/jobs/recordInfo?taskId=$TACHE" \
    | python3 -c 'import json,sys; print(json.load(sys.stdin)["data"].get("state",""))' 2>/dev/null || echo "?")
  case "$ETAT" in
    success) break ;;
    fail) echo "ÉCHEC :"; curl -s -H "Authorization: Bearer $KIE_API_KEY" "https://api.kie.ai/api/v1/jobs/recordInfo?taskId=$TACHE"; exit 1 ;;
  esac
  sleep 5
done
python3 "$KIE" recuperer --sortie "$ICI/sortie" "$TACHE"
echo "solde après : $(curl -s -H "Authorization: Bearer $KIE_API_KEY" https://api.kie.ai/api/v1/chat/credit)"
