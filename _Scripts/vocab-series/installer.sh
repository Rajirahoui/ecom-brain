#!/bin/sh
# Installe l'hôte natif de Vocab séries hors du Bureau, et le déclare auprès de Chrome.
# Lancé par Chrome, /usr/bin/python3 n'a pas le droit de lire le Bureau (TCC), où vit le vault :
# l'hôte tourne donc depuis ~/Library/Application Support/VocabSeries/.
# À relancer après chaque modification de hote/hote.py ou hote/glossaire.py.
set -eu
ICI="$(cd "$(dirname "$0")" && pwd)"
DONNEES="$HOME/Library/Application Support/VocabSeries"
ID="$(/usr/bin/python3 "$ICI/outils/cle_extension.py" id "$ICI/extension/manifest.json")"
DOSSIER="$HOME/Library/Application Support/Google/Chrome/NativeMessagingHosts"

mkdir -p "$DOSSIER" "$DONNEES/hote" "$DONNEES/cache" "$DONNEES/exports"
cp "$ICI/hote/hote.py" "$ICI/hote/glossaire.py" "$DONNEES/hote/"
chmod +x "$DONNEES/hote/hote.py"
/usr/bin/python3 - "$DOSSIER/com.raji.vocab_series.json" "$DONNEES/hote/hote.py" "$ID" <<'PY'
import json, sys
chemin, hote, id_ = sys.argv[1:4]
json.dump({
    "name": "com.raji.vocab_series",
    "description": "Vocab séries : traduction des sous-titres Crunchyroll",
    "path": hote,
    "type": "stdio",
    "allowed_origins": ["chrome-extension://%s/" % id_],
}, open(chemin, "w"), indent=2, ensure_ascii=False)
PY
echo "Hôte installé dans $DONNEES/hote pour l'extension $ID"
