"""Publie le carrousel d'une declinaison puis detache la photo fournisseur (variante -> couverture).
Usage : python3 outils/publier_declinaison.py <cle> [<cle> ...]"""
import sys
from pathlib import Path
ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI / "donnees"))
import carrousel_peluches as cp
import photos_fournisseur as pf
from boutique import charger_env, graphql, verifier_boutique

env = charger_env("~/.shopify-calinuage.env")
verifier_boutique(env, "016bth-kb.myshopify.com")
Q = """query($h: String!) { productByIdentifier(identifier: {handle: $h}) { id handle status
  media(first: 50) { nodes { id alt ... on MediaImage { image { url } } } }
  variants(first: 100) { nodes { id media(first: 1) { nodes { id } } } } } }"""
for cle in sys.argv[1:]:
    print("==", cle, flush=True)
    cp.publier(cle)
    h = cp.GALERIES[cle]["handle"]
    f = graphql(env, Q, {"h": h})["data"]["productByIdentifier"]
    p = pf.plan(f)
    if p:
        pf.appliquer(env, p)
    f = graphql(env, Q, {"h": h})["data"]["productByIdentifier"]
    four = [m for m in f["media"]["nodes"] if pf.est_fournisseur((m.get("image") or {}).get("url"))]
    couv = f["media"]["nodes"][0]["id"]
    var_ok = all(v["media"]["nodes"] and v["media"]["nodes"][0]["id"] == couv for v in f["variants"]["nodes"])
    print(f"  {h}: {f['status']} {len(f['media']['nodes'])} photos, fournisseur {len(four)}, variantes sur couverture {var_ok}", flush=True)
    assert not four and var_ok and f["status"] == "DRAFT"
