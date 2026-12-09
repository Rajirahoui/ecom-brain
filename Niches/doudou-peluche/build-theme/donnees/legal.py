"""Politiques Shopify et pages légales de Calinuage, posées par l'Admin API (plan du 22/10).

Source : instantané des textes Chateliers (legal_source_chateliers.json, même entité EI), transformé
par remplacements contrôlés : une cible absente lève KeyError et rien n'est publié à moitié converti.
La confidentialité part de la politique Shopify générée pour Calinuage (instantané « calinuage_privacy ») :
le bloc cookies de Chateliers décrirait Clarity et Google Ads, absents de ce store.
Usage : python3 donnees/legal.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
from delai_retour import JOURS  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"
SOURCE = Path(__file__).with_name("legal_source_chateliers.json")
SAUVEGARDE = Path(__file__).resolve().parents[1] / "backup-legal-2026-10-22"
EMAIL = "contact@calinuage.com"

GLOBAL = [("chateliers.com", "calinuage.com"), ("Chateliers", "Calinuage")]

PRODUITS = [(
    "<p>Arbres à chat</p>\n<p>Griffoirs et pièces de rechange</p>\n<p>Arbres muraux</p>\n<p>Accessoires (herbe à chat, jouet)</p>",
    "<p>Peluches</p>\n<p>Doudous</p>\n<p>Doudous personnalisés, brodés d'un prénom</p>")]

L221_28_CGV = [(
    "<p>Les retours sont à effectuer dans leur état d'origine",
    "<p>Conformément à l'article L221-28 du Code de la consommation, le droit de "
    "rétractation ne s'applique pas aux Produits confectionnés selon les spécifications du Client ou nettement personnalisés, "
    "notamment les doudous brodés d'un prénom. Ces Produits restent couverts par les garanties légales.</p>\n"
    "<p>Les retours sont à effectuer dans leur état d'origine")]

# Délai de retour réglé dans delai_retour.py : à 14 jours, l'extension commerciale à 30 jours disparaît
# (le retour reste gratuit : article 10 des CGV et politique de retour le disent déjà).
SANS_EXTENSION_CGV = [("<p>Le Vendeur étend commercialement ce délai à trente jours à compter de la réception du Produit, "
                       "aux mêmes conditions : satisfait ou remboursé, retour pris en charge par le Vendeur.</p>", "")]
SANS_EXTENSION_RETOURS = [("<p>Calinuage étend ce délai à trente (30) jours à compter de la réception : satisfait ou "
                           "remboursé, aux mêmes conditions.</p>", "")]

L221_28_RETOURS = [(
    "<p>Pour que le retour soit accepté :</p>",
    "<h2>Doudous personnalisés</h2><p>Un doudou brodé d'un prénom est confectionné selon vos indications : conformément à "
    "l'article L221-28 du Code de la consommation, il n'ouvre pas droit à rétractation et n'est ni repris ni échangé. "
    "Un défaut de fabrication ou un article endommagé reste pris en charge, comme indiqué ci-dessous.</p>\n"
    "<p>Pour que le retour soit accepté :</p>")]

PREPARATION = [(
    "<p>Nos meubles sont préparés à la commande : votre arbre est commandé auprès de notre fabricant partenaire",
    "<p>Nos peluches sont préparées à la commande : votre peluche est commandée auprès de notre fournisseur partenaire"),
    ("au moment de votre achat, puis expédié directement.", "au moment de votre achat, puis expédiée directement.")]

# Délai réel donné par Raji le 07/12, compté depuis la commande : expédiée sous 24 à 48 h, livrée en 6 à 10 jours ouvrés.
# Mêmes chaînes sur la fiche (réglage delai_livraison du thème) et dans Merchant Center : site et compte doivent concorder.
DELAIS = [("1 à 3 jours ouvrés", "1 à 2 jours ouvrés"), ("3 à 17 jours ouvrés", "5 à 8 jours ouvrés"),
          ("4 à 20 jours ouvrés", "6 à 10 jours ouvrés")]
DELAI_CGU = [("au plus tard 3 jours ouvrés", "au plus tard 2 jours ouvrés")]

# Marchés ouverts le 09/12 (design du 08/12) : BE, LU, DE, NL au délai de la France ; AU à 8 à 15 jours ouvrés,
# relevé AliExpress du 09/12 (4 à 11 jours, 13 pour l'oie) et décision de Raji du 09/12.
PAYS = "France métropolitaine, Belgique, Luxembourg, Allemagne, Pays-Bas et Australie"
MARCHES_LIVRAISON = [
    ("Calinuage livre dans les pays suivants : France métropolitaine.", f"Calinuage livre dans les pays suivants : {PAYS}."),
    ("<strong>Total</strong> : 6 à 10 jours ouvrés à compter de votre paiement.",
     "<strong>Total</strong> : 6 à 10 jours ouvrés à compter de votre paiement.<br><strong>Australie</strong> : 8 à 15 jours "
     "ouvrés à compter de votre paiement (préparation 1 à 2 jours ouvrés, acheminement 7 à 13 jours ouvrés)."),
    ("La livraison est offerte en France métropolitaine, quel que soit", "La livraison est offerte dans tous ces pays, quel que soit")]
MARCHES_CGV = [
    ("Les prix sont exprimés en Euros, TTC.", "Les prix sont exprimés en Euros, TTC, et en dollars australiens (AUD) pour une "
     "livraison en Australie."),
    ("Les Produits commandés par le Client seront livrés en France métropolitaine.",
     f"Les Produits commandés par le Client seront livrés dans les pays suivants : {PAYS}.")]

# Pas de Track123 sur Calinuage (/apps/track123 rend 404) : le suivi passe par l'e-mail d'expédition et l'espace client.
BOUTON_SUIVI = ('<a href="/apps/track123" style="display:inline-block;background:#B4532A;color:#FDFBF7;padding:14px 24px;'
                'border-radius:12px;font-weight:700;text-decoration:none;">Suivre ma commande</a>')
BOUTON_COMPTE = ('<a href="/account" style="display:inline-block;background:#3D6A8E;color:#FFFFFF;padding:14px 24px;'
                 'border-radius:12px;font-weight:700;text-decoration:none;">Voir mes commandes</a>')
SUIVI_LIVRAISON = [
    ("Le suivi affiche la position du colis et l'historique du transporteur. Votre numéro de commande et l'e-mail utilisé "
     "à l'achat suffisent, et le numéro de suivi reçu par e-mail fonctionne aussi.",
     "Dès l'expédition, vous recevez un e-mail avec votre numéro de suivi et le lien vers la page du transporteur. "
     "Vos commandes et leur suivi sont aussi dans votre espace client."),
    (BOUTON_SUIVI, BOUTON_COMPTE)]
SUIVI_PAGE = [
    ("Le suivi affiche les étapes de votre colis, de la préparation à la livraison. Votre numéro de commande et l'e-mail "
     "utilisé à l'achat suffisent, et le numéro de suivi reçu par e-mail fonctionne aussi.",
     "Vos commandes et leur suivi sont dans votre espace client : connectez-vous avec l'e-mail utilisé à l'achat."),
    (BOUTON_SUIVI, BOUTON_COMPTE),
    ("vous recevez un e-mail contenant votre numéro de suivi et le lien vers cette page.",
     "vous recevez un e-mail contenant votre numéro de suivi et le lien vers la page du transporteur.")]

PRIVACY = [
    ("Dernière mise à jour\xa0: 16 octobre 2026", "Dernière mise à jour\xa0: 22 octobre 2026"),
    ("veuillez nous appeler au , nous envoyer un e-mail à l’adresseloris09890@gmail.com",
     f"veuillez nous appeler au +33 7 81 23 36 28, nous envoyer un e-mail à l’adresse {EMAIL}")]

TITRES = {"livraison": "Livraison", "retours": "Retours et remboursements", "cgv": "Conditions générales de vente",
          "cgu": "Conditions générales d'utilisation", "mentions-legales": "Mentions légales",
          "confidentialite": "Politique de confidentialité", "contact": "Contact",
          "suivi-de-commande": "Suivi de commande", "plan-du-site": "Plan du site"}
SUFFIXES = {"plan-du-site": "plan-du-site"}


def remplacer(texte, paires):
    for avant, apres in paires:
        if avant not in texte:
            raise KeyError(f"cible absente : {avant[:80]!r}")
        texte = texte.replace(avant, apres)
    return texte


def titres_avales(texte):
    """La source fond « 5-1 . Passation de la commande » et sa première phrase dans un seul titre (23/10)."""
    import re
    return re.sub(r"<h2>(\d+-\d+ \. [^<]*?la commande) ([A-ZÉ][^<]*)</h2>", r"<h2>\1</h2>\n<p>\2</p>", texte)


def _global(texte):
    for avant, apres in GLOBAL:
        texte = texte.replace(avant, apres)
    return titres_avales(texte)


def textes():
    """Corps HTML par type de politique Shopify et par handle de page."""
    src = json.loads(SOURCE.read_text())
    pol, pg = src["policies"], src["pages"]
    t = {
        "CONTACT_INFORMATION": _global(pol["CONTACT_INFORMATION"]),
        "LEGAL_NOTICE": _global(pol["LEGAL_NOTICE"]),
        "TERMS_OF_SERVICE": remplacer(_global(pol["TERMS_OF_SERVICE"]),
                                      PRODUITS + L221_28_CGV + MARCHES_CGV + (SANS_EXTENSION_CGV if JOURS == 14 else [])),
        "REFUND_POLICY": remplacer(_global(pol["REFUND_POLICY"]),
                                   L221_28_RETOURS + (SANS_EXTENSION_RETOURS if JOURS == 14 else [])),
        "SHIPPING_POLICY": remplacer(_global(pol["SHIPPING_POLICY"]), PREPARATION + DELAIS + MARCHES_LIVRAISON),
        "PRIVACY_POLICY": remplacer(src["calinuage_privacy"], PRIVACY),
        "cgu": remplacer(_global(pg["cgu"]), DELAI_CGU),
        "livraison": remplacer(_global(pg["livraison"]), PREPARATION + DELAIS + MARCHES_LIVRAISON + SUIVI_LIVRAISON),
        "suivi-de-commande": remplacer(_global(pg["suivi-de-commande"]), SUIVI_PAGE),
        "plan-du-site": "",
    }
    t.update({"cgv": t["TERMS_OF_SERVICE"], "mentions-legales": t["LEGAL_NOTICE"], "retours": t["REFUND_POLICY"],
              "confidentialite": t["PRIVACY_POLICY"], "contact": t["CONTACT_INFORMATION"]})
    return t


def _ok(rep, quoi):
    err = rep.get("errors") or next(iter((rep.get("data") or {}).values()), {}).get("userErrors")
    if err:
        raise RuntimeError(f"{quoi} : {err}")


def poser(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    q = lambda req, var=None: graphql(env, req, var, transport=transport)  # noqa: E731
    t = textes()
    if not (SAUVEGARDE / "pages_politiques.json").exists():
        SAUVEGARDE.mkdir(exist_ok=True)
        avant = q("{ shop { shopPolicies { type body } } pages(first: 100) { nodes { id handle title body templateSuffix } } }")
        (SAUVEGARDE / "pages_politiques.json").write_text(json.dumps(avant["data"], ensure_ascii=False, indent=1))
    # PRIVACY_POLICY reste en gestion automatique Shopify (l'API refuse l'écriture tant qu'elle est active) :
    # elle tire e-mail et téléphone de Paramètres > Général, à régler par Raji. La page confidentialite porte le texte corrigé.
    for typ in ["CONTACT_INFORMATION", "LEGAL_NOTICE", "TERMS_OF_SERVICE", "REFUND_POLICY", "SHIPPING_POLICY"]:
        _ok(q("""mutation($p: ShopPolicyInput!) { shopPolicyUpdate(shopPolicy: $p) {
                 shopPolicy { type } userErrors { field message } } }""", {"p": {"type": typ, "body": t[typ]}}), typ)
        print("politique posée :", typ)
    for handle, titre in TITRES.items():
        entree = {"title": titre, "handle": handle, "body": t[handle], "isPublished": True,
                  "templateSuffix": SUFFIXES.get(handle, "")}
        trouve = q("query($q: String!) { pages(first: 5, query: $q) { nodes { id handle } } }",
                   {"q": f"handle:{handle}"})["data"]["pages"]["nodes"]
        page = next((p for p in trouve if p["handle"] == handle), None)
        if page:
            _ok(q("""mutation($id: ID!, $p: PageUpdateInput!) { pageUpdate(id: $id, page: $p) {
                     page { id } userErrors { field message } } }""", {"id": page["id"], "p": entree}), handle)
            print("page mise à jour :", handle)
        else:
            _ok(q("""mutation($p: PageCreateInput!) { pageCreate(page: $p) {
                     page { id } userErrors { field message } } }""", {"p": entree}), handle)
            print("page créée :", handle)


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"))
