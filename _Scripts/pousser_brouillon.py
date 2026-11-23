#!/usr/bin/env python3
"""Pousseur Shopify sur sur par construction : seul chemin d'ecriture sans tap.

  python3 _Scripts/pousser_brouillon.py <niche> fiches|images|pages|faq [--ecrire] [--seul <handle>] [--theme <gid>]

Par defaut : mode a blanc (toutes les lectures, aucune mutation). --ecrire ecrit.
Refus (code 1, `refus: <raison>`, trace dans Niches/<niche>/brouillon.json) si :
boutique du jeton != store_url de _index.md, mot de passe de la vitrine non confirme,
un produit ACTIVE existe, theme cible MAIN ou inconnu, copy refusee par regles_copy.
Les documents GraphQL de mutation sont des constantes de ce fichier (MUTATIONS) ;
aucune entree libre ne devient un document. Statut toujours DRAFT, pages jamais publiees.
Entrees : Niches/<niche>/offre.json, copy.json, images-<handle>.json.
Sauvegarde Niches/<niche>/brouillon/backup-<AAAA-MM-JJTHHMM>.json avant toute ecriture.
"""

import argparse
import hashlib
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regles_copy  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
ENV_DIR = Path.home()
VERSION_DEFAUT = "2026-10"
SEPARATEUR_COPY_CODE = ("<style", "<script")

# --- lectures -----------------------------------------------------------------
Q_SHOP = "{ shop { name myshopifyDomain } }"
Q_ACTIFS = 'query { products(first: 1, query: "status:active") { edges { node { id } } } }'
Q_THEMES = "query { themes(first: 20) { nodes { id role } } }"
Q_PAR_HANDLE = """query($h: String!){ productByIdentifier(identifier:{handle:$h}){
  id handle title status descriptionHtml tags seo{ title description }
  media(first:50){ nodes{ id alt } }
  variants(first:50){ nodes{ id title price sku } }
  metafields(first:60){ nodes{ namespace key value } } } }"""
Q_PAGES = "query { pages(first: 100) { nodes { id handle title isPublished } } }"
Q_FAQ = 'query { shop { id metafield(namespace: "cx", key: "faq_globale") { value } } }'

# --- ecritures : le seul catalogue de mutations (REFUS de tout autre document) ----
MUTATIONS = {
    "productSet": """mutation($input: ProductSetInput!, $sync: Boolean){
  productSet(input:$input, synchronous:$sync){
    product{ id handle status } userErrors{ field message } } }""",
    "metafieldsSet": """mutation($m:[MetafieldsSetInput!]!){
  metafieldsSet(metafields:$m){ userErrors{ field message } } }""",
    "stagedUploadsCreate": """mutation($input:[StagedUploadInput!]!){
  stagedUploadsCreate(input:$input){
    stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ field message } } }""",
    "productCreateMedia": """mutation($id: ID!, $media:[CreateMediaInput!]!){
  productCreateMedia(productId:$id, media:$media){
    media{ id } mediaUserErrors{ field message } } }""",
    "productReorderMedia": """mutation($id: ID!, $moves:[MoveInput!]!){
  productReorderMedia(id:$id, moves:$moves){ userErrors{ field message } } }""",
    "pageCreate": """mutation($page: PageCreateInput!){
  pageCreate(page:$page){ page{ id } userErrors{ field message } } }""",
    "pageUpdate": """mutation($id: ID!, $page: PageUpdateInput!){
  pageUpdate(id:$id, page:$page){ page{ id } userErrors{ field message } } }""",
}
CLES_INTERDITES = {"compareAtPrice", "compare_at_price"}  # REFUS : aucun prix barre


class Refus(Exception):
    pass


# --- transport et garde --------------------------------------------------------
def _http(env, requete, variables):
    url = f"https://{env['SHOPIFY_SHOP']}/admin/api/{env.get('SHOPIFY_API_VERSION') or VERSION_DEFAUT}/graphql.json"
    corps = json.dumps({"query": requete, "variables": variables or {}}).encode()
    req = urllib.request.Request(url, data=corps, headers={
        "Content-Type": "application/json", "X-Shopify-Access-Token": env["SHOPIFY_ACCESS_TOKEN"]})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def lire(env, requete, variables, transport):
    if requete.lstrip().startswith("mutation"):
        raise ValueError("lire() n'execute pas de mutation")
    rep = (transport or _http)(env, requete, variables)
    if rep.get("errors"):
        raise Refus(f"lecture GraphQL en erreur : {rep['errors']}")
    return rep.get("data") or {}


def _garde(v, chemin=""):
    if isinstance(v, dict):
        for k, x in v.items():
            if k in CLES_INTERDITES:
                raise ValueError(f"cle interdite {k}")
            if k == "status" and x != "DRAFT":
                raise ValueError("status != DRAFT")
            if k == "isPublished" and x is not False:
                raise ValueError("isPublished != false")
            _garde(x, chemin + "." + k)
    elif isinstance(v, list):
        for x in v:
            _garde(x, chemin)


def muter(env, doc, variables, transport, ecrire):
    """Seule porte des mutations. A blanc : rien ne part, retourne None."""
    if doc not in MUTATIONS.values():
        raise ValueError("document de mutation hors catalogue")
    _garde(variables)
    if not ecrire:
        return None
    rep = (transport or _http)(env, doc, variables)
    if rep.get("errors"):
        raise Refus(f"mutation en erreur : {rep['errors']}")
    data = rep.get("data") or {}
    for racine in data.values():
        err = (racine or {}).get("userErrors") or (racine or {}).get("mediaUserErrors")
        if err:
            raise Refus(f"userErrors : {err}")
    return data


# --- etat non public -----------------------------------------------------------
class _SansRedirection(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def sonde_mot_de_passe(env):
    """302 vers /password = True, 200 = False, tout le reste = None (donc refus)."""
    ouvreur = urllib.request.build_opener(_SansRedirection)
    try:
        with ouvreur.open(f"https://{env['SHOPIFY_SHOP']}/", timeout=30) as r:
            return False if r.status == 200 else None
    except urllib.error.HTTPError as e:
        if e.code == 302 and "/password" in (e.headers.get("Location") or ""):
            return True
        return None
    except Exception:  # noqa: BLE001
        return None


def etat_non_public(env, transport=None, sonde=None, theme=None):
    etat = {"mot_de_passe": None, "actifs": None, "theme_role": None,
            "boutique": env.get("SHOPIFY_SHOP"), "lu_le": datetime.now().isoformat(timespec="seconds")}
    etat["mot_de_passe"] = (sonde or sonde_mot_de_passe)(env)
    try:
        etat["actifs"] = len(lire(env, Q_ACTIFS, None, transport)["products"]["edges"])
    except (Refus, KeyError, TypeError):
        pass
    try:
        themes = lire(env, Q_THEMES, None, transport)["themes"]["nodes"]
        if theme:
            etat["theme_role"] = next((t["role"] for t in themes if t["id"] == theme), None)
            etat["theme_id"] = theme if etat["theme_role"] else None
        else:
            ok = [t for t in themes if t["role"] in ("DEVELOPMENT", "UNPUBLISHED")]
            if ok:
                t = max(ok, key=lambda t: int(re.sub(r"\D", "", t["id"].rsplit("/", 1)[-1]) or 0))
                etat["theme_role"], etat["theme_id"] = t["role"], t["id"]
    except (Refus, KeyError, TypeError):
        pass
    return etat


def raisons_refus(etat):
    r = []
    if etat["mot_de_passe"] is not True:
        r.append(f"mot de passe de la vitrine non confirme ({etat['mot_de_passe']})")
    if etat["actifs"] != 0:
        r.append(f"produits actifs : {etat['actifs']} (attendu 0)")
    if etat["theme_role"] not in ("DEVELOPMENT", "UNPUBLISHED"):
        r.append(f"theme cible non brouillon ({etat['theme_role']})")
    return r


# --- env, niche ------------------------------------------------------------------
def charger_env(niche):
    if not re.fullmatch(r"[a-z0-9-]+", niche):
        raise Refus(f"nom de niche invalide : {niche}")
    chemin = ENV_DIR / f".shopify-{niche}.env"
    def lu():
        env = {}
        for ligne in chemin.read_text().splitlines():
            if "=" in ligne and not ligne.lstrip().startswith("#"):
                k, v = ligne.split("=", 1)
                env[k.strip()] = v.strip()
        return env
    if not chemin.exists():
        raise Refus(f"absent : {chemin}")
    env = lu()
    if not env.get("SHOPIFY_ACCESS_TOKEN"):
        subprocess.run(["bash", str(Path(__file__).parent / "shopify_token.sh"), niche], check=True)
        env = lu()
    env.setdefault("SHOPIFY_API_VERSION", VERSION_DEFAUT)
    return env


def store_url(niche):
    idx = RACINE / "Niches" / niche / "_index.md"
    if not idx.exists():
        raise Refus(f"{idx} introuvable")
    m = re.search(r'^store_url:\s*"?([^"\n]+?)"?\s*$', idx.read_text(encoding="utf-8"), re.M)
    if not m:
        raise Refus("store_url absent de _index.md")
    return m.group(1)


def json_niche(niche, nom):
    f = RACINE / "Niches" / niche / nom
    if not f.exists():
        raise Refus(f"{nom} introuvable")
    return json.loads(f.read_text(encoding="utf-8"))


# --- validation du texte ---------------------------------------------------------
def _plat(s):
    return re.sub(r"<[^>]+>", " ", s or "")


def verifier_copy(c, mots_bannis=()):
    h = c.get("handle", "?")
    morceaux = [c.get("titre"), c.get("h1"), c.get("accroche"), *(c.get("benefices") or []), *(c.get("recevez") or []),
                *(x for q in c.get("faq") or [] for x in (q.get("q"), q.get("r"))),
                *(s.get("valeur") for s in c.get("specs") or []),
                (c.get("seo") or {}).get("title"), (c.get("seo") or {}).get("description"), *(c.get("alt") or [])]
    desc = c.get("description_html") or ""
    if not regles_copy.est_code(desc):
        morceaux.append(_plat(desc))
    for t in morceaux:
        if t and (f := regles_copy.fautes(str(t), mots_bannis)):
            raise Refus(f"copy {h} : {', '.join(f)}")
    seo = c.get("seo") or {}
    if not (seo.get("title") or "").strip() or not (seo.get("description") or "").strip():
        raise Refus(f"copy {h} : seo.title et seo.description requis ensemble")
    if not (c.get("titre") or "").strip() or not desc.strip():
        raise Refus(f"copy {h} : titre et description_html requis")


def metachamps(c, owner):
    """Jamais de valeur vide : une cle sans contenu est omise."""
    nets = lambda L: [s.strip() for s in L or [] if isinstance(s, str) and s.strip()]
    faq = [{"q": x["q"].strip(), "r": x["r"].strip()} for x in c.get("faq") or [] if (x.get("q") or "").strip() and (x.get("r") or "").strip()]
    specs = [{k: str(s[k]).strip() for k in ("cle", "valeur", "source") if str(s.get(k) or "").strip()}
             for s in c.get("specs") or [] if str(s.get("cle") or "").strip() and str(s.get("valeur") or "").strip()]
    candidats = (("benefices", "list.single_line_text_field", nets(c.get("benefices"))),
                 ("recevez", "list.single_line_text_field", nets(c.get("recevez"))),
                 ("faq", "json", faq), ("specs", "json", specs))
    return [{"ownerId": owner, "namespace": "cx", "key": k, "type": t, "value": json.dumps(v, ensure_ascii=False)}
            for k, t, v in candidats if v]


def entree_set(offre_p, c, oid):
    var = offre_p.get("variantes") or [{"titre": "Default Title", "prix_ttc": offre_p.get("prix_ttc")}]
    opt = "Title" if [v.get("titre") for v in var] == ["Default Title"] else "Variante"
    variants = []
    for v in var:
        prix = float(v.get("prix_ttc") or offre_p.get("prix_ttc") or 0)
        if prix <= 0:
            raise Refus(f"{offre_p['handle']} : prix_ttc invalide")
        d = {"optionValues": [{"optionName": opt, "name": v.get("titre") or "Default Title"}], "price": f"{prix:.2f}"}
        if v.get("sku"):
            d["sku"] = v["sku"]
        variants.append(d)
    e = {"handle": offre_p["handle"], "title": c["titre"], "descriptionHtml": c["description_html"],
         "status": "DRAFT", "seo": {"title": c["seo"]["title"], "description": c["seo"]["seo".replace("seo", "description")]},
         "productOptions": [{"name": opt, "values": [{"name": x["optionValues"][0]["name"]} for x in variants]}],
         "variants": variants}
    if offre_p.get("tags"):
        e["tags"] = list(offre_p["tags"])
    if oid:
        e["id"] = oid
    return e


# --- gestes --------------------------------------------------------------------
def _existant(env, handle, transport):
    return lire(env, Q_PAR_HANDLE, {"h": handle}, transport).get("productByIdentifier")


def _copy_de(copy, handle):
    c = next((x for x in copy.get("produits", []) if x.get("handle") == handle), None)
    if not c:
        raise Refus(f"copy.json sans le produit {handle}")
    return c


def pousser_fiches(env, offre, copy, ecrire, transport=None, seul=None):
    bannis = (copy.get("charte") or {}).get("mots_bannis") or []
    prods = [p for p in offre.get("produits", []) if not seul or p["handle"] == seul]
    if not prods:
        raise Refus("aucun produit a pousser")
    cs = {p["handle"]: _copy_de(copy, p["handle"]) for p in prods}
    for c in cs.values():
        verifier_copy(c, bannis)
    sortie = []
    for p in prods:
        c, h = cs[p["handle"]], p["handle"]
        ex = _existant(env, h, transport)
        if ex and ex.get("status") != "DRAFT":
            raise Refus(f"{h} est {ex.get('status')} : le script ne reecrit qu'un DRAFT")
        oid = ex["id"] if ex else None
        rep = muter(env, MUTATIONS["productSet"], {"input": entree_set(p, c, oid), "sync": True}, transport, ecrire)
        if rep:
            oid = rep["productSet"]["product"]["id"]
        lot = metachamps(c, oid or "(a creer)")
        if lot:
            muter(env, MUTATIONS["metafieldsSet"], {"m": lot}, transport, ecrire)
        e = {"quoi": "fiche", "handle": h, "cree": ex is None, "metachamps": [m["key"] for m in lot],
             "resultat": "ok" if ecrire else "à blanc"}
        if ecrire:
            rel = _existant(env, h, transport) or {}
            attendu = {"title": c["titre"], "status": "DRAFT", "descriptionHtml": c["description_html"], "seo": c["seo"]}
            e["diff"] = [k for k, v in attendu.items() if k != "seo" and rel.get(k) != v]
            e["diff"] += [f"seo.{k}" for k in ("title", "description") if (rel.get("seo") or {}).get(k) != c["seo"][k]]
            e["relu"] = not e["diff"]
        sortie.append(e)
    return sortie


def _mime(f):
    return {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}.get(f.suffix.lower(), "image/png")


def televerser_http(url, params, data, mime):
    h = {x["name"]: x["value"] for x in params}
    h.setdefault("Content-Type", mime)
    urllib.request.urlopen(urllib.request.Request(url, data=data, method="PUT", headers=h), timeout=120).close()


def pousser_images(env, niche, copy, ecrire, transport=None, seul=None, televerser=None):
    dossier = RACINE / "Niches" / niche
    sortie = []
    fichiers = sorted(dossier.glob("images-*.json"))
    if not fichiers:
        raise Refus("aucun images-<handle>.json")
    for f in fichiers:
        h = f.stem[len("images-"):]
        if seul and h != seul:
            continue
        ex = _existant(env, h, transport)
        if not ex or ex.get("status") != "DRAFT":
            raise Refus(f"{h} : produit DRAFT requis avant les images")
        if (ex.get("media") or {}).get("nodes"):
            sortie.append({"quoi": "images", "handle": h, "resultat": "ignoré : galerie deja remplie"})
            continue
        imgs = sorted((i for i in json.loads(f.read_text(encoding="utf-8"))["images"]
                       if str(i.get("etat", "")).lower() in ("ok", "valide", "validee", "validée")), key=lambda i: i["n"])
        if not imgs:
            raise Refus(f"{h} : aucune image validee")
        alts = _copy_de(copy, h).get("alt") or []
        donnees = []
        for k, i in enumerate(imgs):
            fic = dossier / i["fichier"]
            if not fic.exists():
                raise Refus(f"{h} : {i['fichier']} introuvable")
            octets = fic.read_bytes()
            if i.get("md5") and hashlib.md5(octets).hexdigest() != i["md5"]:
                raise Refus(f"{h} : {i['fichier']} ne correspond plus au md5 valide")
            if k >= len(alts) or not str(alts[k]).strip():
                raise Refus(f"{h} : alt manquant pour l'image {i['n']}")
            donnees.append((fic, octets))
        e = {"quoi": "images", "handle": h, "n": len(imgs), "resultat": "ok" if ecrire else "à blanc"}
        entree = [{"filename": f_.name, "mimeType": _mime(f_), "resource": "IMAGE", "httpMethod": "PUT",
                   "fileSize": str(len(o))} for f_, o in donnees]
        rep = muter(env, MUTATIONS["stagedUploadsCreate"], {"input": entree}, transport, ecrire)
        if rep:
            cibles = rep["stagedUploadsCreate"]["stagedTargets"]
            for cible, (f_, o) in zip(cibles, donnees):
                (televerser or (lambda u, p, d: televerser_http(u, p, d, _mime(f_))))(cible["url"], cible["parameters"], o)
            media = [{"originalSource": c_["resourceUrl"], "alt": str(alts[k]).strip(), "mediaContentType": "IMAGE"}
                     for k, c_ in enumerate(cibles)]
            r = muter(env, MUTATIONS["productCreateMedia"], {"id": ex["id"], "media": media}, transport, True)
            ids = [m["id"] for m in r["productCreateMedia"]["media"]]
            muter(env, MUTATIONS["productReorderMedia"],
                  {"id": ex["id"], "moves": [{"id": m, "newPosition": str(k)} for k, m in enumerate(ids)]}, transport, True)
        sortie.append(e)
    return sortie


def pousser_pages(env, copy, ecrire, transport=None):
    pages = copy.get("pages") or {}
    if not pages:
        raise Refus("copy.json sans pages")
    existantes = {p["handle"]: p for p in lire(env, Q_PAGES, None, transport)["pages"]["nodes"]}
    sortie = []
    for cle, v in pages.items():
        titre, corps = (v.get("titre"), v.get("html")) if isinstance(v, dict) else (cle.replace("_", " ").capitalize(), v)
        if not (corps or "").strip():
            continue
        if not regles_copy.est_code(corps) and (f := regles_copy.fautes(_plat(corps))):
            raise Refus(f"page {cle} : {', '.join(f)}")
        handle = cle.replace("_", "-")
        page = {"title": titre, "body": corps, "isPublished": False}
        if handle in existantes:
            muter(env, MUTATIONS["pageUpdate"], {"id": existantes[handle]["id"], "page": page}, transport, ecrire)
        else:
            muter(env, MUTATIONS["pageCreate"], {"page": dict(page, handle=handle)}, transport, ecrire)
        sortie.append({"quoi": "page", "handle": handle, "cree": handle not in existantes, "resultat": "ok" if ecrire else "à blanc"})
    return sortie


def pousser_faq(env, copy, ecrire, transport=None):
    faq = [{"q": x["q"].strip(), "r": x["r"].strip()} for x in copy.get("faq_globale") or []
           if (x.get("q") or "").strip() and (x.get("r") or "").strip()]
    if not faq:
        raise Refus("copy.json sans faq_globale")
    for x in faq:
        if f := regles_copy.fautes(x["q"] + " " + x["r"]):
            raise Refus(f"faq : {', '.join(f)}")
    shop = lire(env, Q_FAQ, None, transport)["shop"]
    m = {"ownerId": shop["id"], "namespace": "cx", "key": "faq_globale", "type": "json", "value": json.dumps(faq, ensure_ascii=False)}
    muter(env, MUTATIONS["metafieldsSet"], {"m": [m]}, transport, ecrire)
    return [{"quoi": "faq", "n": len(faq), "resultat": "ok" if ecrire else "à blanc"}]


# --- orchestration ---------------------------------------------------------------
def sauvegarder(niche, env, handles, transport):
    prods = {h: _existant(env, h, transport) for h in handles}
    d = RACINE / "Niches" / niche / "brouillon"
    d.mkdir(parents=True, exist_ok=True)
    f = d / f"backup-{datetime.now().strftime('%Y-%m-%dT%H%M')}.json"
    f.write_text(json.dumps({"store": env["SHOPIFY_SHOP"], "produits": prods}, ensure_ascii=False, indent=1), encoding="utf-8")
    return str(f.relative_to(RACINE))


def executer(niche, quoi, ecrire=False, seul=None, theme=None, transport=None, sonde=None, env=None, televerser=None):
    trace = {"store": None, "quoi": quoi, "ecrire": ecrire, "etat_lu": None, "ecritures": [], "refus": [], "sauvegarde": None}
    try:
        attendu = store_url(niche)
        env = env or charger_env(niche)
        trace["store"] = attendu
        if env.get("SHOPIFY_SHOP") != attendu:
            raise Refus(f"boutique du jeton {env.get('SHOPIFY_SHOP')} != store_url {attendu}")
        servie = (lire(env, Q_SHOP, None, transport).get("shop") or {}).get("myshopifyDomain")
        if servie != attendu:
            raise Refus(f"le jeton repond pour {servie}, attendu {attendu}")
        etat = trace["etat_lu"] = etat_non_public(env, transport, sonde, theme)
        if raisons := raisons_refus(etat):
            raise Refus("; ".join(raisons))
        offre = copy = None
        if quoi in ("fiches", "images", "pages", "faq"):
            copy = json_niche(niche, "copy.json")
        if quoi == "fiches":
            offre = json_niche(niche, "offre.json")
            handles = [x["handle"] for x in offre.get("produits", []) if not seul or x["handle"] == seul]
            trace["sauvegarde"] = sauvegarder(niche, env, handles, transport)
            trace["ecritures"] = pousser_fiches(env, offre, copy, ecrire, transport, seul)
        elif quoi == "images":
            handles = [f.stem[7:] for f in (RACINE / "Niches" / niche).glob("images-*.json") if not seul or f.stem[7:] == seul]
            trace["sauvegarde"] = sauvegarder(niche, env, handles, transport)
            trace["ecritures"] = pousser_images(env, niche, copy, ecrire, transport, seul, televerser)
        elif quoi == "pages":
            trace["ecritures"] = pousser_pages(env, copy, ecrire, transport)
        elif quoi == "faq":
            trace["ecritures"] = pousser_faq(env, copy, ecrire, transport)
        return trace
    except (Refus, ValueError, KeyError, json.JSONDecodeError) as e:
        trace["refus"].append(str(e) if isinstance(e, Refus) else f"{type(e).__name__}: {e}")
        raise SystemExit(_sortir(niche, trace)) from None
    finally:
        if not trace["refus"]:
            _ecrire_trace(niche, trace)


def _ecrire_trace(niche, trace):
    d = RACINE / "Niches" / niche
    if d.is_dir():
        (d / "brouillon.json").write_text(json.dumps(trace, ensure_ascii=False, indent=1), encoding="utf-8")


def _sortir(niche, trace):
    _ecrire_trace(niche, trace)
    print("refus: " + " | ".join(trace["refus"]), file=sys.stderr)
    return 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("niche")
    ap.add_argument("quoi", choices=["fiches", "images", "pages", "faq"])
    ap.add_argument("--ecrire", action="store_true")
    ap.add_argument("--seul")
    ap.add_argument("--theme")
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return e.code or 0
    try:
        t = executer(a.niche, a.quoi, a.ecrire, a.seul, a.theme)
    except SystemExit as e:
        return e.code
    except Refus as e:
        print(f"refus: {e}", file=sys.stderr)
        return 1
    print(json.dumps(t["ecritures"], ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
