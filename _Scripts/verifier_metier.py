#!/usr/bin/env python3
"""Vérifie les livrables JSON des neuf métiers d'une niche (contrat partagé avec Cortex, le lecteur zod et les consignes).

  python3 _Scripts/verifier_metier.py <metier> <Niches/niche> [--handle h]
  metier : persona | angles | offre | copy | images | brouillon | merchant_motifs | indexation | campagne_google | campagne_meta
  (--handle obligatoire pour images ; pour merchant_motifs et indexation il porte le jour AAAA-MM-JJ)

Chaque lancement ecrit Niches/<niche>/verif-<metier>[-<handle>].json (hash sha256 du livrable, fautes, avertissements) ;
Cortex le lit et bloque Valider si la trace manque, est perimee (hash different) ou porte une faute.
Sortie : `faute: <metier> : <texte>` et `avertissement: <metier> : <texte>`, une par ligne ; code 1 s'il y a une faute.
Un fichier absent ou illisible est une faute. Notation : `?` = clé facultative (absente ou null) ; `|null` = valeur null admise.

CONTRAT (schema 1, toute clé non marquée est obligatoire, tout fichier porte `"schema": 1`)
  Fichiers dans Niches/<niche>/ : persona.json angles.json offre.json copy.json brouillon.json ;
  images-<handle>.json (un niveau sous la niche) ; fournisseur-<handle>.md (tableau des specs + lien source).

persona.json
  verbatims{total int, par_source{<source>: int}, chemin_raw str}
  douleurs[{texte str, rang int, occurrences int, verbatims[str]}]   exactement une douleur rang 1
  desirs[str]  objections[{objection str, reponse str}]  vocabulaire[str]
  awareness str  sophistication str|int
  prix_psychologique{bas num, median num, haut num}  canaux[str]
  direction_art{mood str, palette[str], references[str], anti_references[str]}
  seo_seed[str]  concurrents[{domaine str, teardown str}]  sources[str]
  params?{seuil_verbatims int}   écrit par le Mac depuis une correction de Raji
  cohérence : verbatims.total >= 30, sauf params.seuil_verbatims (alors >= ce seuil)
angles.json
  principal{phrase, pourquoi, douleur, levier, forme_licite : str}   douleur = un douleurs[].texte de persona.json
  secondaires[{phrase str, pourquoi str}]   exactement 2
  test_solidite{passe bool, notes str}  declinaisons{hero str, fiche str, ad str}
offre.json
  prix_ttc num
  prix_barre_justifie  false | {prix num, pratique_depuis "AAAA-MM-JJ" (>= 30 j avant aujourd'hui), preuve str non vide}
  stack_valeur[str]  bundle object|null  garantie str
  urgence_reelle  "aucune" | {type, preuve str non vide}   type dans URGENCES_LICITES
  couts{cout_livre num, frais_variables_ht num, cogs_source str}
  marge_nette_pct num (en %)   = (prix_ttc/1.2 - cout_livre - frais_variables_ht) / (prix_ttc/1.2) * 100, à 1 point près
  variantes_ab[object]
  produits[{handle slug unique, titre_provisoire str, prix_ttc num, variantes[{titre str, prix_ttc num > 0, sku?}], stock_initial? int}]  non vide
copy.json
  charte{registre str, tu_vous str, mots_signature[str], mots_bannis[str], budget_puce? int (défaut 42)}
  produits[{handle (dans offre.json produits[]), titre, h1, accroche, description_html, brief_applique : str non vides,
            benefices[str] (1 ligne, <= budget_puce), recevez[str], faq[{q,r}] (une question livraison, une retour),
            specs[{cle, valeur, source : str non vides}], seo{title <= 70, description <= 160}, alt[str]}]
  hero{headline, subheadline, cta, brief_applique : str}  pages{livraison, retours, a_propos : str}
  sources{fournisseur str}
  cohérence : tout texte client passe regles_copy.fautes (mots_bannis inclus), n'est pas du code (est_code) ;
  chaque nombre avec unité y est présent dans fournisseur-<handle>.md (obligatoire par produit) ou offre.json,
  hors liste blanche 14 j, 30 j, 24 h.
images-<handle>.json
  produit str  concurrent{domaine str, galerie_n int}  nombre_vise int <= 10
  images[{n int, fichier str (relatif à la niche), role cover|benefice|detail|echelle|contexte, fil_chatgpt str|null,
          refs[str], md5 str|null, halal{femme bool, logo_concurrent bool, texte bool}, dimensions[int, int],
          etat ok|a_refaire|manquante}]
  cohérence : fichier existe sinon etat = manquante ; md5 distincts ; halal.femme et halal.logo_concurrent faux.
brouillon.json
  store str  etat_lu{mot_de_passe bool, theme_role bool, actifs bool}   les trois vrais
  (ecrit par pousser_brouillon seul : agregat des traces brouillon-<quoi>.json, + lecture{mot_de_passe, actifs int,
   theme_role, theme_id, lu_le} = valeurs brutes lues, null = non lu, + passes{<quoi>: trace})
  ecritures[{quoi str, handle str, resultat str, le str}]  refus[str] (non vide : avertissement)  sauvegarde str|null
merchant-motifs-<jour>.json   (--handle <jour> ; `schema` facultatif, 1 s'il est présent ; trace verif-merchant_motifs-<jour>.json)
  jour "AAAA-MM-JJ" (= --handle)  compte str
  surfaces[{surface "gratuit"|"annonces",
            motifs[{libelle str non vide, produits int >= 0, exemples[{titre str, id str}] (<= 3), aide https url|null}]}]
  identite{requise bool, texte str|null}
  merchant_api{gratuit {refuses int}|null, annonces {refuses int}|null, jour "AAAA-MM-JJ"|null (facultatif : jour de la photo API)}
  fautes : forme, motif sans surface ou sans nombre, produits < 0, plus de 3 exemples, aide non https.
  avertissement « l'interface et l'API divergent » si la somme des produits d'une surface s'écarte de
  merchant_api.<surface>.refuses de plus de 10 % (jamais une faute).
indexation-<jour>.json   (--handle <jour> ; `schema` facultatif ; trace verif-indexation-<jour>.json)
  jour "AAAA-MM-JJ" (= --handle)  propriete str
  urls[{url https str, etat "demandee"|"deja_demandee"|"non_indexable"|"quota"|"erreur", raison str|null, detail str|null}]
  fautes : plus de 10 URL, etat inconnu, non_indexable sans raison, URL non https.
campagne-google.json   (métier sans handle ; trace verif-campagne_google.json ; euros HT, 2 décimales)
  niche str  compte str (10 chiffres)  merchant_id str  feed_label str  tva_recuperable bool  budget_jour_total num
  repartition{shopping num, search num, motif? str}   euros/jour, somme = budget_jour_total ; 80/20 (à 0,01 près), sinon motif non vide
  fenetre{debut_prevu "AAAA-MM-JJ", fin "AAAA-MM-JJ", perte_acceptee num}
  shopping{produits[{offre str, handle str, titre str, prix, remise_max, cout, frais_paiement, provision_retours,
                     marge_nette, enchere_depart, cpc_plafond, coupe : num}],
           hors_campagne[{handle str, titre str, raison str}]}
  search{groupes[{collection str, url str, produits[handle], mots[{texte str, correspondance "exact"|"expression", enchere num, plafond num}],
                  annonce{titres[str], descriptions[str]}}]}
  negatifs[str]  regles{jours_sans_toucher int, clics_min int, multiple_marge num, negatif_clics int, mention str}
  formules (recalculées, les champs calculés ne sont jamais crus, tolérance 0,01 inclus) : k = 1 si tva_recuperable sinon 1,2 ;
  marge_nette = prix - remise_max - cout - frais_paiement - provision_retours ; cpc_plafond = floor2(marge × 0,01 / k) ;
  coupe = floor2(2 × marge / k) ; plafond d'un mot = floor2(médiane des marges des produits du groupe × 0,01 / k).
  fautes : champ calculé différent du recalcul ; enchère > plafond ; produit retenu avec marge <= 0 ou plafond < 0,01 ;
  répartition hors 80/20 sans motif ; fin hors [debut_prevu + 7 j, debut_prevu + 21 j] ;
  budget_jour_total × jours > perte_acceptee ; perte_acceptee < somme(enchere_depart / 0,01) ;
  budget Shopping × 7 < max(enchere_depart / 0,01) ; annonce hors 10 à 15 titres <= 30 car. / 2 à 4 descriptions <= 90 car.,
  ou texte qui échoue regles_copy ou contient un mot interdit (miroir de MOTS_INTERDITS_ANNONCE de Cortex) ;
  compte pas sur 10 chiffres ; groupe Search sans produit connu de shopping.produits ; offre ou handle en double ; titres ou descriptions en double (normalisés).
campagne-meta.json   (métier sans handle ; trace verif-campagne_meta.json ; euros TTC, 2 décimales)
  niche str  compte str  pixel str  page str  tva_recuperable bool  marge_nette num  cpa_cible num  budget_test_par_crea num
  budget_jour_total num  fenetre{debut_prevu, fin "AAAA-MM-JJ", perte_acceptee num}  variable_testee "angle"|"visuel"|"texte"
  coffret_reel? bool  cellules[{nom str, angle str, budget_jour num, pubs[{fichier str, sha256 str, texte str, titre str, url str, cta "SHOP_NOW"}]}]
  regles{ctr_bas num, duree_min_jours int, achats_min int, stabilisation_jours int, mention str}
  formules (recalculées) : k = 1 si tva_recuperable sinon 1,2 ; cpa_cible = floor2(marge_nette / k) (tolérance 0,01 inclus) ;
  budget_test_par_crea dans [2 ; 3] × cpa_cible.
  fautes : cpa_cible différent du recalcul ; budget_test_par_crea hors [2 ; 3] × cpa ; somme des budget_jour != budget_jour_total ;
  cellule dont budget_jour × jours < budget_test_par_crea × nombre de pubs (réduire le nombre de cellules, pas le budget) ;
  budget_jour_total × jours > perte_acceptee ; fichier hors statiques/ ou creas-meta/sorties/, absent ou sha256 faux (recalculé sur le disque) ;
  meta-coffret sans coffret_reel true ; url autre qu'un chemin (commence par /, pas //, ni schéma ni domaine : Cortex ajoute le domaine public) ; texte ou titre qui échoue
  regles_copy ou contient un mot interdit ; plus d'une variable testée (angle : seulement des angles distincts, un angle = une créa entière ; visuel : même texte, titre, url, angle ;
  texte : même fichier, angle).
"""

import argparse
import hashlib
import json
import math
import re
import sys
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regles_copy  # noqa: E402

METIERS = ("persona", "angles", "offre", "copy", "images", "brouillon")
JOUR_METIERS = {"merchant_motifs": "merchant-motifs", "indexation": "indexation"}  # fichier <préfixe>-<jour>.json
UNIQUES = {"campagne_google": "campagne-google", "campagne_meta": "campagne-meta"}  # un seul fichier par niche, pas de handle
TOUS = METIERS + tuple(JOUR_METIERS) + tuple(UNIQUES)
# Miroir de MOTS_INTERDITS_ANNONCE (Cortex, src/lib/google/campagne.ts), comparé sans accents ni casse.
MOTS_INTERDITS_ANNONCE = ("derniers jours", "dernier jour", "dernieres pieces", "derniere chance", "stock limite", "stock epuise", "plus que",
                          "offre limitee", "edition limitee", "quantites limitees", "vente flash", "promo flash", "ne tardez pas", "depechez",
                          "avant rupture", "fin de serie", "n°1", "numero 1", "meilleur prix", "le meilleur", "avis clients", "etoiles",
                          "garanti a vie", "satisfait ou rembourse")
SURFACES = ("gratuit", "annonces")
ETATS_INDEX = ("demandee", "deja_demandee", "non_indexable", "quota", "erreur")
URGENCES_LICITES = ("precommande_cloture", "date_limite_fournisseur", "stock_reel_verifie")
ROLES = ("cover", "benefice", "detail", "echelle", "contexte")
ETATS = ("ok", "a_refaire", "manquante")
BLANCHE = {"14j", "30j", "24h"}
S, N, B, NUL = str, (int, float), bool, type(None)
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*$")

SCHEMAS = {
    "persona": {"verbatims": {"total": int, "par_source": dict, "chemin_raw": S},
                "douleurs": [{"texte": S, "rang": int, "occurrences": int, "verbatims": [S]}],
                "desirs": [S], "objections": [{"objection": S, "reponse": S}], "vocabulaire": [S],
                "awareness": S, "sophistication": (S, int), "prix_psychologique": {"bas": N, "median": N, "haut": N},
                "canaux": [S], "direction_art": {"mood": S, "palette": [S], "references": [S], "anti_references": [S]},
                "seo_seed": [S], "concurrents": [{"domaine": S, "teardown": S}], "sources": [S],
                "params?": {"seuil_verbatims?": int}},
    "angles": {"principal": {"phrase": S, "pourquoi": S, "douleur": S, "levier": S, "forme_licite": S},
               "secondaires": [{"phrase": S, "pourquoi": S}],
               "test_solidite": {"passe": B, "notes": S}, "declinaisons": {"hero": S, "fiche": S, "ad": S}},
    "offre": {"prix_ttc": N, "prix_barre_justifie": (False, {"prix": N, "pratique_depuis": S, "preuve": S}),
              "stack_valeur": [S], "bundle": (dict, NUL), "garantie": S,
              "urgence_reelle": ("aucune", {"type": S, "preuve": S}),
              "couts": {"cout_livre": N, "frais_variables_ht": N, "cogs_source": S}, "marge_nette_pct": N,
              "variantes_ab": [dict],
              "produits": [{"handle": S, "titre_provisoire": S, "prix_ttc": N,
                            "variantes": [{"titre": S, "prix_ttc": N, "sku?": S}], "stock_initial?": int}]},
    "copy": {"charte": {"registre": S, "tu_vous": S, "mots_signature": [S], "mots_bannis": [S], "budget_puce?": int},
             "produits": [{"handle": S, "titre": S, "h1": S, "accroche": S, "benefices": [S], "recevez": [S],
                           "description_html": S, "faq": [{"q": S, "r": S}],
                           "specs": [{"cle": S, "valeur": S, "source": S}],
                           "seo": {"title": S, "description": S}, "alt": [S], "brief_applique": S}],
             "hero": {"headline": S, "subheadline": S, "cta": S, "brief_applique": S},
             "pages": {"livraison": S, "retours": S, "a_propos": S}, "sources": {"fournisseur": S}},
    "images": {"produit": S, "concurrent": {"domaine": S, "galerie_n": int}, "nombre_vise": int,
               "images": [{"n": int, "fichier": S, "role": ROLES, "fil_chatgpt": (S, NUL), "refs": [S],
                           "md5": (S, NUL), "halal": {"femme": B, "logo_concurrent": B, "texte": B},
                           "dimensions": [int], "etat": ETATS}]},
    "merchant_motifs": {"jour": S, "compte": S,
                        "surfaces": [{"surface": SURFACES,
                                      "motifs": [{"libelle": S, "produits": int,
                                                  "exemples": [{"titre": S, "id": S}], "aide": (S, NUL)}]}],
                        "identite": {"requise": B, "texte": (S, NUL)},
                        "merchant_api": {"gratuit": ({"refuses": int}, NUL), "annonces": ({"refuses": int}, NUL), "jour?": (S, NUL)}},
    "indexation": {"jour": S, "propriete": S,
                   "urls": [{"url": S, "etat": ETATS_INDEX, "raison": (S, NUL), "detail": (S, NUL)}]},
    "campagne_google": {"niche": S, "compte": S, "merchant_id": S, "feed_label": S, "tva_recuperable": B, "budget_jour_total": N,
                        "repartition": {"shopping": N, "search": N, "motif?": S},
                        "fenetre": {"debut_prevu": S, "fin": S, "perte_acceptee": N},
                        "shopping": {"produits": [{"offre": S, "handle": S, "titre": S, "prix": N, "remise_max": N, "cout": N,
                                                   "frais_paiement": N, "provision_retours": N, "marge_nette": N,
                                                   "enchere_depart": N, "cpc_plafond": N, "coupe": N}],
                                     "hors_campagne": [{"handle": S, "titre": S, "raison": S}]},
                        "search": {"groupes": [{"collection": S, "url": S, "produits": [S],
                                                "mots": [{"texte": S, "correspondance": ("exact", "expression"), "enchere": N, "plafond": N}],
                                                "annonce": {"titres": [S], "descriptions": [S]}}]},
                        "negatifs": [S],
                        "regles": {"jours_sans_toucher": int, "clics_min": int, "multiple_marge": N, "negatif_clics": int, "mention": S}},
    "campagne_meta": {"niche": S, "compte": S, "pixel": S, "page": S, "tva_recuperable": B, "marge_nette": N, "cpa_cible": N,
                      "budget_test_par_crea": N, "budget_jour_total": N,
                      "fenetre": {"debut_prevu": S, "fin": S, "perte_acceptee": N}, "variable_testee": S, "coffret_reel?": B,
                      "cellules": [{"nom": S, "angle": S, "budget_jour": N,
                                    "pubs": [{"fichier": S, "sha256": S, "texte": S, "titre": S, "url": S, "cta": ("SHOP_NOW",)}]}],
                      "regles": {"ctr_bas": N, "duree_min_jours": int, "achats_min": int, "stabilisation_jours": int, "mention": S}},
    "brouillon": {"store": S, "etat_lu": {"mot_de_passe": B, "theme_role": B, "actifs": B},
                  "ecritures": [{"quoi": S, "handle": S, "resultat": S, "le": S}], "refus": [S],
                  "sauvegarde": (S, NUL)},
}


def chemin(niche_dir: Path, metier: str, handle: str | None = None) -> Path:
    if metier in JOUR_METIERS:
        if not handle:
            raise ValueError(f"{metier} demande un jour (--handle AAAA-MM-JJ)")
        return Path(niche_dir) / f"{JOUR_METIERS[metier]}-{handle}.json"
    if metier in UNIQUES:
        return Path(niche_dir) / f"{UNIQUES[metier]}.json"
    if metier == "images":
        if not handle:
            raise ValueError("images demande un handle")
        return Path(niche_dir) / f"images-{handle}.json"
    return Path(niche_dir) / f"{metier}.json"


def _ok(v, o) -> bool:
    """Une option de schéma : type, objet/liste imbriqué, ou littéral (False, "aucune", valeur d'enum)."""
    if isinstance(o, (dict, list)):
        return not _check(v, o, "", [])
    if isinstance(o, type):
        return isinstance(v, o) and (o is bool or not isinstance(v, bool))  # bool est un int en Python
    return v is o if isinstance(o, bool) else v == o


def _check(v, spec, path: str, out: list) -> list:
    ici = path.rstrip(".") or "racine"
    if isinstance(spec, dict):
        if not isinstance(v, dict):
            out.append(f"{ici} : objet attendu")
            return out
        for k, s in spec.items():
            clef = k.rstrip("?")
            if v.get(clef) is None:
                if not k.endswith("?") and not (isinstance(s, tuple) and NUL in s):
                    out.append(f"{path}{clef} : clé obligatoire absente")
            else:
                _check(v[clef], s, f"{path}{clef}.", out)
    elif isinstance(spec, list):
        if not isinstance(v, list):
            out.append(f"{ici} : liste attendue")
            return out
        for i, x in enumerate(v):
            _check(x, spec[0], f"{path}{i}.", out)
    elif not any(_ok(v, o) for o in (spec if isinstance(spec, tuple) else (spec,))):
        out.append(f"{ici} : valeur invalide ({v!r})")
    return out


def _norm(t: str) -> str:
    return re.sub(r"\s+", "", t.replace(",", ".")).casefold()


def _lire(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _textes_copy(p: dict) -> list[str]:
    t = [p.get(k, "") for k in ("titre", "h1", "accroche", "description_html")]
    t += p.get("benefices", []) + p.get("recevez", []) + p.get("alt", [])
    t += [x for f in p.get("faq", []) for x in (f.get("q", ""), f.get("r", ""))]
    t += [x for s in p.get("specs", []) for x in (s.get("cle", ""), s.get("valeur", ""))]
    t += list((p.get("seo") or {}).values())
    return [x for x in t if isinstance(x, str)]


def _nombres_offre(offre: dict) -> set:
    ok = set()

    def parcourir(v):
        if isinstance(v, bool):
            return
        if isinstance(v, (int, float)):
            for f in {str(v), str(int(v)) if float(v).is_integer() else str(v)}:
                ok.add(_norm(f + "€"))
        elif isinstance(v, str):
            ok.update(_norm(n) for n in regles_copy.nombres_avec_unite(v))
        elif isinstance(v, dict):
            [parcourir(x) for x in v.values()]
        elif isinstance(v, list):
            [parcourir(x) for x in v]
    parcourir(offre)
    return ok


def _regles(metier: str, d: dict, niche_dir: Path | None, aujourdhui: date, handle: str | None = None) -> tuple[list, list]:
    f, a = [], []
    voisin = (lambda nom: _lire(Path(niche_dir) / nom)) if niche_dir else (lambda nom: None)

    if metier == "persona":
        seuil = (d.get("params") or {}).get("seuil_verbatims", 30)
        if d["verbatims"]["total"] < seuil:
            f.append(f"verbatims.total {d['verbatims']['total']} < {seuil}")
        n1 = sum(1 for x in d["douleurs"] if x["rang"] == 1)
        if n1 != 1:
            f.append(f"{n1} douleurs de rang 1, une seule attendue")

    elif metier == "angles":
        if len(d["secondaires"]) != 2:
            f.append(f"secondaires : {len(d['secondaires'])} au lieu de 2")
        persona = voisin("persona.json")
        if persona is None:
            a.append("persona.json absent, douleur non recoupée")
        elif d["principal"]["douleur"] not in [x.get("texte") for x in persona.get("douleurs", [])]:
            f.append("principal.douleur absente de persona.json douleurs[].texte")

    elif metier == "offre":
        pb = d["prix_barre_justifie"]
        if pb is True:
            f.append("prix_barre_justifie : true interdit, false ou {prix, pratique_depuis, preuve}")
        elif isinstance(pb, dict):
            try:
                depuis = datetime.strptime(pb["pratique_depuis"], "%Y-%m-%d").date()
                if depuis > aujourdhui - timedelta(days=30):
                    f.append(f"prix barré pratiqué depuis {pb['pratique_depuis']} : moins de 30 j")
            except ValueError:
                f.append("prix_barre_justifie.pratique_depuis : date AAAA-MM-JJ attendue")
            if not pb["preuve"].strip():
                f.append("prix_barre_justifie.preuve vide")
        u = d["urgence_reelle"]
        if u != "aucune" and not (isinstance(u, dict) and u["type"] in URGENCES_LICITES and u["preuve"].strip()):
            f.append(f"urgence_reelle : \"aucune\" ou {{type dans {'|'.join(URGENCES_LICITES)}, preuve}}")
        if not d["produits"]:
            f.append("produits[] vide")
        vus = set()
        for p in d["produits"]:
            if not SLUG.match(p["handle"]) or p["handle"] in vus:
                f.append(f"handle {p['handle']!r} : slug invalide ou en double")
            vus.add(p["handle"])
            if not p["variantes"] or any(v["prix_ttc"] <= 0 for v in p["variantes"]):
                f.append(f"produit {p['handle']} : variantes[] vide ou prix_ttc <= 0")
        if d["prix_ttc"] <= 0:
            f.append("prix_ttc doit être > 0")
            return f, a
        pv = d["prix_ttc"] / 1.2
        marge = (pv - d["couts"]["cout_livre"] - d["couts"]["frais_variables_ht"]) / pv * 100
        if abs(marge - d["marge_nette_pct"]) > 1:
            f.append(f"marge_nette_pct {d['marge_nette_pct']} recalculée {marge:.1f}")

    elif metier == "copy":
        budget = d["charte"].get("budget_puce") or 42
        bannis = d["charte"]["mots_bannis"]
        offre = voisin("offre.json")
        handles = {p["handle"] for p in (offre or {}).get("produits", [])}
        if offre is None and niche_dir:
            f.append("offre.json absent : la copy ne peut pas être vérifiée")
        if not d["produits"]:
            f.append("aucun produit")
        for ident, t in [("hero." + k, d["hero"][k]) for k in ("headline", "subheadline", "cta")] + \
                [("pages." + k, v) for k, v in d["pages"].items()]:
            if not t.strip():
                f.append(f"{ident} vide")
        textes_hero = list(d["hero"].values()) + list(d["pages"].values())
        for t in textes_hero:
            _texte_client(t, "hero/pages", bannis, f)
        if not d["hero"]["brief_applique"].strip():
            f.append("hero : brief_applique vide")
        autorises = BLANCHE | (_nombres_offre(offre) if offre else set())
        for t in textes_hero:
            _nombres(t, autorises, "hero/pages", f)
        for p in d["produits"]:
            h = p["handle"]
            if offre is not None and h not in handles:
                f.append(f"{h} : handle absent de offre.json produits[]")
            for k in ("titre", "h1", "accroche", "description_html", "brief_applique"):
                if not p[k].strip():
                    f.append(f"{h} : {k} vide")
            for k in ("title", "description"):
                if not p["seo"][k].strip():
                    f.append(f"{h} : seo.{k} vide")
            for k in ("benefices", "recevez", "specs", "alt"):
                if not p[k]:
                    f.append(f"{h} : {k} vide")
            if any(not x.strip() for k in ("benefices", "recevez", "alt") for x in p[k]) or \
                    any(not (x["cle"].strip() and x["valeur"].strip()) for x in p["specs"]):
                f.append(f"{h} : entrée vide dans benefices, recevez, specs ou alt")
            for b in p["benefices"]:
                if "\n" in b or len(b) > budget:
                    f.append(f"{h} : bénéfice {b!r} sur plusieurs lignes ou > {budget} car.")
            if len(p["seo"]["title"]) > 70 or len(p["seo"]["description"]) > 160:
                f.append(f"{h} : seo.title <= 70 et seo.description <= 160")
            plat = [unicodedata.normalize("NFD", x["q"]).casefold() for x in p["faq"]]
            for mot in ("livraison", "retour"):
                if not any(mot in q for q in plat):
                    f.append(f"{h} : faq sans question sur {'la livraison' if mot == 'livraison' else 'les retours'}")
            for s in p["specs"]:
                if not s["source"].strip():
                    f.append(f"{h} : specs {s['cle']!r} sans source")
            textes = _textes_copy(p)
            for t in textes:
                _texte_client(t, h, bannis, f)
            if niche_dir:
                fiche = Path(niche_dir) / f"fournisseur-{h}.md"
                if not fiche.is_file():
                    f.append(f"{h} : fournisseur-{h}.md absent")
                    continue
                ok = autorises | {_norm(n) for n in regles_copy.nombres_avec_unite(fiche.read_text(encoding="utf-8"))}
                for t in textes:
                    _nombres(t, ok, h, f)

    elif metier == "images":
        if d["nombre_vise"] > 10:
            f.append(f"nombre_vise {d['nombre_vise']} > 10")
        if handle and d["produit"] != handle:
            f.append(f"produit {d['produit']!r} différent du handle {handle!r}")
        if not d["images"]:
            f.append("images[] vide")
        elif len(d["images"]) < d["nombre_vise"]:
            a.append(f"{len(d['images'])} images sur {d['nombre_vise']}")
        vus = set()
        for im in d["images"]:
            n = f"image {im['n']}"
            if niche_dir and im["etat"] != "manquante" and not (Path(niche_dir) / im["fichier"]).is_file():
                f.append(f"{n} : fichier {im['fichier']} absent alors que etat = {im['etat']}")
            if im["md5"]:
                if im["md5"] in vus:
                    f.append(f"{n} : md5 en double")
                vus.add(im["md5"])
            if im["halal"]["femme"]:
                f.append(f"{n} : halal.femme vrai (veto)")
            if im["halal"]["logo_concurrent"]:
                f.append(f"{n} : halal.logo_concurrent vrai")
            if im["halal"]["texte"]:
                a.append(f"{n} : texte dans l'image")
        manque = sum(1 for im in d["images"] if im["etat"] != "ok")
        if manque:
            a.append(f"{len(d['images']) - manque} sur {d['nombre_vise']} images prêtes, {manque} à produire")

    elif metier == "brouillon":
        for k, v in d["etat_lu"].items():
            if v is not True:
                f.append(f"etat_lu.{k} faux : l'état doit être lu avant toute écriture")
        if d["refus"]:
            a.append(f"{len(d['refus'])} refus : {'; '.join(d['refus'])}")
    elif metier in JOUR_METIERS:
        _regles_jour(metier, d, handle, f, a)
    elif metier == "campagne_google":
        _regles_campagne(d, f)
    elif metier == "campagne_meta":
        _regles_campagne_meta(d, niche_dir, f)
    return f, a


def _floor2(x: float) -> float:
    return math.floor(x * 100 + 1e-9) / 100


def _mediane(v: list) -> float:
    v = sorted(v)
    m = len(v) // 2
    return v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2


def _regles_campagne(d: dict, f: list):
    k = 1 if d["tva_recuperable"] else 1.2
    if not re.fullmatch(r"\d{10}", d["compte"]):
        f.append(f"compte {d['compte']!r} : 10 chiffres attendus")
    prod, marges = d["shopping"]["produits"], {}
    for cle, vus_, lst in (("offre", [], prod), ("handle", [], prod + d["shopping"]["hors_campagne"])):
        for p in lst:
            if p[cle] in vus_:
                f.append(f"{cle} {p[cle]!r} en double dans shopping")
            vus_.append(p[cle])
    for p in prod:
        h, e = p["handle"], 0.01 + 1e-9
        marge = round(p["prix"] - p["remise_max"] - p["cout"] - p["frais_paiement"] - p["provision_retours"], 2)
        plafond, coupe = (_floor2(marge * 0.01 / k), _floor2(2 * marge / k)) if marge > 0 else (0, 0)
        marges[h] = marge
        if abs(marge - p["marge_nette"]) > e:
            f.append(f"{h} : marge_nette {p['marge_nette']} recalculée {marge:.2f}")
        if abs(plafond - p["cpc_plafond"]) > e:
            f.append(f"{h} : cpc_plafond {p['cpc_plafond']} recalculé {plafond:.2f}")
        if abs(coupe - p["coupe"]) > e:
            f.append(f"{h} : coupe {p['coupe']} recalculée {coupe:.2f}")
        if marge <= 0 or plafond < 0.01:
            f.append(f"{h} : produit retenu avec marge {marge:.2f} et plafond {plafond:.2f}, à mettre en hors_campagne")
        elif p["enchere_depart"] > plafond + 1e-9:
            f.append(f"{h} : enchère de départ {p['enchere_depart']} au-dessus du plafond {plafond:.2f}")
    for g in d["search"]["groupes"]:
        connus = [marges[h] for h in g["produits"] if h in marges]
        if not connus:
            f.append(f"groupe {g['collection']!r} : aucun produit connu de shopping.produits")
        else:
            plafond = _floor2(_mediane(connus) * 0.01 / k)
            for m in g["mots"]:
                if abs(plafond - m["plafond"]) > 0.01 + 1e-9:
                    f.append(f"mot {m['texte']!r} : plafond {m['plafond']} recalculé {plafond:.2f}")
                if m["enchere"] > plafond + 1e-9:
                    f.append(f"mot {m['texte']!r} : enchère {m['enchere']} au-dessus du plafond {plafond:.2f}")
        t, de = g["annonce"]["titres"], g["annonce"]["descriptions"]
        if not 10 <= len(t) <= 15 or not 2 <= len(de) <= 4:
            f.append(f"groupe {g['collection']!r} : {len(t)} titres (10 à 15) et {len(de)} descriptions (2 à 4)")
        if any(len(x) > 30 for x in t) or any(len(x) > 90 for x in de):
            f.append(f"groupe {g['collection']!r} : titre de plus de 30 car. ou description de plus de 90")
        nm = lambda x: regles_copy._sans_accent(x).strip()
        if len({nm(x) for x in t}) < len(t) or len({nm(x) for x in de}) < len(de):
            f.append(f"groupe {g['collection']!r} : titres ou descriptions en double")
        for x in t + de:
            _texte_client(x, f"annonce {g['collection']}", [], f)
            plat = regles_copy._sans_accent(x)
            for mot in MOTS_INTERDITS_ANNONCE:
                if mot in plat:
                    f.append(f"annonce {g['collection']} : mot interdit « {mot} » ({x[:40]!r})")
    r, tot = d["repartition"], d["budget_jour_total"]
    if abs(r["shopping"] + r["search"] - tot) > 0.01 + 1e-9:  # euros par jour, pas des pourcentages
        f.append(f"répartition {r['shopping']} + {r['search']} différente du budget_jour_total {tot}")
    if (abs(r["shopping"] - 0.8 * tot) > 0.01 + 1e-9 or abs(r["search"] - 0.2 * tot) > 0.01 + 1e-9) and not (r.get("motif") or "").strip():
        f.append(f"répartition {r['shopping']}/{r['search']} différente de 80/20 sans motif")
    try:
        debut, fin = (datetime.strptime(d["fenetre"][c], "%Y-%m-%d").date() for c in ("debut_prevu", "fin"))
    except ValueError:
        f.append("fenetre : dates AAAA-MM-JJ attendues")
        return
    jours = (fin - debut).days
    if not 7 <= jours <= 21:
        f.append(f"fin à {jours} j de debut_prevu, entre 7 et 21 attendus")
    perte = d["fenetre"]["perte_acceptee"]
    if tot * jours > perte + 1e-9:
        f.append(f"budget {tot} × {jours} j = {tot * jours:.2f} au-dessus de la perte acceptée {perte}")
    departs = [p["enchere_depart"] / 0.01 for p in prod]
    if departs and perte + 1e-9 < sum(departs):
        f.append(f"perte acceptée {perte} sous la somme des enchères de départ ÷ 0,01 ({sum(departs):.2f})")
    if departs and r["shopping"] * 7 + 1e-9 < max(departs):
        f.append(f"budget Shopping {r['shopping']} × 7 sous la plus forte enchère ÷ 0,01 ({max(departs):.2f})")


def _regles_campagne_meta(d: dict, niche_dir, f: list):
    k = 1 if d["tva_recuperable"] else 1.2
    cpa, e = _floor2(d["marge_nette"] / k), 0.01 + 1e-9
    if abs(cpa - d["cpa_cible"]) > e:
        f.append(f"cpa_cible {d['cpa_cible']} recalculé {cpa:.2f}")
    bt = d["budget_test_par_crea"]
    if bt < 2 * cpa - 1e-9 or bt > 3 * cpa + 1e-9:
        f.append(f"budget_test_par_crea {bt} hors [{2 * cpa:.2f} ; {3 * cpa:.2f}] (2 à 3 × cpa {cpa:.2f})")
    cel, tot = d["cellules"], d["budget_jour_total"]
    if abs(sum(c["budget_jour"] for c in cel) - tot) > e:
        f.append(f"somme des budget_jour des cellules différente de budget_jour_total {tot}")
    try:
        debut, fin = (datetime.strptime(d["fenetre"][c], "%Y-%m-%d").date() for c in ("debut_prevu", "fin"))
        jours = (fin - debut).days
    except ValueError:
        f.append("fenetre : dates AAAA-MM-JJ attendues")
        jours = None
    if jours is not None:
        if jours <= 0:
            f.append("fenetre : fin après debut_prevu attendue")
        if tot * jours > d["fenetre"]["perte_acceptee"] + 1e-9:
            f.append(f"budget {tot} × {jours} j = {tot * jours:.2f} au-dessus de la perte acceptée {d['fenetre']['perte_acceptee']}")
        for c in cel:
            if c["budget_jour"] * jours + 1e-9 < bt * len(c["pubs"]):
                f.append(f"cellule {c['nom']!r} : {c['budget_jour']} × {jours} j sous {bt} × {len(c['pubs'])} pubs, "
                         "réduire le nombre de cellules, pas le budget")
    noms = [c["nom"] for c in cel]
    for n in dict.fromkeys(x for x in noms if noms.count(x) > 1):
        f.append(f"cellule {n!r} : nom en double (les ressources sont rangées par nom de cellule)")
    for c in cel:
        for p in c["pubs"]:
            fic, ident = p["fichier"], f"cellule {c['nom']!r} {p['fichier']}"
            if not re.search(r"\.(png|jpe?g)$", fic, re.I):
                f.append(f"{ident} : extension png, jpg ou jpeg exigée (Meta refuse le reste)")
            if ".." in Path(fic).parts or not fic.startswith(("statiques/", "creas-meta/sorties/")):
                f.append(f"{ident} : fichier hors statiques/ ou creas-meta/sorties/")
            elif niche_dir:
                src = Path(niche_dir) / fic
                if not src.is_file():
                    f.append(f"{ident} : fichier absent")
                elif hashlib.sha256(src.read_bytes()).hexdigest() != p["sha256"]:
                    f.append(f"{ident} : sha256 différent du fichier sur le disque")
            if "meta-coffret" in fic and d.get("coffret_reel") is not True:
                f.append(f"{ident} : meta-coffret sans coffret_reel true (coffret réellement expédié)")
            u = p["url"]
            if not u.startswith("/") or u.startswith("//") or re.match(r"[a-z][a-z0-9+.-]*:", u, re.I):
                f.append(f"{ident} : url {u!r} : chemin seulement, le domaine public est ajouté par Cortex")
            for x in (p["texte"], p["titre"]):
                _texte_client(x, ident, [], f)
                plat = regles_copy._sans_accent(x)
                for mot in MOTS_INTERDITS_ANNONCE:
                    if mot in plat:
                        f.append(f"{ident} : mot interdit « {mot} » ({x[:40]!r})")
    v = d["variable_testee"]
    pubs = [p for c in cel for p in c["pubs"]]
    uniq = lambda cles: all(len({p[x] for p in pubs}) == 1 for x in cles)
    if v == "angle":
        if len({c["angle"] for c in cel}) < len(cel):
            f.append("variable_testee angle : angles de cellules en double")
    elif v == "visuel":
        if not uniq(("texte", "titre", "url")) or len({c["angle"] for c in cel}) > 1:
            f.append("plus d'une variable testée : visuel annoncé, mais texte, titre, url ou angle diffèrent")
    elif v == "texte":
        if not uniq(("fichier", "url")) or len({c["angle"] for c in cel}) > 1:
            f.append("plus d'une variable testée : texte annoncé, mais fichier, url ou angle diffèrent")
    else:
        f.append(f"variable_testee {v!r} : angle, visuel ou texte attendu")


def _regles_jour(metier: str, d: dict, handle: str | None, f: list, a: list):
    try:
        datetime.strptime(d["jour"], "%Y-%m-%d")
    except ValueError:
        f.append("jour : date AAAA-MM-JJ attendue")
    if handle and d["jour"] != handle:
        f.append(f"jour {d['jour']!r} différent du jour demandé {handle!r}")
    if metier == "indexation":
        if len(d["urls"]) > 10:
            f.append(f"{len(d['urls'])} URL au lieu de 10 au plus")
        for u in d["urls"]:
            if not u["url"].startswith("https://"):
                f.append(f"url {u['url']!r} : https attendu")
            if u["etat"] == "non_indexable" and not (u["raison"] or "").strip():
                f.append(f"url {u['url']} : non_indexable sans raison")
        return
    vues = {s["surface"] for s in d["surfaces"]}
    for nom, api in ((n, d["merchant_api"].get(n)) for n in SURFACES):
        if api and api["refuses"] > 0 and nom not in vues:
            a.append(f"l'interface et l'API divergent ({nom} : aucune surface lue, {api['refuses']} refusés côté API)")
    for s in d["surfaces"]:
        total = 0
        for m in s["motifs"]:
            if not m["libelle"].strip():
                f.append(f"{s['surface']} : motif sans libellé")
            if m["produits"] < 0:
                f.append(f"{s['surface']} : motif {m['libelle']!r} produits < 0")
            if len(m["exemples"]) > 3:
                f.append(f"{s['surface']} : motif {m['libelle']!r} {len(m['exemples'])} exemples au lieu de 3 au plus")
            if m["aide"] is not None and not m["aide"].startswith("https://"):
                f.append(f"{s['surface']} : motif {m['libelle']!r} aide non https")
            total += max(m["produits"], 0)
        api = d["merchant_api"].get(s["surface"])
        if api and abs(total - api["refuses"]) > 0.1 * max(api["refuses"], 1):
            a.append(f"l'interface et l'API divergent ({s['surface']} : {total} produits en motifs, {api['refuses']} refusés côté API)")


def _texte_client(t: str, ident: str, bannis, f: list):
    if regles_copy.est_code(t):
        f.append(f"{ident} : code dans un texte client ({t[:30]!r})")
    for nom in regles_copy.fautes(t, bannis):
        f.append(f"{ident} : {nom} ({t[:40]!r})")


def _nombres(t: str, autorises: set, ident: str, f: list):
    for n in regles_copy.nombres_avec_unite(t):
        if _norm(n) not in autorises:
            f.append(f"{ident} : nombre {n!r} absent de la fiche fournisseur et de offre.json")


def verifier_donnees(metier: str, d: dict, niche_dir: Path | None = None, aujourdhui: date | None = None, handle: str | None = None) -> tuple[list[str], list[str]]:
    if metier not in TOUS:
        return [f"faute: {metier} : métier inconnu"], []
    if not isinstance(d, dict):
        return [f"faute: {metier} : objet JSON attendu"], []
    brut = []
    if d.get("schema") != 1 and not (metier in JOUR_METIERS and "schema" not in d):
        brut.append("schema : 1 attendu")
    _check(d, SCHEMAS[metier], "", brut)
    if brut:  # sans schéma valide, les règles de cohérence liraient des clés absentes
        return [f"faute: {metier} : {x}" for x in brut], []
    f, a = _regles(metier, d, niche_dir, aujourdhui or date.today(), handle)
    return [f"faute: {metier} : {x}" for x in f], [f"avertissement: {metier} : {x}" for x in a]


def verifier(niche_dir: Path, metier: str, handle: str | None = None) -> tuple[list[str], list[str]]:
    try:
        p = chemin(niche_dir, metier, handle)
    except ValueError as e:
        return [f"faute: {metier} : {e}"], []
    if not p.is_file():
        return [f"faute: {metier} : {p.name} absent"], []
    d = _lire(p)
    if d is None:
        return [f"faute: {metier} : {p.name} illisible (JSON invalide)"], []
    return verifier_donnees(metier, d, Path(niche_dir), handle=handle)


def ecrire_verif(niche_dir: Path, metier: str, handle: str | None, fautes: list, avert: list) -> None:
    """Trace lue par Cortex : verif-<metier>[-<handle>].json = {metier, cible?, hash du livrable, fautes, avertissements, le}.
    Un livrable modifie apres coup change de hash : la trace est alors perimee."""
    src = chemin(niche_dir, metier, handle)
    if not src.is_file():
        return
    nu = lambda L: [x.split(" : ", 1)[-1] for x in L]
    d = {"metier": metier, "hash": hashlib.sha256(src.read_bytes()).hexdigest(), "fautes": nu(fautes),
         "avertissements": nu(avert), "le": datetime.now().isoformat(timespec="seconds")}
    cible = metier == "images" or metier in JOUR_METIERS
    if cible:
        d["cible"] = handle
    nom = f"verif-{metier}-{handle}.json" if cible else f"verif-{metier}.json"
    (Path(niche_dir) / nom).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("metier", choices=TOUS)
    ap.add_argument("niche", type=Path)
    ap.add_argument("--handle")
    a = ap.parse_args(argv)
    f, av = verifier(a.niche, a.metier, a.handle)
    ecrire_verif(a.niche, a.metier, a.handle, f, av)
    if f or av:
        print("\n".join(f + av))
    return 1 if f else 0


if __name__ == "__main__":
    sys.exit(main())
