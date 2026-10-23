"""Une photo maison par imprimé ou coloris, à la place des photos AliExpress de variante (Raji, 23/10).

Doudou plat (11 imprimés) et doudou oie (16 coloris) : chaque variante pointait sa photo fournisseur,
seule vue de son imprimé (photos_fournisseur.py les saute). Ici : img2img ChatGPT, scène = couverture
du carrousel de la fiche, produit = photo fournisseur de la variante. La variante vedette, déjà
montrée par la couverture, prend la couverture sans génération.
Usage : python3 variantes_photos.py --generer [handle]   (reprend là où la série s'est arrêtée)
        python3 variantes_photos.py --publier [handle]   (rattache, pointe les variantes, détache les photos AliExpress)
"""
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI / "donnees"))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
from fiches_couleurs import slug  # noqa: E402
import photos_fournisseur as pf  # noqa: E402

IMG2IMG = ICI.parents[2] / "_Scripts" / "chatgpt_img2img.py"
SORTIE = ICI.parent / "visuels" / "variantes"
FICHES = {
    "doudou-plat-lapin-gaze-de-coton": dict(
        vedette="Têtes d'ours", nom="Doudou plat lapin", mot="imprimé",
        consigne="IMPORTANT override: image 2 is the same flat bunny comforter in another print. Keep image 2's print "
                 "EXACTLY: motif, colours, scale and spacing of the pattern, fabric colour, bunny head, ears and knotted "
                 "corners. Lay it on the carpet of image 1 exactly where and how the comforter of image 1 lies, same "
                 "framing, same light. The comforter of image 1 must disappear entirely."),
    "doudou-oie-personnalise": dict(
        vedette="Crème", nom="Doudou oie", mot="coloris",
        consigne="IMPORTANT override: image 2 is the same flat goose comforter in another colour. Keep image 2's goose "
                 "EXACTLY: fabric colour and pattern, head and beak colours, wing tips and feet colours, proportions. "
                 "Lay it on the carpet of image 1 exactly where and how the goose of image 1 lies, same framing, same "
                 "light. The goose of image 1 must disappear entirely. Do not reproduce any letters printed on the fabric."),
}

LIRE = """query($h: String!) { productByIdentifier(identifier: {handle: $h}) { id title
  featuredMedia { id preview { image { url } } }
  media(first: 60) { nodes { id alt ... on MediaImage { image { url } } } }
  variants(first: 30) { nodes { id title media(first: 1) { nodes { id ... on MediaImage { image { url } } } } } } } }"""


def lire(env, handle):
    return graphql(env, LIRE, {"h": handle})["data"]["productByIdentifier"]


def fichier(handle, titre):
    return SORTIE / handle / f"{slug(titre)}.png"


def plan(produit, handle, conf):
    """[(variante, titre, media_fournisseur, png ou None)] des variantes encore en photo AliExpress.
    png None = la variante vedette, qui prend la couverture."""
    lignes = []
    for v in produit["variants"]["nodes"]:
        m = (v["media"]["nodes"] or [None])[0]
        if not m or not pf.est_fournisseur((m.get("image") or {}).get("url")):
            continue
        png = None if v["title"] == conf["vedette"] else fichier(handle, v["title"])
        lignes.append((v["id"], v["title"], m["id"], png))
    return lignes


def _telecharger(url, chemin):
    for essai in range(5):  # coupure DNS vue le 23/10 en pleine série
        try:
            chemin.write_bytes(urllib.request.urlopen(urllib.request.Request(
                url.split("?")[0] + "?width=1200", headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
            return
        except OSError:
            if essai == 4:
                raise
            time.sleep(30)


def generer(env, handle):
    conf = FICHES[handle]
    p = lire(env, handle)
    dossier = SORTIE / handle
    (dossier / "refs").mkdir(parents=True, exist_ok=True)
    scene = dossier / "refs" / "couverture.png"
    if not scene.exists():
        _telecharger(p["featuredMedia"]["preview"]["image"]["url"], scene)
    deja = {f.read_bytes() for f in dossier.glob("*.png")}
    for v in p["variants"]["nodes"]:
        if v["title"] == conf["vedette"]:
            continue
        sortie = fichier(handle, v["title"])
        if sortie.exists():
            continue
        ref = dossier / "refs" / f"{slug(v['title'])}.jpg"
        if not ref.exists():
            _telecharger(v["media"]["nodes"][0]["image"]["url"], ref)
        print(f"{handle} : {v['title']}", flush=True)
        for essai in range(2):
            r = subprocess.run([sys.executable, str(IMG2IMG), str(scene), str(ref), str(sortie), conf["consigne"]],
                               capture_output=True, text=True)
            if r.returncode == 0 and sortie.exists():
                break
            print(f"  échec {essai + 1}/2 : {(r.stdout + r.stderr).strip()[-300:]}", flush=True)
            time.sleep(30)
        else:
            raise SystemExit(f"{handle} {v['title']} : deux échecs, série arrêtée")
        octets = sortie.read_bytes()
        if octets in deja:  # le pilote a repris une image déjà tirée : fil d'un autre envoi
            sortie.unlink()
            raise SystemExit(f"{handle} {v['title']} : rendu identique à une image précédente, série arrêtée")
        deja.add(octets)
        print(f"  ok {sortie.name}", flush=True)


def _ok(rep, cle):
    d = (rep.get("data") or {}).get(cle) or {}
    err = rep.get("errors") or d.get("userErrors") or d.get("mediaUserErrors")
    if err:
        raise RuntimeError(f"{cle} : {err}")
    return d


def _creer(env, produit, png, alt):
    from trio_naissance import televerser
    fid = _ok(graphql(env, """mutation($f: [FileCreateInput!]!) { fileCreate(files: $f) { files { id } userErrors { field message } } }""",
                      {"f": [{"originalSource": televerser(env, png, f"{png.parent.name}-{png.name}"), "alt": alt,
                              "contentType": "IMAGE"}]}), "fileCreate")["files"][0]["id"]
    for _ in range(30):
        st = graphql(env, "query($id: ID!) { node(id: $id) { ... on MediaImage { fileStatus } } }", {"id": fid})["data"]["node"]
        if st and st["fileStatus"] == "READY":
            break
        time.sleep(2)
    _ok(graphql(env, """mutation($f: [FileUpdateInput!]!) { fileUpdate(files: $f) { userErrors { field message } } }""",
                {"f": [{"id": fid, "referencesToAdd": [produit]}]}), "fileUpdate")
    return fid


def publier(env, handle):
    conf = FICHES[handle]
    p = lire(env, handle)
    lignes = plan(p, handle, conf)
    manquantes = [t for _, t, _, png in lignes if png and not fichier(handle, t).exists()]
    if manquantes:
        raise SystemExit(f"{handle} : images pas encore générées {manquantes}")
    for vid, titre, ancien, png in lignes:
        nouveau = p["featuredMedia"]["id"] if png is None else _creer(
            env, p["id"], fichier(handle, titre), f"{conf['nom']} {conf['mot']} {titre.lower()}, posé sur un tapis crème")
        _ok(graphql(env, """mutation($p: ID!, $v: [ProductVariantDetachMediaInput!]!) {
              productVariantDetachMedia(productId: $p, variantMedia: $v) { userErrors { field message } } }""",
                    {"p": p["id"], "v": [{"variantId": vid, "mediaIds": [ancien]}]}), "productVariantDetachMedia")
        _ok(graphql(env, """mutation($p: ID!, $v: [ProductVariantAppendMediaInput!]!) {
              productVariantAppendMedia(productId: $p, variantMedia: $v) { userErrors { field message } } }""",
                    {"p": p["id"], "v": [{"variantId": vid, "mediaIds": [nouveau]}]}), "productVariantAppendMedia")
        _ok(graphql(env, """mutation($f: [FileUpdateInput!]!) { fileUpdate(files: $f) { userErrors { field message } } }""",
                    {"f": [{"id": ancien, "referencesToRemove": [p["id"]]}]}), "fileUpdate")
        print(f"{handle} : {titre} publié", flush=True)


if __name__ == "__main__":
    env = charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, "016bth-kb.myshopify.com")
    action, handles = sys.argv[1], sys.argv[2:] or list(FICHES)
    for h in handles:
        {"--generer": generer, "--publier": publier}[action](env, h)
