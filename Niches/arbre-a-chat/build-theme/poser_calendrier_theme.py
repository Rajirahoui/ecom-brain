#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fait lire le calendrier d'offres aux cinq fichiers du theme qui lisent l'offre.

Avant : chacun lisait shop.metafields.offre.courante, une seule offre posee a
la main, et le minuteur disparaissait a son echeance. Apres : chacun demande a
snippets/ch-offre-index quelle fenetre du calendrier court, et ne retombe sur
offre.courante que si aucune ne court.

Trois retouches l'accompagnent :
  - ch-formules lisait le montant dans offre.courante : il le demande a
    ch-prix-offre (partie 'montant'), qui sait deja quelle offre court ;
  - sous le seuil de l'offre, la pastille d'une carte dit la condition
    (« 20 € DÈS 200 € ») au lieu de la remise, que ce produit seul n'aura pas ;
  - le message de l'offre et sa pastille portent data-ch-offre, et le script
    du bandeau les retire a l'echeance avec le decompte. Sans ca une page
    restee ouverte au changement de fenetre annonce l'offre d'avant.

Idempotent. Refuse d'ecrire quoi que ce soit si un seul motif attendu a change.

Usage : python3 poser_calendrier_theme.py [--dry-run]
"""
import io
import sys

LIRE = "{%- assign ch_offre = shop.metafields.offre.courante.value -%}"
BLOC = (
    "{%- capture ch_i -%}{%- render 'ch-offre-index' -%}{%- endcapture -%}{%- assign ch_i = ch_i | strip -%}\n"
    "{%- if ch_i != blank -%}{%- assign ch_i = ch_i | plus: 0 -%}"
    "{%- assign ch_offre = shop.metafields.offre.calendrier.value.fenetres[ch_i] -%}"
    "{%- else -%}{%- assign ch_offre = shop.metafields.offre.courante.value -%}{%- endif -%}"
)

ROTATION_AVANT = """    var msgs = document.querySelectorAll('.ch-hd-bandeau .ch-bandeau-msg');
    if (msgs.length > 1) {
      var i = 0;
      setInterval(function () {
        msgs[i].classList.remove('ch-on');
        i = (i + 1) % msgs.length;
        msgs[i].classList.add('ch-on');
      }, 5000);
    }
"""
ROTATION_APRES = """    var i = 0;
    setInterval(function () {
      // La liste se relit a chaque tour : le message de l'offre se retire a
      // son echeance, et un message retire ne doit pas garder son tour.
      var msgs = document.querySelectorAll('.ch-hd-bandeau .ch-bandeau-msg');
      if (msgs.length < 2) { if (msgs[0]) { msgs[0].classList.add('ch-on'); } return; }
      msgs.forEach(function (m) { m.classList.remove('ch-on'); });
      i = (i + 1) % msgs.length;
      msgs[i].classList.add('ch-on');
    }, 5000);
"""
ECHEANCE_AVANT = "        if (reste <= 0) { racine.remove(); return; }\n"
ECHEANCE_APRES = """        if (reste <= 0) {
          // L'offre est finie : son message et ses pastilles partent avec le
          // decompte. Une page restee ouverte au changement de fenetre
          // annoncerait sinon l'offre d'avant.
          document.querySelectorAll('[data-ch-offre]').forEach(function (e) { e.remove(); });
          racine.remove();
          return;
        }
"""

PATCHS = {
    "sections/ch-header.liquid": [
        (LIRE, BLOC),
        ('<span class="ch-bandeau-msg"><span class="ch-txt-long">{{ ch_offre.bandeau }}',
         '<span class="ch-bandeau-msg" data-ch-offre><span class="ch-txt-long">{{ ch_offre.bandeau }}'),
        (ROTATION_AVANT, ROTATION_APRES),
        (ECHEANCE_AVANT, ECHEANCE_APRES),
    ],
    "snippets/ch-minuteur.liquid": [(LIRE, BLOC)],
    "snippets/ch-badge-offre.liquid": [
        (LIRE, BLOC),
        ('<span style="position: absolute; top: 12px; left: 12px; z-index: 2; background: #B4532A;',
         '<span data-ch-offre style="position: absolute; top: 12px; left: 12px; z-index: 2; background: #B4532A;'),
        # Decision Raji du 2026-10-05 : sous le seuil, le produit seul n'a pas
        # droit a la remise. Sa pastille dit la condition (« 20 € DÈS 200 € »),
        # pas une remise que ce panier n'aura pas.
        ("  {%- if ch_vise and ch_offre.badge != blank -%}\n",
         "  {%- if ch_vise and ch_offre.badge != blank -%}\n"
         "    {%- assign ch_pastille = ch_offre.badge -%}\n"
         "    {%- assign ch_seuil = ch_offre.seuil | times: 100 -%}\n"
         "    {%- if ch_offre.seuil != blank and product.price < ch_seuil -%}"
         "{%- assign ch_pastille = ch_offre.bandeau_court | default: ch_offre.badge -%}{%- endif -%}\n"),
        ('border-radius: 999px;">{{ ch_offre.badge }}</span>', 'border-radius: 999px;">{{ ch_pastille }}</span>'),
    ],
    "snippets/ch-prix-offre.liquid": [
        (LIRE, BLOC),
        ("{%- if partie == 'eligible' -%}\n  {%- if ch_barre -%}1{%- endif -%}\n",
         "{%- if partie == 'eligible' -%}\n  {%- if ch_barre -%}1{%- endif -%}\n"
         "{%- elsif partie == 'montant' -%}\n  {%- if ch_barre -%}{{ ch_montant }}{%- endif -%}\n"),
        ("    partie   'prix' (la ligne de prix) ou 'minuteur' (la ligne sous le prix)\n",
         "    partie   'prix' (la ligne de prix) ou 'minuteur' (la ligne sous le prix),\n"
         "             'eligible' (1 si le produit est barre) ou 'montant' (la\n"
         "             remise en centimes s'il est barre, lue par ch-formules)\n"),
    ],
    "snippets/ch-formules.liquid": [
        ("{%- assign ch_offre_montant = shop.metafields.offre.courante.value.montant | times: 100 -%}",
         "{%- capture ch_offre_m -%}{%- render 'ch-prix-offre', product: product, "
         "variant: product.selected_or_first_available_variant, partie: 'montant' -%}{%- endcapture -%}"
         "{%- assign ch_offre_montant = ch_offre_m | plus: 0 -%}"),
    ],
}


def patcher(texte, patchs, nom):
    """Rend (texte patche, nombre de motifs poses). Motif absent : on s'arrete."""
    poses = 0
    for avant, apres in patchs:
        if apres in texte:
            continue
        if texte.count(avant) != 1:
            raise SystemExit(
                f"MOTIF INTROUVABLE dans {nom} ({texte.count(avant)} occurrences), rien n'est ecrit :\n{avant[:120]}"
            )
        texte = texte.replace(avant, apres)
        poses += 1
    return texte, poses


def poser(sec=False):
    resultats = {}
    for nom, patchs in PATCHS.items():
        texte = io.open(nom, encoding="utf-8").read()
        resultats[nom] = patcher(texte, patchs, nom)
    for nom, (texte, poses) in resultats.items():
        if not poses:
            print(f"deja pose   {nom}")
            continue
        if not sec:
            io.open(nom, "w", encoding="utf-8").write(texte)
        print(f"{'a blanc' if sec else 'ecrit  '}     {nom} : {poses} motifs")
    return resultats


if __name__ == "__main__":
    poser(sec="--dry-run" in sys.argv)
