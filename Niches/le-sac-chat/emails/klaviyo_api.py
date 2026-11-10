"""Appel de l'API Klaviyo du compte le-sac-chat, via le wrapper testé `_Scripts/klaviyo-api.sh`."""
import json
import pathlib
import subprocess
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[3]
WRAPPER = RACINE / "_Scripts" / "klaviyo-api.sh"


def api(methode, chemin, corps=None, tolerer=False):
    fichier = None
    if corps is not None:
        fichier = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
        json.dump(corps, fichier, ensure_ascii=False)
        fichier.close()
    args = ["sh", str(WRAPPER), "le-sac-chat", methode, chemin] + ([fichier.name] if fichier else [])
    sortie = subprocess.run(args, capture_output=True, text=True, check=True).stdout
    if fichier:
        pathlib.Path(fichier.name).unlink()
    rep = json.loads(sortie) if sortie.strip() else {}
    if "errors" in rep and not tolerer:
        sys.exit("%s %s : %s" % (methode, chemin, json.dumps(rep["errors"], ensure_ascii=False)[:800]))
    return rep
