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


def test_au_cree_en_brouillon_les_autres_actifs():
    st = {m["handle"]: m["status"] for m in marches.entrees_creation(FRANCE, {"fr"})}
    assert st.pop("au") == "DRAFT"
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


def test_langues_a_publier_sans_l_anglais_tant_que_l_australie_est_en_brouillon():
    assert marches.langues_a_publier() == ["de", "nl"]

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
