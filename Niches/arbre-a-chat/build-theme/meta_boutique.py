#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La meta-description du site cesse de dependre de la description de boutique.

La description de boutique (Boutique en ligne, Preferences) n'est modifiable
par AUCUNE mutation de l'Admin API : verifie le 17/09 sur la liste complete des
mutations, il n'existe que shopLocale*, shopPolicyUpdate et shopResourceFeedback.
Elle portait encore « Des arbres à chat en bois et sisal naturel », le
positionnement retire ce jour la, et « Cotes du fabricant publiees », que
l'audit du 15/09 avait deja demande de remplacer.

Elle n'est pourtant qu'un REPLI dans le theme : `snippets/meta-tags.liquid`
compose `page_description | default: shop.description | default: shop.name`.
Il suffit donc de glisser un metachamp de boutique devant elle. Le site sert
alors le bon texte, sur la meta-description, l'og:description et la carte
Twitter, sans que personne ait a toucher a l'admin.

Reste vrai malgre tout : le champ de l'admin garde l'ancien texte, et c'est lui
que Shopify montre dans ses propres apercus. A corriger a la main un jour, sans
urgence.

Usage : python3 meta_boutique.py --theme <id>            essai a blanc
        python3 meta_boutique.py --theme <id> --ecrire   applique
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

LIVE_INTERDIT = "200172011903"
FICHIER = "snippets/meta-tags.liquid"

TEXTE = ("Des arbres à chat, griffoirs, parcours muraux et pièces de rechange, "
         "pensés pour rester dans le salon. Chaque cote affichée porte sa source.")

AVANT = "  assign og_description = page_description | default: shop.description | default: shop.name"
APRES = """  comment
    La description de boutique n'est modifiable par aucune mutation de l'Admin
    API, et elle porte un positionnement retire du site le 17/09. Un metachamp
    de boutique la remplace : build-theme/meta_boutique.py.

    Le test n'est pas « la page a-t-elle une description », mais « cette
    description est-elle celle de la boutique ». Sur l'accueil, Shopify recopie
    la description de boutique dans page_description : un simple `default:`
    ne gagne donc jamais. On compare, et on ne remplace que le repli.
  endcomment
  assign ch_meta = shop.metafields.fiche.meta_defaut.value | strip
  assign ch_page = page_description | strip
  assign ch_boutique = shop.description | strip
  if ch_meta != blank and ch_page == ch_boutique
    assign og_description = ch_meta
  else
    assign og_description = page_description | default: ch_meta | default: shop.description | default: shop.name
  endif"""

LIRE = """query($id:ID!,$n:[String!]){ theme(id:$id){ name
  files(first:5, filenames:$n){ nodes{ filename
    body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
UPSERT = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
  themeFilesUpsert(themeId:$id, files:$f){ upsertedThemeFiles{ filename }
    userErrors{ filename message } } }"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme", required=True)
    ap.add_argument("--ecrire", action="store_true")
    a = ap.parse_args()
    if a.theme == LIVE_INTERDIT and a.ecrire:
        raise SystemExit("ARRET : ce script n'ecrit pas sur le theme en ligne.")

    print(f"texte pose ({len(TEXTE)} caracteres) :\n  {TEXTE}\n")
    gid = f"gid://shopify/OnlineStoreTheme/{a.theme}"
    t = gql(LIRE, {"id": gid, "n": [FICHIER]})["data"]["theme"]
    src = t["files"]["nodes"][0]["body"]["content"]
    deja = "fiche.meta_defaut" in src
    n = src.count(AVANT)
    print(f"Theme {a.theme} « {t['name']} » : {'deja pose' if deja else f'{n} ancre(s)'}")
    if not deja and n != 1:
        raise SystemExit(f"ARRET : {n} ancre(s), 1 attendue")
    if not a.ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return 0

    shop = gql("{ shop { id description } }")["data"]["shop"]
    r = gql("""mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
      metafields{ key } userErrors{ message } } }""",
            {"m": [{"ownerId": shop["id"], "namespace": "fiche", "key": "meta_defaut",
                    "type": "single_line_text_field", "value": TEXTE}]})
    err = r["data"]["metafieldsSet"]["userErrors"]
    if err:
        raise SystemExit(f"ARRET : {err}")
    print("Metachamp de boutique ecrit.")

    if not deja:
        r = gql(UPSERT, {"id": gid, "f": [{"filename": FICHIER,
                                           "body": {"type": "TEXT", "value": src.replace(AVANT, APRES)}}]})
        err = r["data"]["themeFilesUpsert"]["userErrors"]
        if err:
            raise SystemExit(f"ARRET : {err}")
        print("Theme pousse :", FICHIER)

    relu = gql("""{ shop { metafield(namespace:"fiche", key:"meta_defaut"){ value } } }""")
    v = (relu["data"]["shop"]["metafield"] or {}).get("value")
    print("Relecture :", "conforme" if v == TEXTE else f"ECHEC {v!r}")
    print(f"\nLe champ de l'admin garde son ancien texte, sans effet sur les pages :\n  {shop['description'].strip()}")
    return 0 if v == TEXTE else 1


sys.exit(main())
