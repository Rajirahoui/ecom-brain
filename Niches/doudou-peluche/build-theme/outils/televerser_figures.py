"""Téléverse les figures d'article dans Shopify Files et rend leurs URL CDN.

Les photos viennent de Pexels (libres), recadrées en 1400 x 788 côté serveur Pexels puis
converties en PNG : le CDN Shopify ne négocie pas le webp, il sert du PNG ou du JPEG.

Usage : python3 outils/televerser_figures.py <dossier> [--json fichier]
        Le dossier contient des `fig-<handle>.png`. Le résultat est écrit dans
        `articles/figures.json`, que poser_figures.py relit.
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

ENV = "~/.shopify-calinuage.env"
DOMAINE = "016bth-kb.myshopify.com"


def stager(env, chemin):
    requete = """mutation($input:[StagedUploadInput!]!){
      stagedUploadsCreate(input:$input){
        stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }"""
    r = graphql(env, requete, {"input": [{
        "filename": chemin.name, "mimeType": "image/png",
        "resource": "FILE", "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]
    if r["userErrors"]:
        raise RuntimeError(r["userErrors"])
    cible = r["stagedTargets"][0]
    commande = ["curl", "-sS", "-X", "POST", cible["url"]]
    for p in cible["parameters"]:
        commande += ["-F", f"{p['name']}={p['value']}"]
    commande += ["-F", f"file=@{chemin}"]
    subprocess.run(commande, check=True, capture_output=True)
    return cible["resourceUrl"]


def creer(env, source, alt):
    requete = """mutation($files:[FileCreateInput!]!){
      fileCreate(files:$files){ files{ id fileStatus alt } userErrors{ message } } }"""
    r = graphql(env, requete, {"files": [{
        "originalSource": source, "contentType": "IMAGE", "alt": alt}]})["data"]["fileCreate"]
    if r["userErrors"]:
        raise RuntimeError(r["userErrors"])
    return r["files"][0]["id"]


def url_cdn(env, gid, essais=20):
    """Shopify traite le fichier en arrière-plan : l'URL n'existe qu'une fois READY."""
    requete = """query($id:ID!){ node(id:$id){ ... on MediaImage {
      fileStatus image{ url width height } } } }"""
    for _ in range(essais):
        n = graphql(env, requete, {"id": gid})["data"]["node"]
        if n and n["fileStatus"] == "READY" and n["image"]:
            return n["image"]
        time.sleep(3)
    raise RuntimeError(f"{gid} jamais READY")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("--json", default=str(ICI / "articles" / "figures.json"))
    args = ap.parse_args()

    env = charger_env(ENV)
    verifier_boutique(env, DOMAINE)
    legendes = json.loads((ICI / "articles" / "legendes.json").read_text())

    sortie = {}
    for png in sorted(Path(args.dossier).glob("fig-*.png")):
        handle = png.stem[4:]
        alt = legendes[handle]["alt"]
        img = url_cdn(env, creer(env, stager(env, png), alt))
        sortie[handle] = {"url": img["url"], "width": img["width"], "height": img["height"],
                          "alt": alt, "legende": legendes[handle]["legende"]}
        print(f"{handle:28} {img['width']}x{img['height']}  {img['url']}")
    Path(args.json).write_text(json.dumps(sortie, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
