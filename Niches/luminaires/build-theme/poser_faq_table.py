#!/usr/bin/env python3
"""Pose la FAQ de la table basse sur l'accueil et sur la fiche produit d'un thème Estrora.

Demande de Raji, 2026-10-22 : « dans la fiche prod et sur la page d'accueil, mets une FAQ
et réponds à toutes les questions que la personne peut se demander ».

Chaque réponse a une source, notée à côté (gate HALAL : description vraie, rien d'inventé) :
  fiche   = fiche fournisseur Temu 601102233034991 (refs/temu-601102233034991/, cotes de
            galerie/04.jpg : 90 × 47,8 × 46 cm, plateau levé 61,7 cm)
  avis    = avis des acheteurs du modèle (avis/table-basse-temu-brut-2026-10-22.json)
  cgv     = politiques de la boutique (expédition, retour, CGV)
  raji    = décision de Raji (délais du 2026-10-22, garantie 2 ans)

Retirés le 2026-10-22 à la demande de Raji : « D'où vient la table ? » (la transparence
sur-commande passe dans la réponse sur le délai) et « Combien de personnes… » (sa seule
source était un avis, et Raji ne veut plus de « d'après les acheteurs »).

Les deux gabarits sont relus sur le thème juste avant l'écriture : une autre session
travaille sur la même copie (voir la mémoire du 2026-10-22).

Usage :
    python3 Niches/luminaires/build-theme/poser_faq_table.py --theme 210343100746 [--dry-run]
"""
import argparse
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from push_theme_file import M_ECRIRE, lire  # noqa: E402
from push_theme_file import gql  # noqa: E402

FAQ = [
    # (question, réponse, source)
    ("Quelles sont les dimensions de la table ?",
     "Fermée, elle mesure 90 cm de long, 47,8 cm de profondeur et 46 cm de haut. Plateau levé, "
     "le dessus est à 61,7 cm du sol. Pour passer en table à manger, le grand plateau, plié en "
     "deux, s'ouvre comme un livre.", "fiche ; la taille dépliée n'a pas de source, elle n'est pas écrite"),
    ("Le plateau se lève-t-il facilement ?",
     "Oui. Un mécanisme assisté accompagne le plateau quand vous le levez et le tient en position "
     "haute. Pour le redescendre, appuyez au centre du plateau et gardez les doigts loin des bras "
     "de levage.", "fiche (levage assisté), avis (prise au centre, doigts)"),
    ("Quels rangements a-t-elle ?",
     "Sous les deux plateaux, un coffre en trois compartiments. En bas, une étagère ouverte avec un "
     "tiroir en tissu noir. Le tiroir se retire si vous préférez une étagère de plus.",
     "fiche (galerie), avis (tiroir amovible)"),
    ("En quelle matière est-elle ?",
     "Plateaux et caisson en panneau de bois, au décor bois brun rustique. Pieds carrés en métal noir.",
     "fiche"),
    ("Existe-t-elle dans d'autres couleurs ?",
     "Non, elle existe en une seule finition : décor bois brun rustique et pieds noirs.", "fiche"),
    ("La table arrive-t-elle montée ?",
     "Non, elle arrive en kit, avec sa visserie et sa notice illustrée. Les pièces sont numérotées. "
     "Comptez environ une heure de montage. C'est plus simple à deux, et une visseuse fait gagner "
     "du temps.", "raji (une heure, 2026-10-22), avis (pièces numérotées, à deux, visseuse)"),
    ("Comment l'entretenir ?",
     "Un chiffon doux légèrement humide suffit, puis essuyez. Évitez les produits abrasifs et les "
     "éponges qui grattent.", "conseil d'entretien d'un panneau décor bois"),
    ("Sous quel délai serai-je livré ?",
     "Votre table est préparée sur commande. Expédition sous 2 jours, puis livraison en 2 à 4 jours, "
     "soit 2 à 6 jours en tout. Dès l'expédition, vous recevez un e-mail avec votre numéro de suivi.",
     "raji, cgv ; « sur commande » = transparence HALAL, depuis le retrait de la question d'origine"),
    ("La livraison est-elle payante ?",
     "Non, elle est offerte en France et en Belgique.", "bandeau, carte Expédition"),
    ("Puis-je retourner ma table ?",
     "Oui. Vous avez 14 jours après réception pour changer d'avis, sans avoir à vous justifier. "
     "La table doit revenir complète et en bon état. Le renvoi est à nos frais, et nous vous "
     "remboursons sous 14 jours au plus.", "cgv"),
    ("La table est-elle garantie ?",
     "Oui, 2 ans contre les défauts de fabrication : une pièce, le mécanisme de levage ou une "
     "charnière qui ne fonctionne pas comme prévu en usage normal. Les rayures, les chocs et l'usure "
     "apparus après la livraison, comme les dégâts dus au montage ou à l'usage, ne sont pas couverts.",
     "raji"),
    ("Et si ma table arrive abîmée ?",
     "Écrivez-nous dès réception à contact@estrora.com, avec une photo du colis et de la pièce "
     "abîmée. La pièce ou la table est alors remplacée, sans frais pour vous.",
     "garantie légale de conformité (CGV)"),
    ("Quels moyens de paiement acceptez-vous ?",
     "Carte bancaire (Visa, Mastercard), PayPal, Apple Pay, Google Pay, Shop Pay, et Klarna pour "
     "payer en 3 fois sans frais. Le paiement est sécurisé.",
     "logos de paiement de la fiche ; Klarna activé, 3 fois seulement en France (ordre de Raji, 2026-10-22)"),
    ("Comment vous contacter ?",
     "Écrivez-nous à contact@estrora.com ou passez par la page Contact du site.", "boutique"),
]

SECTION_FICHE = {
    "type": "section",
    "blocks": {"b_faq": {"type": "estrora-faq", "settings": {}}},
    "block_order": ["b_faq"],
    "settings": {"gap": 0, "section_width": "full-width", "padding-block-start": 0, "padding-block-end": 0},
}


def reglages():
    r = {"titre": "Vos questions"}
    for n, (q, rep, _) in enumerate(FAQ, 1):
        r["q%d" % n], r["r%d" % n] = q, rep
    return r


def ouvrir(texte):
    m = re.match(r"(\s*/\*.*?\*/\s*)", texte, flags=re.S)
    tete = m.group(1) if m else ""
    return tete, json.loads(texte[len(tete):])


def ecrire(theme, chemin, contenu):
    rep = gql(M_ECRIRE, {"id": theme, "files": [{"filename": chemin, "body": {"type": "TEXT", "value": contenu}}]})
    rep = rep["themeFilesUpsert"]
    if rep["userErrors"]:
        sys.exit("themeFilesUpsert : %s" % rep["userErrors"])
    print("ecrit : %s" % chemin)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme", required=True)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if len(FAQ) > 16:
        sys.exit("Le bloc estrora-faq n'a que 16 emplacements.")
    theme = "gid://shopify/OnlineStoreTheme/" + args.theme

    # Accueil : la section e_faq existe, on remplace seulement les réglages de son bloc.
    tete, accueil = ouvrir(lire("templates/index.json", theme))
    bloc = accueil["sections"]["e_faq"]["blocks"]["b_faq"]
    assert bloc["type"] == "estrora-faq"
    avant = sum(1 for k in bloc["settings"] if k.startswith("q"))
    bloc["settings"] = reglages()
    print("accueil : %d questions -> %d" % (avant, len(FAQ)))
    contenu_accueil = tete + json.dumps(accueil, ensure_ascii=False, indent=2)

    # Fiche : la FAQ en dernier, après les avis clients (Raji, 2026-10-22).
    tete_f, fiche = ouvrir(lire("templates/product.json", theme))
    sec = json.loads(json.dumps(SECTION_FICHE))
    sec["blocks"]["b_faq"]["settings"] = reglages()
    fiche["sections"]["e_faq"] = sec
    ordre = [k for k in fiche["order"] if k != "e_faq"] + ["e_faq"]
    fiche["order"] = ordre
    print("fiche : %s" % ordre)
    contenu_fiche = tete_f + json.dumps(fiche, ensure_ascii=False, indent=2)

    for q, rep, src in FAQ:
        print("  %s  [%s]" % (q, src))
    if args.dry_run:
        return
    ecrire(theme, "templates/index.json", contenu_accueil)
    ecrire(theme, "templates/product.json", contenu_fiche)


if __name__ == "__main__":
    main()
