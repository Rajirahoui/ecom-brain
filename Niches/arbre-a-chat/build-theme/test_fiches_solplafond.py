# -*- coding: utf-8 -*-
"""Garde de copy des trois fiches sol-plafond (beige, vert, brun).

Le constat du 2026-09-29 qui fonde ces tests : les trois fiches avaient ete
ecrites avec les cotes du BEIGE (AMT0296BG, 237 a 256 cm). Le vert et le brun
sont un autre modele (AMT0249GN et AMT0249BN, meme chassis) que le fabricant
publie a 230 a 252 cm, base 40 x 44. Un client a 254 cm sous plafond aurait
achete un vert qui ne se cale pas. Deuxieme faute : « du sisal sur toute la
hauteur », alors que les grands poteaux sont en peluche sur les trois.

Preuves : `refs/chat-a7-palmier/produit/fabricant-cotes-AMT0249GN.jpg`,
`refs/chat-a9-champignon/produit/fabricant-cotes-AMT0249BN.jpg`, et le visuel
du beige `refs/chat-a8-beige256/produit/pawz-cotes.jpg`.

Aucun reseau. Lancable sans pytest (`python3 test_fiches_solplafond.py`).
"""
import json
import re
from pathlib import Path

from interdits import interdits_pour_push

RACINE = Path(__file__).parent
CONTENU = json.loads((RACINE / "solplafond_contenu.json").read_text(encoding="utf-8"))
COLORIS = ("beige", "vert", "brun")

# Chaque nombre publie doit sortir du visuel de cotes de SON modele. 249 vient
# du releve canape IKEA (fiche.source_prix), commun a tout le catalogue.
COTES = {
    "beige": {"237", "256", "48", "40", "28", "30", "33", "20,5", "249"},
    "vert": {"230", "252", "190", "210", "40", "44", "27", "28", "30", "20,5", "249"},
    "brun": {"230", "252", "190", "210", "40", "44", "27", "28", "30", "20,5", "249"},
}


def public(cle):
    """Tout ce que la fiche sert, sans l'ancien handle qui n'est qu'une trace."""
    c = dict(CONTENU[cle])
    c.pop("ancien_handle", None)
    return json.dumps(c, ensure_ascii=False)


def propre(cle):
    """La ou la fiche parle d'elle-meme : description, benefices, grille."""
    c = CONTENU[cle]
    return " ".join([c["description"], " ".join(c["benefices"]),
                     " ".join(c["specs"].values())]).lower()


def test_les_trois_coloris_sont_la():
    assert set(CONTENU) == set(COLORIS)


def test_aucun_tiret_cadratin():
    for cle in COLORIS:
        assert "—" not in public(cle), cle


def test_aucun_asterisque():
    for cle in COLORIS:
        assert "*" not in public(cle), cle


def test_aucune_chaine_interdite():
    for cle in COLORIS:
        t = public(cle)
        assert [m for m in interdits_pour_push() if m in t] == [], cle


def test_vert_et_brun_n_annoncent_plus_les_cotes_du_beige():
    """237, 256, 48 et 33 sont des cotes du beige. Aucune ne survit ailleurs."""
    for cle in ("vert", "brun"):
        t = public(cle)
        for n in ("237", "256", "48 ×", "33 cm"):
            assert n not in t, f"{cle} annonce encore {n}"


def test_chaque_nombre_vient_du_visuel_de_son_modele():
    for cle in COLORIS:
        t = public(cle)
        for n in re.findall(r"\d+(?:,\d+)?(?=\s*(?:cm|kg|€|×))", t):
            assert n in COTES[cle], f"{cle} : {n} ne vient pas du visuel de cotes de ce modele"


def test_les_handles_disent_la_bonne_hauteur():
    assert "256-cm" in CONTENU["beige"]["handle"]
    for cle in ("vert", "brun"):
        assert "252-cm" in CONTENU[cle]["handle"], cle
        assert CONTENU[cle]["ancien_handle"] == f"arbre-a-chat-sol-plafond-256-cm-{cle}"
        assert CONTENU[cle]["handle"] != CONTENU[cle]["ancien_handle"]


def test_les_titres_disent_la_bonne_hauteur():
    assert "256 cm" in CONTENU["beige"]["titre"]
    for cle in ("vert", "brun"):
        assert "252 cm" in CONTENU[cle]["titre"], cle


def test_plus_de_sisal_sur_toute_la_hauteur():
    """Les grands poteaux sont en peluche sur les trois coloris."""
    for cle in COLORIS:
        t = public(cle).lower()
        for faux in ("sur toute la hauteur", "toute la colonne", "sisal sur toute"):
            assert faux not in t, f"{cle} : « {faux} »"
        assert "peluche" in propre(cle), f"{cle} ne dit pas que ses poteaux portent de la peluche"


def test_le_vert_dit_que_sa_corde_est_teinte():
    """Packshot et visuel fabricant : la corde du vert est verte, pas ecrue."""
    assert "teinté vert" in propre("vert")
    assert "corde naturelle" not in public("vert").lower()


def test_le_brun_dit_ses_trois_couleurs():
    t = propre("brun")
    assert "vert sauge" in t and "rouge" in t
    assert "sisal naturel" in t


def test_le_beige_dit_ses_deux_matieres():
    t = propre("beige")
    assert "sisal naturel" in t and "peluche crème" in t


ESSENCES = ("bouleau", "noyer", "chêne", "chene", "hêtre", "hetre", "pin massif",
            "acacia", "teck", "bambou", "birch", "walnut", "oak", "bois massif")


def test_aucune_essence_de_bois_nommee():
    for cle in COLORIS:
        t = public(cle).lower()
        assert not [e for e in ESSENCES if e in t], cle


def test_les_fiches_sont_distinctes():
    for champ in ("handle", "titre", "seo_description", "description"):
        vals = [CONTENU[c][champ] for c in COLORIS]
        assert len(set(vals)) == 3, f"{champ} repete"


def test_les_bandes_d_argumentaire_ne_se_paraphrasent_pas():
    FOND = ("colonnes", "texte_image", "image_texte")
    titres = [{b["titre"] for b in CONTENU[c]["bandes"] if b["type"] in FOND} for c in COLORIS]
    for i in range(3):
        for j in range(i + 1, 3):
            assert not (titres[i] & titres[j]), titres[i] & titres[j]


def test_les_faq_ne_se_recopient_pas():
    def qs(cle):
        faq = next(b for b in CONTENU[cle]["bandes"] if b["type"] == "faq")
        return {q for q, _r in faq["questions"]}
    for a, b in (("beige", "vert"), ("beige", "brun"), ("vert", "brun")):
        assert len(qs(a)) == 3
        assert len(qs(a) & qs(b)) <= 1, (a, b, qs(a) & qs(b))


def test_les_signatures_ont_chacune_leur_texte():
    t = [next(b for b in CONTENU[c]["bandes"] if b["type"] == "signature")["texte"]
         for c in COLORIS]
    assert len(set(t)) == 3


def test_ordre_des_bandes():
    for cle in COLORIS:
        assert [b["type"] for b in CONTENU[cle]["bandes"]] == [
            "colonnes", "texte_image", "image_texte", "faq", "signature"], cle


def test_chaque_bande_a_image_porte_nom_et_alt_de_son_coloris():
    prefixes = {"beige": "ch-a8-beige-", "vert": "ch-a7-vert-", "brun": "ch-a9-brun-"}
    for cle in COLORIS:
        for b in CONTENU[cle]["bandes"]:
            if b["type"] in ("colonnes", "texte_image", "image_texte"):
                assert b.get("src", "").startswith(prefixes[cle]), (cle, b.get("src"))
                assert not b["src"].startswith("http")
                assert b.get("alt", "").strip(), (cle, b["kicker"])


def test_cinq_benefices_d_une_ligne():
    for cle in COLORIS:
        bs = CONTENU[cle]["benefices"]
        assert len(bs) == 5, cle
        for b in bs:
            assert "\n" not in b and len(b) <= 50, (cle, b)


def test_seo_description_sous_160():
    for cle in COLORIS:
        assert len(CONTENU[cle]["seo_description"]) <= 160, cle


def test_la_grille_est_complete_et_datee():
    for cle in COLORIS:
        s = CONTENU[cle]["specs"]
        assert set(s) == {"dimensions_grille", "matiere", "montage", "profil_chat", "grille_note"}
    assert "2026-09-22" in CONTENU["beige"]["specs"]["grille_note"]
    for cle in ("vert", "brun"):
        assert "2026-09-29" in CONTENU[cle]["specs"]["grille_note"], cle


def test_les_pastilles_ont_nom_et_hex():
    for cle in COLORIS:
        assert CONTENU[cle]["couleur_nom"].strip()
        assert re.fullmatch(r"#[0-9A-F]{6}", CONTENU[cle]["couleur_hex"]), cle


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
