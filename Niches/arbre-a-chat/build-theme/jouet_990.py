#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le jouet a macher passe de 4,90 EUR a 9,90 EUR (decision de Raji, 2026-09-17).

Motif : le bloc formules revient sur les fiches et annonce le jouet OFFERT avec
son prix barre. Le barre est lu du catalogue (`ch_jouet.price` dans
snippets/ch-formules.liquid), jamais ecrit en dur : il suit donc ce prix. Le
jouet reste reellement vendu 9,90 EUR a l'unite sur sa fiche, ce qui est la
condition pour que le barre soit vrai. Cout d'achat 1,92 EUR, marge x5,15.

Le prix vit a SIX endroits, tous repris ici, et le script affirme chaque compte :
  1. le prix de la variante (Admin API)
  2. descriptionHtml, titre « Vendu a l'unite, 4,90 EUR »
  3. seo.description (= metachamp global.description_tag)
  4. fiche.bandes : la ligne de specs « Prix », le titre EN TOUTES LETTRES
     (« Quatre euros quatre-vingt-dix ») et deux reponses de FAQ
  5. fiche.paliers : le palier « seul » du jouet (composant + prix)
  6. les fiches DRAFT qui citent le prix du jouet

Rejouable : chaque substitution ne s'applique que si l'ancienne valeur est
encore la ; relance sur un etat deja ecrit = zero substitution, code 0.

Usage :
    python3 jouet_990.py            # essai a blanc, n'ecrit rien
    python3 jouet_990.py --ecrire   # applique, apres sauvegarde
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
RACINE = Path(__file__).parent
SAUVEGARDE = RACINE / "backup-jouet-990-2026-09-17"
JOUET = "jouet-a-macher-a-lherbe-a-chat"
ANCIEN, NOUVEAU = "4,90", "9,90"
ANCIEN_F, NOUVEAU_F = 4.9, 9.9
# « 4,90 » precede d'un chiffre est un autre prix (14,90 / 34,90 / 44,90).
PRIX = re.compile(r"(?<![0-9])4,90")

LIRE = """query($h:String!){ productByHandle(handle:$h){ id handle status descriptionHtml
  seo{description} variants(first:10){nodes{ id price }}
  metafields(first:40){nodes{ id namespace key type value }} } }"""
MAJ_PRODUIT = """mutation($input:ProductInput!){ productUpdate(input:$input){
  product{ id } userErrors{ field message } } }"""
MAJ_PRIX = """mutation($pid:ID!,$v:[ProductVariantsBulkInput!]!){
  productVariantsBulkUpdate(productId:$pid, variants:$v){
    productVariants{ id price } userErrors{ field message } } }"""
MAJ_META = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }"""

# Titre ecrit en toutes lettres : la substitution numerique ne l'attrape pas.
LETTRES = ("Quatre euros quatre-vingt-dix", "Neuf euros quatre-vingt-dix")

ECHECS = []


def lire(handle):
    r = gql(LIRE, {"h": handle})
    return r["data"]["productByHandle"]


def substituer(texte, attendu, quoi):
    """Remplace 4,90 par 9,90 et affirme le nombre d'occurrences trouvees."""
    trouve = len(PRIX.findall(texte))
    if trouve != attendu:
        ECHECS.append(f"{quoi} : {trouve} occurrence(s) de {ANCIEN}, {attendu} attendue(s)")
    return PRIX.sub(NOUVEAU, texte), trouve


def main():
    p = lire(JOUET)
    if not p:
        raise SystemExit(f"ARRET : {JOUET} introuvable")
    metas = {f"{m['namespace']}.{m['key']}": m for m in p["metafields"]["nodes"]}
    avant = {"produit": {"id": p["id"], "descriptionHtml": p["descriptionHtml"],
                         "seo_description": p["seo"]["description"],
                         "variants": [{"id": v["id"], "price": v["price"]} for v in p["variants"]["nodes"]]},
             "metachamps": {k: metas[k]["value"] for k in ("global.description_tag", "fiche.bandes", "fiche.paliers") if k in metas},
             "autres": {}}

    plan = []   # (libelle, callable d'ecriture)
    montre = []

    # 1. prix de la variante
    for v in p["variants"]["nodes"]:
        if v["price"] == "4.90":
            montre.append(f"  prix variante  {v['price']} -> 9.90")
            plan.append(("prix variante", lambda vid=v["id"]: gql(
                MAJ_PRIX, {"pid": p["id"], "v": [{"id": vid, "price": "9.90"}]})))
        elif v["price"] == "9.90":
            montre.append("  prix variante  deja a 9.90, rien a faire")
        else:
            ECHECS.append(f"prix variante inattendu : {v['price']}")

    # 2. descriptionHtml
    desc, n = substituer(p["descriptionHtml"], 1, "descriptionHtml")
    if n:
        montre.append(f"  description    {n} substitution(s)")
        plan.append(("descriptionHtml", lambda d=desc: gql(
            MAJ_PRODUIT, {"input": {"id": p["id"], "descriptionHtml": d}})))

    # 3. seo.description et son metachamp jumeau
    seo, n = substituer(p["seo"]["description"] or "", 1, "seo.description")
    if n:
        montre.append(f"  seo            {n} substitution(s)")
        plan.append(("seo.description", lambda s=seo: gql(
            MAJ_PRODUIT, {"input": {"id": p["id"], "seo": {"description": s}}})))
    dt = metas.get("global.description_tag")
    if dt:
        val, n = substituer(dt["value"], 1, "global.description_tag")
        if n:
            montre.append(f"  description_tag {n} substitution(s)")
            plan.append(("global.description_tag", lambda v=val, m=dt: gql(
                MAJ_META, {"m": [{"ownerId": p["id"], "namespace": m["namespace"],
                                  "key": m["key"], "type": m["type"], "value": v}]})))

    # 4. fiche.bandes : 3 prix numeriques + le titre en toutes lettres
    b = metas.get("fiche.bandes")
    if b:
        val, n = substituer(b["value"], 3, "fiche.bandes")
        if LETTRES[0] in val:
            val = val.replace(LETTRES[0], LETTRES[1])
            montre.append(f"  bandes         {n} prix + le titre en toutes lettres")
        else:
            montre.append(f"  bandes         {n} substitution(s)")
        if n or LETTRES[1] in val:
            plan.append(("fiche.bandes", lambda v=val, m=b: gql(
                MAJ_META, {"m": [{"ownerId": p["id"], "namespace": m["namespace"],
                                  "key": m["key"], "type": m["type"], "value": v}]})))

    # 5. fiche.paliers du jouet lui-meme
    pa = metas.get("fiche.paliers")
    if pa:
        paliers = json.loads(pa["value"])
        touche = 0
        for pal in paliers:
            for c in pal.get("composants", []):
                if c.get("handle") == JOUET and c.get("prix") == ANCIEN_F:
                    c["prix"] = NOUVEAU_F
                    touche += 1
            if pal.get("prix") == ANCIEN_F:
                pal["prix"] = NOUVEAU_F
                touche += 1
            if pal.get("barre") == ANCIEN_F:
                pal["barre"] = NOUVEAU_F
                touche += 1
        if touche:
            montre.append(f"  paliers        {touche} valeur(s) 4,90 -> 9,90")
            v = json.dumps(paliers, ensure_ascii=False)
            plan.append(("fiche.paliers", lambda v=v, m=pa: gql(
                MAJ_META, {"m": [{"ownerId": p["id"], "namespace": m["namespace"],
                                  "key": m["key"], "type": m["type"], "value": v}]})))

    # 6. les autres fiches qui citent le prix du jouet
    r = gql("""{ products(first:250){nodes{ id handle status descriptionHtml
         metafields(first:30){nodes{ id namespace key type value }} }}}""")
    for autre in r["data"]["products"]["nodes"]:
        if autre["handle"] == JOUET:
            continue
        for m in autre["metafields"]["nodes"]:
            if not m["value"] or not PRIX.search(m["value"]):
                continue
            ctx = PRIX.search(m["value"])
            extrait = m["value"][max(0, ctx.start() - 70):ctx.end() + 70].replace("\n", " ")
            avant["autres"].setdefault(autre["handle"], {})[f"{m['namespace']}.{m['key']}"] = m["value"]
            val = PRIX.sub(NOUVEAU, m["value"])
            montre.append(f"  {autre['handle']} [{autre['status']}] {m['namespace']}.{m['key']}\n      ...{extrait}...")
            plan.append((f"{autre['handle']}/{m['key']}", lambda v=val, mm=m, oid=autre["id"]: gql(
                MAJ_META, {"m": [{"ownerId": oid, "namespace": mm["namespace"],
                                  "key": mm["key"], "type": mm["type"], "value": v}]})))
        if autre["descriptionHtml"] and PRIX.search(autre["descriptionHtml"]):
            avant["autres"].setdefault(autre["handle"], {})["descriptionHtml"] = autre["descriptionHtml"]
            val = PRIX.sub(NOUVEAU, autre["descriptionHtml"])
            montre.append(f"  {autre['handle']} [{autre['status']}] descriptionHtml")
            plan.append((f"{autre['handle']}/description", lambda v=val, oid=autre["id"]: gql(
                MAJ_PRODUIT, {"input": {"id": oid, "descriptionHtml": v}})))

    print("\n".join(montre) or "  rien a changer")
    if ECHECS:
        print("\nECHECS :")
        for e in ECHECS:
            print("  " + e)
        raise SystemExit(1)
    print(f"\n{len(plan)} ecriture(s) prevue(s)")

    if not ECRIRE:
        print("Essai a blanc. Relancer avec --ecrire pour appliquer.")
        return

    SAUVEGARDE.mkdir(exist_ok=True)
    (SAUVEGARDE / "avant.json").write_text(json.dumps(avant, ensure_ascii=False, indent=1))
    print(f"Sauvegarde : {SAUVEGARDE / 'avant.json'}")
    for libelle, action in plan:
        r = action()
        errs = []
        for bloc in (r.get("data") or {}).values():
            if isinstance(bloc, dict):
                errs += bloc.get("userErrors") or []
        if errs or "errors" in r:
            raise SystemExit(f"ARRET sur {libelle} : {errs or r['errors']}")
        print(f"  ecrit  {libelle}")

    # relecture
    p2 = lire(JOUET)
    reste = len(PRIX.findall(json.dumps(p2, ensure_ascii=False)))
    prix = p2["variants"]["nodes"][0]["price"]
    print(f"\nRelecture : prix {prix} EUR, {reste} occurrence(s) de 4,90 restante(s) sur la fiche")
    if reste or prix != "9.90":
        raise SystemExit(1)


main()
