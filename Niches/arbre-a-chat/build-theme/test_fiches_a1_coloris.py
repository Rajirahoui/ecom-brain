# -*- coding: utf-8 -*-
"""Garde de copy des six coloris de l'arbre 184 cm (PAWZ Road AMT0204).

Interdits, tiret cadratin, fiches distinctes, cotes sourcees, et les deux
valeurs qu'on ne publie pas tant que les sources se contredisent : le poids
(10 kg sur la fiche Amazon du fabricant, 17,2 kg sur son annonce AliExpress) et
l'entretien (housses fixes d'un cote, housse de perchoir lavable de l'autre).

Aucun reseau. Lancable sans pytest (`python3 test_fiches_a1_coloris.py`).
"""
import json
import re
from pathlib import Path

from interdits import interdits_pour_push

RACINE = Path(__file__).parent
CONTENU = json.loads((RACINE / "a1_coloris_contenu.json").read_text(encoding="utf-8"))
CLES = ("gris", "anthracite", "vert", "rose-vert", "rose-bleu", "noir")

# Relevees le 2026-10-04 sur le visuel de cotes du fabricant (annonce
# 1005009302510727, modele AMT0204) : 184 de haut, base 53 x 43, niche haute
# 34 x 30 x 30, grande niche 53 x 30 x 25, hamac 51 x 41, perchoirs 30 x 30.
# 8 niveaux, 7 poteaux, 2 niches, 2 perchoirs, 100 % sisal, tolerance de 2 a
# 3 cm annoncee par le fabricant, 249 du releve canape IKEA.
COTES_PUBLIEES = {"184", "53", "43", "34", "30", "25", "51", "41",
                  "8", "7", "2", "3", "100", "249"}
CHAMPS_PUBLICS = ("titre", "seo_titre", "seo_description", "description", "benefices",
                  "specs_dimensions", "specs_matieres", "alt")


def texte_public(cle=None):
    cles = [cle] if cle else CLES
    return json.dumps([{k: CONTENU[c][k] for k in CHAMPS_PUBLICS} for c in cles],
                      ensure_ascii=False)


def test_les_six_coloris_sont_la():
    assert tuple(CONTENU.keys()) == CLES


def test_aucun_tiret_cadratin():
    """Regle Raji : zero tiret cadratin dans ce que le site sert."""
    assert "—" not in texte_public()


def test_aucun_asterisque_de_legende():
    assert "*" not in texte_public()


def test_aucune_chaine_interdite():
    t = texte_public()
    assert [m for m in interdits_pour_push() if m in t] == []


def test_les_fiches_sont_distinctes():
    """Six fiches qui se recopient se cannibalisent."""
    for champ in ("handle", "titre", "seo_titre", "seo_description", "description",
                  "sku", "modele", "couleur_nom", "couleur_hex"):
        valeurs = [CONTENU[c][champ] for c in CLES]
        assert len(set(valeurs)) == len(CLES), f"{champ} en double : {valeurs}"


def test_aucune_fiche_ne_reprend_le_handle_du_beige():
    """Le beige est deja en ligne sous CHAT-A1-184 : on ne le recree pas."""
    for c in CLES:
        assert CONTENU[c]["handle"] != "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac"
        assert CONTENU[c]["sku"] != "CHAT-A1-184"
        assert not CONTENU[c]["modele"].endswith("BG")


def test_le_modele_est_celui_de_l_annonce():
    assert {CONTENU[c]["modele"] for c in CLES} == {
        "AMT0204GY", "AMT0204DGY", "AMT0204GN", "AMT0204PK", "AMT0204BU", "AMT0204BK"}


def test_aucune_reference_fournisseur_dans_le_texte_public():
    """La marque et le code modele vivent dans `sourcing`, jamais sur la page."""
    t = texte_public()
    for mot in ("PAWZ", "AMT0", "AliExpress", "PEQULTI", "1005009302510727"):
        assert mot not in t, mot


def test_toute_cote_publiee_est_sourcee():
    for c in CLES:
        t = re.sub(r"<[^>]+>", " ", texte_public(c))
        t = t.replace(CONTENU[c]["couleur_hex"], " ")
        for n in re.findall(r"\d+(?:,\d+)?", t):
            assert n in COTES_PUBLIEES, f"[{c}] {n} n'est dans aucun releve"


def test_poids_et_entretien_ne_sont_pas_publies():
    """Deux sources du fabricant se contredisent : champ en conflit, champ vide."""
    t = texte_public().lower()
    for mot in (" kg", "housse", "lavable", "nettoyage"):
        assert mot not in t, mot


def test_les_perchoirs_fleur_ne_portent_pas_de_cote():
    """Le visuel de cotes montre des perchoirs carres : il ne vaut pas pour les fleurs."""
    # « 34 × 30 × 30 » est la niche haute : on cherche la cote attachee au perchoir.
    for c in ("rose-vert", "rose-bleu"):
        t = texte_public(c)
        assert "perchoirs de 30" not in t and "Perchoirs : 30" not in t
        assert "fleur" in CONTENU[c]["description"]


def test_le_sisal_teinte_est_dit_teinte():
    assert "sisal teinté vert" in CONTENU["vert"]["description"]
    assert "sisal teinté noir" in CONTENU["noir"]["description"]
    for c in ("vert", "noir"):
        assert "sisal naturel" not in CONTENU[c]["description"]


def test_seo_dans_les_longueurs():
    for c in CLES:
        assert len(CONTENU[c]["seo_titre"]) <= 60, (c, len(CONTENU[c]["seo_titre"]))
        assert len(CONTENU[c]["seo_description"]) <= 160, (c, len(CONTENU[c]["seo_description"]))


def test_cinq_benefices_d_une_ligne():
    for c in CLES:
        assert len(CONTENU[c]["benefices"]) == 5
        assert all("\n" not in b for b in CONTENU[c]["benefices"])
        assert CONTENU[c]["benefices"][-1] == "Un canapé neuf ? 249 € minimum"


def test_prix_au_dessus_du_plancher_de_marge():
    """Plancher du catalogue : x2 sur le cout reel."""
    for c in CLES:
        assert float(CONTENU[c]["prix"]) / float(CONTENU[c]["cout"]) >= 2.0, c


def test_un_seul_coloris_livrable_en_france_au_releve():
    assert [c for c in CLES if CONTENU[c]["livrable_fr"]] == ["gris"]


if __name__ == "__main__":
    echecs = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"ok    {nom}")
            except AssertionError as e:
                echecs += 1
                print(f"ECHEC {nom} : {e}")
    raise SystemExit(1 if echecs else 0)
