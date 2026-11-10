"""Passe en WebP les images des fiches produit de le-sac-chat.

Pour chaque image PNG ou JPEG d'une fiche :
  1. on télécharge l'original (lien signé Shopify, pas la vitrine) ;
  2. on le convertit en WebP avec cwebp (q 90 pour les visuels à texte, q 85 pour les photos) ;
  3. on crée un nouveau fichier `<même nom>.webp` avec le même texte alternatif ;
  4. on l'attache à la fiche, à la même place, et on le relie aux mêmes variantes ;
  5. on détache l'ancien de la fiche. L'ancien fichier reste dans Contenu > Fichiers :
     son lien marche toujours (e-mails, articles) et le retour arrière reste possible.

Chaque remplacement est noté dans sauvegardes-2026-11-01/webp-produits.jsonl.

Usage :
    python3 convertir_webp.py --produit <handle>            # aperçu
    python3 convertir_webp.py --produit <handle> --ecrire
    python3 convertir_webp.py --tous --ecrire
"""
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from admin import gql  # noqa: E402

JOURNAL = os.path.join(ICI, "sauvegardes-2026-11-01", "webp-produits.jsonl")

Q_PRODUIT = """query($q:String!){ products(first:1, query:$q){ nodes{ id handle title
  variants(first:100){ nodes{ id media(first:5){ nodes{ id } } } }
  media(first:100){ nodes{ id mediaContentType alt status
    ... on MediaImage{ mimeType image{ url width height } originalSource{ url fileSize } } } } } } }"""


def _produit(handle):
    n = gql(Q_PRODUIT, {"q": f"handle:{handle}"})["products"]["nodes"]
    return n[0] if n else None


def _telecharger(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "le-sac-chat-webp/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as f:
        f.write(r.read())


def _convertir(src, dest, mime):
    qualite = "90" if mime == "image/png" else "85"
    subprocess.run(["cwebp", "-quiet", "-q", qualite, "-m", "6", "-sharp_yuv", "-metadata", "none", src, "-o", dest], check=True)


def _envoyer(chemin, nom):
    taille = str(os.path.getsize(chemin))
    d = gql("""mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){
        stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }""",
            {"i": [{"resource": "IMAGE", "filename": nom, "mimeType": "image/webp", "httpMethod": "POST", "fileSize": taille}]}
            )["stagedUploadsCreate"]
    if d["userErrors"]:
        raise RuntimeError(d["userErrors"])
    t = d["stagedTargets"][0]
    cmd = ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-X", "POST", t["url"]]
    for p in t["parameters"]:
        cmd += ["-F", f'{p["name"]}={p["value"]}']
    cmd += ["-F", f"file=@{chemin};type=image/webp"]
    code = subprocess.check_output(cmd).decode().strip()
    if code not in ("200", "201", "204"):
        raise RuntimeError(f"envoi HTTP {code}")
    return t["resourceUrl"]


def _attendre_prets(ids):
    q = """query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage{ id fileStatus image{ url } } } }"""
    for _ in range(90):
        n = gql(q, {"ids": ids})["nodes"]
        etats = {x["id"]: x for x in n if x}
        if all(etats.get(i, {}).get("fileStatus") in ("READY", "FAILED") for i in ids):
            return etats
        time.sleep(2)
    raise RuntimeError("fichiers pas prêts après 3 min")


def _nom_webp(url):
    nom = url.split("/")[-1].split("?")[0]
    return nom.rsplit(".", 1)[0] + ".webp"


def convertir_produit(handle, ecrire):
    p = _produit(handle)
    if not p:
        print(f"## {handle} : introuvable")
        return
    medias = p["media"]["nodes"]
    a_faire = [m for m in medias if m["mediaContentType"] == "IMAGE" and m.get("mimeType") in ("image/png", "image/jpeg")]
    print(f"## {handle} : {len(medias)} médias, {len(a_faire)} à passer en WebP")
    if not a_faire or not ecrire:
        for m in a_faire:
            print(f"   {m['mimeType']:10} {m['originalSource']['fileSize'] or 0:>9} o  {m['image']['url'].split('/')[-1].split('?')[0][:70]}")
        return
    with tempfile.TemporaryDirectory() as tmp:
        nouveaux = {}
        for m in a_faire:
            src = os.path.join(tmp, "src")
            dest = os.path.join(tmp, m["id"].split("/")[-1] + ".webp")
            _telecharger(m["originalSource"]["url"], src)
            _convertir(src, dest, m["mimeType"])
            nom = _nom_webp(m["image"]["url"])
            nouveaux[m["id"]] = {"chemin": dest, "nom": nom, "ressource": _envoyer(dest, nom),
                                 "avant_octets": os.path.getsize(src), "apres_octets": os.path.getsize(dest)}
        d = gql("""mutation($f:[FileCreateInput!]!){ fileCreate(files:$f){ files{ id } userErrors{ field message code } } }""",
                {"f": [{"originalSource": v["ressource"], "contentType": "IMAGE", "filename": v["nom"],
                        "alt": next(m["alt"] for m in a_faire if m["id"] == k)} for k, v in nouveaux.items()]})["fileCreate"]
        if d["userErrors"]:
            raise RuntimeError(d["userErrors"])
        for (ancien, v), f in zip(nouveaux.items(), d["files"]):
            v["id"] = f["id"]
        etats = _attendre_prets([v["id"] for v in nouveaux.values()])
        rates = [k for k, v in nouveaux.items() if etats[v["id"]]["fileStatus"] != "READY"]
        if rates:
            print("   ÉCHEC de traitement Shopify, anciennes images gardées :", rates)
            for k in rates:
                nouveaux.pop(k)
        if not nouveaux:
            return
        # 1. attacher les nouveaux fichiers à la fiche
        d = gql("""mutation($f:[FileUpdateInput!]!){ fileUpdate(files:$f){ files{ id } userErrors{ field message code } } }""",
                {"f": [{"id": v["id"], "referencesToAdd": [p["id"]]} for v in nouveaux.values()]})["fileUpdate"]
        if d["userErrors"]:
            raise RuntimeError(d["userErrors"])
        # 2. remettre chaque image à sa place (les anciennes passent derrière)
        final = [nouveaux[m["id"]]["id"] if m["id"] in nouveaux else m["id"] for m in medias]
        d = gql("""mutation($id:ID!,$m:[MoveInput!]!){ productReorderMedia(id:$id, moves:$m){ job{ id } mediaUserErrors{ field message } } }""",
                {"id": p["id"], "m": [{"id": i, "newPosition": str(n)} for n, i in enumerate(final)]})["productReorderMedia"]
        if d["mediaUserErrors"]:
            raise RuntimeError(d["mediaUserErrors"])
        if d["job"]:
            for _ in range(60):
                if gql("""query($id:ID!){ job(id:$id){ done } }""", {"id": d["job"]["id"]})["job"]["done"]:
                    break
                time.sleep(1)
        # 3. variantes : noter qui portait quelle image
        liens = [(v["id"], v["media"]["nodes"][0]["id"]) for v in p["variants"]["nodes"]
                 if v["media"]["nodes"] and v["media"]["nodes"][0]["id"] in nouveaux]
        # 4. détacher les anciennes images de la fiche (le fichier reste dans Fichiers)
        d = gql("""mutation($f:[FileUpdateInput!]!){ fileUpdate(files:$f){ files{ id } userErrors{ field message code } } }""",
                {"f": [{"id": k, "referencesToRemove": [p["id"]]} for k in nouveaux]})["fileUpdate"]
        if d["userErrors"]:
            raise RuntimeError(d["userErrors"])
        if liens:
            d = gql("""mutation($p:ID!,$v:[ProductVariantAppendMediaInput!]!){ productVariantAppendMedia(productId:$p, variantMedia:$v){
                userErrors{ field message code } } }""",
                    {"p": p["id"], "v": [{"variantId": vid, "mediaIds": [nouveaux[mid]["id"]]} for vid, mid in liens]})["productVariantAppendMedia"]
            if d["userErrors"]:
                print("   variantes :", d["userErrors"])
        with open(JOURNAL, "a", encoding="utf-8") as j:
            for ancien, v in nouveaux.items():
                url = etats[v["id"]]["image"]["url"] if etats[v["id"]].get("image") else None
                j.write(json.dumps({"produit": handle, "produit_id": p["id"], "ancien": ancien,
                                    "ancienne_url": next(m["image"]["url"] for m in a_faire if m["id"] == ancien),
                                    "nouveau": v["id"], "nouvelle_url": url,
                                    "avant_octets": v["avant_octets"], "apres_octets": v["apres_octets"]}, ensure_ascii=False) + "\n")
    verifier(handle, len(medias), liens_attendus=len(liens))


def verifier(handle, nb_attendu, liens_attendus=0):
    p = _produit(handle)
    medias = p["media"]["nodes"]
    non_webp = [m for m in medias if m.get("mimeType") != "image/webp"]
    sans_image = [v["id"] for v in p["variants"]["nodes"] if not v["media"]["nodes"]]
    print(f"   vérif : {len(medias)}/{nb_attendu} médias, non WebP {len(non_webp)}, "
          f"variantes sans image {len(sans_image)} (attendu 0 si {liens_attendus} liens repris)")


if __name__ == "__main__":
    args = sys.argv[1:]
    ecrire = "--ecrire" in args
    if "--produit" in args:
        convertir_produit(args[args.index("--produit") + 1], ecrire)
    elif "--tous" in args:
        handles, c = [], None
        while True:
            d = gql("""query($c:String){ products(first:100, after:$c){ pageInfo{hasNextPage endCursor} nodes{ handle } } }""", {"c": c})["products"]
            handles += [n["handle"] for n in d["nodes"]]
            if not d["pageInfo"]["hasNextPage"]:
                break
            c = d["pageInfo"]["endCursor"]
        for h in handles:
            try:
                convertir_produit(h, ecrire)
            except Exception as e:  # une fiche en échec ne bloque pas les autres
                print(f"   ERREUR {h} : {e}")
    else:
        print(__doc__)
