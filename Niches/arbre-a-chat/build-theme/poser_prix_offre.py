#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fait passer le prix des deux fiches par ch-prix-offre, et pose son JS.

Fiches generiques (ch-fiche-produit) et Massif (ch-fiche), ordinateur et
mobile : le span de prix devient un appel au snippet (partie prix), la ligne
minuteur se pose sous la ligne de prix (partie minuteur), et le JS se rend une
fois par section apres le script qui definit window.chSetBase.

Idempotent, et refuse d'ecrire si un motif n'est pas trouve exactement une fois.

Usage : python3 poser_prix_offre.py [--dry-run]
"""
import io
import sys

FP = "sections/ch-fiche-produit.liquid"
FM = "sections/ch-fiche.liquid"
V_FP = "variant"
V_FM = "product.selected_or_first_available_variant"
JS = "{%- render 'ch-prix-offre-js' -%}\n"


def span(var, taille):
    return (f"<span style=\"font-family: 'Young Serif', Georgia, serif; font-size: {taille}px; "
            f"color: #2B1F14;\">{{{{ {var}.price | money_without_currency }}}} €</span>")


def appel(var, partie, taille=21):
    return (f"{{%- render 'ch-prix-offre', product: product, variant: {var}, "
            f"partie: '{partie}', taille: {taille} -%}}")


REMPLACEMENTS = [
    (FP, span(V_FP, 21), appel(V_FP, "prix", 21)),
    (FP, span(V_FP, 19), appel(V_FP, "prix", 19)),
    (
        FP,
        "<span style=\"font-size: 13px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n      </div>\n",
        "<span style=\"font-size: 13px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n      </div>\n      "
        + appel(V_FP, "minuteur") + "\n",
    ),
    (
        FP,
        "<span style=\"font-size: 12.5px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n    </div>\n",
        "<span style=\"font-size: 12.5px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n    </div>\n    "
        + appel(V_FP, "minuteur") + "\n",
    ),
    (
        FP,
        "})();\n</script>\n\n{%- render 'ch-avis', product: product -%}",
        "})();\n</script>\n" + JS + "\n{%- render 'ch-avis', product: product -%}",
    ),
    (FM, span(V_FM, 21), appel(V_FM, "prix", 21)),
    (FM, span(V_FM, 19), appel(V_FM, "prix", 19)),
    (
        FM,
        "{% endif %}, livraison offerte en France</span>\n          \n        </div>\n",
        "{% endif %}, livraison offerte en France</span>\n          \n        </div>\n        "
        + appel(V_FM, "minuteur") + "\n",
    ),
    (
        FM,
        "{% endif %}, livraison offerte</span>\n        </div>\n",
        "{% endif %}, livraison offerte</span>\n        </div>\n        " + appel(V_FM, "minuteur") + "\n",
    ),
    (
        FM,
        "quand le bump etait coche.\n</script>\n\n{% schema %}",
        "quand le bump etait coche.\n</script>\n" + JS + "\n{% schema %}",
    ),
]


def poser(sec=False):
    textes, fautes = {}, []
    for chemin, motif, remplacement in REMPLACEMENTS:
        texte = textes.get(chemin) or io.open(chemin, encoding="utf-8").read()
        if remplacement in texte:
            print(f"  deja  {chemin} : {remplacement[:50]!r}")
            textes[chemin] = texte
            continue
        n = texte.count(motif)
        if n != 1:
            fautes.append((chemin, n, motif))
            continue
        textes[chemin] = texte.replace(motif, remplacement, 1)
        print(f"  pose  {chemin} : {remplacement[:50]!r}")
    if fautes:
        for chemin, n, motif in fautes:
            print(f"MOTIF trouve {n} fois (1 attendu) dans {chemin} : {motif[:90]!r}")
        raise SystemExit(f"{len(fautes)} motifs non conformes, rien n'est ecrit.")
    if sec:
        print(f"a blanc : {len(textes)} fichiers seraient ecrits")
        return textes
    for chemin, texte in textes.items():
        io.open(chemin, "w", encoding="utf-8").write(texte)
        print(f"ecrit {chemin}")
    return textes


if __name__ == "__main__":
    poser(sec="--dry-run" in sys.argv)
