# -*- coding: utf-8 -*-
"""Garde des bandes des six coloris de l'arbre 184 cm.

Les bandes partent de celles du beige (instantane dans tests-fixtures) et des
matieres de chaque coloris (a1_coloris_contenu.json, la source des specs
ecrites par fiches_a1_coloris.py). Aucun reseau. Lancable sans pytest.
"""
import json
from pathlib import Path

import a1_coloris_bandes as ab
from interdits import INTERDITS_SITE

RACINE = Path(__file__).parent
BEIGE = json.loads((RACINE / "tests-fixtures" / "bandes-beige-a1-184.json").read_text(encoding="utf-8"))
CONTENU = json.loads((RACINE / "a1_coloris_contenu.json").read_text(encoding="utf-8"))
TEINTES = ("vert", "noir")


def specs(cle):
    c = CONTENU[cle]
    return {"dimensions": c["specs_dimensions"], "matieres": c["specs_matieres"],
            "dimensions_grille": "53 × 43 × 184 cm",
            "matiere": ab.GRILLE_MATIERE.get(cle, ab.GRILLE_MATIERE_DEFAUT)}


def toutes():
    return {cle: ab.adapter(BEIGE, cle, specs(cle)) for cle in ab.CLES}


def chaines(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from chaines(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from chaines(v)


def texte(bandes):
    return "\n".join(chaines(bandes))


def test_six_coloris():
    assert set(toutes()) == {"gris", "anthracite", "vert", "rose-vert", "rose-bleu", "noir"}


def test_zero_tiret_long_zero_asterisque():
    for cle, b in toutes().items():
        t = texte(b)
        for interdit in ("—", "–", "*"):
            assert interdit not in t, f"{cle} : {interdit!r}"


def test_aucune_chaine_interdite_du_site():
    for cle, b in toutes().items():
        t = texte(b)
        for m in INTERDITS_SITE:
            assert m not in t, f"{cle} : {m!r}"


def test_aucun_poids():
    for cle, b in toutes().items():
        t = texte(b).lower()
        assert "kg" not in t, cle
        assert "poids" not in t, cle


def test_aucun_entretien():
    """Le fabricant se contredit sur les housses : rien n'est ecrit."""
    for cle, b in toutes().items():
        assert "housse" not in texte(b).lower(), cle


def test_jamais_naturel_sur_le_sisal_teinte():
    for cle in TEINTES:
        t = texte(toutes()[cle]).lower()
        assert "naturel" not in t, cle
        assert f"sisal teinté {cle}" in t, cle


def test_naturel_garde_sur_le_sisal_ecru():
    for cle in ("gris", "anthracite", "rose-vert", "rose-bleu"):
        assert "sisal 100 % naturel" in texte(toutes()[cle]), cle


def test_aucune_image_beige():
    for cle, b in toutes().items():
        for bande in b:
            assert "src" not in bande and "alt" not in bande, f"{cle} {bande['type']}"
        assert "cdn.shopify.com" not in texte(b), cle
        assert "beige" not in texte(b).lower(), cle


def test_indices_identiques_au_beige():
    attendus = [x.get("image") for x in BEIGE]
    for cle, b in toutes().items():
        assert [x.get("image") for x in b] == attendus, cle
        assert all(i is None or 0 <= i < 10 for i in attendus)


def test_meme_squelette_que_le_beige():
    for cle, b in toutes().items():
        assert [x["type"] for x in b] == [x["type"] for x in BEIGE], cle
        faq = next(x for x in b if x["type"] == "faq")
        assert len(faq["questions"]) == 3, cle


def test_couleur_de_chaque_coloris_dans_la_grille():
    attendu = {"gris": "gris clair", "anthracite": "gris anthracite", "vert": "peluche verte",
               "rose-vert": "vert anis", "rose-bleu": "bleu ciel", "noir": "bordures et hamac rouges"}
    for cle, b in toutes().items():
        grille = dict(next(x for x in b if x["type"] == "texte_image")["specs"])
        assert attendu[cle] in grille["Structure"], cle


def test_perchoirs_en_fleur_sur_les_roses_seulement():
    for cle, b in toutes().items():
        a_fleur = "fleur" in texte(b)
        assert a_fleur == cle.startswith("rose"), cle


def test_chaque_chiffre_vient_des_specs():
    for cle, b in toutes().items():
        assert ab.chiffres_hors_specs(b, specs(cle)) == set(), cle


def test_verifier_ne_signale_rien():
    for cle, b in toutes().items():
        assert ab.verifier(b, cle, specs(cle)) == [], cle


def test_verifier_attrape_un_poids_et_un_naturel():
    """Le controle doit savoir dire non : sinon il est vert sur du vide."""
    b = ab.adapter(BEIGE, "noir", specs("noir"))
    b[1]["specs"].append(["Poids", "10 kg"])
    b[1]["chapo"] += " Sisal naturel."
    b[0]["src"] = "https://cdn.shopify.com/x.webp"
    pb = " | ".join(ab.verifier(b, "noir", specs("noir")))
    assert "kg" in pb and "naturel" in pb and "src" in pb


def test_adapter_refuse_un_beige_qui_a_change():
    """Un remplacement qui ne trouve plus sa phrase doit casser, pas passer en silence."""
    modifie = json.loads(json.dumps(BEIGE))
    modifie[1]["titre"] = "Autre titre"
    try:
        ab.adapter(modifie, "vert", specs("vert"))
    except ValueError:
        return
    raise AssertionError("adapter a accepte un beige modifie")


if __name__ == "__main__":
    import sys
    echecs = 0
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_") and callable(f):
            try:
                f()
                print(f"ok    {nom}")
            except AssertionError as e:
                echecs += 1
                print(f"ECHEC {nom} : {e}")
    sys.exit(1 if echecs else 0)
