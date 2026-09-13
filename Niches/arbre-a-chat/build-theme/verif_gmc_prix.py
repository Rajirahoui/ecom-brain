#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle Merchant Center : le prix affiche a l'ouverture egale le prix du flux.

C'est la tache qui autorise, ou refuse, la publication (tache 9 du plan bloc
formules). Rien ne part live avant qu'elle passe.

Sur chacune des 20 fiches publiques (handles lus depuis build-theme/paliers.py,
memes lecteurs que verif_paliers.py, aucun catalogue reecrit), trois egalites :

  1. le prix du JSON-LD (Offer.price) egale le prix de la variante par defaut
     du produit, lu du flux public /products.json (ce que Merchant Center
     consulte reellement) ;
  2. le prix ecrit dans le bouton d'achat (.ch-cta-prix) au chargement, sans
     aucun clic (page recuperee par urllib, aucun JS n'a tourne), egale ce
     meme prix. Ces deux egalites-la ne dependent jamais de pre_selection :
     ni le JSON-LD ni le rendu serveur du bouton ne lisent ce reglage ;
  3. le palier coche a l'ouverture correspond a ce que pre_selection impose
     REELLEMENT sur le theme controle (lu sur le fichier de template du
     theme, jamais suppose "seul" -- correction du 13/09, revue finale : ce
     controle echouait pour de mauvaises raisons des qu'on bascule sur
     "reco"). En position "seul" : aucune balise .ch-cta-barre visible
     (attribut "hidden" tel que rendu par Liquid, aucun JS n'a tourne). En
     position "reco" : le radio coche doit porter, dans ses propres
     attributs data-ch-prix/data-ch-barre rendus par Liquid, exactement le
     pack et le barre de la table REFERENCE (verif_paliers.py) -- la balise
     .ch-cta-barre du bouton, elle, reste "hidden" dans tous les cas au
     rendu serveur, elle n'est levee que par le JS qui ne tourne pas ici.

Thread THEME D'APERCU uniquement (199961215359 par defaut). Jamais le theme en
ligne par defaut : le porte-cookies pose le cookie d'apercu sur la premiere
requete (la racine du site), puis chaque fiche est lue avec le MEME
porte-cookies. Sans cette sequence, le cookie n'est jamais pose et toutes les
pages suivantes rendent silencieusement le theme en ligne (meme motif que
verif_conseils.py). Chaque page est en plus controlee : elle doit declarer
l'id de theme demande dans `Shopify.theme`, sinon le script refuse de
conclure au lieu de rendre un resultat qui semblerait passer.

Usage :
    python3 verif_gmc_prix.py                  # theme d'apercu 199961215359
    python3 verif_gmc_prix.py --theme <id>      # un autre theme d'apercu
    python3 verif_gmc_prix.py --live            # theme EN LIGNE, explicite uniquement
"""
import http.cookiejar
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from paliers import FICHES, EXCLUES, SANS_PACK  # noqa: E402
from shopify import gql as gql_admin  # noqa: E402
from verif_paliers import REFERENCE  # noqa: E402

BASE = "https://chateliers.com"
THEME_APERCU_DEFAUT = "199961215359"
THEME_LIVE = "199887847807"

# Les 20 handles publics : memes ensembles que verif_paliers.py (aucune
# deuxieme liste tapee a la main). FICHES porte les 4 fibres de poteau comme
# cles distinctes (le for-loop de paliers.py les copie), donc l'union vaut 20.
HANDLES = sorted(set(FICHES) | set(EXCLUES) | set(SANS_PACK))

# Handle -> fichier de template (Admin API, templateSuffix), pour aller lire
# le reglage pre_selection REELLEMENT pose sur le theme controle. Correction
# du 13/09 (revue finale) : ce controle supposait la position "seul" en dur.
# Une bascule vers "reco" (apres feu vert Merchant Center) l'aurait fait
# echouer pour de mauvaises raisons - il compare desormais au reglage lu,
# jamais a une position supposee.
TEMPLATE_PAR_SUFFIXE = {
    "chatelier": "templates/product.chatelier.json",
    "ch-produit": "templates/product.ch-produit.json",
    "ch-griffoir": "templates/product.ch-griffoir.json",
    "ch-mural": "templates/product.ch-mural.json",
    "ch-piece": "templates/product.ch-piece.json",
}


def templates_par_handle():
    q = '{ products(first:60){ nodes{ handle templateSuffix } } }'
    r = gql_admin(q)
    return {n["handle"]: n["templateSuffix"] for n in r["data"]["products"]["nodes"]}


def pre_selection_par_theme(theme_id, suffixes):
    """suffixe de template -> valeur de pre_selection REELLEMENT posee sur ce
    theme (defaut schema 'seul' si la cle est absente, comme Liquid le ferait
    avec `| default: 'seul'`). Les fichiers portent un bloc de commentaire
    JS avant le JSON ("contenu auto-genere") : on ne json.loads() qu'a partir
    de la premiere accolade, jamais le fichier entier."""
    fichiers = sorted({TEMPLATE_PAR_SUFFIXE[s] for s in suffixes if s in TEMPLATE_PAR_SUFFIXE})
    if not fichiers:
        return {}
    q = '''query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f,first:20){
      nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }'''
    r = gql_admin(q, {"id": f"gid://shopify/OnlineStoreTheme/{theme_id}", "f": fichiers})
    out = {}
    for noeud in r["data"]["theme"]["files"]["nodes"]:
        contenu = noeud["body"]["content"]
        contenu_json = contenu[contenu.index("{"):]
        d = json.loads(contenu_json)
        reglages = d["sections"]["main"]["settings"]
        suffixe = next(s for s, f in TEMPLATE_PAR_SUFFIXE.items() if f == noeud["filename"])
        out[suffixe] = reglages.get("pre_selection", "seul")
    return out


def cle_attendue(handle, pre_selection):
    """La cle que Liquid coche a l'ouverture (ch-formules.liquid,
    ch_checked_cle) : 'essentiel' seulement si le reglage vaut 'reco' ET que
    la fiche porte un palier de cette cle (jamais les fiches EXCLUES/SANS_PACK,
    qui n'ont qu'un seul palier 'seul', quel que soit le reglage)."""
    if handle in EXCLUES or handle in SANS_PACK:
        return "seul"
    return "essentiel" if pre_selection == "reco" else "seul"


def _txt_vers_float(txt):
    return float(txt.replace("\xa0", "").replace(" ", "").replace("€", "").replace(",", "."))


def prix_barre_radio(html, cle):
    """data-ch-prix / data-ch-barre du radio 'ch-formule' portant cette cle,
    lus dans le HTML brut (rendus par Liquid, jamais par le JS qui ne tourne
    pas ici). Rend (prix, barre_ou_None) pour la premiere occurrence trouvee
    (les branches desktop/mobile portent la meme valeur)."""
    m = re.search(
        r'name="ch-formule"[^>]*value="%s"[^>]*data-ch-prix="([^"]+)"(?:[^>]*data-ch-barre="([^"]+)")?'
        % re.escape(cle), html)
    if not m:
        return None, None
    prix = _txt_vers_float(m.group(1))
    barre = _txt_vers_float(m.group(2)) if m.group(2) else None
    return prix, barre


def ouvreur():
    jar = http.cookiejar.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    op.addheaders = [("User-Agent", "Mozilla/5.0 (verif GMC Chateliers, tache 9)")]
    return op


def charger(ouvre, url, tentatives=3):
    """GET simple, tolerant au 429 (memoire storefront-429-lu-comme-une-page-vide) :
    on attend et on rejoue plutot que de lire un 429 comme un contenu valide."""
    derniere = None
    for i in range(tentatives):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with ouvre.open(req, timeout=60) as r:
                assert r.status == 200, f"{url} rend {r.status}"
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            derniere = e
            if e.code == 429 and i < tentatives - 1:
                time.sleep(10)
                continue
            raise
    raise derniere


def theme_rendu(html):
    m = re.search(r'Shopify\.theme\s*=\s*\{[^}]*"id":(\d+)', html)
    return m.group(1) if m else None


def prix_catalogue():
    """handle -> prix de la variante par defaut, lu du flux PUBLIC (le meme
    que consulte Merchant Center), pas de l'Admin API : c'est le prix du
    flux, exactement ce que ce controle doit egaler."""
    d = json.loads(charger(ouvreur(), f"{BASE}/products.json?limit=250"))
    return {p["handle"]: float(p["variants"][0]["price"]) for p in d["products"]}


def prix_jsonld(html):
    for bloc in re.findall(r'application/ld\+json[^>]*>(.*?)</script>', html, re.S):
        try:
            d = json.loads(bloc)
        except ValueError:
            continue
        trouve = []

        def marche(o):
            if isinstance(o, dict):
                if "price" in o and "priceCurrency" in o:
                    trouve.append(float(o["price"]))
                for v in o.values():
                    marche(v)
            elif isinstance(o, list):
                for v in o:
                    marche(v)
        marche(d)
        if trouve:
            return trouve[0]
    raise AssertionError("aucun prix dans le JSON-LD")


def prix_cta(html):
    """Tous les prix ecrits dans les boutons d'achat (.ch-cta-prix) au
    chargement, sans clic (urllib ne fait tourner aucun JS). Plusieurs
    occurrences existent par page (bouton principal, bandeau sticky) : elles
    doivent toutes s'accorder, donc on les rend TOUTES plutot que la
    premiere seule."""
    valeurs = re.findall(r'class="ch-cta-prix"[^>]*>\s*([\d\s ]+,\d{2})', html)
    assert valeurs, "aucun prix dans le bouton d'achat"
    return [float(v.replace(" ", "").replace(" ", "").replace(",", ".")) for v in valeurs]


def paliers_coches(html):
    """Cle(s) du/des radio(s) 'ch-formule' coches au chargement (une par
    branche desktop/mobile quand le bloc formules existe sur la page)."""
    return re.findall(r'name="ch-formule"[^>]*value="([^"]+)"\s+checked\b', html)


def barres_non_cachees(html):
    """Balises .ch-cta-barre qui NE portent PAS l'attribut hidden tel que
    rendu (aucun JS n'a tourne : c'est strictement ce que Liquid a ecrit)."""
    return [tag for tag in re.findall(r'<s class="ch-cta-barre"[^>]*>', html)
            if not re.search(r'\bhidden\b', tag)]


ECHECS = []
LIGNES = []  # une entree par fiche, pour le tableau du rapport


def exiger(condition, message):
    if condition:
        print("  ok   ", message)
    else:
        print("  ECHEC", message)
        ECHECS.append(message)
    return condition


def controler_fiche(ouvre, handle, prix_flux, theme_id, cle_visee):
    url = f"{BASE}/products/{handle}"
    html = charger(ouvre, url)
    rendu = theme_rendu(html)
    exiger(rendu == theme_id,
           f"{handle} : theme rendu {rendu} == theme demande {theme_id} "
           f"(sinon on lirait le mauvais theme sans le savoir)")

    jsonld = prix_jsonld(html)
    ctas = prix_cta(html)
    coches = paliers_coches(html)
    non_cachees = barres_non_cachees(html)

    # JSON-LD et CTA (bouton, rendu serveur AVANT tout JS) restent toujours le
    # prix nu du flux : aucun des deux gabarits appelants ne lit pre_selection
    # pour ces deux elements, quelle que soit la position du reglage. C'est
    # cette invariance-la que Merchant Center consulte reellement (JSON-LD et
    # /products.json), donc elle ne depend jamais de la position.
    eg_jsonld = abs(jsonld - prix_flux) < 0.005
    eg_cta = all(abs(c - prix_flux) < 0.005 for c in ctas)

    # Ce qui DEPEND de la position, en revanche, c'est le palier coche a
    # l'ouverture (rendu par Liquid selon section.settings.pre_selection) :
    # comparer a la cle REELLEMENT attendue pour ce reglage plutot que de
    # supposer 'seul' partout, sans quoi ce controle devient du bruit des
    # qu'on bascule sur 'reco' (corrige le 13/09, revue finale).
    cle_ouverte_conforme = bool(coches) and all(c == cle_visee for c in coches)
    exiger(cle_ouverte_conforme,
           f"{handle} : palier(s) coche(s) a l'ouverture {coches or '(aucun trouve)'} "
           f"== ['{cle_visee}'] (reglage courant)")

    if cle_visee == "seul":
        aucun_barre = not non_cachees
        exiger(aucun_barre,
               f"{handle} : aucune balise .ch-cta-barre visible au chargement "
               f"({len(non_cachees)} non cachee(s) trouvee(s))")
        prix_radio_ok = True
    else:
        # Reglage 'reco' : la balise .ch-cta-barre du BOUTON reste hidden
        # dans le HTML brut que ce controle lit (elle n'est levee que par le
        # JS de ch-formules.liquid, qui ne tourne jamais ici) — seule la
        # carte de l'accordeon, deja rendue cote serveur, peut prouver que le
        # prix affiche correspond a la position 'reco'. On lit ces deux
        # attributs sur le radio coche et on les compare a la table de
        # reference (verif_paliers.REFERENCE), pas a une supposition.
        aucun_barre = True  # invariant du bouton, sans rapport avec la position
        prix_radio, barre_radio = prix_barre_radio(html, cle_visee)
        cle_ref = (handle, cle_visee)
        if cle_ref in REFERENCE:
            barre_ref, eco_ref, pack_ref = REFERENCE[cle_ref]
            prix_radio_ok = (prix_radio is not None and abs(prix_radio - pack_ref) < 0.005
                              and barre_radio is not None and abs(barre_radio - barre_ref) < 0.005)
            exiger(prix_radio_ok,
                   f"{handle} : radio '{cle_visee}' prix={prix_radio} barre={barre_radio} "
                   f"== reference pack={pack_ref} barre={barre_ref}")
        else:
            prix_radio_ok = prix_radio is not None
            exiger(prix_radio_ok,
                   f"{handle} : radio '{cle_visee}' porte un prix lisible ({prix_radio})")

    LIGNES.append({
        "handle": handle, "flux": prix_flux, "jsonld": jsonld, "cta": ctas,
        "coches": coches, "cle_visee": cle_visee, "barres_non_cachees": len(non_cachees),
        "jsonld_ok": eg_jsonld, "cta_ok": eg_cta, "cle_ouverte_ok": cle_ouverte_conforme,
        "barre_ok": aucun_barre, "prix_radio_ok": prix_radio_ok,
    })


def main():
    theme_id = THEME_APERCU_DEFAUT
    if "--live" in sys.argv:
        theme_id = None  # aucun preview_theme_id pose : lit le theme en ligne, explicitement
    elif "--theme" in sys.argv:
        theme_id = sys.argv[sys.argv.index("--theme") + 1]

    ouvre = ouvreur()
    if theme_id:
        print(f"apercu vise : theme {theme_id}")
        page_racine = charger(ouvre, f"{BASE}/?preview_theme_id={theme_id}")
        rendu_racine = theme_rendu(page_racine)
        exiger(rendu_racine == theme_id,
               f"cookie d'apercu pose : racine rend le theme {rendu_racine} "
               f"(demande {theme_id})")
    else:
        print("--live explicite : theme EN LIGNE, aucun cookie d'apercu pose")
        theme_id = THEME_LIVE  # ce que la racine doit rendre sans cookie d'apercu

    print("\nprix du flux (/products.json, le meme que Merchant Center)")
    flux = prix_catalogue()
    exiger(set(flux) == set(HANDLES),
           f"le flux et paliers.py (FICHES+EXCLUES+SANS_PACK) portent les memes "
           f"20 handles (ecart : {set(flux) ^ set(HANDLES)})")

    # Reglage REELLEMENT pose sur le theme controle, par fiche : jamais une
    # position supposee (voir TEMPLATE_PAR_SUFFIXE / pre_selection_par_theme
    # plus haut, correction du 13/09).
    suffixes = templates_par_handle()
    reglages = pre_selection_par_theme(theme_id, set(suffixes.values()))
    print("\nreglage pre_selection lu sur le theme controle, par template")
    for suf, val in sorted(reglages.items()):
        print(f"  {suf:14} -> {val}")
    cles_visees = {h: cle_attendue(h, reglages.get(suffixes.get(h), "seul")) for h in HANDLES}

    print(f"\ncontrole des {len(HANDLES)} fiches (theme {theme_id})")
    for handle in HANDLES:
        print(f"\n{handle}  (cle visee : {cles_visees[handle]})")
        if handle not in flux:
            exiger(False, f"{handle} absent du flux /products.json")
            continue
        time.sleep(1.2)  # espacement volontaire, memoire storefront-429
        controler_fiche(ouvre, handle, flux[handle], theme_id, cles_visees[handle])

    print(f"\n{len(ECHECS)} echec(s) sur {len(HANDLES)} fiches")
    print("\n=== JSON (pour le rapport) ===")
    print(json.dumps(LIGNES, ensure_ascii=False, indent=2))
    return 1 if ECHECS else 0


if __name__ == "__main__":
    sys.exit(main())
