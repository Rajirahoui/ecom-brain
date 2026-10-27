"""Definitions de metachamps Calinuage (espace cal), posees par l'Admin API.

Usage : python3 donnees/metachamps.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"

PRODUIT = [
    ("trait", "Trait de caractère", "single_line_text_field"),
    ("certificat_reference", "Référence du certificat CE et EN 71", "single_line_text_field"),
    ("matiere", "Matière", "single_line_text_field"),
    ("dimensions", "Dimensions", "single_line_text_field"),
    ("entretien", "Entretien", "single_line_text_field"),
    ("fabricant", "Fabricant et responsable dans l'UE", "single_line_text_field"),
    ("reference_modele", "Référence du modèle", "single_line_text_field"),
    ("animal", "Animal", "single_line_text_field"),
    ("format", "Format", "single_line_text_field"),
    ("tous_ages", "Testé pour tous les âges", "boolean"),
    ("accroche", "Accroche sous le prix", "single_line_text_field"),
    ("benefices", "Bénéfices (3 puces)", "list.single_line_text_field"),
    ("pourquoi", "Pourquoi il va l'adorer (titre, texte)", "json"),
    ("avertissement", "Avertissement légal du fabricant", "single_line_text_field"),
    ("pastille", "Libellé de la pastille (couleur ou animal)", "single_line_text_field"),
    ("fratrie_titre", "Titre des pastilles (Coloris, Animal...)", "single_line_text_field"),
    ("fratrie", "Fiches de la même famille", "list.product_reference"),
    ("collection", "Sous-collection de la fiche (lien et fil d'Ariane)", "collection_reference"),
]
COLLECTION = [
    ("intro", "Phrase d'introduction", "single_line_text_field"),
    ("seo_h2", "Titre du bloc SEO", "single_line_text_field"),
    ("seo_texte", "Texte du bloc SEO", "rich_text_field"),
    ("faq", "Questions fréquentes", "json"),
    ("enfants", "Sous-collections", "list.collection_reference"),
    ("enfants_titre", "Titre des sous-collections", "single_line_text_field"),
    ("parent", "Collection parente", "collection_reference"),
    ("precedente", "Collection précédente (boucle)", "collection_reference"),
    ("suivante", "Collection suivante (boucle)", "collection_reference"),
    ("soeurs", "Collections de la même famille", "list.collection_reference"),
]


def definitions():
    return ([{"ownerType": "PRODUCT", "namespace": "cal", "key": k, "name": n, "type": t} for k, n, t in PRODUIT]
            + [{"ownerType": "COLLECTION", "namespace": "cal", "key": k, "name": n, "type": t} for k, n, t in COLLECTION])


def poser(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    for d in definitions():
        rep = graphql(env, """mutation($d: MetafieldDefinitionInput!) {
          metafieldDefinitionCreate(definition: $d) { createdDefinition { key } userErrors { code message } } }""",
                      {"d": {**d, "pin": True, "access": {"storefront": "PUBLIC_READ"}}},
                      transport=transport)["data"]["metafieldDefinitionCreate"]
        erreurs = [e for e in rep["userErrors"] if e.get("code") != "TAKEN"]
        if erreurs:
            raise RuntimeError(f"{d['ownerType']} {d['key']} : {erreurs}")
        print(d["ownerType"], d["key"], "cree" if rep["createdDefinition"] else "deja present")


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"))
