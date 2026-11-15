"""Crée ou met à jour les produits « Le Tabouret de Bar » en DRAFT depuis fiches-produits/<slug>.json.

Pour chaque fiche : images du carrousel (assets/carrousels/<carrousel>/0N-*.png, ordre du nom) converties
en JPEG, nommées <handle>-NN-<rôle>.jpg, envoyées par stagedUploadsCreate, puis productSet (DRAFT,
une variante « Lot de 2 », prix provisoire tagué prix-provisoire, metafields tb.*, SEO, tags de collections).
Idempotent : un produit au même handle est mis à jour, ses images ne sont renvoyées que s'il n'en a pas.

Usage : python -I _Scripts/tb_produits.py [slug ...]   (sans argument : toutes les fiches .json)
"""
from __future__ import annotations

import io
import json
import re
import sys
from pathlib import Path

# 14/11 : l'antivirus AVG intercepte le HTTPS (certificat « AVG Web/Mail Shield Root ») ; on utilise le magasin
# de certificats du système (qui fait confiance à cette racine) au lieu du paquet certifi. La vérification reste active.
try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import shopify_admin as sa  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
NICHE = RACINE / "Niches/tabouret-de-bar"
FICHES = NICHE / "fiches-produits"


def images_carrousel(carrousel: str) -> list[Path]:
    d = NICHE / "assets/carrousels" / carrousel
    return sorted(p for p in d.glob("[0-9][0-9]-*.png"))


def jpeg(p: Path) -> bytes:
    im = Image.open(p).convert("RGB")
    b = io.BytesIO()
    im.save(b, "JPEG", quality=86, optimize=True, progressive=True)
    return b.getvalue()


def envoyer_image(nom: str, data: bytes) -> str:
    m = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
      stagedTargets { url resourceUrl parameters { name value } } userErrors { field message } } }"""
    t = sa.gql(m, {"input": [{"resource": "IMAGE", "filename": nom, "mimeType": "image/jpeg",
                               "httpMethod": "POST", "fileSize": str(len(data))}]})["stagedUploadsCreate"]["stagedTargets"][0]
    champs = {p["name"]: p["value"] for p in t["parameters"]}
    r = requests.post(t["url"], data=champs, files={"file": (nom, data, "image/jpeg")}, timeout=180)
    if r.status_code not in (200, 201, 204):
        raise sa.ShopifyError(f"envoi {nom} : HTTP {r.status_code} {r.text[:300]}")
    return t["resourceUrl"]


def produit_existant(handle: str) -> dict | None:
    q = """query($q:String!){ products(first:1, query:$q){ nodes { id handle status media(first:1){ nodes { id } } } } }"""
    n = sa.gql(q, {"q": f"handle:{handle}"})["products"]["nodes"]
    return n[0] if n and n[0]["handle"] == handle else None


def metafield(cle: str, valeur, typ: str = "single_line_text_field") -> dict:
    if isinstance(valeur, list):
        valeur, typ = "\n".join(valeur), "multi_line_text_field"
    return {"namespace": "tbar", "key": cle, "type": typ, "value": valeur}


def construire_entree(f: dict, fichiers: list[dict] | None, existant: dict | None) -> dict:
    lot = int(f.get("lot", 2))
    nom_lot = "À l'unité" if lot == 1 else f"Lot de {lot}"
    variante = {"optionValues": [{"optionName": "Quantité", "name": nom_lot}],
                "price": f"{f['prix_provisoire']:.2f}", "sku": "TB-" + f["temu"],
                "inventoryPolicy": "CONTINUE",
                "inventoryItem": {"tracked": False, "requiresShipping": True}}
    if f.get("poids_kg"):
        variante["inventoryItem"]["measurement"] = {"weight": {"value": round(f["poids_kg"] * lot, 2), "unit": "KILOGRAMS"}}
    entree = {
        "title": f["titre"], "handle": f["handle"], "descriptionHtml": f["description_html"],
        "vendor": "Le Tabouret de Bar", "productType": "Tabouret de bar", "status": "DRAFT",
        "tags": sorted(set(f["tags"] + ["prix-provisoire", "temu-" + f["temu"]])),
        "seo": {"title": f["seo_titre"], "description": f["seo_description"]},
        "productOptions": [{"name": "Quantité", "values": [{"name": nom_lot}]}],
        "variants": [variante],
        "metafields": [metafield("puces", f["puces"]), metafield("caracteristiques", f["caracteristiques"]),
                       metafield("faq", f["faq"]), metafield("couleur", f["couleur"]),
                       metafield("couleur_hex", f["couleur_hex"]), metafield("accroche", f["accroche"])],
    }
    if fichiers is not None:
        entree["files"] = fichiers
    if existant:
        entree["id"] = existant["id"]
        # Un produit déjà créé garde son statut : relancer le script ne doit jamais retirer un produit en ligne.
        entree["status"] = existant.get("status", "DRAFT")
    return entree


def collections_de(f: dict) -> list[str]:
    """Règle de Raji (15/11) : une fiche = une seule collection, la 1re de ses tags, et son titre doit en porter le mot.
    Une chaise va aussi dans la page mère « chaise-de-bar »."""
    from tb_collections_seo import porte_mot_cle
    mere = f["tags"][0]
    if not porte_mot_cle(f["titre"], mere):
        raise ValueError(f"{f.get('slug', '?')} : le titre « {f['titre']} » ne porte pas le mot de sa collection {mere}")
    return [mere] + (["chaise-de-bar"] if mere.startswith("chaise-de-bar-") else [])


MOT_CLE = re.compile(r"tabourets?(?:\s+\S+){0,2}\s+de\s+bar", re.I)


def titres_sans_mot_cle(html: str) -> list[str]:
    """Règle de Raji (13/11) : chaque Hn contient « tabouret de bar », éventuellement coupé (« tabourets hauts de bar »)."""
    titres = [" ".join(re.sub(r"<[^>]+>", " ", h).split()) for h in re.findall(r"<h[1-6][^>]*>(.*?)</h[1-6]>", html, re.S)]
    return [t for t in titres if not MOT_CLE.search(t)]


def traiter(slug: str) -> None:
    f = json.loads((FICHES / f"{slug}.json").read_text(encoding="utf-8"))
    fautifs = titres_sans_mot_cle(f["description_html"])
    if fautifs:
        raise ValueError(f"{slug} : titres sans « tabouret de bar » dans la description : {fautifs}")
    existant = produit_existant(f["handle"])
    from tb_copies import charger_copies, tags_original
    f["tags"] = tags_original(f["tags"], [c["collection"] for c in charger_copies() if c["copie_de"] == f["slug"]])  # collections cédées aux copies
    f["tags"] = collections_de(f)
    from tb_descriptions_seo import description_rendue
    f["description_html"] = description_rendue(f)  # lien vers le produit suivant + espaces insécables
    fichiers = None
    if not existant or not existant["media"]["nodes"]:
        imgs = images_carrousel(f["carrousel"])
        assert len(imgs) == len(f["alts"]), f"{slug} : {len(imgs)} images pour {len(f['alts'])} alts"
        fichiers = []
        for i, (p, alt) in enumerate(zip(imgs, f["alts"]), 1):
            role = re.sub(r"^\d+-", "", p.stem)
            nom = f"{f['handle']}-{i:02d}-{role}.jpg"
            fichiers.append({"originalSource": envoyer_image(nom, jpeg(p)), "alt": alt, "contentType": "IMAGE", "filename": nom})
    m = """mutation($input: ProductSetInput!, $sync: Boolean){ productSet(input:$input, synchronous:$sync){
      product { id handle status totalVariants media(first:20){ nodes { alt } } } userErrors { field message code } } }"""
    p = sa.gql(m, {"input": construire_entree(f, fichiers, existant), "sync": True})["productSet"]["product"]
    print(f"{p['handle']} | {p['status']} | {len(p['media']['nodes'])} images | {p['id']}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sa.assert_shop()
    slugs = sys.argv[1:] or sorted(p.stem for p in FICHES.glob("*.json"))
    for s in slugs:
        traiter(s)
