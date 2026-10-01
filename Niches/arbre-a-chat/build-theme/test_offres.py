#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests du moteur d'offres tournantes.

La regle que ces tests protegent : ce qui tourne toutes les 24 heures ne
touche jamais au prix d'un produit. Une baisse de prix se refere au prix le
plus bas des 30 jours precedents ; repetee chaque jour, elle ne laisserait
plus rien a barrer au bout de trois jours.
"""
import datetime as dt

from offres import (
    ROTATION,
    badge,
    fin_de_journee,
    offre_du_jour,
    payload_remise,
    viabilite,
    viabilite_panier,
    viabilite_pire,
)


def test_la_rotation_a_trois_creneaux():
    assert len(ROTATION) == 3


def test_chaque_creneau_a_une_cle_unique():
    cles = [o["cle"] for o in ROTATION]
    assert len(set(cles)) == len(cles)


def test_le_jour_choisit_le_creneau_par_modulo():
    a = offre_du_jour(dt.date(2026, 10, 1))
    b = offre_du_jour(dt.date(2026, 10, 2))
    c = offre_du_jour(dt.date(2026, 10, 3))
    d = offre_du_jour(dt.date(2026, 10, 4))
    assert {a["cle"], b["cle"], c["cle"]} == {o["cle"] for o in ROTATION}
    assert d["cle"] == a["cle"]


def test_deux_appels_le_meme_jour_rendent_la_meme_offre():
    # idempotence : relancer le script ne doit pas empiler une seconde remise.
    j = dt.date(2026, 10, 7)
    assert offre_du_jour(j) == offre_du_jour(j)


def test_la_fin_est_minuit_du_jour_meme():
    fin = fin_de_journee(dt.datetime(2026, 10, 1, 14, 30))
    assert fin.day == 1
    assert fin.hour == 23
    assert fin.minute == 59


def test_la_fin_porte_son_decalage_horaire():
    # Sans decalage, Liquid lit l'heure de la boutique et le JS celle du
    # visiteur : un client en Guadeloupe verrait six heures de decompte apres
    # la mort de l'offre. Le marche est France, DOM compris.
    fin = fin_de_journee(dt.datetime(2026, 10, 1, 14, 30))
    assert fin.tzinfo is not None
    assert "+" in fin.isoformat() or "-" in fin.isoformat()[10:]


def test_la_fin_reste_dans_la_journee_meme_a_une_seconde_pres():
    depart = dt.datetime(2026, 10, 1, 23, 58, 59).astimezone()
    fin = fin_de_journee(depart)
    assert fin.day == 1
    assert fin > depart


def test_aucune_offre_ne_touche_au_prix_du_produit_principal():
    # la regle qui tient tout l'edifice.
    for o in ROTATION:
        assert o["type"] in ("cadeau", "panier", "second_article")
        assert "prix_produit" not in o


def test_chaque_offre_porte_son_texte_de_bandeau():
    # le texte est ecrit par la commande qui pose la remise, jamais a la main.
    for o in ROTATION:
        assert o["bandeau"].strip()
        assert o["bandeau"] == o["bandeau"].upper()


def test_chaque_offre_porte_un_texte_court_pour_mobile():
    # 80 % du trafic est mobile. A 390 px le texte long et le minuteur ne
    # tiennent pas ensemble sur une ligne : le bandeau passerait de 42 a 68 px.
    for o in ROTATION:
        assert o["bandeau_court"].strip()
        assert len(o["bandeau_court"]) < len(o["bandeau"])
        assert o["bandeau_court"] == o["bandeau_court"].upper()


def test_aucune_offre_ne_porte_de_montant_en_dur():
    # un montant fige ment des que le prix bouge : il se calcule au moment
    # de poser la remise, sur le prix reellement affiche.
    for o in ROTATION:
        assert "badge" not in o, f"{o['cle']} porte un badge en dur"


def test_aucun_tiret_cadratin_dans_les_textes_clients():
    # regle de Raji : zero tiret cadratin dans tout ce qui s'ecrit.
    for o in ROTATION:
        for champ in ("titre", "bandeau"):
            assert "—" not in o[champ], f"{o['cle']} porte un cadratin dans {champ}"


# Le catalogue tel que plancher.catalogue() le rend, fige au releve du 2026-09-30.
# Offres litterales : cadeau et second_article ne tournent plus (Shopify
# n'applique qu'une remise produit par commande, place deja prise par les
# formules), mais viabilite() et badge() les gerent pour les evenements dates.
O_CADEAU = {
    "cle": "herbe-offerte",
    "type": "cadeau",
    "cible": "arbres-a-chat",
    "cadeau": "herbe-a-chat-sechee",
}
O_SECOND = {
    "cle": "griffoir-moitie-prix",
    "type": "second_article",
    "cible": "arbres-a-chat",
    "article": "griffoir-vertical-42-cm-base-stable",
    "remise_pct": 50,
}
O_PANIER = {"cle": "vingt", "type": "panier", "cible": "tout", "montant": 20, "seuil": 200}

CAT = {
    "le-massif": {"prix": 229.00, "cout": 97.33, "plafond": 14},
    "herbe-a-chat-sechee": {"prix": 9.90, "cout": 2.59, "plafond": 20},
    "griffoir-vertical-42-cm-base-stable": {"prix": 59.00, "cout": 30.23, "plafond": None},
}


def test_le_badge_se_calcule_sur_le_prix_reel_pas_en_dur():
    # l'herbe est a 9,90 aujourd'hui : le badge doit dire 9,90, pas 14,90.
    o = O_CADEAU
    assert badge(o, CAT) == "9,90 € OFFERTS"


def test_le_badge_du_second_article_est_la_moitie_de_son_prix():
    o = O_SECOND
    assert badge(o, CAT) == "ÉCONOMISEZ 29 €"


def test_le_badge_de_la_remise_panier_est_son_montant():
    o = O_PANIER
    assert badge(o, CAT) == "20 € DE REMISE"


def test_le_cadeau_se_juge_sur_la_marge_du_panier():
    # 229 encaisses pour 97,33 + 2,59 de cout : x2,29, le panier tient.
    o = O_CADEAU
    ok, x = viabilite(o, CAT, hero="le-massif")
    assert ok is True
    assert round(x, 2) == 2.29


def test_le_second_article_sous_son_cout_passe_quand_meme_au_niveau_du_panier():
    # le griffoir seul sort a 29,50 pour 30,23 de cout, sous l'eau. Mais le
    # panier encaisse 258,50 pour 127,56 de cout, soit x2,03 : il tient.
    o = O_SECOND
    ok, x = viabilite(o, CAT, hero="le-massif")
    assert ok is True
    assert round(x, 2) == 2.03


def test_une_offre_qui_casse_le_plancher_est_refusee():
    # un hero a marge plus courte fait tomber le meme panier sous x2.
    maigre = dict(CAT, **{"le-massif": {"prix": 199.00, "cout": 97.33, "plafond": 2}})
    o = O_SECOND
    ok, x = viabilite(o, maigre, hero="le-massif")
    assert ok is False
    assert x < 2.0


def test_une_offre_dont_un_composant_manque_au_catalogue_est_refusee():
    # un handle absent ne vaut pas un cout de zero : on refuse, on n'invente pas.
    o = O_CADEAU
    ok, x = viabilite(o, {"le-massif": CAT["le-massif"]}, hero="le-massif")
    assert ok is False
    assert x is None


# Le pire panier, pas le heros. Une offre visant une collection s'applique a
# TOUS ses produits : la juger sur le seul Massif laisse passer une offre qui
# casse le plancher sur l'arbre a marge la plus courte.
CAT_LARGE = dict(
    CAT,
    **{
        "arbre-a-chat-184-cm": {"prix": 169.00, "cout": 82.74, "plafond": 2},
    },
)


def test_le_pire_panier_est_celui_qui_decide():
    o = O_CADEAU
    handles = ["le-massif", "arbre-a-chat-184-cm"]
    ok, x = viabilite_pire(o, CAT_LARGE, handles)
    # 169 encaisses pour 82,74 + 2,59 : x1,98, sous le plancher.
    assert ok is False
    assert round(x, 2) == 1.98


def test_le_pire_panier_ignore_un_handle_absent_du_catalogue():
    # un handle cible mais absent ne doit pas faire passer l'offre pour viable
    # ni faire planter le calcul.
    o = O_CADEAU
    ok, x = viabilite_pire(o, CAT_LARGE, ["le-massif", "handle-fantome"])
    assert ok is False
    assert x is None


def test_les_trois_creneaux_sont_des_offres_panier():
    # Decision Raji du 30/09 : Shopify n'applique qu'une remise PRODUIT par
    # commande, et les quatre CH-REMISE-* la occupent deja pour les formules.
    # Seules les remises de commande se cumulent avec elles.
    for o in ROTATION:
        assert o["type"] == "panier", f"{o['cle']} n'est pas une offre panier"
        assert o["cible"] == "tout"


def test_aucun_creneau_ne_declenche_sur_une_collection_produit():
    # une offre declenchee par les arbres entrerait en collision avec
    # CH-REMISE-ARBRES : une seule des deux s'applique, et en silence.
    for o in ROTATION:
        assert "article" not in o and "cadeau" not in o


def test_le_panier_minimum_decide_de_la_viabilite():
    # 120 € de planches a 59,90 : 2 unites, 119,80 sous le seuil, donc 3 unites.
    # 179,70 encaisses moins 10 de remise pour 3 x 28,99 de cout : x1,95.
    cat = {"planche": {"prix": 59.90, "cout": 28.99, "plafond": None}}
    o = {"type": "panier", "montant": 10, "seuil": 120}
    ok, x = viabilite_panier(o, cat, ["planche"])
    assert ok is False
    assert round(x, 2) == 1.95


def test_la_remise_posee_est_une_remise_de_COMMANDE():
    # une remise produit entrerait en collision avec les quatre CH-REMISE-*,
    # et la perdante serait silencieuse.
    p = payload_remise(O_PANIER, "2026-10-01T00:00:00+02:00", "2026-10-01T23:59:00+02:00")
    assert "orderDiscount" in p["customerGets"]["value"] or "discountAmount" in str(p)
    assert "items" not in p["customerGets"] or p["customerGets"]["items"] == {"all": True}


def test_la_remise_posee_porte_une_vraie_date_de_fin():
    fin = "2026-10-01T23:59:00+02:00"
    p = payload_remise(O_PANIER, "2026-10-01T00:00:00+02:00", fin)
    assert p["endsAt"] == fin


def test_la_remise_posee_se_cumule_avec_les_remises_produit():
    # sans ca elle exclurait les formules, ce qui est exactement le piege
    # qu'on cherche a eviter.
    p = payload_remise(O_PANIER, "2026-10-01T00:00:00+02:00", "2026-10-01T23:59:00+02:00")
    assert p["combinesWith"]["productDiscounts"] is True
    assert p["combinesWith"]["shippingDiscounts"] is True


def test_le_nom_de_la_remise_posee_ne_touche_pas_l_espace_CH_REMISE():
    # creer_remises.py est proprietaire exclusif de CH-REMISE-*, et son calcul
    # d'orphelines supprimerait toute regle de ce prefixe absente de sa table.
    p = payload_remise(O_PANIER, "2026-10-01T00:00:00+02:00", "2026-10-01T23:59:00+02:00")
    assert p["title"].startswith("CH-OFFRE-")
    assert not p["title"].startswith("CH-REMISE-")


def test_le_seuil_du_payload_est_celui_de_l_offre():
    p = payload_remise(O_PANIER, "2026-10-01T00:00:00+02:00", "2026-10-01T23:59:00+02:00")
    sous_total = p["minimumRequirement"]["subtotal"]["greaterThanOrEqualToSubtotal"]
    assert float(sous_total) == 200.0


def test_le_panier_minimum_tient_sur_un_produit_bien_marge():
    # 120 € de hamacs a 49,90 pour 22,21 : 3 unites, 149,70 moins 10 pour
    # 66,63 de cout, soit x2,10.
    cat = {"hamac": {"prix": 49.90, "cout": 22.21, "plafond": 10}}
    o = {"type": "panier", "montant": 10, "seuil": 120}
    ok, x = viabilite_panier(o, cat, ["hamac"])
    assert ok is True
    assert round(x, 2) == 2.10
