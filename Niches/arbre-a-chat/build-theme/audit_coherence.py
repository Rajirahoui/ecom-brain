#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit de coherence transversale d'un theme : chaque fait (delai, retour, frais,
pays, offert, origine, matiere, paiement, contact, prix, avis, garantie, stock)
doit avoir UNE valeur sur tout le site. Le script telecharge toutes les pages
publiques (sitemap + policies + panier) avec un seul porte-cookies d'apercu,
extrait le texte visible, puis liste par theme les valeurs distinctes et leurs
contextes, page par page. Il ne juge pas : il montre les ecarts, la lecture
humaine tranche.
Sourcer ~/.shopify-ecombrain.env avant (verif_paliers, importe en chaine).
Usage :
    python3 audit_coherence.py --telecharger <id theme|live> <dossier>
    python3 audit_coherence.py --analyser <dossier> [--tout]
"""
import html as htmlmod
import json
import re
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verif_gmc_prix import BASE, ouvreur, charger, theme_rendu  # noqa: E402

POLICIES = ["legal-notice", "terms-of-service", "refund-policy", "shipping-policy",
            "privacy-policy", "contact-information"]
EXTRA = ["/cart"]


# ---------------------------------------------------------------- telechargement
def telecharger(theme, dossier):
    dossier = Path(dossier)
    (dossier / "pages").mkdir(parents=True, exist_ok=True)
    urls = [u.strip() for u in (dossier / "urls.txt").read_text(encoding="utf-8").splitlines() if u.strip()]
    urls = [u for u in urls if not u.endswith("agents.md")]
    urls += [f"{BASE}/policies/{p}" for p in POLICIES] + [f"{BASE}{e}" for e in EXTRA]
    ouvre = ouvreur()
    racine = charger(ouvre, f"{BASE}/?preview_theme_id={theme}" if theme != "live" else f"{BASE}/")
    rendu = theme_rendu(racine)
    print(f"racine : theme rendu {rendu}")
    if theme != "live" and rendu != theme:
        raise SystemExit("ARRET : le cookie d'apercu n'est pas pose")
    index = {}
    for i, u in enumerate(urls):
        time.sleep(1.2)
        chemin = u.replace(BASE, "") or "/"
        nom = re.sub(r"[^a-z0-9]+", "_", chemin.strip("/").lower()) or "racine"
        try:
            h = charger(ouvre, u)
        except urllib.error.HTTPError as e:
            print(f"  {chemin:60} HTTP {e.code}")
            index[chemin] = {"fichier": None, "http": e.code}
            continue
        t = theme_rendu(h)
        (dossier / "pages" / f"{nom}.html").write_text(h, encoding="utf-8")
        index[chemin] = {"fichier": f"pages/{nom}.html", "theme": t, "octets": len(h)}
        print(f"  {chemin:60} {len(h):>7} octets  theme {t}")
    (dossier / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(index)} pages")


# ---------------------------------------------------------------- extraction
def texte_visible(h):
    h = re.sub(r"(?is)<(script|style|noscript|template|svg)\b.*?</\1>", " ", h)
    h = re.sub(r"(?s)<!--.*?-->", " ", h)
    h = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h[1-6]|tr|section|article|summary|details|dt|dd)>", "\n", h)
    h = re.sub(r"<[^>]+>", " ", h)
    h = htmlmod.unescape(h)
    h = h.replace("\xa0", " ").replace(" ", " ")
    h = re.sub(r"[ \t]+", " ", h)
    h = re.sub(r"\n\s*\n+", "\n", h)
    return h.strip()


def jsonld(h):
    out = []
    for bloc in re.findall(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>', h):
        try:
            out.append(json.loads(bloc))
        except ValueError:
            pass
    return out


def meta(h, nom):
    m = re.search(r'<meta[^>]+name="%s"[^>]+content="([^"]*)"' % nom, h, re.I)
    return htmlmod.unescape(m.group(1)) if m else None


def titre(h):
    m = re.search(r"(?is)<title>(.*?)</title>", h)
    return htmlmod.unescape(re.sub(r"\s+", " ", m.group(1))).strip() if m else None


# ---------------------------------------------------------------- themes d'audit
THEMES = {
    "delais": r"(?:\d+\s*(?:à|a|-|–)\s*\d+|sous\s+\d+|\d+)\s*(?:jours?|j\b|semaines?|heures?|h\b)(?:\s*ouvr[ée]s?)?",
    "retours": r"(?:rétractation|retour|rembours|changer d.avis|satisfait|échange)",
    "livraison": r"(?:livraison|expédi|frais de port|port offert|acheminement|transporteur|colis|Colissimo|Chronopost|DHL|UPS|Mondial Relay)",
    "pays": r"(?:Belgique|Suisse|Luxembourg|Europe|européen|UE\b|international|DOM|Corse|Monaco|France métropolitaine|étranger|hors France)",
    "offres": r"(?:formule|pack\b|bundle|palier|offert(?!e)|économi|barré|promo|réduction|remise|code\b|cadeau|inclus|gratuit(?!e))",
    "origine": r"(?:expédié|expedié|depuis la France|de France|fabriqué|fabriqu|made in|Chine|chinois|atelier|usine|fournisseur|fabricant)",
    "matiere": r"(?:bois massif|chêne|pin massif|particules|contreplaqué|MDF|peluche|sisal|jute|coton|bois véritable|vrai bois)",
    "paiement": r"(?:Klarna|en une fois|plusieurs fois|\b[234] ?[xX]\b|fractionn|paiement sécurisé|PayPal|Apple Pay|carte bancaire|Shop Pay)",
    "contact": r"(?:[\w.+-]+@[\w-]+\.[\w.]+|\+33 ?\d(?:[ .]?\d{2}){4}|\b0[1-9](?:[ .]?\d{2}){4}\b|SIREN|SIRET|TVA|\b\d{3} \d{3} \d{3}\b|Loos|\d{5} [A-Z][a-zé]+|\d{1,2} ?h(?: ?\d{2})? (?:à|-|–) \d{1,2} ?h|lundi|vendredi|samedi|dimanche)",
    "avis": r"(?:avis|étoiles?|★|clients? satisfaits?|note de|\d+ ?% de|\d+ clients|noté)",
    "garantie": r"(?:garanti|garantie|SAV|pièces d.usure|à l.unité|remplaç|compatible)",
    "stock": r"(?:en stock|rupture|disponible|sur commande|précommande|préparé à la commande|délai de préparation)",
    "guide": r"(?:guide des 7|guide des sept|sept premiers jours|7 premiers jours)",
    "prix_texte": r"\b\d{1,3}(?:[  ]\d{3})?,\d{2} ?€|\b\d{2,3} ?€",
}
# Valeurs officielles (relevees dans la config Shopify et le cerveau 01, 14/09)
ATTENDUS = {
    "delai_preparation": "1 à 3 jours ouvrés",
    "delai_acheminement": "3 à 17 jours ouvrés",
    "delai_total": "4 à 20 jours ouvrés",
}


def contextes(texte, motif, marge=70):
    out = []
    for m in re.finditer(motif, texte, re.I):
        a, b = max(0, m.start() - marge), min(len(texte), m.end() + marge)
        c = texte[a:b].replace("\n", " · ")
        out.append((m.group(0), c.strip()))
    return out


def analyser(dossier, tout=False):
    dossier = Path(dossier)
    index = json.loads((dossier / "index.json").read_text(encoding="utf-8"))
    pages = {}
    for chemin, info in index.items():
        if not info.get("fichier"):
            continue
        h = (dossier / info["fichier"]).read_text(encoding="utf-8")
        pages[chemin] = {"html": h, "texte": texte_visible(h), "jsonld": jsonld(h),
                         "titre": titre(h), "meta": meta(h, "description")}
    print(f"{len(pages)} pages analysees\n")

    # 1. delais officiels : ou sont-ils, et quelles autres durees existent
    print("=" * 78 + "\nDELAIS OFFICIELS (chaine exacte) : pages qui les portent")
    for k, v in ATTENDUS.items():
        ou = [c for c, p in pages.items() if v in p["texte"]]
        print(f"  {v:22} {len(ou):>2} page(s) : {', '.join(sorted(ou))[:200]}")

    # 2. chaque theme : valeurs distinctes -> pages
    for nom, motif in THEMES.items():
        valeurs = defaultdict(set)
        exemples = {}
        for chemin, p in pages.items():
            for val, ctx in contextes(p["texte"], motif):
                cle = re.sub(r"\s+", " ", val.lower())
                valeurs[cle].add(chemin)
                exemples.setdefault(cle, {})
                if ctx not in exemples[cle] and len(exemples[cle]) < (12 if tout else 3):
                    exemples[cle][ctx] = chemin
        print("\n" + "=" * 78 + f"\n{nom.upper()} : {len(valeurs)} valeur(s) distincte(s)")
        for cle, ou in sorted(valeurs.items(), key=lambda x: -len(x[1])):
            print(f"\n  [{cle}]  {len(ou)} page(s)")
            for ctx, chemin in exemples[cle].items():
                print(f"     {chemin:40} …{ctx[:170]}…")

    # 3. prix des fiches : JSON-LD vs texte vs meta
    print("\n" + "=" * 78 + "\nPRIX PAR FICHE : JSON-LD, prix visibles, titre")
    for chemin, p in sorted(pages.items()):
        if not chemin.startswith("/products/"):
            continue
        offres = []
        for d in p["jsonld"]:
            for o in ([d] if isinstance(d, dict) else d):
                if isinstance(o, dict) and o.get("@type") == "Product":
                    off = o.get("offers")
                    off = off if isinstance(off, list) else [off]
                    offres += [(x.get("price"), x.get("availability", "").split("/")[-1]) for x in off if x]
        visibles = sorted(set(re.findall(r"\b\d{1,3},\d{2} ?€", p["texte"])))
        print(f"  {chemin[10:]:48} jsonld {offres}  visibles {visibles}")

    # 4. titres et meta descriptions : doublons et longueurs
    print("\n" + "=" * 78 + "\nTITRES / META : doublons")
    par_titre = defaultdict(list)
    for chemin, p in pages.items():
        par_titre[p["titre"]].append(chemin)
    for t, ou in par_titre.items():
        if len(ou) > 1:
            print(f"  titre en double {t!r} : {ou}")
    sans_meta = [c for c, p in pages.items() if not p["meta"]]
    print(f"  pages sans meta description : {sans_meta}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--telecharger":
        telecharger(a[1], a[2])
    elif a and a[0] == "--analyser":
        analyser(a[1], "--tout" in a)
    else:
        print(__doc__)
