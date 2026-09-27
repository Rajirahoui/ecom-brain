# -*- coding: utf-8 -*-
"""Garde de l'infographie des cotes : aucune valeur qui ne vienne du fabricant.

Le moteur ne grave aucun chiffre, il derive. Ces huit valeurs sont gravees par
code, et une cote inventee est un mensonge au sens du gate HALAL.

Aucun reseau, aucune generation. Lancable sans pytest.
"""
import cotes_mural5

# Relevees le 2026-09-27 sur le visuel de dimensions du fabricant et sur son
# module de description. Rien d'autre n'est publie.
PUBLIEES = {"84 × 30 cm", "42 × 30 cm", "30 × 20 cm", "64 cm", "45 cm", "22 cm",
            "18 kg", "8,2 kg"}


def test_aucune_cote_hors_de_la_fiche_fournisseur():
    for valeur, _libelle in cotes_mural5.COTES:
        assert valeur in PUBLIEES, f"{valeur} n'est publiee par personne"


def test_aucune_hauteur_totale():
    """Le montage est libre : le fabricant n'en publie aucune, nous non plus."""
    texte = " ".join(v + " " + lib for v, lib in cotes_mural5.COTES) + " " + cotes_mural5.NOTE
    for mot in ("hauteur totale", "hauteur du montage", "de haut au total"):
        assert mot not in texte.lower()


def test_la_note_dit_la_tolerance_du_fabricant():
    assert "2 à 3 cm" in cotes_mural5.NOTE


def test_la_note_dit_que_nous_n_avons_pas_mesure():
    """Une cote reprise n'est pas une cote constatee, et la fiche doit le dire."""
    assert "fabricant" in cotes_mural5.NOTE.lower()


def test_chaque_libelle_designe_une_piece_ou_une_charge():
    libelles = [lib for _v, lib in cotes_mural5.COTES]
    assert len(libelles) == len(set(libelles)) == 9


def test_le_tapis_a_griffer_est_cote():
    """Il etait absent de la planche alors que le fabricant le cote, et que le
    tableau de la bande l'affiche : la planche disait moins que la page."""
    assert any("tapis" in lib for _v, lib in cotes_mural5.COTES)


def test_les_cotes_sont_groupees_par_nature():
    """Une liste de neuf lignes indifferenciees se lit mal. Trois groupes."""
    plates = [c for g in cotes_mural5.GROUPES for c in g[1]]
    assert plates == cotes_mural5.COTES, "les groupes doivent couvrir COTES, dans l'ordre"
    assert len(cotes_mural5.GROUPES) == 3
    for titre, lignes in cotes_mural5.GROUPES:
        assert titre.strip() and lignes


def test_le_texte_ne_recouvre_jamais_la_photo():
    """Le defaut signale par Raji le 27/09 : les lignes passaient PAR DESSUS le
    produit, qui servait de fond voile. Les deux zones sont maintenant disjointes,
    et ce test mesure leur intersection plutot que de la supposer."""
    photo = cotes_mural5.ZONE_PHOTO
    texte = cotes_mural5.ZONE_TEXTE
    recouvre = not (photo[3] <= texte[1] or texte[3] <= photo[1]
                    or photo[2] <= texte[0] or texte[2] <= photo[0])
    assert not recouvre, f"photo {photo} et texte {texte} se chevauchent"


def test_les_deux_coloris_ont_leur_dossier():
    assert set(cotes_mural5.DOSSIERS) == {"clair", "noir"}


def test_les_deux_infographies_se_distinguent_a_l_oeil():
    """Le fond voile doit laisser voir QUEL coloris est cote.

    Voilees pareil, les deux planches se ressemblent au point que celle du noir
    montre un produit pale : sur la fiche noire, elle donnerait a croire au bois
    clair. Le voile est donc reglé par coloris, et l'ecart se mesure.
    """
    from PIL import Image
    from carrousel_solplafond import NICHE
    # On mesure le 5e centile de luminance de la ZONE PHOTO, pas sa moyenne.
    # La moyenne est noyee par le creme des marges, identique des deux cotes :
    # elle ne separait plus que de 2 points. Le 5e centile, lui, decrit les
    # pixels les plus sombres, c'est a dire le produit.
    sombre = {}
    for coloris, dossier in cotes_mural5.DOSSIERS.items():
        p = NICHE / "assets" / dossier / "07-cotes.png"
        if not p.exists():
            raise AssertionError(f"{p} absente, rendre les infographies d'abord")
        px = sorted(Image.open(p).convert("L").crop(cotes_mural5.ZONE_PHOTO).getdata())
        sombre[coloris] = px[len(px) // 20]
    ecart = sombre["clair"] - sombre["noir"]
    assert ecart >= 40, (f"les deux planches se ressemblent : clair {sombre['clair']}, "
                         f"noir {sombre['noir']}, ecart {ecart}")


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
