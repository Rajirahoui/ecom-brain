"""La charge des avis posee sur les fiches (outils/avis.py, fonction pure `charges`)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "outils"))
import pytest  # noqa: E402
from avis import agregat, charges  # noqa: E402


def avis(t):
    return {"texte": t, "pays": "FR", "date": "", "etoiles": 5, "traduit": False, "photos": []}


RELEVE = {"releve_le": "2026-11-13", "annonces": {
    "R1": {"note": 4.8, "notes": 10, "ecrits": 9, "ventilation": {"5": 9, "4": 1, "3": 0, "12": 0},
           "fiches": ["a", "b"], "avis": [avis("un"), avis("deux"), avis("trois")]},
    "R0": {"note": 0, "notes": 0, "ecrits": 0, "ventilation": {}, "fiches": ["c"], "avis": []},
}}


def test_les_fiches_soeurs_ont_les_memes_avis_dans_un_autre_ordre():
    sel = {"R1": [{"index": 0, "texte": "un"}, {"index": 2, "texte": "trois"}]}
    c = charges(sel, RELEVE, {})
    assert [x["texte"] for x in c["a"]["charge"]["avis"]] == ["un", "trois"]
    assert [x["texte"] for x in c["b"]["charge"]["avis"]] == ["trois", "un"]
    assert c["a"]["notes"] == 10 and c["a"]["charge"]["ventilation"]["5"] == 9


def test_une_annonce_sans_note_ne_pose_rien():
    assert "c" not in charges({"R0": [{"index": 0, "texte": "x"}]}, RELEVE, {})


def test_un_texte_qui_ne_colle_plus_au_releve_arrete_tout():
    with pytest.raises(SystemExit):
        charges({"R1": [{"index": 1, "texte": "deux, retouche"}]}, RELEVE, {})


def test_l_agregat_compte_chaque_annonce_une_fois_et_seulement_si_affichee():
    rel = {"releve_le": "2026-11-13", "annonces": {
        "A": {"note": 4.0, "notes": 100, "fiches": ["a1", "a2", "a3"]},
        "B": {"note": 5.0, "notes": 300, "fiches": ["b1"]},
        "C": {"note": 1.0, "notes": 999, "fiches": ["c1"]},
    }}
    ag = agregat(rel, {"a1", "a2", "a3", "b1"})
    assert ag == {"note": 4.8, "n": 400, "annonces": 2, "releve_le": "2026-11-13"}
