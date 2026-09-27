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
    assert len(libelles) == len(set(libelles)) == 8


def test_les_deux_coloris_ont_leur_dossier():
    assert set(cotes_mural5.DOSSIERS) == {"clair", "noir"}


def test_les_deux_infographies_se_distinguent_a_l_oeil():
    """Le fond voile doit laisser voir QUEL coloris est cote.

    Voilees pareil, les deux planches se ressemblent au point que celle du noir
    montre un produit pale : sur la fiche noire, elle donnerait a croire au bois
    clair. Le voile est donc reglé par coloris, et l'ecart se mesure.
    """
    from PIL import Image, ImageStat
    from carrousel_solplafond import NICHE
    lum = {}
    for coloris, dossier in cotes_mural5.DOSSIERS.items():
        p = NICHE / "assets" / dossier / "07-cotes.png"
        if not p.exists():
            raise AssertionError(f"{p} absente, rendre les infographies d'abord")
        im = Image.open(p).convert("L")
        # Le produit occupe la moitie droite ; la colonne de texte, a gauche, est
        # la meme des deux cotes et ecraserait l'ecart si on mesurait tout.
        droite = im.crop((im.width // 2, 0, im.width, im.height))
        lum[coloris] = ImageStat.Stat(droite).mean[0]
    ecart = lum["clair"] - lum["noir"]
    assert ecart >= 8, (f"les deux planches se ressemblent : clair {lum['clair']:.1f}, "
                        f"noir {lum['noir']:.1f}, ecart {ecart:.1f}")


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
