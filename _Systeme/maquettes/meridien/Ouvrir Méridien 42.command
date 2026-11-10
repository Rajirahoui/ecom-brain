#!/bin/bash
# Ouvre le site Méridien 42 dans Chrome.
# Un double-clic suffit. Le site a besoin d'un petit serveur local : le navigateur
# refuse de charger les modèles 3D depuis un fichier ouvert directement.
# Laisser cette fenêtre ouverte pendant la démo ; la fermer arrête le site.
cd "$(dirname "$0")/site" || exit 1

PORT=8420
while lsof -iTCP:$PORT -sTCP:LISTEN >/dev/null 2>&1; do PORT=$((PORT + 1)); done

python3 -m http.server "$PORT" --bind 127.0.0.1 >/dev/null 2>&1 &
SERVER=$!
trap 'kill $SERVER 2>/dev/null' EXIT

for _ in $(seq 1 20); do
  curl -s -o /dev/null "http://127.0.0.1:$PORT/" && break
  sleep 0.2
done

if [ -d "/Applications/Google Chrome.app" ]; then
  open -a "Google Chrome" "http://127.0.0.1:$PORT/"
else
  open "http://127.0.0.1:$PORT/"
fi

echo "Méridien 42 tourne sur http://127.0.0.1:$PORT/"
echo "Mettez Chrome en plein écran (ctrl + cmd + F) et défilez lentement."
echo "Fermez cette fenêtre pour arrêter le site."
wait $SERVER
