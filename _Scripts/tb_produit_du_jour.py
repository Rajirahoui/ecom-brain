"""Produit du jour du store tabouret de bar : après l'article du robot blog, un brouillon passe en ligne.

Ordre de Raji (2026-11-24) : chaque jour, juste après l'article, mettre en ligne UN brouillon dont le carrousel
est fait, après contrôle du SEO de sa fiche, dans sa collection (une seule), avec le maillage de cette collection
à jour. Aucun brouillon prêt : ne rien faire. Ordre choisi par Raji (option A) : la collection qui a le moins de
produits actifs d'abord, puis l'ordre du registre des carrousels.

Design : docs/superpowers/specs/2026-11-24-produit-du-jour-design.md
Recette : Niches/tabouret-de-bar/blog/Recette robot blog.md, étape 12.

Commandes (depuis la racine du vault, PYTHONIOENCODING=utf-8, SHOPIFY_ENV_FILE=~/.shopify-tabouret.env) :
  python -I _Scripts/tb_produit_du_jour.py etat                  -> produit du jour déjà fait ? collections à remailler
  python -I _Scripts/tb_produit_du_jour.py choisir               -> brouillons éligibles dans l'ordre, erreurs du 1er
  python -I _Scripts/tb_produit_du_jour.py controler <slug>      -> erreurs de contrôle SEO d'une fiche
  python -I _Scripts/tb_produit_du_jour.py publier <slug>        -> tags, actif, maillage, vérification, registre
  python -I _Scripts/tb_produit_du_jour.py mailler <collection>  -> rechaîne les liens de la collection (vitrine)
Codes de sortie : 0 ok, 1 erreur de contrôle ou refus, 3 maillage à refaire (vitrine bloquée).
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))  # python -I n'ajoute pas le dossier du script : shopify_admin, tb_* sont à côté
NICHE = ICI.parent / "Niches" / "tabouret-de-bar"
REGISTRE = NICHE / "blog" / "produits-du-jour.json"
PRODUCTION = NICHE / "assets" / "carrousels" / "_production-v2.md"
IMAGES_MIN = 12


# --- fonctions pures -----------------------------------------------------------

def ordre_registre(md: str) -> list[str]:
    """Slugs des lignes B<n> et N<n> du registre des carrousels v2, dans l'ordre du fichier."""
    return re.findall(r"^\|\s*[BN]\d+\s*\|\s*`([^`]+)`", md, re.M)


def eligibles(produits: list[dict], fiches: list[dict], menu: set[str], ordre: list[str]) -> list[dict]:
    """Brouillons prêts à publier, collection la plus vide d'abord, puis ordre du registre, puis slug."""
    from tb_collections_seo import porte_mot_cle
    statut = {p["handle"]: p for p in produits}
    actifs = Counter(f["tags"][0] for f in fiches if statut.get(f["handle"], {}).get("status") == "ACTIVE")
    rang = {s: i for i, s in enumerate(ordre)}
    out = []
    for f in fiches:
        p = statut.get(f["handle"])
        mere = f["tags"][0]
        if not p or p["status"] != "DRAFT" or p["mediaCount"]["count"] < IMAGES_MIN:
            continue
        if not str(f.get("carrousel", "")).endswith("-v2") or mere not in menu or not porte_mot_cle(f["titre"], mere):
            continue
        out.append({"slug": f["slug"], "handle": f["handle"], "titre": f["titre"], "collection": mere,
                    "actifs": actifs[mere]})
    return sorted(out, key=lambda e: (e["actifs"], rang.get(e["slug"], len(rang)), e["slug"]))


def deja_fait(registre: list[dict], jour: str) -> bool:
    """Une ligne à la date du jour, avec ou sans produit, vaut le passage du jour."""
    return any(r.get("date") == jour for r in registre)


def a_remailler(registre: list[dict]) -> list[str]:
    out = []
    for r in registre:
        if r.get("maillage") == "a_refaire" and r.get("collection") not in out:
            out.append(r["collection"])
    return out


def _grille(html: str) -> str:
    """Contenu de <div class="tb-coll-grille"> jusqu'à sa </div> fermante (les cartes contiennent des div)."""
    m = re.search(r'<div[^>]*class="tb-coll-grille"[^>]*>', html)
    if not m:
        return ""
    prof = 1
    for t in re.finditer(r"<div\b|</div>", html[m.end():]):
        prof += 1 if t.group(0) == "<div" else -1
        if prof == 0:
            return html[m.end():m.end() + t.start()]
    return html[m.end():]


def ordre_html(html: str) -> list[str]:
    """Handles des cartes produit de la grille, dans l'ordre affiché, sans doublon."""
    out = []
    for h in re.findall(r'class="pc" href="(?:/collections/[^/"]+)?/products/([a-z0-9-]+)', _grille(html)):
        if h not in out:
            out.append(h)
    return out


def pages_html(html: str) -> int:
    nav = re.search(r'class="tb-pagination".*?</nav>', html, re.S)
    return max([int(n) for n in re.findall(r"page=(\d+)", nav.group(0))] or [1]) if nav else 1


# --- vitrine -----------------------------------------------------------------------

DOMAINE = "https://le-tabouret-de-bar.com"
ESSAIS_VITRINE = 6


class VitrineBloquee(RuntimeError):
    """La vitrine répond 429 (local_rate_limited) malgré les pauses demandées par retry-after."""


def _get(url: str) -> tuple[int, str, int]:
    """(code HTTP, page rendue, retry-after en s), lue par un vrai Chrome (`vitrine_html.mjs`) : la vitrine répond 429
    à curl et au client Python, 200 à Chrome (constaté le 24-11)."""
    import json
    import subprocess
    r = subprocess.run(["node", str(ICI / "vitrine_html.mjs"), url], capture_output=True, text=True, encoding="utf-8",
                       timeout=120)
    d = json.loads(r.stdout or "{}")
    return int(d.get("status", 0)), d.get("html", ""), int(d.get("retryAfter", 60))


def _attendre(s: float) -> None:
    import time
    time.sleep(s)


def _page(url: str) -> str:
    for essai in range(ESSAIS_VITRINE):
        code, corps, ra = _get(url)
        if code == 200:
            return corps
        if code != 429:
            raise RuntimeError(f"{url} : HTTP {code}")
        if essai < ESSAIS_VITRINE - 1:
            _attendre(ra + 5)
    raise VitrineBloquee(f"{url} : 429 après {ESSAIS_VITRINE} essais")


def ordre_vitrine_html(collection: str) -> list[str]:
    """Ordre réel d'affichage de la collection, lu dans la grille HTML (toutes les pages de 24)."""
    url = f"{DOMAINE}/collections/{collection}"
    html = _page(url)
    out = ordre_html(html)
    for n in range(2, pages_html(html) + 1):
        _attendre(2)
        out += [h for h in ordre_html(_page(f"{url}?page={n}")) if h not in out]
    return out


# --- Shopify et fiches -------------------------------------------------------------

def _sa():
    import shopify_admin as sa
    return sa


def produits_shopify() -> list[dict]:
    q = """query($c:String){ products(first:250, after:$c){ pageInfo { hasNextPage endCursor }
      nodes { id handle status tags mediaCount { count } } } }"""
    out, c = [], None
    while True:
        r = _sa().gql(q, {"c": c})["products"]
        out += r["nodes"]
        if not r["pageInfo"]["hasNextPage"]:
            return out
        c = r["pageInfo"]["endCursor"]


def _fiches() -> list[dict]:
    from tb_copies import toutes_les_fiches
    return toutes_les_fiches()


def _fiche(slug: str) -> dict:
    return next(f for f in _fiches() if f["slug"] == slug)


def _en_ligne() -> set[str]:
    return {p["handle"] for p in produits_shopify() if p["status"] == "ACTIVE"}


def _menu() -> set[str]:
    import tb_collections_seo as tc
    return {h for _, h in tc._menu()}


def _elig_par_slug() -> dict[str, dict]:
    ordre = ordre_registre(PRODUCTION.read_text(encoding="utf-8"))
    return {e["slug"]: e for e in eligibles(produits_shopify(), _fiches(), _menu(), ordre)}


def erreurs_fiche(f: dict, en_ligne: set[str]) -> list[str]:
    """Contrôle SEO de tb_descriptions_seo sur la description SANS la phrase du produit suivant (cas le plus court :
    dernière de sa collection, 1 lien), plus le plafond de mots AVEC cette phrase."""
    import tb_collections_seo as tc
    import tb_descriptions_seo as ds
    mere = f["tags"][0]
    mot = "chaise" if f["titre"].lower().startswith("chaise") else "tabouret"
    seule = ds.insecables(ds.rendre(f["description_html"], None, None))
    err = ds.controler(seule, mere, None, en_ligne, _menu(), tc.lire_semantique().get(mere, []), mot)
    n = len(ds._visible(f["description_html"].replace(ds.REPERE, "produit suivant")).split())
    if n > ds.MOTS_MAX:
        err.append(f"mots avec la phrase du produit suivant : {n} ({ds.MOTS_MAX} maximum)")
    # Sans repère, le produit ne liera jamais son suivant ; une balise dans sa phrase empêche rendre() de la retirer.
    if f["description_html"].count(ds.REPERE) != 1:
        err.append(f"repère {ds.REPERE} : {f['description_html'].count(ds.REPERE)} au lieu de 1")
    elif ds.REPERE in seule:
        err.append(f"repère {ds.REPERE} : sa phrase contient une balise, elle ne peut pas être retirée")
    return err


def _fiches_actives_de(collection: str) -> list[dict]:
    en_ligne = _en_ligne()
    return [f for f in _fiches() if f["tags"][0] == collection and f["handle"] in en_ligne]


def _pousser_fiche(f: dict, suivant: str | None) -> None:
    import tb_descriptions_seo as ds
    titres = {x["handle"]: x["titre"] for x in _fiches()}
    pid = {p["handle"]: p["id"] for p in produits_shopify()}[f["handle"]]
    ds.pousser(pid, ds.insecables(ds.rendre(f["description_html"], suivant, titres.get(suivant))))


def mailler(collection: str) -> list[str]:
    """Rechaîne les liens « produit suivant » de la collection dans l'ordre de la vitrine. Renvoie les handles poussés."""
    from tb_descriptions_seo import suivants_par_collection
    ordre = ordre_vitrine_html(collection)
    fiches = {f["handle"]: f for f in _fiches_actives_de(collection)}
    membres = [h for h in ordre if h in fiches]
    suivants = suivants_par_collection({collection: membres}, {h: collection for h in membres})
    for h in membres:
        _pousser_fiche(fiches[h], suivants[h])
    return membres


# --- registre ----------------------------------------------------------------------

def _registre() -> list[dict]:
    import json
    return json.loads(REGISTRE.read_text(encoding="utf-8")) if REGISTRE.exists() else []


def _ecrire_registre(lignes: list[dict]) -> None:
    import json
    REGISTRE.write_text(json.dumps(lignes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def _ajouter_au_registre(ligne: dict) -> None:
    _ecrire_registre(_registre() + [ligne])


def _marquer_maille(collection: str, membres: list[str]) -> None:
    """« fait » seulement pour un produit retrouvé dans la grille de la vitrine et donc chaîné."""
    lignes = _registre()
    for r in lignes:
        if r.get("collection") == collection and r.get("maillage") == "a_refaire" and r.get("handle") in membres:
            r["maillage"] = "fait"
    _ecrire_registre(lignes)


# --- publication -------------------------------------------------------------------

def _envoyer_fiche(f: dict) -> None:
    """Tags (une seule collection) et description sans produit suivant ; un original garde son statut DRAFT.
    L'ordre de la vitrine n'est pas lu ici : un brouillon n'a pas de produit suivant (tb_descriptions_seo)."""
    import tb_descriptions_seo as ds
    lire = ds.ordres_collections
    ds.ordres_collections, ds._MAILLAGE = (lambda cols: {}), None
    try:
        if f.get("copie_de"):
            import tb_copies
            tb_copies.pousser_copie(f["slug"])  # active et publie la copie elle-même
        else:
            import tb_produits
            tb_produits.traiter(f["slug"])
    finally:
        ds.ordres_collections, ds._MAILLAGE = lire, None


def _verifier(f: dict) -> list[str]:
    err = []
    p = next((x for x in produits_shopify() if x["handle"] == f["handle"]), None)
    if not p or p["status"] != "ACTIVE":
        err.append("statut Shopify différent de ACTIVE")
    else:
        cols = sorted(t for t in p["tags"] if t.startswith(("tabouret-de-bar", "chaise-de-bar")))
        attendu = sorted([f["tags"][0]] + (["chaise-de-bar"] if f["tags"][0].startswith("chaise-de-bar-") else []))
        if cols != attendu:
            err.append(f"tags de collection {cols}, attendu {attendu}")
    try:
        _page(f"{DOMAINE}/products/{f['handle']}")
    except Exception as e:  # noqa: BLE001 — la vérification note, elle ne casse pas la publication faite
        err.append(f"fiche en ligne illisible : {e}")
    return err


class Refus(RuntimeError):
    """Refus AVANT toute étape irréversible : rien n'a été publié, la journée reste libre."""


def _activer(f: dict) -> None:
    import tb_descriptions_seo as ds
    pid = next(p["id"] for p in produits_shopify() if p["handle"] == f["handle"])
    ds.activer(pid, ds.publication_boutique())


def _maj_ligne(jour: str, maj: dict) -> None:
    lignes = _registre()
    next(r for r in lignes if r.get("date") == jour).update(maj)
    _ecrire_registre(lignes)


def publier(slug: str, jour: str) -> dict:
    """La ligne du jour est écrite AVANT l'étape irréversible (activation, ou envoi d'une copie qui s'active elle-même) :
    quoi qu'il arrive ensuite, la journée est prise et aucun 2e produit ne part (relecture finale du 24/11)."""
    if deja_fait(_registre(), jour):
        raise Refus(f"produit du jour déjà fait le {jour}")
    e = _elig_par_slug().get(slug)
    if e is None:
        raise Refus(f"{slug} : brouillon non éligible (DRAFT, 12 images, carrousel v2, collection du menu)")
    f = _fiche(slug)
    err = erreurs_fiche(f, _en_ligne())
    if err:
        raise Refus(f"{slug} : contrôle SEO en échec : " + " ; ".join(err))
    ligne = {"date": jour, "slug": slug, "handle": f["handle"], "collection": e["collection"], "maillage": "a_refaire",
             "verification": "en_cours"}
    if f.get("copie_de"):
        _ajouter_au_registre(ligne)
        _envoyer_fiche(f)
    else:
        _envoyer_fiche(f)  # tags et description, le statut reste DRAFT
        _ajouter_au_registre(ligne)
        _activer(f)
    try:
        ligne["maillage"] = "fait" if f["handle"] in mailler(e["collection"]) else "a_refaire"
    except Exception as x:  # noqa: BLE001 — le produit est en ligne : on note, le robot remaille demain
        ligne["erreur"] = f"maillage : {x}"
    try:
        ligne["verification"] = _verifier(f) or "ok"
    except Exception as x:  # noqa: BLE001
        ligne["verification"] = [f"vérification impossible : {x}"]
    _maj_ligne(jour, ligne)
    return ligne


# --- ligne de commande -------------------------------------------------------------

def main(argv: list[str]) -> int:
    import json
    import sys
    from datetime import date
    sys.stdout.reconfigure(encoding="utf-8")
    jour = date.today().isoformat()
    cmd, args = (argv[0], argv[1:]) if argv else ("etat", [])
    if cmd == "etat":
        print(json.dumps({"jour": jour, "fait_aujourdhui": deja_fait(_registre(), jour),
                          "a_remailler": a_remailler(_registre())}, ensure_ascii=False, indent=2))
        return 0
    _sa().assert_shop()
    if cmd == "choisir":
        elig = list(_elig_par_slug().values())
        for e in elig:
            print(f"{e['actifs']:2} actif(s) | {e['collection']:32} | {e['slug']}")
        if not elig:
            if not deja_fait(_registre(), jour):
                _ajouter_au_registre({"date": jour, "slug": None, "handle": None, "collection": None, "maillage": None})
            print("aucun brouillon prêt : rien à publier aujourd'hui")
            return 0
        err = erreurs_fiche(_fiche(elig[0]["slug"]), _en_ligne())
        print(f"\nproduit du jour : {elig[0]['slug']} ({len(err)} erreur(s))")
        for x in err:
            print(f"  - {x}")
        return 1 if err else 0
    if cmd == "controler":
        err = erreurs_fiche(_fiche(args[0]), _en_ligne())
        for x in err:
            print(f"{args[0]} : {x}")
        print(f"{len(err)} erreur(s)")
        return 1 if err else 0
    if cmd == "publier":
        try:
            ligne = publier(args[0], jour)
        except Refus as e:
            print(f"refus : {e}")
            return 1
        except Exception as e:  # noqa: BLE001 — après l'écriture du registre : la journée est prise, ne rien relancer
            print(f"publication interrompue, ligne du jour écrite, à vérifier à la main : {e}")
            return 3
        print(json.dumps(ligne, ensure_ascii=False, indent=2))
        return 3 if ligne["maillage"] == "a_refaire" or ligne["verification"] != "ok" else 0
    if cmd == "mailler":
        try:
            membres = mailler(args[0])
        except VitrineBloquee as e:
            print(f"vitrine bloquée : {e}")
            return 3
        print("\n".join(membres))
        _marquer_maille(args[0], membres)
        reste = [r["handle"] for r in _registre() if r.get("collection") == args[0] and r.get("maillage") == "a_refaire"]
        if reste:
            print(f"pas encore dans la grille de la vitrine : {', '.join(reste)}")
        return 3 if reste else 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    import sys
    sys.exit(main(sys.argv[1:]))
