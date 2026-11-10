"""Passe en WebP les images du blog de le-sac-chat (image à la une + images dans le texte).

Pour chaque image PNG ou JPEG hébergée chez Shopify :
  1. on télécharge l'original sur cdn.shopify.com (jamais par la vitrine) ;
  2. on le convertit en WebP avec cwebp ;
  3. on crée un fichier `<même nom>.webp` dans Contenu > Fichiers ;
  4. on remplace l'adresse dans l'article (image à la une ou balise <img>).
Les anciens fichiers restent en place. Chaque remplacement est noté dans
sauvegardes-2026-11-01/webp-articles.jsonl, avec le texte de l'article avant.

Usage :
    python3 convertir_webp_articles.py            # aperçu
    python3 convertir_webp_articles.py --ecrire
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from admin import gql  # noqa: E402
from convertir_webp import _attendre_prets, _envoyer  # noqa: E402

JOURNAL = os.path.join(ICI, "sauvegardes-2026-11-01", "webp-articles.jsonl")
BOUTIQUE = "https://cdn.shopify.com/s/files/1/0999/6550/1780/"
IMG_SHOPIFY = re.compile(r'(?:https?:)?//(?:cdn\.shopify\.com/s/files/1/0999/6550/1780/|le-sac-chat\.com/cdn/shop/)'
                         r'(files|articles)/([^"?\s]+?\.(?:png|jpe?g))(\?[^"\s]*)?', re.I)


def _articles():
    out, c = [], None
    while True:
        d = gql("""query($c:String){ articles(first:50, after:$c){ pageInfo{hasNextPage endCursor}
            nodes{ id title handle image{ url altText } body } } }""", {"c": c})["articles"]
        out += d["nodes"]
        if not d["pageInfo"]["hasNextPage"]:
            return out
        c = d["pageInfo"]["endCursor"]


def _vers_webp(dossier, nom, alt, cache, tmp):
    """Crée (une seule fois par image) le fichier WebP et renvoie son adresse CDN."""
    cle = f"{dossier}/{nom}"
    if cle in cache:
        return cache[cle]
    src = os.path.join(tmp, "src")
    dest = os.path.join(tmp, "dest.webp")
    req = urllib.request.Request(BOUTIQUE + cle, headers={"Accept": "image/png,image/jpeg;q=0.9", "User-Agent": "le-sac-chat-webp/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r, open(src, "wb") as f:
        f.write(r.read())
    qualite = "90" if nom.lower().endswith(".png") else "85"
    subprocess.run(["cwebp", "-quiet", "-q", qualite, "-m", "6", "-sharp_yuv", "-metadata", "none", src, "-o", dest], check=True)
    nom_webp = nom.rsplit(".", 1)[0] + ".webp"
    d = gql("""mutation($f:[FileCreateInput!]!){ fileCreate(files:$f){ files{ id } userErrors{ message } } }""",
            {"f": [{"originalSource": _envoyer(dest, nom_webp), "contentType": "IMAGE", "filename": nom_webp, "alt": alt or ""}]})["fileCreate"]
    if d["userErrors"]:
        raise RuntimeError(d["userErrors"])
    fid = d["files"][0]["id"]
    etat = _attendre_prets([fid])[fid]
    if etat["fileStatus"] != "READY":
        raise RuntimeError(f"{cle} : traitement Shopify en échec")
    cache[cle] = {"url": etat["image"]["url"], "id": fid, "avant": os.path.getsize(src), "apres": os.path.getsize(dest)}
    time.sleep(0.5)
    return cache[cle]


def main(ecrire):
    cache, total_img, total_art = {}, 0, 0
    with tempfile.TemporaryDirectory() as tmp:
        for a in _articles():
            image = a.get("image") or {}
            une = IMG_SHOPIFY.search(image.get("url") or "")
            dans_texte = list(IMG_SHOPIFY.finditer(a.get("body") or ""))
            if not une and not dans_texte:
                continue
            total_art += 1
            total_img += bool(une) + len(dans_texte)
            print(f"## {a['handle'][:70]} : une={'oui' if une else 'non'}, texte={len(dans_texte)}")
            if not ecrire:
                continue
            entree = {}
            if une:
                nv = _vers_webp(une.group(1), une.group(2), image.get("altText"), cache, tmp)
                entree["image"] = {"url": nv["url"], "altText": image.get("altText") or a["title"]}
            corps = a.get("body") or ""
            if dans_texte:
                nouveau = corps
                for m in dans_texte:
                    debut = max(0, corps.rfind("<img", 0, m.start()))
                    alt = re.search(r'alt="([^"]*)"', corps[debut:corps.find(">", m.end()) + 1])
                    nv = _vers_webp(m.group(1), m.group(2), alt.group(1) if alt else "", cache, tmp)
                    # garder les réglages d'affichage (width…) de l'adresse d'origine, pas sa version
                    reste = re.sub(r"^\?v=\d+", "", m.group(3) or "")
                    reste = reste if reste.startswith(("&", "&amp;")) else ("&amp;" + reste.lstrip("?") if reste else "")
                    nouveau = nouveau.replace(m.group(0), nv["url"] + reste, 1)
                entree["body"] = nouveau
            d = gql("""mutation($id:ID!,$a:ArticleUpdateInput!){ articleUpdate(id:$id, article:$a){ article{ id image{ url } } userErrors{ field message } } }""",
                    {"id": a["id"], "a": entree})["articleUpdate"]
            if d["userErrors"]:
                print("   ERREUR :", d["userErrors"])
                continue
            with open(JOURNAL, "a", encoding="utf-8") as j:
                j.write(json.dumps({"article": a["id"], "handle": a["handle"], "image_avant": image.get("url"),
                                    "image_apres": (d["article"]["image"] or {}).get("url"),
                                    "corps_avant": corps if dans_texte else None}, ensure_ascii=False) + "\n")
            print("   ok :", (d["article"]["image"] or {}).get("url", "")[-60:])
    print(f"{total_art} articles, {total_img} images", "converties" if ecrire else "à convertir")
    if cache:
        avant = sum(v["avant"] for v in cache.values())
        apres = sum(v["apres"] for v in cache.values())
        print(f"poids des originaux : {avant / 1e6:.1f} Mo -> {apres / 1e6:.1f} Mo en WebP")


if __name__ == "__main__":
    main("--ecrire" in sys.argv)
