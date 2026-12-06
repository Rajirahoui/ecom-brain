"""Robot blog tabouret en tâche planifiée Windows (Raji, 2026-12-04 : « qu'il ne dépende pas d'une conversation VS Code »).

Une passe par heure : elle décide sans IA s'il faut lancer Claude (étapes 1 à 12) et la fournée d'indexation (étape 13).
"""
from datetime import datetime, timedelta

import robot_blog_tabouret as rb

MATIN = datetime(2026, 12, 4, 10, 46)
DEPART = datetime(2026, 12, 4, 10, 47)


def test_rien_a_faire_si_article_et_produit_faits():
    assert rb.doit_lancer_claude(True, True, 0, DEPART)[0] is False


def test_pas_avant_10h47():
    ok, raison = rb.doit_lancer_claude(False, False, 0, MATIN)
    assert ok is False and "10 h 47" in raison


def test_lance_a_10h47_si_article_pas_fait():
    assert rb.doit_lancer_claude(False, True, 0, DEPART)[0] is True


def test_lance_si_seul_le_produit_manque():
    assert rb.doit_lancer_claude(True, False, 0, DEPART)[0] is True


def test_trois_essais_au_plus_par_jour():
    assert rb.doit_lancer_claude(False, False, 2, DEPART)[0] is True
    ok, raison = rb.doit_lancer_claude(False, False, 3, DEPART)
    assert ok is False and "3 essais" in raison


def test_essais_du_jour_ignore_hier():
    etat = {"jour": "2026-12-03", "essais": 3}
    assert rb.essais_du_jour(etat, "2026-12-04") == 0
    assert rb.essais_du_jour(etat, "2026-12-03") == 3
    assert rb.essais_du_jour({}, "2026-12-04") == 0


def test_noter_essai_repart_a_zero_le_lendemain():
    assert rb.noter_essai({"jour": "2026-12-03", "essais": 3}, "2026-12-04") == {"jour": "2026-12-04", "essais": 1}
    assert rb.noter_essai({"jour": "2026-12-04", "essais": 1}, "2026-12-04") == {"jour": "2026-12-04", "essais": 2}


def test_verrou():
    vivant = lambda pid: pid == 42
    assert rb.verrou_libre(None, vivant, DEPART) is True
    recent = {"pid": 42, "depuis": (DEPART - timedelta(hours=1)).isoformat()}
    assert rb.verrou_libre(recent, vivant, DEPART) is False
    assert rb.verrou_libre({**recent, "pid": 7}, vivant, DEPART) is True          # passe tuée
    vieux = {"pid": 42, "depuis": (DEPART - timedelta(hours=5)).isoformat()}
    assert rb.verrou_libre(vieux, vivant, DEPART) is True                         # passe bloquée depuis > 4 h
    assert rb.verrou_libre({"pid": "x"}, vivant, DEPART) is True                  # verrou illisible


def test_indexation_a_lancer():
    assert rb.indexation_a_lancer(4, "Dernière demande il y a moins de 24 h : on attend") is False
    assert rb.indexation_a_lancer(0, "0 page(s) à traiter -> x.txt") is False
    assert rb.indexation_a_lancer(0, "5 page(s) à traiter -> x.txt") is True
    assert rb.indexation_a_lancer(1, "Traceback …") is False


def test_prompt_limite_aux_etapes_1_a_12():
    p = rb.PROMPT
    assert "étape 1 à l'étape 12" in p and "étape 13" in p and "ne pose aucune question" in p
