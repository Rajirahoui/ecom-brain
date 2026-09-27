# -*- coding: utf-8 -*-
"""Garde de copy des deux fiches du mural 5 pieces.

Interdits, tiret cadratin, distinction SEO, cotes sourcees, et la regle qui a
failli sauter : le coloris noir n'a pas les memes matieres que le clair.

Aucun reseau. Lancable sans pytest (`python3 test_fiches_mural5.py`).
"""
import json
import re
from pathlib import Path

from interdits import interdits_pour_push

RACINE = Path(__file__).parent
CONTENU = json.loads((RACINE / "mural5_contenu.json").read_text(encoding="utf-8"))

# Relevees le 2026-09-27 sur le visuel de dimensions du fabricant et son module
# de description. 249 vient du releve canape IKEA, 5 du nombre de pieces, et
# « 2 a 3 cm » est la tolerance que le fabricant annonce lui-meme.
COTES_PUBLIEES = {"84", "42", "30", "20", "64", "45", "22", "18", "8,2", "249", "5", "2", "3"}


def texte_public():
    return json.dumps(CONTENU, ensure_ascii=False)


def test_aucun_tiret_cadratin():
    """Regle Raji : zero tiret cadratin dans ce que le site sert."""
    assert "—" not in texte_public()


def test_aucun_asterisque_de_legende():
    assert "*" not in texte_public()


def test_aucune_chaine_interdite():
    t = texte_public()
    assert [m for m in interdits_pour_push() if m in t] == []


def test_les_deux_fiches_sont_distinctes():
    """Deux fiches qui se paraphrasent se cannibalisent et perdent le SEO vise."""
    c, n = CONTENU["clair"], CONTENU["noir"]
    for champ in ("handle", "titre", "h1", "seo_titre", "seo_description", "description"):
        assert c[champ] != n[champ], f"{champ} identique sur les deux fiches"


def test_les_bandes_de_fond_ne_se_paraphrasent_pas():
    """Les intitules de structure se partagent, l'argumentaire non.

    « Trois questions sur cet ensemble mural » et la signature de marque sont les
    memes sur tout le catalogue, c'est voulu. Ce qui se cannibaliserait, ce sont
    les trois bandes d'argumentaire et le texte des questions.
    """
    FOND = ("colonnes", "texte_image", "image_texte")
    c = {b["titre"] for b in CONTENU["clair"]["bandes"] if b["type"] in FOND}
    n = {b["titre"] for b in CONTENU["noir"]["bandes"] if b["type"] in FOND}
    assert not (c & n), f"bandes d'argumentaire recopiees : {c & n}"


def test_le_corps_de_la_signature_differe():
    """Le titre de signature est celui du catalogue, son texte porte la fiche."""
    def sign(cle):
        return next(b for b in CONTENU[cle]["bandes"] if b["type"] == "signature")
    assert sign("clair")["texte"] != sign("noir")["texte"]


def test_les_questions_de_faq_ne_sont_pas_toutes_les_memes():
    def questions(cle):
        faq = next(b for b in CONTENU[cle]["bandes"] if b["type"] == "faq")
        return {q for q, _r in faq["questions"]}
    c, n = questions("clair"), questions("noir")
    assert len(c) == len(n) == 3
    assert len(c & n) <= 1, f"FAQ recopiee : {c & n}"


def test_aucune_hauteur_totale_annoncee():
    """Le montage est libre, le fabricant n'en publie aucune.

    Ce qui est interdit, c'est d'ANNONCER un chiffre de hauteur totale. Dire
    qu'aucune n'est publiee est au contraire la phrase honnete, et la copy la
    porte : le test vise donc un nombre accroche a la formule, pas la formule.
    """
    t = texte_public().lower()
    for motif in (r"hauteur totale\s*(?:de|:)?\s*\d",
                  r"hauteur du montage\s*(?:de|:)?\s*\d",
                  r"\d+\s*cm de haut au total",
                  r"\d+\s*cm de hauteur totale"):
        assert not re.search(motif, t), f"une hauteur totale est annoncee : {motif}"


def test_aucune_cote_hors_de_la_fiche_fabricant():
    for cle in ("clair", "noir"):
        t = json.dumps(CONTENU[cle], ensure_ascii=False)
        for n in re.findall(r"\d+(?:,\d+)?(?=\s*(?:cm|kg|€|\s*pièces))", t):
            assert n in COTES_PUBLIEES, f"{cle} : cote {n} non publiee par le fabricant"


def test_chaque_fiche_annonce_la_matiere_de_SON_poteau():
    """Releve du 27/09 : le poteau du BK est teinte noir, celui du BG est naturel.

    Une fiche peut citer l'autre coloris pour repondre a « quelle difference »,
    et la fiche claire le fait. Ce qui est interdit, c'est qu'une fiche decrive
    SON propre poteau avec la matiere de l'autre : le test lit donc la
    description et les benefices, la ou la fiche parle d'elle-meme.
    """
    for cle, attendu, interdit in (("noir", "teinté noir", "sisal naturel"),
                                   ("clair", "sisal naturel", "teinté")):
        propre = (CONTENU[cle]["description"] + " "
                  + " ".join(CONTENU[cle]["benefices"])).lower()
        assert attendu in propre, f"{cle} : son poteau n'est pas annonce « {attendu} »"
        assert interdit not in propre, f"{cle} : son poteau est annonce « {interdit} »"


def test_le_noir_ne_pretend_pas_avoir_du_bois_noir():
    """Les panneaux sont d'un brun fonce : ecrire bois noir serait une description fausse."""
    n = json.dumps(CONTENU["noir"], ensure_ascii=False).lower()
    assert "bois noir" not in n
    assert "brun foncé" in n


# Le fournisseur publie « Matériau : Bois », et rien de plus : ni essence, ni
# provenance. Verifie le 27/09 dans refs/chat-m4-mural5/_brut/_description-
# fournisseur.html. Nommer une essence serait une description fausse au sens du
# gate HALAL, et c'est exactement ce que la premiere version de cette copy a
# fait : « contreplaqué de bouleau » et « bois de noyer ».
ESSENCES = ("bouleau", "noyer", "chêne", "chene", "hêtre", "hetre", "pin massif",
            "acacia", "teck", "bambou", "birch", "walnut", "oak")


def test_aucune_essence_de_bois_nommee():
    t = texte_public().lower()
    trouvees = [e for e in ESSENCES if e in t]
    assert not trouvees, (f"essences nommees alors que le fournisseur n'annonce que « Bois » : "
                          f"{trouvees}")


def test_chaque_bande_a_image_a_son_nom_de_fichier():
    """Une bande sans src rend un trou dans la page."""
    for cle in ("clair", "noir"):
        for b in CONTENU[cle]["bandes"]:
            if "image" in b:
                assert b.get("src"), f"{cle} : bande {b['kicker']} sans src"
                assert b.get("alt"), f"{cle} : bande {b['kicker']} sans alt"
                assert not b["src"].startswith("http"), (
                    f"{cle} : {b['src']} est une URL, la copy porte le NOM de l'image")


def test_les_noms_d_image_sont_prefixes_par_leur_coloris():
    for cle, prefixe in (("clair", "ch-m4-clair-"), ("noir", "ch-m4-noir-")):
        for b in CONTENU[cle]["bandes"]:
            if "src" in b:
                assert b["src"].startswith(prefixe), (
                    f"{cle} : {b['src']} porte le prefixe d'un autre coloris")


def test_cinq_benefices_d_une_ligne_par_fiche():
    for cle in ("clair", "noir"):
        b = CONTENU[cle]["benefices"]
        assert len(b) == 5
        for ligne in b:
            assert "\n" not in ligne and len(ligne) <= 45, f"{cle} : « {ligne} » deborde"


def test_les_deux_sku_et_handles_sont_distincts():
    assert CONTENU["clair"]["sku"] != CONTENU["noir"]["sku"]
    assert CONTENU["clair"]["couleur_hex"] != CONTENU["noir"]["couleur_hex"]


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
