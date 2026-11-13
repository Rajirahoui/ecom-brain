import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import tb_carrousel as tc  # noqa: E402

CFG = {"lock": "LOCK", "couleur": "couleur : test", "cover_profil": "the legs", "vue_dos": "le dos",
       "fleche_hauteur": "Une flèche.", "hauteur": ["Assise de 60 à 80 cm", "pour un plan de 90 à 105 cm"],
       "macro_cadrage": "x", "macro_action": "y", "tenue_cadrage": "z", "tenue_titre": "Tient 150 kg",
       "tenue_annot": [["Vérin à gaz", "le vérin"], ["Socle Ø 40 cm", "le socle"]],
       "confort_annot": [["A", "a"], ["B", "b"], ["C", "c"]], "s9_sujet": "dossier", "s9_scene": "S.",
       "s9_titre": "Le dos bien calé", "s9_annot": "Dossier de 30 cm", "cotes": ["largeur : 45 cm"],
       "refs_produit": ["galerie/01.jpg"], "ref_cotes": "galerie/03.jpg"}
F = {"slug": "s", "temu": "1", "titre": "T", "carrousel": "s-v1", "carrousel_cfg": CFG}


def test_neuf_prompts_et_regles_figees():
    p = tc.prompts(F)
    assert sorted(p) == tc.ORDRE
    assert "DE DOS face à l'îlot" in p["02"] and "trois-quarts arrière" in p["02"]
    assert "Avis sur le tabouret en velours marron" in p["11"] and "Chirine D." in p["11"]
    assert "AUCUN libellé en mots" in p["10"]
    assert all("Pivote" not in t for t in p.values())
    assert "« Vérin à gaz » (vers le vérin) ; « Socle Ø 40 cm » (vers le socle)" in p["05"]
    assert all(t.rstrip().endswith("LOCK") for t in p.values())


def test_references_par_slide():
    r = {n: [x.name for x in tc.refs(F, n)] for n in tc.ORDRE}
    assert r["01"] == ["01.jpg"]
    assert r["02"] == ["01-cover-fond-blanc.png", "01.jpg", "02-ilot-matin.png"]
    assert r["10"][-2:] == ["03.jpg", "10-cotes.png"]
    assert r["11"][-1] == "11-avis-client.png"
    assert r["07"] == ["01-cover-fond-blanc.png", "01.jpg"]


def test_ranger_copie_sans_rien_effacer(tmp_path, monkeypatch):
    # Raji, 2026-11-13 : aucune image ne disparaît sans qu'il l'ait demandé.
    from PIL import Image
    monkeypatch.setattr(tc, "CARR", tmp_path)
    w = tmp_path / "s-v1" / "_travail"
    w.mkdir(parents=True)
    for n in tc.ORDRE:
        Image.new("RGB", (8, 8), "white").save(w / f"{tc.NOMS[n]}.png")
    Image.new("RGB", (8, 8), "red").save(w / "rejet-03-plan-trop-bas.png")
    tc.ranger(F)
    for n in tc.ORDRE:
        assert (w / f"{tc.NOMS[n]}.png").exists()
        assert (tmp_path / "s-v1" / f"{tc.NOMS[n]}.png").exists()
    assert (w / "rejet-03-plan-trop-bas.png").exists()


def test_vendu_a_l_unite_la_cover_montre_un_seul_tabouret():
    p1 = tc.prompts(dict(F, lot=1))["01"]
    assert "ONE single stool" in p1 and "Two stools side by side" not in p1
    assert "Two stools side by side" in tc.prompts(F)["01"]
