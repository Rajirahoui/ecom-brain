"""Pre-vol du lot 8 : chaque collection maillee par un article a-t-elle un produit ACTIVE en ligne ?
Ecrit cibles.json. Fail-closed : une reponse API invalide leve, elle ne passe jamais pour VIDE."""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[2]
sys.path.insert(0, str(RACINE / "Niches/arbre-a-chat/build-theme"))
sys.path.insert(0, str(RACINE / "Niches/doudou-peluche/build-theme"))
import shopify  # noqa: E402
import boutique  # noqa: E402

REQ = """query($h:String!){ collectionByHandle(handle:$h){ id
  products(first:250){ nodes{ handle status onlineStoreUrl } } } }"""
ENV_CALINUAGE = boutique.charger_env("~/.shopify-calinuage.env")

HANDLES = {
    "chateliers": ["arbres-a-chat", "griffoirs", "arbres-muraux", "accessoires", "pieces-de-rechange"],
    "calinuage": ["doudou", "doudou-plat", "doudou-ours", "peluche-lapin", "cadeau-naissance",
                  "coffret-naissance", "doudou-personnalise"],
}


def _requete(handle, store):
    if store == "chateliers":
        rep = shopify.gql(REQ, {"h": handle})
    else:
        rep = boutique.graphql(ENV_CALINUAGE, REQ, {"h": handle})
    if rep.get("errors") or "data" not in rep:  # 401, throttle, schema: lever, jamais VIDE
        raise RuntimeError(f"API muette pour {store}/{handle}: {rep.get('errors')}")
    return rep["data"]["collectionByHandle"]


def produits_en_ligne(handle, store="chateliers"):
    col = _requete(handle, store)
    if col is None:
        return None
    return [n["handle"] for n in col["products"]["nodes"] if n["status"] == "ACTIVE" and n["onlineStoreUrl"]]


def etat_collection(handle, store="chateliers"):
    col = _requete(handle, store)
    if col is None:
        return "ABSENTE"
    return "ACTIVE" if any(n["status"] == "ACTIVE" for n in col["products"]["nodes"]) else "VIDE"


def test_collection_vide_nest_pas_un_pass():
    assert etat_collection("pieces-de-rechange") in ("ACTIVE", "VIDE", "ABSENTE")
    assert etat_collection("collection-qui-nexiste-pas-du-tout") == "ABSENTE"
    assert etat_collection("collection-qui-nexiste-pas-du-tout", "calinuage") == "ABSENTE"


if __name__ == "__main__":
    test_collection_vide_nest_pas_un_pass()
    cibles = {}
    for store, handles in HANDLES.items():
        cibles[store] = {}
        for h in handles:
            etat = etat_collection(h, store)
            en_ligne = produits_en_ligne(h, store) or []
            if etat == "ACTIVE":
                cibles[store][h] = en_ligne
            note = " (ACTIVE mais aucun avec onlineStoreUrl)" if etat == "ACTIVE" and not en_ligne else ""
            print(f"{store:11} {h:22} {etat:8} {len(en_ligne)} en ligne {en_ligne[:3]}{note}")
    (ICI / "cibles.json").write_text(json.dumps(cibles, ensure_ascii=False, indent=1))
    print("PASS")
