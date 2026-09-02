#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Porte les bandes des maquettes vers le metachamp `fiche.bandes` des produits.

Aucune image n'est televersee : chaque bande ne garde que l'INDICE du media
deja en ligne. L'appariement se fait par le texte alternatif, qui a ete recopie
tel quel du site dans les maquettes. Un alt qui ne retrouve pas son media est
signale et bloque l'ecriture, plutot que de poser une image au hasard.

Usage :
    python3 porter_bandes.py --definition   cree la definition fiche.bandes
    python3 porter_bandes.py --verifier     apparie et affiche, n'ecrit rien
    python3 porter_bandes.py --ecrire       ecrit les metachamps
    python3 porter_bandes.py --handles=a1,g3 --ecrire   ne touche que ces fiches

Sans --handles, une ecriture reecrit les 20 fiches. Le plan appelle ce
script apres chacune des quatre vagues : sans filtre, chaque vague
emporte silencieusement toute edition de specs_maquettes ou de
nettoyer_copy faite entre-temps par une autre session. Une vague ne doit
ecrire que les fiches qu'elle vient de pourvoir.
"""
import json
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from specs_maquettes import SPECS  # noqa: E402
from nettoyer_copy import nettoyer, nettoyer_spec  # noqa: E402
from images_sections import BANDES, fichier_de  # noqa: E402
SPECS = {k: nettoyer_spec(dict(v)) for k, v in SPECS.items()}

RACINE = Path(__file__).parent
URLS = RACINE / "images_urls.json"


def urls_en_ligne():
    """Fichier -> URL CDN, pour les images deja televersees. Vide si le fichier manque."""
    if not URLS.exists():
        return {}
    return json.loads(URLS.read_text(encoding="utf-8"))

# cle de maquette -> handle du produit
HANDLES = {
    "a2": "arbre-a-chat-170-cm-multi-niveaux",
    "a1": "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac",
    "a3": "arbre-a-chat-du-sol-au-plafond-5-niveaux",
    "a4": "arbre-a-chat-compact-2-configurations",
    "a5": "arbre-a-chat-multi-niveaux-double-niche",
    "a6": "arbre-a-chat-nid-ferme-entree-de-gamme",
    "m3": "hamac-mural",
    "m1": "parcours-mural-3-elements",
    "m2": "parcours-mural-5-elements",
    "g3": "griffoir-mural-sisal-forme-feuille",
    "g4": "griffoir-mural-sisal-forme-souris",
    "g1": "griffoir-vertical-42-cm-base-stable",
    "g5": "planche-murale-sisal-lot-de-2",
    "bs": "bundle-salon",
    "bd": "bundle-durabilite",
    "bc": "composition-feuille-souris",
    "bm": "mur-complet-parcours-hamac",
    "b1": "herbe-a-chat-sechee",
    "j1": "jouet-a-macher-a-lherbe-a-chat",
    "p1": "poteau-sisal-de-rechange",
}

# La signature de marque est une bande de SITE, pas de maquette : elle ne parle
# pas du produit mais de la maison. Une par famille, et celle des arbres a ete
# reecrite : elle disait « Du bois, pas du carton » sur six arbres en panneau.
SIGNATURES = {
    "arbres": ("Ce qui est écrit est ce qui est constaté.",
               "Votre chat passe sa vie entière dans votre salon, et vous méritez de savoir ce que "
               "vous lui achetez. Chaque chiffre de cette page vient du fabricant ou de nos mesures. "
               "Sa source est dite en clair, ou le chiffre n'est pas affiché."),
    "muraux": ("Au mur, ça reste un meuble.",
               "Un parcours ou un couchage mural porte un animal vivant en hauteur : ça se construit "
               "comme un meuble, pas comme une étagère. Et chaque chiffre affiché ici aura été "
               "mesuré, ou il ne sera pas affiché."),
    "griffoirs": ("Un objet, pas un accessoire.",
                  "Le marché vend du griffoir en carton qui se jette et se rachète. Nous vendons des "
                  "objets en matières réelles, du sisal naturel, des formes qu'on accepte de montrer "
                  "dans un salon. Et chaque donnée vient de la fiche fabricant ou de nos relevés."),
    "pieces": ("Le sisal s'use, l'arbre reste.",
               "Un arbre qu'on jette quand le sisal est mangé est un meuble jetable. Les pièces "
               "d'usure vendues à l'unité, c'est la différence entre un achat et un abonnement "
               "déguisé."),
    "accessoires": ("Le détail qui fait adopter le reste.",
                    "Un arbre ou un griffoir s'adopte dans les premiers jours. Ces petits compléments "
                    "servent à ça : guider le chat vers l'objet, et l'y ramener quand une pièce est "
                    "remplacée."),
}

FAMILLE = {"arbres-a-chat": "arbres", "arbres-muraux": "muraux", "griffoirs": "griffoirs",
           "pieces-de-rechange": "pieces", "accessoires": "accessoires"}


def cles_demandees(argv):
    """Les cles de maquette visees par --handles=..., None si le filtre est absent.

    Accepte indifferemment une cle de maquette (`a1`) ou le handle du
    produit (`arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac`) : les
    deux nomment la meme fiche, et le plan comme la revue emploient l'un
    pour l'autre. Un nom inconnu leve, plutot que d'ecrire moins de fiches
    que demande sans le dire.
    """
    valeurs = None
    for a in argv:
        if a.startswith("--handles="):
            valeurs = a.split("=", 1)[1]
    if valeurs is None:
        return None
    par_handle = {h: k for k, h in HANDLES.items()}
    cles = set()
    for brut in valeurs.split(","):
        nom = brut.strip()
        if not nom:
            continue
        if nom in HANDLES:
            cles.add(nom)
        elif nom in par_handle:
            cles.add(par_handle[nom])
        else:
            raise SystemExit(f"--handles : {nom} n'est ni une cle de maquette ni un handle connu")
    if not cles:
        raise SystemExit("--handles : aucune fiche nommee")
    return cles


def cle(s):
    """Alt normalise : sans accent, sans casse, sans ponctuation ni espaces doubles."""
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())


def produits():
    q = """{ products(first:50, sortKey:TITLE){ nodes{ id handle
      collections(first:5){nodes{handle}}
      media(first:30){nodes{ ... on MediaImage { alt } }} } } }"""
    out = {}
    for p in gql(q)["data"]["products"]["nodes"]:
        alts = [(m["alt"] or "") for m in p["media"]["nodes"] if m is not None]
        fam = "accessoires"
        for c in p["collections"]["nodes"]:
            if c["handle"] in FAMILLE:
                fam = FAMILLE[c["handle"]]
        out[p["handle"]] = {"id": p["id"], "alts": alts, "famille": fam}
    return out


def construire(prods, cles=None):
    """Rend {handle: (json des bandes, [ratés])}.

    `cles` restreint le travail aux maquettes nommees : ce qui n'est pas
    construit n'est pas ecrit, et une vague ne reecrit donc que ses propres
    fiches.
    """
    res = {}
    for k, spec in SPECS.items():
        if cles is not None and k not in cles:
            continue
        h = HANDLES[k]
        p = prods[h]
        index = {}
        for i, a in enumerate(p["alts"]):
            index.setdefault(cle(a), i)
        bandes, rates = [], []
        dispo = urls_en_ligne()

        for b in spec["bandes"]:
            d = {"type": b["type"], "kicker": b["kicker"], "titre": b["titre"]}
            if b["type"] == "colonnes":
                d["chapo"] = b["chapo"]
                d["colonnes"] = [list(c) for c in b["colonnes"]]
            elif b["type"] == "texte_image":
                d["chapo"] = b["chapo"]
                d["specs"] = [list(s) for s in b["specs"]]
            elif b["type"] == "image_texte":
                d["paras"] = list(b["paras"])
                if b.get("note"):
                    d["note"] = b["note"]
            elif b["type"] == "faq":
                d["questions"] = [list(q) for q in b["questions"]]

            if b["type"] != "faq":
                i = index.get(cle(b["alt"]))
                if i is None:
                    rates.append((b["type"], b["alt"]))
                else:
                    d["image"] = i
                pos = len(bandes)
                fichier = fichier_de(k, pos) if (k, pos) in BANDES else None
                if fichier and fichier in dispo:
                    d["src"] = dispo[fichier]
                    d["alt"] = BANDES[(k, pos)][2]
            bandes.append(d)

        titre, texte = SIGNATURES[p["famille"]]
        bandes.append({"type": "signature", "titre": titre, "texte": texte})
        res[h] = (bandes, rates)
    return res


def definition():
    m = """mutation($d: MetafieldDefinitionInput!) {
      metafieldDefinitionCreate(definition: $d) {
        createdDefinition { id key } userErrors { field message code } } }"""
    d = {"name": "Bandes de fiche", "namespace": "fiche", "key": "bandes",
         "description": "Les bandes de la fiche, portees depuis la maquette validee. JSON, un objet "
                        "par bande. Le champ image est l'indice d'un media du produit.",
         "type": "json", "ownerType": "PRODUCT"}
    print(json.dumps(gql(m, {"d": d})["data"]["metafieldDefinitionCreate"], ensure_ascii=False))


def main():
    cles = cles_demandees(sys.argv[1:])
    prods = produits()
    res = construire(prods, cles)
    if cles is not None:
        print(f"filtre --handles : {len(cles)} fiche(s) sur {len(SPECS)} ({', '.join(sorted(cles))})")
    total_rates = 0
    for h, (bandes, rates) in sorted(res.items()):
        n_img = sum(1 for b in bandes if "image" in b)
        etat = "ok" if not rates else f"{len(rates)} IMAGE(S) NON APPARIEE(S)"
        print(f'{h:44} {len(bandes)} bandes, {n_img} images   {etat}')
        for t, a in rates:
            print(f'      [{t}] alt introuvable : {a}')
        total_rates += len(rates)

    # Sous filtre, tout le reste du catalogue serait signale comme sans bandes :
    # ce n'est pas un manque, c'est le filtre qui l'a ecarte.
    sans = [] if cles is not None else [
        h for h, v in prods.items()
        if h not in res and v["famille"] != "aucune" and h != "le-massif"]
    if sans:
        print("\nFICHES SANS BANDES, le socle ne rendra rien dessus :")
        for h in sorted(sans):
            print("   " + h)

    if total_rates:
        print(f"\n{total_rates} appariements manques : rien n'est ecrit.")
        return 1
    if "--ecrire" not in sys.argv:
        print("\nTout est apparie. Relancer avec --ecrire pour poser les metachamps.")
        return 0

    champs = [{"ownerId": prods[h]["id"], "namespace": "fiche", "key": "bandes",
               "type": "json", "value": json.dumps(b, ensure_ascii=False)}
              for h, (b, _) in res.items()]
    m = """mutation($mf:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$mf){
      metafields{key} userErrors{field message code} } }"""
    for i in range(0, len(champs), 25):
        r = gql(m, {"mf": champs[i:i + 25]})["data"]["metafieldsSet"]
        print(f'  lot {i//25+1} : {len(r["metafields"])} ecrits, erreurs {r["userErrors"]}')
    return 0


if __name__ == "__main__":
    if "--definition" in sys.argv:
        definition()
    else:
        sys.exit(main())
