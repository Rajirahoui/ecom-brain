#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le jouet a macher promettait « offert avec toute formule complete » dans quatre
champs. Aucune remise ne le donne depuis le 14/09 midi (gmc_promesses.py, lot 1)
et le theme GMC minimal n'a plus de formules : la promesse est fausse partout.
Decision de Raji du 14/09 au soir : reecrire les quatre champs, le jouet reste
vendu a l'unite a son prix.
  1. descriptionHtml : le bloc « Offert avec toute formule complete » devient
     « Vendu a l'unite, 4,90 EUR » ; le second bloc « Offert avec une formule,
     facture seul » disparait (il redisait la meme chose).
  2. seo.description (= metachamp global.description_tag).
  3. fiche.benefices : la troisieme ligne.
  4. fiche.bandes : la ligne de specs « Offert » et les deux paragraphes de la
     bande « Le prix ». L'image et son alt ne bougent pas (sujet ouvert du tri).
Chaque substitution affirme son compte ; l'etat d'avant est sauvegarde dans
backup-gmc-2026-09-14/jouet-avant.json ; apres ecriture, relecture et controle
qu'aucun « offert » hors nom de fichier ne subsiste.
Usage :
    python3 gmc_jouet.py            # dry-run
    python3 gmc_jouet.py --ecrire   # applique
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

HANDLE = "jouet-a-macher-a-lherbe-a-chat"
SAUVEGARDE = Path(__file__).parent / "backup-gmc-2026-09-14" / "jouet-avant.json"
OFFERT = re.compile(r"(?i)(?<![-/])offert(?!e)")

LIRE = """query($h: String!) { productByHandle(handle: $h) { id descriptionHtml seo { description }
  metafields(first: 40) { nodes { id namespace key type value } } } }"""
MAJ_PRODUIT = """mutation($input: ProductInput!) { productUpdate(input: $input) {
  product { id } userErrors { field message } } }"""
MAJ_META = """mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) {
  metafields { key } userErrors { field message } } }"""

H3_1 = "<h3>Offert avec toute formule complète</h3>"
P_1 = ("<p>Ce jouet vous est offert dès que vous choisissez une formule complète. "
       "Son prix seul est son vrai prix : commandé seul, il vous est facturé.</p>")
H3_1_APRES = "<h3>Vendu à l'unité, 4,90 €</h3>"
P_1_APRES = ("<p>Il s'ajoute à n'importe quelle commande, seul ou avec un arbre. "
             "Le prix affiché est le prix payé.</p>")
BLOC_2 = re.compile(r"\s*<h3>Offert avec une formule, facturé seul</h3>\s*<p>[^<]*</p>")

SEO_AVANT = "Offert dès que vous choisissez une formule complète."
SEO_APRES = "4,90 €, à ajouter à n'importe quelle commande."

BENEF_AVANT = "Offert avec toute formule complète"
BENEF_APRES = "S'ajoute à n'importe quelle commande"

SPEC_AVANT = ["Offert", "avec toute formule complète"]
SPEC_APRES = ["Prix", "4,90 €, à l'unité"]
PARAS_APRES = [
    "Il coûte 4,90 € et s'ajoute à n'importe quelle commande, seul ou avec un arbre. "
    "Posé sur un plateau neuf, un objet à lui est ce qui fait monter le chat la première fois.",
    "Le prix affiché est le prix payé, sans condition.",
]


def remplacer(texte, avant, apres, attendu=1):
    n = texte.count(avant)
    if n != attendu:
        raise ValueError(f"{avant[:50]!r} : {n} occurrence(s), {attendu} attendue(s)")
    return texte.replace(avant, apres)


def description_apres(html):
    html = remplacer(html, H3_1, H3_1_APRES)
    html = remplacer(html, P_1, P_1_APRES)
    n = len(BLOC_2.findall(html))
    if n != 1:
        raise ValueError(f"bloc 2 : {n} occurrence(s), 1 attendue")
    return BLOC_2.sub("", html)


def bandes_apres(valeur):
    bandes = json.loads(valeur)
    specs_touchees, paras_touches = 0, 0
    for b in bandes:
        for s in b.get("specs", []):
            if s == SPEC_AVANT:
                s[:] = SPEC_APRES
                specs_touchees += 1
        if b.get("kicker") == "Le prix":
            if not any(OFFERT.search(p) for p in b["paras"]):
                raise ValueError("bande Le prix sans promesse : forme inattendue")
            b["paras"] = list(PARAS_APRES)
            paras_touches += 1
    if (specs_touchees, paras_touches) != (1, 1):
        raise ValueError(f"bandes : {specs_touchees} spec(s), {paras_touches} bande(s) Le prix, 1 et 1 attendus")
    return json.dumps(bandes, ensure_ascii=False)


def reste_offert(*textes):
    return [m.group(0) for t in textes for m in OFFERT.finditer(t)]


def main(argv):
    ecrire = "--ecrire" in argv
    p = gql(LIRE, {"h": HANDLE})["data"]["productByHandle"]
    metas = {f"{m['namespace']}.{m['key']}": m for m in p["metafields"]["nodes"]}
    benef, bandes = metas["fiche.benefices"], metas["fiche.bandes"]

    apres = {
        "descriptionHtml": description_apres(p["descriptionHtml"]),
        "seo": remplacer(p["seo"]["description"], SEO_AVANT, SEO_APRES),
        "benefices": remplacer(benef["value"], BENEF_AVANT, BENEF_APRES),
        "bandes": bandes_apres(bandes["value"]),
    }
    restes = reste_offert(*apres.values())
    if restes:
        raise SystemExit(f"ARRET : encore une promesse apres reecriture : {restes}")
    for k, v in apres.items():
        print(f"  {k:16} {len(v):>6} caracteres apres")
    if not ecrire:
        print("\ndry-run : rien ecrit. Relancer avec --ecrire.")
        return 0

    SAUVEGARDE.parent.mkdir(exist_ok=True)
    SAUVEGARDE.write_text(json.dumps({
        "id": p["id"], "descriptionHtml": p["descriptionHtml"], "seo": p["seo"],
        "fiche.benefices": benef, "fiche.bandes": bandes,
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\netat d'avant sauvegarde dans {SAUVEGARDE.name}")

    r = gql(MAJ_PRODUIT, {"input": {"id": p["id"], "descriptionHtml": apres["descriptionHtml"],
                                    "seo": {"description": apres["seo"]}}})
    d = r["data"]["productUpdate"]
    if d["userErrors"]:
        print("ERREURS productUpdate :", d["userErrors"])
        return 1
    r = gql(MAJ_META, {"m": [
        {"ownerId": p["id"], "namespace": "fiche", "key": "benefices", "type": benef["type"], "value": apres["benefices"]},
        {"ownerId": p["id"], "namespace": "fiche", "key": "bandes", "type": bandes["type"], "value": apres["bandes"]},
    ]})
    d = r["data"]["metafieldsSet"]
    if d["userErrors"]:
        print("ERREURS metafieldsSet :", d["userErrors"])
        return 1

    relu = gql(LIRE, {"h": HANDLE})["data"]["productByHandle"]
    rmetas = {f"{m['namespace']}.{m['key']}": m["value"] for m in relu["metafields"]["nodes"]}
    ecarts = []
    if relu["descriptionHtml"] != apres["descriptionHtml"]:
        ecarts.append("descriptionHtml")
    if relu["seo"]["description"] != apres["seo"]:
        ecarts.append("seo.description")
    if rmetas.get("global.description_tag") != apres["seo"]:
        ecarts.append("global.description_tag")
    if rmetas.get("fiche.benefices") != apres["benefices"]:
        ecarts.append("fiche.benefices")
    if json.loads(rmetas.get("fiche.bandes", "null")) != json.loads(apres["bandes"]):
        ecarts.append("fiche.bandes")
    if ecarts:
        print("ARRET : relecture differente pour", ecarts)
        return 1
    restes = reste_offert(relu["descriptionHtml"], relu["seo"]["description"],
                          *[m["value"] for m in relu["metafields"]["nodes"] if m["key"] != "paliers"])
    print("relecture : 4 champs identiques a l'attendu, promesses restantes :", restes or "aucune")
    return 1 if restes else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
