"""Marchés BE, LU, DE, NL, AU de Calinuage (auto-runner : python3 tests/test_marches.py)."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "donnees"))
import marches

FRANCE = json.loads((Path(__file__).resolve().parents[1] / "backup-marches-2026-12-08" / "france.json").read_text())
DSERS = "gid://shopify/Location/125671113035"
TOUS = {"fr", "be", "lu", "de", "nl", "au"}


def test_cinq_marches_dont_au_en_aud():
    e = marches.entrees_creation(FRANCE, existants={"fr"})
    assert sorted(m["handle"] for m in e) == ["au", "be", "de", "lu", "nl"]
    assert {m["handle"]: m["currencySettings"]["baseCurrency"] for m in e}["au"] == "AUD"
    assert all(m["currencySettings"]["baseCurrency"] == "EUR" for m in e if m["handle"] != "au")


def test_marches_crees_actifs_hors_brouillon():
    st = {m["handle"]: m["status"] for m in marches.entrees_creation(FRANCE, {"fr"})}
    assert set(st.values()) == {"ACTIVE"}


def test_un_pays_par_marche():
    for m in marches.entrees_creation(FRANCE, {"fr"}):
        pays = [r["countryCode"] for r in m["conditions"]["regionsCondition"]["regions"]]
        assert pays == [m["handle"].upper()]


def test_dsers_origine_de_chaque_option():
    for o in marches.options_livraison(FRANCE)["options"]:
        assert DSERS in o["origines"]


def test_standard_offerte_express_inactive():
    o = {x["nom"]: x for x in marches.options_livraison(FRANCE)["options"]}
    assert o["Standard"]["prix"] == "0.0" and o["Standard"]["actif"] is True
    assert o["Express"]["actif"] is False


def test_livraison_creee_dans_la_devise_du_marche():
    au = next(m for m in marches.entrees_creation(FRANCE, {"fr"}) if m["handle"] == "au")
    for d in au["delivery"]["shipping"]["optionDefinitions"]:
        f = d["flatRate"]
        assert f["currency"] == "AUD"
        assert all(g["rate"]["price"]["currencyCode"] == "AUD" for g in f["rateGroups"])
        assert all(DSERS in g["conditions"]["originLocationsToAdd"] for g in f["rateGroups"])


def test_relance_ne_recree_rien():
    assert marches.entrees_creation(FRANCE, TOUS) == []



def test_presences_web():
    p = {(x["suffixe"], x["langue_defaut"], tuple(x["autres"])) for x in marches.presences()}
    assert p == {("be", "fr", ("nl",)), ("lu", "fr", ("de",)), ("de", "de", ()),
                 ("nl", "nl", ()), ("au", "en", ())}


def test_australie_ouverte_le_09_12_anglais_publie():
    """Raji, 09/12 : AU ouverte à 8 à 15 jours ouvrés."""
    assert marches.BROUILLON == set()
    assert marches.langues_a_publier() == ["de", "en", "nl"]


def test_acheminement_annonce_par_marche():
    """Le paiement affiche l'acheminement : 5 à 8 jours ouvrés (page livraison), 7 à 13 vers l'Australie (+ 1 à 2 de préparation)."""
    assert marches.acheminement("au") == (7, 13)
    assert all(marches.acheminement(h) == (5, 8) for h in ["fr", "be", "lu", "de", "nl"])
    assert marches.transit_en_secondes((5, 8)) == (5 * 86400, 8 * 86400)


def test_arrondi_des_prix_convertis_seulement_hors_euro():
    """Design du 08/12 : AUD arrondi (,95) ; l'euro n'est pas converti."""
    cs = {m["handle"]: m["currencySettings"]["roundingEnabled"] for m in marches.entrees_creation(FRANCE, {"fr"})}
    assert cs.pop("au") is True
    assert set(cs.values()) == {False}

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t()
            print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1
            print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts")
    sys.exit(1 if echecs else 0)
