"""Indexation Google des produits du store tabouret (Raji, 2026-11-25 : « indexe tous les produits en ligne »).

La Search Console accepte environ 10 demandes d'indexation par 24 h glissantes, et les essais ratés comptent.
tb_indexation.py dresse la liste du jour (plan du site d'abord, puis les produits les plus récents) en retirant
ce que le registre dit déjà sur Google ou déjà demandé, et bloque toute demande moins de 24 h après la dernière.
"""
from datetime import datetime, timedelta, timezone

import tb_indexation as ix

B = "https://le-tabouret-de-bar.com"
MAINTENANT = datetime(2026, 11, 25, 12, 0, tzinfo=timezone.utc)


def _ligne(url, etat, resultat="", heures=1):
    quand = (MAINTENANT - timedelta(hours=heures)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {"quand": quand, "url": url, "etat": etat, "resultat": resultat}


def test_lire_registre(tmp_path):
    f = tmp_path / "registre.tsv"
    assert ix.lire_registre(f) == []
    f.write_text("2026-11-25T00:40:12Z\thttps://x/products/a\tabsente\tdemandée\n"
                 "2026-11-25T00:41:00Z\thttps://x/products/b\tindexée\t\n", encoding="utf-8")
    r = ix.lire_registre(f)
    assert r[0] == {"quand": "2026-11-25T00:40:12Z", "url": "https://x/products/a", "etat": "absente", "resultat": "demandée"}
    assert r[1]["etat"] == "indexée" and r[1]["resultat"] == ""


def test_liste_plan_du_site_puis_produits_les_plus_recents():
    produits = [{"handle": "ancien", "publishedAt": "2026-11-10T10:00:00Z"},
                {"handle": "recent", "publishedAt": "2026-11-24T10:00:00Z"}]
    assert ix.construire_liste(produits, []) == [ix.PLAN, f"{B}/products/recent", f"{B}/products/ancien"]


def test_liste_retire_les_pages_deja_sur_google_ou_deja_demandees():
    produits = [{"handle": h, "publishedAt": f"2026-11-{10 + i}T10:00:00Z"} for i, h in enumerate("abcd")]
    registre = [_ligne(ix.PLAN, "absente", "demandée"),
                _ligne(f"{B}/products/a", "indexée"),
                _ligne(f"{B}/products/b", "absente", "demandée"),
                _ligne(f"{B}/products/c", "absente", "erreur (2 essais)"),
                _ligne(f"{B}/products/d", "délai dépassé : …", "non demandée")]
    assert ix.construire_liste(produits, registre) == [f"{B}/products/d", f"{B}/products/c"]


def test_pas_de_demande_moins_de_24_h_apres_la_derniere():
    assert ix.peut_demander([], MAINTENANT)
    assert ix.peut_demander([_ligne("u", "indexée", "", heures=2)], MAINTENANT)          # inspection seule
    assert not ix.peut_demander([_ligne("u", "absente", "demandée", heures=23)], MAINTENANT)
    assert not ix.peut_demander([_ligne("u", "absente", "QUOTA", heures=5)], MAINTENANT)
    assert not ix.peut_demander([_ligne("u", "absente", "erreur (2 essais)", heures=3)], MAINTENANT)  # les ratés comptent
    assert ix.peut_demander([_ligne("u", "absente", "demandée", heures=25)], MAINTENANT)


def test_24_h_comptees_depuis_le_debut_de_la_derniere_fournee():
    """Une fournée dure ~3 h (26/11 : 11 h 03 -> 13 h 57). Compter depuis sa fin faisait sauter un jour sur deux."""
    hier = [_ligne("u1", "absente", "demandée", heures=24.3),
            _ligne("u2", "absente", "erreur (2 essais)", heures=23),
            _ligne("u3", "absente", "QUOTA", heures=21.3)]
    assert ix.peut_demander(hier, MAINTENANT)
    en_cours = [_ligne("u0", "absente", "QUOTA", heures=48), _ligne("u1", "absente", "demandée", heures=0.5)]
    assert not ix.peut_demander(en_cours, MAINTENANT)


def test_bilan():
    registre = [_ligne(ix.PLAN, "absente", "demandée"), _ligne(f"{B}/products/a", "indexée"),
                _ligne(f"{B}/products/b", "absente", "")]
    produits = [{"handle": h, "publishedAt": "2026-11-20T10:00:00Z"} for h in "abc"]
    assert ix.bilan(produits, registre) == {"produits": 3, "sur_google": 1, "demandes": 0, "pas_encore_vus": 1, "restants": 2}


def _robot(tmp_path, articles, produits_du_jour):
    """Fabrique le dossier du robot blog : articles/<date>-<handle>/article.json et produits-du-jour.json."""
    import json
    for date, handle in articles:
        d = tmp_path / "articles" / f"{date}-{handle}"
        d.mkdir(parents=True)
        (d / "article.json").write_text(json.dumps({"handle": handle, "url": f"{B}/blogs/actualites/{handle}"}),
                                        encoding="utf-8")
    (tmp_path / "produits-du-jour.json").write_text(
        json.dumps([{"date": date, "handle": h} for date, h in produits_du_jour]), encoding="utf-8")
    return tmp_path


def test_pages_du_robot_article_puis_produit_du_jour_le_plus_recent_d_abord(tmp_path):
    """Raji, 27/11 : indexer en priorité l'article et le produit que le robot a publiés."""
    robot = _robot(tmp_path, [("2026-11-26", "art-26"), ("2026-11-27", "art-27")],
                   [("2026-11-26", "prod-26"), ("2026-11-27", "prod-27")])
    assert ix.pages_du_robot(robot) == [f"{B}/blogs/actualites/art-27", f"{B}/products/prod-27",
                                        f"{B}/blogs/actualites/art-26", f"{B}/products/prod-26"]


def test_pages_du_robot_sans_dossier(tmp_path):
    assert ix.pages_du_robot(tmp_path / "absent") == []


def test_liste_met_les_pages_du_robot_avant_le_plan_du_site():
    produits = [{"handle": "autre", "publishedAt": "2026-11-26T10:00:00Z"},
                {"handle": "prod-27", "publishedAt": "2026-11-20T10:00:00Z"}]
    robot = [f"{B}/blogs/actualites/art-27", f"{B}/products/prod-27"]
    assert ix.construire_liste(produits, [], robot) == [f"{B}/blogs/actualites/art-27", f"{B}/products/prod-27",
                                                        ix.PLAN, f"{B}/products/autre"]


def test_liste_retire_les_pages_du_robot_deja_sur_google_ou_demandees():
    robot = [f"{B}/blogs/actualites/art-27", f"{B}/blogs/actualites/art-26"]
    registre = [_ligne(f"{B}/blogs/actualites/art-26", "absente", "demandée")]
    assert ix.construire_liste([], registre, robot) == [f"{B}/blogs/actualites/art-27", ix.PLAN]
