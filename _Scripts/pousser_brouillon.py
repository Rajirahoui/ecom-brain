#!/usr/bin/env python3
"""Pousseur Shopify sur par construction : seul chemin d'ecriture sans tap.

  python3 _Scripts/pousser_brouillon.py <niche> fiches|images|pages|faq [--ecrire] [--seul <handle>] [--theme <gid>]

Par defaut : mode a blanc (toutes les lectures, aucune mutation). --ecrire ecrit.
Refus (code 1, `refus: <raison>`) si :
boutique du jeton != store_url de _index.md, mot de passe de la vitrine non confirme,
un produit ACTIVE existe, theme cible MAIN ou inconnu, copy refusee par regles_copy,
ou une faute de verifier_metier sur offre, copy ou images (relance avant toute mutation).
Trace : une par passe, Niches/<niche>/brouillon-<quoi>.json, ecrite des le debut (refus ["... en cours"]) puis a
chaque sortie, plantage compris ; brouillon.json = agregat des passes {etat_lu, lecture{mot_de_passe, actifs, theme_role,
theme_id, lu_le : valeurs brutes, null = non lu}, passes, ecritures, refus, sauvegarde}. Seul ce script les ecrit.
Les documents GraphQL de mutation sont des constantes de ce fichier (MUTATIONS) ;
aucune entree libre ne devient un document. Statut toujours DRAFT, pages jamais publiees.
Entrees (contrat de verifier_metier.py) : Niches/<niche>/offre.json, copy.json, images-<handle>.json.
Sortie Shopify (convention du pousseur) : metachamps produit, namespace `cx`, cles `benefices` et
`recevez` (list.single_line_text_field), `faq` et `specs` (json) ; jamais de valeur vide (cle omise).
Tags produit : ["cortex", <niche>]. Pages : Livraison, Retours, A propos, FAQ (union des faq produits),
toujours isPublished false, une page deja publiee n'est jamais touchee. Pas de metachamp boutique.
Sauvegarde Niches/<niche>/brouillon/backup-<AAAA-MM-JJTHHMM>.json avant toute ecriture.
"""

import argparse
from contextlib import contextmanager
import hashlib
import json
import re
import subprocess
import sys
import html
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regles_copy  # noqa: E402
import verifier_metier  # noqa: E402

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
Q_PAGES = "query { pages(first: 100) { nodes { id handle title body isPublished } } }"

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
NOM_DE = {v: k for k, v in MUTATIONS.items()}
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


def _noter(journal, quoi, handle, resultat):
    if journal is not None:
        journal.append({"quoi": quoi, "handle": handle, "resultat": resultat, "le": datetime.now().isoformat(timespec="seconds")})


def muter(env, doc, variables, transport, ecrire, journal=None, handle="boutique"):
    """Seule porte des mutations. A blanc : rien ne part. Le journal est complete apres CHAQUE mutation reussie."""
    if doc not in NOM_DE:
        raise ValueError("document de mutation hors catalogue")
    _garde(variables)
    if not ecrire:
        _noter(journal, NOM_DE[doc], handle, "à blanc")
        return None
    rep = (transport or _http)(env, doc, variables)
    if rep.get("errors"):
        raise Refus(f"mutation en erreur : {rep['errors']}")
    data = rep.get("data") or {}
    for racine in data.values():
        err = (racine or {}).get("userErrors") or (racine or {}).get("mediaUserErrors")
        if err:
            raise Refus(f"userErrors : {err}")
    _noter(journal, NOM_DE[doc], handle, "ok")
    return data


@contextmanager
def lot(quoi, handle):
    """Toute erreur d'un lot devient un refus lisible, jamais une trace de pile."""
    try:
        yield
    except Refus as e:
        raise Refus(f"{quoi} {handle} : {e}") from None
    except (urllib.error.URLError, KeyError, TypeError, AttributeError, ValueError, json.JSONDecodeError) as e:
        raise Refus(f"{quoi} {handle} : {type(e).__name__} {e}") from None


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
def lire_env(niche):
    """Lit le fichier env SANS renouveler le jeton (le renouvellement attend la verification de boutique)."""
    if not re.fullmatch(r"[a-z0-9-]+", niche):
        raise Refus(f"nom de niche invalide : {niche}")
    chemin = ENV_DIR / f".shopify-{niche}.env"
    if not chemin.exists():
        raise Refus(f"absent : {chemin}")
    env = {}
    for ligne in chemin.read_text().splitlines():
        if "=" in ligne and not ligne.lstrip().startswith("#"):
            k, v = ligne.split("=", 1)
            env[k.strip()] = v.strip()
    env.setdefault("SHOPIFY_API_VERSION", VERSION_DEFAUT)
    return env


def jeton(niche, env):
    if not env.get("SHOPIFY_ACCESS_TOKEN"):
        subprocess.run(["bash", str(Path(__file__).parent / "shopify_token.sh"), niche], check=True)
        env = lire_env(niche)
    return env


def store_url(niche):
    idx = RACINE / "Niches" / niche / "_index.md"
    if not idx.exists():
        raise Refus(f"{idx} introuvable")
    m = re.match(r"---\n(.*?)\n---", idx.read_text(encoding="utf-8"), re.S)
    u = re.search(r'^store_url:\s*"?([^"\n]+?)"?\s*$', m.group(1), re.M) if m else None
    if not u:
        raise Refus("store_url absent du frontmatter de _index.md")
    return u.group(1)


def json_niche(niche, nom):
    f = RACINE / "Niches" / niche / nom
    if not f.exists():
        raise Refus(f"{nom} introuvable")
    return json.loads(f.read_text(encoding="utf-8"))


# --- validation du texte ---------------------------------------------------------
def _plat(s):
    return re.sub(r"<[^>]+>", " ", s or "")


def verifier_texte(t, ident, bannis=()):
    if regles_copy.est_code(t):
        raise Refus(f"{ident} : code dans un texte client")
    if f := regles_copy.fautes(_plat(t), bannis):
        raise Refus(f"{ident} : {', '.join(f)}")


def verifier_copy(c, mots_bannis=()):
    h = c.get("handle", "?")
    morceaux = [c.get("titre"), c.get("h1"), c.get("accroche"), c.get("description_html"),
                *(c.get("benefices") or []), *(c.get("recevez") or []),
                *(x for q in c.get("faq") or [] for x in (q.get("q"), q.get("r"))),
                *(s.get("valeur") for s in c.get("specs") or []),
                (c.get("seo") or {}).get("title"), (c.get("seo") or {}).get("description"), *(c.get("alt") or [])]
    for t in morceaux:
        if t:
            verifier_texte(str(t), f"copy {h}", mots_bannis)
    seo = c.get("seo") or {}
    if not (seo.get("title") or "").strip() or not (seo.get("description") or "").strip():
        raise Refus(f"copy {h} : seo.title et seo.description requis ensemble")
    if not (c.get("titre") or "").strip() or not (c.get("description_html") or "").strip():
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


def entree_set(offre_p, c, oid, niche):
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
         "status": "DRAFT", "seo": {"title": c["seo"]["title"], "description": c["seo"]["description"]},
         "productOptions": [{"name": opt, "values": [{"name": x["optionValues"][0]["name"]} for x in variants]}],
         "variants": variants, "tags": ["cortex", niche]}
    if oid:
        e["id"] = oid
    return e


# --- preparation (lectures et verifications, zero mutation) --------------------------
def _existant(env, handle, transport):
    return lire(env, Q_PAR_HANDLE, {"h": handle}, transport).get("productByIdentifier")


def _copy_de(copy, handle):
    c = next((x for x in copy.get("produits", []) if x.get("handle") == handle), None)
    if not c:
        raise Refus(f"copy.json sans le produit {handle}")
    return c


def preparer_fiches(env, niche, offre, copy, transport=None, seul=None):
    bannis = (copy.get("charte") or {}).get("mots_bannis") or []
    prods = [p for p in offre.get("produits", []) if not seul or p["handle"] == seul]
    if not prods:
        raise Refus("aucun produit a pousser")
    plan, sauv = [], {}
    for p in prods:
        h = p["handle"]
        with lot("fiche", h):
            c = _copy_de(copy, h)
            verifier_copy(c, bannis)
            ex = _existant(env, h, transport)
            if ex and ex.get("status") != "DRAFT":
                raise Refus(f"{h} est {ex.get('status')} : le script ne reecrit qu'un DRAFT")
            entree_set(p, c, ex["id"] if ex else None, niche)  # valide les prix avant toute mutation
            plan.append((p, c, ex))
            sauv[h] = ex
    return {"plan": plan, "sauvegarde": {"produits": sauv}, "niche": niche}


def pousser_fiches(env, prep, ecrire, transport=None, journal=None):
    for p, c, ex in prep["plan"]:
        h = p["handle"]
        with lot("fiche", h):
            oid = ex["id"] if ex else None
            rep = muter(env, MUTATIONS["productSet"], {"input": entree_set(p, c, oid, prep["niche"]), "sync": True},
                        transport, ecrire, journal, h)
            if rep:
                oid = rep["productSet"]["product"]["id"]
            lot_m = metachamps(c, oid or "(a creer)")
            if lot_m:
                muter(env, MUTATIONS["metafieldsSet"], {"m": lot_m}, transport, ecrire, journal, h)
            if ecrire:
                rel = _existant(env, h, transport) or {}
                ecarts = [k for k, v in (("title", c["titre"]), ("status", "DRAFT"), ("descriptionHtml", c["description_html"]))
                          if rel.get(k) != v]
                ecarts += [f"seo.{k}" for k in ("title", "description") if (rel.get("seo") or {}).get(k) != c["seo"][k]]
                if ecarts:
                    raise Refus(f"relecture ne concorde pas : {', '.join(ecarts)}")


def _mime(f):
    return {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}.get(f.suffix.lower(), "image/png")


def televerser_http(url, params, data, mime):
    h = {x["name"]: x["value"] for x in params}
    h.setdefault("Content-Type", mime)
    urllib.request.urlopen(urllib.request.Request(url, data=data, method="PUT", headers=h), timeout=120).close()


def preparer_images(env, niche, copy, transport=None, seul=None):
    dossier = (RACINE / "Niches" / niche).resolve()
    fichiers = sorted(dossier.glob("images-*.json"))
    if not fichiers:
        raise Refus("aucun images-<handle>.json")
    plan, sauv = [], {}
    for f in fichiers:
        h = f.stem[len("images-"):]
        if seul and h != seul:
            continue
        with lot("images", h):
            ex = _existant(env, h, transport)
            if not ex or ex.get("status") != "DRAFT":
                raise Refus("produit DRAFT requis avant les images")
            sauv[h] = ex
            if (ex.get("media") or {}).get("nodes"):
                plan.append({"h": h, "ex": ex, "imgs": []})  # galerie deja remplie : ignoree, tracee
                continue
            imgs = sorted(json.loads(f.read_text(encoding="utf-8"))["images"], key=lambda i: i["n"])
            if not imgs:
                raise Refus("aucune image")
            alts = _copy_de(copy, h).get("alt") or []
            sortie = []
            for i in imgs:
                halal = i.get("halal") or {}
                if i.get("etat") != "ok" or halal.get("femme") is not False or halal.get("logo_concurrent") is not False \
                        or halal.get("texte") is not False:
                    raise Refus(f"image {i.get('n')} refusee (etat {i.get('etat')}, halal {halal}) : seules les images ok et halal propres partent")
                fic = (dossier / i["fichier"]).resolve()
                if dossier not in fic.parents:
                    raise Refus(f"image {i['n']} : chemin hors de la niche ({i['fichier']})")
                if not fic.is_file():
                    raise Refus(f"{i['fichier']} introuvable")
                octets = fic.read_bytes()
                if i.get("md5") and hashlib.md5(octets).hexdigest() != i["md5"]:
                    raise Refus(f"{i['fichier']} ne correspond plus au md5 valide")
                n = i["n"]
                if not isinstance(n, int) or n < 1 or n > len(alts) or not str(alts[n - 1]).strip():
                    raise Refus(f"alt manquant pour l'image {n}")
                verifier_texte(str(alts[n - 1]), f"alt {h}")
                sortie.append((fic, octets, str(alts[n - 1]).strip()))
            plan.append({"h": h, "ex": ex, "imgs": sortie})
    if not plan:
        raise Refus("aucun produit pour les images")
    return {"plan": plan, "sauvegarde": {"produits": sauv}}


def pousser_images(env, prep, ecrire, transport=None, journal=None, televerser=None):
    for pl in prep["plan"]:
        h, ex, imgs = pl["h"], pl["ex"], pl["imgs"]
        if not imgs:
            _noter(journal, "images", h, "ignoré : galerie deja remplie")
            continue
        with lot("images", h):
            entree = [{"filename": f_.name, "mimeType": _mime(f_), "resource": "IMAGE", "httpMethod": "PUT",
                       "fileSize": str(len(o))} for f_, o, _ in imgs]
            rep = muter(env, MUTATIONS["stagedUploadsCreate"], {"input": entree}, transport, ecrire, journal, h)
            if not rep:
                continue  # a blanc : le reste de la chaine depend de la reponse
            cibles = rep["stagedUploadsCreate"]["stagedTargets"]
            for cible, (f_, o, _) in zip(cibles, imgs):
                (televerser or (lambda u, p, d, f_=f_: televerser_http(u, p, d, _mime(f_))))(cible["url"], cible["parameters"], o)
            media = [{"originalSource": c_["resourceUrl"], "alt": imgs[k][2], "mediaContentType": "IMAGE"}
                     for k, c_ in enumerate(cibles)]
            r = muter(env, MUTATIONS["productCreateMedia"], {"id": ex["id"], "media": media}, transport, True, journal, h)
            ids = [m["id"] for m in r["productCreateMedia"]["media"]]
            muter(env, MUTATIONS["productReorderMedia"],
                  {"id": ex["id"], "moves": [{"id": m, "newPosition": str(k)} for k, m in enumerate(ids)]},
                  transport, True, journal, h)
            rel = ((_existant(env, h, transport) or {}).get("media") or {}).get("nodes") or []
            if [m.get("alt") for m in rel] != [a for _, _, a in imgs]:
                raise Refus(f"relecture : {len(rel)} medias, ordre ou alt differents de {len(imgs)} attendus")


TITRES_PAGES = {"livraison": ("livraison", "Livraison"), "retours": ("retours", "Retours"), "a_propos": ("a-propos", "À propos")}


def cibles_pages(copy):
    pages = copy.get("pages") or {}
    cibles = {}
    for cle, (handle, titre) in TITRES_PAGES.items():
        corps = pages.get(cle)
        if not isinstance(corps, str) or not corps.strip():
            raise Refus(f"copy.json pages.{cle} absent ou vide")
        cibles[handle] = (titre, corps)
    return cibles


def cibles_faq(copy):
    vues, items = set(), []
    for c in copy.get("produits", []):
        for x in c.get("faq") or []:
            q, r = (x.get("q") or "").strip(), (x.get("r") or "").strip()
            if q and r and q not in vues:
                vues.add(q)
                items.append((q, r))
    if not items:
        raise Refus("aucune faq dans copy.json produits")
    corps = "".join(f"<h2>{html.escape(q)}</h2><p>{html.escape(r)}</p>" for q, r in items)
    return {"faq": ("FAQ", corps)}


def preparer_pages(env, cibles, transport=None):
    existantes = {p["handle"]: p for p in lire(env, Q_PAGES, None, transport)["pages"]["nodes"]}
    sauv = {}
    for handle, (titre, corps) in cibles.items():
        verifier_texte(corps, f"page {handle}")
        ex = existantes.get(handle)
        if ex and ex.get("isPublished"):
            raise Refus(f"page {handle} publiée : pas touchée")
        if ex:
            sauv[handle] = ex
    return {"cibles": cibles, "existantes": existantes, "sauvegarde": {"pages": sauv}}


def pousser_pages(env, prep, ecrire, transport=None, journal=None):
    for handle, (titre, corps) in prep["cibles"].items():
        with lot("page", handle):
            page = {"title": titre, "body": corps, "isPublished": False}
            ex = prep["existantes"].get(handle)
            if ex:
                muter(env, MUTATIONS["pageUpdate"], {"id": ex["id"], "page": page}, transport, ecrire, journal, handle)
            else:
                muter(env, MUTATIONS["pageCreate"], {"page": dict(page, handle=handle)}, transport, ecrire, journal, handle)
    if ecrire:
        rel = {p["handle"]: p for p in lire(env, Q_PAGES, None, transport)["pages"]["nodes"]}
        for handle, (titre, corps) in prep["cibles"].items():
            r = rel.get(handle)
            if not r or r.get("body") != corps or r.get("isPublished") is not False:
                raise Refus(f"page {handle} : relecture ne concorde pas")


# --- orchestration ---------------------------------------------------------------
def sauvegarder(niche, env, contenu):
    d = RACINE / "Niches" / niche / "brouillon"
    d.mkdir(parents=True, exist_ok=True)
    base = f"backup-{datetime.now().strftime('%Y-%m-%dT%H%M%S')}"
    for k in range(1, 100):
        f = d / (f"{base}.json" if k == 1 else f"{base}-{k}.json")
        try:
            with open(f, "x", encoding="utf-8") as fh:  # jamais d'ecrasement
                json.dump(dict(contenu, store=env["SHOPIFY_SHOP"]), fh, ensure_ascii=False, indent=1)
            return str(f.relative_to(RACINE))
        except FileExistsError:
            continue
    raise Refus("impossible de nommer la sauvegarde")


def verifier_livrables(niche, quoi, seul, verifier=None):
    """Relance le verificateur (offre, copy, images) avant toute mutation : une faute = refus."""
    v = verifier or verifier_metier.verifier
    d = RACINE / "Niches" / niche
    cibles = [("offre", None), ("copy", None)]
    if quoi == "images":
        cibles += [("images", f.stem[len("images-"):]) for f in sorted(d.glob("images-*.json"))
                   if not seul or f.stem[len("images-"):] == seul]
    for metier, h in cibles:
        fautes, _ = v(d, metier, h)
        if fautes:
            raise Refus("verificateur : " + " ; ".join(x.split(" : ", 1)[-1] for x in fautes[:3]))


def executer(niche, quoi, ecrire=False, seul=None, theme=None, transport=None, sonde=None, env=None, televerser=None,
             verifier=None):
    trace = {"schema": 1, "store": "", "etat_lu": {"mot_de_passe": False, "theme_role": False, "actifs": False},
             "lecture": {"quoi": quoi, "ecrire": ecrire, "mot_de_passe": None, "actifs": None, "theme_role": None,
                         "theme_id": None, "lu_le": None},
             "ecritures": [], "refus": [f"{quoi} en cours ou interrompu"], "sauvegarde": None}
    _ecrire_trace(niche, quoi, trace)  # un plantage laisse ainsi la trace de CETTE passe, pas celle d'avant
    try:
        attendu = store_url(niche)
        trace["store"] = attendu
        env = env or lire_env(niche)
        if env.get("SHOPIFY_SHOP") != attendu:
            raise Refus(f"boutique du fichier env {env.get('SHOPIFY_SHOP')} != store_url {attendu}")
        env = jeton(niche, env)
        servie = (lire(env, Q_SHOP, None, transport).get("shop") or {}).get("myshopifyDomain")
        if servie != attendu:
            raise Refus(f"le jeton repond pour {servie}, attendu {attendu}")
        etat = etat_non_public(env, transport, sonde, theme)
        trace["lecture"].update({k: etat.get(k) for k in ("mot_de_passe", "actifs", "theme_role", "theme_id", "boutique", "lu_le")})
        trace["etat_lu"] = {"mot_de_passe": etat["mot_de_passe"] is True, "actifs": etat["actifs"] == 0,
                            "theme_role": etat["theme_role"] in ("DEVELOPMENT", "UNPUBLISHED")}
        if raisons := raisons_refus(etat):
            raise Refus("; ".join(raisons))
        verifier_livrables(niche, quoi, seul, verifier)
        copy = json_niche(niche, "copy.json")
        if quoi == "fiches":
            prep = preparer_fiches(env, niche, json_niche(niche, "offre.json"), copy, transport, seul)
        elif quoi == "images":
            prep = preparer_images(env, niche, copy, transport, seul)
        elif quoi == "pages":
            prep = preparer_pages(env, cibles_pages(copy), transport)
        else:
            prep = preparer_pages(env, cibles_faq(copy), transport)
        # preflight termine : zero mutation avant ce point
        trace["sauvegarde"] = sauvegarder(niche, env, dict(prep["sauvegarde"], lu_le=etat["lu_le"]))
        if quoi == "fiches":
            pousser_fiches(env, prep, ecrire, transport, trace["ecritures"])
        elif quoi == "images":
            pousser_images(env, prep, ecrire, transport, trace["ecritures"], televerser)
        else:
            pousser_pages(env, prep, ecrire, transport, trace["ecritures"])
        trace["refus"] = []
        _ecrire_trace(niche, quoi, trace)
        return trace
    except (Refus, ValueError, KeyError, TypeError, AttributeError, urllib.error.URLError, json.JSONDecodeError) as e:
        trace["refus"] = [str(e) if isinstance(e, Refus) else f"{type(e).__name__}: {e}"]
    except KeyboardInterrupt:
        trace["refus"] = ["interrompu"]
    except Exception as e:  # noqa: BLE001  TimeoutError, OSError, CalledProcessError... : un mot, jamais de detail
        trace["refus"] = [type(e).__name__]
    raise SystemExit(_sortir(niche, quoi, trace)) from None


PASSES = ("fiches", "images", "pages", "faq")


def _ecrire_trace(niche, quoi, trace):
    """Une trace par passe (brouillon-<quoi>.json) puis l'agregat brouillon.json relu depuis les quatre."""
    d = RACINE / "Niches" / niche
    if not d.is_dir():
        return
    ecrire = lambda nom, o: (d / nom).write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")
    ecrire(f"brouillon-{quoi}.json", trace)
    passes = {}
    for q in PASSES:
        try:
            passes[q] = json.loads((d / f"brouillon-{q}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pass
    ecrire("brouillon.json", {
        "schema": 1, "store": trace["store"], "etat_lu": trace["etat_lu"], "lecture": trace["lecture"],
        "passes": passes, "ecritures": [e for t in passes.values() for e in t.get("ecritures", [])],
        "refus": [r for t in passes.values() for r in t.get("refus", [])], "sauvegarde": trace["sauvegarde"]})


def _sortir(niche, quoi, trace):
    _ecrire_trace(niche, quoi, trace)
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
    print(json.dumps(t["ecritures"], ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
