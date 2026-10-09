#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le calendrier des offres : des fenetres de 48 h qui se suivent sans trou.

La regle que ces tests protegent : un decompte qui repart sur la MEME offre
est une fausse urgence. Deux fenetres voisines ne portent donc jamais la meme
cle, et chaque fenetre a une remise Shopify aux memes dates : c'est Shopify
qui l'allume et l'eteint, le theme ne fait que lire l'heure.
"""
import datetime as dt

import pytest

from calendrier import (
    ALTERNANCE,
    a_creer,
    a_retirer,
    controles,
    correspond,
    court_encore,
    fenetre_en_cours,
    planifier,
    titre_remise,
)

CEST = dt.timezone(dt.timedelta(hours=2))
MAINTENANT = dt.datetime(2026, 10, 5, 10, 30, tzinfo=CEST)
EN_COURS = {"cle": "vingt-des-deux-cents", "montant": 20, "seuil": 200,
            "debut": "2026-10-05T09:43:29+02:00", "fin": "2026-10-07T09:43:00+02:00"}


def _t(iso):
    return dt.datetime.fromisoformat(iso)


def _remise(f, statut="SCHEDULED", **ecart):
    r = {"id": f"gid://{f['debut']}", "title": titre_remise(f), "status": statut,
         "startsAt": f["debut"], "endsAt": f["fin"],
         "montant": float(f["montant"]), "seuil": float(f["seuil"])}
    r.update(ecart)
    return r


def test_l_alternance_porte_les_deux_offres_retenues_par_raji():
    assert ALTERNANCE == ["vingt-des-deux-cents", "dix-des-cent-vingt"]


def test_une_seule_offre_ne_peut_pas_alterner():
    with pytest.raises(SystemExit):
        planifier(None, MAINTENANT, cles=["dix-des-cent-vingt"])


def test_deux_fenetres_voisines_ne_portent_jamais_la_meme_cle():
    fen = planifier(EN_COURS, MAINTENANT)
    assert all(a["cle"] != b["cle"] for a, b in zip(fen, fen[1:]))


def test_l_offre_en_cours_reste_premiere_telle_quelle():
    # Son echeance est deja annoncee aux visiteurs : ni prolongee ni raccourcie.
    fen = planifier(EN_COURS, MAINTENANT)
    assert fen[0] == EN_COURS
    assert fen[1]["debut"] == EN_COURS["fin"]
    assert fen[1]["cle"] == "dix-des-cent-vingt"


def test_sans_offre_en_cours_la_premiere_fenetre_part_maintenant_a_la_minute():
    fen = planifier(None, MAINTENANT.replace(second=41))
    assert fen[0]["debut"] == "2026-10-05T10:30:00+02:00"
    assert fen[0]["cle"] == ALTERNANCE[0]


def test_les_fenetres_se_suivent_sans_trou_et_durent_48_heures():
    fen = planifier(EN_COURS, MAINTENANT)
    for a, b in zip(fen, fen[1:]):
        assert _t(a["fin"]) == _t(b["debut"])
    for f in fen[1:]:
        assert _t(f["fin"]) - _t(f["debut"]) == dt.timedelta(hours=48)


def test_le_calendrier_couvre_trente_jours():
    fen = planifier(EN_COURS, MAINTENANT)
    assert _t(fen[-1]["fin"]) >= MAINTENANT + dt.timedelta(days=30)
    assert _t(fen[-2]["fin"]) < MAINTENANT + dt.timedelta(days=30)


def test_apres_le_passage_a_l_heure_d_hiver_la_fenetre_dure_toujours_48_heures():
    # Le 25/10/2026 a 3 h il est 2 h. 48 h reelles apres le 23/10 a 09 h 43,
    # il est 08 h 43, et le decalage est +01:00.
    depart = dt.datetime(2026, 10, 23, 9, 43, tzinfo=CEST)
    fen = planifier(None, depart, jours=3)
    assert fen[0]["debut"] == "2026-10-23T09:43:00+02:00"
    assert fen[0]["fin"] == "2026-10-25T08:43:00+01:00"
    assert _t(fen[0]["fin"]) - _t(fen[0]["debut"]) == dt.timedelta(hours=48)


def test_chaque_fenetre_porte_les_champs_que_le_theme_lit():
    f = planifier(EN_COURS, MAINTENANT)[1]
    assert f["bandeau"] == "10 € DE REMISE DÈS 120 € D'ACHAT"
    assert f["bandeau_court"] == "10 € DÈS 120 €"
    assert f["badge"] == "10 € DE REMISE"
    assert (f["montant"], f["seuil"], f["cible"]) == (10, 120, "tout")


def test_la_fenetre_en_cours_est_celle_du_milieu_pas_la_premiere():
    fen = planifier(EN_COURS, MAINTENANT)
    dans_trois_jours = MAINTENANT + dt.timedelta(days=3)
    assert fenetre_en_cours(fen, dans_trois_jours) == fen[1]


def test_a_la_seconde_du_changement_c_est_la_suivante_qui_court():
    fen = planifier(EN_COURS, MAINTENANT)
    assert fenetre_en_cours(fen, _t(fen[0]["fin"])) == fen[1]


def test_calendrier_epuise_aucune_fenetre_ne_court():
    fen = planifier(EN_COURS, MAINTENANT)
    apres = _t(fen[-1]["fin"]) + dt.timedelta(minutes=1)
    assert fenetre_en_cours(fen, apres) is None
    assert court_encore({"fenetres": fen}, apres) is False
    assert court_encore({"fenetres": fen}, MAINTENANT) is True
    assert court_encore(None, MAINTENANT) is False


def test_le_titre_de_la_remise_porte_la_cle_et_le_jour_du_debut():
    f = planifier(EN_COURS, MAINTENANT)[1]
    assert titre_remise(f) == "CH-OFFRE-dix-des-cent-vingt-20261007"


def test_une_remise_correspond_a_sa_fenetre_a_la_minute_pres():
    f = planifier(EN_COURS, MAINTENANT)[1]
    assert correspond(f, _remise(f)) is True
    # Shopify rend les dates en UTC : meme instant, autre ecriture.
    assert correspond(f, _remise(f, startsAt="2026-10-07T07:43:00Z", endsAt="2026-10-09T07:43:00Z")) is True
    assert correspond(f, _remise(f, endsAt="2026-10-09T08:43:00Z")) is False
    assert correspond(f, _remise(f, montant=20.0)) is False
    assert correspond(f, _remise(f, seuil=200.0)) is False
    assert correspond(f, _remise(f, endsAt=None)) is False


def test_on_ne_cree_que_les_remises_qui_manquent():
    fen = planifier(EN_COURS, MAINTENANT)
    remises = [_remise(fen[0], "ACTIVE"), _remise(fen[1])]
    assert a_creer(fen, remises, MAINTENANT) == fen[2:]


def test_une_fenetre_finie_ne_se_cree_pas():
    fen = planifier(EN_COURS, MAINTENANT)
    dans_trois_jours = MAINTENANT + dt.timedelta(days=3)
    assert fen[0] not in a_creer(fen, [], dans_trois_jours)


def test_une_remise_expiree_ne_sert_pas_une_fenetre():
    fen = planifier(EN_COURS, MAINTENANT)
    assert fen[1] in a_creer(fen, [_remise(fen[1], "EXPIRED")], MAINTENANT)


def test_on_ne_retire_que_les_programmees_hors_calendrier_jamais_une_active():
    fen = planifier(EN_COURS, MAINTENANT)
    orpheline = _remise(fen[1], startsAt="2026-12-01T09:00:00+01:00", endsAt="2026-12-03T09:00:00+01:00")
    active_orpheline = dict(orpheline, status="ACTIVE", id="gid://active")
    remises = [_remise(fen[0], "ACTIVE"), _remise(fen[1]), orpheline, active_orpheline]
    assert a_retirer(fen, remises) == [orpheline]


def _sain():
    fen = planifier(EN_COURS, MAINTENANT)
    return {"fenetres": fen}, [_remise(fen[0], "ACTIVE")] + [_remise(f) for f in fen[1:]]


def test_un_calendrier_sain_passe_tous_les_controles():
    cal, remises = _sain()
    res = list(controles(cal, remises, MAINTENANT))
    assert len(res) >= 7
    assert all(ok for _, ok in res), [n for n, ok in res if not ok]


def test_le_controle_refuse_une_offre_qui_se_succede_a_elle_meme():
    cal, remises = _sain()
    cal["fenetres"][2] = dict(cal["fenetres"][2], cle=cal["fenetres"][1]["cle"])
    res = dict(controles(cal, remises, MAINTENANT))
    assert res["aucune offre ne se succede a elle-meme"] is False


def test_le_controle_voit_un_trou_entre_deux_fenetres():
    cal, remises = _sain()
    del cal["fenetres"][3]
    res = dict(controles(cal, remises, MAINTENANT))
    assert res["les fenetres se suivent sans trou ni chevauchement"] is False


def test_le_controle_voit_une_fenetre_annoncee_sans_remise():
    cal, remises = _sain()
    res = dict(controles(cal, remises[:-1], MAINTENANT))
    assert res["chaque fenetre en cours ou a venir a sa remise, memes dates, meme montant, meme seuil"] is False


def test_le_controle_voit_une_remise_sans_fenetre():
    cal, remises = _sain()
    fantome = dict(remises[1], startsAt="2026-12-01T09:00:00+01:00", endsAt="2026-12-03T09:00:00+01:00")
    res = dict(controles(cal, remises + [fantome], MAINTENANT))
    assert res["aucune remise active ou programmee hors calendrier"] is False


def test_le_controle_voit_un_calendrier_epuise():
    cal, remises = _sain()
    apres = _t(cal["fenetres"][-1]["fin"]) + dt.timedelta(hours=1)
    res = dict(controles(cal, [], apres))
    assert res["une fenetre court en ce moment"] is False


def test_un_calendrier_vide_echoue_des_le_premier_controle():
    res = list(controles({"fenetres": []}, [], MAINTENANT))
    assert res == [("le calendrier porte au moins une fenetre", False)]


# L'offre posee a la main le 05/10 devient la premiere fenetre du calendrier.

COURANTE = {"cle": "vingt-des-deux-cents", "titre": "20 € de remise dès 200 € d'achat",
            "bandeau": "20 € DE REMISE DÈS 200 € D'ACHAT", "bandeau_court": "20 € DÈS 200 €",
            "badge": "20 € DE REMISE", "cible": "tout", "montant": 20, "seuil": 200,
            "fin": "2026-10-07T09:43:00+02:00"}
ACTIVE = {"id": "gid://a", "title": "CH-OFFRE-vingt-des-deux-cents", "status": "ACTIVE",
          "startsAt": "2026-10-05T07:43:29Z", "endsAt": "2026-10-07T07:43:00Z",
          "montant": 20.0, "seuil": 200.0}


def test_l_offre_a_la_main_prend_son_debut_sur_la_remise_active():
    from calendrier import depuis_courante
    f = depuis_courante(COURANTE, [ACTIVE], MAINTENANT)
    assert f["debut"] == "2026-10-05T09:43:29+02:00"
    assert f["fin"] == COURANTE["fin"]
    assert correspond(f, ACTIVE) is True


def test_une_offre_a_la_main_deja_morte_ne_fait_pas_une_fenetre():
    from calendrier import depuis_courante
    apres = MAINTENANT + dt.timedelta(days=3)
    assert depuis_courante(COURANTE, [ACTIVE], apres) is None
    assert depuis_courante(None, [ACTIVE], MAINTENANT) is None


def test_une_offre_a_la_main_sans_remise_arrete_tout():
    from calendrier import depuis_courante
    with pytest.raises(SystemExit):
        depuis_courante(COURANTE, [dict(ACTIVE, status="EXPIRED")], MAINTENANT)
    with pytest.raises(SystemExit):
        depuis_courante(COURANTE, [dict(ACTIVE, montant=10.0)], MAINTENANT)
