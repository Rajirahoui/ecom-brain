#!/usr/bin/env python3
"""Tests de _Scripts/klaviyo-api.sh — le wrapper curl de l'API Klaviyo, un compte par store.

Lancer : python3 _Scripts/test_klaviyo_api.py
Zero dependance externe : ce vault ne porte pas de venv de test.

Le vrai curl n'est jamais appele : un faux `curl`, place en tete du PATH, recrache ses
arguments un par ligne. HOME pointe vers un dossier temporaire, donc la vraie cle d'un
store n'est jamais lue.
"""

import os
import stat
import subprocess
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "klaviyo-api.sh"
FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print("ok   %s" % nom)
    else:
        FAILED.append(nom)
        print("FAIL %s %s" % (nom, detail))


def lancer(args, avec_env=True, home=None):
    """Execute le wrapper avec un faux curl ; rend (code, sortie, erreurs)."""
    home = home or tempfile.mkdtemp()
    faux_bin = Path(tempfile.mkdtemp())
    faux_curl = faux_bin / "curl"
    faux_curl.write_text('#!/bin/sh\nfor a in "$@"; do printf "%s\\n" "$a"; done\n')
    faux_curl.chmod(faux_curl.stat().st_mode | stat.S_IEXEC)
    if avec_env:
        dossier = Path(home) / ".claude"
        dossier.mkdir(parents=True, exist_ok=True)
        env_file = dossier / "estrora-klaviyo.env"
        env_file.write_text("KLAVIYO_PUBLIC_KEY=PUB123\nKLAVIYO_PRIVATE_KEY=pk_test_456\nKLAVIYO_REVISION=2026-07-15\n")
        env_file.chmod(0o600)
    env = dict(os.environ, HOME=home, PATH="%s:%s" % (faux_bin, os.environ["PATH"]))
    r = subprocess.run(["sh", str(SCRIPT)] + args, capture_output=True, text=True, env=env)
    return r.returncode, r.stdout, r.stderr


# 1. Sans argument : l'usage, et un code d'erreur.
code, out, err = lancer([])
check("sans argument -> echec", code != 0, "code=%s" % code)
check("sans argument -> usage affiche", "klaviyo-api.sh <store>" in out + err, out + err)

# 2. Un nom de store qui sortirait de ~/.claude est refuse.
code, out, err = lancer(["../estrora", "GET", "/api/lists/"])
check("store invalide -> echec", code != 0, "code=%s" % code)
check("store invalide -> message clair", "Nom de store invalide" in err, err)

# 3. Fichier de cle absent : on le dit, avec son chemin.
code, out, err = lancer(["estrora", "GET", "/api/lists/"], avec_env=False)
check("cle absente -> echec", code != 0, "code=%s" % code)
check("cle absente -> chemin cite", "estrora-klaviyo.env" in err and "Clé Klaviyo absente" in err, err)

# 4. GET : bonne URL, bons en-tetes, pas de corps.
code, out, err = lancer(["estrora", "GET", "/api/lists/"])
lignes = out.splitlines()
check("GET -> succes", code == 0, err)
check("GET -> methode", "-X" in lignes and lignes[lignes.index("-X") + 1] == "GET" if "-X" in lignes else False, out)
check("GET -> URL Klaviyo", "https://a.klaviyo.com/api/lists/" in lignes, out)
check("GET -> cle du store", "Authorization: Klaviyo-API-Key pk_test_456" in lignes, out)
check("GET -> revision", "revision: 2026-07-15" in lignes, out)
check("GET -> accept JSON:API", "accept: application/vnd.api+json" in lignes, out)
check("GET -> pas de content-type", not any(l.startswith("content-type") for l in lignes), out)

# 5. POST avec corps : content-type et -d @fichier.
corps = Path(tempfile.mkdtemp()) / "payload.json"
corps.write_text('{"data": {}}')
code, out, err = lancer(["estrora", "POST", "/api/flows/", str(corps)])
lignes = out.splitlines()
check("POST -> content-type", "content-type: application/vnd.api+json" in lignes, out)
check("POST -> corps envoye", "@%s" % corps in lignes, out)

# 6. Corps introuvable : echec avant tout appel.
code, out, err = lancer(["estrora", "POST", "/api/flows/", "/nulle/part.json"])
check("corps absent -> echec", code != 0, "code=%s" % code)
check("corps absent -> message", "Fichier introuvable" in err, err)
check("corps absent -> aucun appel", "https://a.klaviyo.com/api/flows/" not in out, out)

# 7. Un chemin hors /api/ est refuse : la cle ne part jamais vers un autre hote.
code, out, err = lancer(["estrora", "GET", "https://evil.example/api/lists/"])
check("chemin hors /api/ -> echec", code != 0, "code=%s" % code)
check("chemin hors /api/ -> aucun appel", "Authorization: Klaviyo-API-Key pk_test_456" not in out, out)
check("chemin hors /api/ -> message", "Chemin invalide" in err, err)

print()
if FAILED:
    print("%d echec(s) : %s" % (len(FAILED), ", ".join(FAILED)))
    raise SystemExit(1)
print("tous les tests passent")
