"""Clé publique qui fixe l'identifiant de l'extension non empaquetée.

Sans le champ `key` du manifest, Chrome dérive l'identifiant du chemin du dossier, et l'hôte natif,
qui n'autorise qu'un identifiant précis, casserait au moindre déplacement.

    python3 cle_extension.py nouvelle          → {"key": ..., "id": ...}
    python3 cle_extension.py id manifest.json  → l'identifiant du manifest
"""
import base64
import hashlib
import json
import subprocess
import sys


def id_depuis_der(der):
    return "".join(chr(ord("a") + int(ch, 16)) for ch in hashlib.sha256(der).hexdigest()[:32])


def id_depuis_cle(cle_b64):
    return id_depuis_der(base64.b64decode(cle_b64))


def generer():
    privee = subprocess.run(["openssl", "genrsa", "2048"], capture_output=True, check=True).stdout
    der = subprocess.run(["openssl", "rsa", "-pubout", "-outform", "DER"], input=privee,
                         capture_output=True, check=True).stdout
    cle = base64.b64encode(der).decode("ascii")
    return cle, id_depuis_cle(cle)


if __name__ == "__main__":
    if sys.argv[1:2] == ["nouvelle"]:
        cle, id_ = generer()
        print(json.dumps({"key": cle, "id": id_}))
    elif sys.argv[1:2] == ["id"] and len(sys.argv) == 3:
        with open(sys.argv[2], encoding="utf-8") as f:
            print(id_depuis_cle(json.load(f)["key"]))
    else:
        sys.exit(__doc__)
